# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class HrLoan(models.Model):
    """Employee Loan with EMI calculation and payroll deduction."""
    _name = 'sd.hr.loan'
    _description = 'Employee Loan'
    _inherit = ['mail.thread']

    name = fields.Char(
        string='Loan Reference', required=True, default='New', readonly=True,
        tracking=True,
    )
    employee_id = fields.Many2one(
        'hr.employee', string='Employee', required=True, tracking=True,
    )
    department_id = fields.Many2one(related='employee_id.department_id', store=True)
    company_id = fields.Many2one(
        'res.company', default=lambda self: self.env.company,
    )

    loan_type = fields.Selection([
        ('salary_advance', 'Salary Advance'),
        ('personal', 'Personal Loan'),
        ('emergency', 'Emergency Loan'),
        ('festival', 'Festival Advance'),
    ], string='Loan Type', required=True, tracking=True)
    loan_amount = fields.Float(string='Loan Amount', required=True, tracking=True)
    interest_rate = fields.Float(string='Interest Rate %', default=0)
    tenure_months = fields.Integer(string='Tenure (Months)', required=True)

    emi_amount = fields.Float(
        string='EMI Amount', compute='_compute_emi', store=True,
    )
    total_payable = fields.Float(
        string='Total Payable', compute='_compute_emi', store=True,
    )
    balance = fields.Float(string='Outstanding Balance', tracking=True)

    request_date = fields.Date(
        string='Request Date', default=fields.Date.today,
    )
    approval_date = fields.Date(string='Approval Date')
    disbursement_date = fields.Date(string='Disbursement Date')
    first_emi_date = fields.Date(string='First EMI Date')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('disbursed', 'Disbursed'),
        ('closed', 'Closed'),
        ('rejected', 'Rejected'),
    ], default='draft', tracking=True)

    deduction_ids = fields.One2many(
        'sd.hr.loan.deduction', 'loan_id', string='Deductions',
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate loan reference from sequence."""
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.hr.loan',
                ) or 'New'
        records = super().create(vals_list)
        for record in records:
            record.balance = record.loan_amount
        return records

    @api.depends('loan_amount', 'interest_rate', 'tenure_months')
    def _compute_emi(self):
        """Calculate EMI using standard formula."""
        for loan in self:
            if loan.tenure_months and loan.loan_amount:
                principal = loan.loan_amount
                rate = loan.interest_rate / 100 / 12
                n = loan.tenure_months
                if rate > 0:
                    loan.emi_amount = (
                        principal * rate * ((1 + rate) ** n)
                        / (((1 + rate) ** n) - 1)
                    )
                else:
                    loan.emi_amount = principal / n
                loan.total_payable = loan.emi_amount * n
            else:
                loan.emi_amount = 0
                loan.total_payable = 0

    def action_submit(self):
        """Submit loan for approval."""
        self.write({'state': 'submitted'})

    def action_approve(self):
        """Approve the loan."""
        self.write({
            'state': 'approved',
            'approval_date': fields.Date.today(),
        })

    def action_disburse(self):
        """Mark loan as disbursed."""
        self.write({
            'state': 'disbursed',
            'disbursement_date': fields.Date.today(),
        })

    def action_close(self):
        """Close the loan (only if balance is zero)."""
        for loan in self:
            if loan.balance > 0:
                raise UserError(_('Cannot close loan with outstanding balance.'))
        self.write({'state': 'closed'})

    def action_reject(self):
        """Reject the loan."""
        self.write({'state': 'rejected'})


class HrLoanDeduction(models.Model):
    """Loan EMI Deduction record."""
    _name = 'sd.hr.loan.deduction'
    _description = 'Loan Deduction'

    loan_id = fields.Many2one(
        'sd.hr.loan', string='Loan', required=True, ondelete='cascade',
    )
    payslip_id = fields.Many2one('hr.payslip', string='Payslip')
    amount = fields.Float(string='Amount', required=True)
    deduction_date = fields.Date(
        string='Deduction Date', default=fields.Date.today,
    )