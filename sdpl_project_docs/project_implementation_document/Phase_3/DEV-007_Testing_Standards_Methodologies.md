# TESTING STANDARDS AND METHODOLOGIES
## Smart Distribution ERP Implementation
### DEV-007 | Phase 3: Development Standards & Database

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEV-007 |
| Version | 1.0 |
| Status | Final |
| Author | Senior QA Engineer |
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
| 1.0 | 2026-02-03 | Senior QA Engineer | Initial release |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Testing Pyramid Architecture](#2-testing-pyramid-architecture)
3. [Unit Testing Standards](#3-unit-testing-standards)
4. [Integration Testing Standards](#4-integration-testing-standards)
5. [User Acceptance Testing Standards](#5-user-acceptance-testing-standards)
6. [Performance Testing Standards](#6-performance-testing-standards)
7. [Security Testing Standards](#7-security-testing-standards)
8. [Regression Testing Standards](#8-regression-testing-standards)
9. [Test Data Management](#9-test-data-management)
10. [Test Documentation Standards](#10-test-documentation-standards)
11. [CI/CD Integration](#11-cicd-integration)
12. [Appendices](#12-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Testing Philosophy

The Smart Distribution ERP Implementation adopts a **"Quality First, Test Early, Automate Everything"** philosophy. Testing is not a phase that occurs after development; it is an integral part of the development lifecycle that begins with requirements analysis and continues through deployment and maintenance.

**Testing Vision Statement:**
> "Every line of code is tested, every requirement is validated, and every deployment is confident. We don't just find defects; we prevent them."

### 1.2 Testing Objectives

| Objective ID | Objective Description | Target Metric |
|--------------|----------------------|---------------|
| TST-001 | Achieve comprehensive code coverage | ≥90% backend, ≥80% frontend |
| TST-002 | Zero critical defects in production | 0 critical |
| TST-003 | Zero security vulnerabilities | 0 high/critical |
| TST-004 | Automated test execution | 100% of regression suite |
| TST-005 | Test execution time | < 15 minutes for full suite |
| TST-006 | Defect detection rate | ≥80% before UAT |
| TST-007 | Mean time to detect (MTTD) | < 1 hour post-commit |

### 1.3 Testing Principles

**1. Shift Left Testing**
- Testing begins during requirements analysis
- Unit tests written before or alongside implementation (TDD/BDD)
- Static analysis and security scanning integrated into IDE

**2. Test Independence**
- Each test must be independent and isolated
- Tests must not depend on execution order
- Tests must clean up their own data

**3. Deterministic Tests**
- Same input must always produce same output
- No random test data without seeding
- Time-dependent tests must use mocked time

**4. Fast Feedback**
- Unit tests must complete in milliseconds
- Full test suite must complete in minutes, not hours
- CI/CD pipeline must report results immediately

### 1.4 Scope

This document applies to all testing activities for the Smart Distribution ERP Implementation:

- **Backend Testing:** Python unit tests, integration tests, API tests
- **Frontend Testing:** JavaScript/OWL component tests, UI tests
- **Database Testing:** Migration tests, query performance tests
- **Security Testing:** Vulnerability scans, penetration tests
- **Performance Testing:** Load tests, stress tests, endurance tests
- **UAT:** Business scenario validation, user workflow testing

---

## 2. TESTING PYRAMID ARCHITECTURE

### 2.1 Pyramid Structure

The Smart Distribution ERP follows the industry-standard Testing Pyramid with a 60-30-10 distribution:

```
                        /\
                       /  \
                      / E2E \          10%  (End-to-End Tests)
                     /  10%  \            ~50 tests
                    /__________\           Critical business flows
                   /            \
                  /  Integration  \    30%  (Integration Tests)
                 /      30%       \       ~150 tests
                /__________________\       Module interactions
               /                    \
              /       Unit Tests      \  60%  (Unit Tests)
             /          60%            \     ~300 tests
            /___________________________\     Individual components

Total Estimated Test Suite: ~500 automated tests
```

### 2.2 Test Distribution Rationale

| Level | Percentage | Count | Purpose | Execution Time |
|-------|------------|-------|---------|----------------|
| **Unit Tests** | 60% | ~300 | Validate individual functions, methods, and classes | < 5 minutes |
| **Integration Tests** | 30% | ~150 | Validate module interactions and data flow | < 8 minutes |
| **E2E Tests** | 10% | ~50 | Validate critical business workflows | < 15 minutes |
| **Total** | 100% | ~500 | Comprehensive coverage | < 15 minutes |

### 2.3 Test Type Definitions

**Unit Tests (60%)**
- Test individual methods and functions in isolation
- Mock all external dependencies (database, API calls, file system)
- Fast execution (< 10ms per test)
- High granularity error reporting
- Written by developers alongside implementation

**Integration Tests (30%)**
- Test interactions between modules and components
- Use test database with real transactions
- Test API endpoints and data flow
- Validate database operations and ORM behavior
- Written by developers and QA engineers

**End-to-End Tests (10%)**
- Test complete business workflows from user perspective
- Use browser automation (Playwright/Selenium)
- Test critical paths only (order-to-cash, procure-to-pay)
- Cross-browser and cross-device validation
- Written by QA engineers with business knowledge

---

## 3. UNIT TESTING STANDARDS

### 3.1 Framework and Infrastructure

**Primary Framework:** Python `unittest` with Odoo's `TransactionCase`

**Required Packages:**
```bash
# requirements-test.txt
unittest-xml-reporting>=3.2.0
coverage>=7.3.0
pytest>=7.4.0
pytest-odoo>=0.6.0
freezegun>=1.2.0  # For time mocking
responses>=0.23.0  # For HTTP mocking
faker>=19.0.0  # For test data generation
```

**Test Discovery:**
- Tests must be in `tests/` directory within each module
- Test files must be named `test_*.py`
- Test classes must extend `TransactionCase` or `SingleTransactionCase`
- Test methods must be prefixed with `test_`

### 3.2 Test Structure and Naming Conventions

**File Organization:**
```
addons/sd_lc_management/
├── models/
│   ├── __init__.py
│   ├── lc_management.py
│   └── lc_amendment.py
├── tests/
│   ├── __init__.py
│   ├── test_lc_management.py          # Main model tests
│   ├── test_lc_amendment.py           # Amendment tests
│   ├── test_lc_workflow.py            # Workflow state tests
│   ├── test_lc_calculations.py        # Calculation tests
│   └── common.py                      # Shared test utilities
```

**Naming Conventions:**
| Element | Convention | Example |
|---------|------------|---------|
| Test file | `test_<module_name>.py` | `test_lc_management.py` |
| Test class | `Test<ClassName>` | `TestLcManagement` |
| Test method | `test_<action>_<condition>_<expected_result>` | `test_create_lc_with_valid_data_success` |
| Helper method | `_<action>` | `_create_test_lc` |
| Test data method | `_get_<data_type>` | `_get_test_currency` |

**Example Test Structure:**
```python
# tests/test_lc_management.py
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError, UserError

class TestLcManagement(TransactionCase):
    """Unit tests for LC Management module."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test data once for all tests."""
        super(TestLcManagement, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.ResPartner = cls.env['res.partner']
        cls.ResCurrency = cls.env['res.currency']
        
        # Create test data
        cls.test_partner = cls._create_test_partner()
        cls.test_currency = cls._get_test_currency()
    
    def setUp(self):
        """Set up for each individual test."""
        super(TestLcManagement, self).setUp()
        # Reset state for each test if needed
    
    # ====================
    # Test Methods
    # ====================
    
    def test_create_lc_with_valid_data_success(self):
        """Test LC creation with all required fields."""
        # Arrange
        lc_values = self._get_valid_lc_values()
        
        # Act
        lc = self.LcManagement.create(lc_values)
        
        # Assert
        self.assertTrue(lc.id, "LC should be created with ID")
        self.assertEqual(lc.state, 'draft', "New LC should be in draft state")
        self.assertTrue(lc.name.startswith('LC/'), "LC number should have prefix")
    
    def test_create_lc_without_partner_raises_validation_error(self):
        """Test that LC creation fails without partner."""
        # Arrange
        lc_values = self._get_valid_lc_values()
        lc_values.pop('partner_id')
        
        # Act & Assert
        with self.assertRaises(ValidationError) as context:
            self.LcManagement.create(lc_values)
        
        self.assertIn('partner', str(context.exception).lower())
    
    # ====================
    # Helper Methods
    # ====================
    
    @classmethod
    def _create_test_partner(cls):
        """Create a test partner for LC."""
        return cls.ResPartner.create({
            'name': 'Test Supplier Corp',
            'is_company': True,
            'supplier_rank': 1,
        })
    
    @classmethod
    def _get_test_currency(cls):
        """Get USD currency for testing."""
        return cls.env.ref('base.USD')
    
    def _get_valid_lc_values(self):
        """Return valid LC creation values."""
        return {
            'partner_id': self.test_partner.id,
            'currency_id': self.test_currency.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'issue_date': '2026-02-01',
            'expiry_date': '2026-05-01',
            'advising_bank_id': self.test_partner.id,
        }
```

### 3.3 Mock and Stub Usage

**When to Mock:**
- External API calls (exchange rate services, bank APIs)
- Email sending
- File system operations
- Time-dependent operations
- Random number generation

**Mocking Patterns:**
```python
from unittest.mock import patch, MagicMock
from freezegun import freeze_time

class TestLcManagementWithMocks(TransactionCase):
    """Tests demonstrating proper mocking techniques."""
    
    # ====================
    # External API Mocking
    # ====================
    
    @patch('odoo.addons.sd_lc_management.models.lc_management.requests.get')
    def test_fetch_exchange_rate_from_api_success(self, mock_get):
        """Test exchange rate fetching with mocked API."""
        # Arrange
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'rates': {'BDT': 110.50}
        }
        mock_get.return_value = mock_response
        
        lc = self._create_test_lc()
        
        # Act
        rate = lc._fetch_exchange_rate('USD', 'BDT')
        
        # Assert
        self.assertEqual(rate, 110.50)
        mock_get.assert_called_once()
    
    @patch('odoo.addons.sd_lc_management.models.lc_management.requests.get')
    def test_fetch_exchange_rate_api_failure_raises_error(self, mock_get):
        """Test handling of API failure."""
        # Arrange
        mock_get.side_effect = Exception('Connection timeout')
        lc = self._create_test_lc()
        
        # Act & Assert
        with self.assertRaises(UserError):
            lc._fetch_exchange_rate('USD', 'BDT')
    
    # ====================
    # Time Mocking
    # ====================
    
    @freeze_time("2026-02-15")
    def test_calculate_lc_age_with_frozen_time(self):
        """Test LC age calculation with deterministic time."""
        # Arrange
        lc = self.LcManagement.create({
            'partner_id': self.test_partner.id,
            'currency_id': self.test_currency.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'issue_date': '2026-02-10',  # 5 days ago
        })
        
        # Act
        age_days = lc._calculate_age_days()
        
        # Assert
        self.assertEqual(age_days, 5)
    
    @freeze_time("2026-02-15")
    def test_lc_expiry_warning_within_threshold(self):
        """Test expiry warning when LC is within warning threshold."""
        # Arrange - LC expires in 10 days (within 15-day warning threshold)
        lc = self.LcManagement.create({
            'partner_id': self.test_partner.id,
            'currency_id': self.test_currency.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'expiry_date': '2026-02-25',
        })
        
        # Act
        is_expiring_soon = lc._is_expiring_soon(days_threshold=15)
        
        # Assert
        self.assertTrue(is_expiring_soon)
    
    # ====================
    # Odoo ORM Mocking
    # ====================
    
    @patch.object(LcManagement, '_send_notification_email')
    def test_submit_lc_sends_notification(self, mock_send_email):
        """Test that submitting LC triggers notification."""
        # Arrange
        lc = self._create_test_lc()
        
        # Act
        lc.action_submit()
        
        # Assert
        mock_send_email.assert_called_once()
        args, kwargs = mock_send_email.call_args
        self.assertEqual(args[0].id, lc.id)
    
    # ====================
    # Database Transaction Mocking
    # ====================
    
    def test_create_lc_rolls_back_on_error(self):
        """Test transaction rollback on creation error."""
        # Arrange
        initial_count = self.LcManagement.search_count([])
        
        # Act & Assert
        with self.assertRaises(ValidationError):
            self.LcManagement.create({
                'partner_id': self.test_partner.id,
                'currency_id': self.test_currency.id,
                'amount': -1000,  # Invalid negative amount
            })
        
        # Verify no record was created
        final_count = self.LcManagement.search_count([])
        self.assertEqual(initial_count, final_count)
```

### 3.4 Coverage Requirements

**Coverage Targets:**
| Component | Target | Minimum | Tool |
|-----------|--------|---------|------|
| Backend Python | ≥90% | 85% | coverage.py |
| Frontend JavaScript | ≥80% | 75% | Istanbul/Jest |
| Critical Business Logic | 100% | 100% | coverage.py |
| API Endpoints | 100% | 100% | coverage.py |

**Coverage Configuration (.coveragerc):**
```ini
[run]
source = addons/sd_lc_management
omit = 
    */tests/*
    */migrations/*
    */static/*
    */__manifest__.py
    */__init__.py
branch = True
concurrency = multiprocessing

[report]
precision = 2
show_missing = True
skip_covered = False
exclude_lines =
    pragma: no cover
    def __repr__
    def __str__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
    if DEBUG:
    pass

fail_under = 90

[html]
directory = coverage_html_report

[xml]
output = coverage.xml
```

**Running Coverage:**
```bash
# Run tests with coverage
coverage run --source=./addons/sd_lc_management ./odoo-bin \
    -d test_db --test-enable -i sd_lc_management --stop-after-init

# Generate report
coverage report -m

# Generate HTML report
coverage html

# Generate XML report for CI
coverage xml
```

### 3.5 Complete Example: LC Management Module Tests

```python
# tests/test_lc_management_comprehensive.py
"""
Comprehensive Unit Tests for LC Management Module

This module contains extensive tests covering:
- Model creation and validation
- Business logic calculations
- State machine transitions
- Constraints and error handling
- Multi-currency handling
- Date calculations
"""

from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
from freezegun import freeze_time

from odoo.tests.common import TransactionCase, SingleTransactionCase
from odoo.exceptions import ValidationError, UserError, AccessError
from odoo.tools import float_compare


class TestLcManagementBasics(TransactionCase):
    """Basic CRUD and validation tests for LC Management."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcManagementBasics, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.ResPartner = cls.env['res.partner']
        cls.ResCurrency = cls.env['res.currency']
        cls.ResUsers = cls.env['res.users']
        
        # Create test partner
        cls.supplier = cls.ResPartner.create({
            'name': 'Test International Supplier Ltd',
            'is_company': True,
            'supplier_rank': 1,
            'street': '123 Trade Center',
            'city': 'Singapore',
            'country_id': cls.env.ref('base.sg').id,
        })
        
        # Create advising bank
        cls.bank = cls.ResPartner.create({
            'name': 'Test International Bank',
            'is_company': True,
            'bank_ids': [(0, 0, {
                'acc_number': 'TEST-123456789',
                'bank_name': 'Test Bank',
            })],
        })
        
        # Get currencies
        cls.usd = cls.env.ref('base.USD')
        cls.eur = cls.env.ref('base.EUR')
        cls.bdt = cls.env.ref('base.BDT')
    
    def test_001_create_lc_with_all_required_fields(self):
        """Test successful LC creation with all required fields."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 100000.00,
            'lc_type': 'sight',
            'issue_date': '2026-02-01',
            'expiry_date': '2026-08-01',
            'shipment_date': '2026-07-15',
        })
        
        self.assertTrue(lc.id)
        self.assertEqual(lc.state, 'draft')
        self.assertTrue(lc.name.startswith('LC/'))
        self.assertEqual(lc.amount, 100000.00)
    
    def test_002_create_lc_without_partner_raises_error(self):
        """Test that LC creation fails without partner."""
        with self.assertRaises(ValidationError) as cm:
            self.LcManagement.create({
                'currency_id': self.usd.id,
                'amount': 100000.00,
                'lc_type': 'sight',
            })
        self.assertIn('partner', str(cm.exception).lower())
    
    def test_003_create_lc_without_bank_raises_error(self):
        """Test that LC creation fails without advising bank."""
        with self.assertRaises(ValidationError) as cm:
            self.LcManagement.create({
                'partner_id': self.supplier.id,
                'currency_id': self.usd.id,
                'amount': 100000.00,
                'lc_type': 'sight',
            })
        self.assertIn('bank', str(cm.exception).lower())
    
    def test_004_create_lc_with_negative_amount_raises_error(self):
        """Test that negative amount is rejected."""
        with self.assertRaises(ValidationError) as cm:
            self.LcManagement.create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': -5000.00,
                'lc_type': 'sight',
            })
        self.assertIn('amount', str(cm.exception).lower())
    
    def test_005_create_lc_with_zero_amount_raises_error(self):
        """Test that zero amount is rejected."""
        with self.assertRaises(ValidationError):
            self.LcManagement.create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 0.00,
                'lc_type': 'sight',
            })
    
    def test_006_expiry_date_must_be_after_issue_date(self):
        """Test that expiry date must be after issue date."""
        with self.assertRaises(ValidationError) as cm:
            self.LcManagement.create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00,
                'lc_type': 'sight',
                'issue_date': '2026-06-01',
                'expiry_date': '2026-02-01',  # Before issue date
            })
        self.assertIn('date', str(cm.exception).lower())
    
    def test_007_shipment_date_must_be_before_expiry(self):
        """Test that shipment date must be before expiry date."""
        with self.assertRaises(ValidationError):
            self.LcManagement.create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00,
                'lc_type': 'sight',
                'issue_date': '2026-02-01',
                'expiry_date': '2026-03-01',
                'shipment_date': '2026-04-01',  # After expiry
            })
    
    def test_008_lc_number_auto_generation(self):
        """Test that LC number is auto-generated with correct format."""
        lc1 = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        lc2 = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 75000.00,
            'lc_type': 'usance',
        })
        
        self.assertRegex(lc1.name, r'LC/2026/\d{5}')
        self.assertRegex(lc2.name, r'LC/2026/\d{5}')
        self.assertNotEqual(lc1.name, lc2.name)
    
    def test_009_all_lc_types_valid(self):
        """Test that all LC types are accepted."""
        lc_types = ['sight', 'usance', 'deferred', 'revolving', 'back_to_back', 'standby']
        
        for lc_type in lc_types:
            with self.subTest(lc_type=lc_type):
                lc = self.LcManagement.create({
                    'partner_id': self.supplier.id,
                    'advising_bank_id': self.bank.id,
                    'currency_id': self.usd.id,
                    'amount': 50000.00,
                    'lc_type': lc_type,
                })
                self.assertEqual(lc.lc_type, lc_type)
    
    def test_010_invalid_lc_type_rejected(self):
        """Test that invalid LC type is rejected."""
        with self.assertRaises(ValidationError):
            self.LcManagement.create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00,
                'lc_type': 'invalid_type',
            })


class TestLcWorkflow(TransactionCase):
    """Tests for LC workflow state transitions."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcWorkflow, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.ResPartner = cls.env['res.partner']
        
        cls.supplier = cls.ResPartner.create({
            'name': 'Workflow Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Workflow Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
    
    def _create_draft_lc(self):
        """Helper to create a draft LC."""
        return self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
    
    def test_101_draft_to_submitted_transition(self):
        """Test valid transition from draft to submitted."""
        lc = self._create_draft_lc()
        self.assertEqual(lc.state, 'draft')
        
        lc.action_submit()
        
        self.assertEqual(lc.state, 'submitted')
    
    def test_102_submitted_to_approved_transition(self):
        """Test valid transition from submitted to approved."""
        lc = self._create_draft_lc()
        lc.action_submit()
        lc.action_approve()
        
        self.assertEqual(lc.state, 'approved')
    
    def test_103_approved_to_issued_transition(self):
        """Test valid transition from approved to issued."""
        lc = self._create_draft_lc()
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        self.assertEqual(lc.state, 'issued')
    
    def test_104_invalid_transition_draft_to_approved(self):
        """Test that direct draft to approved transition fails."""
        lc = self._create_draft_lc()
        
        with self.assertRaises(UserError):
            lc.action_approve()
    
    def test_105_invalid_transition_draft_to_issued(self):
        """Test that direct draft to issued transition fails."""
        lc = self._create_draft_lc()
        
        with self.assertRaises(UserError):
            lc.action_issue()
    
    def test_106_cancel_from_draft(self):
        """Test cancellation from draft state."""
        lc = self._create_draft_lc()
        lc.action_cancel()
        
        self.assertEqual(lc.state, 'cancelled')
    
    def test_107_cancel_from_submitted(self):
        """Test cancellation from submitted state."""
        lc = self._create_draft_lc()
        lc.action_submit()
        lc.action_cancel()
        
        self.assertEqual(lc.state, 'cancelled')
    
    def test_108_cannot_cancel_issued_lc(self):
        """Test that issued LC cannot be cancelled."""
        lc = self._create_draft_lc()
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        with self.assertRaises(UserError):
            lc.action_cancel()
    
    def test_109_submitted_date_recorded(self):
        """Test that submitted date is recorded on transition."""
        lc = self._create_draft_lc()
        lc.action_submit()
        
        self.assertIsNotNone(lc.submitted_date)
        self.assertIsInstance(lc.submitted_date, datetime)
    
    def test_110_approved_date_recorded(self):
        """Test that approved date is recorded on transition."""
        lc = self._create_draft_lc()
        lc.action_submit()
        lc.action_approve()
        
        self.assertIsNotNone(lc.approved_date)
    
    def test_111_issued_date_recorded(self):
        """Test that issued date is recorded on transition."""
        lc = self._create_draft_lc()
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        self.assertIsNotNone(lc.issued_date)


class TestLcCalculations(TransactionCase):
    """Tests for LC calculation methods."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcCalculations, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.ResPartner = cls.env['res.partner']
        
        cls.supplier = cls.ResPartner.create({
            'name': 'Calculation Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Calculation Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
        cls.bdt = cls.env.ref('base.BDT')
    
    @freeze_time("2026-02-15")
    def test_201_calculate_remaining_days(self):
        """Test calculation of days until LC expiry."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'expiry_date': '2026-02-25',  # 10 days from frozen date
        })
        
        remaining_days = lc._calculate_remaining_days()
        self.assertEqual(remaining_days, 10)
    
    @freeze_time("2026-02-15")
    def test_202_calculate_age_days(self):
        """Test calculation of LC age in days."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'issue_date': '2026-02-10',  # 5 days ago
        })
        
        age_days = lc._calculate_age_days()
        self.assertEqual(age_days, 5)
    
    def test_203_calculate_total_landed_cost(self):
        """Test total landed cost calculation."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 100000.00,
            'lc_type': 'sight',
            'freight_cost': 5000.00,
            'insurance_cost': 2000.00,
            'bank_charges': 1500.00,
            'customs_duty': 25000.00,
            'vat_amount': 15000.00,
        })
        
        total_landed = lc._calculate_total_landed_cost()
        expected = 100000.00 + 5000.00 + 2000.00 + 1500.00 + 25000.00 + 15000.00
        
        self.assertEqual(float_compare(total_landed, expected, precision_digits=2), 0)
    
    def test_204_calculate_margin_percentage(self):
        """Test margin percentage calculation."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 80000.00,
            'lc_type': 'sight',
            'freight_cost': 4000.00,
            'insurance_cost': 1600.00,
            'bank_charges': 1200.00,
            'customs_duty': 20000.00,
            'vat_amount': 12000.00,
            'expected_sales_value': 150000.00,
        })
        
        margin_pct = lc._calculate_margin_percentage()
        # Landed cost = 118800, Sales = 150000, Margin = 31200 (20.8%)
        expected_margin = 20.8
        
        self.assertAlmostEqual(margin_pct, expected_margin, places=1)
    
    def test_205_calculate_average_exchange_rate(self):
        """Test average exchange rate calculation from multiple payments."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 100000.00,
            'lc_type': 'sight',
        })
        
        # Create payments with different rates
        payment_data = [
            {'amount_usd': 30000, 'amount_bdt': 3300000, 'rate': 110.0},
            {'amount_usd': 40000, 'amount_bdt': 4520000, 'rate': 113.0},
            {'amount_usd': 30000, 'amount_bdt': 3450000, 'rate': 115.0},
        ]
        
        for payment in payment_data:
            self.env['lc.payment'].create({
                'lc_id': lc.id,
                'amount_usd': payment['amount_usd'],
                'amount_bdt': payment['amount_bdt'],
                'exchange_rate': payment['rate'],
            })
        
        avg_rate = lc._calculate_average_exchange_rate()
        # Weighted average: (3M+4.52M+3.45M)/(30k+40k+30k) = 112.7
        expected_avg = 112.7
        
        self.assertAlmostEqual(avg_rate, expected_avg, places=1)


class TestLcAmendment(TransactionCase):
    """Tests for LC amendment functionality."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcAmendment, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.LcAmendment = cls.env['lc.amendment']
        cls.ResPartner = cls.env['res.partner']
        
        cls.supplier = cls.ResPartner.create({
            'name': 'Amendment Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Amendment Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
    
    def test_301_create_amendment_for_issued_lc(self):
        """Test amendment creation for issued LC."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        amendment = self.LcAmendment.create({
            'lc_id': lc.id,
            'amendment_type': 'amount_increase',
            'amount_change': 5000.00,
            'reason': 'Additional goods required',
        })
        
        self.assertEqual(amendment.state, 'draft')
        self.assertEqual(amendment.original_amount, 50000.00)
    
    def test_302_cannot_amend_draft_lc(self):
        """Test that draft LC cannot be amended."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        # LC is still in draft
        
        with self.assertRaises(UserError):
            self.LcAmendment.create({
                'lc_id': lc.id,
                'amendment_type': 'amount_increase',
                'amount_change': 5000.00,
            })
    
    def test_303_amount_increase_calculation(self):
        """Test that amount increase is calculated correctly."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        amendment = self.LcAmendment.create({
            'lc_id': lc.id,
            'amendment_type': 'amount_increase',
            'amount_change': 10000.00,
        })
        amendment.action_apply()
        
        self.assertEqual(lc.amount, 60000.00)
    
    def test_304_amount_decrease_calculation(self):
        """Test that amount decrease is calculated correctly."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        amendment = self.LcAmendment.create({
            'lc_id': lc.id,
            'amendment_type': 'amount_decrease',
            'amount_change': 10000.00,
        })
        amendment.action_apply()
        
        self.assertEqual(lc.amount, 40000.00)
    
    def test_305_amendment_sequence_numbering(self):
        """Test that amendments are numbered sequentially."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        amendment1 = self.LcAmendment.create({
            'lc_id': lc.id,
            'amendment_type': 'amount_increase',
            'amount_change': 5000.00,
        })
        
        amendment2 = self.LcAmendment.create({
            'lc_id': lc.id,
            'amendment_type': 'expiry_extension',
            'new_expiry_date': '2026-12-31',
        })
        
        self.assertEqual(amendment1.sequence, 1)
        self.assertEqual(amendment2.sequence, 2)


class TestLcSecurity(TransactionCase):
    """Tests for LC access control and security."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcSecurity, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.ResPartner = cls.env['res.partner']
        cls.ResUsers = cls.env['res.users']
        
        cls.supplier = cls.ResPartner.create({
            'name': 'Security Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Security Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
        
        # Create test users with different roles
        cls.lc_user = cls.ResUsers.create({
            'name': 'LC User',
            'login': 'lc_user@test.com',
            'groups_id': [(6, 0, [cls.env.ref('sd_lc_management.group_lc_user').id])],
        })
        
        cls.lc_manager = cls.ResUsers.create({
            'name': 'LC Manager',
            'login': 'lc_manager@test.com',
            'groups_id': [(6, 0, [cls.env.ref('sd_lc_management.group_lc_manager').id])],
        })
    
    def test_401_lc_user_can_create_lc(self):
        """Test that LC user can create LC."""
        lc_env = self.LcManagement.with_user(self.lc_user)
        
        lc = lc_env.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        self.assertTrue(lc.id)
    
    def test_402_lc_user_cannot_approve_lc(self):
        """Test that LC user cannot approve LC (requires manager)."""
        lc_env = self.LcManagement.with_user(self.lc_user)
        
        lc = lc_env.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        
        with self.assertRaises(AccessError):
            lc.action_approve()
    
    def test_403_lc_manager_can_approve_lc(self):
        """Test that LC manager can approve LC."""
        lc_env = self.LcManagement.with_user(self.lc_manager)
        
        lc = lc_env.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        lc.action_approve()
        
        self.assertEqual(lc.state, 'approved')
    
    def test_404_public_user_cannot_access_lc(self):
        """Test that public user cannot access LC data."""
        public_user = self.env.ref('base.public_user')
        lc_env = self.LcManagement.with_user(public_user)
        
        with self.assertRaises(AccessError):
            lc_env.search([])


class TestLcConstraints(TransactionCase):
    """Tests for LC SQL constraints."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcConstraints, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.ResPartner = cls.env['res.partner']
        
        cls.supplier = cls.ResPartner.create({
            'name': 'Constraint Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Constraint Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
    
    def test_501_unique_lc_number_constraint(self):
        """Test that LC number must be unique."""
        lc1 = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        # Try to create LC with same number (should fail at DB level)
        # This tests the SQL constraint _sql_constraints = [('name_uniq', 'unique(name)', ...)]
        with self.assertRaises(Exception):  # psycopg2.IntegrityError
            self.env.cr.execute(
                "INSERT INTO lc_management (name, partner_id, advising_bank_id, currency_id, amount, lc_type) VALUES (%s, %s, %s, %s, %s, %s)",
                (lc1.name, self.supplier.id, self.bank.id, self.usd.id, 60000.00, 'usance')
            )
    
    def test_502_check_amount_positive_constraint(self):
        """Test SQL constraint for positive amount."""
        # This would be a CHECK constraint in the database
        # Demonstrating how to test SQL-level constraints
        with self.assertRaises(Exception):
            self.env.cr.execute(
                "INSERT INTO lc_management (name, partner_id, advising_bank_id, currency_id, amount, lc_type) VALUES (%s, %s, %s, %s, %s, %s)",
                ('LC/TEST/001', self.supplier.id, self.bank.id, self.usd.id, -1000.00, 'sight')
            )
```

### 3.6 Frontend Unit Testing Standards (JavaScript/OWL)

**Framework:** Jest with OWL Testing Utilities

**File Structure:**
```
addons/sd_lc_management/
├── static/
│   └── src/
│       ├── components/
│       │   ├── lc_dashboard/
│       │   │   ├── lc_dashboard.js
│       │   │   ├── lc_dashboard.xml
│       │   │   └── lc_dashboard.scss
│       │   └── lc_form/
│       └── tests/
│           ├── setup.js
│           ├── lc_dashboard.test.js
│           └── lc_form.test.js
```

**Example JavaScript/OWL Tests:**
```javascript
// static/src/tests/lc_dashboard.test.js
/** @odoo-module **/

import { getFixture, mount, click, editInput } from "@web/../tests/helpers/utils";
import { makeTestEnv } from "@web/../tests/helpers/mock_env";
import { registry } from "@web/core/registry";
import { LcDashboard } from "../components/lc_dashboard/lc_dashboard";

QUnit.module("LC Management Components", (hooks) => {
    let target;
    let env;
    
    hooks.beforeEach(async () => {
        target = getFixture();
        env = await makeTestEnv();
    });
    
    QUnit.module("LcDashboard");
    
    QUnit.test("Dashboard renders with correct title", async (assert) => {
        assert.expect(1);
        
        await mount(LcDashboard, target, { env });
        
        assert.strictEqual(
            target.querySelector(".lc-dashboard-title").textContent,
            "LC Management Dashboard",
            "Should display correct title"
        );
    });
    
    QUnit.test("Dashboard displays LC statistics", async (assert) => {
        assert.expect(4);
        
        // Mock the RPC call
        env.services.rpc = async (route, params) => {
            if (route === "/web/dataset/call_kw/lc.management/get_dashboard_stats") {
                return {
                    total_count: 150,
                    draft_count: 10,
                    issued_count: 120,
                    expiring_soon_count: 5,
                };
            }
        };
        
        await mount(LcDashboard, target, { env });
        
        const stats = target.querySelectorAll(".lc-stat-card");
        assert.strictEqual(stats[0].textContent, "150", "Total count");
        assert.strictEqual(stats[1].textContent, "10", "Draft count");
        assert.strictEqual(stats[2].textContent, "120", "Issued count");
        assert.strictEqual(stats[3].textContent, "5", "Expiring soon");
    });
    
    QUnit.test("Filter change triggers data reload", async (assert) => {
        assert.expect(2);
        
        let rpcCallCount = 0;
        env.services.rpc = async (route, params) => {
            if (route.includes("get_dashboard_stats")) {
                rpcCallCount++;
                return { total_count: 100 };
            }
        };
        
        await mount(LcDashboard, target, { env });
        assert.strictEqual(rpcCallCount, 1, "Initial load");
        
        // Change filter
        await click(target, ".lc-filter-dropdown");
        await click(target, "[data-filter='issued']");
        
        assert.strictEqual(rpcCallCount, 2, "Reload after filter change");
    });
    
    QUnit.test("Expiring soon alert is displayed when count > 0", async (assert) => {
        assert.expect(1);
        
        env.services.rpc = async () => ({
            expiring_soon_count: 3,
        });
        
        await mount(LcDashboard, target, { env });
        
        assert.ok(
            target.querySelector(".lc-expiry-alert"),
            "Should display expiry alert"
        );
    });
    
    QUnit.test("Clicking LC row navigates to detail view", async (assert) => {
        assert.expect(2);
        
        const lcId = 123;
        env.services.action = {
            doAction: (action) => {
                assert.strictEqual(action.type, "ir.actions.act_window");
                assert.strictEqual(action.res_id, lcId);
            },
        };
        
        env.services.rpc = async () => ({
            lc_list: [{ id: lcId, name: "LC/2026/00001" }],
        });
        
        await mount(LcDashboard, target, { env });
        await click(target, ".lc-row");
    });
});
```

---

## 4. INTEGRATION TESTING STANDARDS

### 4.1 Module Interaction Testing

Integration tests verify that modules work correctly together. For the LC Management module, this includes integration with:
- Purchase module
- Accounting module
- Inventory module
- Landing Cost module

**Integration Test Structure:**
```python
# tests/test_lc_integration.py
from odoo.tests.common import TransactionCase, tagged

@tagged('integration')
class TestLcPurchaseIntegration(TransactionCase):
    """Integration tests between LC Management and Purchase modules."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcPurchaseIntegration, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.PurchaseOrder = cls.env['purchase.order']
        cls.ResPartner = cls.env['res.partner']
        cls.ProductProduct = cls.env['product.product']
        
        # Create test supplier
        cls.supplier = cls.ResPartner.create({
            'name': 'Integration Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        # Create test product
        cls.product = cls.ProductProduct.create({
            'name': 'Test Import Product',
            'type': 'product',
            'purchase_method': 'purchase',
            'standard_price': 100.00,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Integration Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
    
    def test_link_purchase_order_to_lc(self):
        """Test linking a PO to an LC."""
        # Create LC
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 100000.00,
            'lc_type': 'sight',
        })
        
        # Create PO linked to LC
        po = self.PurchaseOrder.create({
            'partner_id': self.supplier.id,
            'lc_id': lc.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_qty': 100,
                'price_unit': 500.00,
            })],
        })
        
        # Verify link
        self.assertEqual(po.lc_id.id, lc.id)
        self.assertIn(po, lc.purchase_order_ids)
    
    def test_lc_amount_validation_against_po_total(self):
        """Test that LC amount cannot be less than linked PO total."""
        # Create PO first
        po = self.PurchaseOrder.create({
            'partner_id': self.supplier.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_qty': 100,
                'price_unit': 1000.00,  # Total = 100,000
            })],
        })
        
        # Try to create LC with insufficient amount
        with self.assertRaises(ValidationError) as cm:
            lc = self.LcManagement.create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00,  # Less than PO total
                'lc_type': 'sight',
                'purchase_order_ids': [(6, 0, [po.id])],
            })
        
        self.assertIn('amount', str(cm.exception).lower())
    
    def test_lc_state_updates_on_po_confirmation(self):
        """Test LC state changes when linked PO is confirmed."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 100000.00,
            'lc_type': 'sight',
        })
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        po = self.PurchaseOrder.create({
            'partner_id': self.supplier.id,
            'lc_id': lc.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_qty': 50,
                'price_unit': 1000.00,
            })],
        })
        
        # Confirm PO
        po.button_confirm()
        
        # LC should update to 'utilized' state
        self.assertEqual(lc.state, 'utilized')


@tagged('integration')
class TestLcAccountingIntegration(TransactionCase):
    """Integration tests between LC Management and Accounting modules."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcAccountingIntegration, cls).setUpClass()
        cls.LcManagement = cls.env['lc.management']
        cls.AccountMove = cls.env['account.move']
        cls.AccountAccount = cls.env['account.account']
        cls.ResPartner = cls.env['res.partner']
        
        cls.supplier = cls.ResPartner.create({
            'name': 'Accounting Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        cls.bank = cls.ResPartner.create({
            'name': 'Accounting Test Bank',
            'is_company': True,
        })
        
        cls.usd = cls.env.ref('base.USD')
        
        # Get or create required accounts
        cls.liability_account = cls.AccountAccount.search([
            ('account_type', '=', 'liability_current'),
        ], limit=1)
        
        cls.expense_account = cls.AccountAccount.search([
            ('account_type', '=', 'expense'),
        ], limit=1)
    
    def test_lc_issuance_creates_journal_entry(self):
        """Test that LC issuance creates proper journal entries."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 100000.00,
            'lc_type': 'sight',
            'liability_account_id': self.liability_account.id,
        })
        
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        # Check that journal entry was created
        self.assertTrue(lc.journal_entry_id)
        self.assertEqual(lc.journal_entry_id.state, 'posted')
        
        # Verify entry lines
        move_lines = lc.journal_entry_id.line_ids
        self.assertEqual(len(move_lines), 2)
        
        # One debit, one credit
        debit_line = move_lines.filtered(lambda l: l.debit > 0)
        credit_line = move_lines.filtered(lambda l: l.credit > 0)
        
        self.assertEqual(debit_line.debit, 100000.00)
        self.assertEqual(credit_line.credit, 100000.00)
    
    def test_lc_margin_posting_to_profit_loss(self):
        """Test that LC margin is correctly posted to P&L."""
        lc = self.LcManagement.create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 80000.00,
            'lc_type': 'sight',
            'margin_amount': 20000.00,
            'margin_account_id': self.liability_account.id,
        })
        
        lc.action_submit()
        lc.action_approve()
        lc.action_issue()
        
        # Margin should be recorded
        self.assertEqual(lc.margin_posted, 20000.00)
        
        # Verify margin journal entry
        margin_move = self.AccountMove.search([
            ('ref', 'ilike', f'LC Margin: {lc.name}'),
        ])
        self.assertTrue(margin_move)
```

### 4.2 Database Transaction Testing

**Transaction Isolation Tests:**
```python
# tests/test_transaction_isolation.py
from odoo.tests.common import TransactionCase, tagged
import threading
import time

@tagged('transaction')
class TestLcTransactionIsolation(TransactionCase):
    """Tests for database transaction behavior and isolation."""
    
    def test_concurrent_lc_creation_unique_sequence(self):
        """Test that concurrent LC creation maintains unique sequence numbers."""
        # This test would use threading to simulate concurrent access
        # In practice, database constraints ensure uniqueness
        
        lc_names = []
        
        def create_lc():
            lc = self.env['lc.management'].create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00,
                'lc_type': 'sight',
            })
            lc_names.append(lc.name)
        
        # Create LCs in quick succession
        threads = []
        for _ in range(5):
            t = threading.Thread(target=create_lc)
            threads.append(t)
            t.start()
        
        for t in threads:
            t.join()
        
        # All names should be unique
        self.assertEqual(len(lc_names), len(set(lc_names)))
    
    def test_rollback_on_constraint_violation(self):
        """Test that transactions are rolled back on constraint violations."""
        initial_count = self.env['lc.management'].search_count([])
        
        try:
            with self.env.cr.savepoint():
                lc = self.env['lc.management'].create({
                    'partner_id': self.supplier.id,
                    'advising_bank_id': self.bank.id,
                    'currency_id': self.usd.id,
                    'amount': 50000.00,
                    'lc_type': 'sight',
                })
                # Force an error
                raise Exception("Simulated error")
        except Exception:
            pass
        
        final_count = self.env['lc.management'].search_count([])
        self.assertEqual(initial_count, final_count)
    
    def test_dirty_read_prevention(self):
        """Test that uncommitted changes are not visible to other transactions."""
        # Create LC in one transaction
        lc = self.env['lc.management'].create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        # In a real database, uncommitted changes wouldn't be visible
        # This tests the transaction isolation level
        
        # Simulate another transaction
        with self.env.registry.cursor() as new_cr:
            new_env = api.Environment(new_cr, self.env.uid, self.env.context)
            
            # The new transaction should see the committed LC
            lc_in_new_tx = new_env['lc.management'].browse(lc.id)
            self.assertTrue(lc_in_new_new_tx.exists())
```

### 4.3 API Integration Testing

**Controller/API Tests:**
```python
# tests/test_lc_api.py
from odoo.tests.common import HttpCase, tagged
import json

@tagged('api', 'post_install')
class TestLcApi(HttpCase):
    """API integration tests for LC Management endpoints."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLcApi, cls).setUpClass()
        cls.base_url = '/api/lc/v1'
    
    def test_get_lc_list_endpoint(self):
        """Test GET /api/lc/v1/list endpoint."""
        # Create test LC
        lc = self.env['lc.management'].create({
            'partner_id': self.env['res.partner'].create({'name': 'API Test'}).id,
            'advising_bank_id': self.env['res.partner'].create({'name': 'API Bank'}).id,
            'currency_id': self.env.ref('base.USD').id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        # Make API request
        response = self.url_open(
            f'{self.base_url}/list',
            headers={'Content-Type': 'application/json'},
        )
        
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.content)
        self.assertIn('lc_list', data)
        self.assertIsInstance(data['lc_list'], list)
    
    def test_create_lc_endpoint(self):
        """Test POST /api/lc/v1/create endpoint."""
        partner = self.env['res.partner'].create({
            'name': 'API Create Test',
            'is_company': True,
        })
        bank = self.env['res.partner'].create({
            'name': 'API Bank',
            'is_company': True,
        })
        
        payload = {
            'partner_id': partner.id,
            'advising_bank_id': bank.id,
            'currency_id': self.env.ref('base.USD').id,
            'amount': 75000.00,
            'lc_type': 'usance',
        }
        
        response = self.url_open(
            f'{self.base_url}/create',
            data=json.dumps(payload),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        
        self.assertEqual(response.status_code, 201)
        
        data = json.loads(response.content)
        self.assertIn('id', data)
        self.assertIn('name', data)
    
    def test_get_lc_detail_endpoint(self):
        """Test GET /api/lc/v1/{id} endpoint."""
        lc = self.env['lc.management'].create({
            'partner_id': self.env['res.partner'].create({'name': 'Detail Test'}).id,
            'advising_bank_id': self.env['res.partner'].create({'name': 'Detail Bank'}).id,
            'currency_id': self.env.ref('base.USD').id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        response = self.url_open(f'{self.base_url}/{lc.id}')
        
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.content)
        self.assertEqual(data['id'], lc.id)
        self.assertEqual(data['name'], lc.name)
        self.assertEqual(data['amount'], 50000.00)
    
    def test_update_lc_endpoint(self):
        """Test PUT /api/lc/v1/{id} endpoint."""
        lc = self.env['lc.management'].create({
            'partner_id': self.env['res.partner'].create({'name': 'Update Test'}).id,
            'advising_bank_id': self.env['res.partner'].create({'name': 'Update Bank'}).id,
            'currency_id': self.env.ref('base.USD').id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        payload = {'amount': 60000.00}
        
        response = self.url_open(
            f'{self.base_url}/{lc.id}',
            data=json.dumps(payload),
            headers={'Content-Type': 'application/json'},
            method='PUT',
        )
        
        self.assertEqual(response.status_code, 200)
        
        # Verify update
        lc.refresh()
        self.assertEqual(lc.amount, 60000.00)
    
    def test_delete_lc_endpoint(self):
        """Test DELETE /api/lc/v1/{id} endpoint."""
        lc = self.env['lc.management'].create({
            'partner_id': self.env['res.partner'].create({'name': 'Delete Test'}).id,
            'advising_bank_id': self.env['res.partner'].create({'name': 'Delete Bank'}).id,
            'currency_id': self.env.ref('base.USD').id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        lc_id = lc.id
        
        response = self.url_open(
            f'{self.base_url}/{lc_id}',
            method='DELETE',
        )
        
        self.assertEqual(response.status_code, 204)
        
        # Verify deletion
        self.assertFalse(self.env['lc.management'].browse(lc_id).exists())
    
    def test_api_authentication_required(self):
        """Test that API endpoints require authentication."""
        # This would test without authentication cookie/token
        # Should return 401 Unauthorized
        pass
    
    def test_api_invalid_input_returns_400(self):
        """Test that invalid input returns 400 Bad Request."""
        payload = {
            'amount': 'invalid',  # Should be numeric
        }
        
        response = self.url_open(
            f'{self.base_url}/create',
            data=json.dumps(payload),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        
        self.assertEqual(response.status_code, 400)
```

---

## 5. USER ACCEPTANCE TESTING STANDARDS

### 5.1 UAT Plan Structure

**UAT Plan Template:**
```markdown
# User Acceptance Test Plan
## [Module/Feature Name] - UAT-[XXX]

### 1. UAT Scope
- **Feature:** [Feature name]
- **Version:** [Version being tested]
- **UAT Environment:** [URL/environment]
- **Test Period:** [Start date] to [End date]

### 2. Entry Criteria
- [ ] All functional requirements implemented
- [ ] Unit test coverage ≥ 90%
- [ ] Integration tests passing
- [ ] No critical or high defects open
- [ ] Test data prepared
- [ ] UAT environment deployed and stable

### 3. Exit Criteria
- [ ] All test cases executed
- [ ] 100% of critical test cases passed
- [ ] ≥95% of high priority test cases passed
- [ ] All critical defects resolved
- [ ] Sign-off obtained from business stakeholders

### 4. Test Environment
| Component | Details |
|-----------|---------|
| URL | https://uat.smartdistributionbd.com |
| Database | UAT snapshot (anonymized production data) |
| Browser Support | Chrome, Firefox, Edge (latest 2 versions) |
| Devices | Desktop, Tablet, Mobile |

### 5. Roles and Responsibilities
| Role | Name | Responsibility |
|------|------|----------------|
| UAT Lead | [Name] | Plan execution, issue triage |
| Business User | [Name] | Execute tests, business validation |
| QA Engineer | [Name] | Support, defect verification |
| Developer | [Name] | Issue resolution |

### 6. Test Schedule
| Phase | Dates | Activities |
|-------|-------|------------|
| Preparation | Week 1 | Test data, environment setup |
| Execution | Week 2-3 | Test case execution |
| Defect Fix | Week 4 | Issue resolution |
| Regression | Week 5 | Re-testing and sign-off |

### 7. Test Cases
[Link to test case document]

### 8. Risk and Mitigation
| Risk | Impact | Mitigation |
|------|--------|------------|
| Incomplete test data | High | Prepare synthetic data backup |
| Environment instability | High | Daily health checks |
| Resource availability | Medium | Backup testers assigned |
```

### 5.2 Test Script Format

**Standard Test Script Template:**
```markdown
# Test Case: [TC-XXX] - [Test Case Title]

## Test Information
| Attribute | Value |
|-----------|-------|
| Test Case ID | TC-LC-001 |
| Title | Create new Letter of Credit |
| Module | LC Management |
| Priority | Critical |
| Test Type | Positive |
| Related Requirements | REQ-LC-001, REQ-LC-002 |
| Preconditions | User logged in with LC Manager role |

## Test Steps
| Step | Action | Expected Result | Actual Result | Status |
|------|--------|-----------------|---------------|--------|
| 1 | Navigate to LC Management → Letters of Credit | LC list view displayed | | |
| 2 | Click "Create" button | LC form opens with draft state | | |
| 3 | Select Supplier: "ABC International" | Supplier populated | | |
| 4 | Select Advising Bank: "City Bank" | Bank populated | | |
| 5 | Select Currency: "USD" | Currency set to USD | | |
| 6 | Enter Amount: "50000" | Amount displayed as $50,000.00 | | |
| 7 | Select LC Type: "Sight" | LC Type set to Sight | | |
| 8 | Set Issue Date: "01/02/2026" | Issue date populated | | |
| 9 | Set Expiry Date: "01/08/2026" | Expiry date populated | | |
| 10 | Click "Save" button | LC saved with auto-generated number (e.g., LC/2026/00001) | | |

## Test Data
| Field | Value |
|-------|-------|
| Supplier | ABC International (Partner ID: 123) |
| Bank | City Bank (Partner ID: 456) |
| Currency | USD |
| Amount | 50,000.00 |

## Expected Outcome
- LC is created successfully
- LC number follows format: LC/YYYY/XXXXX
- LC is in "Draft" state
- Success message displayed: "Letter of Credit created successfully"

## Pass Criteria
- All steps executed without error
- LC visible in list view
- LC details match input data

## Fail Criteria
- Any error during execution
- Data mismatch
- System crash or timeout

## Test Execution
| Date | Tester | Result | Notes |
|------|--------|--------|-------|
| | | | |

## Defects
| Defect ID | Description | Severity | Status |
|-----------|-------------|----------|--------|
| | | | |
```

### 5.3 Sign-Off Criteria

**UAT Sign-Off Template:**
```markdown
# UAT Sign-Off Document

## Project Information
- **Project:** Smart Distribution ERP Implementation
- **Module:** [Module Name]
- **Version:** [Version Number]
- **UAT Period:** [Start Date] to [End Date]

## Test Summary
| Metric | Value |
|--------|-------|
| Total Test Cases | 150 |
| Passed | 145 |
| Failed | 3 |
| Blocked | 2 |
| Not Executed | 0 |
| Pass Rate | 96.7% |

## Defect Summary
| Severity | Total | Open | Closed | Deferred |
|----------|-------|------|--------|----------|
| Critical | 0 | 0 | 0 | 0 |
| High | 2 | 0 | 2 | 0 |
| Medium | 3 | 0 | 3 | 0 |
| Low | 5 | 0 | 5 | 0 |

## Known Issues (Deferred)
| Issue ID | Description | Justification |
|----------|-------------|---------------|
| BUG-123 | Minor alignment issue in report | Cosmetic only, fix in next release |

## Sign-Off
I confirm that the [Module Name] has been tested according to the UAT plan and is acceptable for production deployment.

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Business Owner | | | |
| Department Head | | | |
| QA Lead | | | |
| Project Manager | | | |

## Conditions (if any)
[List any conditions or reservations]
```

---

## 6. PERFORMANCE TESTING STANDARDS

### 6.1 Performance Testing Framework

**Tools:**
- **Load Testing:** Apache JMeter 5.6+, Locust 2.x
- **API Testing:** k6, Artillery
- **Monitoring:** Prometheus + Grafana
- **Profiling:** cProfile, Py-Spy

### 6.2 Response Time Benchmarks

| Operation | Target | Maximum | Measurement Method |
|-----------|--------|---------|-------------------|
| Page Load (Initial) | < 2s | < 4s | Browser DevTools |
| Page Load (Cached) | < 1s | < 2s | Browser DevTools |
| API Response (Simple) | < 200ms | < 500ms | Server logs |
| API Response (Complex) | < 500ms | < 1000ms | Server logs |
| Database Query (Simple) | < 50ms | < 100ms | PostgreSQL logs |
| Database Query (Complex) | < 200ms | < 500ms | PostgreSQL logs |
| Report Generation | < 5s | < 10s | User timing |
| Batch Process (1000 records) | < 1min | < 2min | Processing logs |
| Search Results | < 1s | < 3s | User timing |
| Login | < 1s | < 2s | User timing |

### 6.3 Load Testing with Locust

**Locust Test Script:**
```python
# performance_tests/locustfile.py
"""
Locust performance test for Smart Distribution ERP
Run with: locust -f locustfile.py --host=http://localhost:8069
"""

from locust import HttpUser, task, between, events
from random import choice, randint
import json

class OdooUser(HttpUser):
    """Simulates an Odoo ERP user."""
    wait_time = between(1, 5)  # Wait 1-5 seconds between tasks
    
    def on_start(self):
        """Login when user starts."""
        self.login()
    
    def login(self):
        """Authenticate with Odoo."""
        response = self.client.post(
            '/web/session/authenticate',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'db': 'smart_distribution',
                    'login': 'test_user@smartdistributionbd.com',
                    'password': 'test_password',
                },
            },
            headers={'Content-Type': 'application/json'},
            name="Login",
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('result', {}).get('uid'):
                self.uid = result['result']['uid']
            else:
                self.environment.runner.quit()
    
    @task(5)
    def view_lc_list(self):
        """View LC list - most frequent operation."""
        self.client.post(
            '/web/dataset/call_kw/lc.management/web_search_read',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'web_search_read',
                    'args': [],
                    'kwargs': {
                        'specification': {
                            'name': {},
                            'partner_id': {'fields': {'display_name': {}}},
                            'amount': {},
                            'state': {},
                        },
                        'limit': 80,
                    },
                },
            },
            headers={'Content-Type': 'application/json'},
            name="LC List View",
        )
    
    @task(3)
    def view_lc_form(self):
        """View LC details."""
        lc_id = randint(1, 1000)  # Assuming LCs with IDs 1-1000 exist
        
        self.client.post(
            '/web/dataset/call_kw/lc.management/read',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'read',
                    'args': [[lc_id]],
                    'kwargs': {'fields': ['name', 'partner_id', 'amount', 'state']},
                },
            },
            headers={'Content-Type': 'application/json'},
            name="LC Form View",
        )
    
    @task(2)
    def create_lc(self):
        """Create a new LC."""
        self.client.post(
            '/web/dataset/call_kw/lc.management/create',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'create',
                    'args': [{
                        'partner_id': choice([10, 20, 30, 40, 50]),
                        'advising_bank_id': choice([100, 200, 300]),
                        'currency_id': 2,  # USD
                        'amount': randint(10000, 100000),
                        'lc_type': choice(['sight', 'usance', 'deferred']),
                    }],
                    'kwargs': {},
                },
            },
            headers={'Content-Type': 'application/json'},
            name="Create LC",
        )
    
    @task(1)
    def generate_report(self):
        """Generate LC report."""
        self.client.post(
            '/web/action/load',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'action_id': 'sd_lc_management.action_lc_monthly_report',
                },
            },
            headers={'Content-Type': 'application/json'},
            name="Generate Report",
        )
    
    @task(1)
    def search_lc(self):
        """Search for LCs."""
        search_terms = ['LC/2026', 'ABC', 'sight', 'issued', 'draft']
        
        self.client.post(
            '/web/dataset/call_kw/lc.management/web_search_read',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'web_search_read',
                    'args': [],
                    'kwargs': {
                        'domain': [['name', 'ilike', choice(search_terms)]],
                        'limit': 80,
                    },
                },
            },
            headers={'Content-Type': 'application/json'},
            name="Search LC",
        )


class HeavyUser(OdooUser):
    """Heavy user performing intensive operations."""
    weight = 1
    
    @task(1)
    def batch_update_lcs(self):
        """Perform batch update on multiple LCs."""
        lc_ids = [randint(1, 1000) for _ in range(10)]
        
        self.client.post(
            '/web/dataset/call_kw/lc.management/write',
            json={
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'write',
                    'args': [lc_ids, {'notes': 'Batch update test'}],
                    'kwargs': {},
                },
            },
            headers={'Content-Type': 'application/json'},
            name="Batch Update LC",
        )


# Custom event handlers
@events.request.add_listener
def on_request(request_type, name, response_time, response_length, 
               response, context, exception, **kwargs):
    """Log slow requests."""
    if response_time > 5000:  # 5 seconds
        print(f"SLOW REQUEST: {name} took {response_time}ms")


@events.quitting.add_listener
def on_quitting(environment, **kwargs):
    """Print summary when test ends."""
    print("\n" + "="*50)
    print("PERFORMANCE TEST SUMMARY")
    print("="*50)
    stats = environment.stats
    print(f"Total Requests: {stats.total.num_requests}")
    print(f"Failed Requests: {stats.total.num_failures}")
    print(f"Avg Response Time: {stats.total.avg_response_time:.2f}ms")
    print(f"95th Percentile: {stats.total.get_response_time_percentile(0.95):.2f}ms")
    print(f"99th Percentile: {stats.total.get_response_time_percentile(0.99):.2f}ms")
```

### 6.4 JMeter Test Plan

**JMeter Configuration for ERP Load Testing:**
```xml
<!-- performance_tests/odoo_load_test.jmx -->
<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan version="1.2">
  <hashTree>
    <TestPlan guiclass="TestPlanGui" testname="Smart Distribution ERP Load Test">
      <stringProp name="TestPlan.comments">Performance test for LC Management module</stringProp>
      <boolProp name="TestPlan.functional_mode">false</boolProp>
      <boolProp name="TestPlan.tearDown_on_shutdown">true</boolProp>
      <boolProp name="TestPlan.serialize_threadgroups">false</boolProp>
      <elementProp name="TestPlan.user_defined_variables" elementType="Arguments">
        <collectionProp name="Arguments.arguments">
          <elementProp name="BASE_URL" elementType="Argument">
            <stringProp name="Argument.value">uat.smartdistributionbd.com</stringProp>
          </elementProp>
          <elementProp name="DB_NAME" elementType="Argument">
            <stringProp name="Argument.value">smart_distribution_uat</stringProp>
          </elementProp>
        </collectionProp>
      </elementProp>
    </TestPlan>
    
    <hashTree>
      <!-- Thread Group: Normal Users -->
      <ThreadGroup guiclass="ThreadGroupGui" testname="Normal Users (50)">
        <intProp name="ThreadGroup.num_threads">50</intProp>
        <intProp name="ThreadGroup.ramp_time">300</intProp>
        <longProp name="ThreadGroup.duration">1800</longProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        
        <hashTree>
          <!-- HTTP Request Defaults -->
          <ConfigTestElement guiclass="HttpDefaultsGui" testname="HTTP Defaults">
            <stringProp name="HTTPSampler.domain">${BASE_URL}</stringProp>
            <stringProp name="HTTPSampler.port">8069</stringProp>
            <stringProp name="HTTPSampler.protocol">https</stringProp>
            <stringProp name="HTTPSampler.contentEncoding">UTF-8</stringProp>
          </ConfigTestElement>
          
          <!-- Login Request -->
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testname="Login">
            <stringProp name="HTTPSampler.path">/web/session/authenticate</stringProp>
            <stringProp name="HTTPSampler.method">POST</stringProp>
            <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
            <stringProp name="HTTPSampler.postBody">
              {"jsonrpc": "2.0", "method": "call", "params": 
               {"db": "${DB_NAME}", "login": "${USER}", "password": "${PASS}"}}
            </stringProp>
          </HTTPSamplerProxy>
          
          <!-- View LC List -->
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testname="View LC List">
            <stringProp name="HTTPSampler.path">/web/dataset/call_kw/lc.management/web_search_read</stringProp>
            <stringProp name="HTTPSampler.method">POST</stringProp>
            <boolProp name="HTTPSampler.postBodyRaw">true</boolProp>
            <stringProp name="HTTPSampler.postBody">
              {"jsonrpc": "2.0", "method": "call", "params": 
               {"model": "lc.management", "method": "web_search_read", 
                "args": [], "kwargs": {"limit": 80}}}
            </stringProp>
          </HTTPSamplerProxy>
          
          <!-- Assertions -->
          <ResponseAssertion guiclass="AssertionGui" testname="Response Time < 3s">
            <collectionProp name="Asserion.test_strings">
              <stringProp name="49586">3000</stringProp>
            </collectionProp>
            <stringProp name="Assertion.test_field">Assertion.response_time</stringProp>
            <boolProp name="Assertion.assume_success">false</boolProp>
            <intProp name="Assertion.test_type">6</intProp>
          </ResponseAssertion>
          
          <!-- Listeners -->
          <ResultCollector guiclass="SummaryReport" testname="Summary Report">
            <boolProp name="ResultCollector.error_logging">false</boolProp>
            <objProp>
              <name>saveConfig</name>
              <value class="SampleSaveConfiguration">
                <time>true</time>
                <latency>true</latency>
                <timestamp>true</timestamp>
                <success>true</success>
                <label>true</label>
                <code>true</code>
                <message>true</message>
                <threadName>true</threadName>
                <dataType>false</dataType>
                <encoding>false</encoding>
                <assertions>true</assertions>
                <subresults>true</subresults>
                <responseData>false</responseData>
                <samplerData>false</samplerData>
                <xml>false</xml>
                <fieldNames>true</fieldNames>
                <responseHeaders>false</responseHeaders>
                <requestHeaders>false</requestHeaders>
                <responseDataOnError>true</responseDataOnError>
                <saveAssertionResultsFailureMessage>true</saveAssertionResultsFailureMessage>
                <assertionsResultsToSave>0</assertionsResultsToSave>
              </value>
            </objProp>
            <stringProp name="filename">results/summary_report.csv</stringProp>
          </ResultCollector>
          
          <ResultCollector guiclass="GraphVisualizer" testname="Graph Results">
            <boolProp name="ResultCollector.error_logging">false</boolProp>
          </ResultCollector>
        </hashTree>
      </ThreadGroup>
    </hashTree>
  </hashTree>
</jmeterTestPlan>
```

### 6.5 Database Query Optimization Verification

**Query Performance Test:**
```python
# tests/test_query_performance.py
from odoo.tests.common import TransactionCase, tagged
import time
import logging

_logger = logging.getLogger(__name__)

@tagged('performance')
class TestQueryPerformance(TransactionCase):
    """Tests to verify database query performance."""
    
    def test_lc_list_query_performance(self):
        """Test that LC list query completes within acceptable time."""
        # Create test data
        for i in range(100):
            self.env['lc.management'].create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00 + i,
                'lc_type': 'sight',
            })
        
        # Measure query time
        start_time = time.time()
        lcs = self.env['lc.management'].search_read(
            [],
            ['name', 'partner_id', 'amount', 'state'],
            limit=80,
        )
        end_time = time.time()
        
        query_time_ms = (end_time - start_time) * 1000
        _logger.info(f"LC list query took {query_time_ms:.2f}ms")
        
        self.assertLess(query_time_ms, 500, "Query should complete in under 500ms")
    
    def test_no_n_plus_one_query_in_lc_list(self):
        """Test that LC list view doesn't trigger N+1 queries."""
        from odoo import sql_db
        
        # Get initial query count
        initial_count = sql_db.sql_counter
        
        # Fetch LCs with related data
        lcs = self.env['lc.management'].search([], limit=50)
        
        # Access related fields (this should not trigger additional queries)
        for lc in lcs:
            _ = lc.partner_id.name
            _ = lc.advising_bank_id.name
            _ = lc.currency_id.name
        
        final_count = sql_db.sql_counter
        query_count = final_count - initial_count
        
        _logger.info(f"Total queries for 50 LCs with related data: {query_count}")
        
        # Should be ~3 queries (LCs, partners, banks, currencies with prefetching)
        self.assertLess(query_count, 5, "Should not trigger N+1 queries")
    
    def test_report_query_performance(self):
        """Test monthly report generation performance."""
        # Create 12 months of data
        for month in range(1, 13):
            for _ in range(20):  # 20 LCs per month
                self.env['lc.management'].create({
                    'partner_id': self.supplier.id,
                    'advising_bank_id': self.bank.id,
                    'currency_id': self.usd.id,
                    'amount': 50000.00,
                    'lc_type': 'sight',
                    'issue_date': f'2025-{month:02d}-15',
                })
        
        # Measure report generation
        start_time = time.time()
        report_data = self.env['lc.management'].get_monthly_summary(2025)
        end_time = time.time()
        
        report_time_ms = (end_time - start_time) * 1000
        _logger.info(f"Monthly report generation took {report_time_ms:.2f}ms")
        
        self.assertLess(report_time_ms, 2000, "Report should generate in under 2s")
```

---

## 7. SECURITY TESTING STANDARDS

### 7.1 OWASP Top 10 Compliance

**Security Testing Checklist:**
| OWASP Category | Test Cases | Tools |
|----------------|------------|-------|
| A01: Broken Access Control | Role-based access, URL manipulation, privilege escalation | Manual, Burp Suite |
| A02: Cryptographic Failures | Data encryption, TLS version, certificate validation | SSL Labs, testssl.sh |
| A03: Injection | SQL injection, command injection, LDAP injection | SQLMap, Manual |
| A04: Insecure Design | Business logic flaws, race conditions | Manual review |
| A05: Security Misconfiguration | Default credentials, unnecessary features, error handling | Nuclei, Nikto |
| A06: Vulnerable Components | Dependency scanning, version checking | Snyk, OWASP DC |
| A07: Auth Failures | Password policy, MFA, session management | Manual, OWASP ZAP |
| A08: Data Integrity Failures | Serialization, dependency integrity | Manual |
| A09: Logging Failures | Audit trail, log injection, sensitive data | Manual review |
| A10: SSRF | URL validation, internal resource access | Burp Suite, Manual |

### 7.2 SQL Injection Testing

**Test Cases:**
```python
# tests/test_sql_injection.py
from odoo.tests.common import HttpCase, tagged

@tagged('security')
class TestSqlInjection(HttpCase):
    """Security tests for SQL injection vulnerabilities."""
    
    def test_search_sql_injection_attempt(self):
        """Test that search parameters are properly sanitized."""
        malicious_inputs = [
            "'; DROP TABLE lc_management; --",
            "1' OR '1'='1",
            "1 UNION SELECT * FROM res_users--",
            "'; DELETE FROM lc_management WHERE '1'='1",
        ]
        
        for payload in malicious_inputs:
            # Attempt search with malicious input
            result = self.env['lc.management'].search([
                ('name', 'ilike', payload),
            ])
            
            # Should not raise error or return unexpected results
            # The search should be safely parameterized
            self.assertIsInstance(result, type(self.env['lc.management']))
    
    def test_domain_sql_injection(self):
        """Test that domain expressions are safe from injection."""
        malicious_domain = [
            ('name', '=', "test'; DROP TABLE lc_management; --"),
        ]
        
        # This should not execute the malicious SQL
        try:
            result = self.env['lc.management'].search(malicious_domain)
        except Exception as e:
            # Should be a validation error, not SQL execution
            self.assertNotIn('drop', str(e).lower())
    
    def test_rpc_sql_injection_protection(self):
        """Test RPC endpoints for SQL injection protection."""
        response = self.url_open(
            '/web/dataset/call_kw/lc.management/search_read',
            data=json.dumps({
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'search_read',
                    'args': [],
                    'kwargs': {
                        'domain': [['name', 'ilike', "'; DROP TABLE lc_management; --"]],
                    },
                },
            }),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        
        # Should return normal response, not execute SQL
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertNotIn('error', data)
```

### 7.3 XSS Testing

```python
# tests/test_xss.py
from odoo.tests.common import HttpCase, tagged

@tagged('security')
class TestXssProtection(HttpCase):
    """Security tests for XSS vulnerabilities."""
    
    xss_payloads = [
        '<script>alert("XSS")</script>',
        '<img src=x onerror=alert("XSS")>',
        'javascript:alert("XSS")',
        '<svg onload=alert("XSS")>',
        '"><script>alert(String.fromCharCode(88,83,83))</script>',
    ]
    
    def test_create_with_xss_payload(self):
        """Test that XSS payloads in fields are sanitized."""
        for payload in self.xss_payloads:
            lc = self.env['lc.management'].create({
                'partner_id': self.supplier.id,
                'advising_bank_id': self.bank.id,
                'currency_id': self.usd.id,
                'amount': 50000.00,
                'lc_type': 'sight',
                'notes': payload,  # Attempt XSS in notes field
            })
            
            # Read back the value
            notes = lc.notes
            
            # Script tags should be escaped or stripped
            self.assertNotIn('<script>', notes.lower())
            self.assertNotIn('javascript:', notes.lower())
    
    def test_api_response_xss_protection(self):
        """Test that API responses escape HTML content."""
        payload = '<script>alert("XSS")</script>'
        
        lc = self.env['lc.management'].create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
            'notes': payload,
        })
        
        response = self.url_open(f'/api/lc/v1/{lc.id}')
        content = response.content.decode('utf-8')
        
        # Response should contain escaped content
        self.assertNotIn('<script>', content)
        self.assertIn('&lt;script&gt;', content)  # HTML encoded
```

### 7.4 Authentication/Authorization Testing

```python
# tests/test_auth_security.py
from odoo.tests.common import HttpCase, tagged
from odoo.exceptions import AccessError

@tagged('security')
class TestAuthenticationAuthorization(HttpCase):
    """Security tests for authentication and authorization."""
    
    def test_unauthenticated_api_access_denied(self):
        """Test that API requires authentication."""
        # Logout
        self.url_open('/web/session/logout')
        
        # Attempt API call without authentication
        response = self.url_open(
            '/web/dataset/call_kw/lc.management/search_read',
            data=json.dumps({
                'jsonrpc': '2.0',
                'method': 'call',
                'params': {
                    'model': 'lc.management',
                    'method': 'search_read',
                    'args': [],
                    'kwargs': {},
                },
            }),
            headers={'Content-Type': 'application/json'},
            method='POST',
        )
        
        # Should redirect to login or return 401
        self.assertIn(response.status_code, [302, 401, 403])
    
    def test_unauthorized_model_access(self):
        """Test that users cannot access data without proper permissions."""
        # Create a user with no LC permissions
        restricted_user = self.env['res.users'].create({
            'name': 'Restricted User',
            'login': 'restricted@test.com',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],  # Only basic user
        })
        
        restricted_env = self.env(user=restricted_user)
        
        # Attempt to access LC records
        with self.assertRaises(AccessError):
            restricted_env['lc.management'].search([])
    
    def test_horizontal_privilege_escalation(self):
        """Test that users cannot access other users' private data."""
        # Create LC for user 1
        user1 = self.env['res.users'].create({
            'name': 'User 1',
            'login': 'user1@test.com',
            'groups_id': [(6, 0, [self.env.ref('sd_lc_management.group_lc_user').id])],
        })
        
        user1_env = self.env(user=user1)
        
        # User 1 creates an LC
        lc = user1_env['lc.management'].create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        # Create user 2
        user2 = self.env['res.users'].create({
            'name': 'User 2',
            'login': 'user2@test.com',
            'groups_id': [(6, 0, [self.env.ref('sd_lc_management.group_lc_user').id])],
        })
        
        user2_env = self.env(user=user2)
        
        # User 2 should not see User 1's LC (if record rules are in place)
        user2_lcs = user2_env['lc.management'].search([('id', '=', lc.id)])
        self.assertFalse(user2_lcs)
    
    def test_vertical_privilege_escalation(self):
        """Test that regular users cannot perform admin actions."""
        # Create regular LC user
        regular_user = self.env['res.users'].create({
            'name': 'Regular LC User',
            'login': 'regular@test.com',
            'groups_id': [(6, 0, [self.env.ref('sd_lc_management.group_lc_user').id])],
        })
        
        regular_env = self.env(user=regular_user)
        
        # Regular user should not be able to delete LCs
        lc = self.env['lc.management'].create({
            'partner_id': self.supplier.id,
            'advising_bank_id': self.bank.id,
            'currency_id': self.usd.id,
            'amount': 50000.00,
            'lc_type': 'sight',
        })
        
        with self.assertRaises(AccessError):
            regular_env['lc.management'].browse(lc.id).unlink()
    
    def test_password_strength_enforcement(self):
        """Test that weak passwords are rejected."""
        weak_passwords = [
            '123456',
            'password',
            'abc123',
            'qwerty',
        ]
        
        for password in weak_passwords:
            with self.subTest(password=password):
                with self.assertRaises(Exception):
                    self.env['res.users'].create({
                        'name': 'Test User',
                        'login': f'test_{password}@test.com',
                        'password': password,
                    })
    
    def test_session_timeout(self):
        """Test that sessions expire after inactivity."""
        # This would require manipulating session timeout settings
        # and verifying that the session is invalidated
        pass
```

---

## 8. REGRESSION TESTING STANDARDS

### 8.1 Automated Regression Suite

**Regression Test Organization:**
```
tests/
├── test_regression_critical.py      # Critical path tests (run every build)
├── test_regression_high.py          # High priority tests (run nightly)
├── test_regression_medium.py        # Medium priority tests (run weekly)
├── test_regression_low.py           # Low priority tests (run before release)
└── test_regression_smoke.py         # Quick smoke tests (run after deploy)
```

**Regression Test Categories:**
| Priority | Frequency | Test Count | Execution Time |
|----------|-----------|------------|----------------|
| Critical | Every build | ~50 | < 5 minutes |
| High | Nightly | ~100 | < 15 minutes |
| Medium | Weekly | ~200 | < 30 minutes |
| Low | Pre-release | ~150 | < 45 minutes |
| Smoke | Post-deploy | ~20 | < 3 minutes |

### 8.2 CI/CD Integration

**GitHub Actions Workflow:**
```yaml
# .github/workflows/test.yml
name: Test Suite

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]
  schedule:
    # Run nightly at 2 AM
    - cron: '0 2 * * *'

jobs:
  unit-tests:
    runs-on: ubuntu-24.04
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-test.txt
      
      - name: Run Critical Regression Tests
        run: |
          ./odoo-bin -d test_db \
            --test-enable \
            -i sd_lc_management \
            --test-tags 'critical' \
            --stop-after-init
      
      - name: Run Coverage
        run: |
          coverage run --source=./addons/sd_lc_management \
            ./odoo-bin -d test_db --test-enable -i sd_lc_management --stop-after-init
          coverage xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml
          fail_ci_if_error: true

  integration-tests:
    runs-on: ubuntu-24.04
    needs: unit-tests
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: test_db
        ports:
          - 5432:5432
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Integration Tests
        run: |
          ./odoo-bin -d test_db \
            --test-enable \
            -i sd_lc_management \
            --test-tags 'integration' \
            --stop-after-init

  security-tests:
    runs-on: ubuntu-24.04
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Bandit Security Scan
        run: |
          pip install bandit
          bandit -r addons/sd_lc_management/ -f json -o bandit-report.json
      
      - name: Upload Security Report
        uses: actions/upload-artifact@v3
        with:
          name: security-report
          path: bandit-report.json

  performance-tests:
    runs-on: ubuntu-24.04
    if: github.event_name == 'schedule' || contains(github.ref, 'release')
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Install Locust
        run: pip install locust
      
      - name: Run Performance Tests
        run: |
          locust -f performance_tests/locustfile.py \
            --headless \
            --users 100 \
            --spawn-rate 10 \
            --run-time 5m \
            --host http://localhost:8069
```

---

## 9. TEST DATA MANAGEMENT

### 9.1 Synthetic Data Generation

**Faker-based Test Data Generator:**
```python
# tests/data_generator.py
"""Test data generator for Smart Distribution ERP."""

from faker import Faker
from faker.providers import company, date_time, lorem
import random

fake = Faker()
Faker.seed(12345)  # Reproducible data

class TestDataGenerator:
    """Generate realistic test data for ERP testing."""
    
    LC_TYPES = ['sight', 'usance', 'deferred', 'revolving', 'back_to_back', 'standby']
    CURRENCIES = ['USD', 'EUR', 'GBP', 'CNY']
    LC_STATES = ['draft', 'submitted', 'approved', 'issued', 'utilized', 'closed', 'cancelled']
    
    @staticmethod
    def generate_supplier():
        """Generate supplier partner data."""
        return {
            'name': fake.company() + ' Ltd',
            'is_company': True,
            'supplier_rank': 1,
            'street': fake.street_address(),
            'city': fake.city(),
            'zip': fake.postcode(),
            'country_id': random.choice([1, 2, 3, 4, 5]),  # IDs for countries
            'phone': fake.phone_number(),
            'email': fake.company_email(),
            'website': fake.url(),
        }
    
    @staticmethod
    def generate_bank():
        """Generate bank partner data."""
        bank_names = [
            'HSBC', 'Citibank', 'Standard Chartered', 'DBS', 'UBS',
            'Deutsche Bank', 'Barclays', 'Santander', 'BNP Paribas',
        ]
        return {
            'name': random.choice(bank_names) + ' ' + fake.city(),
            'is_company': True,
            'street': fake.street_address(),
            'city': fake.city(),
            'country_id': random.choice([1, 2, 3, 4, 5]),
        }
    
    @staticmethod
    def generate_lc(supplier_id, bank_id, currency_id):
        """Generate LC data."""
        issue_date = fake.date_between(start_date='-1y', end_date='today')
        expiry_date = fake.date_between(start_date=issue_date, end_date='+6m')
        
        return {
            'partner_id': supplier_id,
            'advising_bank_id': bank_id,
            'currency_id': currency_id,
            'amount': round(random.uniform(10000, 500000), 2),
            'lc_type': random.choice(TestDataGenerator.LC_TYPES),
            'issue_date': issue_date.isoformat(),
            'expiry_date': expiry_date.isoformat(),
            'shipment_date': fake.date_between(start_date=issue_date, end_date=expiry_date).isoformat(),
            'state': random.choices(
                TestDataGenerator.LC_STATES,
                weights=[10, 15, 10, 40, 15, 5, 5]  # Weighted distribution
            )[0],
            'notes': fake.text(max_nb_chars=200),
        }
    
    @staticmethod
    def generate_product():
        """Generate product data."""
        product_names = [
            'SmartCare Wet Wipes', 'Ermani Air Freshener', 'Premium Detergent',
            'Hand Sanitizer', 'Facial Tissue', 'Kitchen Towel',
        ]
        return {
            'name': random.choice(product_names) + ' - ' + fake.color_name(),
            'type': 'product',
            'purchase_method': 'purchase',
            'standard_price': round(random.uniform(10, 100), 2),
            'list_price': round(random.uniform(15, 150), 2),
            'default_code': fake.bothify(text='PROD-####'),
        }
    
    @classmethod
    def create_test_dataset(cls, env, num_lcs=100, num_suppliers=10, num_banks=5):
        """Create a complete test dataset."""
        # Create suppliers
        suppliers = env['res.partner'].create([
            cls.generate_supplier() for _ in range(num_suppliers)
        ])
        
        # Create banks
        banks = env['res.partner'].create([
            cls.generate_bank() for _ in range(num_banks)
        ])
        
        # Get currency
        usd = env.ref('base.USD')
        
        # Create LCs
        lc_data = [
            cls.generate_lc(
                random.choice(suppliers).id,
                random.choice(banks).id,
                usd.id,
            )
            for _ in range(num_lcs)
        ]
        
        lcs = env['lc.management'].create(lc_data)
        
        return {
            'suppliers': suppliers,
            'banks': banks,
            'lcs': lcs,
        }
```

### 9.2 Test Data Security

**Guidelines:**
1. **Never use production data directly** - Always anonymize or use synthetic data
2. **PII Masking** - Replace real names, emails, phones with fake data
3. **Credential Isolation** - Use unique test credentials
4. **Data Cleanup** - Clean up test data after test execution

**Anonymization Script:**
```python
# scripts/anonymize_data.py
"""Anonymize production data for testing."""

from faker import Faker

fake = Faker()

def anonymize_partners(env):
    """Anonymize partner data."""
    partners = env['res.partner'].search([
        ('is_company', '=', True),
        ('supplier_rank', '>', 0),
    ])
    
    for partner in partners:
        partner.write({
            'name': fake.company(),
            'street': fake.street_address(),
            'city': fake.city(),
            'zip': fake.postcode(),
            'phone': fake.phone_number(),
            'email': fake.company_email(),
            'vat': fake.bothify(text='##-####-####'),
        })

def anonymize_users(env):
    """Anonymize user data."""
    users = env['res.users'].search([
        ('id', '!=', 1),  # Exclude admin
    ])
    
    for user in users:
        user.write({
            'name': fake.name(),
            'login': fake.email(),
        })
        # Reset password to random value
        user._set_password(fake.password(length=20))

def anonymize_lc_data(env):
    """Anonymize LC-specific data."""
    lcs = env['lc.management'].search([])
    
    for lc in lcs:
        lc.write({
            'notes': fake.text(max_nb_chars=500),
            'internal_notes': fake.text(max_nb_chars=500),
        })
```

---

## 10. TEST DOCUMENTATION STANDARDS

### 10.1 Test Plan Format

```markdown
# Test Plan: [Feature/Module Name]
## Document ID: TST-XXX

### 1. Introduction
#### 1.1 Purpose
[Describe the purpose of this test plan]

#### 1.2 Scope
**In Scope:**
- [List features to be tested]

**Out of Scope:**
- [List features not tested]

### 2. Test Strategy
#### 2.1 Test Levels
| Level | Approach | Responsibility |
|-------|----------|----------------|
| Unit | Automated | Developers |
| Integration | Automated | Developers/QA |
| System | Mixed | QA |
| UAT | Manual | Business Users |

#### 2.2 Test Types
- [ ] Functional Testing
- [ ] Regression Testing
- [ ] Performance Testing
- [ ] Security Testing
- [ ] Usability Testing

### 3. Test Environment
| Component | Specification |
|-----------|---------------|
| Application Server | Ubuntu 24.04, Odoo 19 CE |
| Database | PostgreSQL 15 |
| Browser | Chrome 120+, Firefox 121+ |
| Hardware | 8 CPU, 32GB RAM |

### 4. Test Schedule
| Phase | Start | End | Deliverables |
|-------|-------|-----|--------------|
| Planning | | | Test Plan |
| Preparation | | | Test Data, Scripts |
| Execution | | | Test Results |
| Reporting | | | Test Report |

### 5. Resources
| Role | Name | Allocation |
|------|------|------------|
| Test Lead | | 100% |
| QA Engineer | | 100% |
| Developer | | 25% |

### 6. Risks and Mitigation
| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| | | | |

### 7. Entry/Exit Criteria
#### Entry Criteria
- [ ] Code complete
- [ ] Unit tests passing
- [ ] Test environment ready

#### Exit Criteria
- [ ] All test cases executed
- [ ] 95% test cases passed
- [ ] No critical defects open

### 8. Approvals
| Role | Name | Signature | Date |
|------|------|-----------|------|
| | | | |
```

### 10.2 Test Case Template

| Field | Description |
|-------|-------------|
| **Test Case ID** | Unique identifier (e.g., TC-LC-001) |
| **Title** | Brief description of what is being tested |
| **Module** | Module/feature being tested |
| **Priority** | Critical/High/Medium/Low |
| **Preconditions** | Required state before test execution |
| **Test Data** | Input data required for the test |
| **Steps** | Numbered list of actions to perform |
| **Expected Result** | Expected outcome for each step |
| **Actual Result** | Actual outcome (filled during execution) |
| **Status** | Pass/Fail/Blocked/Not Executed |
| **Defect ID** | Link to defect if failed |
| **Executed By** | Name of tester |
| **Execution Date** | Date of execution |
| **Remarks** | Additional notes |

### 10.3 Bug Report Template

```markdown
# Bug Report

## Bug Information
| Field | Value |
|-------|-------|
| **Bug ID** | BUG-XXX (auto-generated) |
| **Title** | [Brief description] |
| **Severity** | Critical/High/Medium/Low |
| **Priority** | P1/P2/P3/P4 |
| **Status** | New/Open/Resolved/Closed |
| **Reported By** | |
| **Reported Date** | |
| **Environment** | |
| **Module** | |
| **Version** | |

## Description
[Detailed description of the bug]

## Steps to Reproduce
1. [Step 1]
2. [Step 2]
3. [Step 3]

## Expected Result
[What should happen]

## Actual Result
[What actually happens]

## Evidence
- **Screenshots:** [Attach]
- **Logs:** [Attach relevant logs]
- **Video:** [Attach if applicable]

## Impact
[Business impact description]

## Workaround
[If any workaround exists]

## Root Cause Analysis
[To be filled by developer]

## Fix Verification
| Field | Value |
|-------|-------|
| **Fixed By** | |
| **Fixed Date** | |
| **Fix Version** | |
| **Verified By** | |
| **Verification Date** | |
| **Verification Result** | Pass/Fail |
```

---

## 11. CI/CD INTEGRATION

### 11.1 Pre-Commit Hooks

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: pylint
        name: pylint
        entry: pylint
        language: system
        types: [python]
        args: ['--rcfile=.pylintrc']
        
      - id: pytest-unit
        name: pytest-unit
        entry: pytest
        language: system
        types: [python]
        args: ['-v', '-m', 'not integration and not slow']
        pass_filenames: false
        
      - id: security-check
        name: security-check
        entry: bandit
        language: system
        types: [python]
        args: ['-r', 'addons/sd_lc_management/', '-ll']
```

### 11.2 Test Automation Pipeline

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         TEST AUTOMATION PIPELINE                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  DEVELOPER COMMIT                                                        │
│       │                                                                  │
│       ▼                                                                  │
│  ┌─────────────────┐                                                     │
│  │  PRE-COMMIT     │  Unit tests, Linting, Security scan                │
│  │  HOOKS          │  < 2 minutes                                       │
│  └────────┬────────┘                                                     │
│           │                                                              │
│           ▼                                                              │
│  ┌─────────────────┐                                                     │
│  │  CI: BUILD      │  Install dependencies, Build                       │
│  │  (GitHub)       │                                                    │
│  └────────┬────────┘                                                     │
│           │                                                              │
│           ▼                                                              │
│  ┌─────────────────┐                                                     │
│  │  CI: UNIT TEST  │  Run unit tests (90%+ coverage)                    │
│  │  (Critical)     │  < 5 minutes                                       │
│  └────────┬────────┘                                                     │
│           │                                                              │
│           ▼                                                              │
│  ┌─────────────────┐                                                     │
│  │  CI: INTEGRATION│  Run integration tests                             │
│  │  TEST           │  < 15 minutes                                      │
│  └────────┬────────┘                                                     │
│           │                                                              │
│           ▼                                                              │
│  ┌─────────────────┐                                                     │
│  │  CI: SECURITY   │  Bandit, Dependency scan                           │
│  │  SCAN           │                                                    │
│  └────────┬────────┘                                                     │
│           │                                                              │
│           ▼                                                              │
│  ┌─────────────────┐                                                     │
│  │  DEPLOY TO UAT  │  Automated deployment                              │
│  │                 │                                                    │
│  └────────┬────────┘                                                     │
│           │                                                              │
│           ▼                                                              │
│  ┌─────────────────┐     ┌─────────────────┐                            │
│  │  UAT TESTING    │────▶│  MANUAL QA      │                            │
│  │  (Automated)    │     │  (Exploratory)  │                            │
│  └─────────────────┘     └─────────────────┘                            │
│                                                                          │
│  NIGHTLY (2 AM)                                                          │
│  ┌─────────────────┐                                                     │
│  │  FULL REGRESSION│  All tests, Performance tests                      │
│  │  SUITE          │  < 60 minutes                                      │
│  └─────────────────┘                                                     │
│                                                                          │
│  WEEKLY (SUNDAY)                                                         │
│  ┌─────────────────┐                                                     │
│  │  LOAD TESTING   │  Locust/JMeter load tests                          │
│  │                 │  100 concurrent users                              │
│  └─────────────────┘                                                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 12. APPENDICES

### Appendix A: Test Execution Commands

```bash
# Run all unit tests
./odoo-bin -d test_db --test-enable -i sd_lc_management --stop-after-init

# Run specific test file
./odoo-bin -d test_db --test-enable -i sd_lc_management \
  --test-file=addons/sd_lc_management/tests/test_lc_management.py \
  --stop-after-init

# Run tests by tag
./odoo-bin -d test_db --test-enable -i sd_lc_management \
  --test-tags '/sd_lc_management:TestLcManagement' \
  --stop-after-init

# Run with coverage
coverage run --source=./addons/sd_lc_management \
  ./odoo-bin -d test_db --test-enable -i sd_lc_management --stop-after-init
coverage report -m
coverage html

# Run JavaScript tests
npm test
npm run test:unit
npm run test:integration

# Run Locust performance tests
locust -f performance_tests/locustfile.py --host=http://localhost:8069

# Run security scan
bandit -r addons/sd_lc_management/ -f json -o security-report.json
```

### Appendix B: Testing Tools Reference

| Tool | Purpose | Version | Documentation |
|------|---------|---------|---------------|
| Python unittest | Unit testing | Built-in | docs.python.org |
| pytest | Advanced testing | 7.4+ | pytest.org |
| coverage.py | Code coverage | 7.3+ | coverage.readthedocs.io |
| Bandit | Security scanning | 1.7+ | bandit.readthedocs.io |
| Locust | Load testing | 2.x | locust.io |
| JMeter | Load testing | 5.6+ | jmeter.apache.org |
| Playwright | E2E testing | 1.40+ | playwright.dev |
| Faker | Test data generation | 19+ | faker.readthedocs.io |
| freezegun | Time mocking | 1.2+ | github.com/spulec/freezegun |

### Appendix C: Test Metrics Dashboard

**Key Metrics to Track:**

| Metric | Target | Frequency |
|--------|--------|-----------|
| Code Coverage | ≥90% | Daily |
| Test Pass Rate | ≥95% | Per build |
| Defect Density | <2/1000 LOC | Per release |
| Mean Time to Detect | <1 hour | Continuous |
| Test Execution Time | <15 min | Per build |
| Flaky Test Rate | <1% | Weekly |

### Appendix D: Testing Checklist

**Pre-Development:**
- [ ] Test strategy defined
- [ ] Test data prepared
- [ ] Environment configured

**During Development:**
- [ ] Unit tests written
- [ ] Code coverage meets target
- [ ] Static analysis passes

**Pre-Release:**
- [ ] Integration tests pass
- [ ] Regression suite executed
- [ ] Security scan clear
- [ ] Performance benchmarks met
- [ ] UAT completed and signed off

---

**Document End**

*This document is a living document and should be updated as testing practices evolve throughout the project lifecycle.*
