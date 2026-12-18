"""Raw ZKTeco device event log and attendance sync service.

``attendance.device.log``
    Immutable append-only table.  Every punch received from the middleware
    replay API is stored here BEFORE reconciliation.  This is the system's
    audit trail — rows are never updated or overwritten.

``attendance.sync.service``
    Stateless AbstractModel that ingests middleware replay events into
    ``attendance.device.log`` and pages the replay API.  Settling those raw
    events into ``hr.attendance`` lives in ``attendance.reconciliation``
    (with previous-day finalization in
    ``usl.attendance.finalization.service``).
"""

import logging
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

from odoo import api, fields, models

try:
    import requests
except ImportError:  # pragma: no cover
    requests = None

_logger = logging.getLogger(__name__)

# Fixed PostgreSQL advisory-lock key serializing replay workers across Odoo
# processes.  A literal constant (NOT Python ``hash()``, which is randomized
# per process) so every worker agrees on the same lock.  Scoped to this
# database only and collides with no other advisory lock in the system.
_REPLAY_ADVISORY_LOCK_KEY = 600000000007

# ── Punch-type constants (shared between models) ──────────────────────────

PUNCH_TYPES = [
    ("check_in",      "Check In"),
    ("check_out",     "Check Out"),
    ("break_out",     "Break Out"),
    ("break_in",      "Break In"),
    ("overtime_in",   "Overtime In"),
    ("overtime_out",  "Overtime Out"),
]

VERIFICATION_TYPES = [
    ("fingerprint",  "Fingerprint"),
    ("face",         "Face"),
    ("card",         "Card"),
    ("password",     "Password"),
    ("rfid",         "RFID"),
    ("palm",         "Palm"),
]

SYNC_STATUSES = [
    ("pending",    "Pending"),
    ("processed",  "Processed"),
    ("failed",     "Failed"),
    ("duplicate",  "Duplicate"),
]

SOURCES = [
    ("api_pull",       "API Pull (periodic sync)"),
    ("device_push",    "Device Push (webhook)"),
    ("manual_csv",     "Manual CSV Import"),
    ("middleware_api", "Middleware API (REST)"),
]

# Middleware ``verify_mode`` → ``verification_type`` selection.  The middleware
# emits strings such as ``"Face"``, ``"Only Fingerprint"``, ``"Other"``; the
# keyword lookup is deterministic and case-insensitive.  Unknown values map to
# ``False`` (no selection) — we never invent a selection value.
_VERIFY_MODE_TO_SELECTION = (
    ("fingerprint", "fingerprint"),
    ("face",        "face"),
    ("card",        "card"),
    ("password",    "password"),
    ("rfid",        "rfid"),
    ("palm",        "palm"),
)


# ══════════════════════════════════════════════════════════════════════════
# Raw Device Event Log — immutable audit trail
# ══════════════════════════════════════════════════════════════════════════

