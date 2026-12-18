"""Phase 6 — day-structure rule after the break derivation was removed.

``attendance.sync.service._derive_day_structure`` is the single rule that turns
a day's raw punches into ``(check_in, check_out, break_minutes)``; it is
delegated to by ``attendance.reconciliation`` (live TODAY and previous-day
finalization).  The break derivation (typed ``break_out`` → ``break_in``
pairing and the untyped intermediate-punch heuristic) was REMOVED — these
tests pin the new contract.

Guarantees under test:

  - ``break_minutes`` is ALWAYS 0 — even for explicitly typed
    ``break_out``/``break_in`` punches (legacy values stored on settled
    records are honoured by the engine, but never derived again).
  - Day structure itself is unchanged: first punch → check_in, last punch →
    check_out.
  - Break punches do NOT create extra records — the day still collapses to
    one ``(check_in, check_out, break_minutes)`` tuple.
"""

from datetime import datetime

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_break_reconciliation")
class TestBreakReconciliation(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.svc = cls.env["attendance.sync.service"]
        cls.emp = cls.env["hr.employee"].create({
            "name": "Break Recon Employee", "barcode": "991001",
        })

    def _log(self, tx, hour, minute, punch_type):
        return self.env["attendance.device.log"].create({
            "transaction_id": tx,
            "device_id": "DEV-BRK",
            "employee_code": "991001",
            "employee_id": self.emp.id,
            "punch_time": datetime(2026, 8, 13, hour, minute),
            "punch_type": punch_type,
            "source": "middleware_api",
        })

    def _day_structure(self):
        logs = self.env["attendance.device.log"].search([
            ("employee_id", "=", self.emp.id),
        ])
        return self.svc._derive_day_structure(logs)

    def test_01_typed_break_pair_not_derived(self):
        """13:00→14:00 typed break → break 0 (derivation removed)."""
        self._log("b-in", 9, 0, "check_in")
        self._log("b-out", 13, 0, "break_out")
        self._log("b-bin", 14, 0, "break_in")
        self._log("b-cout", 18, 0, "check_out")
        check_in, check_out, break_minutes = self._day_structure()

        self.assertEqual(check_in, datetime(2026, 8, 13, 9, 0))
        self.assertEqual(check_out, datetime(2026, 8, 13, 18, 0))
        self.assertEqual(break_minutes, 0)

    def test_02_unpaired_break_out_ignored(self):
        """break_out with no break_in → 0 break minutes (never over-subtract)."""
        self._log("u-in", 9, 0, "check_in")
        self._log("u-out", 13, 0, "break_out")   # left on break
        self._log("u-cout", 18, 0, "check_out")
        _, _, break_minutes = self._day_structure()
        self.assertEqual(break_minutes, 0)

    def test_03_multiple_break_pairs_not_derived(self):
        """Two typed breaks (15m + 60m) → still 0 break_minutes."""
        self._log("m-in", 9, 0, "check_in")
        self._log("m-b1", 10, 0, "break_out")
        self._log("m-b2", 10, 15, "break_in")    # 15m
        self._log("m-b3", 13, 0, "break_out")
        self._log("m-b4", 14, 0, "break_in")     # 60m
        self._log("m-out", 18, 0, "check_out")
        check_in, check_out, break_minutes = self._day_structure()
        self.assertEqual(check_in, datetime(2026, 8, 13, 9, 0))
        self.assertEqual(check_out, datetime(2026, 8, 13, 18, 0))
        self.assertEqual(break_minutes, 0)

    def test_04_break_in_without_break_out_ignored(self):
        """break_in with no preceding break_out → 0 break minutes."""
        self._log("n-in", 9, 0, "check_in")
        self._log("n-b", 10, 0, "break_in")
        self._log("n-out", 18, 0, "check_out")
        _, _, break_minutes = self._day_structure()
        self.assertEqual(break_minutes, 0)

    def test_05_break_punches_do_not_create_extra_records(self):
        """Break punches collapse into the single day structure."""
        self._log("p-in", 9, 0, "check_in")
        self._log("p-b1", 13, 0, "break_out")
        self._log("p-b2", 14, 0, "break_in")
        self._log("p-out", 18, 0, "check_out")
        check_in, check_out, break_minutes = self._day_structure()
        self.assertEqual(check_in, datetime(2026, 8, 13, 9, 0))
        self.assertEqual(check_out, datetime(2026, 8, 13, 18, 0))
        self.assertEqual(break_minutes, 0)
