# DATA VALIDATION RULES DOCUMENT
## Smart Distribution ERP Implementation
### MIG-003 | Phase 1: Pre-UAT Requirements

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MIG-003 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Data Migration Specialist |
| Date | February 04, 2026 |
| Priority | High |
| Related Documents | MIG-001 Master Data Templates, FND-006 Migration Strategy, DB-002 Data Dictionary |
| Review Cycle | Pre-Migration Review |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Validation Framework Overview](#2-validation-framework-overview)
3. [Layer 1: Pre-Load Validation](#3-layer-1-pre-load-validation)
4. [Layer 2: Import Validation](#4-layer-2-import-validation)
5. [Layer 3: Post-Load Validation](#5-layer-3-post-load-validation)
6. [Layer 4: Reconciliation Validation](#6-layer-4-reconciliation-validation)
7. [Entity-Specific Validation Rules](#7-entity-specific-validation-rules)
8. [Bangladesh-Specific Validation](#8-bangladesh-specific-validation)
9. [Deduplication Strategy](#9-deduplication-strategy)
10. [Data Quality Metrics](#10-data-quality-metrics)
11. [Validation Scripts and Tools](#11-validation-scripts-and-tools)
12. [Error Handling Procedures](#12-error-handling-procedures)
13. [Validation Reports](#13-validation-reports)
14. [Sign-off Requirements](#14-sign-off-requirements)
15. [Appendices](#15-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document defines comprehensive data validation rules for the Smart Distribution ERP data migration. It establishes a multi-layer validation framework to ensure data quality, accuracy, consistency, and completeness during the migration from legacy systems (Excel, Tally ERP 9) to Odoo 19 Community Edition.

### 1.2 Validation Objectives

| Objective | Target | Measurement Method |
|-----------|--------|-------------------|
| Data Completeness | 99% | Mandatory fields populated |
| Data Accuracy | 95% | Matches source system |
| Data Consistency | 99% | No conflicting data |
| Data Uniqueness | 100% | Zero duplicate records |
| Format Compliance | 100% | All fields pass format validation |
| Referential Integrity | 100% | All foreign keys valid |

### 1.3 Scope

**In Scope:**
- Master data validation (Customers, Vendors, Products, Employees, COA)
- Opening balance validation (AR, AP, Bank, Inventory)
- Bangladesh-specific field validation (TIN, BIN, NID, HS Code)
- Cross-entity referential integrity
- Business rule validation
- Deduplication rules

**Out of Scope:**
- Historical transaction validation (covered in MIG-002)
- System configuration validation
- User access validation

---

## 2. VALIDATION FRAMEWORK OVERVIEW

### 2.1 Multi-Layer Validation Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    DATA VALIDATION FRAMEWORK                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐ │
│   │  LAYER 1    │   │  LAYER 2    │   │  LAYER 3    │   │  LAYER 4    │ │
│   │ PRE-LOAD    │ → │  IMPORT     │ → │ POST-LOAD   │ → │ RECONCILE   │ │
│   │ VALIDATION  │   │ VALIDATION  │   │ VALIDATION  │   │ VALIDATION  │ │
│   └─────────────┘   └─────────────┘   └─────────────┘   └─────────────┘ │
│         │                 │                 │                 │          │
│         ▼                 ▼                 ▼                 ▼          │
│   Source Files      ETL Pipeline       Odoo Database    Business Reports │
│   Excel/CSV         Python Scripts     Post-Import       Reconciliation  │
│                                                                          │
│   • Format checks   • Type validation  • Record counts   • AR = GL AR    │
│   • Completeness    • Ref integrity    • Balance check   • AP = GL AP    │
│   • Duplicate ID    • Business rules   • Trial balance   • Inv = GL Inv  │
│   • BD field format • Deduplication    • Constraint OK   • Bank = Stmt   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Validation Workflow

```
Phase 1: Data Extraction
    ↓
[LAYER 1] Pre-Load Validation (Source System)
    ↓ Pass/Fail Report
Phase 2: Data Cleansing (Fix errors in source)
    ↓
Phase 3: Data Transformation
    ↓
[LAYER 2] Import Validation (ETL Pipeline)
    ↓ Pass/Fail Report
Phase 4: Data Loading
    ↓
[LAYER 3] Post-Load Validation (Odoo Database)
    ↓ Pass/Fail Report
Phase 5: Reconciliation
    ↓
[LAYER 4] Reconciliation Validation (Business Verification)
    ↓ Final Sign-off
Phase 6: Go-Live Approval
```

### 2.3 Error Severity Levels

| Level | Name | Description | Action |
|-------|------|-------------|--------|
| 1 | Critical | Data cannot be imported | Must fix before import |
| 2 | Error | Data may cause issues | Should fix before import |
| 3 | Warning | Data quality concern | Review and confirm |
| 4 | Info | Informational only | Document for audit |

---

## 3. LAYER 1: PRE-LOAD VALIDATION

### 3.1 Overview

Pre-load validation occurs on source data files (Excel/CSV) before transformation. This layer catches formatting issues, missing data, and obvious errors early in the process.

### 3.2 File-Level Validation

| Check | Description | Pass Criteria | Severity |
|-------|-------------|---------------|----------|
| File Exists | File accessible | File found | Critical |
| File Format | Correct extension | .xlsx or .csv | Critical |
| File Encoding | UTF-8 encoding | No encoding errors | Critical |
| Header Row | Correct column headers | All required columns present | Critical |
| Empty File | File has data rows | Row count > 1 | Critical |
| File Size | Reasonable size | < 50MB per file | Warning |

### 3.3 Format Validation Rules

#### 3.3.1 Text Fields

| Rule | Pattern/Condition | Error Message |
|------|-------------------|---------------|
| Not Empty | value.strip() != '' | Field cannot be empty |
| Max Length | len(value) <= max | Exceeds maximum length of {max} |
| Min Length | len(value) >= min | Below minimum length of {min} |
| No Special Chars | ^[a-zA-Z0-9\s\-\_\.]+$ | Invalid characters found |
| No Leading/Trailing Spaces | value == value.strip() | Leading/trailing spaces detected |

#### 3.3.2 Numeric Fields

| Rule | Pattern/Condition | Error Message |
|------|-------------------|---------------|
| Is Numeric | value.isnumeric() or float(value) | Not a valid number |
| Positive | float(value) > 0 | Must be greater than zero |
| Non-Negative | float(value) >= 0 | Cannot be negative |
| Range Check | min <= float(value) <= max | Value out of range [{min}-{max}] |
| Decimal Places | decimal_places(value) <= n | Too many decimal places |

#### 3.3.3 Date Fields

| Rule | Pattern/Condition | Error Message |
|------|-------------------|---------------|
| Valid Date | datetime.strptime(value, format) | Invalid date format |
| DD-MM-YYYY | ^[0-9]{2}-[0-9]{2}-[0-9]{4}$ | Use DD-MM-YYYY format |
| Not Future | date <= today | Date cannot be in the future |
| Reasonable | date >= '1900-01-01' | Date unreasonably old |

#### 3.3.4 Boolean Fields

| Rule | Pattern/Condition | Error Message |
|------|-------------------|---------------|
| Valid Boolean | value in ['TRUE','FALSE','Yes','No','1','0'] | Must be TRUE or FALSE |

### 3.4 Bangladesh-Specific Format Validation

| Field | Pattern | Validation Rule | Example |
|-------|---------|-----------------|---------|
| TIN Number | ^[0-9]{12}$ | Exactly 12 digits | 123456789012 |
| BIN Number | ^[0-9]{13}$\|^[0-9]{17}$ | 13 or 17 digits | 1234567890123 |
| NID Number | ^[0-9]{10}$\|^[0-9]{13}$\|^[0-9]{17}$ | 10, 13, or 17 digits | 19901234567890123 |
| HS Code | ^[0-9]{8,10}$ | 8-10 digits | 3307900000 |
| Mobile (BD) | ^01[3-9][0-9]{8}$ | 11 digits, starts with 01 | 01712345678 |
| Phone (BD) | ^\+880-[0-9]{1,2}-[0-9]{7,8}$ | +880-X-XXXXXXXX | +880-2-12345678 |
| VAT Reg | ^VAT-[A-Z0-9]{6,10}$ | VAT-XXXXXX format | VAT-123456 |

### 3.5 Pre-Load Validation Python Script

```python
# pre_load_validator.py

import pandas as pd
import re
from datetime import datetime
from typing import Dict, List, Tuple

class PreLoadValidator:
    """Pre-load validation for migration templates."""

    def __init__(self, template_config: Dict):
        self.config = template_config
        self.errors = []
        self.warnings = []

    def validate_file(self, file_path: str) -> Tuple[bool, List[Dict]]:
        """Validate entire file."""
        # File existence
        if not os.path.exists(file_path):
            return False, [{'severity': 1, 'message': f'File not found: {file_path}'}]

        # Load file
        try:
            if file_path.endswith('.xlsx'):
                df = pd.read_excel(file_path)
            else:
                df = pd.read_csv(file_path, encoding='utf-8')
        except Exception as e:
            return False, [{'severity': 1, 'message': f'Cannot read file: {str(e)}'}]

        # Header validation
        missing_cols = set(self.config['required_columns']) - set(df.columns)
        if missing_cols:
            return False, [{'severity': 1, 'message': f'Missing columns: {missing_cols}'}]

        # Row-level validation
        for idx, row in df.iterrows():
            self._validate_row(idx + 2, row)  # +2 for header and 1-based index

        return len([e for e in self.errors if e['severity'] == 1]) == 0, self.errors

    def _validate_row(self, row_num: int, row: pd.Series):
        """Validate single row."""
        for field, rules in self.config['fields'].items():
            value = row.get(field, '')
            self._apply_rules(row_num, field, value, rules)

    def _apply_rules(self, row_num: int, field: str, value, rules: Dict):
        """Apply validation rules to field."""
        # Required check
        if rules.get('required') and pd.isna(value):
            self.errors.append({
                'row': row_num,
                'field': field,
                'severity': 1,
                'message': f'{field} is required'
            })
            return

        if pd.isna(value):
            return

        value = str(value).strip()

        # Format validation
        if 'pattern' in rules:
            if not re.match(rules['pattern'], value):
                self.errors.append({
                    'row': row_num,
                    'field': field,
                    'severity': 2,
                    'message': f'{field} does not match required format'
                })

        # Length validation
        if 'max_length' in rules:
            if len(value) > rules['max_length']:
                self.errors.append({
                    'row': row_num,
                    'field': field,
                    'severity': 2,
                    'message': f'{field} exceeds max length of {rules["max_length"]}'
                })

        # Numeric validation
        if rules.get('type') == 'numeric':
            try:
                num_val = float(value)
                if rules.get('min') is not None and num_val < rules['min']:
                    self.errors.append({
                        'row': row_num,
                        'field': field,
                        'severity': 2,
                        'message': f'{field} below minimum of {rules["min"]}'
                    })
                if rules.get('max') is not None and num_val > rules['max']:
                    self.errors.append({
                        'row': row_num,
                        'field': field,
                        'severity': 2,
                        'message': f'{field} exceeds maximum of {rules["max"]}'
                    })
            except ValueError:
                self.errors.append({
                    'row': row_num,
                    'field': field,
                    'severity': 1,
                    'message': f'{field} is not a valid number'
                })

# Bangladesh-specific validators
class BangladeshValidator:
    """Validators for Bangladesh-specific fields."""

    @staticmethod
    def validate_tin(value: str) -> Tuple[bool, str]:
        """Validate TIN number (12 digits)."""
        if not value:
            return True, ''
        if not re.match(r'^[0-9]{12}$', value):
            return False, 'TIN must be exactly 12 digits'
        return True, ''

    @staticmethod
    def validate_bin(value: str) -> Tuple[bool, str]:
        """Validate BIN number (13 or 17 digits)."""
        if not value:
            return True, ''
        if not re.match(r'^[0-9]{13}$|^[0-9]{17}$', value):
            return False, 'BIN must be 13 or 17 digits'
        return True, ''

    @staticmethod
    def validate_nid(value: str) -> Tuple[bool, str]:
        """Validate National ID (10, 13, or 17 digits)."""
        if not value:
            return True, ''
        if not re.match(r'^[0-9]{10}$|^[0-9]{13}$|^[0-9]{17}$', value):
            return False, 'NID must be 10, 13, or 17 digits'
        return True, ''

    @staticmethod
    def validate_hs_code(value: str) -> Tuple[bool, str]:
        """Validate HS Code (8-10 digits)."""
        if not value:
            return True, ''
        if not re.match(r'^[0-9]{8,10}$', value):
            return False, 'HS Code must be 8-10 digits'
        return True, ''

    @staticmethod
    def validate_mobile_bd(value: str) -> Tuple[bool, str]:
        """Validate Bangladesh mobile number."""
        if not value:
            return True, ''
        # Remove spaces and dashes
        clean = re.sub(r'[\s\-]', '', value)
        # Check format
        if not re.match(r'^(\+?880)?01[3-9][0-9]{8}$', clean):
            return False, 'Invalid Bangladesh mobile format (01XXXXXXXXX)'
        return True, ''
```

---

## 4. LAYER 2: IMPORT VALIDATION

### 4.1 Overview

Import validation occurs during the ETL (Extract-Transform-Load) process. This layer validates data types, referential integrity, business rules, and performs deduplication.

### 4.2 Data Type Validation

| Source Type | Target Type | Validation | Conversion |
|-------------|-------------|------------|------------|
| Text | Char | Length check | Strip whitespace |
| Text | Selection | In valid values | Map to code |
| Number | Integer | No decimals | Round or reject |
| Number | Float | Valid decimal | Parse float |
| Number | Monetary | Max 4 decimals | Round to 4 |
| Text | Date | Valid date | Parse DD-MM-YYYY |
| Text | Datetime | Valid datetime | Parse with time |
| Text | Boolean | TRUE/FALSE | Convert to bool |
| Text | Many2one | Exists in target | Lookup ID |

### 4.3 Referential Integrity Rules

| Source Entity | Reference Field | Target Entity | Target Field | Action if Missing |
|---------------|-----------------|---------------|--------------|-------------------|
| Customer | country | res.country | name | Reject |
| Customer | state_division | res.country.state | name | Warning |
| Customer | payment_terms | account.payment.term | name | Use default |
| Customer | salesperson | res.users | login | Leave empty |
| Vendor | country | res.country | name | Reject |
| Vendor | currency | res.currency | name | Reject |
| Product | category | product.category | complete_name | Reject |
| Product | uom | uom.uom | name | Reject |
| Product | default_vendor | res.partner | ref | Warning |
| Employee | department | hr.department | name | Create if missing |
| Employee | job_position | hr.job | name | Create if missing |
| Employee | manager | hr.employee | identification_id | Warning |
| Opening Stock | product_code | product.product | default_code | Reject |
| Opening Stock | location_code | stock.location | barcode | Reject |
| Opening Stock | lot_number | stock.lot | name | Create new lot |
| Customer Balance | customer_code | res.partner | ref | Reject |
| Vendor Balance | vendor_code | res.partner | ref | Reject |

### 4.4 Business Rule Validation

#### 4.4.1 Customer Rules

| Rule ID | Rule Description | Validation Logic | Severity |
|---------|------------------|------------------|----------|
| CUST-001 | Credit limit must be positive | credit_limit >= 0 | Error |
| CUST-002 | TIN required for companies | is_company = TRUE → tin_number required | Warning |
| CUST-003 | BIN required for high-value | credit_limit > 500000 → bin_number required | Warning |
| CUST-004 | Payment terms must exist | payment_terms in valid_terms | Error |
| CUST-005 | Mobile must be valid BD format | mobile matches ^01[3-9]\d{8}$ | Error |
| CUST-006 | Email must be valid format | email matches email_regex | Warning |
| CUST-007 | Area and block required | area and block not empty | Error |
| CUST-008 | Customer type must be valid | customer_type in valid_types | Error |

#### 4.4.2 Vendor Rules

| Rule ID | Rule Description | Validation Logic | Severity |
|---------|------------------|------------------|----------|
| VEND-001 | SWIFT required for imports | vendor_type = import → swift_code required | Error |
| VEND-002 | Import license for imports | vendor_type = import → import_license required | Warning |
| VEND-003 | BIN required for local | country = Bangladesh → bin_number required | Warning |
| VEND-004 | Bank details required | bank_name and bank_account not empty | Error |
| VEND-005 | Currency must be valid | currency in valid_currencies | Error |
| VEND-006 | Incoterm valid for imports | vendor_type = import → incoterm required | Warning |

#### 4.4.3 Product Rules

| Rule ID | Rule Description | Validation Logic | Severity |
|---------|------------------|------------------|----------|
| PROD-001 | HS code required | hs_code not empty | Error |
| PROD-002 | HS code valid format | hs_code matches ^[0-9]{8,10}$ | Error |
| PROD-003 | Expiry alert for tracked | expiry_tracking = TRUE → expiry_alert_days > 0 | Warning |
| PROD-004 | Sale price positive | sale_price > 0 | Error |
| PROD-005 | Cost <= Sale price | cost_price <= sale_price | Warning |
| PROD-006 | UoM conversion > 0 | purchase_uom != uom → uom_conversion > 0 | Error |
| PROD-007 | Min stock <= Max stock | min_stock <= max_stock | Warning |
| PROD-008 | Barcode unique | barcode unique across products | Error |

#### 4.4.4 Financial Rules

| Rule ID | Rule Description | Validation Logic | Severity |
|---------|------------------|------------------|----------|
| FIN-001 | Account code unique | account_code unique | Error |
| FIN-002 | Account type valid | account_type in valid_types | Error |
| FIN-003 | Parent account exists | parent_code exists or empty | Error |
| FIN-004 | AR balance positive | customer outstanding > 0 | Error |
| FIN-005 | AP balance positive | vendor outstanding > 0 | Error |
| FIN-006 | Invoice date not future | invoice_date <= today | Error |
| FIN-007 | Due date >= Invoice date | due_date >= invoice_date | Warning |

#### 4.4.5 Inventory Rules

| Rule ID | Rule Description | Validation Logic | Severity |
|---------|------------------|------------------|----------|
| INV-001 | Quantity positive | quantity > 0 | Error |
| INV-002 | Unit cost non-negative | unit_cost >= 0 | Error |
| INV-003 | Lot required for tracked | tracking = lot → lot_number required | Error |
| INV-004 | Expiry required for expiry products | use_expiration_date → expiry_date required | Error |
| INV-005 | Expiry date future | expiry_date > today | Warning |
| INV-006 | Location exists | location_code exists | Error |
| INV-007 | Product exists | product_code exists | Error |

### 4.5 Import Validation Python Script

```python
# import_validator.py

import pandas as pd
from datetime import datetime
from typing import Dict, List, Optional
import xmlrpc.client

class ImportValidator:
    """Import validation during ETL process."""

    def __init__(self, odoo_url: str, db: str, uid: int, password: str):
        self.odoo_url = odoo_url
        self.db = db
        self.uid = uid
        self.password = password
        self.models = xmlrpc.client.ServerProxy(f'{odoo_url}/xmlrpc/2/object')
        self.errors = []
        self.warnings = []

        # Cache lookups
        self._country_cache = {}
        self._currency_cache = {}
        self._partner_cache = {}
        self._product_cache = {}
        self._location_cache = {}

    def validate_customer(self, row: Dict) -> List[Dict]:
        """Validate customer record."""
        issues = []

        # CUST-001: Credit limit positive
        if row.get('credit_limit', 0) < 0:
            issues.append({
                'rule': 'CUST-001',
                'severity': 2,
                'message': 'Credit limit cannot be negative'
            })

        # CUST-002: TIN required for companies
        if row.get('is_company') == 'TRUE' and not row.get('tin_number'):
            issues.append({
                'rule': 'CUST-002',
                'severity': 3,
                'message': 'TIN recommended for company customers'
            })

        # CUST-003: BIN for high-value
        if float(row.get('credit_limit', 0)) > 500000 and not row.get('bin_number'):
            issues.append({
                'rule': 'CUST-003',
                'severity': 3,
                'message': 'BIN recommended for high credit limit customers'
            })

        # CUST-004: Payment terms exists
        payment_terms = row.get('payment_terms')
        if payment_terms and not self._check_payment_terms(payment_terms):
            issues.append({
                'rule': 'CUST-004',
                'severity': 2,
                'message': f'Payment terms not found: {payment_terms}'
            })

        # CUST-005: Mobile format
        mobile = row.get('mobile', '')
        if mobile and not self._validate_bd_mobile(mobile):
            issues.append({
                'rule': 'CUST-005',
                'severity': 2,
                'message': 'Invalid Bangladesh mobile format'
            })

        # CUST-007: Area and block required
        if not row.get('area') or not row.get('block'):
            issues.append({
                'rule': 'CUST-007',
                'severity': 2,
                'message': 'Area and Block are required'
            })

        return issues

    def validate_vendor(self, row: Dict) -> List[Dict]:
        """Validate vendor record."""
        issues = []

        vendor_type = row.get('vendor_type', '')

        # VEND-001: SWIFT for imports
        if vendor_type == 'import' and not row.get('swift_code'):
            issues.append({
                'rule': 'VEND-001',
                'severity': 2,
                'message': 'SWIFT code required for import vendors'
            })

        # VEND-002: Import license
        if vendor_type == 'import' and not row.get('import_license'):
            issues.append({
                'rule': 'VEND-002',
                'severity': 3,
                'message': 'Import license recommended for import vendors'
            })

        # VEND-003: BIN for local
        if row.get('country') == 'Bangladesh' and not row.get('bin_number'):
            issues.append({
                'rule': 'VEND-003',
                'severity': 3,
                'message': 'BIN recommended for local vendors'
            })

        # VEND-004: Bank details
        if not row.get('bank_name') or not row.get('bank_account_number'):
            issues.append({
                'rule': 'VEND-004',
                'severity': 2,
                'message': 'Bank details required'
            })

        return issues

    def validate_product(self, row: Dict) -> List[Dict]:
        """Validate product record."""
        issues = []

        # PROD-001 & PROD-002: HS Code
        hs_code = row.get('hs_code', '')
        if not hs_code:
            issues.append({
                'rule': 'PROD-001',
                'severity': 2,
                'message': 'HS Code required for customs compliance'
            })
        elif not re.match(r'^[0-9]{8,10}$', str(hs_code)):
            issues.append({
                'rule': 'PROD-002',
                'severity': 2,
                'message': 'HS Code must be 8-10 digits'
            })

        # PROD-003: Expiry alert
        if row.get('expiry_tracking') == 'TRUE':
            alert_days = row.get('expiry_alert_days', 0)
            if not alert_days or int(alert_days) <= 0:
                issues.append({
                    'rule': 'PROD-003',
                    'severity': 3,
                    'message': 'Expiry alert days should be set for expiry-tracked products'
                })

        # PROD-004: Sale price
        if float(row.get('sale_price', 0)) <= 0:
            issues.append({
                'rule': 'PROD-004',
                'severity': 2,
                'message': 'Sale price must be positive'
            })

        # PROD-005: Cost vs Sale
        cost = float(row.get('cost_price', 0))
        sale = float(row.get('sale_price', 0))
        if cost > sale:
            issues.append({
                'rule': 'PROD-005',
                'severity': 3,
                'message': f'Cost ({cost}) exceeds sale price ({sale})'
            })

        return issues

    def validate_opening_stock(self, row: Dict) -> List[Dict]:
        """Validate opening stock record."""
        issues = []

        # INV-001: Quantity positive
        qty = float(row.get('quantity', 0))
        if qty <= 0:
            issues.append({
                'rule': 'INV-001',
                'severity': 2,
                'message': 'Quantity must be positive'
            })

        # INV-007: Product exists
        product_code = row.get('product_code')
        if not self._check_product_exists(product_code):
            issues.append({
                'rule': 'INV-007',
                'severity': 1,
                'message': f'Product not found: {product_code}'
            })

        # INV-006: Location exists
        location_code = row.get('location_code')
        if not self._check_location_exists(location_code):
            issues.append({
                'rule': 'INV-006',
                'severity': 1,
                'message': f'Location not found: {location_code}'
            })

        # INV-003: Lot required
        product = self._get_product(product_code)
        if product and product.get('tracking') == 'lot' and not row.get('lot_number'):
            issues.append({
                'rule': 'INV-003',
                'severity': 1,
                'message': 'Lot number required for lot-tracked product'
            })

        # INV-004: Expiry required
        if product and product.get('use_expiration_date') and not row.get('expiry_date'):
            issues.append({
                'rule': 'INV-004',
                'severity': 1,
                'message': 'Expiry date required for this product'
            })

        return issues

    def _validate_bd_mobile(self, mobile: str) -> bool:
        """Validate Bangladesh mobile number."""
        import re
        clean = re.sub(r'[\s\-]', '', mobile)
        return bool(re.match(r'^(\+?880)?01[3-9][0-9]{8}$', clean))

    def _check_payment_terms(self, name: str) -> bool:
        """Check if payment terms exist."""
        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'account.payment.term', 'search_count',
            [[['name', '=', name]]]
        )
        return result > 0

    def _check_product_exists(self, code: str) -> bool:
        """Check if product exists."""
        if code in self._product_cache:
            return self._product_cache[code]
        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'product.product', 'search_count',
            [[['default_code', '=', code]]]
        )
        self._product_cache[code] = result > 0
        return self._product_cache[code]

    def _check_location_exists(self, code: str) -> bool:
        """Check if location exists."""
        if code in self._location_cache:
            return self._location_cache[code]
        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'stock.location', 'search_count',
            [[['barcode', '=', code]]]
        )
        self._location_cache[code] = result > 0
        return self._location_cache[code]
```

---

## 5. LAYER 3: POST-LOAD VALIDATION

### 5.1 Overview

Post-load validation verifies data after import into Odoo database. This layer checks record counts, database constraints, and data integrity.

### 5.2 Record Count Validation

| Entity | Source Count | Target Count | Tolerance | Action |
|--------|--------------|--------------|-----------|--------|
| Customers | from template | SELECT COUNT | 0% | Investigate |
| Vendors | from template | SELECT COUNT | 0% | Investigate |
| Products | from template | SELECT COUNT | 0% | Investigate |
| Chart of Accounts | from template | SELECT COUNT | 0% | Investigate |
| Employees | from template | SELECT COUNT | 0% | Investigate |
| Opening Stock Lines | from template | SELECT COUNT | 0% | Investigate |
| Customer Balances | from template | SELECT COUNT | 0% | Investigate |
| Vendor Balances | from template | SELECT COUNT | 0% | Investigate |

### 5.3 Database Constraint Validation

| Constraint | Table | Description | Query |
|------------|-------|-------------|-------|
| Unique Ref | res_partner | No duplicate customer/vendor codes | `SELECT ref, COUNT(*) FROM res_partner GROUP BY ref HAVING COUNT(*) > 1` |
| Unique SKU | product_product | No duplicate SKU codes | `SELECT default_code, COUNT(*) FROM product_product GROUP BY default_code HAVING COUNT(*) > 1` |
| Unique Account | account_account | No duplicate account codes | `SELECT code, COUNT(*) FROM account_account GROUP BY code HAVING COUNT(*) > 1` |
| Unique Employee | hr_employee | No duplicate employee IDs | `SELECT identification_id, COUNT(*) FROM hr_employee GROUP BY identification_id HAVING COUNT(*) > 1` |
| Valid FK | All | All foreign keys valid | `SELECT * FROM [table] WHERE [fk_field] NOT IN (SELECT id FROM [ref_table])` |

### 5.4 Data Integrity Checks

```sql
-- Check 1: All customers have required fields
SELECT id, ref, name FROM res_partner
WHERE customer_rank > 0
AND (x_sd_area IS NULL OR x_sd_block IS NULL OR x_sd_sales_officer IS NULL);

-- Check 2: All products have HS codes
SELECT id, default_code, name FROM product_template
WHERE hs_code IS NULL OR hs_code = '';

-- Check 3: All employees have NID
SELECT id, identification_id, name FROM hr_employee
WHERE x_sd_nid IS NULL OR x_sd_nid = '';

-- Check 4: Stock quantities match
SELECT
    pp.default_code,
    SUM(sq.quantity) as db_qty,
    COALESCE(import_qty.qty, 0) as import_qty
FROM stock_quant sq
JOIN product_product pp ON pp.id = sq.product_id
LEFT JOIN (
    -- Expected quantities from import
    SELECT product_id, SUM(quantity) as qty FROM migration_import_log GROUP BY product_id
) import_qty ON pp.id = import_qty.product_id
GROUP BY pp.default_code, import_qty.qty
HAVING SUM(sq.quantity) != COALESCE(import_qty.qty, 0);
```

### 5.5 Trial Balance Validation

```sql
-- Trial Balance Check: Debits = Credits
SELECT
    'TRIAL_BALANCE_CHECK' as check_type,
    SUM(CASE WHEN balance > 0 THEN balance ELSE 0 END) as total_debits,
    SUM(CASE WHEN balance < 0 THEN ABS(balance) ELSE 0 END) as total_credits,
    SUM(balance) as net_balance
FROM account_move_line
WHERE parent_state = 'posted'
AND date <= '2026-01-01';  -- Opening balance date

-- Result should show net_balance = 0
```

### 5.6 Post-Load Validation Script

```python
# post_load_validator.py

class PostLoadValidator:
    """Post-load validation after import."""

    def __init__(self, db_connection):
        self.conn = db_connection
        self.cursor = db_connection.cursor()

    def validate_record_counts(self, expected_counts: Dict[str, int]) -> List[Dict]:
        """Validate record counts match expected."""
        issues = []

        count_queries = {
            'customers': "SELECT COUNT(*) FROM res_partner WHERE customer_rank > 0",
            'vendors': "SELECT COUNT(*) FROM res_partner WHERE supplier_rank > 0",
            'products': "SELECT COUNT(*) FROM product_template WHERE active = TRUE",
            'accounts': "SELECT COUNT(*) FROM account_account WHERE deprecated = FALSE",
            'employees': "SELECT COUNT(*) FROM hr_employee WHERE active = TRUE",
        }

        for entity, query in count_queries.items():
            self.cursor.execute(query)
            actual = self.cursor.fetchone()[0]
            expected = expected_counts.get(entity, 0)

            if actual != expected:
                issues.append({
                    'check': 'record_count',
                    'entity': entity,
                    'expected': expected,
                    'actual': actual,
                    'difference': actual - expected,
                    'severity': 1 if abs(actual - expected) > 0 else 4
                })

        return issues

    def validate_trial_balance(self) -> Dict:
        """Validate trial balance."""
        query = """
        SELECT
            SUM(CASE WHEN balance > 0 THEN balance ELSE 0 END) as debits,
            SUM(CASE WHEN balance < 0 THEN ABS(balance) ELSE 0 END) as credits,
            SUM(balance) as net
        FROM account_move_line
        WHERE parent_state = 'posted'
        """
        self.cursor.execute(query)
        result = self.cursor.fetchone()

        return {
            'total_debits': result[0] or 0,
            'total_credits': result[1] or 0,
            'net_balance': result[2] or 0,
            'is_balanced': abs(result[2] or 0) < 0.01
        }

    def validate_unique_constraints(self) -> List[Dict]:
        """Check for unique constraint violations."""
        issues = []

        unique_checks = [
            ('res_partner', 'ref', 'Customer/Vendor Code'),
            ('product_product', 'default_code', 'Product SKU'),
            ('account_account', 'code', 'Account Code'),
            ('hr_employee', 'identification_id', 'Employee ID'),
        ]

        for table, field, description in unique_checks:
            query = f"""
            SELECT {field}, COUNT(*) as cnt
            FROM {table}
            WHERE {field} IS NOT NULL AND {field} != ''
            GROUP BY {field}
            HAVING COUNT(*) > 1
            """
            self.cursor.execute(query)
            duplicates = self.cursor.fetchall()

            for dup in duplicates:
                issues.append({
                    'check': 'unique_constraint',
                    'table': table,
                    'field': field,
                    'description': description,
                    'duplicate_value': dup[0],
                    'count': dup[1],
                    'severity': 1
                })

        return issues

    def validate_foreign_keys(self) -> List[Dict]:
        """Check for orphaned foreign keys."""
        issues = []

        fk_checks = [
            ('res_partner', 'country_id', 'res_country', 'id', 'Country'),
            ('res_partner', 'state_id', 'res_country_state', 'id', 'State'),
            ('product_template', 'categ_id', 'product_category', 'id', 'Category'),
            ('product_template', 'uom_id', 'uom_uom', 'id', 'UoM'),
            ('stock_quant', 'product_id', 'product_product', 'id', 'Product'),
            ('stock_quant', 'location_id', 'stock_location', 'id', 'Location'),
        ]

        for table, fk_field, ref_table, ref_field, description in fk_checks:
            query = f"""
            SELECT t.id, t.{fk_field}
            FROM {table} t
            WHERE t.{fk_field} IS NOT NULL
            AND t.{fk_field} NOT IN (SELECT {ref_field} FROM {ref_table})
            """
            self.cursor.execute(query)
            orphans = self.cursor.fetchall()

            for orphan in orphans:
                issues.append({
                    'check': 'foreign_key',
                    'table': table,
                    'field': fk_field,
                    'description': description,
                    'record_id': orphan[0],
                    'invalid_fk': orphan[1],
                    'severity': 1
                })

        return issues
```

---

## 6. LAYER 4: RECONCILIATION VALIDATION

### 6.1 Overview

Reconciliation validation verifies that imported data matches business expectations and source system totals. This is the final quality gate before sign-off.

### 6.2 Financial Reconciliation

| Reconciliation | Source | Target | Tolerance | Owner |
|----------------|--------|--------|-----------|-------|
| AR Control = AR Subledger | GL AR Account | SUM(Customer Balances) | BDT 1.00 | Accounts Manager |
| AP Control = AP Subledger | GL AP Account | SUM(Vendor Balances) | BDT 1.00 | Accounts Manager |
| Inventory GL = Inventory Value | GL Inventory Account | SUM(Stock Value) | BDT 10.00 | Warehouse Manager |
| Bank GL = Bank Statement | GL Bank Accounts | Bank Statements | BDT 0.00 | Accounts Manager |
| Trial Balance | Source Trial Balance | Odoo Trial Balance | BDT 0.00 | Finance Director |

### 6.3 Reconciliation Queries

```sql
-- 6.3.1 AR Reconciliation
-- AR Subledger (Customer Balances)
SELECT
    'AR_SUBLEDGER' as type,
    SUM(amount_residual) as balance
FROM account_move
WHERE move_type = 'out_invoice'
AND state = 'posted'
AND payment_state != 'paid';

-- AR Control Account
SELECT
    'AR_CONTROL' as type,
    SUM(balance) as balance
FROM account_move_line aml
JOIN account_account aa ON aml.account_id = aa.id
WHERE aa.account_type = 'asset_receivable'
AND aml.parent_state = 'posted';

-- 6.3.2 AP Reconciliation
-- AP Subledger (Vendor Balances)
SELECT
    'AP_SUBLEDGER' as type,
    SUM(amount_residual) as balance
FROM account_move
WHERE move_type = 'in_invoice'
AND state = 'posted'
AND payment_state != 'paid';

-- AP Control Account
SELECT
    'AP_CONTROL' as type,
    SUM(balance) as balance
FROM account_move_line aml
JOIN account_account aa ON aml.account_id = aa.id
WHERE aa.account_type = 'liability_payable'
AND aml.parent_state = 'posted';

-- 6.3.3 Inventory Reconciliation
-- Stock Valuation
SELECT
    'STOCK_VALUE' as type,
    SUM(sq.quantity * pp.standard_price) as value
FROM stock_quant sq
JOIN product_product pp ON sq.product_id = pp.id
JOIN stock_location sl ON sq.location_id = sl.id
WHERE sl.usage = 'internal';

-- Inventory GL Account
SELECT
    'INVENTORY_GL' as type,
    SUM(balance) as balance
FROM account_move_line aml
JOIN account_account aa ON aml.account_id = aa.id
WHERE aa.code LIKE '1301%'  -- Inventory accounts
AND aml.parent_state = 'posted';
```

### 6.4 Reconciliation Report Template

```
=============================================================================
                    DATA MIGRATION RECONCILIATION REPORT
=============================================================================
Migration Date: ____________________
Prepared By: ____________________
Reviewed By: ____________________

-----------------------------------------------------------------------------
1. RECORD COUNT RECONCILIATION
-----------------------------------------------------------------------------
Entity              Source Count    Odoo Count    Difference    Status
-----------------------------------------------------------------------------
Customers           ____________    ____________  ____________  [PASS/FAIL]
Vendors             ____________    ____________  ____________  [PASS/FAIL]
Products            ____________    ____________  ____________  [PASS/FAIL]
Chart of Accounts   ____________    ____________  ____________  [PASS/FAIL]
Employees           ____________    ____________  ____________  [PASS/FAIL]
Stock Lines         ____________    ____________  ____________  [PASS/FAIL]

-----------------------------------------------------------------------------
2. FINANCIAL RECONCILIATION
-----------------------------------------------------------------------------
Account             Source Amount   Odoo Amount   Difference    Status
-----------------------------------------------------------------------------
AR Subledger        ____________    ____________  ____________  [PASS/FAIL]
AR Control          ____________    ____________  ____________  [PASS/FAIL]
AR Variance         ____________    ____________  ____________  [PASS/FAIL]

AP Subledger        ____________    ____________  ____________  [PASS/FAIL]
AP Control          ____________    ____________  ____________  [PASS/FAIL]
AP Variance         ____________    ____________  ____________  [PASS/FAIL]

Inventory Value     ____________    ____________  ____________  [PASS/FAIL]
Inventory GL        ____________    ____________  ____________  [PASS/FAIL]
Inventory Variance  ____________    ____________  ____________  [PASS/FAIL]

Bank - DBBL         ____________    ____________  ____________  [PASS/FAIL]
Bank - BRAC         ____________    ____________  ____________  [PASS/FAIL]
Bank - USD          ____________    ____________  ____________  [PASS/FAIL]

-----------------------------------------------------------------------------
3. TRIAL BALANCE RECONCILIATION
-----------------------------------------------------------------------------
                    Source          Odoo          Difference
Total Debits        ____________    ____________  ____________
Total Credits       ____________    ____________  ____________
Net Balance         ____________    ____________  ____________

Trial Balance Status: [BALANCED/UNBALANCED]

-----------------------------------------------------------------------------
4. SIGN-OFF
-----------------------------------------------------------------------------
I confirm that the above reconciliation has been completed and all
variances have been investigated and resolved.

Data Steward: ________________________  Date: ____________
Migration Lead: ______________________  Date: ____________
Finance Director: ____________________  Date: ____________
=============================================================================
```

---

## 7. ENTITY-SPECIFIC VALIDATION RULES

### 7.1 Customer Validation Matrix

| Field | Pre-Load | Import | Post-Load | Reconcile |
|-------|----------|--------|-----------|-----------|
| customer_code | Format, Unique | Exists | No duplicates | Count match |
| customer_name | Not empty | - | - | - |
| customer_type | Valid selection | - | - | - |
| tin_number | 12 digits | - | - | - |
| bin_number | 13/17 digits | - | - | - |
| mobile | BD format | - | - | - |
| credit_limit | Numeric, >= 0 | - | - | Sum match |
| payment_terms | - | Exists | Valid FK | - |
| area | Not empty | - | - | - |
| block | Not empty | - | - | - |

### 7.2 Vendor Validation Matrix

| Field | Pre-Load | Import | Post-Load | Reconcile |
|-------|----------|--------|-----------|-----------|
| vendor_code | Format, Unique | Exists | No duplicates | Count match |
| vendor_name | Not empty | - | - | - |
| vendor_type | Valid selection | - | - | - |
| currency | Valid currency | Exists | Valid FK | - |
| bank_account | Not empty | - | - | - |
| swift_code | Valid format | - | - | - |
| payment_terms | - | Exists | Valid FK | - |

### 7.3 Product Validation Matrix

| Field | Pre-Load | Import | Post-Load | Reconcile |
|-------|----------|--------|-----------|-----------|
| sku_code | Format, Unique | - | No duplicates | Count match |
| product_name | Not empty | - | - | - |
| hs_code | 8-10 digits | Valid HS | - | - |
| barcode | Unique | - | No duplicates | - |
| category | - | Exists | Valid FK | - |
| uom | - | Exists | Valid FK | - |
| sale_price | Numeric, > 0 | - | - | - |
| cost_price | Numeric, >= 0 | - | - | - |

### 7.4 Opening Stock Validation Matrix

| Field | Pre-Load | Import | Post-Load | Reconcile |
|-------|----------|--------|-----------|-----------|
| product_code | - | Exists | Valid FK | Count match |
| location_code | - | Exists | Valid FK | - |
| lot_number | Conditional | Create/Exists | - | - |
| expiry_date | Date format | Conditional | - | - |
| quantity | Numeric, > 0 | - | - | Sum match |
| unit_cost | Numeric, >= 0 | - | - | Value match |

---

## 8. BANGLADESH-SPECIFIC VALIDATION

### 8.1 Tax Identification Validation

| Field | Format | Validation Rules | Error Handling |
|-------|--------|------------------|----------------|
| TIN | 12 digits | Must be numeric, no dashes | Strip non-numeric, validate length |
| BIN | 13 or 17 digits | Must be numeric | Strip non-numeric, validate length |
| NID | 10, 13, or 17 digits | Must be numeric | Strip non-numeric, validate length |
| VAT Reg | VAT-XXXXXX | Alphanumeric after prefix | Validate prefix and format |

### 8.2 HS Code Validation

| HS Code Range | Product Category | Duty Rate | Validation |
|---------------|------------------|-----------|------------|
| 3307.90.00 | Wet Wipes | 25% + 15% VAT | Valid for baby care |
| 3401-3402 | Soap/Detergent | 25% + 15% VAT | Valid for cleaning |
| 4818.10-90 | Tissue Products | 25% + 15% VAT | Valid for tissue |
| 3923.10-90 | Packaging | 10% + 15% VAT | Valid for packaging |

### 8.3 Bangladesh Bank Account Validation

| Bank | Account Format | SWIFT Code | Validation |
|------|----------------|------------|------------|
| Dutch Bangla Bank | 13 digits | DBBLBDDH | Numeric, length check |
| BRAC Bank | 16 digits | BABORDHDHAK | Numeric, length check |
| Islami Bank | 13 digits | IBBLBDDH | Numeric, length check |
| Standard Chartered | 14 digits | SCBLBDDX | Alphanumeric |
| Citibank | 10 digits | CITIUS33 | Alphanumeric |

### 8.4 Address Validation (Bangladesh)

| Division | District | Validation |
|----------|----------|------------|
| Dhaka | Dhaka, Gazipur, Narayanganj, etc. | Must match valid districts |
| Chittagong | Chittagong, Cox's Bazar, etc. | Must match valid districts |
| Rajshahi | Rajshahi, Bogra, etc. | Must match valid districts |
| Khulna | Khulna, Jessore, etc. | Must match valid districts |
| Sylhet | Sylhet, Moulvibazar, etc. | Must match valid districts |
| Barisal | Barisal, Patuakhali, etc. | Must match valid districts |
| Rangpur | Rangpur, Dinajpur, etc. | Must match valid districts |
| Mymensingh | Mymensingh, Jamalpur, etc. | Must match valid districts |

---

## 9. DEDUPLICATION STRATEGY

### 9.1 Deduplication Rules by Entity

| Entity | Strategy | Match Fields | Action |
|--------|----------|--------------|--------|
| Customer | Fuzzy matching | name + (phone OR email) | Merge or flag |
| Vendor | Exact match | TIN or BIN | Reject duplicate |
| Product | Exact match | SKU code | Reject duplicate |
| Employee | Exact match | NID | Reject duplicate |
| Account | Exact match | Account code | Reject duplicate |

### 9.2 Customer Deduplication Logic

```python
# customer_deduplication.py

from fuzzywuzzy import fuzz
from typing import List, Dict, Tuple

def find_customer_duplicates(customers: List[Dict], threshold: int = 85) -> List[Tuple]:
    """
    Find potential duplicate customers using fuzzy matching.

    Args:
        customers: List of customer dictionaries
        threshold: Minimum similarity score (0-100)

    Returns:
        List of tuples (customer1, customer2, similarity_score)
    """
    duplicates = []

    for i, cust1 in enumerate(customers):
        for cust2 in customers[i+1:]:
            # Name similarity
            name_score = fuzz.ratio(
                cust1.get('customer_name', '').lower(),
                cust2.get('customer_name', '').lower()
            )

            # Phone match
            phone_match = (
                cust1.get('mobile') and
                cust2.get('mobile') and
                normalize_phone(cust1['mobile']) == normalize_phone(cust2['mobile'])
            )

            # Email match
            email_match = (
                cust1.get('email') and
                cust2.get('email') and
                cust1['email'].lower() == cust2['email'].lower()
            )

            # Combined score
            if name_score >= threshold and (phone_match or email_match):
                duplicates.append((
                    cust1['customer_code'],
                    cust2['customer_code'],
                    name_score,
                    'phone' if phone_match else 'email'
                ))
            elif name_score >= 95:  # Very high name match alone
                duplicates.append((
                    cust1['customer_code'],
                    cust2['customer_code'],
                    name_score,
                    'name_only'
                ))

    return duplicates

def normalize_phone(phone: str) -> str:
    """Normalize phone number for comparison."""
    import re
    # Remove all non-digits
    digits = re.sub(r'\D', '', phone)
    # Handle Bangladesh country code
    if digits.startswith('880'):
        digits = '0' + digits[3:]
    return digits
```

### 9.3 Deduplication Report

```
DEDUPLICATION REPORT
====================

Entity: Customers
Date: ____________________
Total Records: ____
Potential Duplicates Found: ____

---------------------------------------------------------------------------
#   Record 1        Record 2        Score   Match Type  Recommended Action
---------------------------------------------------------------------------
1   CUST-001        CUST-045        92%     phone       Merge
2   CUST-012        CUST-089        88%     email       Review
3   CUST-034        CUST-067        96%     name_only   Review
---------------------------------------------------------------------------

Actions Taken:
[ ] All duplicates reviewed
[ ] Merge decisions documented
[ ] Source data corrected
[ ] Re-validation completed

Sign-off: ________________________
Date: ____________________
```

---

## 10. DATA QUALITY METRICS

### 10.1 Quality Dimensions

| Dimension | Definition | Measurement | Target |
|-----------|------------|-------------|--------|
| Completeness | All required fields populated | % non-null mandatory fields | 99% |
| Accuracy | Data matches real-world values | % matching source | 95% |
| Consistency | No conflicting data | % consistent records | 99% |
| Uniqueness | No duplicate records | % unique records | 100% |
| Timeliness | Data is current | Age of data | < 30 days |
| Validity | Data meets format rules | % passing validation | 100% |

### 10.2 Quality Score Calculation

```
Quality Score = (
    Completeness_Score × 0.25 +
    Accuracy_Score × 0.25 +
    Consistency_Score × 0.20 +
    Uniqueness_Score × 0.15 +
    Validity_Score × 0.15
) × 100

Pass Threshold: >= 95%
```

### 10.3 Quality Metrics by Entity

| Entity | Completeness | Accuracy | Consistency | Uniqueness | Overall |
|--------|--------------|----------|-------------|------------|---------|
| Customers | ____% | ____% | ____% | ____% | ____% |
| Vendors | ____% | ____% | ____% | ____% | ____% |
| Products | ____% | ____% | ____% | ____% | ____% |
| COA | ____% | ____% | ____% | ____% | ____% |
| Employees | ____% | ____% | ____% | ____% | ____% |
| Opening Stock | ____% | ____% | ____% | ____% | ____% |

### 10.4 Quality Dashboard

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     DATA QUALITY DASHBOARD                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   OVERALL QUALITY SCORE: [██████████████████░░] 92%                     │
│                                                                          │
│   ┌─────────────┬─────────────┬─────────────┬─────────────┐             │
│   │ Completeness│  Accuracy   │ Consistency │  Uniqueness │             │
│   │    99%      │    95%      │    98%      │    100%     │             │
│   │   [PASS]    │   [PASS]    │   [PASS]    │   [PASS]    │             │
│   └─────────────┴─────────────┴─────────────┴─────────────┘             │
│                                                                          │
│   ENTITY STATUS:                                                         │
│   ● Customers     [████████░░] 85%  ⚠ 15 missing TIN                    │
│   ● Vendors       [█████████░] 90%  ⚠ 5 missing SWIFT                   │
│   ● Products      [██████████] 98%  ✓ All validated                     │
│   ● COA           [██████████] 100% ✓ All validated                     │
│   ● Employees     [█████████░] 95%  ⚠ 3 missing bank details            │
│   ● Stock         [██████████] 99%  ✓ All validated                     │
│                                                                          │
│   CRITICAL ISSUES: 0                                                     │
│   WARNINGS: 23                                                           │
│   READY FOR MIGRATION: [YES]                                             │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 11. VALIDATION SCRIPTS AND TOOLS

### 11.1 Tool Overview

| Tool | Purpose | Input | Output |
|------|---------|-------|--------|
| pre_load_validator.py | Pre-load validation | Excel/CSV | JSON report |
| import_validator.py | Import validation | DataFrame | JSON report |
| post_load_validator.py | Post-load validation | DB connection | JSON report |
| reconciliation_validator.py | Reconciliation | DB + Source | Excel report |
| deduplication_tool.py | Find duplicates | CSV | CSV |
| quality_dashboard.py | Generate dashboard | All reports | HTML |

### 11.2 Script Usage

```bash
# Pre-load validation
python pre_load_validator.py --template customers --file CUSTOMERS_EXCEL_20260815_v1.xlsx

# Import validation
python import_validator.py --entity customers --file customers_transformed.csv

# Post-load validation
python post_load_validator.py --db smart_distribution --check all

# Reconciliation
python reconciliation_validator.py --db smart_distribution --source-file source_totals.xlsx

# Deduplication
python deduplication_tool.py --entity customers --file customers.csv --threshold 85

# Quality dashboard
python quality_dashboard.py --reports-dir ./validation_reports/ --output dashboard.html
```

### 11.3 Configuration Files

```yaml
# validation_config.yaml

entities:
  customers:
    template: TPL-001_Customer_Master.xlsx
    required_columns:
      - customer_code
      - customer_name
      - customer_type
      - contact_person
      - mobile
      - credit_limit
      - area
      - block
    fields:
      customer_code:
        required: true
        unique: true
        max_length: 20
        pattern: "^CUST-[0-9]{3,}$"
      tin_number:
        required: false
        pattern: "^[0-9]{12}$"
      mobile:
        required: true
        pattern: "^01[3-9][0-9]{8}$"
      credit_limit:
        required: true
        type: numeric
        min: 0

  vendors:
    template: TPL-002_Vendor_Master.xlsx
    # ... similar configuration

quality_thresholds:
  completeness: 99
  accuracy: 95
  consistency: 99
  uniqueness: 100
  validity: 100
  overall_pass: 95
```

---

## 12. ERROR HANDLING PROCEDURES

### 12.1 Error Classification

| Error Type | Severity | Examples | Action |
|------------|----------|----------|--------|
| Critical | 1 | Missing mandatory field, Invalid FK | Must fix before import |
| Error | 2 | Format violation, Business rule fail | Should fix before import |
| Warning | 3 | Missing optional field, Data quality | Review and document |
| Info | 4 | Statistics, Recommendations | Note for reference |

### 12.2 Error Resolution Workflow

```
Step 1: Error Detection
    ↓
Step 2: Error Classification (Severity 1-4)
    ↓
Step 3: Error Assignment (to Data Steward)
    ↓
Step 4: Root Cause Analysis
    ↓
Step 5: Correction in Source
    ↓
Step 6: Re-validation
    ↓
Step 7: Documentation
    ↓
Step 8: Sign-off (if Severity 1-2)
```

### 12.3 Error Log Format

```json
{
  "error_id": "ERR-2026-001234",
  "timestamp": "2026-02-15T10:30:45Z",
  "entity": "customers",
  "file": "CUSTOMERS_EXCEL_20260215_v1.xlsx",
  "row": 45,
  "field": "tin_number",
  "value": "12345",
  "rule": "CUST-TIN-001",
  "severity": 2,
  "message": "TIN must be exactly 12 digits",
  "status": "open",
  "assigned_to": "Sales Manager",
  "resolution": null,
  "resolved_date": null
}
```

### 12.4 Escalation Matrix

| Severity | Resolution Time | First Contact | Escalation | Final Authority |
|----------|----------------|---------------|------------|-----------------|
| Critical | 4 hours | Data Steward | Migration Lead | Project Manager |
| Error | 24 hours | Data Steward | Migration Lead | Business Owner |
| Warning | 48 hours | Data Steward | - | Data Steward |
| Info | N/A | - | - | - |

---

## 13. VALIDATION REPORTS

### 13.1 Pre-Load Validation Report

```
=============================================================================
                    PRE-LOAD VALIDATION REPORT
=============================================================================
Template: TPL-001_Customer_Master.xlsx
File: CUSTOMERS_EXCEL_20260215_v1.xlsx
Validation Date: 2026-02-15 10:30:45
Validator: Migration Lead

-----------------------------------------------------------------------------
SUMMARY
-----------------------------------------------------------------------------
Total Records: 215
Passed: 198 (92.1%)
Failed: 17 (7.9%)
Warnings: 23

-----------------------------------------------------------------------------
CRITICAL ERRORS (Must Fix)
-----------------------------------------------------------------------------
Row  Field           Value           Rule            Message
-----------------------------------------------------------------------------
45   tin_number      12345           TIN-FORMAT      Must be 12 digits
67   mobile          +9801712345678  MOBILE-BD       Invalid BD format
89   customer_code   CUST-001        UNIQUE          Duplicate code
...

-----------------------------------------------------------------------------
WARNINGS (Review)
-----------------------------------------------------------------------------
Row  Field           Value           Rule            Message
-----------------------------------------------------------------------------
12   email           (empty)         COMPLETENESS    Email recommended
34   bin_number      (empty)         BUS-RULE        BIN for high credit
...

-----------------------------------------------------------------------------
STATISTICS
-----------------------------------------------------------------------------
Field               Populated   Empty     Invalid
-----------------------------------------------------------------------------
customer_code       215 (100%)  0 (0%)    3 (1.4%)
customer_name       215 (100%)  0 (0%)    0 (0%)
tin_number          180 (83.7%) 35 (16.3%) 5 (2.3%)
mobile              215 (100%)  0 (0%)    8 (3.7%)
email               178 (82.8%) 37 (17.2%) 2 (0.9%)
...

-----------------------------------------------------------------------------
RECOMMENDATION
-----------------------------------------------------------------------------
[ ] Fix 17 critical errors before proceeding
[ ] Review 23 warnings with Data Steward
[ ] Re-run validation after corrections

Report Generated: 2026-02-15 10:35:00
=============================================================================
```

### 13.2 Post-Load Validation Report

```
=============================================================================
                    POST-LOAD VALIDATION REPORT
=============================================================================
Database: smart_distribution_prod
Validation Date: 2026-02-20 14:00:00
Validator: QA Lead

-----------------------------------------------------------------------------
RECORD COUNT VALIDATION
-----------------------------------------------------------------------------
Entity              Expected    Actual      Difference  Status
-----------------------------------------------------------------------------
Customers           215         215         0           PASS
Vendors             108         108         0           PASS
Products            142         142         0           PASS
Chart of Accounts   235         235         0           PASS
Employees           62          62          0           PASS
Stock Lines         156         156         0           PASS

-----------------------------------------------------------------------------
CONSTRAINT VALIDATION
-----------------------------------------------------------------------------
Constraint              Table               Count   Status
-----------------------------------------------------------------------------
Unique Customer Code    res_partner         0       PASS
Unique Vendor Code      res_partner         0       PASS
Unique SKU              product_product     0       PASS
Unique Account Code     account_account     0       PASS
Valid Foreign Keys      All tables          0       PASS

-----------------------------------------------------------------------------
DATA INTEGRITY
-----------------------------------------------------------------------------
Check                   Result              Status
-----------------------------------------------------------------------------
All customers have area TRUE                PASS
All products have HS    TRUE                PASS
All employees have NID  TRUE                PASS
Trial Balance           Balanced            PASS

-----------------------------------------------------------------------------
OVERALL STATUS: PASS
-----------------------------------------------------------------------------
Report Generated: 2026-02-20 14:05:00
=============================================================================
```

---

## 14. SIGN-OFF REQUIREMENTS

### 14.1 Validation Sign-off Matrix

| Validation Layer | Sign-off Required | Sign-off Authority | Criteria |
|------------------|-------------------|-------------------|----------|
| Pre-Load | Yes | Data Steward | 0 critical errors |
| Import | Yes | Migration Lead | All rules passed |
| Post-Load | Yes | QA Lead | 100% count match |
| Reconciliation | Yes | Finance Director | All balances match |

### 14.2 Sign-off Form

```
=============================================================================
                    DATA VALIDATION SIGN-OFF FORM
=============================================================================

Entity: ____________________
Migration Phase: ____________________
Date: ____________________

VALIDATION SUMMARY
-----------------
Pre-Load Validation:    [ ] Passed  [ ] Failed
Import Validation:      [ ] Passed  [ ] Failed
Post-Load Validation:   [ ] Passed  [ ] Failed
Reconciliation:         [ ] Passed  [ ] Failed

QUALITY METRICS
---------------
Completeness: ____%
Accuracy: ____%
Consistency: ____%
Uniqueness: ____%
Overall Score: ____%

EXCEPTIONS NOTED
----------------
1. ________________________________________________
2. ________________________________________________
3. ________________________________________________

APPROVALS
---------
Data Steward: _________________________ Date: _________
Migration Lead: _______________________ Date: _________
QA Lead: _____________________________ Date: _________
Finance Director: _____________________ Date: _________

By signing above, we confirm that:
[ ] All validation rules have been executed
[ ] All critical errors have been resolved
[ ] All warnings have been reviewed and documented
[ ] Data quality meets the established thresholds
[ ] This data is approved for production migration

=============================================================================
```

---

## 15. APPENDICES

### 15.1 Appendix A: Validation Rule Reference

Complete list of all validation rules organized by entity:
- CUST-001 to CUST-050: Customer rules
- VEND-001 to VEND-030: Vendor rules
- PROD-001 to PROD-040: Product rules
- FIN-001 to FIN-025: Financial rules
- INV-001 to INV-020: Inventory rules
- EMP-001 to EMP-020: Employee rules

### 15.2 Appendix B: Error Code Reference

| Error Code | Description | Resolution |
|------------|-------------|------------|
| VAL-001 | Required field missing | Populate field |
| VAL-002 | Format validation failed | Correct format |
| VAL-003 | Reference not found | Create reference or correct |
| VAL-004 | Duplicate detected | Remove or merge |
| VAL-005 | Business rule violation | Review and correct |
| VAL-006 | Range validation failed | Adjust value |
| VAL-007 | Data type mismatch | Convert data type |

### 15.3 Appendix C: Glossary

| Term | Definition |
|------|------------|
| ETL | Extract, Transform, Load |
| FK | Foreign Key |
| Fuzzy Matching | Approximate string matching |
| Referential Integrity | Valid foreign key relationships |
| Reconciliation | Verification of totals match |
| Deduplication | Removal of duplicate records |
| Data Steward | Business owner of data domain |

### 15.4 Appendix D: Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Migration Lead | Initial release |

---

**END OF DOCUMENT**

---

**Document Approval**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Migration Lead | | | |
| QA Lead | | | |
| Technical Lead | | | |
| Project Manager | | | |
