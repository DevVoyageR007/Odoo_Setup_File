# Smart Distribution Core (sd_core)

## Overview

The **sd_core** module is the foundation module for the Smart Distribution ERP system. It provides reusable components, utilities, and base classes that are used by all other Smart Distribution custom modules.

## Version

- **Version:** 19.0.1.0.0
- **Odoo Version:** 19.0
- **License:** LGPL-3

## Installation

### Prerequisites

- Odoo 19.0
- Python 3.10+

### Install

1. Copy the `sd_core` module to your `custom_addons` directory
2. Update the addons path in your Odoo configuration
3. Restart Odoo
4. Go to **Apps** → **Update Apps List**
5. Search for "Smart Distribution Core"
6. Click **Install**

## Features

### 1. Base Model Mixins

#### AuditMixin

Adds comprehensive audit tracking to models.

```python
class MyModel(models.Model):
    _name = 'my.model'
    _inherit = ['sd.audit.mixin']
```

**Fields:**
- `created_by_id` - User who created the record
- `created_date` - Creation timestamp
- `modified_by_id` - User who last modified
- `modified_date` - Last modification timestamp

**Methods:**
- `_get_audit_info()` - Returns audit information dictionary

---

#### ApprovalMixin

Adds approval workflow to models.

```python
class MyDocument(models.Model):
    _name = 'my.document'
    _inherit = ['sd.approval.mixin']
    
    def _get_approval_users(self):
        """Define who can approve."""
        return self.env.ref('sd_core.group_sd_manager').users
```

**States:**
- `draft` → `pending` → `approved` / `rejected`

**Methods:**
- `action_request_approval()` - Submit for approval
- `action_approve()` - Approve document
- `action_reject()` - Reject with reason
- `action_reset_to_draft()` - Reset to draft

> **Note:** For new implementations, consider using OCA `base_tier_validation` for multi-tier approval workflows.

---

#### CurrencyMixin

Adds multi-currency support.

```python
class MyInvoice(models.Model):
    _name = 'my.invoice'
    _inherit = ['sd.currency.mixin']
```

**Fields:**
- `currency_id` - Transaction currency
- `company_currency_id` - Company currency (related)
- `exchange_rate` - Applied rate
- `rate_date` - Date for rate lookup

**Methods:**
- `_get_exchange_rate(date)` - Get exchange rate
- `_convert_to_company_currency(amount, date)` - Convert to company currency
- `_convert_from_company_currency(amount, date)` - Convert from company currency

---

#### SequenceMixin

Adds automatic sequence numbering.

```python
class MyDocument(models.Model):
    _name = 'my.document'
    _inherit = ['sd.sequence.mixin']
    
    def _get_sequence_code(self):
        return 'my.document.sequence'
```

**Fields:**
- `name` - Document number (auto-generated)

**Methods:**
- `_get_sequence_code()` - Return sequence code
- `_get_sequence_date_field()` - Return date field for sequence
- `_create_sequence(code, prefix, padding)` - Create new sequence

---

### 2. Abstract Base Classes

#### AbstractDocument

Base class for all business documents.

```python
class MyDocument(models.Model):
    _name = 'my.document'
    _inherit = ['sd.abstract.document']
```

**Features:**
- Inherits `mail.thread` for chatter
- Inherits `mail.activity.mixin` for activities
- Inherits `sd.audit.mixin` for audit trail
- Common fields: `name`, `state`, `date`, `company_id`, `user_id`, `note`

---

#### AbstractDocumentLine

Base class for document line items.

```python
class MyDocumentLine(models.Model):
    _name = 'my.document.line'
    _inherit = ['sd.abstract.document.line']
```

**Fields:**
- `sequence` - Line ordering
- `product_id` - Product reference
- `description` - Line description
- `quantity` - Quantity
- `uom_id` - Unit of measure
- `price_unit` - Unit price
- `discount` - Discount percentage
- `tax_ids` - Applicable taxes

---

### 3. Utility Functions

#### Date Utilities (`utils/date_utils.py`)

```python
from odoo.addons.sd_core.utils import date_utils

# Get Bangladesh fiscal year dates (July-June)
start, end = date_utils.get_fiscal_year_dates(date(2026, 9, 15))
# Returns: (date(2026, 7, 1), date(2027, 6, 30))

# Get fiscal quarter
quarter = date_utils.get_fiscal_quarter(date(2026, 9, 15))  # Returns: 1

# Format date in BD format
formatted = date_utils.format_date_bd(date(2026, 3, 15))  # "15/03/2026"

# Parse BD format date
parsed = date_utils.parse_date_bd('15/03/2026')  # date(2026, 3, 15)

# Add business days (excluding Fri/Sat)
future = date_utils.add_business_days(date(2026, 3, 9), 5)

# Check weekend
is_weekend = date_utils.is_weekend_bd(date(2026, 3, 13))  # True (Friday)
```

---

#### Number Utilities (`utils/number_utils.py`)

