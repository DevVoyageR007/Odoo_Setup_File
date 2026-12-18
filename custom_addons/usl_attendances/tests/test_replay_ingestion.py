"""Phase 6B — middleware replay → ``attendance.device.log`` ingestion.

Covers the raw replay ingestion foundation: field mapping, verification-mode
mapping, employee resolution, UTC normalization, raw-payload preservation,
idempotent duplicate handling, batch ingestion, pagination, partial failure,
and the ``event_id`` unique-index database invariant.

The WebSocket trigger / live path is intentionally NOT exercised here
(Phase 6C/6D).
"""

import json
from datetime import datetime
from unittest.mock import patch

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_replay_ingestion")
class TestReplayIngestion(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.svc = cls.env["attendance.sync.service"]
        cls.emp_kabir = cls.env["hr.employee"].create({
            "name": "Md. Kabir", "barcode": "990001",
        })
        cls.emp_mamun = cls.env["hr.employee"].create({
            "name": "MAMUN HAWLADER", "barcode": "990002",
        })

    # ── helpers ──────────────────────────────────────────────────────────

    def _event(self, event_id, pin="990001", event_time="2026-08-13T09:05:00+00:00",
               verify_mode="Face", device_sn="CQUG231360564", **overrides):
        """Build one middleware replay event matching the replay API shape."""
        event = {
            "event_id": event_id,
            "pin": pin,
            "name": "Md. Kabir",
            "last_name": "",
            "area": "STBL-HQ",
            "event_time": event_time,
            "event_name": "Normal Verify Open",
            "event_point": "10.11.0.233-1",
            "reader_name": "10.11.0.233-1-Out",
            "device_name": "Ground Floor",
            "device_sn": device_sn,
            "verify_mode": verify_mode,
            "raw_response": '{"eventTime":"2026-08-13 15:05:00","pin":"990001"}',
        }
        event.update(overrides)
        return event

    # ── 1. field mapping ─────────────────────────────────────────────────

    def test_01_exact_replay_mapping(self):
        res = self.svc.ingest_replay_event(self._event(1234))
        self.assertEqual(res["status"], "stored")
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertEqual(log.event_id, 1234)
        self.assertEqual(log.employee_code, "990001")
        self.assertEqual(log.punch_time, datetime(2026, 8, 13, 9, 5, 0))
        self.assertEqual(log.device_id, "CQUG231360564")
        self.assertEqual(log.device_name, "Ground Floor")
        self.assertEqual(log.source, "middleware_api")
        self.assertEqual(log.punch_type, "check_in")
        self.assertEqual(log.verification_type, "face")
        self.assertEqual(log.transaction_id, "evt-1234")
        self.assertTrue(log.raw_payload)
        self.assertEqual(log.employee_id, self.emp_kabir)

    # ── 2/3. verification mapping ────────────────────────────────────────

    def test_02_verification_mapping(self):
        cases = {
            "Face": "face",
            "face": "face",
            "Only Fingerprint": "fingerprint",
            "Fingerprint": "fingerprint",
            "Card": "card",
            "Password": "password",
            "RFID": "rfid",
            "Palm": "palm",
        }
        for raw, expected in cases.items():
            self.assertEqual(
                self.svc._verify_mode_to_selection(raw), expected, raw)

        # the mapped value is stored on the row
        res = self.svc.ingest_replay_event(
            self._event(1301, verify_mode="Only Fingerprint"))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertEqual(log.verification_type, "fingerprint")

    def test_03_unknown_verification_mode(self):
        self.assertFalse(self.svc._verify_mode_to_selection("Other"))
        self.assertFalse(self.svc._verify_mode_to_selection(""))
        self.assertFalse(self.svc._verify_mode_to_selection(None))
        self.assertFalse(self.svc._verify_mode_to_selection("Nonsense"))
        res = self.svc.ingest_replay_event(self._event(1302, verify_mode="Other"))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertFalse(log.verification_type)

    # ── 4/5/6/7. employee resolution ─────────────────────────────────────

    def test_04_exact_barcode_resolution(self):
        res = self.svc.ingest_replay_event(self._event(1401, pin="990001"))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertEqual(log.employee_id, self.emp_kabir)

    def test_05_leading_zero_resolution(self):
        res = self.svc.ingest_replay_event(self._event(1402, pin="0990001"))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertEqual(log.employee_id, self.emp_kabir)

    def test_06_unknown_pin_no_random_employee(self):
        res = self.svc.ingest_replay_event(self._event(1403, pin="99999"))
        self.assertEqual(res["status"], "stored")  # still traceable
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertFalse(log.employee_id)
        self.assertEqual(log.employee_code, "99999")

    def test_07_name_never_used(self):
        res = self.svc.ingest_replay_event(self._event(1404, pin="MAMUN HAWLADER"))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertFalse(log.employee_id)

    # ── 8/9. idempotency ─────────────────────────────────────────────────

    def test_08_duplicate_event_id(self):
        event = self._event(1501)
        first = self.svc.ingest_replay_event(event)
        second = self.svc.ingest_replay_event(event)
        self.assertEqual(first["status"], "stored")
        self.assertEqual(second["status"], "duplicate")
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 1501)]),
            1,
        )

    def test_09_null_event_id_legacy_rows_ok(self):
        Log = self.env["attendance.device.log"]
        a = Log.create({
            "transaction_id": "legacy-a", "device_id": "D",
            "punch_time": datetime(2026, 8, 13, 9, 0), "source": "middleware_api",
        })
        b = Log.create({
            "transaction_id": "legacy-b", "device_id": "D",
            "punch_time": datetime(2026, 8, 13, 9, 5), "source": "middleware_api",
        })
        self.assertFalse(a.event_id)
        self.assertFalse(b.event_id)
        self.assertEqual(Log.search_count([("id", "in", (a.id, b.id))]), 2)

    # ── 10. UTC datetime ─────────────────────────────────────────────────

    def test_10_utc_datetime(self):
        res = self.svc.ingest_replay_event(
            self._event(1601, event_time="2026-08-13T09:05:00+00:00"))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        self.assertEqual(log.punch_time, datetime(2026, 8, 13, 9, 5, 0))

        # a non-UTC offset normalizes to naive UTC, never server-local
        res2 = self.svc.ingest_replay_event(
            self._event(1602, event_time="2026-08-13T14:05:00+05:00"))
        log2 = self.env["attendance.device.log"].browse(res2["log_id"])
        self.assertEqual(log2.punch_time, datetime(2026, 8, 13, 9, 5, 0))

        # garbage → None
        self.assertIsNone(self.svc._replay_dt_to_utc("not-a-date"))
        self.assertIsNone(self.svc._replay_dt_to_utc(""))

    # ── 11. raw payload preservation ─────────────────────────────────────

    def test_11_raw_payload_preserved(self):
        res = self.svc.ingest_replay_event(self._event(1701))
        log = self.env["attendance.device.log"].browse(res["log_id"])
        payload = json.loads(log.raw_payload)
        for key in ("event_id", "pin", "name", "last_name", "area", "event_time",
                    "event_name", "event_point", "reader_name", "device_name",
                    "device_sn", "verify_mode", "raw_response"):
            self.assertIn(key, payload)
        self.assertEqual(payload["reader_name"], "10.11.0.233-1-Out")

    # ── 12. batch ingestion ──────────────────────────────────────────────

    def test_12_batch_ingestion(self):
        events = [
            self._event(1801, pin="990001"),
            self._event(1802, pin="990002"),
            self._event(1803, pin="990003"),
        ]
        result = self.svc.ingest_replay_events(events)
        self.assertEqual(result["stored"], 3)
        self.assertEqual(result["duplicates"], 0)
        self.assertEqual(result["failed"], 0)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([
                ("event_id", "in", [1801, 1802, 1803]),
            ]),
            3,
        )

    # ── 13. pagination ───────────────────────────────────────────────────

    def test_13_pagination(self):
        svc = self.env["attendance.sync.service"]
        e1 = self._event(1901, pin="990001")
        e2 = self._event(1902, pin="990002")
        e3 = self._event(1903, pin="990003")
        pages = {
            0: {"events": [e1, e2], "next_cursor": 1902, "has_more": True},
            1902: {"events": [e3], "next_cursor": 1903, "has_more": False},
        }

        def fake(self_model, since, limit=100):
            return pages.get(since)

        with patch.object(type(svc), "_fetch_replay_page", fake):
            result = svc.replay_since(since=0, limit=100)
        self.assertEqual(result["stored"], 3)
        self.assertEqual(result["duplicates"], 0)
        self.assertEqual(result["failed"], 0)
        self.assertEqual(result["cursor"], 1903)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([
                ("event_id", "in", [1901, 1902, 1903]),
            ]),
            3,
        )

    # ── 14. partial failure ──────────────────────────────────────────────

    def test_14_partial_failure(self):
        good = self._event(2001, pin="990001")
        bad = {"event_id": 2002, "pin": "990001"}  # no event_time
        good2 = self._event(2003, pin="990002")
        result = self.svc.ingest_replay_events([good, bad, good2])
        self.assertEqual(result["stored"], 2)
        self.assertEqual(result["failed"], 1)
        self.assertEqual(result["duplicates"], 0)
        # the malformed event is reported, not silently swallowed
        failed = [r for r in result["results"] if r["status"] == "failed"]
        self.assertEqual(len(failed), 1)
        self.assertEqual(failed[0]["event_id"], 2002)
        self.assertIn("event_time", failed[0]["error"])
        # the valid events were still stored
        self.assertEqual(
            self.env["attendance.device.log"].search_count([
                ("event_id", "in", [2001, 2003]),
            ]),
            2,
        )

    # ── 15. database invariant ───────────────────────────────────────────

    def test_15_db_invariant(self):
        self.env.cr.execute("""
            SELECT 1 FROM pg_indexes
            WHERE tablename = 'attendance_device_log'
              AND indexname = 'attendance_device_log_event_id_unique_idx'
        """)
        self.assertTrue(self.env.cr.fetchone())