class AttendanceDeviceLog(models.Model):
    _name = "attendance.device.log"
    _description = "Raw ZKTeco Device Event (immutable audit log)"
    _order = "punch_time desc, id desc"
    _rec_name = "transaction_id"

    # ── Identity ──────────────────────────────────────────────────────

    transaction_id = fields.Char(
        string="Transaction ID", readonly=True, index=True,
        help="Unique ID from the device / bridge API.",
    )
    device_id = fields.Char(
        string="Device Serial", readonly=True, index=True,
    )
    device_name = fields.Char(string="Device Name", readonly=True)
    event_id = fields.Integer(
        string="Middleware Event ID", readonly=True, index=True,
        help="Monotonic ``zkteco_events.id`` from the middleware replay API. "
             "NULL for legacy rows ingested before the replay migration.",
    )

    # ── Employee mapping ──────────────────────────────────────────────

    employee_code = fields.Char(
        string="Employee Code (barcode)", readonly=True, index=True,
    )
    employee_id = fields.Many2one(
        "hr.employee", string="Employee",
        index=True, readonly=True,
        help="Resolved from employee_code after validation.",
    )

    # ── Punch data ────────────────────────────────────────────────────

    punch_time = fields.Datetime(
        string="Punch Time", required=True, readonly=True, index=True,
    )
    punch_type = fields.Selection(
        PUNCH_TYPES, string="Punch Type", readonly=True,
    )
    verification_type = fields.Selection(
        VERIFICATION_TYPES, string="Verification", readonly=True,
    )

    # ── Audit / metadata ──────────────────────────────────────────────

    source = fields.Selection(
        SOURCES, string="Source", readonly=True, default="api_pull", index=True,
    )
    raw_payload = fields.Text(
        string="Raw Payload", readonly=True,
        help="Full JSON received from the bridge / device.",
    )
    received_at = fields.Datetime(
        string="Received At", readonly=True,
        default=fields.Datetime.now,
    )

    # ── Processing state ──────────────────────────────────────────────

    sync_status = fields.Selection(
        SYNC_STATUSES, string="Sync Status",
        default="pending", readonly=True, index=True,
    )
    processed = fields.Boolean(
        string="Processed", default=False, readonly=True, index=True,
    )
    processed_at = fields.Datetime(string="Processed At", readonly=True)
    processing_notes = fields.Text(string="Processing Notes", readonly=True)
    retry_count = fields.Integer(
        string="Retry Count", default=0, readonly=True,
    )

    # ── Constraints ───────────────────────────────────────────────────

    _sql_constraints = [
        (
            "unique_device_transaction",
            "UNIQUE(transaction_id, device_id)",
            "A transaction ID must be unique per device.",
        ),
    ]

    def _auto_init(self):
        """Create composite indexes for the hot ingest/query paths.

        These are non-unique composite indexes that Odoo's field-level
        ``index=True`` cannot express, so they are created directly on the
        table during module install/upgrade (idempotent via
        ``CREATE INDEX IF NOT EXISTS``).
        """
        res = super()._auto_init()
        self.env.cr.execute(
            "CREATE INDEX IF NOT EXISTS attendance_device_log_source_status_proc_idx "
            "ON attendance_device_log (source, sync_status, processed)"
        )
        self.env.cr.execute(
            "CREATE INDEX IF NOT EXISTS attendance_device_log_emp_punch_idx "
            "ON attendance_device_log (employee_id, punch_time)"
        )
        # Partial unique index on the middleware replay event id.  A normal
        # UNIQUE constraint would reject more than one NULL (all legacy rows),
        # so uniqueness is scoped to non-NULL event ids only.  This is the
        # Odoo-side idempotency key for Phase 5B/5C replay ingestion.
        self.env.cr.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS attendance_device_log_event_id_unique_idx "
            "ON attendance_device_log (event_id) WHERE event_id IS NOT NULL"
        )
        return res

# ══════════════════════════════════════════════════════════════════════════
# Attendance Sync Service — replay ingestion + shared day-structure rule
# ══════════════════════════════════════════════════════════════════════════

