# Phase 13: HR Extension Module (sd_hr_extension)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-014 |
| **Version** | 1.0 |
| **Phase Number** | Phase 13 |
| **Phase Duration** | Week 24 - Week 25 (1.5 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 3 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. HR/Payroll capabilities now leverage OpenHRMS marketplace modules (Tier 2B): `ohrms_core`, `hrms_dashboard`, `ohrms_loan`, `hr_payroll_community`. The `hr_payroll` Enterprise dependency has been replaced with `hr_payroll_community` (Cybrosys OpenHRMS — free, LGPL-3). The `sd_hr_extension` module extends and complements these marketplace modules with Bangladesh-specific compliance (Labor Act 2006, PF Act, Income Tax Ordinance 1984). See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for authoritative module list.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Extend Odoo HR for Bangladesh compliance | Critical |
| 2 | Implement employee master extensions | Critical |
| 3 | Create attendance management | High |
| 4 | Implement leave management | High |
| 5 | Create Bangladesh payroll structure | Critical |
| 6 | Implement statutory deductions (PF, Tax) | Critical |
| 7 | Create overtime calculation | High |
| 8 | Implement loan management | Medium |
| 9 | Create HR reports | Medium |
| 10 | Achieve 80%+ test coverage | High |

### 1.2 Bangladesh HR Context

| Parameter | Value |
|-----------|-------|
| Total Employees | 70 (scalable to 100+) |
| Work Week | 6 days (Sat-Thu) |
| Weekly Hours | 48 hours |
| Annual Leave | 10 days |
| Casual Leave | 10 days |
| Sick Leave | 14 days |
| Provident Fund | 10% Employee + 10% Employer |
| Income Tax | Progressive rates |

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | sd_hr_extension module | Odoo Module |
| 2 | Employee master extensions | Python |
| 3 | Attendance system | Python |
| 4 | Leave management | Python |
| 5 | Payroll structure | Python |
| 6 | Statutory calculations | Python |
| 7 | HR reports | QWeb Reports |
| 8 | Test suite | Python |

---

## 2. Milestone 1: Module Structure & Employee Extensions

### 2.1 Module Manifest

```python
# __manifest__.py
{
    'name': 'SD HR Extension',
    'version': '19.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'HR Extension for Smart Distribution - Bangladesh Compliance',
    'description': """
        HR Extension Module
        ===================
        * Employee Master Extensions
        * Bangladesh Attendance Management
        * Leave Management
        * Bangladesh Payroll Structure
        * Statutory Deductions (PF, Tax)
        * Overtime Calculation
        * Loan Management
        * HR Reports
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'hr',
        'hr_attendance',
        'hr_holidays',
        'hr_payroll_community',  # v2.0: OpenHRMS (Tier 2B) replaces Enterprise hr_payroll
        'hr_contract',
    ],
    'data': [
        'security/hr_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/leave_types_data.xml',
        'data/salary_structure_data.xml',
        'views/hr_employee_views.xml',
        'views/hr_attendance_views.xml',
        'views/hr_leave_views.xml',
        'views/hr_payroll_views.xml',
        'views/hr_loan_views.xml',
        'views/menus.xml',
        'reports/payslip_report.xml',
        'reports/attendance_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### Tier 2B Marketplace Modules (OpenHRMS Suite)

This phase leverages the following free marketplace modules from Cybrosys (OpenHRMS):

| Module | Publisher | License | Purpose |
|--------|-----------|---------|---------|
| `ohrms_core` | Cybrosys (OpenHRMS) | LGPL-3 | Core HR management for Community Edition |
| `hrms_dashboard` | Cybrosys (OpenHRMS) | LGPL-3 | Real-time HR analytics and KPI dashboard |
| `ohrms_loan` | Cybrosys (OpenHRMS) | LGPL-3 | Employee loan management with payroll deduction |
| `hr_payroll_community` | Cybrosys (OpenHRMS) | LGPL-3 | Payroll processing for Community Edition |

> **Note:** The `sd_hr_extension` module (Tier 3 custom) extends these marketplace modules with Bangladesh-specific features: PF management (Provident Fund Act), festival bonus (Labor Act 2006 Section 120), TDS automation (Income Tax Ordinance 1984), and NBR reporting.

### 2.2 Enhanced Employee Model

```python
# models/hr_employee.py
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from dateutil.relativedelta import relativedelta


class HrEmployee(models.Model):
    """Enhanced Employee for Bangladesh"""
    _inherit = 'hr.employee'

    # Bangladesh Specific Fields
    nid_number = fields.Char(string='NID Number')
    tin_number = fields.Char(string='TIN Number')
    passport_number = fields.Char(string='Passport Number')
    passport_expiry = fields.Date(string='Passport Expiry')

    # Bank Information
    bank_id = fields.Many2one('res.bank', string='Bank')
    bank_account_number = fields.Char(string='Bank Account Number')
    bank_branch = fields.Char(string='Branch Name')
    bank_routing_number = fields.Char(string='Routing Number')

    # Emergency Contact
    emergency_contact_name = fields.Char(string='Emergency Contact Name')
    emergency_contact_phone = fields.Char(string='Emergency Contact Phone')
    emergency_contact_relation = fields.Char(string='Relation')

    # Employment Details
    employee_code = fields.Char(
        string='Employee Code',
        required=True,
        copy=False,
        readonly=True,
        default='New'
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

    # Experience
    years_of_service = fields.Float(
        string='Years of Service',
        compute='_compute_years_of_service'
    )
    is_on_probation = fields.Boolean(
        string='On Probation',
        compute='_compute_probation_status'
    )

    # Provident Fund
    pf_enrolled = fields.Boolean(string='PF Enrolled', default=True)
    pf_number = fields.Char(string='PF Account Number')
    pf_joining_date = fields.Date(string='PF Joining Date')
    pf_contribution_percent = fields.Float(string='PF Contribution %', default=10.0)

    # Gratuity
    gratuity_eligible = fields.Boolean(
        string='Gratuity Eligible',
        compute='_compute_gratuity_eligible'
    )

    # Documents
    document_ids = fields.One2many(
        'sd.hr.document',
        'employee_id',
        string='Documents'
    )

    # Loan
    loan_ids = fields.One2many(
        'sd.hr.loan',
        'employee_id',
        string='Loans'
    )
    total_loan_balance = fields.Float(
        string='Total Loan Balance',
        compute='_compute_loan_balance'
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('employee_code', 'New') == 'New':
                vals['employee_code'] = self.env['ir.sequence'].next_by_code(
                    'sd.hr.employee'
                ) or 'New'
        return super().create(vals_list)

    @api.depends('joining_date')
    def _compute_years_of_service(self):
        today = fields.Date.today()
        for employee in self:
            if employee.joining_date:
                delta = relativedelta(today, employee.joining_date)
                employee.years_of_service = delta.years + (delta.months / 12)
            else:
                employee.years_of_service = 0

    @api.depends('employment_type', 'confirmation_date')
    def _compute_probation_status(self):
        today = fields.Date.today()
        for employee in self:
            if employee.employment_type == 'probation':
                if employee.confirmation_date:
                    employee.is_on_probation = today < employee.confirmation_date
                else:
                    employee.is_on_probation = True
            else:
                employee.is_on_probation = False

    @api.depends('years_of_service')
    def _compute_gratuity_eligible(self):
        for employee in self:
            # Bangladesh law: 5 years of continuous service
            employee.gratuity_eligible = employee.years_of_service >= 5

    @api.depends('loan_ids.balance')
    def _compute_loan_balance(self):
        for employee in self:
            employee.total_loan_balance = sum(
                employee.loan_ids.filtered(lambda l: l.state == 'approved').mapped('balance')
            )

    @api.constrains('nid_number')
    def _check_nid_number(self):
        for employee in self:
            if employee.nid_number:
                # Bangladesh NID is 10, 13, or 17 digits
                if len(employee.nid_number) not in (10, 13, 17):
                    raise ValidationError(_(
                        'NID number must be 10, 13, or 17 digits.'
                    ))


class HrDocument(models.Model):
    """Employee Documents"""
    _name = 'sd.hr.document'
    _description = 'Employee Document'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True,
        ondelete='cascade'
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
```

---

## 3. Milestone 2: Attendance Management

### 3.1 Enhanced Attendance

```python
# models/hr_attendance.py
class HrAttendance(models.Model):
    """Enhanced Attendance"""
    _inherit = 'hr.attendance'

    # SD Extensions
    attendance_date = fields.Date(
        string='Attendance Date',
        compute='_compute_attendance_date',
        store=True
    )
    day_of_week = fields.Selection([
        ('0', 'Saturday'),
        ('1', 'Sunday'),
        ('2', 'Monday'),
        ('3', 'Tuesday'),
        ('4', 'Wednesday'),
        ('5', 'Thursday'),
        ('6', 'Friday'),
    ], string='Day', compute='_compute_attendance_date', store=True)

    # Work Hours
    scheduled_hours = fields.Float(string='Scheduled Hours', default=8.0)
    actual_hours = fields.Float(
        string='Actual Hours',
        compute='_compute_actual_hours',
        store=True
    )
    overtime_hours = fields.Float(
        string='Overtime Hours',
        compute='_compute_overtime',
        store=True
    )
    late_hours = fields.Float(
        string='Late Hours',
        compute='_compute_late_hours',
        store=True
    )

    # Status
    attendance_status = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('half_day', 'Half Day'),
        ('leave', 'On Leave'),
        ('holiday', 'Holiday'),
    ], string='Status', compute='_compute_attendance_status', store=True)

    is_late = fields.Boolean(string='Late Arrival', compute='_compute_late_hours', store=True)
    is_early_leave = fields.Boolean(string='Early Leave')

    # Approval
    overtime_approved = fields.Boolean(string='OT Approved')
    approved_by_id = fields.Many2one('res.users', string='Approved By')

    @api.depends('check_in')
    def _compute_attendance_date(self):
        for attendance in self:
            if attendance.check_in:
                attendance.attendance_date = attendance.check_in.date()
                # Bangladesh week starts on Saturday (0)
                weekday = (attendance.check_in.weekday() + 2) % 7
                attendance.day_of_week = str(weekday)
            else:
                attendance.attendance_date = False
                attendance.day_of_week = False

    @api.depends('check_in', 'check_out')
    def _compute_actual_hours(self):
        for attendance in self:
            if attendance.check_in and attendance.check_out:
                delta = attendance.check_out - attendance.check_in
                attendance.actual_hours = delta.total_seconds() / 3600
            else:
                attendance.actual_hours = 0

    @api.depends('actual_hours', 'scheduled_hours')
    def _compute_overtime(self):
        for attendance in self:
            if attendance.actual_hours > attendance.scheduled_hours:
                attendance.overtime_hours = attendance.actual_hours - attendance.scheduled_hours
            else:
                attendance.overtime_hours = 0

    @api.depends('check_in')
    def _compute_late_hours(self):
        for attendance in self:
            if attendance.check_in:
                # Get employee's scheduled start time (default 9:00 AM)
                scheduled_start = attendance.check_in.replace(
                    hour=9, minute=0, second=0, microsecond=0
                )
                if attendance.check_in > scheduled_start:
                    delta = attendance.check_in - scheduled_start
                    attendance.late_hours = delta.total_seconds() / 3600
                    attendance.is_late = attendance.late_hours > 0.25  # 15 min grace
                else:
                    attendance.late_hours = 0
                    attendance.is_late = False
            else:
                attendance.late_hours = 0
                attendance.is_late = False

    @api.depends('actual_hours')
    def _compute_attendance_status(self):
        for attendance in self:
            if attendance.actual_hours >= 6:
                attendance.attendance_status = 'present'
            elif attendance.actual_hours >= 3:
                attendance.attendance_status = 'half_day'
            else:
                attendance.attendance_status = 'absent'


class AttendanceSummary(models.Model):
    """Monthly Attendance Summary"""
    _name = 'sd.hr.attendance.summary'
    _description = 'Attendance Summary'

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True
    )
    month = fields.Selection([
        ('01', 'January'), ('02', 'February'), ('03', 'March'),
        ('04', 'April'), ('05', 'May'), ('06', 'June'),
        ('07', 'July'), ('08', 'August'), ('09', 'September'),
        ('10', 'October'), ('11', 'November'), ('12', 'December'),
    ], string='Month', required=True)
    year = fields.Integer(string='Year', required=True)

    # Summary
    working_days = fields.Integer(string='Working Days')
    present_days = fields.Integer(string='Present Days')
    absent_days = fields.Integer(string='Absent Days')
    half_days = fields.Integer(string='Half Days')
    leave_days = fields.Integer(string='Leave Days')
    late_days = fields.Integer(string='Late Days')

    # Hours
    total_scheduled_hours = fields.Float(string='Scheduled Hours')
    total_actual_hours = fields.Float(string='Actual Hours')
    total_overtime_hours = fields.Float(string='Overtime Hours')
    approved_overtime_hours = fields.Float(string='Approved OT Hours')

    _sql_constraints = [
        ('unique_summary', 'unique(employee_id, month, year)',
         'Summary already exists for this employee and period!')
    ]

    @api.model
    def generate_monthly_summary(self, month, year):
        """Generate monthly attendance summary for all employees."""
        employees = self.env['hr.employee'].search([('active', '=', True)])

        for employee in employees:
            # Calculate summary from attendances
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
                    lambda a: a.attendance_status == 'present'
                )),
                'absent_days': len(attendances.filtered(
                    lambda a: a.attendance_status == 'absent'
                )),
                'half_days': len(attendances.filtered(
                    lambda a: a.attendance_status == 'half_day'
                )),
                'late_days': len(attendances.filtered(lambda a: a.is_late)),
                'total_actual_hours': sum(attendances.mapped('actual_hours')),
                'total_overtime_hours': sum(attendances.mapped('overtime_hours')),
                'approved_overtime_hours': sum(
                    attendances.filtered(lambda a: a.overtime_approved).mapped('overtime_hours')
                ),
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
```

---

## 4. Milestone 3: Leave Management

### 4.1 Leave Type Configuration

```xml
<!-- data/leave_types_data.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Annual Leave -->
    <record id="leave_type_annual" model="hr.leave.type">
        <field name="name">Annual Leave</field>
        <field name="allocation_type">fixed</field>
        <field name="allocation_validation_type">hr</field>
        <field name="leave_validation_type">hr</field>
        <field name="request_unit">day</field>
        <field name="color">2</field>
    </record>

    <!-- Casual Leave -->
    <record id="leave_type_casual" model="hr.leave.type">
        <field name="name">Casual Leave</field>
        <field name="allocation_type">fixed</field>
        <field name="leave_validation_type">manager</field>
        <field name="request_unit">day</field>
        <field name="color">3</field>
    </record>

    <!-- Sick Leave -->
    <record id="leave_type_sick" model="hr.leave.type">
        <field name="name">Sick Leave</field>
        <field name="allocation_type">fixed</field>
        <field name="leave_validation_type">manager</field>
        <field name="request_unit">day</field>
        <field name="color">1</field>
    </record>

    <!-- Maternity Leave -->
    <record id="leave_type_maternity" model="hr.leave.type">
        <field name="name">Maternity Leave</field>
        <field name="allocation_type">no</field>
        <field name="leave_validation_type">hr</field>
        <field name="request_unit">day</field>
        <field name="color">4</field>
    </record>

    <!-- Paternity Leave -->
    <record id="leave_type_paternity" model="hr.leave.type">
        <field name="name">Paternity Leave</field>
        <field name="allocation_type">no</field>
        <field name="leave_validation_type">hr</field>
        <field name="request_unit">day</field>
        <field name="color">5</field>
    </record>

    <!-- Compensatory Off -->
    <record id="leave_type_comp_off" model="hr.leave.type">
        <field name="name">Compensatory Off</field>
        <field name="allocation_type">fixed</field>
        <field name="leave_validation_type">manager</field>
        <field name="request_unit">day</field>
        <field name="color">6</field>
    </record>
