"""Missing Checkout (MC) / Late status logic suite.

Mandate: an open attendance record (check-in without check-out) must NOT
be flagged Missing Checkout merely because ``check_out`` is empty.  MC
appears only once the employee's scheduled day has genuinely ended —
scheduled end + the company's configurable buffer — evaluated in the
employee's calendar timezone against the current wall-clock time:

  - no attendance yet                  → absent (existing state, never MC)
  - checked in, office still running   → present, or late when the
                                          arrival passed start + grace
  - checked in, past end but inside
    the buffer                         → still present/late (not MC)
  - checked in, past end + buffer      → missing_checkout
  - check-in AND check-out             → the normal closed-day ladder
                                          (present/late/early_out/…),
                                          never MC
  - a ZKTeco check-out arriving after
    MC was shown                       → record re-closes, MC disappears

Time is controlled with ``freeze_time`` so every threshold (scheduled
start, scheduled end, buffer) is crossed deterministically.  All fixture
employees/calendar/companies are created through the ORM with unique
names; fixture days are scanned against pre-existing public holidays so
assertions stay exact on this live database.
"""

from calendar import monthrange as _monthrange
from datetime import date, datetime, time, timedelta

from odoo import fields
from odoo.tests import common, tagged

try:
    from odoo.tests.common import freeze_time
except ImportError:                                     # pragma: no cover
    from freezegun import freeze_time


def _as_date(value):
    if isinstance(value, datetime):
        return value.date()
    return fields.Date.from_string(str(value))


def _utc(day, hour, minute=0):
    """Naive UTC datetime on *day* (fixtures use UTC calendars)."""
    return datetime.combine(day, time(hour, minute))


