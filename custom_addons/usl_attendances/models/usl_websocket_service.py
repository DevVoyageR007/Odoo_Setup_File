"""WebSocket client for live ZKTeco attendance ingestion.

The ZKTeco publisher (``zkteco_api/publisher.py``) exposes a WebSocket at
``ws://<host>:8000/ws?token=<WS_AUTH_TOKEN>``.  On connect it pushes a
``snapshot`` frame, then on every PostgreSQL ``NOTIFY zkteco_event_inserted``
it pushes an ``event_available`` hint and an ``update`` frame carrying the full
recomputed snapshot.

Frame shapes (see ``publisher.py``):

* ``{"type": "snapshot", "snapshot": [...]}``    — on connect/reconnect.
* ``{"type": "event_available", "event_id": n}`` — a *hint* that new raw events
  exist; the replay API is the authoritative source.
* ``{"type": "update", "trigger": {...}, "snapshot": [...]}`` — full recomputed
  snapshot (informational).

Attendance persistence flows exclusively through the replay API →
``attendance.device.log`` → ``attendance.reconciliation`` → ``hr.attendance``
(Phase 6D-C).  ``snapshot``/``update`` frames are used only as
connection/reconnect signals to trigger replay catch-up — they no longer write
``hr.attendance`` directly.

Runtime model — a persistent daemon thread + watchdog cron:

* ``usl.websocket.service.start()`` (from Settings) or ``_ensure_running()``
  (from cron) starts a singleton daemon thread.
* The thread runs an asyncio ``websockets`` loop with exponential-backoff
  reconnect.  Each message is ingested inside its own DB cursor (never the
  request cursor), then committed.
* The 2-minute watchdog cron restarts the thread if a worker recycle killed it.

Config (``ir.config_parameter``):
    ``usl_websocket.enabled``   — bool, default ``False``
    ``usl_websocket.url``       — e.g. ``ws://127.0.0.1:8000/ws``
    ``usl_websocket.token``     — shared secret, sent as ``?token=...``
"""

from __future__ import annotations

import asyncio
import json
import logging
import threading
import time
from datetime import datetime
from urllib.parse import quote

from pytz import utc as pytz_utc

from odoo import api, models
from odoo.api import Environment
from odoo.orm.utils import SUPERUSER_ID
from odoo.sql_db import db_connect

_logger = logging.getLogger(__name__)

# ── Configuration parameter keys ────────────────────────────────────────────

PARAM_ENABLED = "usl_websocket.enabled"
PARAM_URL = "usl_websocket.url"
PARAM_TOKEN = "usl_websocket.token"
PARAM_STATUS = "usl_websocket.status"
PARAM_LAST_CONNECTED = "usl_websocket.last_connected_at"
PARAM_LAST_MESSAGE = "usl_websocket.last_message_at"
PARAM_LAST_ERROR = "usl_websocket.last_error"