</odoo>
```

### 4.2 Leave Extensions

```python
# models/hr_leave.py
class HrLeave(models.Model):
    """Enhanced Leave"""
    _inherit = 'hr.leave'

    # SD Extensions
    leave_reason = fields.Text(string='Reason for Leave')
    contact_during_leave = fields.Char(string='Contact Number During Leave')
    handover_to_id = fields.Many2one('hr.employee', string='Handover To')
    handover_notes = fields.Text(string='Handover Notes')

    # Medical
    medical_certificate = fields.Binary(string='Medical Certificate')
    medical_certificate_name = fields.Char(string='Certificate Filename')

    # Approval
    approval_date = fields.Date(string='Approval Date')


class HrLeaveAllocation(models.Model):
    """Enhanced Leave Allocation"""
    _inherit = 'hr.leave.allocation'

    # Annual allocation based on Bangladesh labor law
    @api.model
    def create_annual_allocations(self, year):
        """Create annual leave allocations for all employees."""
        employees = self.env['hr.employee'].search([
            ('active', '=', True),
            ('employment_type', 'in', ('permanent', 'probation'))
        ])

        leave_types = {
            'annual': (self.env.ref('sd_hr_extension.leave_type_annual'), 10),
            'casual': (self.env.ref('sd_hr_extension.leave_type_casual'), 10),
            'sick': (self.env.ref('sd_hr_extension.leave_type_sick'), 14),
        }

        for employee in employees:
            for leave_type, days in leave_types.values():
                existing = self.search([
                    ('employee_id', '=', employee.id),
                    ('holiday_status_id', '=', leave_type.id),
                    ('date_from', '>=', f'{year}-01-01'),
                    ('date_to', '<=', f'{year}-12-31'),
                ], limit=1)

                if not existing:
                    self.create({
                        'employee_id': employee.id,
                        'holiday_status_id': leave_type.id,
                        'number_of_days': days,
                        'date_from': f'{year}-01-01',
                        'date_to': f'{year}-12-31',
                        'state': 'validate',
                    })
