"""Attendance Dashboard — Public Holiday status suite.

Every fixture is created through the ORM — no database ids, no XML ids of
this database's data, no dates tied to what happens to live in it.  A
Public Holiday is created exactly the way Time Off → Management → Public
Holidays creates one: a ``resource.calendar.leaves`` row with
``resource_id`` unset (global), optionally bound to one working-time
calendar.

Guarantees under test:

  - A Public Holiday cell renders ``holiday`` (the "H" the front-end
    already maps), never ``absent``.
  - Attendance worked on a holiday keeps its engine status and hours —
    worked time stays visible.
  - Holiday beats validated leave (core Odoo itself subtracts public
    holidays from leave durations — ``hr_holidays`` ``hr_leave.py``);
    leave on a normal day is unchanged.
  - A weekend keeps precedence over a holiday falling on it.
  - ``holiday_days`` / ``holidays_today`` statistics exist; holidays are
    excluded from absent counts.
  - Applicability follows core Odoo's ``_leave_intervals_batch`` rule:
    ``calendar_id`` unset → every calendar; ``calendar_id`` set → only
    employees on that calendar (tested across two companies' calendars
    and a calendar no employee uses).
  - Adding, editing or removing a holiday is reflected on the next call.
  - Month / year / employee / department / status=holiday filters
    compose with the holiday status; "Holiday" is offered as a status
    option.
  - ``get_employee_status`` (bus refresh) and ``get_employee_detail``
    (30-day mini calendar) agree with the matrix, so a refresh cannot
    regress an H back to Absent.
"""

from datetime import date, datetime, time, timedelta

from odoo import fields
from odoo.tests import common, tagged


def _as_date(value):
    if isinstance(value, datetime):
        return value.date()
    return fields.Date.from_string(str(value))


