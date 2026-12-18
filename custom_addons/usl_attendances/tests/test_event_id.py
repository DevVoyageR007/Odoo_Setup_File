"""Phase 5A — ``attendance.device.log.event_id`` idempotency foundation.

Guarantees under test:

  - A record with ``event_id`` (middleware ``zkteco_events.id``) is stored.
  - A duplicate ``event_id`` is rejected by the partial unique index.
  - Multiple rows with ``event_id = NULL`` (legacy) are all allowed.
  - Legacy rows without ``event_id`` remain valid (backward compatible).
  - ``source="device_push"`` and ``source="middleware_api"`` both still work.
  - The original ``(transaction_id, device_id)`` constraint and legacy fields
    are preserved (nothing was removed in Phase 5A).
"""

from datetime import datetime

from psycopg2 import IntegrityError

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_event_id")
class TestDeviceLogEventId(common.TransactionCase):

    def _vals(self, transaction_id, event_id=None, source="middleware_api"):
        """Build ``attendance.device.log`` creation values.

        ``event_id`` defaults to omitted/None (legacy rows) — it is only set
        when explicitly passed, mirroring the middleware replay contract.
        """
        vals = {
            "transaction_id": transaction_id,
            "device_id": "DEV-EVT",
            "employee_code": "990001",
            "punch_time": datetime(2026, 8, 13, 9, 0),
            "source": source,
        }
        if event_id is not None:
            vals["event_id"] = event_id
        return vals

    def test_01_create_with_event_id(self):
        """TEST 1 — a record with event_id=100 is created successfully."""
        rec = self.env["attendance.device.log"].create(
            self._vals("evt-1", event_id=100),
        )
        self.assertEqual(rec.event_id, 100)

    def test_02_duplicate_event_id_rejected(self):
        """TEST 2 — a second record with the same event_id is rejected."""
        self.env["attendance.device.log"].create(
            self._vals("evt-2a", event_id=100),
        )
        with self.assertRaises(IntegrityError):
            self.env["attendance.device.log"].create(
                self._vals("evt-2b", event_id=100),
            )

    def test_03_multiple_null_event_id_allowed(self):
        """TEST 3 — two legacy rows with event_id=NULL are both allowed."""
        a = self.env["attendance.device.log"].create(self._vals("evt-3a"))
        b = self.env["attendance.device.log"].create(self._vals("evt-3b"))
        self.assertFalse(a.event_id)
        self.assertFalse(b.event_id)
        # both persisted (partial unique index does not reject NULLs)
        self.assertEqual(
            self.env["attendance.device.log"].search_count([
                ("id", "in", (a.id, b.id)),
            ]),
            2,
        )

    def test_04_legacy_record_without_event_id_remains_valid(self):
        """TEST 4 — an existing-style middleware row (no event_id) is valid."""
        rec = self.env["attendance.device.log"].create(
            self._vals("evt-4", source="middleware_api"),
        )
        self.assertFalse(rec.event_id)
        self.assertTrue(rec.exists())
        self.assertEqual(rec.source, "middleware_api")

    def test_05_source_device_push_accepted(self):
        """TEST 5 — a record can be stored with source=device_push."""
        rec = self.env["attendance.device.log"].create(
            self._vals("evt-5", event_id=200, source="device_push"),
        )
        self.assertEqual(rec.source, "device_push")
        self.assertEqual(rec.event_id, 200)

    def test_06_source_middleware_api_still_works(self):
        """TEST 6 — existing source=middleware_api storage is unchanged."""
        rec = self.env["attendance.device.log"].create(
            self._vals("evt-6", event_id=300, source="middleware_api"),
        )
        self.assertEqual(rec.source, "middleware_api")
        self.assertEqual(rec.event_id, 300)

    def test_07_existing_sql_constraint_and_fields_preserved(self):
        """TEST 7 — Phase 5A must not remove the original constraint/fields."""
        Log = self.env["attendance.device.log"]
        # the original dedup constraint (transaction_id, device_id) is intact
        self.assertTrue(any(
            name == "unique_device_transaction" for name, _sql, _msg in Log._sql_constraints
        ))
        for legacy_field in (
            "transaction_id", "device_id", "device_name",
            "employee_code", "punch_time", "source", "sync_status",
        ):
            self.assertIn(legacy_field, Log._fields)