```

---

## 5. Milestone 4: Bangladesh Payroll Structure

### 5.1 Salary Structure

```python
# models/hr_payroll.py  # v2.0 Note: Extends hr_payroll_community (OpenHRMS), not Enterprise hr_payroll
class HrPayslip(models.Model):
    """Enhanced Payslip for Bangladesh"""
    _inherit = 'hr.payslip'

    # SD Extensions
    attendance_summary_id = fields.Many2one(
        'sd.hr.attendance.summary',
        string='Attendance Summary'
    )
    loan_deduction_ids = fields.One2many(
        'sd.hr.loan.deduction',
        'payslip_id',
        string='Loan Deductions'
    )

    # Statutory
    pf_employee = fields.Float(string='PF (Employee)', compute='_compute_statutory')
    pf_employer = fields.Float(string='PF (Employer)', compute='_compute_statutory')
    income_tax = fields.Float(string='Income Tax', compute='_compute_statutory')

    # Overtime
    overtime_hours = fields.Float(string='Overtime Hours')
    overtime_amount = fields.Float(string='Overtime Amount')

    @api.depends('line_ids')
    def _compute_statutory(self):
        for payslip in self:
            payslip.pf_employee = sum(
                payslip.line_ids.filtered(lambda l: l.code == 'PF_EE').mapped('total')
            )
            payslip.pf_employer = sum(
                payslip.line_ids.filtered(lambda l: l.code == 'PF_ER').mapped('total')
            )
            payslip.income_tax = sum(
                payslip.line_ids.filtered(lambda l: l.code == 'TAX').mapped('total')
            )

    def action_payslip_done(self):
        """Override to process loan deductions."""
        res = super().action_payslip_done()
        for payslip in self:
            payslip._process_loan_deductions()
        return res

    def _process_loan_deductions(self):
        """Process loan EMI deductions."""
        self.ensure_one()
        LoanDeduction = self.env['sd.hr.loan.deduction']

        for loan in self.employee_id.loan_ids.filtered(
            lambda l: l.state == 'approved' and l.balance > 0
        ):
            if loan.emi_amount > 0:
                deduction_amount = min(loan.emi_amount, loan.balance)
                LoanDeduction.create({
                    'payslip_id': self.id,
                    'loan_id': loan.id,
                    'amount': deduction_amount,
                })
                loan.balance -= deduction_amount