@tagged("post_install", "-at_install", "usl_mc")
class TestMissingCheckoutLogic(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.company = cls.env.ref("base.main_company")

        # ── Calendar A (company policy): Mon–Fri 09:30–18:30 UTC ───────
        cls.calendar_a = cls.env["resource.calendar"].create({
            "name": "MCFix A 0930-1830 UTC",
            "company_id": cls.company.id,
            "tz": "UTC",
            "hours_per_day": 8.0,
        })
        cls.calendar_a.attendance_ids.unlink()   # drop copied company rows
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "MCFix A Work",
                "calendar_id": cls.calendar_a.id,
                "dayofweek": dayofweek,
                "hour_from": 9.5,
                "hour_to": 18.5,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar_a.id
        cls.company.attendance_late_grace_minutes = 10
        cls.company.attendance_early_leave_grace_minutes = 0
        cls.company.attendance_missing_checkout_buffer_minutes = 30

        # ── Company B: Tokyo timezone, Mon–Fri 09:00–17:00 JST ─────────
        cls.company_b = cls.env["res.company"].create(
            {"name": "MCFix Company B"})
        cls.calendar_b = cls.env["resource.calendar"].create({
            "name": "MCFix B 09-17 Tokyo",
            "company_id": cls.company_b.id,
            "tz": "Asia/Tokyo",
            "hours_per_day": 8.0,
        })
        cls.calendar_b.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "MCFix B Work",
                "calendar_id": cls.calendar_b.id,
                "dayofweek": dayofweek,
                "hour_from": 9.0,
                "hour_to": 17.0,
                "day_period": "full_day",
            })
        cls.company_b.resource_calendar_id = cls.calendar_b.id
        cls.company_b.attendance_late_grace_minutes = 0
        cls.company_b.attendance_missing_checkout_buffer_minutes = 30

        # ── Company C: NO company calendar → employees fall back to
        #    their own resource calendar (existing architecture priority)
        cls.company_c = cls.env["res.company"].create(
            {"name": "MCFix Company C"})
        cls.company_c.resource_calendar_id = False
        cls.calendar_eve = cls.env["resource.calendar"].create({
            "name": "MCFix Eve 10-19 UTC",
            "tz": "UTC",
            "hours_per_day": 8.0,
        })
        cls.calendar_eve.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "MCFix Eve Work",
                "calendar_id": cls.calendar_eve.id,
                "dayofweek": dayofweek,
                "hour_from": 10.0,
                "hour_to": 19.0,
                "day_period": "full_day",
            })
        cls.company_c.attendance_late_grace_minutes = 10
        cls.company_c.attendance_missing_checkout_buffer_minutes = 30

        # ── Anchor month (fully past) + clean fixture days ─────────────
        anchor = date.today() - timedelta(days=28)
        while anchor.weekday() != 0:              # a Monday
            anchor -= timedelta(days=1)
        cls.month_start = anchor.replace(day=1)
        cls.month, cls.year = cls.month_start.month, cls.month_start.year
        cls.month_end = cls.month_start.replace(
            day=_monthrange(cls.month_start.year, cls.month_start.month)[1])

        def _covered(domain_extra):
            domain = [
                ("resource_id", "=", False),
                ("time_type", "=", "leave"),
                ("date_from", "<",
                 fields.Datetime.to_string(cls.month_end + timedelta(days=1))),
                ("date_to", ">=", fields.Datetime.to_string(cls.month_start)),
            ] + domain_extra
            covered = set()
            for leave in cls.env["resource.calendar.leaves"].search(domain):
                d, end = _as_date(leave.date_from), _as_date(leave.date_to)
                while d <= end:
                    covered.add(d)
                    d += timedelta(days=1)
            return covered

        dirty = _covered([
            ("calendar_id", "in",
             [False, cls.calendar_a.id, cls.calendar_b.id, cls.calendar_eve.id]),
        ]) | _covered([
            ("company_id", "in", [cls.company.id, cls.company_b.id]),
        ])

        cls.wdays = []                            # clean weekdays
        d = cls.month_start
        while d <= cls.month_end and len(cls.wdays) < 3:
            if d.weekday() < 5 and d not in dirty:
                cls.wdays.append(d)
            d += timedelta(days=1)
        assert len(cls.wdays) == 3, "not enough clean weekdays in anchor month"
        cls.day = cls.wdays[0]                    # main fixture day
        cls.day2 = cls.wdays[1]                   # public-holiday fixture day
        cls.sat_day = cls.month_start             # a Saturday for weekend
        while cls.sat_day.weekday() != 5:
            cls.sat_day += timedelta(days=1)

        # ── Employees (name-scoped — live database) ────────────────────
        cls.dept = cls.env["hr.department"].create(
            {"name": "MCFix Engineering"})

        def _emp(name, company, calendar):
            return cls.env["hr.employee"].create({
                "name": name,
                "company_id": company.id,
                "department_id": cls.dept.id,
                "resource_calendar_id": calendar.id,
                "tz": "UTC",
            })

        cls.alice = _emp("MCFix Alice", cls.company, cls.calendar_a)
        cls.bob = _emp("MCFix Bob", cls.company_b, cls.calendar_b)
        cls.eve = _emp("MCFix Eve", cls.company_c, cls.calendar_eve)

        cls.dash = cls.env["hr.attendance.dashboard"].with_context(
            allowed_company_ids=[
                cls.company.id, cls.company_b.id, cls.company_c.id])
        cls.engine = cls.env["attendance.calculation.engine"]

    # ── Helpers ───────────────────────────────────────────────────────────

    def _dash(self, **filters):
        filters.setdefault("month", self.month)
        filters.setdefault("year", self.year)
        return self.dash.get_dashboard_data(period="this_month", **filters)

    def _cell(self, res, name, day):
        for row in res["matrix"]["employees"]:
            if row["name"] == name:
                return row["daily_status"].get(day.day, {})
        return {}

    def _freeze_at(self, day, hour, minute=0):
        """Freeze wall-clock to *day* HH:MM (fixture calendars are UTC)."""
        return freeze_time(_utc(day, hour, minute))

    def _open(self, employee, day, hour, minute=0):
        """An open attendance: checked in, no check-out."""
        return self.env["hr.attendance"].create({
            "employee_id": employee.id,
            "check_in": fields.Datetime.to_string(_utc(day, hour, minute)),
        })

    # ══════════════════════════════════════════════════════════════════════
    # Mandated cases 1–9: the status ladder across the day's timeline
    # ══════════════════════════════════════════════════════════════════════

    def test_01_before_start_no_attendance_not_mc(self):
        """08:00, before the 09:30 start, nothing punched → absent, not MC."""
        with self._freeze_at(self.day, 8, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "absent")

    def test_02_at_start_no_attendance_not_mc(self):
        """09:30 sharp, nothing punched yet → still absent, not MC."""
        with self._freeze_at(self.day, 9, 30):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "absent")

    def test_03_checkin_within_grace_present(self):
        """09:35 arrival, 10-minute late grace (until 09:40) → present."""
        self._open(self.alice, self.day, 9, 35)
        with self._freeze_at(self.day, 10, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "present")

    def test_04_checkin_after_grace_late(self):
        """09:47 arrival > 09:30 + 10 grace → late — and NOT missing
        checkout even though the office has not ended yet."""
        self._open(self.alice, self.day, 9, 47)
        with self._freeze_at(self.day, 10, 0):
            res = self._dash()
        cell = self._cell(res, "MCFix Alice", self.day)
        self.assertEqual(cell["status"], "late")

    def test_05_open_before_end_not_mc(self):
        """Checked in at 09:28; 15:00 (office ends 18:30) → present."""
        self._open(self.alice, self.day, 9, 28)
        with self._freeze_at(self.day, 15, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "present")

    def test_06_end_reached_buffer_not_passed_not_mc(self):
        """18:45: office ended 18:30 but the 30-min buffer (until 19:00)
        has not passed → still present, not MC."""
        self._open(self.alice, self.day, 9, 28)
        with self._freeze_at(self.day, 18, 45):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "present")

    def test_07_after_end_plus_buffer_mc(self):
        """19:05 > 18:30 + 30 buffer → missing_checkout (cell AND engine)."""
        att = self._open(self.alice, self.day, 9, 28)
        with self._freeze_at(self.day, 19, 5):
            res = self._dash()
            r = self.engine.compute(att)
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "missing_checkout")
        self.assertTrue(r["is_missing_checkout"])
        self.assertEqual(r["attendance_status"], "missing_checkout")

    def test_08_normal_in_out_not_mc(self):
        """09:28 → 18:35 closed day → present, never MC."""
        self.env["hr.attendance"].create({
            "employee_id": self.alice.id,
            "check_in": fields.Datetime.to_string(_utc(self.day, 9, 28)),
            "check_out": fields.Datetime.to_string(_utc(self.day, 18, 35)),
        })
        with self._freeze_at(self.day, 20, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "present")

    def test_09_never_checked_in_absent_not_mc(self):
        """20:00, no punch at all → absent (never MC)."""
        with self._freeze_at(self.day, 20, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "absent")

    # ══════════════════════════════════════════════════════════════════════
    # Mandated case 10: the ZKTeco late check-out clears MC
    # ══════════════════════════════════════════════════════════════════════

    def test_10_late_device_checkout_clears_mc(self):
        """MC shown at 19:05; the device check-out (18:02 punch, arriving
        late through reconciliation's merge path) re-closes the record —
        MC disappears and the day recomputes normally."""
        att = self._open(self.alice, self.day, 9, 28)
        with self._freeze_at(self.day, 19, 5):
            res = self._dash()
            self.assertEqual(
                self._cell(res, "MCFix Alice", self.day)["status"],
                "missing_checkout")
            # The late punch lands exactly the way reconciliation writes
            # it: an update of check_out on the day's record.
            att.write({"check_out":
                       fields.Datetime.to_string(_utc(self.day, 18, 2))})
            res = self._dash()
            # The closed-day ladder takes over — an 18:02 exit before the
            # 18:30 end (early grace 0) is an early_out day, NOT MC.
            self.assertEqual(
                self._cell(res, "MCFix Alice", self.day)["status"],
                "early_out")
        # The stored engine field was recomputed by the write itself.
        self.assertEqual(att.attendance_status, "early_out")
        self.assertEqual(att.worked_hours, 8.57)

    # ══════════════════════════════════════════════════════════════════════
    # Mandated cases 11–13: holiday / leave / weekend never MC
    # ══════════════════════════════════════════════════════════════════════

    def test_11_public_holiday_not_mc(self):
        """A global public holiday without attendance → holiday, not MC."""
        self.env["resource.calendar.leaves"].create({
            "name": "MCFix Holiday",
            "calendar_id": False,
            "time_type": "leave",
            "date_from": datetime.combine(self.day2, time.min),
            "date_to": datetime.combine(self.day2, time(23, 59, 59)),
        })
        with self._freeze_at(self.day2, 12, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day2)["status"],
                         "holiday")

    def test_12_approved_leave_not_mc(self):
        """A validated leave day without attendance → leave, not MC."""
        leave_type = self.env["hr.leave.type"].search([
            ("requires_allocation", "=", False),
            ("leave_validation_type", "!=", "no_validation"),
        ], limit=1)
        if not leave_type:
            leave_type = self.env["hr.leave.type"].create({
                "name": "MCFix Unpaid",
                "requires_allocation": False,
                "leave_validation_type": "hr",
                "request_unit": "day",
            })
        self.env["hr.leave"].with_context(
            leave_skip_state_check=True,
        ).create({
            "name": "MCFix Leave",
            "employee_id": self.alice.id,
            "holiday_status_id": leave_type.id,
            "request_date_from": self.day,
            "request_date_to": self.day,
            "state": "validate",
        })
        with self._freeze_at(self.day, 12, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "leave")

    def test_13_weekend_not_mc(self):
        """A Saturday renders weekend — the MC gate is never reached."""
        with self._freeze_at(self.sat_day, 12, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.sat_day)["status"],
                         "weekend")

    # ══════════════════════════════════════════════════════════════════════
    # Mandated cases 14–16: timezone, buffer config, employee schedule
    # ══════════════════════════════════════════════════════════════════════

    def test_14_company_timezone_respected(self):
        """Same frozen instant, same UTC check-in (09:00): Alice (UTC
        office 09:30–18:30) is mid-day → present; Bob (Tokyo office
        09:00–17:00 JST, punch = 18:00 JST) is past 17:00 + 30 buffer →
        MC.  The threshold follows the company's own timezone."""
        self._open(self.alice, self.day, 9, 0)
        self._open(self.bob, self.day, 9, 0)
        with self._freeze_at(self.day, 9, 10):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Alice", self.day)["status"],
                         "present")
        self.assertEqual(self._cell(res, "MCFix Bob", self.day)["status"],
                         "missing_checkout")

    def test_15_buffer_config_changes_status(self):
        """19:05 with buffer 30 (threshold 19:00) → MC; raising the
        buffer to 120 (threshold 20:30) → not MC; dropping it to 0
        (threshold 18:30) → MC again.  Pure configuration, no code."""
        self._open(self.alice, self.day, 9, 28)
        with self._freeze_at(self.day, 19, 5):
            self.assertEqual(
                self._cell(self._dash(), "MCFix Alice", self.day)["status"],
                "missing_checkout")

            self.company.attendance_missing_checkout_buffer_minutes = 120
            self.assertEqual(
                self._cell(self._dash(), "MCFix Alice", self.day)["status"],
                "present")

            self.company.attendance_missing_checkout_buffer_minutes = 0
            self.assertEqual(
                self._cell(self._dash(), "MCFix Alice", self.day)["status"],
                "missing_checkout")

    def test_16_employee_specific_schedule_used(self):
        """Company C has no company calendar → Eve's own calendar
        (10:00–19:00 UTC) drives everything: a 10:20 arrival is late
        against HER 10:00 start (company grace 10), and the MC threshold
        is HER 19:00 end + buffer — 19:05 is still present, 19:35 is
        MC."""
        r = self.engine._get_scheduled_times(
            self.eve, fields.Datetime.to_datetime(_utc(self.day, 12, 0)))
        # scheduled times are aware datetimes in _get_scheduled_times'
        # return contract (time objects) — assert against local time.
        self.assertEqual((r[1].hour, r[1].minute), (10, 0))
        self.assertEqual((r[2].hour, r[2].minute), (19, 0))

        att = self._open(self.eve, self.day, 10, 20)
        with self._freeze_at(self.day, 12, 0):
            res = self._dash()
        self.assertEqual(self._cell(res, "MCFix Eve", self.day)["status"],
                         "late")

        with self._freeze_at(self.day, 19, 5):
            res = self._dash()
            # Still inside her end + buffer → the open record keeps the
            # late flag (never MC before the threshold).
            self.assertEqual(
                self._cell(res, "MCFix Eve", self.day)["status"], "late")
        with self._freeze_at(self.day, 19, 35):
            res = self._dash()
            self.assertEqual(
                self._cell(res, "MCFix Eve", self.day)["status"],
                "missing_checkout")
        self.assertFalse(att.check_out)
