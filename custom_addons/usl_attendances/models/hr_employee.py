"""Extend hr.employee with engine-backed attendance fields.

Overrides core Odoo methods that computed time values independently
of the canonical ``attendance.calculation.engine``.
"""

import pytz
from datetime import timedelta
from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    overtime_hours = fields.Float(
        string="Monthly Overtime Hours",
        default=0.0,
        help="Cached monthly overtime from the attendance calculation engine. "
             "Updated by the monthly overtime cron.",
    )

    # ── Override core _compute_hours_today to use the engine ────────────

    @api.model
    def _compute_hours_today(self):
        """Canonical hours-today via the attendance engine.

        Replaces the core Odoo method which computes a raw
        ``(check_out or now) - max(check_in, today_start)`` delta
        without calendar awareness or consistent timezone handling.
        """
        engine = self.env["attendance.calculation.engine"]
        now = fields.Datetime.now()
        now_utc = pytz.utc.localize(now)

        for timezone_name, employees in self.grouped("tz").items():
            tz = pytz.timezone(timezone_name or "UTC")
            now_tz = now_utc.astimezone(tz)
            start_tz = now_tz + relativedelta(hour=0, minute=0)
            start_naive = start_tz.astimezone(pytz.utc).replace(tzinfo=None)

            attendances_by_employee = dict(
                self.env["hr.attendance"]._read_group(
                    [
                        ("employee_id", "in", employees.ids),
                        ("check_in", "<=", now),
                        "|",
                        ("check_out", ">=", start_naive),
                        ("check_out", "=", False),
                    ],
                    ["employee_id"],
                    ["id:recordset"],
                )
            )

            for employee in employees:
                attendances = attendances_by_employee.get(
                    employee, self.env["hr.attendance"]
                )
                worked_hours = 0.0
                last_hours = 0.0

                for att in attendances:
                    # For open attendances, use 'now' as the checkout
                    # so the employee sees accumulating time.
                    effective_check_out = att.check_out or now
                    r = engine._compute_raw(
                        att.check_in, effective_check_out, employee,
                        att.break_minutes,
                    )
                    worked_hours += r["worked_hours"]
                    last_hours = r["worked_hours"]

                employee.hours_today = worked_hours
                employee.hours_previously_today = worked_hours - last_hours
                employee.last_attendance_worked_hours = last_hours

    # ── Override core _compute_total_overtime to use the engine ─────────

    @api.depends("overtime_ids.manual_duration", "overtime_ids", "overtime_ids.status")
    def _compute_total_overtime(self):
        """Sum engine-computed overtime from all attendances.

        Replaces the core method which summed approved overtime-line
        ``manual_duration`` — a value from the EU-style rules engine
        that no longer drives our overtime computation.
        """
        engine = self.env["attendance.calculation.engine"]
        for employee in self:
            attendances = self.env["hr.attendance"].sudo().search([
                ("employee_id", "=", employee.id),
                ("check_out", "!=", False),
            ])
            total = 0.0
            for att in attendances:
                r = engine._compute_raw(
                    att.check_in, att.check_out, employee, att.break_minutes,
                )
                total += r["overtime_minutes"] / 60.0
            employee.total_overtime = round(total, 2)

    # ── Override _compute_hours_last_month to use engine values ─────────

    @api.model
    def _compute_hours_last_month(self):
        """Use engine-backed ``worked_hours`` and ``overtime_minutes``.

        The core method already read ``att.worked_hours`` and
        ``att.validated_overtime_hours`` — which now come from the
        engine.  We keep the same logic but use ``overtime_minutes``
        for the overtime portion so it stays consistent with the
        engine output.
        """
        now = fields.Datetime.now()
        now_utc = pytz.utc.localize(now)
        for timezone_name, employees in self.grouped("tz").items():
            tz = pytz.timezone(timezone_name or "UTC")
            now_tz = now_utc.astimezone(tz)
            start_tz = now_tz.replace(
                day=1, hour=0, minute=0, second=0, microsecond=0,
            )
            start_naive = start_tz.astimezone(pytz.utc).replace(tzinfo=None)
            end_naive = now_tz.astimezone(pytz.utc).replace(tzinfo=None)

            for employee in employees:
                current_month_atts = employee.attendance_ids.filtered(
                    lambda att: (
                        att.check_in >= start_naive
                        and att.check_out
                        and att.check_out <= end_naive
                    )
                )
                hours = sum(att.worked_hours or 0 for att in current_month_atts)
                overtime_hours = sum(
                    (att.overtime_minutes or 0) / 60.0
                    for att in current_month_atts
                )
                employee.hours_last_month = round(hours, 2)
                employee.hours_last_month_display = "%g" % employee.hours_last_month
                employee.hours_last_month_overtime = round(overtime_hours, 2)