class HrSalaryRule(models.Model):
    """Salary Rules"""
    _inherit = 'hr.salary.rule'

    # Bangladesh specific categories
    sd_rule_type = fields.Selection([
        ('basic', 'Basic Salary'),
        ('allowance', 'Allowance'),
        ('deduction', 'Deduction'),
        ('statutory', 'Statutory'),
        ('overtime', 'Overtime'),
        ('bonus', 'Bonus'),
    ], string='SD Rule Type')
```

### 5.2 Salary Structure Data

```xml
<!-- data/salary_structure_data.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Salary Structure -->
    <record id="sd_salary_structure" model="hr.payroll.structure">
        <field name="name">SD Bangladesh Salary Structure</field>
        <field name="code">SD_SALARY</field>
    </record>

    <!-- Basic Salary Rule -->
    <record id="rule_basic" model="hr.salary.rule">
        <field name="name">Basic Salary</field>
        <field name="code">BASIC</field>
        <field name="sequence">1</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.BASIC"/>
        <field name="condition_select">none</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">result = contract.wage</field>
    </record>

    <!-- House Rent Allowance -->
    <record id="rule_hra" model="hr.salary.rule">
        <field name="name">House Rent Allowance</field>
        <field name="code">HRA</field>
        <field name="sequence">2</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.ALW"/>
        <field name="condition_select">none</field>
        <field name="amount_select">percentage</field>
        <field name="amount_percentage">50</field>
        <field name="amount_percentage_base">BASIC</field>
    </record>

    <!-- Medical Allowance -->
    <record id="rule_medical" model="hr.salary.rule">
        <field name="name">Medical Allowance</field>
        <field name="code">MED</field>
        <field name="sequence">3</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.ALW"/>
        <field name="condition_select">none</field>
        <field name="amount_select">percentage</field>
        <field name="amount_percentage">10</field>
        <field name="amount_percentage_base">BASIC</field>
    </record>

    <!-- Conveyance Allowance -->
    <record id="rule_conveyance" model="hr.salary.rule">
        <field name="name">Conveyance Allowance</field>
        <field name="code">CONV</field>
        <field name="sequence">4</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.ALW"/>
        <field name="condition_select">none</field>
        <field name="amount_select">fix</field>
        <field name="amount_fix">2500</field>
    </record>

    <!-- Provident Fund (Employee) -->
    <record id="rule_pf_employee" model="hr.salary.rule">
        <field name="name">Provident Fund (Employee)</field>
        <field name="code">PF_EE</field>
        <field name="sequence">10</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.DED"/>
        <field name="condition_select">python</field>
        <field name="condition_python">result = employee.pf_enrolled</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">result = -categories.BASIC * (employee.pf_contribution_percent / 100)</field>
    </record>

    <!-- Provident Fund (Employer) -->
    <record id="rule_pf_employer" model="hr.salary.rule">
        <field name="name">Provident Fund (Employer)</field>
        <field name="code">PF_ER</field>
        <field name="sequence">11</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.COMP"/>
        <field name="condition_select">python</field>
        <field name="condition_python">result = employee.pf_enrolled</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">result = categories.BASIC * (employee.pf_contribution_percent / 100)</field>
    </record>

    <!-- Income Tax -->
    <record id="rule_income_tax" model="hr.salary.rule">
        <field name="name">Income Tax</field>
        <field name="code">TAX</field>
        <field name="sequence">15</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.DED"/>
        <field name="condition_select">none</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">