class AttendanceSyncService(models.AbstractModel):
    _name = "attendance.sync.service"
    _description = "Attendance Synchronization Service"

    # ── Double-read (duplicate punch) collapsing ────────────────────────────
    #
    # A person walking through two adjacent door readers (e.g. Youth_Tower-1
    # and YouthTower-2) generates two raw events seconds apart.  Both are real
    # device reads and stay in the immutable audit log, but for day-structure
    # purposes they are ONE punch: without collapsing, the second read of a
    # morning entry pair is derived as the day's ``check_out`` (a 14-second
    # workday).  Collapsing happens HERE — in the single shared rule — so live
    # reconciliation, nightly finalization and the dashboard all agree.

    @api.model
    def _duplicate_punch_window(self):
        """Seconds within which consecutive same-kind punches are one
        double-read.

        Configurable via the ``attendance.duplicate_punch_window`` System
        Parameter (seconds).  Default ``60`` — observed door double-reads are
        7-25 seconds apart, so 60s collapses them with headroom while a
        legitimate quick re-entry (out → back in ~2 minutes later) is a real
        punch pair and must NOT be collapsed.
        """
        raw = (self.env["ir.config_parameter"].sudo()
               .get_param("attendance.duplicate_punch_window", "60"))
        try:
            return max(0, int(raw))
        except (TypeError, ValueError):
            return 60

    @api.model
    def _dedupe_day_logs(self, logs):
        """Collapse double-reads from a day's punches.

        A punch is a double-read of the previous *retained* punch when both
        fall inside the duplicate window and they are the same kind — both
        untyped (middleware scans stored as ``check_in``) or the same explicit
        ``punch_type``.  The FIRST punch of a cluster is always the retained
        one; later members are collapsed.

        Returns ``(kept, collapsed_times, collapsed_leaders)`` where ``kept``
        is a chronologically sorted ``attendance.device.log`` recordset,
        ``collapsed_times`` the list of collapsed ``punch_time`` values (used
        by settlement to retract a check-out that was previously derived from
        a now-collapsed punch) and ``collapsed_leaders`` a ``{log_id:
        retained_log_id}`` map (used by the dashboard so a collapsed punch
        displays the role of the physical punch it duplicates).

        Raw rows are NEVER deleted or rewritten — this is a derived view over
        the immutable audit trail.
        """
        if isinstance(logs, (list, tuple)):
            ordered = sorted(logs, key=lambda l: l.punch_time)
            records = (ordered[0].browse([l.id for l in ordered])
                       if ordered else self.env["attendance.device.log"])
        else:
            records = logs.sorted(key=lambda l: l.punch_time)

        def _untyped(log):
            return (log.punch_type or "") in ("", "check_in")

        window = self._duplicate_punch_window()
        kept_ids, collapsed_times, collapsed_leaders = [], [], {}
        last = None
        for log in records:
            if last is not None:
                delta = (log.punch_time - last.punch_time).total_seconds()
                same_kind = (
                    (_untyped(log) and _untyped(last))
                    or log.punch_type == last.punch_type
                )
                if 0 <= delta <= window and same_kind:
                    collapsed_times.append(log.punch_time)
                    collapsed_leaders[log.id] = last.id
                    continue
            kept_ids.append(log.id)
            last = log
        return records.browse(kept_ids), collapsed_times, collapsed_leaders

    @api.model
    def _derive_day_structure(self, logs):
        """Derive ``(check_in, check_out, break_minutes)`` from a day's punches.

        Shared by live reconciliation and previous-day finalization so there is
        ONE rule for turning raw device punches into a settled attendance day.

        - Punches are sorted chronologically.
        - Double-reads (same-kind punches inside the duplicate window) are
          collapsed FIRST — see ``_dedupe_day_logs``.  Without this a morning
          entry read by two adjacent door devices derives as a same-minute
          check-in/check-out pair.
        - ``check_in``  = first punch; ``check_out`` = last punch (``None`` when
          only one punch exists — a missing check-out is never fabricated).
        - ``break_minutes`` is always ``0``: the break derivation (typed
          ``break_out``→``break_in`` pairs and the untyped
          intermediate-punch heuristic) was removed — worked time is the
          full IN→OUT duration.  The third tuple element is kept so every
          caller's unpacking keeps working; legacy ``hr.attendance`` rows
          keep their stored ``break_minutes`` value.
        """
        logs, _collapsed, _leaders = self._dedupe_day_logs(logs)
        logs = logs.sorted(key=lambda l: l.punch_time)
        if not logs:
            return None, None, 0
        check_in = logs[0].punch_time
        check_out = logs[-1].punch_time if len(logs) > 1 else None
        return check_in, check_out, 0

    @api.model
    def _derive_day_structure_ex(self, logs):
        """``_derive_day_structure`` plus the collapsed-punch metadata.

        Returns ``(check_in, check_out, break_minutes, collapsed_times)``.
        ``collapsed_times`` are the ``punch_time`` values double-read collapsing
        dropped, so settlement can retract a check-out that a previous
        (pre-dedup) derivation wrote from one of those punches.  The 3-tuple
        ``_derive_day_structure`` is unchanged for every other caller.
        """
        kept, collapsed, _leaders = self._dedupe_day_logs(logs)
        check_in, check_out, break_minutes = self._derive_day_structure(kept)
        return check_in, check_out, break_minutes, collapsed

    @api.model
    def _classify_day_punches(self, logs):
        """Map each punch to its business role (presentation-only).

        This is the per-punch rendering of the SAME rule ``_derive_day_structure``
        collapses into ``(check_in, check_out, break_minutes)``, so the live
        dashboard shows exactly the structure reconciliation will settle:

            first punch                 → ``check_in``
            last punch (when >1 punch)  → ``check_out``
            intermediate punches        → keep their raw ``punch_type``

        Intermediate punches are no longer paired as ``break_out`` →
        ``break_in`` — the break derivation was removed, so the display rule
        mirrors settlement exactly (break minutes are always 0).  A punch
        explicitly typed ``break_out``/``break_in`` at the source still
        displays that type.

        Returns ``{log_id: role}``.  Raw ``punch_type`` on each record is
        never rewritten; this is derived for display only.

        Double-reads are collapsed first (``_dedupe_day_logs``) — exactly as
        settlement will — so a morning pair read by two door devices renders
        as one ``check_in`` plus one duplicate, never as in/out.  A collapsed
        punch inherits the ROLE of the retained punch it duplicates (an
        evening out read by both doors shows both reads as ``check_out``),
        falling back to its raw ``punch_type`` when the leader has no
        derived role.
        """
        if isinstance(logs, (list, tuple)):
            all_logs = sorted(logs, key=lambda l: l.punch_time)
        else:
            all_logs = logs.sorted(key=lambda l: l.punch_time)
        # Default: every punch keeps its raw type; derived roles override below.
        roles = {log.id: log.punch_type for log in all_logs}
        kept, _collapsed, collapsed_leaders = self._dedupe_day_logs(all_logs)
        n = len(kept)
        if n:
            roles[kept[0].id] = "check_in"
            if n > 1:
                roles[kept[-1].id] = "check_out"
        # A collapsed punch displays the role of the physical punch it
        # duplicates (its cluster leader), not its raw type.
        for log_id, leader_id in collapsed_leaders.items():
            roles[log_id] = roles.get(leader_id) or roles.get(log_id)
        return roles

    # ── Private helpers ────────────────────────────────────────────────────

    @api.model
    def _serialize_payload(self, rec: dict) -> str:
        import json
        return json.dumps(rec, default=str, ensure_ascii=False)

    @api.model
    def _resolve_by_pin(self, pin):
        """Canonical middleware PIN → employee resolution (barcode only).

        This is the single employee-mapping rule for middleware-origin data
        (replay events and the live WebSocket snapshot): exact
        ``hr.employee.barcode`` first, then the leading-zero-stripped variant.
        It NEVER falls back to the numeric internal ``hr.employee.id`` or the
        employee name — a badge number must not map to an unrelated employee
        whose id happens to match.

        ``usl.websocket.service._resolve_by_pin`` delegates here so live and
        replay share one resolver.
        """
        pin = (pin or "").strip()
        if not pin:
            return self.env["hr.employee"]
        Employee = self.env["hr.employee"].sudo()
        emp = Employee.search([("barcode", "=", pin)], limit=1)
        if emp:
            return emp
        stripped = pin.lstrip("0") or "0"
        if stripped != pin:
            emp = Employee.search([("barcode", "=", stripped)], limit=1)
        return emp

    # ══════════════════════════════════════════════════════════════════════
    # Middleware replay ingestion — raw event → attendance.device.log
    #
    # Phase 6B: the raw audit layer.  The middleware replay API
    # (``GET /api/attendance/events?since=<id>&limit=<n>``) is the authoritative
    # source of raw events; ``zkteco_events.id`` (BIGSERIAL, stable per
    # ``(pin, event_time)``) is the idempotency key.  This section persists a
    # raw event into ``attendance.device.log`` with ``source="middleware_api"``.
    #
    # It does NOT flow into ``hr.attendance`` (that is Phase 6D) and it does
    # NOT touch the WebSocket live path.
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _replay_dt_to_utc(self, dt_str):
        """Normalize a middleware replay ``event_time`` to naive UTC.

        The replay API renders ``event_time`` in UTC (``publisher.py`` opens
        the connection with ``options='-c timezone=UTC'`` and emits
        ``.isoformat()``), so the string is tz-aware (``+00:00``).  We parse it
        as aware and store the naive-UTC value Odoo Datetime fields expect.
        A naive string is treated as UTC (never the server's local timezone) —
        raw event time must remain the actual event time.
        Returns ``None`` on parse/conversion failure.
        """
        if not dt_str:
            return None
        try:
            dt = datetime.fromisoformat(dt_str)
        except (ValueError, TypeError):
            return None
        try:
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc).replace(tzinfo=None)
        except Exception:
            return None

    @api.model
    def _verify_mode_to_selection(self, verify_mode):
        """Map a middleware ``verify_mode`` string to the Odoo selection.

        Deterministic, case-insensitive keyword lookup over the six supported
        verification types.  Unknown/empty values return ``False`` (no
        selection) — the selection is never extended.
        """
        mode = (verify_mode or "").strip().lower()
        if not mode:
            return False
        for keyword, selection in _VERIFY_MODE_TO_SELECTION:
            if keyword in mode:
                return selection
        return False

    @api.model
    def _replay_event_error(self, event):
        """Return a non-empty error string if *event* cannot be ingested."""
        if not isinstance(event, dict):
            return "replay event is not a dict"
        event_id = event.get("event_id")
        if event_id is None:
            return "missing event_id"
        try:
            int(event_id)
        except (TypeError, ValueError):
            return "invalid event_id"
        if self._replay_dt_to_utc(event.get("event_time")) is None:
            return "missing/unparseable event_time"
        return ""

    @api.model
    def _replay_event_to_log_vals(self, event):
        """Map one replay event to ``attendance.device.log`` creation values.

        Field mapping (Phase 6A Section 7):

        * ``event_id``      → ``event_id`` (authoritative idempotency key)
        * ``pin``           → ``employee_code``
        * ``event_time``    → ``punch_time`` (naive UTC)
        * ``device_name``   → ``device_name``
        * ``device_sn``     → ``device_id``
        * ``verify_mode``   → ``verification_type`` (mapped selection)
        * ``raw_response``  → ``raw_payload`` (whole event serialized — also
          preserves ``reader_name``, ``area``, ``event_name``/``event_point``
          and ``raw_response``, which have no dedicated field)
        * ``source``        → ``"middleware_api"``
        * ``punch_type``    → ``"check_in"`` (middleware events are untyped
          scans; ``event_name``/``event_point`` never drive the punch type)

        ``transaction_id`` is synthesized as ``evt-<event_id>`` — deterministic,
        event-derived and unique (``event_id`` is unique).  It is only a
        human-readable audit handle; the ``event_id`` unique index remains the
        real dedup authority.
        """
        event_id = int(event.get("event_id"))
        return {
            "transaction_id": "evt-%s" % event_id,
            "device_id": (event.get("device_sn") or "").strip() or False,
            "device_name": (event.get("device_name") or "").strip() or False,
            "event_id": event_id,
            "employee_code": (event.get("pin") or "").strip(),
            "punch_time": self._replay_dt_to_utc(event.get("event_time")),
            "punch_type": "check_in",
            "verification_type": self._verify_mode_to_selection(
                event.get("verify_mode") or ""),
            "source": "middleware_api",
            "raw_payload": self._serialize_payload(event),
            "received_at": fields.Datetime.now(),
        }

    @api.model
    def ingest_replay_event(self, event):
        """Persist one middleware replay event into ``attendance.device.log``.

        Idempotent: a second ingestion of the same ``event_id`` returns
        ``"duplicate"`` and creates nothing (pre-check + the
        ``attendance_device_log_event_id_unique_idx`` partial unique index as
        the final authority).

        Employee resolution reuses the middleware-safe barcode resolver
        (exact ``hr.employee.barcode``, then leading-zero-stripped; never the
        numeric internal id, never the name).  An unmatched PIN still stores
        the raw row with ``employee_id`` unset so it remains traceable.

        Returns ``{"status": "stored"|"duplicate"|"failed", "event_id",
        "log_id", "error"}``.
        """
        error = self._replay_event_error(event)
        if error:
            eid = event.get("event_id") if isinstance(event, dict) else None
            return {"status": "failed", "event_id": eid, "log_id": False,
                    "error": error}

        event_id = int(event.get("event_id"))
        Log = self.env["attendance.device.log"].sudo()

        existing = Log.search([("event_id", "=", event_id)], limit=1)
        if existing:
            return {"status": "duplicate", "event_id": event_id,
                    "log_id": existing.id, "error": ""}

        vals = self._replay_event_to_log_vals(event)
        employee = self._resolve_by_pin(vals["employee_code"])
        if employee:
            vals["employee_id"] = employee.id

        rec = Log.create(vals)
        return {"status": "stored", "event_id": event_id, "log_id": rec.id,
                "error": ""}

    @api.model
    def ingest_replay_events(self, events):
        """Persist a batch of replay events in order; one bad event never
        destroys the batch.

        Returns ``{"stored", "duplicates", "failed", "results"}`` where
        ``results`` is the per-event result list (same length/order as
        ``events``).
        """
        stored = duplicates = failed = 0
        results = []
        for event in events:
            try:
                res = self.ingest_replay_event(event)
            except Exception as exc:  # pragma: no cover - defensive
                res = {
                    "status": "failed",
                    "event_id": event.get("event_id") if isinstance(event, dict) else None,
                    "log_id": False,
                    "error": str(exc)[:500],
                }
            if res["status"] == "stored":
                stored += 1
            elif res["status"] == "duplicate":
                duplicates += 1
            else:
                failed += 1
            results.append(res)
        return {"stored": stored, "duplicates": duplicates, "failed": failed,
                "results": results}

    @api.model
    def _replay_api_base(self):
        """Return the middleware REST base URL (e.g. ``http://host:8000``).

        Prefers an explicit ``usl_websocket.replay_url`` parameter; otherwise
        derives it from the WebSocket URL (``ws://host:8000/ws`` →
        ``http://host:8000``).  Empty when not configured.
        """
        ICP = self.env["ir.config_parameter"].sudo()
        override = (ICP.get_param("usl_websocket.replay_url", "") or "").strip().rstrip("/")
        if override:
            return override
        ws_url = (ICP.get_param("usl_websocket.url", "") or "").strip()
        if not ws_url:
            return ""
        if ws_url.startswith("wss://"):
            url = "https://" + ws_url[6:]
        elif ws_url.startswith("ws://"):
            url = "http://" + ws_url[5:]
        else:
            url = ws_url
        parts = urlsplit(url)
        return urlunsplit((parts.scheme, parts.netloc, "", "", ""))

    @api.model
    def _fetch_replay_page(self, since, limit=100):
        """Fetch one replay page (``events``, ``next_cursor``, ``has_more``).

        Read-only ``GET /api/attendance/events``.  Returns the parsed JSON dict
        or ``None`` on any configuration/network error (logged).
        """
        base = self._replay_api_base()
        token = (self.env["ir.config_parameter"].sudo()
                 .get_param("usl_websocket.token", "") or "")
        if not base or not token:
            _logger.info(
                "Replay: middleware API not configured (base=%r token_set=%s)",
                base, bool(token))
            return None
        if requests is None:
            _logger.warning("Replay: 'requests' is not installed")
            return None
        url = "%s/api/attendance/events" % base
        try:
            resp = requests.get(
                url, params={"since": since, "limit": limit, "token": token},
                timeout=15,
            )
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:
            _logger.warning("Replay: GET %s failed: %s", url, exc)
            return None

    @api.model
    def replay_since(self, since=0, limit=100):
        """Page the middleware replay API from *since*, ingesting every event
        exactly once.

        Cursor rules (Phase 6B/6E):

        * events are fetched and processed in ascending ``event_id`` order;
        * a duplicate counts as successfully reconciled;
        * ingestion is **fail-fast**: on the FIRST event that cannot be stored
          the loop stops *before* ingesting any later event in the page, so
          ``MAX(event_id)`` — the recovery cursor — never advances past a
          failed event and that event (plus everything after it) is
          re-attempted by the next replay;
        * the loop stops when ``has_more`` is ``False``.

        Returns ``{"cursor", "stored", "duplicates", "failed", "failures"}``.
        """
        cursor = since
        stored = duplicates = failed = 0
        failures = []
        all_results = []
        while True:
            page = self._fetch_replay_page(cursor, limit)
            if not page:
                break
            events = page.get("events") or []
            if not events:
                break

            page_clean = True
            for event in events:
                eid = event.get("event_id") if isinstance(event, dict) else None
                try:
                    res = self.ingest_replay_event(event)
                except Exception as exc:  # pragma: no cover - defensive
                    res = {"status": "failed", "event_id": eid,
                           "log_id": False, "error": str(exc)[:500]}
                all_results.append(res)
                if res["status"] == "stored":
                    stored += 1
                elif res["status"] == "duplicate":
                    duplicates += 1
                else:
                    failed += 1
                    failures.append(res)
                    page_clean = False
                    # Fail-fast: never ingest a later event past a failure, or
                    # the MAX(event_id) cursor would jump over the failed event.
                    break
                if eid is not None:
                    cursor = int(eid)

            if not page_clean:
                # A failure blocked the cursor — stop so it is re-attempted.
                break
            if not page.get("has_more"):
                break

        # Phase 6D-C: newly-stored middleware events flow straight into live
        # TODAY reconciliation (targeted employee × today; historical dates are
        # left to finalization).  Duplicates/failures are ignored here.
        self._reconcile_live_events(all_results)

        return {"cursor": cursor, "stored": stored, "duplicates": duplicates,
                "failed": failed, "failures": failures}

    @api.model
    def _reconcile_live_events(self, results):
        """Reconcile TODAY for employees whose raw events were just stored.

        Called by ``replay_since`` after a batch is persisted.  Only newly
        *stored* events are considered (duplicates/failures are skipped), and
        only events whose company-local date is TODAY are reconciled — the
        rest are left for the previous-day finalization job.  Delegates the
        actual settlement to ``attendance.reconciliation``.
        """
        stored_ids = [
            r.get("log_id") for r in results
            if r.get("status") == "stored" and r.get("log_id")
        ]
        if not stored_ids:
            return 0
        Log = self.env["attendance.device.log"].sudo()
        logs = Log.browse(stored_ids)
        return self.env["attendance.reconciliation"].reconcile_live(logs)

    @api.model
    def last_replayed_event_id(self):
        """Highest persisted middleware ``event_id`` — the recovery cursor.

        The recovery position is *derived* from the raw audit log itself, so it
        can never run ahead of a successfully committed ``attendance.device.log``
        row and it survives an Odoo restart, a WebSocket disconnect/reconnect,
        and a process crash with no separate counter to drift.  ``event_id`` is
        only ever set by middleware replay, so ``MAX(event_id)`` is the exact
        cursor (``0`` when nothing has been replayed yet).
        """
        self.env.cr.execute(
            "SELECT COALESCE(MAX(event_id), 0)"
            "  FROM attendance_device_log"
            " WHERE event_id IS NOT NULL"
        )
        return self.env.cr.fetchone()[0]

    @api.model
    def _try_acquire_replay_lock(self):
        """Non-blocking, transaction-scoped advisory lock for replay.

        Serializes replay across the WebSocket trigger, the watchdog cron and
        any future caller without a shared in-process mutex.  The lock is
        ``pg_try_advisory_xact_lock`` so it is released automatically on
        commit/rollback — including a crashed worker or an Odoo restart — and
        can never permanently block replay.

        Returns ``True`` when this transaction acquired the lock (the caller
        should proceed); ``False`` when another worker is already replaying
        (the caller should skip — that worker will catch up).
        """
        self.env.cr.execute(
            "SELECT pg_try_advisory_xact_lock(%s)",
            (_REPLAY_ADVISORY_LOCK_KEY,),
        )
        return self.env.cr.fetchone()[0]

    @api.model
    def replay_missing(self, since=None, limit=100):
        """Replay every middleware event after the last persisted event_id.

        Single entry point for the WebSocket ``event_available`` trigger and the
        watchdog catch-up.  Replay is serialized with a transaction-scoped
        advisory lock so the trigger and the watchdog (or two Odoo workers) can
        never run overlapping replays.  The notification's ``event_id`` is
        deliberately *not* used as the cursor — the cursor is always
        ``last_replayed_event_id()``, so events that arrived while disconnected
        (or whose notifications were coalesced/dropped) are recovered, and
        duplicate notifications stay idempotent via the ``event_id`` unique
        index.

        Returns ``replay_since()``'s summary ``{"cursor", "stored",
        "duplicates", "failed", "failures"}`` — or a ``{"skipped": True}``
        summary (with those keys zeroed) when another replay already holds the
        lock.
        """
        if not self._try_acquire_replay_lock():
            return {
                "cursor": self.last_replayed_event_id(),
                "stored": 0, "duplicates": 0, "failed": 0,
                "failures": [], "skipped": True,
            }
        if since is None:
            since = self.last_replayed_event_id()
        return self.replay_since(since=since, limit=limit)
