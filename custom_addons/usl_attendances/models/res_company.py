"""Extend res.company with attendance configuration.

Office hours, timezone, and working days are configured directly on the
company form.  These sync automatically to a ``resource.calendar`` behind
the scenes, so the attendance engine (which reads the calendar) stays
in sync without the admin ever needing to open the calendar form.
"""

import logging
from odoo import api, fields, models

_logger = logging.getLogger(__name__)

# Day-of-week mapping used to sync booleans ↔ resource.calendar.attendance.
# dayofweek values: '0'=Mon … '6'=Sun
_DAY_FIELDS = [
    ('attendance_work_mon', '0', 'Monday'),
    ('attendance_work_tue', '1', 'Tuesday'),
    ('attendance_work_wed', '2', 'Wednesday'),
    ('attendance_work_thu', '3', 'Thursday'),
    ('attendance_work_fri', '4', 'Friday'),
    ('attendance_work_sat', '5', 'Saturday'),
    ('attendance_work_sun', '6', 'Sunday'),
]


class ResCompany(models.Model):
    _inherit = "res.company"

    # ── Configuration fields ────────────────────────────────────────────

    attendance_timezone = fields.Selection(
        selection=lambda self: self._tz_selection(),
        string="Timezone",
        compute="_compute_attendance_timezone",
        inverse="_inverse_attendance_timezone",
        store=True,
        default=lambda self: self._default_timezone(),
        help="Timezone for attendance calculations.  All check-in/out times "
             "are converted to this timezone before computing hours.",
    )
    attendance_office_start = fields.Float(
        string="Office Start",
        default=0.0,
        required=True,
        help="Office start time in decimal hours (e.g. 9.0 = 09:00 AM). "
             "Set to 0.0 until configured for this company.",
    )
    attendance_office_end = fields.Float(
        string="Office End",
        default=0.0,
        required=True,
        help="Office end time in decimal hours (e.g. 17.0 = 05:00 PM). "
             "Set to 0.0 until configured for this company.",
    )
    attendance_late_grace_minutes = fields.Integer(
        string="Late Grace (min)",
        default=0,
        help="Minutes after scheduled start before an employee is marked late.",
    )
    attendance_early_leave_grace_minutes = fields.Integer(
        string="Early Leave Grace (min)",
        default=0,
        help="Minutes before scheduled end before an employee is marked "
             "as early leave.",
    )
    attendance_missing_checkout_buffer_minutes = fields.Integer(
        string="Missing Checkout Buffer (min)",
        default=30,
        help="Grace after the scheduled office end before an employee who "
             "has checked in but not checked out is flagged as Missing "
             "Checkout.  Before scheduled end + this buffer the open day "
             "simply counts as present (or late), never as MC.",
    )

    # Working days — one boolean per weekday.  All default to False;
    # administrators must configure which days are working days per company.
    attendance_work_sun = fields.Boolean(string="Sunday", default=False)
    attendance_work_mon = fields.Boolean(string="Monday", default=False)
    attendance_work_tue = fields.Boolean(string="Tuesday", default=False)
    attendance_work_wed = fields.Boolean(string="Wednesday", default=False)
    attendance_work_thu = fields.Boolean(string="Thursday", default=False)
    attendance_work_fri = fields.Boolean(string="Friday", default=False)
    attendance_work_sat = fields.Boolean(string="Saturday", default=False)

    # ── Defaults ────────────────────────────────────────────────────────

    @api.model
    def _tz_selection(self):
        """Return the list of available timezones."""
        from odoo.addons.base.models.res_partner import _tz_get
        return _tz_get(self)

    @api.model
    def _default_timezone(self):
        """Return the current user's timezone, or None (UTC) as fallback."""
        return self.env.user.tz or None

    # ── Timezone: computed from calendar, inverse writes to calendar ─────

    @api.depends("resource_calendar_id.tz")
    def _compute_attendance_timezone(self):
        for company in self:
            cal = company.resource_calendar_id
            company.attendance_timezone = cal.tz if cal else self._default_timezone()

    def _inverse_attendance_timezone(self):
        for company in self:
            cal = company.resource_calendar_id
            if cal and company.attendance_timezone:
                cal.tz = company.attendance_timezone

    # ── Sync company fields → resource.calendar ─────────────────────────

    def _sync_to_calendar(self):
        """Sync office hours + working days to the company's resource calendar.

        Called from ``create()`` and ``write()`` so the admin never needs to
        open the calendar form — it's kept in sync automatically.
        """
        for company in self:
            cal = company.resource_calendar_id
            if not cal:
                # Create a calendar for this company if it doesn't have one.
                cal = self.env["resource.calendar"].create({
                    "name": f"{company.name} Working Hours",
                    "company_id": company.id,
                    "tz": company.attendance_timezone or self._default_timezone(),
                })
                company.resource_calendar_id = cal.id

            # Sync timezone.
            if company.attendance_timezone:
                cal.tz = company.attendance_timezone

            # Rebuild attendance periods: delete ALL old periods (including any
            # leftover ``lunch`` segments inherited from Odoo's default 40 h/week
            # calendar), then create one ``full_day`` period per working day.
            #
            # Deleting lunch is essential — a ``full_day`` period that spans the
            # whole office day would otherwise overlap the retained lunch segment
            # and trip ``resource.calendar``'s "Attendances can't overlap" check.
            old_atts = cal.attendance_ids
            if old_atts:
                old_atts.unlink()

            start = company.attendance_office_start
            end = company.attendance_office_end
            for field_name, dow, label in _DAY_FIELDS:
                if company[field_name]:
                    self.env["resource.calendar.attendance"].create({
                        "calendar_id": cal.id,
                        "dayofweek": dow,
                        "hour_from": start,
                        "hour_to": end,
                        "day_period": "full_day",
                        "name": f"{label} {self._format_hour(start)}–{self._format_hour(end)}",
                    })

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        companies._sync_to_calendar()
        return companies

    def write(self, vals):
        result = super().write(vals)
        sync_fields = {
            "attendance_timezone", "attendance_office_start",
            "attendance_office_end",
            "attendance_work_sun", "attendance_work_mon",
            "attendance_work_tue", "attendance_work_wed",
            "attendance_work_thu", "attendance_work_fri",
            "attendance_work_sat",
        }
        if sync_fields & set(vals.keys()):
            self._sync_to_calendar()
        return result

    @api.model
    def _format_hour(self, hour_float):
        """Format a decimal hour as HH:MM for display labels."""
        h = int(hour_float)
        m = int(round((hour_float - h) * 60))
        return f"{h:02d}:{m:02d}"