# Bangladesh Income Tax Calculation
annual_income = (categories.GROSS) * 12
tax_free = 350000  # BDT 3.5 Lakh

if annual_income &lt;= tax_free:
    result = 0
elif annual_income &lt;= 450000:
    result = -((annual_income - tax_free) * 0.05) / 12
elif annual_income &lt;= 750000:
    result = -((100000 * 0.05) + (annual_income - 450000) * 0.10) / 12
elif annual_income &lt;= 1150000:
    result = -((100000 * 0.05) + (300000 * 0.10) + (annual_income - 750000) * 0.15) / 12
elif annual_income &lt;= 1650000:
    result = -((100000 * 0.05) + (300000 * 0.10) + (400000 * 0.15) + (annual_income - 1150000) * 0.20) / 12
else:
    result = -((100000 * 0.05) + (300000 * 0.10) + (400000 * 0.15) + (500000 * 0.20) + (annual_income - 1650000) * 0.25) / 12
        </field>
    </record>

    <!-- Overtime -->
    <record id="rule_overtime" model="hr.salary.rule">
        <field name="name">Overtime</field>
        <field name="code">OT</field>
        <field name="sequence">5</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.ALW"/>
        <field name="condition_select">none</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">
# OT = (Basic/208) * 2 * OT Hours
hourly_rate = categories.BASIC / 208
result = hourly_rate * 2 * payslip.overtime_hours
        </field>
    </record>

    <!-- Loan Deduction -->
    <record id="rule_loan" model="hr.salary.rule">
        <field name="name">Loan Deduction</field>
        <field name="code">LOAN</field>
        <field name="sequence">20</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.DED"/>
        <field name="condition_select">none</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">result = -sum(payslip.loan_deduction_ids.mapped('amount'))</field>
    </record>

    <!-- Net Salary -->
    <record id="rule_net" model="hr.salary.rule">
        <field name="name">Net Salary</field>
        <field name="code">NET</field>
        <field name="sequence">100</field>
        <field name="struct_id" ref="sd_salary_structure"/>
        <field name="category_id" ref="hr_payroll_community.NET"/>
        <field name="condition_select">none</field>
        <field name="amount_select">code</field>
        <field name="amount_python_compute">result = categories.GROSS + categories.DED</field>
    </record>
