"""Phase 6D-C — TODAY live attendance migration.

Guarantees under test:

  - The canonical chain works end-to-end for TODAY: replay event →
    ``attendance.device.log`` → ``attendance.reconciliation`` →
    ``hr.attendance`` (a *provisional* record with no ``finalization_date``).
  - ``reconcile_live`` is targeted (affected employee × today) and idempotent.
  - Live settlement semantics match the historical rule: first punch →
    check_in, last punch → check_out, break always 0 (the break derivation
    was removed), a lone punch stays open.
  - An unknown PIN keeps a raw ``attendance.device.log`` row with
    ``employee_id`` unset and never fabricates attendance.
  - The ``event_id`` unique index makes duplicate/replay ingestion idempotent.
  - Partial replay failure (one bad event) does not discard the good ones.
  - A finalized historical record is never overwritten by the live path.
  - Timezone boundaries (00:00 / 23:59 / pre-06:00 Dhaka) are respected.
"""

from datetime import date, datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_live_reconciliation")
class TestLiveReconciliation(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Isolate from pre-existing rows in the shared test DB.
        cls.env["hr.attendance"].sudo().search([]).unlink()
        cls.env["attendance.device.log"].sudo().search([]).unlink()
        # Hermetic: disable the replay middleware so ``replay_since`` (and any
        # message-triggered replay) is a no-op instead of hitting the network.
        ICP = cls.env["ir.config_parameter"].sudo()
        ICP.set_param("usl_websocket.url", "")
        ICP.set_param("usl_websocket.replay_url", "")
        ICP.set_param("usl_websocket.token", "")

        cls.company = cls.env.ref("base.main_company")

        cls.calendar = cls.env["resource.calendar"].create({
            "name": "BD Live Calendar (09:00-18:00)",
            "company_id": cls.company.id,
            "tz": "Asia/Dhaka",
            "hours_per_day": 9.0,
        })
        for dayofweek in ("0", "1", "2", "3", "4", "5", "6"):
            cls.env["resource.calendar.attendance"].create({
                "name": "BD Work",
                "calendar_id": cls.calendar.id,
                "dayofweek": dayofweek,
                "hour_from": 9.0,
                "hour_to": 18.0,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar.id

        cls.emp = cls.env["hr.employee"].create({
            "name": "Live Recon Emp", "barcode": "990001",
            "company_id": cls.company.id,
        })
        cls.emp_b = cls.env["hr.employee"].create({
            "name": "Live Recon Emp B", "barcode": "990002",
            "company_id": cls.company.id,
        })

        cls.sync = cls.env["attendance.sync.service"]
        cls.recon = cls.env["attendance.reconciliation"]
        cls.fin = cls.env["usl.attendance.finalization.service"]

    # ── Helpers ───────────────────────────────────────────────────────────

    def _dhaka_now(self):
        return datetime.now(pytz_timezone("Asia/Dhaka"))

    def _today(self, now=None):
        return self.fin._local_today(self.company, now)

    def _utc(self, d, hh, mm):
        """Naive UTC datetime from an Asia/Dhaka wall-clock time on date *d*."""
        local = pytz_timezone("Asia/Dhaka").localize(
            datetime(d.year, d.month, d.day, hh, mm))
        return local.astimezone(pytz_utc).replace(tzinfo=None)

    def _event(self, event_id, pin, utc_naive):
        """Build a middleware replay event whose ``event_time`` is ISO UTC."""
        return {
            "event_id": event_id,
            "pin": pin,
            "name": "Live Recon Emp",
            "last_name": "",
            "area": "STBL-HQ",
            "event_time": utc_naive.isoformat() + "+00:00",
            "event_name": "Normal Verify Open",
            "event_point": "10.11.0.233-1",
            "reader_name": "10.11.0.233-1-Out",
            "device_name": "Ground Floor",
            "device_sn": "DEV-LIVE",
            "verify_mode": "Face",
            "raw_response": "{}",
        }

    def _ingest(self, event_id, pin, hh, mm, d=None):
        """Ingest one replay event at ``hh:mm`` Dhaka on *d* (default today)."""
        d = d or self._today()
        return self.sync.ingest_replay_event(
            self._event(event_id, pin, self._utc(d, hh, mm)))

    def _provisional(self, emp):
        """Return provisional (non-finalized) hr.attendance records for *emp*."""
        return self.env["hr.attendance"].search([
            ("employee_id", "=", emp.id),
            ("finalization_date", "=", False),
        ])

    # ══════════════════════════════════════════════════════════════════════
    # End-to-end live chain
    # ══════════════════════════════════════════════════════════════════════

    def test_01_replay_to_live_provisional_attendance(self):
        """Replay events → device.log → reconciliation → ONE provisional
        ``hr.attendance`` (no ``finalization_date``) with correct IN/OUT."""
        today = self._today()
        r_in = self._ingest(5001, "990001", 9, 0, d=today)
        r_out = self._ingest(5002, "990001", 18, 0, d=today)
        self.assertEqual(r_in["status"], "stored")
        self.assertEqual(r_out["status"], "stored")

        # 1. device.log rows exist with employee mapped.
        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [5001, 5002]),
        ])
        self.assertEqual(len(logs), 2)
        self.assertEqual(logs.mapped("employee_id"), self.emp)

        # 2. the replay → reconciliation wiring settles a provisional record.
        n = self.sync._reconcile_live_events([r_in, r_out])
        self.assertEqual(n, 1)

        rec = self._provisional(self.emp)
        self.assertEqual(len(rec), 1)
        self.assertFalse(rec.finalization_date)
        self.assertEqual(rec.check_in, self._utc(today, 9, 0))
        self.assertEqual(rec.check_out, self._utc(today, 18, 0))
        # 3. calculation engine consistent.
        self.assertEqual(rec.worked_hours, 9.0)
        self.assertEqual(rec.break_minutes, 0)

    def test_02_reconcile_live_idempotent(self):
        """Running live reconciliation twice creates no duplicate."""
        now = self._dhaka_now()
        today = self._today(now)
        self._ingest(5101, "990001", 9, 0, d=today)
        self._ingest(5102, "990001", 18, 0, d=today)

        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [5101, 5102]),
        ])
        self.recon.reconcile_live(logs, now=now)
        self.recon.reconcile_live(logs, now=now)

        self.assertEqual(len(self._provisional(self.emp)), 1)

    def test_03_multiple_punches_first_in_last_out(self):
        """Three punches → check_in = first, check_out = last."""
        now = self._dhaka_now()
        today = self._today(now)
        for eid, hh, mm in ((5201, 9, 0), (5202, 12, 0), (5203, 18, 0)):
            self._ingest(eid, "990001", hh, mm, d=today)

        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [5201, 5202, 5203]),
        ])
        self.recon.reconcile_live(logs, now=now)

        rec = self._provisional(self.emp)
        self.assertEqual(len(rec), 1)
        self.assertEqual(rec.check_in, self._utc(today, 9, 0))
        self.assertEqual(rec.check_out, self._utc(today, 18, 0))

    # ══════════════════════════════════════════════════════════════════════
    # Unknown PIN / duplicate / partial failure
    # ══════════════════════════════════════════════════════════════════════

    def test_04_unknown_pin_kept_unmatched(self):
        """Unknown PIN → raw device.log kept with employee_id unset, no
        ``hr.attendance``, never mapped to a random employee."""
        today = self._today()
        r = self._ingest(5301, "999999", 9, 0, d=today)
        self.assertEqual(r["status"], "stored")

        log = self.env["attendance.device.log"].search([
            ("event_id", "=", 5301),
        ])
        self.assertEqual(log.employee_code, "999999")
        self.assertFalse(log.employee_id)

        self.sync._reconcile_live_events([r])
        self.assertEqual(self.env["hr.attendance"].search_count([]), 0)

    def test_05_duplicate_event_id_one_log(self):
        """Same event_id twice → one device.log, one attendance."""
        today = self._today()
        first = self._ingest(5401, "990001", 9, 0, d=today)
        second = self.sync.ingest_replay_event(
            self._event(5401, "990001", self._utc(today, 9, 0)))

        self.assertEqual(first["status"], "stored")
        self.assertEqual(second["status"], "duplicate")
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 5401)]),
            1,
        )

        self.sync._reconcile_live_events([first, second])
        self.assertEqual(len(self._provisional(self.emp)), 1)

    def test_06_partial_replay_failure_keeps_good_events(self):
        """One invalid event (bad event_time) fails while 101/102 persist."""
        today = self._today()
        good1 = self._event(5501, "990001", self._utc(today, 9, 0))
        good2 = self._event(5502, "990001", self._utc(today, 18, 0))
        bad = dict(good2, event_id=5503, event_time="not-a-datetime")

        summary = self.sync.ingest_replay_events([good1, good2, bad])

        self.assertEqual(summary["stored"], 2)
        self.assertEqual(summary["failed"], 1)
        self.assertEqual(summary["duplicates"], 0)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 5501)]), 1)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 5502)]), 1)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 5503)]), 0)
        # The failed event's status is recorded, nothing silently discarded.
        self.assertEqual(summary["results"][2]["status"], "failed")

    # ══════════════════════════════════════════════════════════════════════
    # Live semantics match the historical rule
    # ══════════════════════════════════════════════════════════════════════

    def test_07_break_heuristic_live(self):
        """IN/x/x/OUT (untyped) → break 0 (derivation removed), 9h worked (live)."""
        now = self._dhaka_now()
        today = self._today(now)
        for eid, hh, mm in ((5601, 9, 0), (5602, 13, 0),
                            (5603, 14, 0), (5604, 18, 0)):
            self._ingest(eid, "990001", hh, mm, d=today)

        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [5601, 5602, 5603, 5604]),
        ])
        self.recon.reconcile_live(logs, now=now)

        rec = self._provisional(self.emp)
        self.assertEqual(len(rec), 1)
        self.assertEqual(rec.break_minutes, 0)
        self.assertEqual(rec.worked_hours, 9.0)

    def test_08_missing_checkout_not_fabricated(self):
        """A lone punch → open record, no invented check_out."""
        now = self._dhaka_now()
        today = self._today(now)
        self._ingest(5701, "990001", 9, 0, d=today)

        logs = self.env["attendance.device.log"].search([("event_id", "=", 5701)])
        self.recon.reconcile_live(logs, now=now)

        rec = self._provisional(self.emp)
        self.assertEqual(len(rec), 1)
        self.assertEqual(rec.check_in, self._utc(today, 9, 0))
        self.assertFalse(rec.check_out)

    # ══════════════════════════════════════════════════════════════════════
    # Historical isolation
    # ══════════════════════════════════════════════════════════════════════

    def test_09_historical_finalized_not_touched(self):
        """TODAY reconciliation never overwrites a finalized historical record."""
        now = self._dhaka_now()
        today = self._today(now)
        yesterday = today - timedelta(days=1)
        hist_in = self._utc(yesterday, 9, 0)
        hist_out = self._utc(yesterday, 18, 0)
        hist = self.env["hr.attendance"].with_context(
            _usl_finalization=True).create({
                "employee_id": self.emp.id,
                "check_in": hist_in,
                "check_out": hist_out,
                "finalization_date": yesterday,
            })

        self._ingest(5801, "990001", 9, 0, d=today)
        self._ingest(5802, "990001", 18, 0, d=today)
        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [5801, 5802]),
        ])
        self.recon.reconcile_live(logs, now=now)

        # Historical record unchanged.
        self.assertEqual(hist.finalization_date, yesterday)
        self.assertEqual(hist.check_in, hist_in)
        self.assertEqual(hist.check_out, hist_out)
        # Today's provisional record exists separately.
        self.assertEqual(len(self._provisional(self.emp)), 1)

    def test_10_historical_event_not_reconciled_live(self):
        """A *yesterday* event is not settled by the TODAY live path."""
        now = self._dhaka_now()
        today = self._today(now)
        yesterday = today - timedelta(days=1)
        self._ingest(5901, "990001", 9, 0, d=yesterday)

        logs = self.env["attendance.device.log"].search([("event_id", "=", 5901)])
        n = self.recon.reconcile_live(logs, now=now)

        self.assertEqual(n, 0)
        self.assertEqual(self.env["hr.attendance"].search_count([]), 0)

    # ══════════════════════════════════════════════════════════════════════
    # Timezone boundaries
    # ══════════════════════════════════════════════════════════════════════

    def test_11_timezone_midnight_boundaries(self):
        """00:00 and 23:59 Dhaka punches both fall in today's local window."""
        now = self._dhaka_now()
        today = self._today(now)
        self._ingest(6001, "990001", 0, 0, d=today)     # 00:00 Dhaka
        self._ingest(6002, "990001", 23, 59, d=today)   # 23:59 Dhaka

        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [6001, 6002]),
        ])
        self.recon.reconcile_live(logs, now=now)

        rec = self._provisional(self.emp)
        self.assertEqual(len(rec), 1)
        self.assertEqual(rec.check_in, self._utc(today, 0, 0))
        self.assertEqual(rec.check_out, self._utc(today, 23, 59))

    def test_12_pre_6am_punch_is_checkin(self):
        """The canonical rule uses first-punch → check_in (no 06:00 filter).

        Documents the deliberate semantic change: the old live snapshot SQL
        dropped pre-06:00 punches from ``first_entry``; the canonical
        reconciliation path treats the earliest punch as check_in, aligning
        live TODAY with the existing historical semantics.
        """
        now = self._dhaka_now()
        today = self._today(now)
        self._ingest(6101, "990001", 5, 30, d=today)    # pre-06:00
        self._ingest(6102, "990001", 18, 0, d=today)

        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [6101, 6102]),
        ])
        self.recon.reconcile_live(logs, now=now)

        rec = self._provisional(self.emp)
        self.assertEqual(len(rec), 1)
        self.assertEqual(rec.check_in, self._utc(today, 5, 30))
        self.assertEqual(rec.check_out, self._utc(today, 18, 0))

    # ══════════════════════════════════════════════════════════════════════
    # Targeted reconciliation + replay unavailable
    # ══════════════════════════════════════════════════════════════════════

    def test_13_reconcile_live_targeted_not_company_wide(self):
        """Only affected employees are reconciled; others untouched."""
        now = self._dhaka_now()
        today = self._today(now)
        self._ingest(6201, "990001", 9, 0, d=today)
        self._ingest(6202, "990001", 18, 0, d=today)

        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [6201, 6202]),
        ])
        n = self.recon.reconcile_live(logs, now=now)

        self.assertEqual(n, 1)
        self.assertEqual(len(self._provisional(self.emp)), 1)
        self.assertEqual(len(self._provisional(self.emp_b)), 0)

    def test_14_replay_unavailable_no_cursor_advance(self):
        """With no replay API configured, ``replay_since`` stores nothing and
        does not advance the cursor (raw events are never lost)."""
        result = self.sync.replay_since(since=0, limit=100)
        self.assertEqual(result["cursor"], 0)
        self.assertEqual(result["stored"], 0)
        self.assertEqual(result["failed"], 0)
        self.assertEqual(self.env["attendance.device.log"].search_count([]), 0)
