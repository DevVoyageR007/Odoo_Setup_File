"""Phase 6G — attendance IN/OUT + break classification.

The root cause of the "everything shows IN" bug was that the live dashboard
(``_cell_detail_from_device_log``) rendered each raw ``attendance.device.log``
row's ``punch_type`` directly, and middleware replay stores every scan as
``check_in``.  The fix derives a per-punch business role from chronological
position — the same rule ``_derive_day_structure`` collapses into
``(check_in, check_out, break_minutes)`` — via the new
``attendance.sync.service._classify_day_punches`` helper.

Canonical rule under test (presentation-only; raw ``punch_type`` is never
rewritten):

    first punch   → check_in
    last punch    → check_out (when more than one punch)
    intermediate  → keeps its raw ``punch_type``

The break derivation was REMOVED — intermediate punches are no longer
paired as ``break_out`` → ``break_in`` and day-structure ``break_minutes``
is always 0.  A punch explicitly typed ``break_out``/``break_in`` at the
source still displays that type.

Guarantees:

  - Single punch: IN only, no fabricated check-out, break = 0.
  - Two punches: IN, OUT, break = 0.
  - Four punches: IN, IN, IN, OUT; break = 0 (no more middle-pair break).
  - Live progression (1→2→3→4 punches) reclassifies without duplicating
    ``hr.attendance``.
  - Five punches: intermediates keep their raw types.
  - Three punches: IN, unmatched, OUT — no fabricated break or check-out.
  - Device information (name/serial/verification) is unchanged by the fix.
  - Employees are classified independently (no cross-employee leak).
"""

