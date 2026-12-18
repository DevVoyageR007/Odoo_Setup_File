# usl.attendances — Late / Absent Attendance Report wizard
#
# PDF report modelled on the legacy "Salary Deduction Due to Delay"
# report (same table design, branch + deduction columns dropped).
#
# Data rules (mirroring the Attendance Dashboard cells — no independent
# attendance math is invented here):
#   * Late day    — a day with an attendance record whose stored engine
#                   status is late / late_early, and which is NOT also a
#                   validated Time Off day (dashboard precedence: a day
#                   with both counts as leave).
#   * Absent day  — a PAST working day (employee calendar) with NO
#                   attendance record, NO validated Time Off (Sick /
#                   Casual / any approved leave) and NO public holiday
#                   (global resource.calendar.leaves).
#
# All computation delegates to the canonical calculation engine and the
# dashboard's own day-classification helpers (_is_non_working_day,
# _get_public_holiday_dates) so the report can never disagree with the
# dashboard matrix.

import calendar as py_calendar
from collections import defaultdict
from datetime import date, datetime, timedelta

import pytz

from odoo import api, fields, models
from odoo.exceptions import ValidationError


def _month_selection():
    return [(str(m), py_calendar.month_name[m]) for m in range(1, 13)]


class AttendanceReportWizard(models.TransientModel):
    _name = "usl.attendance.report.wizard"
    _description = "Late / Absent Attendance Report"

    month = fields.Selection(
        _month_selection(), string="Month", required=True,
        default=lambda self: str(fields.Date.today().month),
    )
    year = fields.Integer(
        string="Year", required=True,
        default=lambda self: fields.Date.today().year,
    )
    report_mode = fields.Selection(
        [
            ("late", "Late Only"),
            ("absent", "Absent Only"),
            ("both", "Late & Absent (two separate documents)"),
        ],
        string="Report Type", required=True, default="late",
    )
    late_days_threshold = fields.Integer(
        string="Late Days More Than", default=0,
        help="Only include employees whose late-day count is MORE than this "
             "number (e.g. 5 shows only employees late more than 5 days).\n"
             "Applies to the Late section only — the Absent section always "
             "shows every employee with at least one absent day.",
    )

    # ── constraints ────────────────────────────────────────────────────

    @api.constrains("year")
    def _check_year(self):
        for wizard in self:
            if not 2000 <= wizard.year <= 2100:
                raise ValidationError("Year must be between 2000 and 2100.")

    @api.constrains("late_days_threshold")
    def _check_threshold(self):
        for wizard in self:
            if wizard.late_days_threshold < 0:
                raise ValidationError(
                    "Late days threshold cannot be negative.")

    # ── helpers ────────────────────────────────────────────────────────

    def _report_company(self):
        """The report is always scoped to the user's active company —
        whichever company the report is generated from, only that
        company's data is shown."""
        return self.env.company

    def _company_tz(self, company):
        return pytz.timezone(company.attendance_timezone or "UTC")

    def _emp_code(self, employee):
        """Employee code — the device barcode, with the same fallback the
        dashboard uses."""
        return employee.barcode or "EMP-%03d" % employee.id

    # ── data computation ───────────────────────────────────────────────

    def _build_report_data(self):
        self.ensure_one()
        company = self._report_company()
        tz = self._company_tz(company)
        engine = self.env["attendance.calculation.engine"]
        dashboard = self.env["hr.attendance.dashboard"]

        month = int(self.month)
        date_from = date(self.year, month, 1)
        date_to = date(
            self.year, month, py_calendar.monthrange(self.year, month)[1])

        # ── month boundaries in the company timezone, converted to UTC ──
        # (±1 day buffer; days are bucketed per employee local date, the
        # same timezone discipline the engine uses)
        utc_from = tz.localize(datetime.combine(
            date_from - timedelta(days=1), datetime.min.time(),
        )).astimezone(pytz.UTC).replace(tzinfo=None)
        utc_to = tz.localize(datetime.combine(
            date_to + timedelta(days=1), datetime.min.time(),
        )).astimezone(pytz.UTC).replace(tzinfo=None)

        employees = self.env["hr.employee"].sudo().search([
            ("company_id", "=", company.id),
            ("active", "=", True),
        ])

        # ── attendance records bucketed by (employee, local date) ───────
        # ONE record per employee per day is the module's day-based model;
        # if several ever exist the earliest-created (first punch) wins,
        # matching the engine's compute_summary day grouping.
        attendances = self.env["hr.attendance"].sudo().search([
            ("employee_id", "in", employees.ids),
            ("check_in", ">=", fields.Datetime.to_string(utc_from)),
            ("check_in", "<", fields.Datetime.to_string(utc_to)),
        ], order="id")
        day_record = {}          # (emp_id, local date) -> attendance
        att_days = defaultdict(set)   # emp_id -> {local dates with a record}
        for att in attendances:
            local = engine._utc_to_local(att.check_in, att.employee_id)
            if not local:
                continue
            day = local.date()
            if not date_from <= day <= date_to:
                continue
            key = (att.employee_id.id, day)
            if key not in day_record:
                day_record[key] = att
            att_days[att.employee_id.id].add(day)

        # ── validated Time Off days (any approved leave type) ───────────
        leave_days = defaultdict(set)   # emp_id -> {local dates}
        if "hr.leave" in self.env and employees:
            leaves = self.env["hr.leave"].sudo().search([
                ("state", "=", "validate"),
                ("employee_id", "in", employees.ids),
                ("date_from", "<", fields.Datetime.to_string(utc_to)),
                ("date_to", ">=", fields.Datetime.to_string(utc_from)),
            ])
            for leave in leaves:
                span_from = max(leave.date_from.date(), date_from)
                span_to = min(leave.date_to.date(), date_to)
                current = span_from
                while current <= span_to:
                    leave_days[leave.employee_id.id].add(current)
                    current += timedelta(days=1)

        # ── public holidays (global resource.calendar.leaves) ───────────
        holiday_dates = dashboard._get_public_holiday_dates(
            employees, date_from, date_to)

        today = datetime.now(tz).date()
        all_dates = [date_from + timedelta(days=i) for i in
                     range((date_to - date_from).days + 1)]

        late_count = defaultdict(int)
        absent_count = defaultdict(int)

        # Only compute the section(s) the selected mode prints.  The
        # absent sweep is the expensive pass (every calendar day × every
        # employee); skipping it for a late-only report keeps big months
        # cheap.  The skipped section ships as an empty structure so the
        # template (and any caller) always sees the same shape.
        compute_late = self.report_mode in ("late", "both")
        compute_absent = self.report_mode in ("absent", "both")

        for emp in employees:
            eid = emp.id

            # Late days — day has an attendance record with a late engine
            # status AND is not a validated leave day (dashboard cell
            # precedence: leave + attendance displays as leave).  Non-
            # working days are skipped exactly like the dashboard matrix,
            # which classifies such cells as "weekend" before ever
            # looking at the attendance.
            if compute_late:
                for day in att_days.get(eid, ()):
                    if day in leave_days.get(eid, ()):
                        continue
                    if dashboard._is_non_working_day(emp, day):
                        continue
                    att = day_record.get((eid, day))
                    if att and att.attendance_status in ("late", "late_early"):
                        late_count[eid] += 1

            # Absent days — past working day with no record, no validated
            # leave and no public holiday (the dashboard's "A" cells).
            if compute_absent:
                for day in all_dates:
                    if day > today:
                        continue
                    if day in att_days.get(eid, ()):
                        continue
                    if day in leave_days.get(eid, ()):
                        continue
                    if day in holiday_dates.get(eid, ()):
                        continue
                    if dashboard._is_non_working_day(emp, day):
                        continue
                    absent_count[eid] += 1

        # ── rows ────────────────────────────────────────────────────────
        threshold = self.late_days_threshold
        late_rows = []
        absent_rows = []
        for emp in employees:
            code = self._emp_code(emp)
            common = {
                "code": code,
                "name": emp.name or "",
                "designation": emp.job_title or "",
                "job_type": emp.contract_type_id.name or "",
                "department": emp.department_id.name or "",
            }
            if late_count.get(emp.id, 0) > threshold:
                late_rows.append(dict(
                    common, days=late_count[emp.id]))
            if absent_count.get(emp.id, 0):
                absent_rows.append(dict(
                    common, days=absent_count[emp.id]))

        # ── department grouping ─────────────────────────────────────────
        # Departments ordered by their lowest employee code, rows by code
        # ascending — the ordering of the legacy report.  Employees with
        # no department share the "" group.
        def _group_rows(rows):
            groups = defaultdict(list)
            for row in rows:
                groups[row["department"]].append(row)
            return [
                {"department": dept, "rows": sorted(rows, key=lambda r: r["code"])}
                for dept, rows in sorted(
                    groups.items(),
                    key=lambda item: min(r["code"] for r in item[1]),
                )
            ]

        return {
            "mode": self.report_mode,
            "threshold": threshold,
            "company": self._company_header(company),
            "period": {
                "from": date_from.strftime("%d-%b-%Y"),
                "to": date_to.strftime("%d-%b-%Y"),
                "label": date_from.strftime("%B %Y"),
            },
            "print_datetime": datetime.now(tz).strftime("%Y-%m-%d %H:%M"),
            "late": {
                "groups": _group_rows(late_rows),
                "total_days": sum(r["days"] for r in late_rows),
                "employee_count": len(late_rows),
            },
            "absent": {
                "groups": _group_rows(absent_rows),
                "total_days": sum(r["days"] for r in absent_rows),
                "employee_count": len(absent_rows),
            },
        }

    def _company_header(self, company):
        """Letterhead values from the company's partner record."""
        partner = company.partner_id
        street_bits = [b for b in (
            partner.street, partner.street2, partner.city) if b]
        contact_bits = []
        if partner.phone:
            contact_bits.append("Tel:%s" % partner.phone)
        if partner.email:
            contact_bits.append("Email: %s" % partner.email)
        return {
            "name": company.name or "",
            "street": ", ".join(street_bits),
            "contact": ", ".join(contact_bits),
            "website": company.website or "",
        }

    # ── actions ────────────────────────────────────────────────────────

    def action_print_report(self):
        self.ensure_one()
        # NO data payload: the web client's report-URL builder only puts
        # the record ids in the download URL when action.data is empty —
        # with a payload it sends ?options=... instead and the render
        # route receives no docids.  The rendering-context model
        # (report.usl_attendances.report_attendance_late_absent)
        # re-derives everything from the wizard record.
        # config=False: the report carries its own letterhead, so never
        # redirect to the external document-layout configurator (which
        # report_action does for admin users of companies without an
        # external_report_layout_id — they would never see the PDF).
        return self.env.ref(
            "usl_attendances.action_report_attendance_late_absent",
        ).report_action(self, config=False)


class ReportAttendanceLateAbsent(models.AbstractModel):
    """Rendering-context model for the Late / Absent report.

    The web client downloads wizard reports through
    ``/report/pdf/<report_name>/<docids>`` — that route renders with an
    EMPTY ``data`` dict, so the wizard's payload must be re-derived from
    the (transient) record itself.  Odoo looks for exactly this model
    name (``report.<report_name>``) in ``_get_rendering_context``.
    """

    _name = "report.usl_attendances.report_attendance_late_absent"
    _description = "Late / Absent Attendance Report (rendering context)"

    def _get_report_values(self, docids, data=None):
        # Two supported paths: the payload dict arrives in ``data`` when
        # rendered through ``?options=`` (direct render calls); through
        # the web client's download URL the record ids travel in the
        # URL and the wizard record is re-read here.
        if data and {"mode", "late", "absent"} <= set(data):
            return dict(data)
        wizard = self.env["usl.attendance.report.wizard"].browse(docids)
        return wizard._build_report_data()
