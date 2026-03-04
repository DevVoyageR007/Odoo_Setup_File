# HR MODULE CUSTOMIZATIONS - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-011 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MOD-011 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | 3-Phase Review (Technical, Functional, Legal) |
| Estimated Implementation Effort | 400 Person-Hours |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models](#3-data-models)
4. [Views and User Interface](#4-views-and-user-interface)
5. [Business Logic & Algorithms](#5-business-logic--algorithms)
6. [Reports](#6-reports)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

**Current State Challenges:**

| Challenge | Impact | Compliance Risk |
|-----------|--------|-----------------|
| Manual attendance tracking | Payroll errors, disputes | Labor Act violation |
| Excel-based payroll | Calculation errors, no audit trail | Tax compliance issues |
| No leave balance tracking | Over/under utilization | Employee dissatisfaction |
| Manual PF calculations | Errors in contributions | PF Act violation |
| No TDS automation | Late filing, penalties | Income Tax violations |
| Paper-based HR records | Lost documents, no backup | Legal disputes |

**Target State Benefits:**

| Benefit | Target Metric | Business Value |
|---------|--------------|----------------|
| Automated attendance | 100% accurate tracking | Eliminate disputes |
| Automated payroll | Zero calculation errors | Full compliance |
| Leave management | Real-time balances | Employee satisfaction |
| PF automation | 100% accurate contributions | Legal compliance |
| TDS automation | Timely filing | Avoid penalties |
| Digital HR records | 100% digitized | Audit-ready |

**Workforce Profile:**

| Category | Count | Departments |
|----------|-------|-------------|
| Permanent Employees | 45 | All departments |
| Contractual Staff | 15 | Warehouse, Delivery |
| Temporary Workers | 10 | Manufacturing (seasonal) |
| **Total** | **70** | |

**Departments:**
- Sales & Marketing (15)
- Warehouse & Logistics (20)
- Manufacturing (15)
- Finance & Accounts (8)
- HR & Admin (5)
- IT (4)
- Management (3)

### 1.2 Module Objectives

| Objective ID | Description | Compliance Reference |
|--------------|-------------|----------------------|
| OBJ-HR-001 | Employee master with Bangladesh-specific fields | Labor Act 2006 |
| OBJ-HR-002 | Attendance management with overtime | Labor Act Chapter V |
| OBJ-HR-003 | Leave management per Bangladesh rules | Labor Act Chapter X |
| OBJ-HR-004 | Payroll with PF, TDS, bonuses | Labor Act, Income Tax |
| OBJ-HR-005 | Provident Fund management | PF Act, Labor Act 264 |
| OBJ-HR-006 | Festival bonus processing | Labor Act |
| OBJ-HR-007 | Compliance reporting | NBR, Labor Office |

### 1.3 Legal Compliance Requirements

**Bangladesh Labor Act 2006 (Amended 2018):**

| Section | Requirement | Implementation |
|---------|-------------|----------------|
| Chapter V | Working hours: 8 hours/day, max 10 with overtime | Attendance tracking |
| Chapter VI | Wages within 7-10 days of month end | Payroll processing |
| Chapter X | Leave entitlements | Leave management |
| Section 120 | Overtime at 2x normal rate | Overtime calculation |
| Section 264 | Provident Fund: 7-8% contribution | PF module |
| Section 232-234 | Workers Participation Fund (5% profit) | WPF tracking |

**Income Tax Ordinance 1984:**

| Requirement | Implementation |
|-------------|----------------|
| TDS from salary | Auto TDS calculation |
| Tax slabs application | Progressive tax rates |
| Tax certificate issuance | Annual tax certificate |

### 1.4 Success Criteria

**Compliance Success Criteria:**

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Payroll accuracy | Error-free payslips | 100% |
| Leave balance accuracy | Correct calculations | 100% |
| PF contribution accuracy | Correct deductions | 100% |
| TDS accuracy | Correct tax deduction | 100% |
| On-time payroll | Salary by 7th | 100% |

**Operational Success Criteria:**

| Criteria | Measurement | Target |
|----------|-------------|--------|
| Payroll processing time | Hours to process | < 4 hours |
| Leave approval time | Request to approval | < 1 day |
| Employee self-service adoption | Using portal | 80% |
| Report generation time | Time to generate | < 1 minute |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 Employee Master Data Extensions

#### 2.1.1 Bangladesh-Specific Fields

| Field | Description | Validation |
|-------|-------------|------------|
| National ID (NID) | 10 or 17 digit NID | Format validation |
| TIN | Tax Identification Number | 12 digits |
| Birth Certificate No | For employees without NID | Optional |
| Passport Number | For foreign travel | Optional |
| Bank Account No | Salary disbursement | Required for permanent |
| Bank Name | Employee's bank | Required |
| Bank Branch | Branch name | Required |
| Bank Routing No | 9 digit routing | Required |
| Emergency Contact | Name and phone | Required |
| Blood Group | Medical emergency | Optional |
| Religion | For leave (Eid, Puja) | Optional |
| Marital Status | Tax calculation | Required |
| Spouse Name | Dependent tracking | If married |
| Children Count | Dependent tracking | Optional |

#### 2.1.2 Employment Information

| Field | Description | Values |
|-------|-------------|--------|
| Employment Type | Contract type | Permanent/Contractual/Temporary |
| Date of Joining | Start date | Required |
| Probation End Date | Probation period | Usually +6 months |
| Confirmation Date | Confirmed permanent | After probation |
| Department | Work department | Required |
| Designation | Job title | Required |
| Grade | Salary grade | A/B/C/D/E |
| Reporting Manager | Supervisor | Required |
| Work Location | Office/Warehouse/Factory | Required |

### 2.2 Attendance Management

#### 2.2.1 Attendance Rules (Bangladesh Labor Act)

| Rule | Description | Reference |
|------|-------------|-----------|
| Working Hours | 8 hours per day | Section 100 |
| Weekly Hours | Maximum 48 hours | Section 101 |
| Weekly Holiday | 1 day (typically Friday) | Section 103 |
| Overtime Limit | Maximum 2 hours/day | Section 102 |
| Overtime Rate | 2x basic hourly rate | Section 120 |

#### 2.2.2 Attendance Tracking

```
Daily Attendance Record:
┌─────────────────────────────────────────────────────────┐
│ Employee: EMP-001 | Date: 2026-02-04                    │
├─────────────────────────────────────────────────────────┤
│ Scheduled: 09:00 AM - 06:00 PM (9 hours, 1 hour break)  │
│ Check-In:  08:55 AM ✓                                   │
│ Check-Out: 07:30 PM                                     │
│ Total Hours: 9.58 hours                                 │
│ Regular: 8.00 hours                                     │
│ Overtime: 1.50 hours                                    │
│ Late Arrival: No                                        │
│ Early Leave: No                                         │
│ Status: Present + Overtime                              │
└─────────────────────────────────────────────────────────┘
```

#### 2.2.3 Attendance Status Types

| Status | Code | Description |
|--------|------|-------------|
| Present | P | Normal attendance |
| Absent | A | No attendance record |
| Half Day | HD | Less than 4 hours |
| Late | L | Arrival after grace period |
| Early Leave | EL | Left before end time |
| On Leave | OL | Approved leave |
| Holiday | H | Weekly/Festival holiday |
| Overtime | OT | Extra hours worked |
| Work From Home | WFH | Remote work |
| Business Travel | BT | Official travel |

### 2.3 Leave Management

#### 2.3.1 Leave Types (Bangladesh Labor Act 2006)

| Leave Type | Entitlement | Carry Forward | Encashment |
|------------|-------------|---------------|------------|
| Casual Leave | 10 days/year | No | No |
| Sick Leave | 14 days/year | No | No |
| Annual/Earned Leave | 1 day per 18 days worked | Yes, max 50% | Yes |
| Maternity Leave | 16 weeks (8+8) | N/A | N/A |
| Paternity Leave | 5 days (company policy) | No | No |
| Festival Leave | As per company (Eid, Puja) | No | No |
| Compensatory Off | Against overtime/holiday work | Within 3 months | No |
| Leave Without Pay | As approved | N/A | N/A |

#### 2.3.2 Leave Accrual Rules

```python
ANNUAL_LEAVE_ACCRUAL = {
    'basis': 'per_18_days_worked',
    'max_accrual': 40,  # days per year
    'carry_forward': 0.5,  # 50% can be carried
    'max_balance': 60,  # maximum balance
    'encashment_rate': 'basic_salary / 30',
}

SICK_LEAVE_ACCRUAL = {
    'basis': 'annual_credit',
    'credit_amount': 14,  # days per year
    'carry_forward': 0,  # no carry forward
    'medical_certificate': 'required_if_more_than_2_days',
}

CASUAL_LEAVE_ACCRUAL = {
    'basis': 'annual_credit',
    'credit_amount': 10,  # days per year
    'carry_forward': 0,  # no carry forward
    'max_consecutive': 3,  # max 3 days at once
}
```

#### 2.3.3 Leave Workflow

```
Leave Request Submitted
         │
         ▼
┌─────────────────────────┐
│ Check Leave Balance     │
└───────────┬─────────────┘
            │
     ┌──────┴──────┐
     │             │
     ▼             ▼
┌─────────┐   ┌───────────┐
│ Balance │   │ No Balance│
│ OK      │   │ Available │
└────┬────┘   └─────┬─────┘
     │              │
     ▼              ▼
┌─────────────┐  ┌──────────────┐
│ Manager     │  │ Reject with  │
│ Approval    │  │ Reason       │
└──────┬──────┘  └──────────────┘
       │
  ┌────┴────┐
  │         │
  ▼         ▼
┌──────┐  ┌────────┐
│Approve│  │ Reject │
└───┬───┘  └────────┘
    │
    ▼
┌──────────────┐
│ Deduct       │
│ Leave Balance│
└──────┬───────┘
    │
    ▼
┌──────────────┐
│ Update       │
│ Attendance   │
└──────────────┘
```

### 2.4 Payroll Processing

#### 2.4.1 Salary Structure (Bangladesh Standard)

| Component | Calculation | Percentage of Gross |
|-----------|-------------|---------------------|
| Basic Salary | Fixed | 50-60% |
| House Rent Allowance (HRA) | 50% of Basic | 25-30% |
| Medical Allowance | 10% of Basic | 5% |
| Conveyance Allowance | Fixed/10% of Basic | 5% |
| Other Allowances | As per company | Variable |
| **Gross Salary** | Sum of above | 100% |

**Deductions:**

| Component | Calculation | Reference |
|-----------|-------------|-----------|
| Provident Fund | 7-8% of Basic (Employee) | Labor Act 264 |
| TDS (Tax) | As per tax slabs | Income Tax Ord. |
| Advance Recovery | If applicable | Per agreement |
| Loan Recovery | If applicable | Per agreement |
| Late Deduction | Per company policy | Policy |
| **Net Salary** | Gross - Deductions | |

#### 2.4.2 Sample Salary Calculation

```
Employee: Sales Executive (Grade C)
Month: February 2026

EARNINGS:
├── Basic Salary:           BDT 25,000
├── House Rent Allowance:   BDT 12,500 (50% of Basic)
├── Medical Allowance:      BDT  2,500 (10% of Basic)
├── Conveyance Allowance:   BDT  2,500 (10% of Basic)
├── Mobile Allowance:       BDT  1,000 (Fixed)
├── Overtime (10 hours):    BDT  2,604 (Basic/208 × 2 × 10)
├── Gross Salary:           BDT 46,104

DEDUCTIONS:
├── Provident Fund (8%):    BDT  2,000 (8% of Basic)
├── TDS:                    BDT      0 (Below taxable limit)
├── Advance Recovery:       BDT  5,000 (Previous advance)
├── Total Deductions:       BDT  7,000

NET SALARY:                 BDT 39,104
```

#### 2.4.3 Overtime Calculation

```python
def calculate_overtime(employee, month):
    """
    Calculate overtime as per Bangladesh Labor Act Section 120
    Overtime = Basic Hourly Rate × 2 × Overtime Hours
    """
    basic_salary = employee.basic_salary
    working_days_per_month = 26  # Standard
    hours_per_day = 8

    # Basic hourly rate
    hourly_rate = basic_salary / (working_days_per_month * hours_per_day)

    # Get overtime hours from attendance
    overtime_hours = get_monthly_overtime_hours(employee, month)

    # Overtime at double rate
    overtime_amount = hourly_rate * 2 * overtime_hours

    return {
        'hours': overtime_hours,
        'hourly_rate': hourly_rate,
        'overtime_rate': hourly_rate * 2,
        'amount': overtime_amount
    }
```

### 2.5 Provident Fund Management

#### 2.5.1 PF Rules (Labor Act Section 264)

| Rule | Description |
|------|-------------|
| Eligibility | After 1 year of service |
| Employee Contribution | 7-8% of Basic Salary |
| Employer Contribution | Equal to employee (7-8%) |
| Withdrawal | On leaving service after 5 years |
| Interest | As declared by PF trust |
| Tax Benefit | Contribution is tax-exempt (NBR recognized PF) |

#### 2.5.2 PF Calculation

```
Monthly PF Contribution:
├── Basic Salary:           BDT 25,000
├── Employee PF (8%):       BDT  2,000
├── Employer PF (8%):       BDT  2,000
├── Total to PF Account:    BDT  4,000

Annual PF Summary:
├── Opening Balance:        BDT 120,000
├── Employee Contribution:  BDT  24,000 (12 months × 2,000)
├── Employer Contribution:  BDT  24,000 (12 months × 2,000)
├── Interest (8%):          BDT  13,440
├── Closing Balance:        BDT 181,440
```

### 2.6 Festival Bonus

#### 2.6.1 Festival Bonus Rules

| Rule | Description | Reference |
|------|-------------|-----------|
| Entitlement | After 1 year of service | Labor Act |
| Amount | 1 month's Basic Salary | Company Policy |
| Occasions | Eid-ul-Fitr, Eid-ul-Adha | 2 per year |
| Pro-rata | For < 1 year service | Proportionate |
| Tax | Subject to TDS | Income Tax |

#### 2.6.2 Bonus Calculation

```python
def calculate_festival_bonus(employee, bonus_date):
    """
    Calculate festival bonus based on service period
    """
    if employee.service_years >= 1:
        # Full bonus = 1 month basic
        return employee.basic_salary
    else:
        # Pro-rata for less than 1 year
        months_of_service = employee.service_months
        pro_rata = employee.basic_salary * (months_of_service / 12)
        return pro_rata
```

### 2.7 Tax Deduction at Source (TDS)

#### 2.7.1 Bangladesh Income Tax Slabs (FY 2025-26)

| Annual Income (BDT) | Tax Rate |
|---------------------|----------|
| Up to 3,50,000 | 0% |
| 3,50,001 - 4,50,000 | 5% |
| 4,50,001 - 7,50,000 | 10% |
| 7,50,001 - 11,50,000 | 15% |
| 11,50,001 - 16,50,000 | 20% |
| Above 16,50,000 | 25% |

**Note:** Women, senior citizens (65+), and disabled persons get BDT 4,00,000 threshold.

#### 2.7.2 TDS Calculation Algorithm

```python
def calculate_annual_tax(employee, financial_year):
    """
    Calculate annual tax liability based on Bangladesh tax slabs
    """
    # Calculate annual taxable income
    annual_gross = employee.monthly_gross * 12
    annual_bonus = employee.basic_salary * 2  # 2 festival bonuses

    # Exemptions
    pf_exemption = employee.basic_salary * 0.08 * 12  # Employee PF
    investment_exemption = min(
        employee.investments,
        annual_gross * 0.25,  # Max 25% of income
        15_00_000  # Max limit
    )

    # Taxable income
    taxable_income = annual_gross + annual_bonus - pf_exemption - investment_exemption

    # Determine threshold based on category
    if employee.gender == 'female' or employee.age >= 65 or employee.is_disabled:
        threshold = 4_00_000
    else:
        threshold = 3_50_000

    # Calculate tax based on slabs
    tax = calculate_slab_tax(taxable_income, threshold)

    # Monthly TDS
    monthly_tds = tax / 12

    return {
        'annual_taxable': taxable_income,
        'annual_tax': tax,
        'monthly_tds': monthly_tds
    }

def calculate_slab_tax(taxable_income, threshold):
    """Apply progressive tax slabs"""
    tax = 0

    slabs = [
        (threshold, 0),
        (1_00_000, 0.05),
        (3_00_000, 0.10),
        (4_00_000, 0.15),
        (5_00_000, 0.20),
        (float('inf'), 0.25)
    ]

    remaining = taxable_income
    for slab_amount, rate in slabs:
        if remaining <= 0:
            break
        taxable_in_slab = min(remaining, slab_amount)
        tax += taxable_in_slab * rate
        remaining -= slab_amount

    return tax
```

---

## 3. DATA MODELS

### 3.1 Employee Extensions

```python
class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    # Bangladesh-Specific Identification
    nid_number = fields.Char(
        string='National ID (NID)',
        size=17,
        tracking=True,
        help='10 or 17 digit National ID Number'
    )
    tin_number = fields.Char(
        string='Tax Identification Number (TIN)',
        size=12,
        tracking=True,
        help='12 digit TIN from NBR'
    )
    birth_certificate_no = fields.Char(
        string='Birth Certificate No',
        help='For employees without NID'
    )

    # Banking Information
    bank_account_number = fields.Char(
        string='Bank Account Number',
        required=True
    )
    bank_name = fields.Char(
        string='Bank Name',
        required=True
    )
    bank_branch = fields.Char(
        string='Bank Branch',
        required=True
    )
    bank_routing_number = fields.Char(
        string='Routing Number',
        size=9,
        help='9 digit bank routing number'
    )

    # Employment Details
    employment_type = fields.Selection([
        ('permanent', 'Permanent'),
        ('contractual', 'Contractual'),
        ('temporary', 'Temporary'),
        ('probation', 'On Probation')
    ], string='Employment Type', default='probation', tracking=True)

    date_of_joining = fields.Date(
        string='Date of Joining',
        required=True,
        tracking=True
    )
    probation_end_date = fields.Date(
        string='Probation End Date'
    )
    confirmation_date = fields.Date(
        string='Confirmation Date',
        tracking=True
    )

    # Grade and Designation
    grade = fields.Selection([
        ('A', 'Grade A - Executive'),
        ('B', 'Grade B - Senior'),
        ('C', 'Grade C - Mid-Level'),
        ('D', 'Grade D - Junior'),
        ('E', 'Grade E - Entry Level')
    ], string='Grade', tracking=True)

    # Personal Information (Bangladesh)
    blood_group = fields.Selection([
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('O+', 'O+'), ('O-', 'O-'),
        ('AB+', 'AB+'), ('AB-', 'AB-')
    ], string='Blood Group')

    religion = fields.Selection([
        ('islam', 'Islam'),
        ('hinduism', 'Hinduism'),
        ('buddhism', 'Buddhism'),
        ('christianity', 'Christianity'),
        ('other', 'Other')
    ], string='Religion')

    # Emergency Contact
    emergency_contact_name = fields.Char(
        string='Emergency Contact Name',
        required=True
    )
    emergency_contact_phone = fields.Char(
        string='Emergency Contact Phone',
        required=True
    )
    emergency_contact_relation = fields.Char(
        string='Relation'
    )

    # Family Information
    spouse_name = fields.Char(
        string='Spouse Name'
    )
    children_count = fields.Integer(
        string='Number of Children',
        default=0
    )

    # Salary Information
    basic_salary = fields.Monetary(
        string='Basic Salary',
        currency_field='currency_id',
        tracking=True
    )
    hra_percentage = fields.Float(
        string='HRA %',
        default=50.0
    )
    medical_allowance = fields.Monetary(
        string='Medical Allowance',
        currency_field='currency_id'
    )
    conveyance_allowance = fields.Monetary(
        string='Conveyance Allowance',
        currency_field='currency_id'
    )
    other_allowance = fields.Monetary(
        string='Other Allowances',
        currency_field='currency_id'
    )
    gross_salary = fields.Monetary(
        string='Gross Salary',
        compute='_compute_gross_salary',
        store=True,
        currency_field='currency_id'
    )

    # PF Configuration
    pf_enrolled = fields.Boolean(
        string='PF Enrolled',
        default=False
    )
    pf_contribution_rate = fields.Float(
        string='PF Rate %',
        default=8.0
    )
    pf_account_number = fields.Char(
        string='PF Account Number'
    )

    # Tax Configuration
    is_tax_exempted = fields.Boolean(
        string='Tax Exempted',
        default=False
    )
    investment_declaration = fields.Monetary(
        string='Investment Declaration',
        currency_field='currency_id',
        help='Annual investment for tax rebate'
    )

    # Leave Balances (Computed)
    casual_leave_balance = fields.Float(
        string='Casual Leave Balance',
        compute='_compute_leave_balances'
    )
    sick_leave_balance = fields.Float(
        string='Sick Leave Balance',
        compute='_compute_leave_balances'
    )
    annual_leave_balance = fields.Float(
        string='Annual Leave Balance',
        compute='_compute_leave_balances'
    )

    # Service Duration
    service_years = fields.Float(
        string='Years of Service',
        compute='_compute_service_duration'
    )
    service_months = fields.Float(
        string='Months of Service',
        compute='_compute_service_duration'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    @api.depends('basic_salary', 'hra_percentage', 'medical_allowance',
                 'conveyance_allowance', 'other_allowance')
    def _compute_gross_salary(self):
        for employee in self:
            hra = employee.basic_salary * (employee.hra_percentage / 100)
            employee.gross_salary = (
                employee.basic_salary +
                hra +
                (employee.medical_allowance or 0) +
                (employee.conveyance_allowance or 0) +
                (employee.other_allowance or 0)
            )

    @api.depends('date_of_joining')
    def _compute_service_duration(self):
        today = fields.Date.today()
        for employee in self:
            if employee.date_of_joining:
                delta = relativedelta(today, employee.date_of_joining)
                employee.service_years = delta.years + (delta.months / 12)
                employee.service_months = delta.years * 12 + delta.months
            else:
                employee.service_years = 0
                employee.service_months = 0

    def _compute_leave_balances(self):
        for employee in self:
            # Calculate from hr.leave.allocation and hr.leave records
            allocation_obj = self.env['hr.leave.allocation']
            leave_obj = self.env['hr.leave']

            for leave_type, field_name in [
                ('casual', 'casual_leave_balance'),
                ('sick', 'sick_leave_balance'),
                ('annual', 'annual_leave_balance')
            ]:
                leave_type_rec = self.env['hr.leave.type'].search([
                    ('code', '=', leave_type)
                ], limit=1)

                if leave_type_rec:
                    allocated = sum(allocation_obj.search([
                        ('employee_id', '=', employee.id),
                        ('holiday_status_id', '=', leave_type_rec.id),
                        ('state', '=', 'validate')
                    ]).mapped('number_of_days'))

                    taken = sum(leave_obj.search([
                        ('employee_id', '=', employee.id),
                        ('holiday_status_id', '=', leave_type_rec.id),
                        ('state', '=', 'validate')
                    ]).mapped('number_of_days'))

                    setattr(employee, field_name, allocated - taken)
                else:
                    setattr(employee, field_name, 0)

    @api.constrains('nid_number')
    def _check_nid_format(self):
        for employee in self:
            if employee.nid_number:
                if len(employee.nid_number) not in [10, 17]:
                    raise ValidationError('NID must be 10 or 17 digits')
                if not employee.nid_number.isdigit():
                    raise ValidationError('NID must contain only digits')

    @api.constrains('tin_number')
    def _check_tin_format(self):
        for employee in self:
            if employee.tin_number:
                if len(employee.tin_number) != 12:
                    raise ValidationError('TIN must be 12 digits')


class HrLeaveTypeBD(models.Model):
    _inherit = 'hr.leave.type'

    code = fields.Selection([
        ('casual', 'Casual Leave'),
        ('sick', 'Sick Leave'),
        ('annual', 'Annual/Earned Leave'),
        ('maternity', 'Maternity Leave'),
        ('paternity', 'Paternity Leave'),
        ('compensatory', 'Compensatory Off'),
        ('lwp', 'Leave Without Pay'),
        ('festival', 'Festival Leave')
    ], string='Leave Code')

    annual_allocation = fields.Integer(
        string='Annual Allocation',
        help='Days allocated per year'
    )
    allow_carry_forward = fields.Boolean(
        string='Allow Carry Forward',
        default=False
    )
    carry_forward_percentage = fields.Float(
        string='Carry Forward %',
        default=0
    )
    allow_encashment = fields.Boolean(
        string='Allow Encashment',
        default=False
    )
    max_consecutive_days = fields.Integer(
        string='Max Consecutive Days',
        help='Maximum consecutive days allowed'
    )
    requires_attachment = fields.Boolean(
        string='Requires Attachment',
        help='Medical certificate required'
    )
    attachment_after_days = fields.Integer(
        string='Attachment After Days',
        default=2,
        help='Attachment required after these many days'
    )
```

### 3.2 Payroll Models

```python
class HrPayslipBD(models.Model):
    _inherit = 'hr.payslip'

    # Bangladesh-Specific Fields
    basic_salary = fields.Monetary(
        string='Basic Salary',
        currency_field='currency_id'
    )
    hra_amount = fields.Monetary(
        string='House Rent Allowance',
        currency_field='currency_id'
    )
    medical_allowance = fields.Monetary(
        string='Medical Allowance',
        currency_field='currency_id'
    )
    conveyance_allowance = fields.Monetary(
        string='Conveyance Allowance',
        currency_field='currency_id'
    )
    other_allowance = fields.Monetary(
        string='Other Allowances',
        currency_field='currency_id'
    )

    # Overtime
    overtime_hours = fields.Float(
        string='Overtime Hours'
    )
    overtime_amount = fields.Monetary(
        string='Overtime Amount',
        currency_field='currency_id'
    )

    # Gross
    gross_salary = fields.Monetary(
        string='Gross Salary',
        compute='_compute_totals',
        store=True,
        currency_field='currency_id'
    )

    # Deductions
    pf_employee = fields.Monetary(
        string='PF (Employee)',
        currency_field='currency_id'
    )
    pf_employer = fields.Monetary(
        string='PF (Employer)',
        currency_field='currency_id'
    )
    tds_amount = fields.Monetary(
        string='TDS',
        currency_field='currency_id'
    )
    advance_deduction = fields.Monetary(
        string='Advance Deduction',
        currency_field='currency_id'
    )
    loan_deduction = fields.Monetary(
        string='Loan Deduction',
        currency_field='currency_id'
    )
    other_deduction = fields.Monetary(
        string='Other Deductions',
        currency_field='currency_id'
    )

    # Total Deductions
    total_deductions = fields.Monetary(
        string='Total Deductions',
        compute='_compute_totals',
        store=True,
        currency_field='currency_id'
    )

    # Net Salary
    net_salary = fields.Monetary(
        string='Net Salary',
        compute='_compute_totals',
        store=True,
        currency_field='currency_id'
    )

    # Attendance Summary
    working_days = fields.Integer(
        string='Working Days'
    )
    present_days = fields.Integer(
        string='Present Days'
    )
    absent_days = fields.Integer(
        string='Absent Days'
    )
    leave_days = fields.Integer(
        string='Leave Days'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    @api.depends('basic_salary', 'hra_amount', 'medical_allowance',
                 'conveyance_allowance', 'other_allowance', 'overtime_amount',
                 'pf_employee', 'tds_amount', 'advance_deduction',
                 'loan_deduction', 'other_deduction')
    def _compute_totals(self):
        for slip in self:
            # Gross
            slip.gross_salary = (
                slip.basic_salary +
                slip.hra_amount +
                slip.medical_allowance +
                slip.conveyance_allowance +
                slip.other_allowance +
                slip.overtime_amount
            )

            # Deductions
            slip.total_deductions = (
                slip.pf_employee +
                slip.tds_amount +
                slip.advance_deduction +
                slip.loan_deduction +
                slip.other_deduction
            )

            # Net
            slip.net_salary = slip.gross_salary - slip.total_deductions

    def compute_salary(self):
        """Compute salary components from employee master"""
        for slip in self:
            employee = slip.employee_id

            # Get attendance summary
            attendance_data = slip._get_attendance_summary()

            # Basic and Allowances
            slip.basic_salary = employee.basic_salary
            slip.hra_amount = employee.basic_salary * (employee.hra_percentage / 100)
            slip.medical_allowance = employee.medical_allowance or 0
            slip.conveyance_allowance = employee.conveyance_allowance or 0
            slip.other_allowance = employee.other_allowance or 0

            # Overtime
            overtime_data = slip._calculate_overtime()
            slip.overtime_hours = overtime_data['hours']
            slip.overtime_amount = overtime_data['amount']

            # Provident Fund
            if employee.pf_enrolled:
                slip.pf_employee = employee.basic_salary * (employee.pf_contribution_rate / 100)
                slip.pf_employer = slip.pf_employee  # Employer matches

            # TDS
            tds_data = slip._calculate_tds()
            slip.tds_amount = tds_data['monthly_tds']

            # Attendance
            slip.working_days = attendance_data['working_days']
            slip.present_days = attendance_data['present_days']
            slip.absent_days = attendance_data['absent_days']
            slip.leave_days = attendance_data['leave_days']

    def _get_attendance_summary(self):
        """Get attendance summary for the payslip period"""
        attendances = self.env['hr.attendance'].search([
            ('employee_id', '=', self.employee_id.id),
            ('check_in', '>=', self.date_from),
            ('check_in', '<=', self.date_to)
        ])

        # Calculate working days in period
        date_range = (self.date_to - self.date_from).days + 1
        working_days = sum(1 for d in range(date_range)
                         if (self.date_from + timedelta(days=d)).weekday() != 4)  # Friday off

        present_days = len(set(a.check_in.date() for a in attendances))

        leaves = self.env['hr.leave'].search([
            ('employee_id', '=', self.employee_id.id),
            ('date_from', '>=', self.date_from),
            ('date_to', '<=', self.date_to),
            ('state', '=', 'validate')
        ])
        leave_days = sum(leaves.mapped('number_of_days'))

        absent_days = working_days - present_days - leave_days

        return {
            'working_days': working_days,
            'present_days': present_days,
            'absent_days': max(0, absent_days),
            'leave_days': leave_days
        }

    def _calculate_overtime(self):
        """Calculate overtime for the period"""
        attendances = self.env['hr.attendance'].search([
            ('employee_id', '=', self.employee_id.id),
            ('check_in', '>=', self.date_from),
            ('check_in', '<=', self.date_to)
        ])

        total_overtime_hours = 0
        standard_hours = 8

        for attendance in attendances:
            worked_hours = attendance.worked_hours or 0
            if worked_hours > standard_hours:
                total_overtime_hours += (worked_hours - standard_hours)

        # Overtime rate = Basic / (26 days × 8 hours) × 2
        hourly_rate = self.employee_id.basic_salary / (26 * 8)
        overtime_rate = hourly_rate * 2
        overtime_amount = overtime_rate * total_overtime_hours

        return {
            'hours': total_overtime_hours,
            'rate': overtime_rate,
            'amount': overtime_amount
        }

    def _calculate_tds(self):
        """Calculate TDS based on projected annual income"""
        employee = self.employee_id

        # Project annual income
        monthly_gross = (
            employee.basic_salary +
            employee.basic_salary * (employee.hra_percentage / 100) +
            (employee.medical_allowance or 0) +
            (employee.conveyance_allowance or 0) +
            (employee.other_allowance or 0)
        )
        annual_gross = monthly_gross * 12
        annual_bonus = employee.basic_salary * 2  # 2 festival bonuses

        # Exemptions
        pf_exemption = employee.basic_salary * 0.08 * 12
        investment = employee.investment_declaration or 0

        taxable_income = annual_gross + annual_bonus - pf_exemption - investment

        # Determine threshold
        if employee.gender == 'female' or employee.birthday and self._get_age(employee) >= 65:
            threshold = 4_00_000
        else:
            threshold = 3_50_000

        # Calculate tax
        annual_tax = self._apply_tax_slabs(taxable_income, threshold)
        monthly_tds = annual_tax / 12

        return {
            'annual_taxable': taxable_income,
            'annual_tax': annual_tax,
            'monthly_tds': monthly_tds
        }

    def _apply_tax_slabs(self, taxable_income, threshold):
        """Apply Bangladesh income tax slabs"""
        if taxable_income <= threshold:
            return 0

        tax = 0
        remaining = taxable_income - threshold

        slabs = [
            (1_00_000, 0.05),   # Next 1 lakh at 5%
            (3_00_000, 0.10),   # Next 3 lakh at 10%
            (4_00_000, 0.15),   # Next 4 lakh at 15%
            (5_00_000, 0.20),   # Next 5 lakh at 20%
        ]

        for slab_amount, rate in slabs:
            if remaining <= 0:
                break
            taxable_in_slab = min(remaining, slab_amount)
            tax += taxable_in_slab * rate
            remaining -= slab_amount

        # Remaining at 25%
        if remaining > 0:
            tax += remaining * 0.25

        return tax


class HrProvidentFund(models.Model):
    _name = 'hr.provident.fund'
    _description = 'Provident Fund Account'
    _inherit = ['mail.thread']

    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True,
        ondelete='cascade'
    )
    pf_account_number = fields.Char(
        string='PF Account Number',
        required=True
    )
    enrollment_date = fields.Date(
        string='Enrollment Date',
        required=True
    )

    # Contribution Configuration
    employee_contribution_rate = fields.Float(
        string='Employee Rate %',
        default=8.0
    )
    employer_contribution_rate = fields.Float(
        string='Employer Rate %',
        default=8.0
    )

    # Balances
    opening_balance = fields.Monetary(
        string='Opening Balance',
        currency_field='currency_id'
    )
    employee_contribution = fields.Monetary(
        string='Employee Contribution (YTD)',
        compute='_compute_ytd_contribution',
        currency_field='currency_id'
    )
    employer_contribution = fields.Monetary(
        string='Employer Contribution (YTD)',
        compute='_compute_ytd_contribution',
        currency_field='currency_id'
    )
    interest_earned = fields.Monetary(
        string='Interest Earned',
        currency_field='currency_id'
    )
    current_balance = fields.Monetary(
        string='Current Balance',
        compute='_compute_current_balance',
        store=True,
        currency_field='currency_id'
    )

    # Transaction History
    transaction_ids = fields.One2many(
        'hr.pf.transaction',
        'pf_account_id',
        string='Transactions'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    def _compute_ytd_contribution(self):
        """Calculate year-to-date contributions"""
        for account in self:
            year_start = fields.Date.today().replace(month=7, day=1)  # Fiscal year starts July
            if fields.Date.today().month < 7:
                year_start = year_start.replace(year=year_start.year - 1)

            transactions = account.transaction_ids.filtered(
                lambda t: t.date >= year_start and t.transaction_type == 'contribution'
            )
            account.employee_contribution = sum(transactions.mapped('employee_amount'))
            account.employer_contribution = sum(transactions.mapped('employer_amount'))

    @api.depends('opening_balance', 'transaction_ids.total_amount')
    def _compute_current_balance(self):
        for account in self:
            total_transactions = sum(account.transaction_ids.mapped('total_amount'))
            account.current_balance = account.opening_balance + total_transactions


class HrPFTransaction(models.Model):
    _name = 'hr.pf.transaction'
    _description = 'PF Transaction'
    _order = 'date desc'

    pf_account_id = fields.Many2one(
        'hr.provident.fund',
        string='PF Account',
        required=True,
        ondelete='cascade'
    )
    date = fields.Date(
        string='Date',
        required=True,
        default=fields.Date.today
    )
    transaction_type = fields.Selection([
        ('contribution', 'Monthly Contribution'),
        ('interest', 'Interest Credit'),
        ('withdrawal', 'Withdrawal'),
        ('transfer_in', 'Transfer In'),
        ('transfer_out', 'Transfer Out')
    ], string='Type', required=True)

    employee_amount = fields.Monetary(
        string='Employee Amount',
        currency_field='currency_id'
    )
    employer_amount = fields.Monetary(
        string='Employer Amount',
        currency_field='currency_id'
    )
    total_amount = fields.Monetary(
        string='Total Amount',
        compute='_compute_total',
        store=True,
        currency_field='currency_id'
    )

    payslip_id = fields.Many2one(
        'hr.payslip',
        string='Payslip Reference'
    )
    remarks = fields.Text(
        string='Remarks'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    @api.depends('employee_amount', 'employer_amount', 'transaction_type')
    def _compute_total(self):
        for trans in self:
            if trans.transaction_type == 'withdrawal':
                trans.total_amount = -(trans.employee_amount + trans.employer_amount)
            else:
                trans.total_amount = trans.employee_amount + trans.employer_amount


class HrFestivalBonus(models.Model):
    _name = 'hr.festival.bonus'
    _description = 'Festival Bonus'
    _inherit = ['mail.thread']

    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        default='New'
    )
    festival = fields.Selection([
        ('eid_fitr', 'Eid-ul-Fitr'),
        ('eid_adha', 'Eid-ul-Adha'),
        ('durga_puja', 'Durga Puja'),
        ('christmas', 'Christmas'),
        ('other', 'Other')
    ], string='Festival', required=True)
    date = fields.Date(
        string='Bonus Date',
        required=True
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('paid', 'Paid')
    ], string='Status', default='draft', tracking=True)

    line_ids = fields.One2many(
        'hr.festival.bonus.line',
        'bonus_id',
        string='Bonus Lines'
    )

    total_amount = fields.Monetary(
        string='Total Amount',
        compute='_compute_total',
        store=True,
        currency_field='currency_id'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('hr.festival.bonus') or 'New'
        return super().create(vals)

    @api.depends('line_ids.bonus_amount')
    def _compute_total(self):
        for bonus in self:
            bonus.total_amount = sum(bonus.line_ids.mapped('bonus_amount'))

    def action_compute_bonus(self):
        """Compute bonus for all eligible employees"""
        self.ensure_one()
        self.line_ids.unlink()

        employees = self.env['hr.employee'].search([
            ('employment_type', '=', 'permanent'),
            ('active', '=', True)
        ])

        for employee in employees:
            if employee.service_years >= 1:
                bonus_amount = employee.basic_salary
            else:
                # Pro-rata for less than 1 year
                bonus_amount = employee.basic_salary * (employee.service_months / 12)

            self.env['hr.festival.bonus.line'].create({
                'bonus_id': self.id,
                'employee_id': employee.id,
                'basic_salary': employee.basic_salary,
                'service_months': employee.service_months,
                'bonus_amount': bonus_amount
            })

    def action_confirm(self):
        self.write({'state': 'confirmed'})

    def action_pay(self):
        self.write({'state': 'paid'})
        # Create journal entries
        self._create_journal_entries()


class HrFestivalBonusLine(models.Model):
    _name = 'hr.festival.bonus.line'
    _description = 'Festival Bonus Line'

    bonus_id = fields.Many2one(
        'hr.festival.bonus',
        string='Bonus',
        required=True,
        ondelete='cascade'
    )
    employee_id = fields.Many2one(
        'hr.employee',
        string='Employee',
        required=True
    )
    basic_salary = fields.Monetary(
        string='Basic Salary',
        currency_field='currency_id'
    )
    service_months = fields.Float(
        string='Service Months'
    )
    bonus_amount = fields.Monetary(
        string='Bonus Amount',
        currency_field='currency_id'
    )
    tds_amount = fields.Monetary(
        string='TDS',
        currency_field='currency_id'
    )
    net_amount = fields.Monetary(
        string='Net Amount',
        compute='_compute_net',
        currency_field='currency_id'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    @api.depends('bonus_amount', 'tds_amount')
    def _compute_net(self):
        for line in self:
            line.net_amount = line.bonus_amount - line.tds_amount
```

---

## 4. VIEWS AND USER INTERFACE

### 4.1 Employee Form Extension

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Employee Form Extension -->
    <record id="hr_employee_form_view_bd" model="ir.ui.view">
        <field name="name">hr.employee.form.bd</field>
        <field name="model">hr.employee</field>
        <field name="inherit_id" ref="hr.view_employee_form"/>
        <field name="arch" type="xml">
            <xpath expr="//sheet" position="inside">
                <notebook position="inside">
                    <page string="Bangladesh Info" name="bangladesh">
                        <group>
                            <group string="Identification">
                                <field name="nid_number"/>
                                <field name="tin_number"/>
                                <field name="birth_certificate_no"/>
                            </group>
                            <group string="Personal">
                                <field name="blood_group"/>
                                <field name="religion"/>
                                <field name="spouse_name"/>
                                <field name="children_count"/>
                            </group>
                        </group>
                        <group>
                            <group string="Bank Details">
                                <field name="bank_account_number"/>
                                <field name="bank_name"/>
                                <field name="bank_branch"/>
                                <field name="bank_routing_number"/>
                            </group>
                            <group string="Emergency Contact">
                                <field name="emergency_contact_name"/>
                                <field name="emergency_contact_phone"/>
                                <field name="emergency_contact_relation"/>
                            </group>
                        </group>
                    </page>
                    <page string="Employment" name="employment">
                        <group>
                            <group string="Employment Details">
                                <field name="employment_type"/>
                                <field name="date_of_joining"/>
                                <field name="probation_end_date"/>
                                <field name="confirmation_date"/>
                                <field name="grade"/>
                            </group>
                            <group string="Service Duration">
                                <field name="service_years"/>
                                <field name="service_months"/>
                            </group>
                        </group>
                    </page>
                    <page string="Salary" name="salary"
                          groups="hr.group_hr_manager">
                        <group>
                            <group string="Earnings">
                                <field name="basic_salary"/>
                                <field name="hra_percentage"/>
                                <field name="medical_allowance"/>
                                <field name="conveyance_allowance"/>
                                <field name="other_allowance"/>
                                <field name="gross_salary"/>
                            </group>
                            <group string="Provident Fund">
                                <field name="pf_enrolled"/>
                                <field name="pf_contribution_rate"
                                       attrs="{'invisible': [('pf_enrolled', '=', False)]}"/>
                                <field name="pf_account_number"
                                       attrs="{'invisible': [('pf_enrolled', '=', False)]}"/>
                            </group>
                        </group>
                        <group>
                            <group string="Tax">
                                <field name="is_tax_exempted"/>
                                <field name="investment_declaration"/>
                            </group>
                        </group>
                    </page>
                    <page string="Leave Balances" name="leaves">
                        <group>
                            <field name="casual_leave_balance"/>
                            <field name="sick_leave_balance"/>
                            <field name="annual_leave_balance"/>
                        </group>
                    </page>
                </notebook>
            </xpath>
        </field>
    </record>
</odoo>
```

---

## 5. BUSINESS LOGIC & ALGORITHMS

(Already included in Section 2 and Data Models)

---

## 6. REPORTS

### 6.1 Payslip Report

| Report Name | Employee Payslip |
|-------------|------------------|
| Format | PDF |
| Frequency | Monthly |

### 6.2 PF Statement

| Report Name | Provident Fund Statement |
|-------------|--------------------------|
| Format | PDF |
| Frequency | Annual |

### 6.3 Tax Certificate

| Report Name | Annual Tax Certificate |
|-------------|------------------------|
| Format | PDF |
| Frequency | Annual (June) |

---

## 7. INTEGRATION POINTS

### 7.1 Accounting Integration

| Transaction | Journal Entry |
|-------------|---------------|
| Salary Payment | Dr. Salary Expense, Cr. Bank |
| PF Contribution | Dr. Salary, Cr. PF Payable |
| TDS Deduction | Dr. Salary, Cr. TDS Payable |
| Festival Bonus | Dr. Bonus Expense, Cr. Bank |

---

## 8. SECURITY AND ACCESS CONTROL

### 8.1 Security Groups

| Group | Access |
|-------|--------|
| hr.group_hr_user | View employees, attendance |
| hr.group_hr_manager | Full HR access, payroll |
| account.group_account_manager | View payroll, PF reports |

---

## 9. TESTING REQUIREMENTS

### 9.1 Test Scenarios

| Test | Description | Expected |
|------|-------------|----------|
| Payroll calculation | Full salary computation | Accurate amounts |
| PF deduction | PF calculation | Correct 8% |
| TDS calculation | Tax slab application | Correct tax |
| Leave balance | Leave accrual | Accurate balance |
| Overtime | OT calculation | 2x rate |

---

## 10. PERFORMANCE CONSIDERATIONS

### 10.1 Optimization

| Area | Strategy |
|------|----------|
| Payroll batch | Process in batches of 20 |
| Leave calculation | Cache balances |
| Attendance | Index on employee_id, date |

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Phases

| Phase | Activities | Duration |
|-------|------------|----------|
| Phase 1 | Employee master setup | 2 weeks |
| Phase 2 | Leave management | 2 weeks |
| Phase 3 | Attendance | 2 weeks |
| Phase 4 | Payroll | 3 weeks |
| Phase 5 | PF, Tax | 2 weeks |

### 11.2 Master Data

- Employee records migration
- Leave types configuration
- Salary structures
- Tax slabs setup

---

## 12. APPENDICES

### 12.1 Bangladesh Leave Entitlements Summary

| Leave Type | Days | Carry Forward | Encashment |
|------------|------|---------------|------------|
| Casual | 10 | No | No |
| Sick | 14 | No | No |
| Annual | 1/18 days | 50% | Yes |
| Maternity | 16 weeks | N/A | N/A |

### 12.2 Tax Slabs 2025-26

| Income (BDT) | Rate |
|--------------|------|
| Up to 3.5L | 0% |
| 3.5L - 4.5L | 5% |
| 4.5L - 7.5L | 10% |
| 7.5L - 11.5L | 15% |
| 11.5L - 16.5L | 20% |
| Above 16.5L | 25% |

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