class UslWebsocketService(models.AbstractModel):
    _name = "usl.websocket.service"
    _description = "WebSocket Attendance Ingestion Service"

    # ── Configuration helpers ────────────────────────────────────────────

    @api.model
    def _get_param(self, key: str, default: str = "") -> str:
        return self.env["ir.config_parameter"].sudo().get_param(key, default)

    @api.model
    def _is_enabled(self) -> bool:
        return self._get_param(PARAM_ENABLED, "False").lower() in (
            "true", "1", "yes",
        )

    @api.model
    def _get_url(self) -> str:
        return (self._get_param(PARAM_URL, "") or "").strip()

    @api.model
    def _get_token(self) -> str:
        return self._get_param(PARAM_TOKEN, "")

    @api.model
    def _is_configured(self) -> bool:
        return self._is_enabled() and bool(self._get_url()) and bool(self._get_token())

    @api.model
    def _build_ws_url(self) -> str:
        """Return the full WebSocket URI including ``?token=...`` (or empty)."""
        url = self._get_url()
        token = self._get_token()
        if not url or not token:
            return ""
        sep = "&" if "?" in url else "?"
        return f"{url}{sep}token={quote(token)}"

    # ── Employee resolution ──────────────────────────────────────────────

    @api.model
    def _resolve_by_pin(self, pin: str):
        """Map a device PIN to an ``hr.employee`` by barcode only.

        Delegates to ``attendance.sync.service._resolve_by_pin`` — the single
        canonical middleware resolver shared by the replay path (exact
        ``hr.employee.barcode`` first, then the leading-zero-stripped variant;
        never the numeric internal id, never the name).
        """
        return self.env["attendance.sync.service"]._resolve_by_pin(pin)

    # ── Message handling ─────────────────────────────────────────────────

    @api.model
    def _handle_message(self, raw_text: str):
        """Parse and ingest one WebSocket frame.

        The publisher emits three frame shapes:

        * ``{"type": "snapshot", "snapshot": …}`` — on connect/reconnect.
        * ``{"type": "event_available", "event_id": int}`` — on every NOTIFY, a
          *hint* that new raw events exist (the replay API is the authority).
        * ``{"type": "update", "trigger": …, "snapshot": …}`` — on every NOTIFY,
          the full recomputed snapshot.

        ``event_available`` triggers a raw-event replay into
        ``attendance.device.log`` (Phase 6C); ``snapshot`` triggers the same
        catch-up on (re)connect.  ``update`` is informational only — its
        ``trigger`` is logged at debug level.  Attendance persistence flows
        exclusively through the replay path (replay → device.log →
        reconciliation → hr.attendance); the ``snapshot`` payloads never write
        ``hr.attendance``.
        """
        try:
            data = json.loads(raw_text)
        except (ValueError, TypeError):
            _logger.warning("WebSocket: non-JSON message ignored")
            return
        if not isinstance(data, dict):
            return

        msg_type = data.get("type")
        if msg_type == "event_available":
            self._trigger_replay(data)
        elif msg_type == "snapshot":
            # Initial/reconnect snapshot — also catch up any raw events that
            # arrived while we were disconnected (no event_id hint on connect).
            self._trigger_replay()
        elif msg_type == "update":
            _logger.debug("WebSocket: update trigger=%s", data.get("trigger"))

    @api.model
    def _trigger_replay(self, data: dict = None):
        """Replay any missing raw middleware events into the audit log.

        Called on ``event_available`` (live) and ``snapshot`` (reconnect).  The
        notification ``event_id`` is a *hint only*: we always replay from the
        last persisted ``event_id`` (never from the hint), so coalesced/dropped
        notifications and disconnect gaps are recovered, and duplicate
        notifications stay idempotent.  When the hint is already at or behind
        the persisted position we skip the (idempotent) HTTP round-trip.
        """
        hint = None
        if isinstance(data, dict):
            try:
                hint = int(data.get("event_id"))
            except (TypeError, ValueError):
                hint = None
        sync = self.env["attendance.sync.service"]
        last = sync.last_replayed_event_id()
        if hint is not None and hint <= last:
            return  # already caught up
        # Cursor is re-derived inside replay_missing() under the advisory lock,
        # so a concurrent replay between the hint check and this call can never
        # make us re-run from a stale position.
        sync.replay_missing()

    # ── Public lifecycle (called from request/cron context) ──────────────

    @api.model
    def start(self) -> dict:
        """Start (or restart) the background client.  Returns a summary dict."""
        _WsClientThread.stop()
        if not self._is_configured():
            return {
                "status": "error",
                "message": "WebSocket not configured — enable it and set the URL "
                           "and token in Settings.",
            }
        started = _WsClientThread.ensure_running(self.env.cr.dbname)
        return {
            "status": "started" if started else "already_running",
            "message": "WebSocket client is running." if started
                       else "WebSocket client was already running.",
        }

    @api.model
    def stop(self) -> dict:
        """Stop the background client."""
        stopped = _WsClientThread.stop()
        if stopped:
            # The thread's own shutdown write is guarded (it is no longer the
            # active instance), so persist "stopped" here synchronously.
            ICP = self.env["ir.config_parameter"].sudo()
            ICP.set_param(PARAM_STATUS, "stopped")
            ICP.set_param(PARAM_LAST_ERROR, "Stopped")
        return {
            "status": "stopped" if stopped else "not_running",
            "message": "WebSocket client stopped." if stopped
                       else "WebSocket client was not running.",
        }

    @api.model
    def status(self) -> dict:
        """Return the current client status for the Settings readout."""
        return {
            "running": _WsClientThread.is_running(),
            "status": self._get_param(PARAM_STATUS, "never_started"),
            "last_connected_at": self._get_param(PARAM_LAST_CONNECTED, ""),
            "last_message_at": self._get_param(PARAM_LAST_MESSAGE, ""),
            "last_error": self._get_param(PARAM_LAST_ERROR, ""),
        }

    @api.model
    def _ensure_running(self) -> bool:
        """Start the client if configured and not already running."""
        if not self._is_configured():
            return False
        if _WsClientThread.is_running():
            return False
        return _WsClientThread.ensure_running(self.env.cr.dbname)

    @api.model
    def _cron_websocket_watchdog(self):
        """Watchdog cron: (re)start the client and catch up missed raw events.

        Two duties every 2 minutes: (1) restart the background client if a
        worker recycle killed it, and (2) replay any raw middleware events the
        live ``event_available`` trigger may have missed (disconnect gaps,
        dropped notifications, an Odoo restart).  Replay is idempotent and a
        no-op when already caught up, so this is a safety net, not a poller.
        """
        if not self._is_enabled():
            return
        if self._ensure_running():
            _logger.info("WebSocket watchdog: started client")
        else:
            _logger.debug("WebSocket watchdog: nothing to do")
        try:
            self.env["attendance.sync.service"].replay_missing()
        except Exception:
            _logger.exception("WebSocket watchdog: replay catch-up failed")


