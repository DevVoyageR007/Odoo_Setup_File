"""Phase 6C — WebSocket ``event_available`` → replay → ``attendance.device.log``.

Covers the trigger wiring: a single notification, the "missed events behind the
hint" recovery, duplicate notifications, duplicate replay rows, reconnect
catch-up, replay-API outage, mid-replay failure, restart-safe cursor, unknown
PIN, raw-payload traceability, the ``event_id`` unique index, and preservation
of existing historical rows.

The replay HTTP client is patched with ``unittest.mock`` — these tests never
touch the production middleware.  The existing live snapshot → ``hr.attendance``
path is intentionally NOT exercised here (unchanged Phase 6B behaviour).
"""

import json
from datetime import datetime
from unittest.mock import patch

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_replay_trigger")
class TestReplayTrigger(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.sync = cls.env["attendance.sync.service"]
        cls.ws = cls.env["usl.websocket.service"]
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

    def _notify(self, event_id):
        return json.dumps({"type": "event_available", "event_id": event_id})

    def _page(self, events, has_more=False):
        next_cursor = events[-1]["event_id"] if events else 0
        return {"events": events, "next_cursor": next_cursor, "has_more": has_more}

    # ══════════════════════════════════════════════════════════════════════
    # Trigger wiring
    # ══════════════════════════════════════════════════════════════════════

    def test_01_single_event_available_replays_and_stores(self):
        event = self._event(3001, pin="990001")

        def fake(self_model, since, limit=100):
            self.assertEqual(since, 0)  # nothing persisted yet
            return self._page([event])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(self._notify(3001))

        log = self.env["attendance.device.log"].search([("event_id", "=", 3001)])
        self.assertEqual(len(log), 1)
        self.assertEqual(log.source, "middleware_api")
        self.assertEqual(log.employee_id, self.emp_kabir)

    def test_02_hint_ahead_of_persisted_replays_all_missing(self):
        # Odoo has event 100; middleware has 101..104.  WS hints only 104.
        self.sync.ingest_replay_event(self._event(100, pin="990001"))
        events = [self._event(i, pin="990001") for i in (101, 102, 103, 104)]

        def fake(self_model, since, limit=100):
            self.assertEqual(since, 100)  # replay from persisted, NOT from hint
            return self._page(events)

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(self._notify(104))

        stored = self.env["attendance.device.log"].search(
            [("event_id", "in", [101, 102, 103, 104])])
        self.assertEqual(len(stored), 4)
        self.assertEqual(self.sync.last_replayed_event_id(), 104)

    def test_03_duplicate_notification_no_duplicate_rows(self):
        event = self._event(3101, pin="990001")
        pages = {0: self._page([event])}

        def fake(self_model, since, limit=100):
            return pages.get(since)

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(self._notify(3101))
            self.ws._handle_message(self._notify(3101))  # debounced, no HTTP

        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 3101)]),
            1,
        )

    def test_04_replay_containing_stored_event_is_duplicate(self):
        # 3201 already persisted; a replay page returns it again.
        self.sync.ingest_replay_event(self._event(3201, pin="990001"))

        def fake(self_model, since, limit=100):
            return self._page([self._event(3201, pin="990001")])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            result = self.sync.replay_missing(since=0)  # force the duplicate path

        self.assertEqual(result["duplicates"], 1)
        self.assertEqual(result["stored"], 0)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 3201)]),
            1,
        )

    def test_05_reconnect_replays_missing_events(self):
        # Odoo was at 100 when it disconnected; 101..104 arrived meanwhile.
        self.sync.ingest_replay_event(self._event(100, pin="990001"))
        events = [self._event(i, pin="990001") for i in (101, 102, 103, 104)]

        def fake(self_model, since, limit=100):
            self.assertEqual(since, 100)
            return self._page(events)

        # On reconnect the publisher sends a `snapshot` frame (no event_id).
        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(json.dumps({"type": "snapshot", "snapshot": []}))

        self.assertEqual(
            self.env["attendance.device.log"].search_count(
                [("event_id", "in", [101, 102, 103, 104])]),
            4,
        )
        self.assertEqual(self.sync.last_replayed_event_id(), 104)

    def test_06_replay_unavailable_no_cursor_advance(self):
        self.sync.ingest_replay_event(self._event(100, pin="990001"))

        def unavailable(self_model, since, limit=100):
            return None  # middleware down

        with patch.object(type(self.sync), "_fetch_replay_page", unavailable):
            self.ws._handle_message(self._notify(105))

        # Nothing advanced, nothing lost, still retryable.
        self.assertEqual(self.sync.last_replayed_event_id(), 100)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", ">", 100)]),
            0,
        )

        # A later successful trigger recovers everything.
        events = [self._event(i, pin="990001") for i in (101, 102, 103, 104, 105)]

        def ok(self_model, since, limit=100):
            return self._page(events)

        with patch.object(type(self.sync), "_fetch_replay_page", ok):
            self.ws._handle_message(self._notify(105))

        self.assertEqual(self.sync.last_replayed_event_id(), 105)
        self.assertEqual(
            self.env["attendance.device.log"].search_count(
                [("event_id", "in", [101, 102, 103, 104, 105])]),
            5,
        )

    def test_07_mid_replay_failure_does_not_advance_past_failed(self):
        valid = [self._event(101, pin="990001"), self._event(102, pin="990002")]
        bad = {"event_id": 103, "pin": "990003"}  # missing event_time

        def fake(self_model, since, limit=100):
            return self._page(valid + [bad])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            result = self.sync.replay_missing(since=0)

        self.assertEqual(result["stored"], 2)
        self.assertEqual(result["failed"], 1)
        self.assertEqual(
            self.env["attendance.device.log"].search_count(
                [("event_id", "in", [101, 102])]),
            2,
        )
        self.assertEqual(
            self.env["attendance.device.log"].search_count([("event_id", "=", 103)]),
            0,
        )
        self.assertEqual(self.sync.last_replayed_event_id(), 102)

    def test_08_cursor_derived_from_persisted_rows_survives_restart(self):
        # Persist out of order — the cursor is MAX(event_id), not a counter.
        self.sync.ingest_replay_event(self._event(100, pin="990001"))
        self.sync.ingest_replay_event(self._event(103, pin="990002"))
        self.assertEqual(self.sync.last_replayed_event_id(), 103)

        # A fresh call (as after an Odoo restart) derives the same position
        # purely from the DB and finds nothing new.
        def fake(self_model, since, limit=100):
            self.assertEqual(since, 103)
            return self._page([])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            result = self.sync.replay_missing()

        self.assertEqual(result["stored"], 0)
        self.assertEqual(result["cursor"], 103)

    def test_09_unknown_pin_stored_without_employee(self):
        event = self._event(3301, pin="99999")

        def fake(self_model, since, limit=100):
            return self._page([event])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(self._notify(3301))

        log = self.env["attendance.device.log"].search([("event_id", "=", 3301)])
        self.assertEqual(len(log), 1)
        self.assertFalse(log.employee_id)
        self.assertEqual(log.employee_code, "99999")

    def test_10_raw_payload_preserved(self):
        event = self._event(3401, pin="990001", event_name="Normal Verify Open")

        def fake(self_model, since, limit=100):
            return self._page([event])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(self._notify(3401))

        log = self.env["attendance.device.log"].search([("event_id", "=", 3401)])
        payload = json.loads(log.raw_payload)
        self.assertEqual(payload["event_name"], "Normal Verify Open")
        self.assertEqual(payload["reader_name"], "10.11.0.233-1-Out")
        self.assertEqual(payload["raw_response"], event["raw_response"])

    def test_11_event_id_unique_index_prevents_duplicate(self):
        self.env.cr.execute(
            "SELECT 1 FROM pg_indexes"
            " WHERE tablename = 'attendance_device_log'"
            "   AND indexname = 'attendance_device_log_event_id_unique_idx'"
        )
        self.assertTrue(self.env.cr.fetchone())

        self.sync.ingest_replay_event(self._event(3501, pin="990001"))
        with self.env.cr.savepoint():
            with self.assertRaises(Exception):
                self.env["attendance.device.log"].sudo().create({
                    "transaction_id": "evt-3501-dup", "device_id": "D",
                    "punch_time": datetime(2026, 8, 13, 9, 0),
                    "source": "middleware_api", "event_id": 3501,
                })

    def test_12_existing_historical_rows_unchanged(self):
        Log = self.env["attendance.device.log"]
        before_total = Log.search_count([("source", "=", "middleware_api")])
        before_null = Log.search_count(
            [("source", "=", "middleware_api"), ("event_id", "=", False)])

        event = self._event(3601, pin="990001")

        def fake(self_model, since, limit=100):
            return self._page([event])

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            self.ws._handle_message(self._notify(3601))

        # Legacy rows (all NULL event_id) are untouched; only one new row added.
        self.assertEqual(
            Log.search_count(
                [("source", "=", "middleware_api"), ("event_id", "=", False)]),
            before_null,
        )
        self.assertEqual(
            Log.search_count([("source", "=", "middleware_api")]), before_total + 1)
        self.assertEqual(Log.search_count([("event_id", "=", 3601)]), 1)