```python
from odoo.addons.sd_core.utils import number_utils

# Format currency with BD locale
formatted = number_utils.format_currency_bd(1234567.89)  # "৳ 12,34,567.89"

# Round for BD accounting
rounded = number_utils.round_bd(123.456, precision=2)  # 123.46

# Amount to words
words = number_utils.amount_to_words_bd(12345.67)
# "Taka Twelve Thousand Three Hundred Forty Five and Paisa Sixty Seven Only"

# Calculate percentage
pct = number_utils.calculate_percentage(25, 100)  # 25.0

# Calculate VAT
base, vat, total = number_utils.calculate_vat(100, rate=0.15, included=False)
# (100.0, 15.0, 115.0)
```

---

#### Validation Utilities (`utils/validation_utils.py`)

```python
from odoo.addons.sd_core.utils import validation_utils

# Validate TIN (12 digits)
is_valid, result = validation_utils.validate_tin('123456789012')

# Validate BIN (9 or 13 digits)
is_valid, result = validation_utils.validate_bin('123456789')

# Validate BD phone number
is_valid, result = validation_utils.validate_phone_bd('01712345678')

# Validate email
is_valid, result = validation_utils.validate_email('test@example.com')

# Validate HS Code
is_valid, result = validation_utils.validate_hs_code('8471.30')

# Sanitize filename
safe = validation_utils.sanitize_filename('../../../etc/passwd')
```

---

#### System Parameters (`utils/system_params.py`)

```python
from odoo.addons.sd_core.utils import system_params

# Get parameter with type conversion
value = system_params.get_param(env, 'key', default='default', param_type=str)

# Set parameter
system_params.set_param(env, 'key', 'value')

# Get VAT rate
vat_rate = system_params.get_vat_rate(env, 'standard')  # 0.15

# Get AIT rate
ait_rate = system_params.get_ait_rate(env, 'goods', has_tin=True)  # 0.05

# Get company TIN/BIN
tin = system_params.get_company_tin(env)
bin_num = system_params.get_company_bin(env)
```

---

### 4. Security Groups

The module provides three security groups:

| Group | XML ID | Description |
|-------|--------|-------------|
| User | `sd_core.group_sd_user` | Basic user access |
| Manager | `sd_core.group_sd_manager` | Manager with approval rights |
| Administrator | `sd_core.group_sd_admin` | Full administrator access |

---

### 5. Configuration Settings

Access module settings via:

**Settings → Smart Distribution Settings**

Configurable parameters:
- Company TIN
- Company BIN
- Standard VAT Rate
- AIT Rates (with/without TIN)
- Default LC Margin

---

## Configuration

### System Parameters

The following system parameters are available:

| Key | Default | Description |
|-----|---------|-------------|
| `sd_vat.standard_rate` | 0.15 | Standard VAT rate (15%) |
| `sd_ait.goods_with_tin` | 0.05 | AIT for goods from suppliers with TIN |
| `sd_ait.goods_without_tin` | 0.075 | AIT for goods from suppliers without TIN |
| `sd.company.tin` | - | Company Tax Identification Number |
| `sd.company.bin` | - | Company Business Identification Number |
| `sd_lc.default_margin` | 10.0 | Default LC margin percentage |

---

## Development

### Creating a New Module

1. Add `sd_core` to your module's dependencies:

```python
# __manifest__.py
{
    'depends': [
        'sd_core',
        # ... other dependencies
    ],
}
```

2. Use the provided mixins and base classes:

```python
from odoo import models, fields

class MyCustomDocument(models.Model):
    _name = 'my.custom.document'
    _inherit = ['sd.abstract.document', 'sd.approval.mixin']
    
    # Add your custom fields
    custom_field = fields.Char(string='Custom Field')
    
    def _get_sequence_code(self):
        return 'my.custom.document'
    
    def _get_approval_users(self):
        return self.env.ref('sd_core.group_sd_manager').users
```

---

### Running Tests

```bash
# Run all sd_core tests
python odoo-bin -d your_database --test-tags=sd_core --stop-after-init

# Run specific test class
python odoo-bin -d your_database --test-tags=TestDateUtils --stop-after-init
```

---

## Dependencies

### Required
- `base`
- `mail`
- `web`

### Optional (for extended functionality)
- `account` - For accounting integration
- `product` - For product-related features

---

## Support

For issues and feature requests, please contact:

- **Author:** Unisoft Systems Ltd
- **Website:** https://www.unisoft-bd.com
- **Repository:** [Internal Git Repository]

---

## Changelog

### 19.0.1.0.0 (2026-03-08)
- Initial release for Odoo 19
- Base mixins (Audit, Approval, Currency, Sequence)
- Utility functions (date, number, validation, system params)
- Abstract base classes (Document, DocumentLine)
- Security groups with privilege support
- Configuration settings

---

## License

This module is licensed under LGPL-3.

Copyright (c) 2026 Unisoft Systems Ltd