</odoo>
```

---

## 6. Milestone 5: Loan Management

### 6.1 Loan Model

```python
# models/hr_loan.py
class HrLoan(models.Model):
    """Employee Loan"""
    _name = 'sd.hr.loan'
    _description = 'Employee Loan'
    _inherit = ['mail.thread', 'sd.mixin.approval']

    name = fields.Char(string='Loan Reference', required=True, default='New', readonly=True)
    employee_id = fields.Many2one('hr.employee', string='Employee', required=True)
    department_id = fields.Many2one(related='employee_id.department_id')
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    # Loan Details
    loan_type = fields.Selection([
        ('salary_advance', 'Salary Advance'),
        ('personal', 'Personal Loan'),
        ('emergency', 'Emergency Loan'),
        ('festival', 'Festival Advance'),
    ], string='Loan Type', required=True)
    loan_amount = fields.Float(string='Loan Amount', required=True)
    interest_rate = fields.Float(string='Interest Rate %', default=0)
    tenure_months = fields.Integer(string='Tenure (Months)', required=True)

    # EMI
    emi_amount = fields.Float(string='EMI Amount', compute='_compute_emi', store=True)
    total_payable = fields.Float(string='Total Payable', compute='_compute_emi', store=True)
    balance = fields.Float(string='Outstanding Balance')

    # Dates
    request_date = fields.Date(string='Request Date', default=fields.Date.today)
    approval_date = fields.Date(string='Approval Date')
    disbursement_date = fields.Date(string='Disbursement Date')
    first_emi_date = fields.Date(string='First EMI Date')

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('disbursed', 'Disbursed'),
        ('closed', 'Closed'),
        ('rejected', 'Rejected'),
    ], default='draft', tracking=True)

    # Deductions
    deduction_ids = fields.One2many('sd.hr.loan.deduction', 'loan_id', string='Deductions')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('sd.hr.loan') or 'New'
        records = super().create(vals_list)
        for record in records:
            record.balance = record.loan_amount
        return records

    @api.depends('loan_amount', 'interest_rate', 'tenure_months')
    def _compute_emi(self):
        for loan in self:
            if loan.tenure_months:
                principal = loan.loan_amount
                rate = loan.interest_rate / 100 / 12
                n = loan.tenure_months

                if rate > 0:
                    # EMI formula
                    loan.emi_amount = principal * rate * ((1 + rate) ** n) / (((1 + rate) ** n) - 1)
                else:
                    loan.emi_amount = principal / n

                loan.total_payable = loan.emi_amount * n
            else:
                loan.emi_amount = 0
                loan.total_payable = 0

    def action_submit(self):
        self.write({'state': 'submitted'})

    def action_approve(self):
        self.write({
            'state': 'approved',
            'approval_date': fields.Date.today()
        })

    def action_disburse(self):
        self.write({
            'state': 'disbursed',
            'disbursement_date': fields.Date.today()
        })

    def action_close(self):
        for loan in self:
            if loan.balance > 0:
                raise UserError(_('Cannot close loan with outstanding balance.'))
        self.write({'state': 'closed'})


