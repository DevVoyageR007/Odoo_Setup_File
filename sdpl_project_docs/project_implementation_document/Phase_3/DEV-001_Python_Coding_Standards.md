# PYTHON CODING STANDARDS DOCUMENT
## Smart Distribution ERP Implementation
### DEV-001 | Phase 3: Development Standards & Database

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEV-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Enterprise Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

**Document Approval**
| Role | Name | Signature | Date |
|------|------|-----------|------|
| Team Lead | | | |
| Developer 1 (Backend) | | | |
| Developer 2 (Frontend) | | | |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [PEP 8 Compliance Standards](#2-pep-8-compliance-standards)
3. [Odoo-Specific Coding Standards](#3-odoo-specific-coding-standards)
4. [Code Quality Standards](#4-code-quality-standards)
5. [ORM Best Practices](#5-orm-best-practices)
6. [Error Handling Standards](#6-error-handling-standards)
7. [Logging Standards](#7-logging-standards)
8. [Testing Standards](#8-testing-standards)
9. [Documentation Standards](#9-documentation-standards)
10. [Security Coding Standards](#10-security-coding-standards)
11. [Performance Standards](#11-performance-standards)
12. [Appendices](#12-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document establishes the definitive Python coding standards for the Smart Distribution ERP Implementation project. All Python code developed for Odoo 19 Community Edition modules MUST adhere to these standards to ensure code quality, maintainability, security, and performance.

### 1.2 Scope

These standards apply to:
- All custom Odoo module development (Python 3.11+)
- Backend business logic and models
- API controllers and endpoints
- Data migration scripts
- Automated tests
- Configuration and setup scripts

### 1.3 Compliance Requirements

| Standard | Source | Enforcement |
|----------|--------|-------------|
| PEP 8 | Python.org | Mandatory |
| OCA Guidelines | Odoo Community Association | Mandatory |
| Google Docstring Style | Google | Mandatory |
| Project-Specific Standards | This Document | Mandatory |

### 1.4 Quality Gates

All Python code MUST pass the following quality gates before merge:
- Pylint score ≥ 8.0/10
- Code coverage ≥ 90%
- Zero critical security vulnerabilities (Bandit)
- Cyclomatic complexity ≤ 10 per function
- Maximum 100 lines per function

---

## 2. PEP 8 COMPLIANCE STANDARDS

### 2.1 Code Layout and Formatting

#### 2.1.1 Indentation

**MANDATORY:** Use 4 spaces per indentation level. NO TABS.

```python
# CORRECT
class LCManagement(models.Model):
    _name = 'lc.management'
    
    def action_submit(self):
        for record in self:
            if record.state == 'draft':
                record.write({'state': 'submitted'})

# INCORRECT - Using tabs
class LCManagement(models.Model):
	_name = 'lc.management'
	
	def action_submit(self):
		for record in self:
			if record.state == 'draft':
				record.write({'state': 'submitted'})
```

#### 2.1.2 Line Length

**MANDATORY:** Maximum 100 characters per line.

```python
# CORRECT - Line broken appropriately
lc_value_bdt = lc_value * exchange_rate * \
               (1 + tolerance_percentage / 100)

# CORRECT - Using parentheses for implicit line continuation
lc_value_bdt = (
    lc_value * 
    exchange_rate * 
    (1 + tolerance_percentage / 100)
)

# INCORRECT - Exceeds 100 characters
lc_value_bdt = lc_value * exchange_rate * (1 + tolerance_percentage / 100) + bank_charges + insurance_cost + freight_cost
```

#### 2.1.3 Blank Lines

**STANDARD:**
- 2 blank lines between top-level definitions (classes, functions)
- 1 blank line between method definitions within a class
- Use blank lines sparingly within functions to indicate logical sections

```python
# CORRECT
class LCManagement(models.Model):
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    
    name = fields.Char(string='LC Number')
    
    def action_submit(self):
        self.ensure_one()
        
        if self.state != 'draft':
            raise UserError(_('Only draft LCs can be submitted.'))
        
        self.write({'state': 'submitted'})
    
    def action_approve(self):
        self.ensure_one()
        self.write({'state': 'approved'})


class LCAmendment(models.Model):
    _name = 'lc.amendment'
    
    lc_id = fields.Many2one('lc.management', string='LC')
```

### 2.2 Imports

#### 2.2.1 Import Ordering

**MANDATORY:** Group imports in the following order with blank lines between groups:
1. Standard library imports
2. Third-party library imports
3. Odoo framework imports
4. Local application imports

```python
# CORRECT - Proper import ordering
# Standard library
import logging
import re
from datetime import datetime, timedelta
from decimal import Decimal

# Third-party
import requests

# Odoo framework
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError
from odoo.tools import float_compare, float_is_zero

# Local application
from . import constants
from .utils import calculate_exchange_rate

_logger = logging.getLogger(__name__)
```

#### 2.2.2 Import Styles

**PREFER** absolute imports over relative imports for clarity:

```python
# PREFERRED
from odoo.addons.sd_lc_management.models import constants

# ACCEPTABLE for same-package imports
from . import constants
from ..utils import helpers
```

**AVOID** wildcard imports:

```python
# INCORRECT
from odoo import *

# CORRECT
from odoo import api, fields, models, _
```

### 2.3 Naming Conventions

#### 2.3.1 General Naming Rules

| Type | Convention | Example |
|------|------------|---------|
| Class | PascalCase | `LCManagement`, `LandingCostCalculator` |
| Function/Method | snake_case | `calculate_landed_cost`, `action_submit` |
| Variable | snake_case | `lc_number`, `exchange_rate` |
| Constant | UPPER_SNAKE_CASE | `MAX_LC_AMOUNT`, `DEFAULT_EXCHANGE_RATE` |
| Private | Leading underscore | `_validate_amount`, `_internal_method` |
| Module | lowercase | `lc_management.py`, `landing_cost.py` |
| Package | lowercase | `sd_lc_management`, `sd_landing_cost` |

#### 2.3.2 Odoo-Specific Naming

**Model Names:** Use dot-notation with module prefix
```python
# CORRECT
_name = 'lc.management'  # Module: sd_lc_management
_name = 'landing.cost'   # Module: sd_landing_cost
_name = 'sd.credit.approval'  # Explicit prefix
```

**Field Names:** Descriptive and lowercase
```python
# CORRECT
lc_number = fields.Char(string='LC Number')
exchange_rate_opening = fields.Float(string='Exchange Rate (Opening)')
bank_id = fields.Many2one('res.bank', string='Issuing Bank')

# INCORRECT
LCNumber = fields.Char(string='LC Number')  # Wrong case
ex_rate = fields.Float(string='Exchange Rate')  # Abbreviated
```

**Method Names:** Action methods prefixed with `action_`, compute methods with `_compute_`
```python
# CORRECT
def action_submit(self):          # User-triggered action
def action_approve(self):         # User-triggered action
def _compute_lc_value_bdt(self):  # Compute method
def _onchange_bank_id(self):      # Onchange handler
def _check_expiry_date(self):     # Constraint check
```

---

## 3. ODOO-SPECIFIC CODING STANDARDS

### 3.1 Model Definition Standards

#### 3.1.1 Model Structure

Every model MUST follow this structure:

```python
class LCManagement(models.Model):
    """Letter of Credit Management Model.
    
    This model handles the complete lifecycle of Letters of Credit
    from creation through closure, including amendments and cost tracking.
    
    Attributes:
        name (Char): Unique LC number
        lc_value (Monetary): LC amount in foreign currency
        state (Selection): Current status in LC workflow
    
    Constraints:
        - LC value must be positive
        - Expiry date must be after opening date
        - LC number must be unique per company
    """
    
    # ====================
    # Model Metadata
    # ====================
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    # ====================
    # CONSTANTS
    # ====================
    STATE_DRAFT = 'draft'
    STATE_SUBMITTED = 'submitted'
    STATE_OPENED = 'opened'
    
    # ====================
    # FIELDS
    # ====================
    # Basic Information
    name = fields.Char(
        string='LC Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
        tracking=True,
        index=True,
    )
    
    state = fields.Selection([
        (STATE_DRAFT, 'Draft'),
        (STATE_SUBMITTED, 'Submitted'),
        (STATE_OPENED, 'Opened'),
    ], string='Status', default=STATE_DRAFT, tracking=True)
    
    # Financial Information
    lc_value = fields.Monetary(
        string='LC Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.ref('base.USD').id,
    )
    
    # Relational Fields
    partner_id = fields.Many2one(
        'res.partner',
        string='Beneficiary',
        required=True,
        domain=[('supplier_rank', '>', 0)],
        tracking=True,
    )
    
    # Computed Fields
    lc_value_bdt = fields.Monetary(
        string='LC Amount (BDT)',
        currency_field='company_currency_id',
        compute='_compute_lc_value_bdt',
        store=True,
    )
    
    # ====================
    # COMPUTE METHODS
    # ====================
    @api.depends('lc_value', 'exchange_rate_opening')
    def _compute_lc_value_bdt(self):
        """Compute LC value in BDT based on opening exchange rate."""
        for record in self:
            if record.lc_value and record.exchange_rate_opening:
                record.lc_value_bdt = record.lc_value * record.exchange_rate_opening
            else:
                record.lc_value_bdt = 0.0
    
    # ====================
    # CONSTRAINTS
    # ====================
    @api.constrains('lc_value')
    def _check_lc_value_positive(self):
        """Ensure LC value is positive."""
        for record in self:
            if record.lc_value <= 0:
                raise ValidationError(_('LC Amount must be positive.'))
    
    # ====================
    # ACTION METHODS
    # ====================
    def action_submit_to_bank(self):
        """Submit LC application to issuing bank.
        
        Raises:
            UserError: If LC is not in draft state.
        
        Returns:
            bool: True on success.
        """
        self.ensure_one()
        
        if self.state != self.STATE_DRAFT:
            raise UserError(_('Only draft LCs can be submitted to bank.'))
        
        self.write({
            'state': self.STATE_SUBMITTED,
            'opening_date': fields.Date.today(),
        })
        self.message_post(body=_('LC submitted to %s.') % self.issuing_bank_id.name)
        
        return True
```

#### 3.1.2 Field Definition Standards

**ALWAYS** specify the `string` parameter for user-facing fields:

```python
# CORRECT
lc_number = fields.Char(string='LC Number', required=True)

# INCORRECT
lc_number = fields.Char(required=True)  # Missing string
```

**USE** appropriate field types:

```python
# CORRECT - Using Monetary for currency amounts
lc_value = fields.Monetary(
    string='LC Amount',
    currency_field='currency_id',
)

# INCORRECT - Using Float for currency
lc_value = fields.Float(string='LC Amount')  # Loses currency context

# CORRECT - Using Date for dates
expiry_date = fields.Date(string='Expiry Date')

# CORRECT - Using Datetime for timestamps
submitted_at = fields.Datetime(string='Submitted At')
```

**USE** tracking for audit-critical fields:

```python
# Fields that MUST have tracking=True
- Financial amounts (lc_value, bank_charges)
- Status fields (state)
- Date fields (expiry_date, shipment_date)
- Partner references (partner_id, bank_id)
```

### 3.2 Method Standards

#### 3.2.1 Method Length

**LIMIT:** Maximum 50 lines per method. If longer, refactor into smaller methods.

```python
# CORRECT - Refactored
def process_landed_cost(self):
    """Process landed cost calculation and posting."""
    self.ensure_one()
    
    self._validate_for_processing()
    self._calculate_duties()
    self._allocate_costs()
    self._create_journal_entries()
    self._update_product_costs()
    
    self.write({'state': 'posted'})
    return True

def _validate_for_processing(self):
    """Validate landed cost is ready for processing."""
    if self.state != 'draft':
        raise UserError(_('Only draft landed costs can be processed.'))
    if not self.hs_code_id:
        raise UserError(_('HS Code is required.'))

def _calculate_duties(self):
    """Calculate all duty components."""
    self.customs_duty = self.cif_value * self.hs_code_id.cd_rate / 100
    # ... more calculations
```

#### 3.2.2 Method Parameters

**LIMIT:** Maximum 7 parameters per method. Use dictionaries or data classes for complex parameter sets.

```python
# INCORRECT - Too many parameters
def create_lc(self, partner_id, bank_id, lc_value, currency_id, 
              expiry_date, shipment_date, incoterm, port_of_loading,
              port_of_discharge, insurance_amount):
    pass

# CORRECT - Using dictionary for optional parameters
def create_lc(self, partner_id, bank_id, lc_value, currency_id, **kwargs):
    """Create new LC with required and optional parameters.
    
    Args:
        partner_id (int): Beneficiary partner ID
        bank_id (int): Issuing bank ID
        lc_value (float): LC amount
        currency_id (int): Currency ID
        **kwargs: Optional parameters (expiry_date, shipment_date, etc.)
    """
    values = {
        'partner_id': partner_id,
        'bank_id': bank_id,
        'lc_value': lc_value,
        'currency_id': currency_id,
        'expiry_date': kwargs.get('expiry_date'),
        'shipment_date': kwargs.get('shipment_date'),
    }
    return self.create(values)
```

#### 3.2.3 Return Statements

**BE CONSISTENT:** Return consistent types from methods.

```python
# CORRECT - Always returns RecordSet
def get_open_lcs(self):
    """Get all open LCs."""
    return self.search([('state', '=', 'opened')])

# CORRECT - Always returns bool for actions
def action_submit(self):
    """Submit LC."""
    # ... logic
    return True

# INCORRECT - Inconsistent return types
def get_lc_value(self):
    if self.state == 'draft':
        return 0  # Returns int
    return self.lc_value  # Returns float
```

---

## 4. CODE QUALITY STANDARDS

### 4.1 SOLID Principles

#### 4.1.1 Single Responsibility Principle

Each class and method should have only one reason to change.

```python
# CORRECT - Separated concerns
class LCManagement(models.Model):
    """Handles LC lifecycle."""
    
    def action_calculate_costs(self):
        """Delegate cost calculation to specialized service."""
        return self.env['lc.cost.calculator'].calculate(self)


class LCCostCalculator(models.AbstractModel):
    """Handles LC cost calculations only."""
    _name = 'lc.cost.calculator'
    
    def calculate(self, lc):
        """Calculate all LC-related costs."""
        opening_cost = self._calculate_opening_cost(lc)
        amendment_cost = self._calculate_amendment_cost(lc)
        return opening_cost + amendment_cost
```

#### 4.1.2 Open/Closed Principle

Open for extension, closed for modification.

```python
# CORRECT - Extensible design
class LandingCostCalculator(models.AbstractModel):
    _name = 'landing.cost.calculator'
    
    def calculate(self, landing_cost):
        """Template method for landed cost calculation."""
        self._calculate_cif(landing_cost)
        self._calculate_duties(landing_cost)
        self._calculate_additional_costs(landing_cost)
        return landing_cost
    
    def _calculate_duties(self, landing_cost):
        """Override in specific country implementations."""
        raise NotImplementedError()


class BangladeshLandingCostCalculator(models.Model):
    _name = 'bd.landing.cost.calculator'
    _inherit = 'landing.cost.calculator'
    
    def _calculate_duties(self, landing_cost):
        """Bangladesh-specific duty calculation."""
        # CD, RD, SD, VAT, AIT, ATV calculation
        pass
```

### 4.2 DRY Principle (Don't Repeat Yourself)

**EXTRACT** common logic into reusable methods or utilities.

```python
# INCORRECT - Duplicated validation
class LCManagement(models.Model):
    def action_submit(self):
        if not self.partner_id:
            raise UserError(_('Beneficiary is required.'))
        # ...
    
    def action_approve(self):
        if not self.partner_id:
            raise UserError(_('Beneficiary is required.'))
        # ...

# CORRECT - Extracted validation
def _validate_required_fields(self):
    """Validate all required fields are populated."""
    required_fields = {
        'partner_id': _('Beneficiary'),
        'issuing_bank_id': _('Issuing Bank'),
        'lc_value': _('LC Amount'),
    }
    for field, label in required_fields.items():
        if not self[field]:
            raise UserError(_('%s is required.') % label)

def action_submit(self):
    self._validate_required_fields()
    # ...

def action_approve(self):
    self._validate_required_fields()
    # ...
```

### 4.3 Cyclomatic Complexity

**LIMIT:** Maximum cyclomatic complexity of 10 per function.

```python
# INCORRECT - High complexity (cyclomatic = 12)
def process_lc(self):
    if self.state == 'draft':
        if self.lc_value > 0:
            if self.partner_id:
                if self.expiry_date > fields.Date.today():
                    if self.currency_id:
                        # ... deep nesting
                        pass

# CORRECT - Refactored with early returns
def process_lc(self):
    if self.state != 'draft':
        raise UserError(_('LC must be in draft state.'))
    if self.lc_value <= 0:
        raise UserError(_('LC value must be positive.'))
    if not self.partner_id:
        raise UserError(_('Beneficiary is required.'))
    if self.expiry_date <= fields.Date.today():
        raise UserError(_('Expiry date must be in the future.'))
    
    # Main logic here
```

---

## 5. ORM BEST PRACTICES

### 5.1 Query Optimization

#### 5.1.1 Avoid N+1 Queries

**ALWAYS** use prefetching or `read_group` to avoid N+1 query problems.

```python
# INCORRECT - N+1 Query Problem
for lc in self.env['lc.management'].search([]):
    for cost in lc.cost_line_ids:  # Query for each LC!
        print(cost.amount)

# CORRECT - Prefetching
lcs = self.env['lc.management'].search([])
lcs.mapped('cost_line_ids')  # Single query for all lines
for lc in lcs:
    for cost in lc.cost_line_ids:  # No additional queries
        print(cost.amount)

# CORRECT - Using read_group for aggregates
costs = self.env['lc.cost.line'].read_group(
    [('lc_id', 'in', lc_ids)],
    ['lc_id', 'amount:sum'],
    ['lc_id']
)
```

#### 5.1.2 Efficient Search

**USE** appropriate operators and limit results.

```python
# CORRECT - Efficient search
domain = [
    ('state', '=', 'opened'),
    ('expiry_date', '<', expiry_threshold),
    ('company_id', '=', self.env.company.id),
]
expiring_lcs = self.env['lc.management'].search(domain, limit=100)

# CORRECT - Using exists for existence check
if self.env['lc.management'].search_count(domain, limit=1) > 0:
    # At least one record exists
    pass
```

#### 5.1.3 Batch Operations

**USE** batch operations for large datasets.

```python
# INCORRECT - Creating one by one
for data in import_data:
    self.env['lc.management'].create(data)

# CORRECT - Batch create
self.env['lc.management'].create(import_data)

# CORRECT - Batch write
records.write({'state': 'processed'})

# CORRECT - Using flush at appropriate times
for i, data in enumerate(large_dataset):
    self.env['lc.management'].create(data)
    if i % 1000 == 0:
        self.env.cr.commit()  # Commit in batches
```

### 5.2 Transaction Management

**UNDERSTAND** when to commit and when to rollback.

```python
# CORRECT - Automatic transaction handling
@api.model
def import_lcs(self, data):
    """Import LCs with automatic rollback on error."""
    try:
        for record_data in data:
            self.create(record_data)
        # Automatic commit if no exception
    except Exception as e:
        _logger.error('Import failed: %s', e)
        # Automatic rollback
        raise

# CORRECT - Explicit commit for long-running operations
def process_bulk_update(self, records):
    """Process records with periodic commits."""
    for i, record in enumerate(records):
        record.process()
        if i % 100 == 0:
            self.env.cr.commit()
```

### 5.3 Record Rules and Access Rights

**ALWAYS** define proper access control:

```python
# security/ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_lc_user,lc.user,model_lc_management,group_lc_user,1,0,0,0
access_lc_manager,lc.manager,model_lc_management,group_lc_manager,1,1,1,1
access_lc_officer,lc.officer,model_lc_management,group_lc_officer,1,1,1,0

# security/lc_security.xml
<record id="rule_lc_company" model="ir.rule">
    <field name="name">LC: Multi-company rule</field>
    <field name="model_id" ref="model_lc_management"/>
    <field name="domain_force">[('company_id', 'in', company_ids)]</field>
</record>
```

---

## 6. ERROR HANDLING STANDARDS

### 6.1 Exception Types

**USE** appropriate exception types:

```python
from odoo.exceptions import (
    ValidationError,  # For constraint violations
    UserError,        # For user-facing errors
    AccessError,      # For permission issues
    RedirectWarning,  # For errors with redirect option
)

# ValidationError for data constraints
@api.constrains('expiry_date')
def _check_expiry_date(self):
    if self.expiry_date < self.opening_date:
        raise ValidationError(_('Expiry date must be after opening date.'))

# UserError for business logic errors
def action_submit(self):
    if self.state != 'draft':
        raise UserError(_('Only draft LCs can be submitted.'))

# AccessError for security violations
def action_delete(self):
    if not self.env.user.has_group('sd_lc_management.group_lc_manager'):
        raise AccessError(_('Only LC Managers can delete LCs.'))
```

### 6.2 Try-Except Blocks

**BE SPECIFIC** with exception handling:

```python
# INCORRECT - Catching all exceptions
except Exception as e:
    _logger.error(e)

# CORRECT - Specific exception handling
try:
    response = requests.get(api_url, timeout=30)
    response.raise_for_status()
    data = response.json()
except requests.exceptions.Timeout:
    _logger.error('API request timed out')
    raise UserError(_('Connection to bank API timed out. Please try again.'))
except requests.exceptions.RequestException as e:
    _logger.error('API request failed: %s', e)
    raise UserError(_('Failed to connect to bank API.'))
except ValueError as e:
    _logger.error('Invalid JSON response: %s', e)
    raise UserError(_('Invalid response from bank API.'))
```

### 6.3 Error Messages

**WRITE** clear, actionable error messages:

```python
# INCORRECT
raise UserError(_('Error occurred'))

# CORRECT
raise UserError(_(
    'Cannot submit LC %(lc_number)s because it is in %(state)s state. '
    'Only draft LCs can be submitted.'
) % {
    'lc_number': self.name,
    'state': self.state,
})
```

---

## 7. LOGGING STANDARDS

### 7.1 Logger Configuration

**ALWAYS** use module-level loggers:

```python
import logging

_logger = logging.getLogger(__name__)
```

### 7.2 Log Levels

**USE** appropriate log levels:

```python
# DEBUG: Detailed information for debugging
def _calculate_complex_formula(self):
    _logger.debug('Starting calculation with params: %s', params)
    # ... calculation
    _logger.debug('Calculation complete: result=%s', result)

# INFO: General operational information
def action_submit(self):
    _logger.info('Submitting LC %s to bank %s', self.name, self.bank_id.name)
    # ... submission logic
    _logger.info('LC %s submitted successfully', self.name)

# WARNING: Potential issues that don't prevent operation
def check_expiry(self):
    days_to_expiry = (self.expiry_date - fields.Date.today()).days
    if days_to_expiry < 7:
        _logger.warning('LC %s expires in %d days', self.name, days_to_expiry)

# ERROR: Errors that prevent operation
def sync_exchange_rates(self):
    try:
        response = requests.get(api_url)
    except Exception as e:
        _logger.error('Failed to sync exchange rates: %s', e, exc_info=True)
        raise
```

### 7.3 Log Message Format

**STRUCTURE** log messages consistently:

```python
# Include context in log messages
_logger.info('[LC-%s] Processing payment of %s %s', 
             self.name, self.currency_id.name, self.lc_value)

# Use exc_info for exceptions
try:
    risky_operation()
except Exception as e:
    _logger.error('Operation failed: %s', e, exc_info=True)
```

---

## 8. TESTING STANDARDS

### 8.1 Test Structure

**ORGANIZE** tests following this structure:

```python
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestLCManagement(TransactionCase):
    """Test cases for LC Management module."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test data once for all test methods."""
        super(TestLCManagement, cls).setUpClass()
        
        cls.LC = cls.env['lc.management']
        cls.partner = cls.env.ref('base.res_partner_1')
        cls.bank = cls.env['res.bank'].create({
            'name': 'Test Bank',
        })
        cls.currency_usd = cls.env.ref('base.USD')
    
    def setUp(self):
        """Set up before each test method."""
        super(TestLCManagement, self).setUp()
        self.test_lc = self.LC.create({
            'partner_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'lc_value': 50000.0,
            'currency_id': self.currency_usd.id,
            'expiry_date': '2026-12-31',
        })
    
    # ====================
    # CREATION TESTS
    # ====================
    def test_lc_creation_basic(self):
        """Test basic LC creation."""
        self.assertEqual(self.test_lc.state, 'draft')
        self.assertTrue(self.test_lc.name.startswith('LC'))
        self.assertEqual(self.test_lc.lc_value, 50000.0)
    
    def test_lc_creation_negative_amount(self):
        """Test LC creation with negative amount fails."""
        with self.assertRaises(ValidationError):
            self.LC.create({
                'partner_id': self.partner.id,
                'issuing_bank_id': self.bank.id,
                'lc_value': -1000.0,
                'currency_id': self.currency_usd.id,
            })
    
    # ====================
    # WORKFLOW TESTS
    # ====================
    def test_lc_submit_from_draft(self):
        """Test LC can be submitted from draft state."""
        self.test_lc.action_submit_to_bank()
        self.assertEqual(self.test_lc.state, 'submitted')
    
    def test_lc_submit_from_wrong_state(self):
        """Test LC cannot be submitted from non-draft state."""
        self.test_lc.write({'state': 'submitted'})
        with self.assertRaises(UserError):
            self.test_lc.action_submit_to_bank()
    
    # ====================
    # COMPUTATION TESTS
    # ====================
    def test_lc_value_bdt_computation(self):
        """Test BDT value computation."""
        self.test_lc.write({'exchange_rate_opening': 110.5})
        self.assertEqual(self.test_lc.lc_value_bdt, 50000.0 * 110.5)
```

### 8.2 Test Naming Conventions

**FORMAT:** `test_<method>_<scenario>_<expected_result>`

```python
def test_action_submit_valid_state_changes_to_submitted(self):
    pass

def test_action_submit_invalid_state_raises_error(self):
    pass

def test_compute_total_includes_all_cost_components(self):
    pass
```

### 8.3 Test Coverage Requirements

**MANDATORY:** Minimum 90% code coverage

| Component | Coverage Target |
|-----------|----------------|
| Models | 95% |
| Business Logic | 95% |
| API Controllers | 90% |
| Utilities | 85% |

---

## 9. DOCUMENTATION STANDARDS

### 9.1 Module Docstrings

Every module MUST have a module-level docstring:

```python
"""LC Management Module for Smart Distribution ERP.

This module provides comprehensive Letter of Credit management
capabilities including LC creation, amendment, document tracking,
and cost calculation.

Features:
    - LC lifecycle management (Draft → Submitted → Opened → Closed)
    - Multi-currency support with exchange rate tracking
    - Amendment tracking and approval workflow
    - Automated bank charge calculation
    - Document checklist management
    - Integration with Purchase and Accounting modules

Technical Details:
    - Models: lc.management, lc.amendment, lc.document
    - Dependencies: purchase, account, stock
    - Menu: Operations > LC Management

Author: Unisoft Solutions
Version: 1.0.0
"""
```

### 9.2 Class Docstrings

**USE** Google-style docstrings for classes:

```python
class LCManagement(models.Model):
    """Letter of Credit Management Model.
    
    Manages the complete lifecycle of Letters of Credit from creation
    through closure. Supports multiple LC types (Sight, Usance, Deferred)
    and provides comprehensive cost tracking.
    
    Attributes:
        name (Char): Unique LC number auto-generated on create
        lc_value (Monetary): LC amount in foreign currency
        lc_value_bdt (Monetary): Computed LC amount in BDT
        state (Selection): Current status in LC workflow
        
    Example:
        >>> lc = env['lc.management'].create({
        ...     'partner_id': partner_id,
        ...     'lc_value': 50000.0,
        ...     'currency_id': currency_usd.id,
        ... })
        >>> lc.action_submit_to_bank()
    """
```

### 9.3 Method Docstrings

**USE** Google-style docstrings for methods:

```python
def calculate_landed_cost(self, cif_value, hs_code_id, exchange_rate):
    """Calculate total landed cost with all duty components.
    
    Calculates landed cost following Bangladesh customs regulations:
    - Customs Duty (CD) on CIF value
    - Regulatory Duty (RD) on CIF + CD
    - Supplementary Duty (SD) on CIF + CD + RD
    - VAT at 15% on CIF + CD + RD + SD
    - Advance Income Tax (AIT)
    - Advance Trade VAT (ATV)
    
    Args:
        cif_value (float): Cost, Insurance, and Freight value
        hs_code_id (Model): HS Code record with duty rates
        exchange_rate (float): Exchange rate for currency conversion
        
    Returns:
        dict: Breakdown of all cost components
        {
            'cif_value_bdt': float,
            'customs_duty': float,
            'regulatory_duty': float,
            'supplementary_duty': float,
            'vat': float,
            'ait': float,
            'atv': float,
            'total_landed_cost': float,
        }
        
    Raises:
        ValidationError: If cif_value is negative or hs_code_id is missing
        
    Example:
        >>> costs = self.calculate_landed_cost(
        ...     cif_value=10000.0,
        ...     hs_code_id=hs_record,
        ...     exchange_rate=110.5
        ... )
        >>> print(costs['total_landed_cost'])
    """
```

---

## 10. SECURITY CODING STANDARDS

### 10.1 SQL Injection Prevention

**NEVER** use string formatting for SQL queries. **ALWAYS** use parameterized queries.

```python
# INCORRECT - SQL Injection vulnerability
query = "SELECT * FROM lc_management WHERE name = '%s'" % user_input
self.env.cr.execute(query)

# CORRECT - Parameterized query
self.env.cr.execute(
    "SELECT * FROM lc_management WHERE name = %s",
    (user_input,)
)

# CORRECT - Using ORM (preferred)
lc = self.env['lc.management'].search([('name', '=', user_input)])
```

### 10.2 XSS Prevention

**ALWAYS** escape user input in views:

```xml
<!-- CORRECT - Escaped by default in QWeb -->
<span t-esc="record.description"/>

<!-- INCORRECT - Raw HTML output -->
<span t-raw="record.description"/>
```

### 10.3 Access Control

**ALWAYS** check permissions before sensitive operations:

```python
def action_delete(self):
    """Delete LC with permission check."""
    if not self.env.user.has_group('sd_lc_management.group_lc_manager'):
        raise AccessError(_('Only LC Managers can delete LCs.'))
    return super(LCManagement, self).unlink()
```

### 10.4 Secrets Management

**NEVER** hardcode credentials or secrets:

```python
# INCORRECT
api_key = 'sk_live_abcdef123456'

# CORRECT - Use configuration parameter
api_key = self.env['ir.config_parameter'].get_param('sd_lc_management.bank_api_key')
```

---

## 11. PERFORMANCE STANDARDS

### 11.1 Database Query Limits

**SET** appropriate limits for searches:

```python
# CORRECT - Limited search
records = self.env['lc.management'].search(domain, limit=1000)

# CORRECT - Check existence efficiently
if self.env['lc.management'].search_count(domain, limit=1) > 0:
    pass
```

### 11.2 Batch Processing

**PROCESS** large datasets in batches:

```python
def process_large_dataset(self, records):
    """Process records in batches to avoid memory issues."""
    batch_size = 1000
    for i in range(0, len(records), batch_size):
        batch = records[i:i + batch_size]
        batch.process()
        if i % 5000 == 0:
            self.env.cr.commit()
```

### 11.3 Caching

**USE** appropriate caching strategies:

```python
# Use ORM cache for computed fields
@api.depends('cost_line_ids.amount')
def _compute_total_cost(self):
    for record in self:
        record.total_cost = sum(record.cost_line_ids.mapped('amount'))

# Use env.cache for expensive operations
def get_cached_exchange_rate(self, currency_id, date):
    cache_key = (currency_id, date)
    if cache_key not in self.env.cache:
        rate = self._fetch_exchange_rate(currency_id, date)
        self.env.cache[cache_key] = rate
    return self.env.cache[cache_key]
```

---

## 12. APPENDICES

### Appendix A: Pylint Configuration

Refer to FND-008 for complete `.pylintrc` configuration.

### Appendix B: Common Patterns

#### Pattern 1: State Machine

```python
STATE_DRAFT = 'draft'
STATE_SUBMITTED = 'submitted'
STATE_OPENED = 'opened'

state = fields.Selection([
    (STATE_DRAFT, 'Draft'),
    (STATE_SUBMITTED, 'Submitted'),
    (STATE_OPENED, 'Opened'),
], default=STATE_DRAFT)

def _can_transition(self, from_state, to_state):
    """Validate state transition."""
    transitions = {
        STATE_DRAFT: [STATE_SUBMITTED],
        STATE_SUBMITTED: [STATE_OPENED],
    }
    return to_state in transitions.get(from_state, [])
```

#### Pattern 2: Mixin for Common Functionality

```python
class MailThreadMixin(models.AbstractModel):
    _name = 'lc.mail.thread.mixin'
    
    def message_post_notification(self, message):
        """Post message and send notifications."""
        self.message_post(body=message)
        self.activity_schedule(
            'mail.mail_activity_data_todo',
            user_id=self.env.user.id,
            note=message,
        )
```

### Appendix C: Code Review Checklist

Before submitting code:
- [ ] Follows PEP 8 (line length, naming, imports)
- [ ] Uses Odoo ORM best practices (no N+1 queries)
- [ ] Has proper error handling
- [ ] Includes docstrings
- [ ] Has unit tests (90%+ coverage)
- [ ] Passes Pylint checks
- [ ] No security vulnerabilities
- [ ] Performance optimized

---

**End of Document - DEV-001 Python Coding Standards**
