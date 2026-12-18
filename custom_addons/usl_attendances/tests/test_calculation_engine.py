"""Tests for the canonical attendance calculation engine.

All tests create their own resource calendar on the *main* company — they
never call ``res.company.create()``.  (Multi-company setup is blocked by a
pre-existing out-of-scope ``billing_type`` collision in ``usl_edm``; the
engine's timezone/schedule logic is exercised here through a single Dhaka
calendar instead.)
"""

from datetime import date, datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common


class TestCalculationEngine(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.engine = cls.env["attendance.calculation.engine"]
        cls.company = cls.env.ref("base.main_company")

        # ── Dhaka calendar (09:30–18:30, Sun–Thu) on the main company ──
        cls.calendar_bd = cls.env["resource.calendar"].create({
            "name": "BD Standard (09:30-18:30)",
            "company_id": cls.company.id,
            "tz": "Asia/Dhaka",
            "hours_per_day": 9.0,
        })
        # Sun(6), Mon(0), Tue(1), Wed(2), Thu(3) — 5 working days
        for dayofweek in ("0", "1", "2", "3", "6"):  # Mon–Thu + Sun
            cls.env["resource.calendar.attendance"].create({
                "name": "BD Work",
                "calendar_id": cls.calendar_bd.id,
                "dayofweek": dayofweek,
                "hour_from": 9.5,    # 09:30
                "hour_to": 18.5,     # 18:30
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar_bd.id

        # ── Employee in the main company ───────────────────────────────
        cls.employee_bd = cls.env["hr.employee"].create({
            "name": "BD Employee",
        })

    # ── Helpers ───────────────────────────────────────────────────────────

    def _utc(self, y, m, d, hh, mm, tz_name="Asia/Dhaka"):
        """Build a naive UTC datetime from a local time in the given TZ."""
        local_tz = pytz_timezone(tz_name)
        local_dt = local_tz.localize(datetime(y, m, d, hh, mm))
        return local_dt.astimezone(pytz_utc).replace(tzinfo=None)

    def _compute(self, check_in, check_out=None, employee=None):
        emp = employee or self.employee_bd
        return self.engine._compute_raw(check_in, check_out, emp)

    # ══════════════════════════════════════════════════════════════════════
    # BD Company (09:30–18:30, Asia/Dhaka)
    # ══════════════════════════════════════════════════════════════════════

    def test_01_normal_day_bd(self):
        """09:17–18:45 → ~9h 28m worked, 28m overtime, no late/early."""
        r = self._compute(
            self._utc(2026, 7, 20, 9, 17),
            self._utc(2026, 7, 20, 18, 45),
        )
        self.assertEqual(r["worked_minutes"], 568)       # 9h 28m
        self.assertAlmostEqual(r["worked_hours"], 9.47, places=1)
        self.assertEqual(r["late_minutes"], 0)            # 09:17 ≤ 09:30
        self.assertEqual(r["early_leave_minutes"], 0)     # 18:45 ≥ 18:30
        self.assertEqual(r["overtime_minutes"], 28)       # 568 - 540
        self.assertEqual(r["attendance_status"], "present")

    def test_02_late_entry_bd(self):
        """10:00–18:30 → 8h 30m worked, 30m late, no overtime."""
        r = self._compute(
            self._utc(2026, 7, 20, 10, 0),
            self._utc(2026, 7, 20, 18, 30),
        )
        self.assertEqual(r["worked_minutes"], 510)
        self.assertEqual(r["late_minutes"], 30)           # 10:00 - 09:30
        self.assertEqual(r["overtime_minutes"], 0)
        self.assertEqual(r["attendance_status"], "late")

    def test_03_early_leave_bd(self):
        """09:30–17:00 → 7h 30m worked, 90m early leave."""
        r = self._compute(
            self._utc(2026, 7, 20, 9, 30),
            self._utc(2026, 7, 20, 17, 0),
        )
        self.assertEqual(r["worked_minutes"], 450)
        self.assertEqual(r["early_leave_minutes"], 90)    # 18:30 - 17:00
        self.assertEqual(r["attendance_status"], "early_out")

    def test_04_missing_checkout(self):
        r = self._compute(self._utc(2026, 7, 20, 9, 30))
        self.assertTrue(r["is_missing_checkout"])
        self.assertEqual(r["attendance_status"], "missing_checkout")

    def test_05_overtime_bd(self):
        """09:00–20:00 → 11h worked, 2h overtime."""
        r = self._compute(
            self._utc(2026, 7, 20, 9, 0),
            self._utc(2026, 7, 20, 20, 0),
        )
        self.assertEqual(r["worked_minutes"], 660)        # 11h
        self.assertEqual(r["overtime_minutes"], 120)      # 660 - 540
        self.assertEqual(r["attendance_status"], "present")

    def test_06_half_day(self):
        """09:30–13:00 → 3h 30m, early out (half_day classification removed)."""
        r = self._compute(
            self._utc(2026, 7, 20, 9, 30),
            self._utc(2026, 7, 20, 13, 0),
        )
        self.assertEqual(r["worked_minutes"], 210)
        self.assertEqual(r["early_leave_minutes"], 330)
        self.assertEqual(r["attendance_status"], "early_out")

    def test_07_late_and_early(self):
        """10:00–17:00 → late AND early leave."""
        r = self._compute(
            self._utc(2026, 7, 20, 10, 0),
            self._utc(2026, 7, 20, 17, 0),
        )
        self.assertEqual(r["late_minutes"], 30)
        self.assertEqual(r["early_leave_minutes"], 90)
        self.assertEqual(r["attendance_status"], "late_early")

    def test_08_exact_scheduled(self):
        """Exactly 09:30–18:30 → perfect day."""
        r = self._compute(
            self._utc(2026, 7, 20, 9, 30),
            self._utc(2026, 7, 20, 18, 30),
        )
        self.assertEqual(r["worked_minutes"], 540)
        self.assertEqual(r["late_minutes"], 0)
        self.assertEqual(r["early_leave_minutes"], 0)
        self.assertEqual(r["overtime_minutes"], 0)
        self.assertEqual(r["undertime_minutes"], 0)
        self.assertEqual(r["attendance_status"], "present")

    # ══════════════════════════════════════════════════════════════════════
    # Grace periods
    # ══════════════════════════════════════════════════════════════════════

    def test_30_grace_period_late(self):
        """5m late with 10m grace → not marked late."""
        self.company.attendance_late_grace_minutes = 10
        r = self._compute(
            self._utc(2026, 7, 20, 9, 35),  # 5 min late
            self._utc(2026, 7, 20, 18, 30),
        )
        self.assertEqual(r["late_minutes"], 0)

    def test_31_grace_period_late_exceeded(self):
        """15m late with 10m grace → 15m late (threshold shifts, not the value)."""
        self.company.attendance_late_grace_minutes = 10
        r = self._compute(
            self._utc(2026, 7, 20, 9, 45),  # 15 min late
            self._utc(2026, 7, 20, 18, 30),
        )
        self.assertEqual(r["late_minutes"], 15)

    def test_32_grace_period_early_leave(self):
        """5m early with 10m grace → not marked early."""
        self.company.attendance_early_leave_grace_minutes = 10
        r = self._compute(
            self._utc(2026, 7, 20, 9, 30),
            self._utc(2026, 7, 20, 18, 25),  # 5 min early
        )
        self.assertEqual(r["early_leave_minutes"], 0)

    # ══════════════════════════════════════════════════════════════════════
    # Edge cases
    # ══════════════════════════════════════════════════════════════════════

    def test_90_no_calendar(self):
        """Employee whose company has no calendar → zeros, no crash."""
        self.company.resource_calendar_id = False
        emp = self.env["hr.employee"].create({
            "name": "No Calendar Employee",
        })
        r = self.engine._compute_raw(
            self._utc(2026, 7, 20, 9, 0),
            self._utc(2026, 7, 20, 18, 0),
            emp,
        )
        self.assertEqual(r["scheduled_hours"], 0.0)
        self.assertEqual(r["worked_hours"], 9.0)  # still computes duration

    def test_91_cross_day(self):
        """23:00–02:00 → 3h worked."""
        r = self._compute(
            self._utc(2026, 7, 20, 23, 0),
            self._utc(2026, 7, 21, 2, 0),
        )
        self.assertEqual(r["worked_minutes"], 180)

    def test_92_checkout_before_checkin(self):
        """Clock skew → worked clamped to 0."""
        r = self._compute(
            self._utc(2026, 7, 20, 18, 0),
            self._utc(2026, 7, 20, 9, 0),
        )
        self.assertEqual(r["worked_hours"], 0.0)

    def test_93_format_helpers(self):
        """Duration formatting is consistent."""
        self.assertEqual(self.engine.format_hours_short(9.47), "09:28")
        self.assertEqual(self.engine.format_hours_long(9.47), "9h 28m")
        self.assertEqual(self.engine.format_hours_decimal(9.47), "9.47 h")
        self.assertEqual(self.engine.format_minutes_short(90), "1h 30m")

    def test_94_summary_range(self):
        """compute_summary over a week with mixed attendances."""
        # Monday: present
        self.env["hr.attendance"].create({
            "employee_id": self.employee_bd.id,
            "check_in": self._utc(2026, 7, 20, 9, 0),
            "check_out": self._utc(2026, 7, 20, 18, 0),
        })
        # Tuesday: late
        self.env["hr.attendance"].create({
            "employee_id": self.employee_bd.id,
            "check_in": self._utc(2026, 7, 21, 10, 30),
            "check_out": self._utc(2026, 7, 21, 18, 30),
        })
        # Thursday: short day → early_out (half_day classification removed)
        self.env["hr.attendance"].create({
            "employee_id": self.employee_bd.id,
            "check_in": self._utc(2026, 7, 23, 9, 30),
            "check_out": self._utc(2026, 7, 23, 12, 0),
        })

        summary = self.engine.compute_summary(
            self.employee_bd,
            date(2026, 7, 20),
            date(2026, 7, 24),
        )
        self.assertEqual(summary["present_days"], 3)  # Mon, Tue, Thu
        self.assertEqual(summary["late_days"], 1)     # Tue
