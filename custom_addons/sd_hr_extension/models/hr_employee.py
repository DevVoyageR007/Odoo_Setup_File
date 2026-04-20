# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from dateutil.relativedelta import relativedelta


class HrEmployee(models.Model):
    """Enhanced Employee for Bangladesh compliance."""
    _inherit = 'hr.employee'

    nid_number = fields.Char(string='NID Number')
    tin_number = fields.Char(string='TIN Number')
    passport_number = fields.Char(string='Passport Number')
    passport_expiry = fields.Date(string='Passport Expiry')

    bank_id = fields.Many2one('res.bank', string='Bank')
    bank_account_number = fields.Char(string='Bank Account Number')
    bank_branch = fields.Char(string='Branch Name')
    bank_routing_number = fields.Char(string='Routing Number')

    emergency_contact_name = fields.Char(string='Emergency Contact Name')
    emergency_contact_phone = fields.Char(string='Emergency Contact Phone')
    emergency_contact_relation = fields.Char(string='Relation')

    employee_code = fields.Char(
        string='Employee Code', required=True, copy=False,
        readonly=True, default='New',
    )
    joining_date = fields.Date(string='Joining Date')
    confirmation_date = fields.Date(string='Confirmation Date')
    employment_type = fields.Selection([
        ('permanent', 'Permanent'),
        ('probation', 'Probation'),
        ('contract', 'Contract'),
        ('temporary', 'Temporary'),
        ('intern', 'Intern'),
    ], string='Employment Type', default='probation')

    years_of_service = fields.Float(
        string='Years of Service', compute='_compute_years_of_service',
    )
    is_on_probation = fields.Boolean(
        string='On Probation', compute='_compute_probation_status',
    )

    pf_enrolled = fields.Boolean(string='PF Enrolled', default=True)
    pf_number = fields.Char(string='PF Account Number')
    pf_joining_date = fields.Date(string='PF Joining Date')
    pf_contribution_percent = fields.Float(
        string='PF Contribution %', default=10.0,
    )

    gratuity_eligible = fields.Boolean(
        string='Gratuity Eligible', compute='_compute_gratuity_eligible',
    )

    document_ids = fields.One2many(
        'sd.hr.document', 'employee_id', string='Documents',
    )
    loan_ids = fields.One2many(
        'sd.hr.loan', 'employee_id', string='Loans',
    )
    total_loan_balance = fields.Float(
        string='Total Loan Balance', compute='_compute_loan_balance',
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate employee code from sequence."""
        for vals in vals_list:
            if vals.get('employee_code', 'New') == 'New':
                vals['employee_code'] = self.env['ir.sequence'].next_by_code(
                    'sd.hr.employee',
                ) or 'New'
        return super().create(vals_list)

    @api.depends('joining_date')
    def _compute_years_of_service(self):
        """Compute years of service from joining date."""
        today = fields.Date.today()
        for emp in self:
            if emp.joining_date:
                delta = relativedelta(today, emp.joining_date)
                emp.years_of_service = delta.years + (delta.months / 12)
            else:
                emp.years_of_service = 0

    @api.depends('employment_type', 'confirmation_date')
    def _compute_probation_status(self):
        """Determine if employee is currently on probation."""
        today = fields.Date.today()
        for emp in self:
            if emp.employment_type == 'probation':
                emp.is_on_probation = (
                    not emp.confirmation_date or today < emp.confirmation_date
                )
            else:
                emp.is_on_probation = False

    @api.depends('years_of_service')
    def _compute_gratuity_eligible(self):
        """Bangladesh law: 5 years continuous service for gratuity."""
        for emp in self:
            emp.gratuity_eligible = emp.years_of_service >= 5

    @api.depends('loan_ids.balance')
    def _compute_loan_balance(self):
        """Sum outstanding balances of approved loans."""
        for emp in self:
            emp.total_loan_balance = sum(
                emp.loan_ids.filtered(lambda l: l.state in ('approved', 'disbursed')).mapped('balance')
            )

    @api.constrains('nid_number')
    def _check_nid_number(self):
        """Validate Bangladesh NID (10, 13, or 17 digits)."""
        for emp in self:
            if emp.nid_number and len(emp.nid_number) not in (10, 13, 17):
                raise ValidationError(_(
                    'NID number must be 10, 13, or 17 digits.'
                ))


class HrDocument(models.Model):
    """Employee Documents."""
    _name = 'sd.hr.document'
    _description = 'Employee Document'

    employee_id = fields.Many2one(
        'hr.employee', string='Employee', required=True, ondelete='cascade',
    )
    name = fields.Char(string='Document Name', required=True)
    document_type = fields.Selection([
        ('nid', 'National ID'),
        ('passport', 'Passport'),
        ('certificate', 'Certificate'),
        ('contract', 'Contract'),
        ('other', 'Other'),
    ], string='Document Type', required=True)
    document_number = fields.Char(string='Document Number')
    issue_date = fields.Date(string='Issue Date')
    expiry_date = fields.Date(string='Expiry Date')
    attachment_id = fields.Many2one('ir.attachment', string='Attachment')
    notes = fields.Text(string='Notes')