class HrLoanDeduction(models.Model):
    """Loan EMI Deduction"""
    _name = 'sd.hr.loan.deduction'
    _description = 'Loan Deduction'

    loan_id = fields.Many2one('sd.hr.loan', string='Loan', required=True, ondelete='cascade')
    payslip_id = fields.Many2one('hr.payslip', string='Payslip')
    amount = fields.Float(string='Amount', required=True)
    deduction_date = fields.Date(string='Deduction Date', default=fields.Date.today)
```

---

## 7-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M13.6: Bonus Calculation | Festival bonus, annual bonus |
| M13.7: Final Settlement | Gratuity, leave encashment |
| M13.8: HR Reports | Payslip, attendance reports |
| M13.9: Testing | Unit tests, integration tests |
| M13.10: Sign-off | Documentation, deployment |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Employee extensions | Complete |
| Attendance management | Working |
| Leave management | Working |
| Payroll structure | Bangladesh compliant |
| Statutory deductions | PF, Tax working |
| Loan management | Working |
| Test coverage | 80%+ |

---

---

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
|---------------|-------------|----------------------|--------|
| RFP 6.7.1 | Employee Master Data | Extended employee model with Bangladesh fields | Full |
| RFP 6.7.2 | Attendance Management | Biometric integration, overtime calculation | Full |
| RFP 6.7.3 | Leave Management | Bangladesh Labor Act compliant leave types | Full |
| RFP 6.7.4 | Payroll (Basic) | OpenHRMS payroll + Bangladesh PF/TDS/bonus | Full |
| RFP 5.1.6 | Human Resources Module Scope | Complete HR lifecycle management | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
|------------|----------------|------------------------|
| MOD-011 | HR Module Customizations Technical Specification | Detailed technical spec for sd_hr_extension (480 hours) |

**END OF PHASE 13 DOCUMENT**
