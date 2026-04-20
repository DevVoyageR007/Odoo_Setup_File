# -*- coding: utf-8 -*-

from odoo import api, fields, models


class HrLeave(models.Model):
    """Enhanced Leave with medical certificate and handover."""
    _inherit = 'hr.leave'

    leave_reason = fields.Text(string='Reason for Leave')
    contact_during_leave = fields.Char(string='Contact Number During Leave')
    handover_to_id = fields.Many2one('hr.employee', string='Handover To')
    handover_notes = fields.Text(string='Handover Notes')

    medical_certificate = fields.Binary(string='Medical Certificate')
    medical_certificate_name = fields.Char(string='Certificate Filename')

    approval_date = fields.Date(string='Approval Date')


class HrLeaveAllocation(models.Model):
    """Enhanced Leave Allocation with annual batch creation."""
    _inherit = 'hr.leave.allocation'

    @api.model
    def create_annual_allocations(self, year):
        """Create annual leave allocations per Bangladesh labor law."""
        employees = self.env['hr.employee'].search([
            ('active', '=', True),
            ('employment_type', 'in', ('permanent', 'probation')),
        ])
        leave_types = {
            'annual': ('sd_hr_extension.leave_type_annual', 10),
            'casual': ('sd_hr_extension.leave_type_casual', 10),
            'sick': ('sd_hr_extension.leave_type_sick', 14),
        }
        for employee in employees:
            for xml_id, days in leave_types.values():
                leave_type = self.env.ref(xml_id, raise_if_not_found=False)
                if not leave_type:
                    continue
                existing = self.search([
                    ('employee_id', '=', employee.id),
                    ('holiday_status_id', '=', leave_type.id),
                ], limit=1)
                if not existing:
                    self.create({
                        'employee_id': employee.id,
                        'holiday_status_id': leave_type.id,
                        'number_of_days': days,
                        'state': 'validate',
                    })