from datetime import date, datetime, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_punch_classification")
class TestPunchClassification(common.TransactionCase):

    # Dhaka business date used for the reference day (17 Aug 2026).
    DAY = date(2026, 8, 17)

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["hr.attendance"].sudo().search([]).unlink()
        cls.env["attendance.device.log"].sudo().search([]).unlink()

        cls.company = cls.env.ref("base.main_company")
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "BD Punch Classification Calendar (09:00-18:00)",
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
            "name": "Punch Class Employee", "barcode": "998001",
            "company_id": cls.company.id,
        })
        cls.emp_b = cls.env["hr.employee"].create({
            "name": "Punch Class Employee B", "barcode": "998002",
            "company_id": cls.company.id,
        })

        cls.svc = cls.env["attendance.sync.service"]
        cls.recon = cls.env["attendance.reconciliation"]
        cls.dashboard = cls.env["hr.attendance.dashboard"]

    # ── Helpers ───────────────────────────────────────────────────────────

    def _utc(self, hh, mm):
        """Naive UTC datetime for a Dhaka wall-clock time on ``self.DAY``."""
        local = pytz_timezone("Asia/Dhaka").localize(
            datetime(self.DAY.year, self.DAY.month, self.DAY.day, hh, mm))
        return local.astimezone(pytz_utc).replace(tzinfo=None)

    def _log(self, tx, hh, mm, emp=None, punch_type="check_in"):
        emp = emp or self.emp
        return self.env["attendance.device.log"].create({
            "transaction_id": tx,
            "device_id": "DEV-CLASS",
            "device_name": "Youth_Tower-1",
            "employee_code": emp.barcode,
            "employee_id": emp.id,
            "punch_time": self._utc(hh, mm),
            "punch_type": punch_type,
            "verification_type": "face",
            "source": "middleware_api",
        })

    def _roles(self, txs, emp=None):
        """Ordered role list for the given transaction ids (chronological)."""
        emp = emp or self.emp
        logs = self.env["attendance.device.log"].search([
            ("employee_id", "=", emp.id),
            ("transaction_id", "in", txs),
        ]).sorted(key=lambda l: l.punch_time)
        roles = self.svc._classify_day_punches(logs)
        return [roles[log.id] for log in logs]

    # ══════════════════════════════════════════════════════════════════════
    # TEST 1 — single punch
    # ══════════════════════════════════════════════════════════════════════

    def test_01_single_punch(self):
        self._log("p-in", 9, 54)
        self.assertEqual(self._roles(["p-in"]), ["check_in"])

        ci, co, brk = self.svc._derive_day_structure(
            self.env["attendance.device.log"].search([]))
        self.assertEqual(ci, self._utc(9, 54))
        self.assertIsNone(co)          # no fabricated check-out
        self.assertEqual(brk, 0)

    # ══════════════════════════════════════════════════════════════════════
    # TEST 2 — two punches
    # ══════════════════════════════════════════════════════════════════════

    def test_02_two_punches(self):
        self._log("p-in", 9, 54)
        self._log("p-out", 18, 5)
        self.assertEqual(self._roles(["p-in", "p-out"]),
                         ["check_in", "check_out"])

        _, _, brk = self.svc._derive_day_structure(
            self.env["attendance.device.log"].search([]))
        self.assertEqual(brk, 0)

    # ══════════════════════════════════════════════════════════════════════
    # TEST 3 — four punches (intermediates keep raw types), break = 0
    # ══════════════════════════════════════════════════════════════════════

    def test_03_four_punches_break(self):
        for tx, hh, mm in (("p1", 9, 54), ("p2", 11, 43),
                           ("p3", 13, 2), ("p4", 18, 5)):
            self._log(tx, hh, mm)

        self.assertEqual(self._roles(["p1", "p2", "p3", "p4"]),
                         ["check_in", "check_in", "check_in", "check_out"])

        ci, co, brk = self.svc._derive_day_structure(
            self.env["attendance.device.log"].search([]))
        self.assertEqual(ci, self._utc(9, 54))
        self.assertEqual(co, self._utc(18, 5))
        self.assertEqual(brk, 0)       # break derivation removed

    # ══════════════════════════════════════════════════════════════════════
    # TEST 4 — live progression (reclassifies; no duplicate attendance)
    # ══════════════════════════════════════════════════════════════════════

    def test_04_live_progression(self):
        # 1 punch
        self._log("p1", 9, 54)
        self.assertEqual(self._roles(["p1"]), ["check_in"])

        # 2 punches → provisional OUT
        self._log("p2", 11, 43)
        self.assertEqual(self._roles(["p1", "p2"]), ["check_in", "check_out"])

        # 3 punches → unmatched middle (raw check_in), latest = OUT
        self._log("p3", 13, 2)
        self.assertEqual(self._roles(["p1", "p2", "p3"]),
                         ["check_in", "check_in", "check_out"])

        # 4 punches → intermediates keep raw types, final OUT
        self._log("p4", 18, 5)
        self.assertEqual(self._roles(["p1", "p2", "p3", "p4"]),
                         ["check_in", "check_in", "check_in", "check_out"])

        # Repeated reconciliation settles exactly one provisional record.
        logs = self.env["attendance.device.log"].search([])
        now = pytz_timezone("Asia/Dhaka").localize(
            datetime(2026, 8, 17, 20, 0))
        self.recon.reconcile_live(logs, now=now)
        self.recon.reconcile_live(logs, now=now)
        att = self.env["hr.attendance"].search([
            ("employee_id", "=", self.emp.id),
            ("finalization_date", "=", False),
        ])
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(9, 54))
        self.assertEqual(att.check_out, self._utc(18, 5))
        self.assertEqual(att.break_minutes, 0)

    # ══════════════════════════════════════════════════════════════════════
    # TEST 5 — five punches (intermediates keep raw types)
    # ══════════════════════════════════════════════════════════════════════

    def test_05_five_punches_break_pairing(self):
        for tx, hh, mm in (("p1", 9, 0), ("p2", 12, 0), ("p3", 13, 0),
                           ("p4", 15, 0), ("p5", 18, 0)):
            self._log(tx, hh, mm)

        # Every intermediate keeps its raw type — never a fabricated break
        # or check-out.
        self.assertEqual(self._roles(["p1", "p2", "p3", "p4", "p5"]),
                         ["check_in", "check_in", "check_in", "check_in",
                          "check_out"])

        _, _, brk = self.svc._derive_day_structure(
            self.env["attendance.device.log"].search([]))
        self.assertEqual(brk, 0)       # break derivation removed

    # ══════════════════════════════════════════════════════════════════════
    # TEST 6 — odd number of punches (no fabricated break or check-out)
    # ══════════════════════════════════════════════════════════════════════

    def test_06_odd_three_punches(self):
        for tx, hh, mm in (("p1", 9, 0), ("p2", 12, 0), ("p3", 13, 0)):
            self._log(tx, hh, mm)

        # 09:00 = IN, 12:00 = unmatched trailing (raw check_in),
        # 13:00 = latest punch → check_out.  Follows ``_derive_day_structure``.
        self.assertEqual(self._roles(["p1", "p2", "p3"]),
                         ["check_in", "check_in", "check_out"])

        ci, co, brk = self.svc._derive_day_structure(
            self.env["attendance.device.log"].search([]))
        self.assertEqual(ci, self._utc(9, 0))
        self.assertEqual(co, self._utc(13, 0))
        self.assertEqual(brk, 0)       # len < 4 → no break fabricated

    # ══════════════════════════════════════════════════════════════════════
    # TEST 9 — device information preserved
    # ══════════════════════════════════════════════════════════════════════

    def test_09_device_information_preserved(self):
        self._log("p-in", 9, 54)
        self._log("p-out", 18, 5)
        logs = self.env["attendance.device.log"].search([])

        # The fix only adds a presentation layer; it never rewrites the raw
        # audit row.
        before = {(l.id, l.device_id, l.device_name, l.verification_type)
                  for l in logs}

        self.dashboard._cell_detail_from_device_log(
            self.emp.id, datetime(2026, 8, 17), datetime(2026, 8, 18))

        after = {(l.id, l.device_id, l.device_name, l.verification_type)
                 for l in logs}
        self.assertEqual(before, after)
        # The exact device name from the user report stays intact.
        self.assertEqual(set(logs.mapped("device_name")), {"Youth_Tower-1"})
        self.assertEqual(set(logs.mapped("verification_type")), {"face"})

    # ══════════════════════════════════════════════════════════════════════
    # TEST 10 — multiple employees classified independently
    # ══════════════════════════════════════════════════════════════════════

    def test_10_multiple_employees_independent(self):
        # A: full day (intermediates keep raw types)
        for tx, hh, mm in (("a1", 9, 0), ("a2", 13, 0),
                           ("a3", 14, 0), ("a4", 18, 0)):
            self._log(tx, hh, mm, emp=self.emp)
        # B: only two punches (IN/OUT)
        self._log("b1", 9, 5, emp=self.emp_b)
        self._log("b2", 17, 0, emp=self.emp_b)

        self.assertEqual(self._roles(["a1", "a2", "a3", "a4"], self.emp),
                         ["check_in", "check_in", "check_in", "check_out"])
        self.assertEqual(self._roles(["b1", "b2"], self.emp_b),
                         ["check_in", "check_out"])

    # ══════════════════════════════════════════════════════════════════════
    # Display integration — the live cell detail emits derived roles
    # ══════════════════════════════════════════════════════════════════════

    def test_display_cell_detail_derived_roles(self):
        for tx, hh, mm in (("p1", 9, 54), ("p2", 11, 43),
                           ("p3", 13, 2), ("p4", 18, 5)):
            self._log(tx, hh, mm)

        records = self.dashboard._cell_detail_from_device_log(
            self.emp.id, datetime(2026, 8, 17), datetime(2026, 8, 18))

        self.assertEqual(
            [r["punch_type"] for r in records],
            ["check_in", "check_in", "check_in", "check_out"],
        )
        # Times are the Dhaka wall clock, and the device name is preserved.
        self.assertEqual(records[0]["time"], "09:54:00")
        self.assertEqual(records[3]["time"], "18:05:00")
        self.assertEqual(records[0]["device_name"], "Youth_Tower-1")
