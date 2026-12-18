"""Late / Absent Attendance Report wizard — data-rule suite.

The report must compute EXACTLY what the Attendance Dashboard cells show
(user rule: validated Time Off and public holidays are never Absent;
only record-less working days count).  Every fixture is created through
the ORM; the anchor month is fully in the past and pre-existing global
holidays are scanned first so assertions stay exact on a live database.

Guarantees under test:

  - Late days: working day with a `late`/`late_early` attendance record
    and NO validated Time Off that day.
  - Late on a validated-leave day does NOT count (dashboard precedence:
    leave + attendance displays as leave).
  - Absent days: past working day with no record, no validated leave and
    no public holiday.
  - Threshold: "more than N" applies to the Late section only — the
    Absent section always shows actual counts.
  - Report is scoped to the active company only.
  - Modes: late-only / absent-only / both populate the right sections.
  - Rows are grouped by department, ordered by code; totals sum days.
"""

import calendar as py_calendar
from datetime import date, datetime, time, timedelta

from odoo import fields
from odoo.tests import common, tagged


def _as_date(value):
    if isinstance(value, datetime):
        return value.date()
    return fields.Date.from_string(str(value))


@tagged("post_install", "-at_install", "usl_report_wizard")
class TestAttendanceReportWizard(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.company = cls.env.ref("base.main_company")
        cls.company.attendance_late_grace_minutes = 0

        # ── Calendar: Mon–Fri 08:00–17:00 UTC ──────────────────────────
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "RepWiz 8-17 UTC",
            "company_id": cls.company.id,
            "tz": "UTC",
            "hours_per_day": 8.0,
        })
        cls.calendar.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "RepWiz Work",
                "calendar_id": cls.calendar.id,
                "dayofweek": dayofweek,
                "hour_from": 8.0,
                "hour_to": 17.0,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar.id

        # ── Second company (scoping test) ──────────────────────────────
        # Its auto-created calendar is EMPTY (it copies from the company's
        # own not-yet-existing calendar) — every day would be non-working
        # and Olaf's punches would classify as "present".  Point it at
        # the test calendar BEFORE any attendance record is computed.
        cls.company_b = cls.env["res.company"].create(
            {"name": "RepWiz Company B"})
        cls.company_b.resource_calendar_id = cls.calendar.id

        # ── Anchor month: fully past (~4 weeks back) ───────────────────
        cls.today = date.today()
        anchor = cls.today - timedelta(days=28)
        while anchor.weekday() != 0:          # back to a Monday
            anchor -= timedelta(days=1)
        cls.month_start = anchor.replace(day=1)
        cls.month = cls.month_start.month
        cls.year = cls.month_start.year
        cls.month_end = cls.month_start.replace(
            day=py_calendar.monthrange(cls.year, cls.month)[1])

        # ── Scan pre-existing global holidays (live-database safety) ──
        covered = set()
        for leave in cls.env["resource.calendar.leaves"].search([
            ("resource_id", "=", False),
            ("time_type", "=", "leave"),
            ("date_from", "<", fields.Datetime.to_string(
                cls.month_end + timedelta(days=1))),
            ("date_to", ">=", fields.Datetime.to_string(cls.month_start)),
            "|", ("calendar_id", "=", False),
                 ("calendar_id", "=", cls.calendar.id),
        ]):
            d, end = _as_date(leave.date_from), _as_date(leave.date_to)
            while d <= end:
                covered.add(d)
                d += timedelta(days=1)
        cls.pre_holidays = {
            d for d in covered if cls.month_start <= d <= cls.month_end}

        # 8 clean past weekdays in the anchor month
        cls.wdays = []
        d = cls.month_start
        while d <= cls.month_end and len(cls.wdays) < 8:
            if (d.weekday() < 5 and d <= cls.today
                    and d not in cls.pre_holidays):
                cls.wdays.append(d)
            d += timedelta(days=1)
        assert len(cls.wdays) == 8, "not enough clean weekdays in anchor month"

        # ── One public holiday of our own ─────────────────────────────
        cls.holiday_day = cls.wdays[3]
        cls.env["resource.calendar.leaves"].create({
            "name": "RepWiz Holiday",
            "time_type": "leave",
            "date_from": datetime.combine(cls.holiday_day, time.min),
            "date_to": datetime.combine(cls.holiday_day, time(23, 59, 59)),
        })
        # hr_holidays forbids overlapping same-company global leaves
        cls.constraint_dirty = cls.pre_holidays | {cls.holiday_day}

        # ── Employees ──────────────────────────────────────────────────
        cls.dept = cls.env["hr.department"].create(
            {"name": "RepWiz Engineering"})
        cls.dept2 = cls.env["hr.department"].create(
            {"name": "RepWiz Accounts"})

        def _emp(name, company, dept, barcode):
            return cls.env["hr.employee"].create({
                "name": name,
                "company_id": company.id,
                "department_id": dept.id,
                "resource_calendar_id": cls.calendar.id,
                "tz": "UTC",
                "barcode": barcode,
            })

        # barcodes chosen so department order (by min code) differs from
        # name order: Accounts (Abby 9001) sorts before Engineering
        # (Larry 9002) in the Absent section.
        cls.abby = _emp("RepWiz Abby", cls.company, cls.dept2, "9001")
        cls.larry = _emp("RepWiz Larry", cls.company, cls.dept, "9002")
        cls.lena = _emp("RepWiz Lena", cls.company, cls.dept, "9004")
        cls.olaf = _emp("RepWiz Olaf", cls.company_b, cls.dept, "9003")

        cls.contract_type = cls.env.ref(
            "hr.hr_contract_type_employee", raise_if_not_found=False)
        if cls.contract_type:
            cls.larry.contract_type_id = cls.contract_type

        # ── Attendance ─────────────────────────────────────────────────
        Attendance = cls.env["hr.attendance"]

        def _att(emp, day, h_from, h_to):
            base = datetime.combine(day, time.min)
            vals = {"employee_id": emp.id,
                    "check_in": base + timedelta(hours=h_from)}
            if h_to is not None:
                vals["check_out"] = base + timedelta(hours=h_to)
            return Attendance.create(vals)

        # Larry: on-time day + 2 late days + 1 late day ON a validated
        # leave day (must NOT count as late — dashboard precedence).
        cls._att_larry_ontime = _att(cls.larry, cls.wdays[0], 8, 17)
        cls._att_larry_late1 = _att(cls.larry, cls.wdays[1], 8.75, 17)
        cls._att_larry_late2 = _att(cls.larry, cls.wdays[2], 9, 17)
        # Lena: 2 on-time days; the rest of her month is validated leave.
        cls._att_lena1 = _att(cls.lena, cls.wdays[0], 8, 17)
        cls._att_lena2 = _att(cls.lena, cls.wdays[1], 8, 17)
        # Olaf (company B): one late day — must never appear in the
        # company-A report.
        cls._att_olaf = _att(cls.olaf, cls.wdays[1], 9, 17)

        # ── Validated Time Off ────────────────────────────────────────
        leave_type = cls.env["hr.leave.type"].search([
            ("requires_allocation", "=", False),
            ("leave_validation_type", "!=", "no_validation"),
        ], limit=1)
        if not leave_type:
            leave_type = cls.env["hr.leave.type"].create({
                "name": "RepWiz Unpaid",
                "requires_allocation": False,
                "leave_validation_type": "hr",
                "request_unit": "day",
            })

        def _leave(emp, day_from, day_to, state="validate"):
            return cls.env["hr.leave"].with_context(
                leave_skip_state_check=True,
            ).create({
                "employee_id": emp.id,
                "holiday_status_id": leave_type.id,
                "request_date_from": day_from,
                "request_date_to": day_to,
                "state": state,
            })

        # Larry: leave on wdays[5] — and a late attendance ON that same
        # day (leave + attendance → leave, not late).
        cls._larry_leave = _leave(cls.larry, cls.wdays[5], cls.wdays[5])
        cls._att_larry_on_leave = _att(cls.larry, cls.wdays[5], 9, 17)
        # Lena: validated leave covering EVERY other past working day of
        # the anchor month (she has no attendance there).
        cls._lena_leave = _leave(cls.lena, cls.month_start, cls.month_end)
        # Non-validated (confirm) leave for Abby on wdays[0]: must NOT
        # protect the day — pending leave is not approved Time Off.
        cls._abby_pending = _leave(cls.abby, cls.wdays[0], cls.wdays[0],
                                   state="confirm")

    # ── Helpers ───────────────────────────────────────────────────────────

    def _build(self, mode="both", threshold=0, company=None):
        wiz = self.env["usl.attendance.report.wizard"].create({
            "month": str(self.month),
            "year": self.year,
            "report_mode": mode,
            "late_days_threshold": threshold,
        })
        if company is not None:
            wiz = wiz.with_company(company)
        return wiz._build_report_data()

    def _rows(self, data, section="late"):
        """Only this suite's fixtures — the live database may hold other
        employees in the anchor month; exact-set assertions must be
        immune to them."""
        return [row for group in data[section]["groups"]
                for row in group["rows"]
                if row["name"].startswith("RepWiz ")]

    def _working_days(self):
        """Past Mon–Fri days of the anchor month excluding holidays."""
        return {
            d for d in self._all_month_days()
            if d.weekday() < 5 and d <= self.today
        } - self.pre_holidays - {self.holiday_day}

    def _all_month_days(self):
        d, days = self.month_start, []
        while d <= self.month_end:
            days.append(d)
            d += timedelta(days=1)
        return set(days)

    # ── Late section ──────────────────────────────────────────────────────

    def test_01_late_days_counted(self):
        data = self._build()
        rows = {r["name"]: r for r in self._rows(data, "late")}
        self.assertEqual(rows["RepWiz Larry"]["days"], 2)
        self.assertEqual(
            rows["RepWiz Larry"]["code"], "9002")
        self.assertNotIn("RepWiz Abby", rows)
        self.assertNotIn("RepWiz Lena", rows)

    def test_02_late_on_leave_day_not_late(self):
        """Larry's 3rd late punch sits on his validated leave day —
        dashboard precedence (leave + attendance → leave) keeps late=2."""
        data = self._build()
        rows = {r["name"]: r for r in self._rows(data, "late")}
        self.assertEqual(rows["RepWiz Larry"]["days"], 2)

    def test_03_job_type_from_contract(self):
        if not self.contract_type:
            self.skipTest("hr contract types not installed")
        data = self._build()
        rows = {r["name"]: r for r in self._rows(data, "late")}
        self.assertEqual(rows["RepWiz Larry"]["job_type"],
                         self.contract_type.name)

    def test_04_threshold_filters_late_only(self):
        # Larry has 2 late days: excluded at threshold 2 ("more than 2"),
        # included at threshold 1 and 0.
        data = self._build(threshold=2)
        self.assertEqual(self._rows(data, "late"), [])
        data = self._build(threshold=1)
        rows = {r["name"]: r for r in self._rows(data, "late")}
        self.assertEqual(rows["RepWiz Larry"]["days"], 2)
        # Threshold never touches the absent section: Abby (no records)
        # still appears with her full count.
        absent = {r["name"]: r for r in self._rows(data, "absent")}
        self.assertIn("RepWiz Abby", absent)

    # ── Absent section ────────────────────────────────────────────────────

    def test_05_absent_counts_recordless_working_days(self):
        data = self._build()
        absent = {r["name"]: r for r in self._rows(data, "absent")}
        # Abby's only leave is PENDING (state=confirm) — it does not
        # protect the day, so every past working day counts as absent.
        expected_abby = len(self._working_days())
        self.assertEqual(absent["RepWiz Abby"]["days"], expected_abby)

    def test_06_validated_leave_not_absent(self):
        """Lena's whole month is validated leave except her 2 attendance
        days → zero absences (Sick/Casual/approved leave is never absent)."""
        data = self._build()
        absent = {r["name"]: r for r in self._rows(data, "absent")}
        self.assertNotIn("RepWiz Lena", absent)

    def test_07_public_holiday_not_absent(self):
        data = self._build()
        absent = {r["name"]: r for r in self._rows(data, "absent")}
        # _working_days() already excludes the holiday; a regression
        # that counted holidays as absent would inflate the number.
        expected_abby = len(self._working_days())
        self.assertEqual(absent["RepWiz Abby"]["days"], expected_abby)

    def test_08_attendance_protects_from_absent(self):
        data = self._build()
        absent = {r["name"]: r for r in self._rows(data, "absent")}
        expected_larry = len(
            self._working_days()
            - {self.wdays[0], self.wdays[1], self.wdays[2], self.wdays[5]})
        self.assertEqual(absent["RepWiz Larry"]["days"], expected_larry)

    def test_09_future_month_empty(self):
        # A GENUINELY future month: today+7d from the 28th always lands
        # next month (the anchor month +1 can still be the current one).
        future = (self.today.replace(day=28) + timedelta(days=7)).replace(day=1)
        wiz = self.env["usl.attendance.report.wizard"].create({
            "month": str(future.month),
            "year": future.year,
            "report_mode": "both",
        })
        data = wiz._build_report_data()
        self.assertEqual(data["late"]["groups"], [])
        self.assertEqual(data["absent"]["groups"], [])

    # ── Scoping / modes / shape ───────────────────────────────────────────

    def test_10_company_scoping(self):
        data = self._build(company=self.company)
        names = {r["name"] for r in self._rows(data, "late")}
        self.assertNotIn("RepWiz Olaf", names)
        absent_names = {r["name"] for r in self._rows(data, "absent")}
        self.assertNotIn("RepWiz Olaf", absent_names)
        self.assertEqual(data["company"]["name"], self.company.name)
        # … and from company B, Olaf is there and the A-team is not.
        data_b = self._build(company=self.company_b)
        self.assertIn("RepWiz Olaf",
                      {r["name"] for r in self._rows(data_b, "late")})
        self.assertNotIn("RepWiz Larry",
                         {r["name"] for r in self._rows(data_b, "late")})
        self.assertEqual(data_b["company"]["name"], self.company_b.name)

    def test_11_modes(self):
        late_only = self._build(mode="late")
        self.assertTrue(late_only["late"]["groups"])
        self.assertEqual(late_only["absent"]["groups"], [])
        self.assertEqual(late_only["mode"], "late")
        absent_only = self._build(mode="absent")
        self.assertEqual(absent_only["late"]["groups"], [])
        self.assertTrue(absent_only["absent"]["groups"])
        both = self._build(mode="both")
        self.assertTrue(both["late"]["groups"])
        self.assertTrue(both["absent"]["groups"])

    def test_12_grouping_order_and_totals(self):
        data = self._build()
        # Departments ordered by their lowest employee code:
        # Accounts (Abby 9001) before Engineering (Larry 9002) —
        # asserted on their relative position among ALL departments.
        absent_depts = [g["department"] for g in data["absent"]["groups"]]
        self.assertIn("RepWiz Accounts", absent_depts)
        self.assertIn("RepWiz Engineering", absent_depts)
        self.assertLess(
            absent_depts.index("RepWiz Accounts"),
            absent_depts.index("RepWiz Engineering"))
        # rows inside a group are code-ascending (checked on our rows;
        # the property holds for the whole table by construction)
        rows = self._rows(data, "absent")
        codes = [r["code"] for r in rows]
        self.assertEqual(codes, sorted(codes))
        # totals ≥ sum of our rows (other live employees may add more,
        # so assert on our slice being included in the total)
        ours = sum(r["days"] for r in rows)
        self.assertGreaterEqual(data["absent"]["total_days"], ours)

    def test_13_period_and_footer_payload(self):
        data = self._build()
        self.assertEqual(data["period"]["from"],
                         self.month_start.strftime("%d-%b-%Y"))
        self.assertEqual(data["period"]["to"],
                         self.month_end.strftime("%d-%b-%Y"))
        self.assertEqual(data["company"]["website"],
                         self.company.website or "")
        self.assertRegex(data["print_datetime"], r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$")

    def test_14_print_action_returns_report(self):
        wiz = self.env["usl.attendance.report.wizard"].create({
            "month": str(self.month),
            "year": self.year,
            "report_mode": "late",
        })
        action = wiz.action_print_report()
        self.assertEqual(action["type"], "ir.actions.report")
        self.assertTrue(action["report_name"])
        # The web client's download-URL builder (getReportUrl) only puts
        # the ids in the URL when action.data is EMPTY — a payload makes
        # it send ?options=... with no ids and the render route then has
        # no docids.  So the action must carry the ids and NO payload.
        self.assertEqual(action["context"]["active_ids"], wiz.ids)
        self.assertFalse(action.get("data"))

    def test_15_constraints(self):
        from odoo.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            self.env["usl.attendance.report.wizard"].create({
                "month": "6", "year": 1999, "report_mode": "late"})
        with self.assertRaises(ValidationError):
            self.env["usl.attendance.report.wizard"].create({
                "month": "6", "year": self.year,
                "report_mode": "late", "late_days_threshold": -1})
