"""Phase 6 — break subtraction in the canonical calculation engine.

Guarantees under test:

  - ``attendance.calculation.engine._compute_raw`` subtracts ``break_minutes``
    from the IN→OUT worked duration, so ``worked_minutes``/``worked_hours``
    reflect *net* time.
  - Omitting ``break_minutes`` (the default 0) leaves worked time unchanged.
  - A break that would push worked time below zero is clamped to 0.
  - Because overtime is derived from worked time, a break that pulls worked
    time back to schedule correctly cancels overtime.
  - ``break_minutes`` set on an ``hr.attendance`` record flows through the
    stored computed ``worked_minutes`` field.
"""

from datetime import datetime

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_break_calculation")
class TestBreakCalculation(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.engine = cls.env["attendance.calculation.engine"]
        cls.company = cls.env.ref("base.main_company")

        # Controlled Dhaka calendar: 09:30–18:30 (9h/day), Mon–Thu + Sun.
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "Phase 6 BD Test (09:30-18:30)",
            "company_id": cls.company.id,
            "tz": "Asia/Dhaka",
            "hours_per_day": 9.0,
        })
        for dayofweek in ("0", "1", "2", "3", "6"):
            cls.env["resource.calendar.attendance"].create({
                "name": "Work",
                "calendar_id": cls.calendar.id,
                "dayofweek": dayofweek,
                "hour_from": 9.5,
                "hour_to": 18.5,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar.id
        cls.emp = cls.env["hr.employee"].create({"name": "Phase 6 Break Employee"})

    # ── Helpers ───────────────────────────────────────────────────────────

    def _utc(self, hh, mm):
        """Naive UTC datetime for a Dhaka-local time on Mon 2026-07-20."""
        local_tz = pytz_timezone("Asia/Dhaka")
        local_dt = local_tz.localize(datetime(2026, 7, 20, hh, mm))
        return local_dt.astimezone(pytz_utc).replace(tzinfo=None)

    def _compute(self, check_in, check_out, break_minutes=0):
        return self.engine._compute_raw(
            check_in, check_out, self.emp, break_minutes,
        )

    # ── Engine: break subtraction ─────────────────────────────────────────

    def test_01_break_subtracted_from_worked(self):
        """09:00–18:00 (9h) minus 60m break → 8h worked."""
        r = self._compute(self._utc(9, 0), self._utc(18, 0), break_minutes=60)
        self.assertEqual(r["worked_minutes"], 480)   # 540 - 60
        self.assertEqual(r["worked_hours"], 8.0)
        self.assertEqual(r["break_minutes"], 60)

    def test_02_default_break_is_zero(self):
        """No break passed → worked time unchanged (540 min)."""
        r = self._compute(self._utc(9, 0), self._utc(18, 0))
        self.assertEqual(r["worked_minutes"], 540)
        self.assertEqual(r["break_minutes"], 0)

    def test_03_break_cancels_overtime(self):
        """09:00–19:00 (10h) with 60m break → exactly 9h schedule, no OT."""
        r = self._compute(self._utc(9, 0), self._utc(19, 0), break_minutes=60)
        self.assertEqual(r["worked_minutes"], 540)
        self.assertEqual(r["overtime_minutes"], 0)
        # Same punches without break → 60m overtime.
        r2 = self._compute(self._utc(9, 0), self._utc(19, 0))
        self.assertEqual(r2["overtime_minutes"], 60)

    def test_04_break_larger_than_worked_clamps_to_zero(self):
        """30m worked minus 60m break → clamped to 0 (never negative)."""
        r = self._compute(self._utc(9, 0), self._utc(9, 30), break_minutes=60)
        self.assertEqual(r["worked_minutes"], 0)
        self.assertEqual(r["worked_hours"], 0.0)

    def test_05_multiple_break_minutes_accumulate(self):
        """75m total break → 540 - 75 = 465m worked."""
        r = self._compute(self._utc(9, 0), self._utc(18, 0), break_minutes=75)
        self.assertEqual(r["worked_minutes"], 465)

    # ── hr.attendance: stored computed fields honour break_minutes ─────────

    def test_06_break_flows_to_stored_attendance_fields(self):
        """break_minutes on the record → worked_minutes reflects net time."""
        att = self.env["hr.attendance"].create({
            "employee_id": self.emp.id,
            "check_in": self._utc(9, 0),
            "check_out": self._utc(18, 0),
            "break_minutes": 60,
        })
        self.assertEqual(att.break_minutes, 60)
        self.assertEqual(att.worked_minutes, 480)   # 540 - 60