@tagged("post_install", "-at_install", "usl_dash_holiday")
class TestDashboardHoliday(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.company = cls.env.ref("base.main_company")

        # ── Calendar A: Mon–Fri 08:00–17:00 UTC (company A policy) ─────
        cls.calendar_a = cls.env["resource.calendar"].create({
            "name": "DashHol A 8-17 UTC",
            "company_id": cls.company.id,
            "tz": "UTC",
            "hours_per_day": 8.0,
        })
        # Odoo 19 default_get copies the company calendar's rows into new
        # calendars — drop the copies so the schedule is exactly ours.
        cls.calendar_a.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "DashHol A Work",
                "calendar_id": cls.calendar_a.id,
                "dayofweek": dayofweek,
                "hour_from": 8.0,
                "hour_to": 17.0,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar_a.id

        # ── Company B with its own calendar: Mon–Fri 09:00–16:00 ───────
        # (7 h/day — proves nothing assumes an 8-hour schedule)
        cls.company_b = cls.env["res.company"].create(
            {"name": "DashHol Company B"})
        cls.calendar_b = cls.env["resource.calendar"].create({
            "name": "DashHol B 9-16 UTC",
            "company_id": cls.company_b.id,
            "tz": "UTC",
            "hours_per_day": 7.0,
        })
        cls.calendar_b.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "DashHol B Work",
                "calendar_id": cls.calendar_b.id,
                "dayofweek": dayofweek,
                "hour_from": 9.0,
                "hour_to": 16.0,
                "day_period": "full_day",
            })
        cls.company_b.resource_calendar_id = cls.calendar_b.id

        # ── Calendar C: bound to no company and no employee ────────────
        cls.calendar_c = cls.env["resource.calendar"].create({
            "name": "DashHol C Orphan",
            "tz": "UTC",
            "hours_per_day": 8.0,
        })
        cls.calendar_c.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "DashHol C Work",
                "calendar_id": cls.calendar_c.id,
                "dayofweek": dayofweek,
                "hour_from": 8.0,
                "hour_to": 17.0,
                "day_period": "full_day",
            })

        # ── Anchor month: a fully-past month (~4 weeks back) ───────────
        cls.today = date.today()
        cls.test_day = cls.today
        while cls.test_day.weekday() >= 5:
            cls.test_day -= timedelta(days=1)
        anchor = cls.test_day - timedelta(days=28)
        cls.month_start = anchor.replace(day=1)
        cls.month, cls.year = cls.month_start.month, cls.month_start.year
        from calendar import monthrange as _monthrange
        cls.month_end = cls.month_start.replace(
            day=_monthrange(cls.month_start.year, cls.month_start.month)[1])

        # ── Pre-existing public holidays around the anchor month ───────
        # The suite runs on a live database that may already contain
        # global leaves.  Scan them BEFORE creating ours so every fixture
        # day below is guaranteed clean and assertions stay exact.
        scan_from = cls.month_start - timedelta(days=15)

        def _covered(domain_extra):
            domain = [
                ("resource_id", "=", False),
                ("time_type", "=", "leave"),
                ("date_from", "<",
                 fields.Datetime.to_string(cls.month_end + timedelta(days=1))),
                ("date_to", ">=", fields.Datetime.to_string(scan_from)),
            ] + domain_extra
            covered = set()
            for leave in cls.env["resource.calendar.leaves"].search(domain):
                d, end = _as_date(leave.date_from), _as_date(leave.date_to)
                while d <= end:
                    covered.add(d)
                    d += timedelta(days=1)
            return covered

        # days my calendar-A/B employees would already see as holiday
        cls.pre_holidays = _covered([
            ("calendar_id", "in",
             [False, cls.calendar_a.id, cls.calendar_b.id]),
        ])
        # days where hr_holidays forbids creating another holiday for the
        # same company (a global leave may not overlap ANY calendar's
        # holiday of that company — ``_check_compare_dates``)
        cls.constraint_dirty = _covered([
            ("company_id", "in", [cls.company.id, cls.company_b.id]),
        ])
        dirty = cls.pre_holidays | cls.constraint_dirty

        # 8 clean past weekdays (Mon–Fri, no pre-existing holiday)
        cls.wdays = []
        d = cls.month_start
        while d <= cls.month_end and len(cls.wdays) < 8:
            if d.weekday() < 5 and d not in dirty:
                cls.wdays.append(d)
            d += timedelta(days=1)
        assert len(cls.wdays) == 8, "not enough clean weekdays in anchor month"
        # A clean Saturday in the anchor month (weekend precedence test)
        cls.sat_day = cls.month_start
        while cls.sat_day.weekday() != 5 or cls.sat_day in dirty:
            cls.sat_day += timedelta(days=1)
        # A weekday in the PREVIOUS month (month-scoping test)
        prev_day = cls.month_start - timedelta(days=1)
        while prev_day.weekday() >= 5 or prev_day in dirty:
            prev_day -= timedelta(days=1)
        cls.prev_month_day = prev_day

        # ── Organisational records ─────────────────────────────────────
        cls.dept = cls.env["hr.department"].create(
            {"name": "DashHol Engineering"})

        def _emp(name, company, calendar):
            return cls.env["hr.employee"].create({
                "name": name,
                "company_id": company.id,
                "department_id": cls.dept.id,
                "resource_calendar_id": calendar.id,
                "tz": "UTC",
            })

        cls.alice = _emp("DashHol Alice", cls.company, cls.calendar_a)
        cls.bob = _emp("DashHol Bob", cls.company_b, cls.calendar_b)
        cls.carol = _emp("DashHol Carol", cls.company, cls.calendar_a)
        cls.dan = _emp("DashHol Dan", cls.company, cls.calendar_a)
        cls.eve = _emp("DashHol Eve", cls.company, cls.calendar_a)

        # ── Public Holidays (exactly what the Public Holidays form
        #    writes: resource_id stays unset) ───────────────────────────
        def _hol(name, day, calendar_id=False):
            return cls.env["resource.calendar.leaves"].create({
                "name": name,
                "calendar_id": calendar_id,
                "time_type": "leave",
                "date_from": datetime.combine(day, time.min),
                "date_to": datetime.combine(day, time(23, 59, 59)),
            })

        cls.hol_global_1 = _hol("DashHol H1 Global", cls.wdays[0])
        cls.hol_cal_b = _hol("DashHol H2 CalB", cls.wdays[1],
                             calendar_id=cls.calendar_b.id)
        cls.hol_global_2 = _hol("DashHol H3 Global", cls.wdays[2])
        cls.hol_global_3 = _hol("DashHol H4 Global", cls.wdays[3])
        cls.hol_saturday = _hol("DashHol H5 SatGlobal", cls.sat_day)
        # wdays[7]: the orphan-calendar holiday — kept on its own day so
        # test_17's global holiday can freely move onto wdays[6] (a
        # global leave may not overlap ANY same-company holiday).
        cls.hol_orphan_cal = _hol("DashHol HC Orphan", cls.wdays[7],
                                  calendar_id=cls.calendar_c.id)

        # ── Attendance ──────────────────────────────────────────────────
        Attendance = cls.env["hr.attendance"]

        def _att(emp, day, h_from, h_to):
            base = datetime.combine(day, time.min)
            vals = {"employee_id": emp.id,
                    "check_in": base.replace(hour=h_from)}
            if h_to is not None:
                vals["check_out"] = base.replace(hour=h_to)
            return Attendance.create(vals)

        cls._dan_holiday_att = _att(cls.dan, cls.wdays[3], 8, 17)  # on H4
        cls._alice_att = _att(cls.alice, cls.wdays[4], 8, 17)      # normal day
        cls._bob_att = _att(cls.bob, cls.wdays[4], 9, 16)          # calendar B day

        # ── Validated leave for carol spanning a holiday ───────────────
        leave_type = cls.env["hr.leave.type"].search([
            ("requires_allocation", "=", False),
            ("leave_validation_type", "!=", "no_validation"),
        ], limit=1)
        if not leave_type:
            leave_type = cls.env["hr.leave.type"].create({
                "name": "DashHol Unpaid",
                "requires_allocation": False,
                "leave_validation_type": "hr",
                "request_unit": "day",
            })
        cls.env["hr.leave"].with_context(
            leave_skip_state_check=True,
        ).create({
            "employee_id": cls.carol.id,
            "holiday_status_id": leave_type.id,
            "request_date_from": cls.wdays[2],   # H3 — holiday must win
            "request_date_to": cls.wdays[4],     # normal day — leave shows L
            "state": "validate",
        })

        cls.dash = cls.env["hr.attendance.dashboard"].with_context(
            allowed_company_ids=[cls.company.id, cls.company_b.id])

    # ── Helpers ───────────────────────────────────────────────────────────

    def _dash(self, **filters):
        filters.setdefault("month", self.month)
        filters.setdefault("year", self.year)
        return self.dash.get_dashboard_data(period="this_month", **filters)

    def _row(self, res, name):
        for row in res["matrix"]["employees"]:
            if row["name"] == name:
                return row
        return None

    def _cell(self, res, name, day):
        row = self._row(res, name)
        return (row or {}).get("daily_status", {}).get(day.day, {})

    def _expected_holidays_a(self):
        """Eve/alice's holiday dates in the anchor month (calendar A)."""
        mine = {self.wdays[0], self.wdays[2], self.wdays[3]}
        return self._restrict(mine | self.pre_holidays)

    def _restrict(self, days):
        """Keep only past working days of the anchor month (calendar A)."""
        return {
            d for d in days
            if self.month_start <= d <= self.month_end
            and d <= self.today and d.weekday() < 5
        }

    def _expected_absent_eve(self):
        """Eve has no attendance/leave: every past weekday that is neither
        weekend nor holiday is absent."""
        holidays = self._expected_holidays_a()
        count = 0
        d = self.month_start
        while d <= self.month_end:
            if d <= self.today and d.weekday() < 5 and d not in holidays:
                count += 1
            d += timedelta(days=1)
        return count

    # ── 1–2: baseline days unchanged ─────────────────────────────────────

    def test_01_normal_days_baseline(self):
        """Present and absent behave exactly as before on normal days."""
        res = self._dash()
        alice = self._cell(res, "DashHol Alice", self.wdays[4])
        self.assertEqual(alice.get("status"), "present")
        self.assertEqual(alice.get("hours"), 9.0)
        eve = self._cell(res, "DashHol Eve", self.wdays[4])
        self.assertEqual(eve.get("status"), "absent")

    def test_02_holiday_renders_h_not_absent(self):
        """A public holiday shows H with zero hours — never absent."""
        res = self._dash()
        for day in (self.wdays[0], self.wdays[2], self.wdays[3]):
            cell = self._cell(res, "DashHol Eve", day)
            self.assertEqual(cell.get("status"), "holiday",
                             f"day {day} should be H")
            self.assertEqual(cell.get("hours"), 0)
            self.assertEqual(cell.get("overtime"), 0)

    # ── 3–5: precedence ──────────────────────────────────────────────────

    def test_03_worked_time_on_holiday_stays_visible(self):
        """Attendance worked on a holiday keeps its engine status/hours."""
        res = self._dash()
        cell = self._cell(res, "DashHol Dan", self.wdays[3])
        self.assertEqual(cell.get("status"), "present")
        self.assertEqual(cell.get("hours"), 9.0)
        self.assertNotEqual(cell.get("status"), "holiday")

    def test_04_holiday_beats_validated_leave(self):
        """Core Odoo subtracts public holidays from leave durations, so a
        holiday never displays as leave."""
        res = self._dash()
        cell = self._cell(res, "DashHol Carol", self.wdays[2])
        self.assertEqual(cell.get("status"), "holiday")

    def test_05_leave_on_normal_day_unchanged(self):
        """Leave outside holidays still renders L."""
        res = self._dash()
        cell = self._cell(res, "DashHol Carol", self.wdays[4])
        self.assertEqual(cell.get("status"), "leave")

    # ── 6–7: weekends ────────────────────────────────────────────────────

    def test_06_weekend_without_holiday_unchanged(self):
        res = self._dash()
        some_sunday = self.sat_day + timedelta(days=1)
        self.assertEqual(
            self._cell(res, "DashHol Eve", some_sunday).get("status"),
            "weekend")

    def test_07_holiday_on_weekend_shows_weekend(self):
        """Documented precedence: weekend wins over a holiday."""
        res = self._dash()
        self.assertEqual(
            self._cell(res, "DashHol Eve", self.sat_day).get("status"),
            "weekend")

    # ── 8: statistics ────────────────────────────────────────────────────

    def test_08_holiday_not_counted_absent(self):
        res = self._dash()
        row = self._row(res, "DashHol Eve")
        self.assertEqual(row["absent_days"], self._expected_absent_eve())
        # every holiday day is excluded from the absent count
        for day in self._expected_holidays_a():
            self.assertNotEqual(
                row["daily_status"][day.day].get("status"), "absent")

    # ── 9–12: calendar applicability ─────────────────────────────────────

    def test_09_global_holiday_applies_to_all_calendars(self):
        res = self._dash()
        self.assertEqual(
            self._cell(res, "DashHol Alice", self.wdays[0]).get("status"),
            "holiday")
        self.assertEqual(
            self._cell(res, "DashHol Bob", self.wdays[0]).get("status"),
            "holiday")

    def test_10_calendar_specific_holiday_scoping(self):
        """A holiday bound to calendar B applies to B's employees only."""
        res = self._dash()
        self.assertEqual(
            self._cell(res, "DashHol Bob", self.wdays[1]).get("status"),
            "holiday")
        self.assertEqual(
            self._cell(res, "DashHol Alice", self.wdays[1]).get("status"),
            "absent")

    def test_11_unused_calendar_holiday_ignored(self):
        """A holiday on a calendar nobody uses applies to nobody."""
        res = self._dash()
        for name in ("DashHol Alice", "DashHol Eve", "DashHol Bob"):
            self.assertEqual(
                self._cell(res, name, self.wdays[7]).get("status"),
                "absent",
                f"{name} must not see the orphan-calendar holiday")

    def test_12_second_calendar_own_hours(self):
        """Calendar B's 7-hour day is respected — nothing assumes 8 h."""
        res = self._dash()
        cell = self._cell(res, "DashHol Bob", self.wdays[4])
        self.assertEqual(cell.get("status"), "present")
        self.assertEqual(cell.get("hours"), 7.0)

    # ── 13–14: counters / KPI ────────────────────────────────────────────

    def test_13_multiple_holidays_counted_per_employee(self):
        res = self._dash()
        row = self._row(res, "DashHol Eve")
        self.assertEqual(row["holiday_days"], len(self._expected_holidays_a()))
        # the weekend holiday (H5) and the B-only holiday (H2) are not
        # counted for Eve — implicit in the expected set, asserted for
        # readability below.
        self.assertNotEqual(row["holiday_days"],
                            len(self._expected_holidays_a()) + 2)

    def test_14_kpi_holidays_today_key(self):
        res = self._dash()
        self.assertIn("holidays_today", res["kpi"])
        self.assertIsInstance(res["kpi"]["holidays_today"], int)

    # ── 15–16: filters ───────────────────────────────────────────────────

    def test_15_status_filter_holiday(self):
        res = self._dash(status="holiday")
        names = {e["name"] for e in res["matrix"]["employees"]}
        expected = {"DashHol Alice", "DashHol Bob", "DashHol Carol",
                    "DashHol Dan", "DashHol Eve"}
        self.assertTrue(expected.issubset(names))
        # non-qualifying days are blanked for surviving rows
        self.assertEqual(
            self._cell(res, "DashHol Eve", self.wdays[4]).get("status"), "")

    def test_16_status_filter_option_listed(self):
        res = self._dash()
        ids = [o["id"] for o in res["filters"]["statuses"]]
        self.assertIn("holiday", ids)
        names = [o["name"] for o in res["filters"]["statuses"]]
        self.assertIn("Holiday", names)
        # the pre-existing options are untouched
        for legacy in ("present", "late", "absent", "leave"):
            self.assertIn(legacy, ids)

    # ── 17: reactivity ───────────────────────────────────────────────────

    def test_17_holiday_crud_reactivity(self):
        wd5, wd6 = self.wdays[5], self.wdays[6]
        res = self._dash(employee_id=self.eve.id)
        self.assertEqual(self._cell(res, "DashHol Eve", wd5).get("status"),
                         "absent")

        # ── create → H appears ──
        new_hol = self.env["resource.calendar.leaves"].create({
            "name": "DashHol HX Global",
            "time_type": "leave",
            "date_from": datetime.combine(wd5, time.min),
            "date_to": datetime.combine(wd5, time(23, 59, 59)),
        })
        res = self._dash(employee_id=self.eve.id)
        self.assertEqual(self._cell(res, "DashHol Eve", wd5).get("status"),
                         "holiday")

        # ── edit (move the date) → old day reverts, new day becomes H ──
        new_hol.write({
            "date_from": datetime.combine(wd6, time.min),
            "date_to": datetime.combine(wd6, time(23, 59, 59)),
        })
        res = self._dash(employee_id=self.eve.id)
        self.assertEqual(self._cell(res, "DashHol Eve", wd5).get("status"),
                         "absent")
        self.assertEqual(self._cell(res, "DashHol Eve", wd6).get("status"),
                         "holiday")

        # ── remove → day reverts to absent ──
        new_hol.unlink()
        res = self._dash(employee_id=self.eve.id)
        self.assertEqual(self._cell(res, "DashHol Eve", wd6).get("status"),
                         "absent")
        row = self._row(res, "DashHol Eve")
        self.assertEqual(row["holiday_days"], len(self._expected_holidays_a()))

    # ── 18–20: filter composition ────────────────────────────────────────

    def test_18_month_year_scoping(self):
        """The holiday applies only in its own month."""
        res = self._dash(month=self.prev_month_day.month,
                         year=self.prev_month_day.year,
                         employee_id=self.eve.id)
        row = self._row(res, "DashHol Eve")
        self.assertEqual(
            row["daily_status"][self.prev_month_day.day].get("status"),
            "absent")

    def test_19_employee_filter_with_holiday(self):
        res = self._dash(employee_id=self.eve.id)
        dashhol = [e["name"] for e in res["matrix"]["employees"]
                   if e["name"].startswith("DashHol ")]
        self.assertEqual(dashhol, ["DashHol Eve"])
        self.assertEqual(
            self._cell(res, "DashHol Eve", self.wdays[0]).get("status"),
            "holiday")

    def test_20_department_filter_with_holiday(self):
        res = self._dash(department_id=self.dept.id)
        dashhol = sorted(e["name"] for e in res["matrix"]["employees"]
                         if e["name"].startswith("DashHol "))
        self.assertEqual(dashhol, ["DashHol Alice", "DashHol Bob",
                                   "DashHol Carol", "DashHol Dan",
                                   "DashHol Eve"])
        self.assertEqual(
            self._cell(res, "DashHol Eve", self.wdays[0]).get("status"),
            "holiday")

    # ── 21–23: other RPC surfaces ────────────────────────────────────────

    def test_21_get_employee_status_matches_matrix(self):
        """The bus-refresh RPC must agree with the matrix (no H→Absent
        regression after a refresh)."""
        status = self.dash.get_employee_status(
            self.eve.id, month=self.month, year=self.year)
        row = status["employee"]
        self.assertEqual(row["daily_status"][self.wdays[0].day]["status"],
                         "holiday")
        self.assertEqual(row["holiday_days"],
                         len(self._expected_holidays_a()))
        self.assertEqual(row["absent_days"], self._expected_absent_eve())

    def test_22_employee_detail_mini_calendar(self):
        """The 30-day mini calendar shows the holiday too."""
        # A recent Mon–Thu day (the mini calendar hardcodes Fri/Sat as
        # weekend, so avoid Friday for this assertion), also clear of any
        # existing same-company holiday (hr_holidays overlap constraint).
        detail_day = self.today
        while (detail_day.weekday() not in (0, 1, 2, 3)
               or self.env["resource.calendar.leaves"].search([
                   ("resource_id", "=", False),
                   ("company_id", "in",
                    [self.company.id, self.company_b.id]),
                   ("date_from", "<=",
                    fields.Datetime.to_string(
                        datetime.combine(detail_day, time(23, 59, 59)))),
                   ("date_to", ">=",
                    fields.Datetime.to_string(
                        datetime.combine(detail_day, time.min)))])):
            detail_day -= timedelta(days=1)
        self.env["resource.calendar.leaves"].create({
            "name": "DashHol HToday Global",
            "time_type": "leave",
            "date_from": datetime.combine(detail_day, time.min),
            "date_to": datetime.combine(detail_day, time(23, 59, 59)),
        })
        detail = self.dash.get_employee_detail(self.eve.id)
        self.assertTrue(detail)
        entry = next(d for d in detail["calendar"]
                     if d["date"] == str(detail_day))
        self.assertEqual(entry["status"], "holiday")
        # and the matrix agrees for that month
        res = self._dash(month=detail_day.month, year=detail_day.year,
                         employee_id=self.eve.id)
        self.assertEqual(
            self._cell(res, "DashHol Eve", detail_day).get("status"),
            "holiday")

    def test_23_department_breakdown_excludes_holiday_absent(self):
        """On a holiday covering today, the breakdown must not report the
        department's members as absent."""
        self.env["resource.calendar.leaves"].create({
            "name": "DashHol HBreakdown Global",
            "time_type": "leave",
            "date_from": fields.Datetime.to_string(
                fields.Datetime.now().replace(hour=0, minute=0, second=0)),
            "date_to": fields.Datetime.to_string(
                fields.Datetime.now().replace(hour=23, minute=59, second=59)),
        })
        breakdown = self.dash.get_department_breakdown()
        row = next(d for d in breakdown if d["department"] == "DashHol Engineering")
        self.assertEqual(row["absent"], 0)
        self.assertGreater(row["total_employees"], 0)

    def test_24_holiday_only_view_counts_nobody_absent(self):
        """Viewing only holiday days (status=holiday), no employee is
        absent — holidays never inflate the Absent KPI."""
        res = self._dash(status="holiday")
        expected = {"DashHol Alice", "DashHol Bob", "DashHol Carol",
                    "DashHol Dan", "DashHol Eve"}
        self.assertTrue(expected.issubset(
            {e["name"] for e in res["matrix"]["employees"]}))
        self.assertEqual(res["kpi"]["absent_today"], 0)
        for row in res["matrix"]["employees"]:
            if row["name"] in expected:
                self.assertEqual(row["absent_days"], 0)
