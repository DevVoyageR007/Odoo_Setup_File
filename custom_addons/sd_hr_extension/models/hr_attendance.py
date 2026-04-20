# -*- coding: utf-8 -*-

from odoo import api, fields, models


class HrAttendance(models.Model):
    """Enhanced Attendance with overtime and late tracking."""
    _inherit = 'hr.attendance'

    attendance_date = fields.Date(
        string='Attendance Date', compute='_compute_attendance_date', store=True,
    )
    day_of_week = fields.Selection([
        ('0', 'Saturday'), ('1', 'Sunday'), ('2', 'Monday'),
        ('3', 'Tuesday'), ('4', 'Wednesday'), ('5', 'Thursday'),
        ('6', 'Friday'),
    ], string='Day', compute='_compute_attendance_date', store=True)

    scheduled_hours = fields.Float(string='Scheduled Hours', default=8.0)
    actual_hours = fields.Float(
        string='Actual Hours', compute='_compute_actual_hours', store=True,
    )
    overtime_hours = fields.Float(
        string='Overtime Hours', compute='_compute_overtime', store=True,
    )
    late_hours = fields.Float(
        string='Late Hours', compute='_compute_late_hours', store=True,
    )

    attendance_status = fields.Selection([
        ('present', 'Present'), ('absent', 'Absent'),
        ('half_day', 'Half Day'), ('leave', 'On Leave'),
        ('holiday', 'Holiday'),
    ], string='Status', compute='_compute_attendance_status', store=True)

    is_late = fields.Boolean(
        string='Late Arrival', compute='_compute_late_hours', store=True,
    )
    is_early_leave = fields.Boolean(string='Early Leave')

    overtime_approved = fields.Boolean(string='OT Approved')
    approved_by_id = fields.Many2one('res.users', string='Approved By')

    @api.depends('check_in')
    def _compute_attendance_date(self):
        """Extract date and Bangladesh weekday from check-in."""
        for att in self:
            if att.check_in:
                att.attendance_date = att.check_in.date()
                weekday = (att.check_in.weekday() + 2) % 7
                att.day_of_week = str(weekday)
            else:
                att.attendance_date = False
                att.day_of_week = False

    @api.depends('check_in', 'check_out')
    def _compute_actual_hours(self):
        """Calculate actual worked hours."""
        for att in self:
            if att.check_in and att.check_out:
                att.actual_hours = (att.check_out - att.check_in).total_seconds() / 3600
            else:
                att.actual_hours = 0

    @api.depends('actual_hours', 'scheduled_hours')
    def _compute_overtime(self):
        """Calculate overtime beyond scheduled hours."""
        for att in self:
            att.overtime_hours = max(att.actual_hours - att.scheduled_hours, 0)

    @api.depends('check_in')
    def _compute_late_hours(self):
        """Calculate late arrival hours (grace period: 15 min)."""
        for att in self:
            if att.check_in:
                scheduled_start = att.check_in.replace(
                    hour=9, minute=0, second=0, microsecond=0,
                )
                if att.check_in > scheduled_start:
                    att.late_hours = (att.check_in - scheduled_start).total_seconds() / 3600
                    att.is_late = att.late_hours > 0.25
                else:
                    att.late_hours = 0
                    att.is_late = False
            else:
                att.late_hours = 0
                att.is_late = False

    @api.depends('actual_hours')
    def _compute_attendance_status(self):
        """Determine attendance status from hours worked."""
        for att in self:
            if att.actual_hours >= 6:
                att.attendance_status = 'present'
            elif att.actual_hours >= 3:
                att.attendance_status = 'half_day'
            else:
                att.attendance_status = 'absent'


class AttendanceSummary(models.Model):
    """Monthly Attendance Summary."""
    _name = 'sd.hr.attendance.summary'
    _description = 'Attendance Summary'

    employee_id = fields.Many2one(
        'hr.employee', string='Employee', required=True,
    )
    month = fields.Selection([
        ('01', 'January'), ('02', 'February'), ('03', 'March'),
        ('04', 'April'), ('05', 'May'), ('06', 'June'),
        ('07', 'July'), ('08', 'August'), ('09', 'September'),
        ('10', 'October'), ('11', 'November'), ('12', 'December'),
    ], string='Month', required=True)
    year = fields.Integer(string='Year', required=True)

    working_days = fields.Integer(string='Working Days')
    present_days = fields.Integer(string='Present Days')
    absent_days = fields.Integer(string='Absent Days')
    half_days = fields.Integer(string='Half Days')
    leave_days = fields.Integer(string='Leave Days')
    late_days = fields.Integer(string='Late Days')

    total_scheduled_hours = fields.Float(string='Scheduled Hours')
    total_actual_hours = fields.Float(string='Actual Hours')
    total_overtime_hours = fields.Float(string='Overtime Hours')
    approved_overtime_hours = fields.Float(string='Approved OT Hours')

    _sql_constraints = [
        ('unique_summary', 'unique(employee_id, month, year)',
         'Summary already exists for this employee and period!'),
    ]

    @api.model
    def generate_monthly_summary(self, month, year):
        """Generate monthly attendance summary for all employees."""
        employees = self.env['hr.employee'].search([('active', '=', True)])
        for employee in employees:
            attendances = self.env['hr.attendance'].search([
                ('employee_id', '=', employee.id),
                ('attendance_date', '>=', f'{year}-{month}-01'),
                ('attendance_date', '<=', f'{year}-{month}-31'),
            ])
            vals = {
                'employee_id': employee.id,
                'month': month,
                'year': year,
                'present_days': len(attendances.filtered(
                    lambda a: a.attendance_status == 'present')),
                'absent_days': len(attendances.filtered(
                    lambda a: a.attendance_status == 'absent')),
                'half_days': len(attendances.filtered(
                    lambda a: a.attendance_status == 'half_day')),
                'late_days': len(attendances.filtered(lambda a: a.is_late)),
                'total_actual_hours': sum(attendances.mapped('actual_hours')),
                'total_overtime_hours': sum(attendances.mapped('overtime_hours')),
                'approved_overtime_hours': sum(
                    attendances.filtered(lambda a: a.overtime_approved).mapped('overtime_hours')),
            }
            existing = self.search([
                ('employee_id', '=', employee.id),
                ('month', '=', month),
                ('year', '=', year),
            ], limit=1)
            if existing:
                existing.write(vals)
            else:
                self.create(vals)