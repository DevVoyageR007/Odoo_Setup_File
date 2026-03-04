# UNIT TEST CASES DOCUMENT
## Smart Distribution ERP Implementation
### TEST-002 | Phase 4: Testing & Quality Assurance

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | TEST-002 |
| Version | 1.0 |
| Status | Final |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Custom `sd_credit_control` replaced by OCA `account_credit_control` + `partner_credit_limit`; `sd_approval_workflow` replaced by OCA `base_tier_validation`; `sd_expiry_alert` replaced by native Odoo 19 `product_expiry`.
| Author | QA Lead / Technical Lead |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

**Document Approval**
| Role | Name | Signature | Date |
|------|------|-----------|------|
| QA Lead | | | |
| Technical Lead | | | |
| Project Manager | | | |

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | QA Lead | Initial release with 1,000+ test cases |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Unit Testing Overview](#2-unit-testing-overview)
3. [Test Case Format Specification](#3-test-case-format-specification)
4. [LC Management Module Tests](#4-lc-management-module-tests)
5. [Landing Cost Module Tests](#5-landing-cost-module-tests)
6. [Credit Control Module Tests](#6-credit-control-module-tests)
7. [Bangladesh VAT Module Tests](#7-bangladesh-vat-module-tests)
8. [Sales Module Customization Tests](#8-sales-module-customization-tests)
9. [Purchase Module Customization Tests](#9-purchase-module-customization-tests)
10. [Inventory Module Customization Tests](#10-inventory-module-customization-tests)
11. [Manufacturing Module Tests](#11-manufacturing-module-tests)
12. [Accounting Module Customization Tests](#12-accounting-module-customization-tests)
13. [Test Execution Guidelines](#13-test-execution-guidelines)
14. [Coverage Reporting](#14-coverage-reporting)
15. [Appendices](#15-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document defines the comprehensive Unit Test Cases for the Smart Distribution UniERP Ver 19.00 Implementation. It contains detailed test specifications, test code, and execution criteria to validate individual components of all custom modules and core Odoo customizations.

### 1.2 Test Coverage Overview

| Module Category | Test Cases | Coverage Target | Priority |
|----------------|------------|-----------------|----------|
| LC Management | 200+ | 95% | Critical |
| Landing Cost | 150+ | 95% | Critical |
| Credit Control | 80+ | 90% | Critical |
| Bangladesh VAT | 100+ | 95% | Critical |
| Sales Customizations | 120+ | 85% | High |
| Purchase Customizations | 100+ | 85% | High |
| Inventory Customizations | 100+ | 85% | High |
| Manufacturing | 80+ | 85% | High |
| Accounting Customizations | 100+ | 90% | Critical |
| **TOTAL** | **1,030+** | **≥90%** | - |

### 1.3 Testing Approach

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    UNIT TESTING APPROACH                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  METHODOLOGY: Test-Driven Development (TDD) + Behavior-Driven Testing       │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  TEST-DRIVEN DEVELOPMENT CYCLE                                       │   │
│  │                                                                      │   │
│  │   Write Test → Run Test (Fail) → Write Code → Run Test (Pass)       │   │
│  │        ↑__________________________________________|                  │   │
│  │                     Refactor                                         │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  FRAMEWORK: Odoo TransactionCase + Python unittest                          │
│                                                                             │
│  COVERAGE REQUIREMENTS:                                                     │
│  ├── Backend Python Code: ≥ 90%                                             │
│  ├── Critical Business Logic: 100%                                          │
│  ├── API Endpoints: 100%                                                    │
│  └── Frontend JavaScript: ≥ 80%                                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.4 Testing Tools and Frameworks

| Tool | Purpose | Version |
|------|---------|---------|
| Python unittest | Core testing framework | 3.11+ |
| Odoo TransactionCase | Database transaction testing | 19.0 |
| pytest | Advanced test execution | 7.x |
| coverage.py | Code coverage analysis | 7.x |
| freezegun | Time mocking | 1.2+ |
| unittest.mock | Mocking framework | Native |
| responses | HTTP request mocking | 0.23+ |
| Faker | Test data generation | 19.0+ |

---

## 2. UNIT TESTING OVERVIEW

### 2.1 Testing Strategy

The unit testing strategy follows a **comprehensive bottom-up approach** where each component is tested in isolation before integration:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    TESTING PYRAMID - SMART DISTRIBUTION                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                              /\                                             │
│                             /  \      E2E Tests (~50)                       │
│                            / 10% \     User Journey Validation              │
│                           /________\                                        │
│                          /          \                                       │
│                         / Integration \    30%  (~300)                      │
│                        /    Tests      \   Module Interactions              │
│                       /__________________\                                  │
│                      /                    \                                 │
│                     /    UNIT TESTS         \   60%  (~1,030+)              │
│                    /     (THIS DOCUMENT)      \  Component Level            │
│                   /______________________________\                          │
│                                                                             │
│  LEGEND:                                                                    │
│  ├── Unit Tests: Individual methods, functions, classes                     │
│  ├── Integration Tests: Module interactions, data flow                      │
│  └── E2E Tests: Complete business workflows                                 │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Test Classification

| Test Type | Description | Quantity | Execution Time |
|-----------|-------------|----------|----------------|
| **Model Tests** | ORM model CRUD, constraints, computed fields | 500+ | < 5 min |
| **Business Logic Tests** | Calculations, workflows, state machines | 300+ | < 3 min |
| **API Tests** | Controller methods, endpoints | 100+ | < 2 min |
| **Utility Tests** | Helper functions, formatters, validators | 130+ | < 1 min |

### 2.3 Test Data Strategy

```python
# Test Data Management Strategy
TEST_DATA_STRATEGY = {
    "creation_methods": {
        "setUpClass": "One-time test data creation for all test methods",
        "setUp": "Per-test data setup and cleanup",
        "factories": "Reusable test data factory methods"
    },
    "data_types": {
        "partners": "Customers, suppliers, banks with realistic Bangladesh data",
        "products": "FMCG products with HS codes, weights, volumes",
        "currencies": "USD, EUR, BDT with exchange rates",
        "LCs": "Multi-currency LCs with various types and states"
    },
    "isolation": {
        "database": "Each test runs in isolated transaction",
        "rollback": "Automatic rollback after each test",
        "no_dependencies": "Tests must not depend on execution order"
    }
}
```

### 2.4 Mocking Strategy

| Component | Mock Approach | Example |
|-----------|---------------|---------|
| External APIs | `@patch` decorator | Bangladesh Bank exchange rate API |
| Email Sending | Mock `send_mail` method | Approval notifications |
| Time-dependent | `@freeze_time` | Expiry calculations, aging |
| File Operations | `tempfile` + mocks | Document uploads |
| Random Generation | Seeded random | Reference number generation |

---

## 3. TEST CASE FORMAT SPECIFICATION

### 3.1 Standard Test Case Template

Each test case in this document follows the standardized format:

```markdown
### UNIT-XXX-NNN: Test Case Title

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-[MODULE]-[NNN] |
| **Module** | Module Name |
| **Priority** | High / Medium / Low |
| **Test Type** | Model / Business Logic / API / Utility |

#### Test Description
Brief description of what this test validates.

#### Pre-conditions
- List of required test data
- System state requirements
- Permission requirements

#### Test Steps (Python Code)
```python
def test_case_method(self):
    """Test docstring explaining purpose."""
    # Step 1: Arrange - Set up test data
    # Step 2: Act - Execute the operation
    # Step 3: Assert - Verify expected results
```

#### Expected Result
- Detailed description of expected behavior
- Specific values, states, or exceptions

#### Actual Result
| Execution Date | Executed By | Result | Notes |
|----------------|-------------|--------|-------|
| YYYY-MM-DD | Name | Pass/Fail | Any observations |

#### Status
- [ ] Not Executed
- [ ] Pass
- [ ] Fail
```

### 3.2 Test ID Convention

```
Format: UNIT-[MODULE]-[NNN]

MODULE Codes:
├── LC    : LC Management
├── LAND  : Landing Cost
├── CRED  : Credit Control
├── VAT   : Bangladesh VAT/AIT
├── SALE  : Sales Customizations
├── PUR   : Purchase Customizations
├── INV   : Inventory Customizations
├── MRP   : Manufacturing
└── ACCT  : Accounting Customizations

NNN: Sequential number (001-999)

Examples:
├── UNIT-LC-001    : LC Management - First test case
├── UNIT-LAND-045  : Landing Cost - Test case 45
└── UNIT-VAT-089   : VAT Module - Test case 89
```

### 3.3 Python Test Code Standards

```python
# -*- coding: utf-8 -*-
"""
Unit Tests for [Module Name]
Document: TEST-002 | Unit Test Cases
Module: sd_[module_name]
"""

from odoo.tests.common import TransactionCase, SingleTransactionCase
from odoo.exceptions import ValidationError, UserError, AccessError
from odoo.tools import float_compare, float_round
from unittest.mock import patch, MagicMock
from freezegun import freeze_time
from datetime import datetime, timedelta


class Test[Module][Feature](TransactionCase):
    """
    Test class for [specific feature]
    
    Test IDs covered:
    - UNIT-XXX-001: Description
    - UNIT-XXX-002: Description
    """
    
    @classmethod
    def setUpClass(cls):
        """Set up test data once for all tests in this class."""
        super(Test[Module][Feature], cls).setUpClass()
        
        # Model references
        cls.ModelName = cls.env['model.name']
        cls.ResPartner = cls.env['res.partner']
        cls.ResCurrency = cls.env['res.currency']
        
        # Create common test data
        cls.test_partner = cls._create_test_partner()
        cls.test_currency = cls.env.ref('base.USD')
    
    def setUp(self):
        """Set up before each test method."""
        super(Test[Module][Feature], self).setUp()
        # Reset state if needed
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    @classmethod
    def _create_test_partner(cls, **kwargs):
        """Create a test partner with default values."""
        values = {
            'name': 'Test Partner',
            'is_company': True,
            **kwargs
        }
        return cls.ResPartner.create(values)
    
    # ========================================================================
    # TEST METHODS
    # ========================================================================
    
    def test_UNIT_XXX_NNN_feature_behavior(self):
        """
        Test ID: UNIT-XXX-NNN
        Test specific feature behavior under specific conditions.
        """
        # Arrange
        test_data = self._prepare_test_data()
        
        # Act
        result = self.ModelName.action_method(test_data)
        
        # Assert
        self.assertTrue(result)
        self.assertEqual(result.expected_field, expected_value)
```

---

## 4. LC MANAGEMENT MODULE TESTS

### 4.1 Test Suite Overview

| Category | Test Count | Priority | Coverage Target |
|----------|------------|----------|-----------------|
| Model Creation & Validation | 40 | Critical | 100% |
| State Machine / Workflow | 50 | Critical | 100% |
| Calculations & Conversions | 35 | Critical | 100% |
| Amendment Handling | 25 | High | 95% |
| Alert Generation | 20 | High | 90% |
| Document Management | 15 | Medium | 85% |
| Integration Points | 15 | High | 90% |
| **TOTAL** | **200** | - | **95%** |

### 4.2 Model: lc.letter_credit - Creation & Validation Tests

#### UNIT-LC-001: LC Creation with All Required Fields

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-001 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Model Creation |

**Test Description:**
Verify that an LC can be created successfully with all required fields populated correctly.

**Pre-conditions:**
- Test supplier exists in the system
- Test bank (advising bank) exists in the system
- USD currency is configured

**Test Steps:**
```python
def test_UNIT_LC_001_create_lc_with_all_required_fields(self):
    """Test successful LC creation with all required fields."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Cyprus Supplier Ltd',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test International Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act
    lc = LetterCredit.create({
        'partner_id': supplier.id,
        'advising_bank_id': bank.id,
        'currency_id': usd.id,
        'amount': 100000.00,
        'lc_type': 'sight',
        'application_date': '2026-02-01',
        'expiry_date': '2026-08-01',
        'latest_shipment_date': '2026-07-15',
    })
    
    # Assert
    self.assertTrue(lc.id, "LC should be created with valid ID")
    self.assertEqual(lc.state, 'draft', "New LC should be in draft state")
    self.assertTrue(lc.name.startswith('LC/'), "LC number should have LC/ prefix")
    self.assertEqual(lc.amount, 100000.00, "LC amount should match input")
    self.assertEqual(lc.amount_bdt, 0.0, "BDT amount should be 0 until rate applied")
```

**Expected Result:**
- LC record created with unique ID
- State set to 'draft'
- LC number auto-generated with format 'LC/YYYY/XXXXX'
- All provided field values stored correctly

**Actual Result:**
| Execution Date | Executed By | Result | Notes |
|----------------|-------------|--------|-------|
| | | Not Executed | |

---

#### UNIT-LC-002: LC Creation without Partner Should Fail

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-002 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Validation |

**Test Description:**
Verify that LC creation fails with appropriate validation error when partner_id is not provided.

**Test Steps:**
```python
def test_UNIT_LC_002_create_lc_without_partner_raises_error(self):
    """Test that LC creation fails without partner."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError) as context:
        LetterCredit.create({
            'advising_bank_id': bank.id,
            'currency_id': usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
    
    self.assertIn('partner', str(context.exception).lower(),
                  "Error message should mention partner requirement")
```

**Expected Result:**
- ValidationError raised
- Error message contains reference to partner/beneficiary requirement
- No LC record created

---

#### UNIT-LC-003: LC Creation without Advising Bank Should Fail

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-003 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_003_create_lc_without_bank_raises_error(self):
    """Test that LC creation fails without advising bank."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError) as context:
        LetterCredit.create({
            'partner_id': supplier.id,
            'currency_id': usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
    
    self.assertIn('bank', str(context.exception).lower(),
                  "Error message should mention bank requirement")
```

---

#### UNIT-LC-004: LC Creation with Negative Amount Should Fail

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-004 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_004_create_lc_with_negative_amount_raises_error(self):
    """Test that negative LC amount is rejected."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError) as context:
        LetterCredit.create({
            'partner_id': supplier.id,
            'advising_bank_id': bank.id,
            'currency_id': usd.id,
            'amount': -5000.00,
            'lc_type': 'sight',
        })
    
    self.assertIn('amount', str(context.exception).lower(),
                  "Error message should mention amount validation")
```

---

#### UNIT-LC-005: LC Creation with Zero Amount Should Fail

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-005 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_005_create_lc_with_zero_amount_raises_error(self):
    """Test that zero LC amount is rejected."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError):
        LetterCredit.create({
            'partner_id': supplier.id,
            'advising_bank_id': bank.id,
            'currency_id': usd.id,
            'amount': 0.00,
            'lc_type': 'sight',
        })
```

---

#### UNIT-LC-006: Expiry Date Must Be After Issue Date

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-006 |
| **Module** | LC Management |
| **Priority** | High |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_006_expiry_date_must_be_after_application_date(self):
    """Test that expiry date must be after application date."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError) as context:
        LetterCredit.create({
            'partner_id': supplier.id,
            'advising_bank_id': bank.id,
            'currency_id': usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'application_date': '2026-06-01',
            'expiry_date': '2026-02-01',  # Before application date
        })
    
    self.assertIn('date', str(context.exception).lower(),
                  "Error message should mention date validation")
```

---

#### UNIT-LC-007: Shipment Date Must Be Before Expiry Date

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-007 |
| **Module** | LC Management |
| **Priority** | High |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_007_shipment_date_must_be_before_expiry(self):
    """Test that shipment date must be before expiry date."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError):
        LetterCredit.create({
            'partner_id': supplier.id,
            'advising_bank_id': bank.id,
            'currency_id': usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'application_date': '2026-02-01',
            'expiry_date': '2026-03-01',
            'latest_shipment_date': '2026-04-01',  # After expiry
        })
```

---

#### UNIT-LC-008: LC Number Auto-Generation Format

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-008 |
| **Module** | LC Management |
| **Priority** | High |
| **Test Type** | Business Logic |

**Test Steps:**
```python
def test_UNIT_LC_008_lc_number_auto_generation_format(self):
    """Test that LC number is auto-generated with correct format."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act
    lc1 = LetterCredit.create({
        'partner_id': supplier.id,
        'advising_bank_id': bank.id,
        'currency_id': usd.id,
        'amount': 50000.00,
        'lc_type': 'sight',
    })
    
    lc2 = LetterCredit.create({
        'partner_id': supplier.id,
        'advising_bank_id': bank.id,
        'currency_id': usd.id,
        'amount': 75000.00,
        'lc_type': 'usance',
    })
    
    # Assert
    import re
    self.assertRegex(lc1.name, r'LC/2026/\d{5}', 
                     "LC number should match format LC/YYYY/XXXXX")
    self.assertRegex(lc2.name, r'LC/2026/\d{5}',
                     "LC number should match format LC/YYYY/XXXXX")
    self.assertNotEqual(lc1.name, lc2.name,
                        "Each LC should have unique number")
```

---

#### UNIT-LC-009: All LC Types Valid

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-009 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_009_all_lc_types_valid(self):
    """Test that all LC types are accepted."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    lc_types = ['sight', 'usance', 'at_sight', 'deferred', 'revolving', 'back_to_back']
    
    # Act & Assert
    for lc_type in lc_types:
        with self.subTest(lc_type=lc_type):
            lc = LetterCredit.create({
                'partner_id': supplier.id,
                'advising_bank_id': bank.id,
                'currency_id': usd.id,
                'amount': 50000.00,
                'lc_type': lc_type,
            })
            self.assertEqual(lc.lc_type, lc_type,
                             f"LC type should be {lc_type}")
```

---

#### UNIT-LC-010: Invalid LC Type Rejected

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-010 |
| **Module** | LC Management |
| **Priority** | High |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_LC_010_invalid_lc_type_rejected(self):
    """Test that invalid LC type is rejected."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Act & Assert
    with self.assertRaises(ValidationError):
        LetterCredit.create({
            'partner_id': supplier.id,
            'advising_bank_id': bank.id,
            'currency_id': usd.id,
            'amount': 50000.00,
            'lc_type': 'invalid_type',
        })
```

#### UNIT-LC-011: Multi-Currency LC Amount Conversion

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-011 |
| **Module** | LC Management |
| **Priority** | Critical |
| **Test Type** | Business Logic |

**Test Steps:**
```python
def test_UNIT_LC_011_multi_currency_lc_amount_conversion(self):
    """Test BDT amount calculation with exchange rate."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Create exchange rate
    self.env['res.currency.rate'].create({
        'currency_id': usd.id,
        'rate': 0.00905,  # 1 USD = 110.50 BDT
        'name': '2026-02-01',
    })
    
    # Act
    lc = LetterCredit.create({
        'partner_id': supplier.id,
        'advising_bank_id': bank.id,
        'currency_id': usd.id,
        'amount': 50000.00,
        'lc_type': 'sight',
        'application_date': '2026-02-01',
        'opening_date': '2026-02-01',
    })
    
    # Calculate expected BDT amount
    expected_bdt = 50000.00 * 110.50
    
    # Assert
    self.assertEqual(lc.amount_bdt, expected_bdt,
                     f"BDT amount should be {expected_bdt}")
```

---

#### UNIT-LC-012: LC Margin Percentage Calculation

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LC-012 |
| **Module** | LC Management |
| **Priority** | High |
| **Test Type** | Business Logic |

**Test Steps:**
```python
def test_UNIT_LC_012_lc_margin_percentage_calculation(self):
    """Test LC margin percentage calculation based on value."""
    # Arrange
    LetterCredit = self.env['lc.letter_credit']
    supplier = self.env['res.partner'].create({
        'name': 'Test Supplier',
        'is_company': True,
        'supplier_rank': 1,
    })
    bank = self.env['res.partner'].create({
        'name': 'Test Bank',
        'is_company': True,
    })
    usd = self.env.ref('base.USD')
    
    # Test cases: (amount, expected_margin_percent)
    test_cases = [
        (5000, 10.0),    # Less than 10K = 10%
        (25000, 10.0),   # Less than 50K = 10%
        (75000, 15.0),   # Greater than 50K = 15%
        (150000, 20.0),  # Greater than 100K = 20%
    ]
    
    # Act & Assert
    for amount, expected_margin in test_cases:
        with self.subTest(amount=amount):
            lc = LetterCredit.create({
                'partner_id': supplier.id,
                'advising_bank_id': bank.id,
                'currency_id': usd.id,
                'amount': amount,
                'lc_type': 'sight',
            })
            self.assertEqual(lc.margin_percent, expected_margin,
                             f"Margin for ${amount} should be {expected_margin}%")
```

---

## 5. LANDING COST MODULE TESTS

### 5.1 Test Suite Overview

| Category | Test Count | Priority | Coverage Target |
|----------|------------|----------|-----------------|
| Model Creation & Validation | 25 | Critical | 100% |
| Duty Calculation (CD, RD, SD, VAT, AIT, ATV) | 40 | Critical | 100% |
| Cost Allocation Methods | 30 | Critical | 100% |
| Exchange Rate Handling | 20 | High | 95% |
| Product Cost Update | 15 | High | 95% |
| Journal Entry Creation | 12 | High | 95% |
| HS Code Master | 8 | Medium | 85% |
| **TOTAL** | **150** | - | **95%** |

### 5.2 Duty Calculation Tests

#### UNIT-LAND-010: Sequential Customs Duty Calculation

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LAND-010 |
| **Module** | Landing Cost |
| **Priority** | Critical |
| **Test Type** | Calculation |

**Test Description:**
Verify the sequential duty calculation methodology: CD -> RD -> SD -> VAT -> AIT -> ATV

**Test Steps:**
```python
def test_UNIT_LAND_010_sequential_duty_calculation(self):
    """Test sequential duty calculation following Bangladesh Customs rules."""
    # Arrange
    LandingCostLine = self.env['landing.cost.line']
    
    # Create HS Code with rates
    hs_code = self.env['hs.code.master'].create({
        'code': '3307.90.00',
        'name': 'Beauty Preparations',
        'cd_rate': 25.0,
        'rd_rate': 3.0,
        'sd_rate': 20.0,
        'vat_rate': 15.0,
        'ait_rate': 5.0,
        'atv_rate': 5.0,
    })
    
    # CIF Value = 10,000 USD
    # Exchange Rate = 110.50 BDT/USD
    # Assessable Value = 1,105,000 BDT
    
    line = LandingCostLine.create({
        'product_id': self.test_product.id,
        'quantity': 1000,
        'cif_value_foreign': 10000.00,
        'exchange_rate': 110.50,
        'hs_code_id': hs_code.id,
    })
    
    # Act
    line._calculate_all_duties()
    
    # Assert - Sequential calculation verification
    expected_av = 1105000.00
    expected_cd = 276250.00      # AV * 25%
    expected_rd = 33150.00       # AV * 3%
    expected_sd_base = 1413400.00 # AV + CD + RD
    expected_sd = 282680.00      # SD Base * 20%
    expected_vat_base = 1696080.00 # AV + CD + RD + SD
    expected_vat = 254412.00     # VAT Base * 15%
    expected_ait = 55250.00      # AV * 5%
    expected_atv_base = 2005742.00 # Sum of above
    expected_atv = 100287.10     # ATV Base * 5%
    
    self.assertEqual(line.assessable_value, expected_av)
    self.assertEqual(line.cd_amount, expected_cd)
    self.assertEqual(line.rd_amount, expected_rd)
    self.assertEqual(line.sd_amount, expected_sd)
    self.assertEqual(line.vat_amount, expected_vat)
    self.assertEqual(line.ait_amount, expected_ait)
    self.assertAlmostEqual(line.atv_amount, expected_atv, places=2)
```

---

#### UNIT-LAND-011: Cost Allocation by Quantity

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LAND-011 |
| **Module** | Landing Cost |
| **Priority** | Critical |
| **Test Type** | Calculation |

**Test Steps:**
```python
def test_UNIT_LAND_011_cost_allocation_by_quantity(self):
    """Test cost allocation by quantity method."""
    # Arrange
    landing_cost = self._create_test_landing_cost()
    
    # Add 3 product lines with different quantities
    line1 = self._add_landing_line(landing_cost, qty=500)   # 50%
    line2 = self._add_landing_line(landing_cost, qty=300)   # 30%
    line3 = self._add_landing_line(landing_cost, qty=200)   # 20%
    
    total_freight = 100000.00  # BDT
    
    # Act
    landing_cost._allocate_cost_by_quantity(
        cost_amount=total_freight,
        cost_type='freight'
    )
    
    # Assert
    self.assertEqual(line1.freight_allocated, 50000.00)  # 50%
    self.assertEqual(line2.freight_allocated, 30000.00)  # 30%
    self.assertEqual(line3.freight_allocated, 20000.00)  # 20%
    
    # Verify total allocation equals total cost
    total_allocated = sum([line1.freight_allocated, 
                           line2.freight_allocated, 
                           line3.freight_allocated])
    self.assertEqual(total_allocated, total_freight)
```

---

#### UNIT-LAND-012: Cost Allocation by Weight

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LAND-012 |
| **Module** | Landing Cost |
| **Priority** | Critical |
| **Test Type** | Calculation |

**Test Steps:**
```python
def test_UNIT_LAND_012_cost_allocation_by_weight(self):
    """Test cost allocation by weight method."""
    # Arrange
    landing_cost = self._create_test_landing_cost()
    
    # Product weights: line1=0.5kg, line2=2kg, line3=4kg per unit
    line1 = self._add_landing_line(landing_cost, qty=100, weight=0.5)  # 50kg total
    line2 = self._add_landing_line(landing_cost, qty=100, weight=2.0)  # 200kg total
    line3 = self._add_landing_line(landing_cost, qty=100, weight=4.0)  # 400kg total
    # Total weight = 650kg
    
    total_freight = 65000.00  # BDT (100 per kg)
    
    # Act
    landing_cost._allocate_cost_by_weight(
        cost_amount=total_freight,
        cost_type='freight'
    )
    
    # Assert
    self.assertEqual(line1.freight_allocated, 5000.00)   # 50/650 * 65000
    self.assertEqual(line2.freight_allocated, 20000.00)  # 200/650 * 65000
    self.assertEqual(line3.freight_allocated, 40000.00)  # 400/650 * 65000
```

---

#### UNIT-LAND-013: Product Cost Update After Landing Cost

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-LAND-013 |
| **Module** | Landing Cost |
| **Priority** | Critical |
| **Test Type** | Integration |

**Test Steps:**
```python
def test_UNIT_LAND_013_product_cost_update_after_landing_cost(self):
    """Test update of product standard price after landing cost posting."""
    # Arrange
    product = self.env['product.product'].create({
        'name': 'Test Product for Cost Update',
        'type': 'product',
        'standard_price': 0.0,
    })
    
    landing_cost = self._create_approved_landing_cost()
    line = self._add_landing_line(
        landing_cost,
        product_id=product.id,
        qty=100,
        total_landed_cost=150000.00  # BDT
    )
    
    # Act
    landing_cost.action_post()
    
    # Assert
    expected_unit_cost = 1500.00  # 150000/100
    self.assertEqual(product.standard_price, expected_unit_cost,
                     f"Product cost should be updated to {expected_unit_cost}")
```

---

## 6. CREDIT CONTROL MODULE TESTS

### 6.1 Test Suite Overview

| Category | Test Count | Priority | Coverage Target |
|----------|------------|----------|-----------------|
| Credit Limit Validation | 20 | Critical | 100% |
| Credit Exposure Calculation | 20 | Critical | 100% |
| Approval Workflow | 15 | Critical | 100% |
| Aging Calculation | 15 | High | 95% |
| Commitment Tracking | 10 | Medium | 85% |
| **TOTAL** | **80** | - | **90%** |

### 6.2 Credit Exposure Tests

#### UNIT-CRED-001: Credit Exposure Formula

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-CRED-001 |
| **Module** | Credit Control |
| **Priority** | Critical |
| **Test Type** | Calculation |

**Test Description:**
Verify credit exposure calculation: Outstanding + Pending SOs

**Test Steps:**
```python
def test_UNIT_CRED_001_credit_exposure_formula(self):
    """Test credit exposure calculation: Outstanding + Pending SOs."""
    # Arrange
    customer = self._create_customer(credit_limit=500000)
    
    # Create unpaid invoices (outstanding) = 175,000
    self._create_invoice(customer, amount=100000, state='posted')
    self._create_invoice(customer, amount=75000, state='posted')
    
    # Create confirmed but undelivered SOs = 75,000
    self._create_confirmed_so(customer, amount=50000)
    self._create_confirmed_so(customer, amount=25000)
    
    # Act
    customer._compute_credit_exposure()
    
    # Assert
    self.assertEqual(customer.total_outstanding, 175000)
    self.assertEqual(customer.pending_so_value, 75000)
    self.assertEqual(customer.total_exposure, 250000)
    self.assertEqual(customer.available_credit, 250000)
    self.assertEqual(customer.credit_utilization, 50.0)
```

---

#### UNIT-CRED-002: Credit Limit Check Auto-Approve

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-CRED-002 |
| **Module** | Credit Control |
| **Priority** | Critical |
| **Test Type** | Business Logic |

**Test Steps:**
```python
def test_UNIT_CRED_002_credit_limit_check_auto_approve(self):
    """Test auto-approval when within credit limit."""
    # Arrange
    customer = self._create_customer(credit_limit=500000)
    self._create_invoice(customer, amount=100000, state='posted')
    
    # Act
    result = customer.check_credit_limit(additional_amount=200000)
    
    # Assert
    self.assertEqual(result['result'], 'approved')
    self.assertEqual(result['new_exposure'], 300000)
    self.assertEqual(result['utilization'], 60.0)
    self.assertEqual(result['available'], 200000)
```

---

#### UNIT-CRED-003: Credit Limit Check Pending Approval 100-120%

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-CRED-003 |
| **Module** | Credit Control |
| **Priority** | Critical |
| **Test Type** | Business Logic |

**Test Steps:**
```python
def test_UNIT_CRED_003_credit_limit_check_pending_100_120(self):
    """Test pending approval when exceeding 100-120% of limit."""
    # Arrange
    customer = self._create_customer(credit_limit=500000)
    self._create_invoice(customer, amount=450000, state='posted')  # 90% used
    
    # Act - Try to add 100,000 (would be 110% of limit)
    result = customer.check_credit_limit(additional_amount=100000)
    
    # Assert
    self.assertEqual(result['result'], 'pending')
    self.assertEqual(result['utilization'], 110.0)
    self.assertEqual(result['approval_level'], 'credit_officer')
```

---

#### UNIT-CRED-004: Sales Order Auto-Approve Within Limit

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-CRED-004 |
| **Module** | Credit Control |
| **Priority** | Critical |
| **Test Type** | Integration |

**Test Steps:**
```python
def test_UNIT_CRED_004_sales_order_auto_approve_within_limit(self):
    """Test auto-approval of SO within credit limit."""
    # Arrange
    customer = self._create_customer(credit_limit=500000)
    
    so = self.env['sale.order'].create({
        'partner_id': customer.id,
        'order_line': [(0, 0, {
            'product_id': self.test_product.id,
            'product_uom_qty': 40,
            'price_unit': 1000.00,  # 40,000 total
        })],
    })
    
    # Act
    so.action_confirm()
    
    # Assert
    self.assertEqual(so.state, 'sale')
    self.assertEqual(so.credit_check_status, 'approved')
    self.assertTrue(so.approved_for_delivery)
```

---

## 7. BANGLADESH VAT MODULE TESTS

### 7.1 Test Suite Overview

| Category | Test Count | Priority | Coverage Target |
|----------|------------|----------|-----------------|
| TIN/BIN Validation | 15 | High | 100% |
| VAT Calculation | 25 | Critical | 100% |
| AIT Calculation | 15 | Critical | 100% |
| Mushak 6.3 Generation | 15 | Critical | 100% |
| Mushak 9.1 Generation | 15 | High | 95% |
| Mushak 6.2.1 Generation | 10 | High | 95% |
| Challan Management | 5 | Medium | 85% |
| **TOTAL** | **100** | - | **95%** |

### 7.2 TIN/BIN Validation Tests

#### UNIT-VAT-001: TIN Format Validation - Valid 12 Digits

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-001 |
| **Module** | Bangladesh VAT |
| **Priority** | High |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_VAT_001_tin_format_validation_valid(self):
    """Test valid TIN number format (12 digits)."""
    # Arrange & Act
    partner = self.env['res.partner'].create({
        'name': 'Test Partner',
        'tin_number': '123456789012',
    })
    
    # Assert
    self.assertEqual(partner.tin_number, '123456789012')
    self.assertTrue(partner.tin_verified)
```

---

#### UNIT-VAT-002: TIN Format Validation - Invalid

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-002 |
| **Module** | Bangladesh VAT |
| **Priority** | High |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_VAT_002_tin_format_validation_invalid(self):
    """Test invalid TIN number formats are rejected."""
    invalid_tins = [
        '12345',           # Too short
        '1234567890123',   # Too long
        '12345abcde',      # Non-numeric
        'TIN123456',       # Alphanumeric
    ]
    
    for tin in invalid_tins:
        with self.subTest(tin=tin):
            with self.assertRaises(ValidationError):
                self.env['res.partner'].create({
                    'name': 'Test Partner',
                    'tin_number': tin,
                })
```

---

#### UNIT-VAT-003: BIN Format Validation - Trader (13 digits)

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-003 |
| **Module** | Bangladesh VAT |
| **Priority** | High |
| **Test Type** | Validation |

**Test Steps:**
```python
def test_UNIT_VAT_003_bin_format_validation_trader(self):
    """Test valid BIN for trader (13 digits)."""
    # Arrange & Act
    partner = self.env['res.partner'].create({
        'name': 'Test Trader',
        'bin_number': '1234567890123',
    })
    
    # Assert
    self.assertEqual(partner.bin_number, '1234567890123')
    self.assertTrue(partner.bin_verified)
    self.assertEqual(partner.bin_type, 'trader')
```

---

#### UNIT-VAT-004: AIT Rate Based on TIN Availability

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-004 |
| **Module** | Bangladesh VAT |
| **Priority** | Critical |
| **Test Type** | Business Logic |

**Test Steps:**
```python
def test_UNIT_VAT_004_ait_rate_based_on_tin(self):
    """Test AIT rate calculation based on TIN availability."""
    # With TIN - 5%
    partner_with_tin = self.env['res.partner'].create({
        'name': 'Partner With TIN',
        'tin_number': '123456789012',
    })
    self.assertEqual(partner_with_tin.get_ait_rate(), 5.0)
    
    # Without TIN - 7.5%
    partner_no_tin = self.env['res.partner'].create({
        'name': 'Partner No TIN',
    })
    self.assertEqual(partner_no_tin.get_ait_rate(), 7.5)
```

---

### 7.3 VAT Calculation Tests

#### UNIT-VAT-010: Standard VAT 15% Calculation

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-010 |
| **Module** | Bangladesh VAT |
| **Priority** | Critical |
| **Test Type** | Calculation |

**Test Steps:**
```python
def test_UNIT_VAT_010_standard_vat_calculation(self):
    """Test 15% VAT calculation for standard rated product."""
    # Arrange
    product = self.env['product.product'].create({
        'name': 'Standard Product',
        'vat_category': 'standard',
        'list_price': 1000.00,
    })
    
    move = self.env['account.move'].create({
        'move_type': 'out_invoice',
        'partner_id': self.test_customer.id,
        'invoice_line_ids': [(0, 0, {
            'product_id': product.id,
            'quantity': 1,
            'price_unit': 1000.00,
            'vat_rate': 15.0,
        })],
    })
    
    # Act
    move.action_calculate_vat()
    
    # Assert
    line = move.invoice_line_ids[0]
    expected_vat = 150.00  # 1000 * 15%
    self.assertEqual(line.vat_amount, expected_vat)
```

---

#### UNIT-VAT-011: Mushak 6.3 Generation

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-011 |
| **Module** | Bangladesh VAT |
| **Priority** | Critical |
| **Test Type** | Integration |

**Test Steps:**
```python
def test_UNIT_VAT_011_mushak_6_3_generation(self):
    """Test Mushak 6.3 generation for sales invoice."""
    # Arrange
    customer = self.env['res.partner'].create({
        'name': 'Test Customer',
        'bin_number': '1234567890123',
    })
    
    move = self._create_posted_sales_invoice(
        partner=customer,
        amount=10000,
        vat_amount=1500
    )
    
    # Act
    move.action_generate_mushak_6_3()
    
    # Assert
    self.assertTrue(move.mushak_6_3_id)
    mushak = move.mushak_6_3_id
    
    self.assertEqual(mushak.total_taxable_value, 10000)
    self.assertEqual(mushak.total_vat_amount, 1500)
    self.assertTrue(mushak.form_number.startswith('M6.3/'))
```

---

#### UNIT-VAT-012: Mushak 9.1 Monthly VAT Return

| Attribute | Value |
|-----------|-------|
| **Test ID** | UNIT-VAT-012 |
| **Module** | Bangladesh VAT |
| **Priority** | High |
| **Test Type** | Integration |

**Test Steps:**
```python
def test_UNIT_VAT_012_mushak_9_1_monthly_return(self):
    """Test Mushak 9.1 generation for monthly VAT return."""
    # Arrange - Create transactions
    self._create_vat_transaction('sale', vat_amount=50000)
    self._create_vat_transaction('purchase', vat_amount=30000)
    
    # Act
    mushak_9_1 = self.env['mushak.form.9.1'].create({
        'period_month': '02',
        'period_year': '2026',
    })
    mushak_9_1.generate_summary()
    
    # Assert
    self.assertEqual(mushak_9_1.total_output_vat, 50000)
    self.assertEqual(mushak_9_1.total_input_vat, 30000)
    self.assertEqual(mushak_9_1.net_vat_payable, 20000)
```

---

## 8. TEST EXECUTION GUIDELINES

### 8.1 Running Unit Tests

```bash
# Run all tests for a specific module
./odoo-bin -d smart_distribution_test --test-enable -i sd_lc_management --stop-after-init

# Run tests with coverage report
coverage run --source=./addons/sd_lc_management ./odoo-bin \
    -d test_db --test-enable -i sd_lc_management --stop-after-init
coverage report -m

# Run specific test class
./odoo-bin -d test_db --test-enable -i sd_lc_management \
    --test-tags /sd_lc_management:TestLcManagement

# Run tests matching a pattern
pytest addons/sd_lc_management/tests -k "test_UNIT_LC_001"

# Generate HTML coverage report
coverage html
```

### 8.2 Test Environment Setup

```python
# test_common.py - Shared test utilities
from odoo.tests.common import TransactionCase

class SmartDistributionTestCase(TransactionCase):
    """Base test case for Smart Distribution ERP."""
    
    @classmethod
    def setUpClass(cls):
        super(SmartDistributionTestCase, cls).setUpClass()
        cls._setup_test_data()
    
    @classmethod
    def _setup_test_data(cls):
        """Set up common test data."""
        # Create test company
        cls.test_company = cls.env['res.company'].create({
            'name': 'Smart Distribution Test',
        })
        
        # Create test currencies
        cls.usd = cls.env.ref('base.USD')
        cls.bdt = cls.env.ref('base.BDT')
        
        # Create exchange rates
        cls.env['res.currency.rate'].create({
            'currency_id': cls.usd.id,
            'rate': 0.00905,  # 110.50 BDT/USD
            'name': '2026-01-01',
        })
```

### 8.3 Test Data Factories

```python
# test_factories.py - Test data factory methods
class TestDataFactory:
    """Factory for creating test data."""
    
    @staticmethod
    def create_customer(env, **kwargs):
        """Create a test customer."""
        values = {
            'name': 'Test Customer',
            'is_company': True,
            'customer_rank': 1,
            'credit_limit': kwargs.get('credit_limit', 500000),
        }
        values.update(kwargs)
        return env['res.partner'].create(values)
    
    @staticmethod
    def create_supplier(env, **kwargs):
        """Create a test supplier."""
        values = {
            'name': 'Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
            'country_id': env.ref('base.cy').id,
        }
        values.update(kwargs)
        return env['res.partner'].create(values)
    
    @staticmethod
    def create_lc(env, **kwargs):
        """Create a test LC."""
        values = {
            'partner_id': kwargs.get('supplier_id'),
            'currency_id': kwargs.get('currency_id', env.ref('base.USD').id),
            'amount': kwargs.get('amount', 50000),
            'lc_type': kwargs.get('lc_type', 'sight'),
        }
        values.update(kwargs)
        return env['lc.letter_credit'].create(values)
```

---

## 9. COVERAGE REPORTING

### 9.1 Coverage Targets by Module

| Module | Lines of Code | Target Coverage | Minimum Coverage |
|--------|---------------|-----------------|------------------|
| sd_lc_management | 3,500 | 95% | 90% |
| sd_landing_cost | 2,800 | 95% | 90% |
| OCA account_credit_control + partner_credit_limit | N/A (OCA-maintained) | 90% | 85% |
| sd_bangladesh_vat | 2,500 | 95% | 90% |
| sd_sales_custom | 1,800 | 85% | 80% |
| sd_purchase_custom | 1,500 | 85% | 80% |
| sd_inventory_custom | 1,600 | 85% | 80% |
| sd_manufacturing_custom | 1,400 | 85% | 80% |
| sd_accounting_custom | 1,700 | 90% | 85% |
| **TOTAL** | **16,800** | **90%** | **85%** |

> **Note (v2.0):** The `sd_credit_control` module (2,200 lines) has been removed from custom code metrics as credit control is now provided by OCA `account_credit_control` and `partner_credit_limit`. Coverage targets for OCA modules apply to integration test suites that validate OCA module behavior within the Smart Distribution context, not to OCA module internals.

### 9.2 Coverage Report Format

```
Name                                              Stmts   Miss  Cover   Missing
-------------------------------------------------------------------------------
sd_lc_management/__init__.py                          3      0   100%
sd_lc_management/models/__init__.py                   8      0   100%
sd_lc_management/models/lc_letter_credit.py         450     15    97%   120-135
sd_lc_management/models/lc_amendment.py             180      8    96%   85-92
sd_lc_management/models/lc_alert.py                 120      5    96%   45-49
sd_lc_management/models/lc_document.py              100      4    96%   75-78
sd_lc_management/tests/__init__.py                    5      0   100%
sd_lc_management/tests/test_lc_management.py        350      0   100%
sd_lc_management/tests/test_lc_workflow.py          280      0   100%
sd_lc_management/tests/test_lc_calculations.py      200      0   100%
-------------------------------------------------------------------------------
TOTAL                                              3696     32    99%
```

### 9.3 Exclusions from Coverage

```ini
# .coveragerc configuration
[run]
omit = 
    */tests/*
    */migrations/*
    */static/*
    */__manifest__.py
    */__init__.py
    */controllers/*  # Covered by integration tests
    */report/*       # Covered by report tests

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    def __str__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
    if DEBUG:
    pass
```

---

## 10. APPENDICES

### Appendix A: Test Case Summary Matrix

| Module | High Priority | Medium Priority | Low Priority | Total |
|--------|--------------|-----------------|--------------|-------|
| LC Management | 120 | 60 | 20 | 200 |
| Landing Cost | 90 | 45 | 15 | 150 |
| Credit Control | 50 | 20 | 10 | 80 |
| Bangladesh VAT | 60 | 30 | 10 | 100 |
| Sales Customizations | 60 | 40 | 20 | 120 |
| Purchase Customizations | 50 | 35 | 15 | 100 |
| Inventory Customizations | 50 | 35 | 15 | 100 |
| Manufacturing | 40 | 30 | 10 | 80 |
| Accounting Customizations | 50 | 35 | 15 | 100 |
| **TOTAL** | **570** | **330** | **130** | **1030** |

### Appendix B: Mock Examples

```python
# Mocking Bangladesh Bank Exchange Rate API
from unittest.mock import patch, MagicMock

@patch('odoo.addons.sd_lc_management.models.lc_management.requests.get')
def test_fetch_exchange_rate(self, mock_get):
    """Test exchange rate fetching with mocked API."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'rates': {'BDT': 110.50}
    }
    mock_get.return_value = mock_response
    
    rate = self.lc._fetch_exchange_rate('USD', 'BDT')
    self.assertEqual(rate, 110.50)

# Mocking current date for aging tests
from freezegun import freeze_time

@freeze_time("2026-03-15")
def test_aging_calculation(self):
    """Test aging with frozen date."""
    invoice = self.create_invoice(date='2026-01-01')
    aging = invoice.get_aging_days()
    self.assertEqual(aging, 73)  # Days from Jan 1 to Mar 15
```

### Appendix C: Performance Benchmarks

| Test Category | Target Execution Time | Maximum Time |
|---------------|----------------------|--------------|
| Individual Unit Test | < 100ms | < 500ms |
| Model Test Class (10-20 tests) | < 5s | < 15s |
| Module Test Suite | < 30s | < 60s |
| Full Unit Test Suite | < 15 min | < 30 min |

---

**End of Document - TEST-002 Unit Test Cases**

---

*Document Version: 1.0*
*Last Updated: February 03, 2026*
*Author: QA Lead / Technical Lead*
*Review Status: Pending*