# ══════════════════════════════════════════════════════════════════════════
# Background client thread — singleton daemon running an asyncio loop
# ══════════════════════════════════════════════════════════════════════════

class _WsClientThread(threading.Thread):
    """Owns the WebSocket connection, outside Odoo's request lifecycle.

    A single daemon thread per process.  It opens its own DB cursor for every
    message (never the request cursor) and commits per message.  Status is
    written back to ``ir.config_parameter`` for the Settings readout.
    """

    _instance: "_WsClientThread | None" = None
    _lock = threading.Lock()
    # Telemetry heartbeat throttle: minimum seconds between writes of the
    # last_message_at timestamp (display-only — see _touch_heartbeat).
    # 0.0 restores per-message writes; the transaction isolation applies
    # either way.
    _HEARTBEAT_MIN_INTERVAL = 30.0

    def __init__(self, dbname: str):
        super().__init__(name="usl-websocket-client", daemon=True)
        self._dbname = dbname
        self._stop = threading.Event()
        self._last_heartbeat = 0.0

    # ── Singleton management ─────────────────────────────────────────────

    @classmethod
    def ensure_running(cls, dbname: str) -> bool:
        with cls._lock:
            if cls._instance is not None and cls._instance.is_alive():
                return False
            cls._instance = cls(dbname)
            cls._instance.start()
            return True

    @classmethod
    def stop(cls) -> bool:
        with cls._lock:
            instance = cls._instance
            cls._instance = None
        if instance is not None:
            instance._stop.set()
        return bool(instance)

    @classmethod
    def is_running(cls) -> bool:
        return bool(cls._instance is not None and cls._instance.is_alive())

    # ── DB helpers ───────────────────────────────────────────────────────

    def _open_env(self):
        """Open a fresh cursor + superuser Environment (thread-safe)."""
        conn = db_connect(self._dbname)
        cr = conn.cursor()
        env = Environment(cr, SUPERUSER_ID, {})
        return cr, env

    def _set_status(self, status: str, last_connected_at=None, error=None):
        # A superseded thread must never clobber the live thread's status
        # (e.g. after a Start/Restart, the old thread's final "stopped" write
        # must not overwrite the new thread's "connected").
        if _WsClientThread._instance is not self:
            return
        cr = None
        try:
            cr, env = self._open_env()
            ICP = env["ir.config_parameter"].sudo()
            ICP.set_param(PARAM_STATUS, status or "")
            if last_connected_at is not None:
                ICP.set_param(PARAM_LAST_CONNECTED, str(last_connected_at))
            ICP.set_param(PARAM_LAST_ERROR, str(error) if error is not None else "")
            cr.commit()
        except Exception:
            # Contention on these param rows is expected at connect/disconnect
            # bursts (every process flips status simultaneously); the status
            # self-heals on the next lifecycle event — debug, not a traceback.
            _logger.debug("WebSocket: status update skipped", exc_info=True)
            if cr is not None:
                cr.rollback()
        finally:
            if cr is not None:
                cr.close()

    def _read_ws_url(self) -> str:
        cr = None
        try:
            cr, env = self._open_env()
            service = env["usl.websocket.service"]
            if not service._is_configured():
                return ""
            return service._build_ws_url()
        except Exception:
            _logger.exception("WebSocket: failed to read configuration")
            return ""
        finally:
            if cr is not None:
                cr.close()

    # ── Ingestion ────────────────────────────────────────────────────────

    def _ingest(self, raw):
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8", errors="replace")
        cr = None
        try:
            cr, env = self._open_env()
            env["usl.websocket.service"]._handle_message(raw)
            cr.commit()
        except Exception:
            _logger.exception("WebSocket: ingest failed")
            if cr is not None:
                cr.rollback()
            # A failed ingest must not refresh the heartbeat — the legacy
            # in-transaction write rolled back with the failed txn too.
            return
        finally:
            if cr is not None:
                cr.close()
        # Heartbeat telemetry in its OWN transaction (never the ingest
        # cursor): every client thread writing the same param row inside
        # its ingest txn meant the REPEATABLE-READ loser aborted its whole
        # ingest (events + reconciliation) with a SerializationFailure.
        self._touch_heartbeat()

    def _touch_heartbeat(self):
        """Write the ``last_message_at`` telemetry in its own short txn.

        Display-only value (readers: ``status()`` and the readonly Settings
        field — nothing consumes it for logic; the replay cursor is
        ``MAX(event_id)`` over ``attendance_device_log``).  It must NEVER
        share the ingest cursor: under REPEATABLE READ an in-transaction
        retry of a SerializationFailure is deterministically doomed (fixed
        snapshot), so the timestamp gets its own transaction and simply
        drops the write on contention — another worker's fresher timestamp
        lands within seconds.  Throttled to ``_HEARTBEAT_MIN_INTERVAL`` so
        a broadcast burst does not become one row update (plus a
        stable-cache invalidation) per frame per process.
        """
        # A superseded thread must never refresh the live thread's telemetry.
        if _WsClientThread._instance is not self:
            return
        now = time.monotonic()
        if (now - self._last_heartbeat) < self._HEARTBEAT_MIN_INTERVAL:
            return
        self._last_heartbeat = now
        cr = None
        try:
            cr, env = self._open_env()
            env["ir.config_parameter"].sudo().set_param(
                PARAM_LAST_MESSAGE,
                datetime.now(pytz_utc).isoformat(),
            )
            cr.commit()
        except Exception:
            # Never propagate, never retry: a dropped timestamp is harmless
            # (another worker's fresher write wins).
            _logger.debug("WebSocket: heartbeat update skipped", exc_info=True)
            if cr is not None:
                cr.rollback()
        finally:
            if cr is not None:
                cr.close()

    # ── Main loop ────────────────────────────────────────────────────────

    def run(self):
        try:
            asyncio.run(self._run_loop())
        except Exception:
            _logger.exception("WebSocket: client loop crashed")

    async def _run_loop(self):
        backoff = 1.0
        while not self._stop.is_set():
            url = self._read_ws_url()
            if not url:
                self._set_status("disabled", None, "Not configured")
                await self._sleep(10.0)
                continue

            try:
                import websockets
            except ImportError:
                self._set_status("error", None, "websockets package not installed")
                await self._sleep(60.0)
                continue

            try:
                async with websockets.connect(
                    url, ping_interval=20, ping_timeout=20,
                ) as ws:
                    backoff = 1.0
                    self._set_status(
                        "connected",
                        datetime.now(pytz_utc).isoformat(),
                        None,
                    )
                    async for raw in ws:
                        if self._stop.is_set():
                            break
                        self._ingest(raw)
            except Exception as exc:
                self._set_status("disconnected", None, str(exc)[:500])
                _logger.warning(
                    "WebSocket: connection failed (%s); retrying in %.1fs",
                    exc, backoff,
                )

            await self._sleep(backoff)
            backoff = min(backoff * 2, 30.0)

        self._set_status("stopped", None, "Stopped")

    async def _sleep(self, seconds: float):
        """Interruptible sleep so a Stop request is honored promptly."""
        end = time.time() + seconds
        while time.time() < end and not self._stop.is_set():
            await asyncio.sleep(0.5)
