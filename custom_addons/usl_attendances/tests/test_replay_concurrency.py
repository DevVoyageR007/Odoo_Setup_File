"""Phase 6E — replay concurrency + cursor-safety tests.

Verifies the two replay hardening guarantees:

1. **Fail-fast cursor** — a mid-batch event that fails must never let
   ``MAX(attendance.device.log.event_id)`` (the recovery cursor) jump over the
   failed event.  Later events in the same page are NOT stored, so a later
   retry re-attempts the failed event (and everything after it).

2. **Advisory-lock serialization** — the WebSocket trigger and the watchdog
   cron (or two Odoo workers) can never run overlapping replays.  Replay is
   guarded by a transaction-scoped PostgreSQL advisory lock that releases
   automatically on commit/rollback.

The replay HTTP client is patched with ``unittest.mock`` — no middleware is
touched.  Cross-connection lock behaviour is exercised with a second raw DB
cursor.  Event ids are chosen from a base far above any middleware ``event_id``
already persisted in the test database, so the assertions never collide with
pre-existing rows.
"""

from unittest.mock import patch

from odoo import sql_db
from odoo.tests import common, tagged

from odoo.addons.usl_attendances.models.attendance_device_log import (
    _REPLAY_ADVISORY_LOCK_KEY,
)


@tagged("post_install", "-at_install", "usl_replay_concurrency")
class TestReplayConcurrency(common.TransactionCase):

    # Base for synthetic event ids — well above any middleware ``zkteco_events.id``
    # already present in the test DB, so ``ingest_replay_event`` stores (never
    # collides with a pre-existing row) regardless of DB state.
    BASE = 9_000_000

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.sync = cls.env["attendance.sync.service"]
        cls.emp = cls.env["hr.employee"].create({
            "name": "Concurrency Employee", "barcode": "880001",
        })

    # ── helpers ──────────────────────────────────────────────────────────

    def _event(self, event_id, pin="880001",
               event_time="2026-08-13T09:05:00+00:00", **overrides):
        """Build one middleware replay event matching the replay API shape."""
        event = {
            "event_id": event_id,
            "pin": pin,
            "name": "Concurrency Employee",
            "last_name": "",
            "area": "STBL-HQ",
            "event_time": event_time,
            "event_name": "Normal Verify Open",
            "event_point": "10.11.0.233-1",
            "reader_name": "10.11.0.233-1-Out",
            "device_name": "Ground Floor",
            "device_sn": "CQUG231360564",
            "verify_mode": "Face",
            "raw_response": "{}",
        }
        event.update(overrides)
        return event

    def _page(self, events, has_more=False):
        return {
            "events": events,
            "next_cursor": events[-1]["event_id"] if events else 0,
            "has_more": has_more,
        }

    # ── 1. Fail-fast cursor (the MAX(event_id) skip bug) ──────────────────

    def test_01_mid_batch_failure_does_not_skip_failed_event(self):
        # Page is [B+1, B+2, badB+3, B+4, B+5].  Without fail-fast, B+4/B+5
        # would be stored and MAX(event_id) would become B+5, permanently
        # skipping the failed B+3.  Fail-fast must store nothing after B+3.
        b = self.BASE
        events = [
            self._event(b + 1),
            self._event(b + 2),
            {"event_id": b + 3, "pin": "880001"},  # missing event_time → fails
            self._event(b + 4),
            self._event(b + 5),
        ]

        def fake(self_model, since, limit=100):
            self.assertEqual(since, 0)
            return self._page(events)

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            result = self.sync.replay_since(since=0)

        self.assertEqual(result["stored"], 2)
        self.assertEqual(result["failed"], 1)
        self.assertEqual(result["cursor"], b + 2)
        Log = self.env["attendance.device.log"]
        self.assertEqual(Log.search_count([("event_id", "=", b + 3)]), 0)
        self.assertEqual(Log.search_count([("event_id", "=", b + 4)]), 0)
        self.assertEqual(Log.search_count([("event_id", "=", b + 5)]), 0)
        self.assertEqual(self.sync.last_replayed_event_id(), b + 2)

    def test_02_retry_after_failure_stores_103_104_105(self):
        # After the malformed event is fixed, a retry from the (blocked) cursor
        # stores the remaining events in order — the failed event is recovered,
        # not skipped.
        b = self.BASE
        self.sync.ingest_replay_event(self._event(b + 1))
        self.sync.ingest_replay_event(self._event(b + 2))
        fixed = [self._event(b + 3), self._event(b + 4), self._event(b + 5)]

        def fake(self_model, since, limit=100):
            self.assertEqual(since, b + 2)
            return self._page(fixed)

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            result = self.sync.replay_since(since=b + 2)

        self.assertEqual(result["stored"], 3)
        self.assertEqual(result["cursor"], b + 5)
        Log = self.env["attendance.device.log"]
        self.assertEqual(
            Log.search_count([("event_id", "in", [b + 3, b + 4, b + 5])]), 3)

    def test_03_replay_same_range_twice_no_duplicate_event_id(self):
        # A second replay of the same range is idempotent — the event_id unique
        # index + duplicate pre-check keep exactly one raw row per event.
        b = self.BASE
        events = [self._event(b + 201), self._event(b + 202), self._event(b + 203)]
        pages = {0: self._page(events)}

        def fake(self_model, since, limit=100):
            return pages.get(since)

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            first = self.sync.replay_since(since=0)
            second = self.sync.replay_since(since=0)

        self.assertEqual(first["stored"], 3)
        self.assertEqual(second["duplicates"], 3)
        Log = self.env["attendance.device.log"]
        for eid in (b + 201, b + 202, b + 203):
            self.assertEqual(Log.search_count([("event_id", "=", eid)]), 1)

    # ── 2. Advisory-lock serialization ────────────────────────────────────

    def test_04_advisory_lock_serializes_across_connections(self):
        dbname = self.env.cr.dbname
        conn_a = sql_db.db_connect(dbname)
        conn_b = sql_db.db_connect(dbname)
        cr_a = conn_a.cursor()
        cr_b = conn_b.cursor()
        try:
            cr_a.execute(
                "SELECT pg_try_advisory_xact_lock(%s)",
                (_REPLAY_ADVISORY_LOCK_KEY,),
            )
            self.assertTrue(cr_a.fetchone()[0])
            cr_b.execute(
                "SELECT pg_try_advisory_xact_lock(%s)",
                (_REPLAY_ADVISORY_LOCK_KEY,),
            )
            self.assertFalse(cr_b.fetchone()[0])  # held by connection A
        finally:
            cr_a.rollback()
            cr_b.rollback()
            cr_a.close()
            cr_b.close()

        # After A releases, B can acquire.
        cr_b2 = conn_b.cursor()
        try:
            cr_b2.execute(
                "SELECT pg_try_advisory_xact_lock(%s)",
                (_REPLAY_ADVISORY_LOCK_KEY,),
            )
            self.assertTrue(cr_b2.fetchone()[0])
        finally:
            cr_b2.rollback()
            cr_b2.close()

    def test_05_replay_missing_skips_when_lock_held(self):
        dbname = self.env.cr.dbname
        other_conn = sql_db.db_connect(dbname)
        other_cr = other_conn.cursor()
        try:
            other_cr.execute(
                "SELECT pg_try_advisory_xact_lock(%s)",
                (_REPLAY_ADVISORY_LOCK_KEY,),
            )
            self.assertTrue(other_cr.fetchone()[0])
            # A concurrent worker holds the lock — this replay must skip.
            result = self.sync.replay_missing()
            self.assertTrue(result.get("skipped"))
            self.assertEqual(result["stored"], 0)
        finally:
            other_cr.rollback()
            other_cr.close()

    def test_06_replay_missing_acquires_lock_and_replays(self):
        # With no contention, replay_missing acquires the lock and replays from
        # the persisted cursor (last_replayed_event_id), not a fixed offset.
        b = self.BASE
        expected_since = self.sync.last_replayed_event_id()
        events = [self._event(b + 301)]

        def fake(self_model, since, limit=100):
            self.assertEqual(since, expected_since)
            return self._page(events)

        with patch.object(type(self.sync), "_fetch_replay_page", fake):
            result = self.sync.replay_missing()

        self.assertFalse(result.get("skipped"))
        self.assertEqual(result["stored"], 1)
        self.assertEqual(self.sync.last_replayed_event_id(), b + 301)
