# Phase 16: Testing, UAT & Quality Assurance
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-017 |
| **Version** | 1.0 |
| **Phase Number** | Phase 16 |
| **Phase Duration** | Week 29 - Week 31 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer + All Team |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Custom `sd_credit_control` replaced by OCA `account_credit_control` + `partner_credit_limit`; `sd_approval_workflow` replaced by OCA `base_tier_validation`; `sd_expiry_alert` replaced by native Odoo 19 `product_expiry`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Execute comprehensive unit testing | Critical |
| 2 | Perform integration testing | Critical |
| 3 | Conduct system testing | Critical |
| 4 | Execute User Acceptance Testing (UAT) | Critical |
| 5 | Perform performance testing | High |
| 6 | Conduct security testing | Critical |
| 7 | Execute regression testing | High |
| 8 | Document all test cases | High |
| 9 | Create bug tracking and resolution process | High |
| 10 | Achieve 80%+ code coverage | High |

### 1.2 Testing Strategy

```
┌─────────────────────────────────────────────────────────────────┐
│                    TESTING PYRAMID                               │
│                                                                  │
│                         ┌─────────┐                              │
│                        /   UAT    \                              │
│                       /  Testing   \                             │
│                      ├─────────────┤                             │
│                     /   System      \                            │
│                    /    Testing      \                           │
│                   ├───────────────────┤                          │
│                  /    Integration      \                         │
│                 /      Testing          \                        │
│                ├─────────────────────────┤                       │
│               /        Unit Testing        \                     │
│              /    (Foundation - Most Tests) \                    │
│             └─────────────────────────────────┘                  │
│                                                                  │
│  Coverage Target: 80%+                                           │
│  Critical Modules: 90%+                                          │
└─────────────────────────────────────────────────────────────────┘
```

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | Unit test suite | Python/pytest |
| 2 | Integration test suite | Python/pytest |
| 3 | UAT test cases | Document |
| 4 | Performance test results | Report |
| 5 | Security audit report | Document |
| 6 | Bug tracking log | Spreadsheet |
| 7 | Test coverage report | HTML Report |
| 8 | UAT sign-off document | Document |

---

## 2. Milestone 1: Unit Testing Framework

### 2.1 Test Configuration

```python
# tests/conftest.py
import pytest
from odoo.tests.common import TransactionCase, tagged
from odoo import fields


@pytest.fixture
def env():
    """Provide Odoo environment for tests."""
    from odoo.tests.common import TransactionCase
    case = TransactionCase()
    case.setUp()
    return case.env


@pytest.fixture
def company(env):
    """Create test company."""
    return env['res.company'].create({
        'name': 'Test Company',
        'currency_id': env.ref('base.BDT').id,
    })


@pytest.fixture
def partner(env):
    """Create test partner."""
    return env['res.partner'].create({
        'name': 'Test Customer',
        'email': 'test@example.com',
        'phone': '+8801712345678',
    })


@pytest.fixture
def product(env):
    """Create test product."""
    return env['product.product'].create({
        'name': 'Test Product',
        'type': 'product',
        'list_price': 100.0,
        'standard_price': 50.0,
    })


@pytest.fixture
def warehouse(env, company):
    """Create test warehouse."""
    return env['stock.warehouse'].search([
        ('company_id', '=', company.id)
    ], limit=1)
```

### 2.2 Unit Test Examples

```python
# tests/test_lc_management.py
from odoo.tests.common import TransactionCase, tagged
from odoo.exceptions import UserError, ValidationError
from datetime import date, timedelta


@tagged('post_install', '-at_install')
class TestLcManagement(TransactionCase):
    """Test cases for LC Management Module"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Create test data
        cls.currency_usd = cls.env.ref('base.USD')
        cls.bank = cls.env['res.bank'].create({
            'name': 'Test Bank',
            'bic': 'TESTBD2X',
        })
        cls.supplier = cls.env['res.partner'].create({
            'name': 'Test Supplier',
            'supplier_rank': 1,
        })

    def test_lc_creation(self):
        """Test LC Master creation."""
        lc = self.env['sd.lc.master'].create({
            'applicant_bank_id': self.bank.id,
            'beneficiary_id': self.supplier.id,
            'lc_value': 10000.0,
            'currency_id': self.currency_usd.id,
            'opening_date': date.today(),
            'expiry_date': date.today() + timedelta(days=90),
        })

        self.assertTrue(lc.name)
        self.assertEqual(lc.state, 'draft')
        self.assertEqual(lc.lc_value, 10000.0)

    def test_lc_workflow(self):
        """Test LC state transitions."""
        lc = self.env['sd.lc.master'].create({
            'applicant_bank_id': self.bank.id,
            'beneficiary_id': self.supplier.id,
            'lc_value': 10000.0,
            'currency_id': self.currency_usd.id,
            'opening_date': date.today(),
            'expiry_date': date.today() + timedelta(days=90),
        })

        # Apply
        lc.action_apply()
        self.assertEqual(lc.state, 'applied')

        # Open
        lc.lc_number = 'LC-TEST-001'
        lc.action_open()
        self.assertEqual(lc.state, 'opened')

    def test_lc_value_validation(self):
        """Test LC value must be positive."""
        with self.assertRaises(ValidationError):
            self.env['sd.lc.master'].create({
                'applicant_bank_id': self.bank.id,
                'beneficiary_id': self.supplier.id,
                'lc_value': -100.0,  # Invalid negative value
                'currency_id': self.currency_usd.id,
                'opening_date': date.today(),
                'expiry_date': date.today() + timedelta(days=90),
            })

    def test_lc_expiry_validation(self):
        """Test LC expiry must be after opening date."""
        with self.assertRaises(ValidationError):
            self.env['sd.lc.master'].create({
                'applicant_bank_id': self.bank.id,
                'beneficiary_id': self.supplier.id,
                'lc_value': 10000.0,
                'currency_id': self.currency_usd.id,
                'opening_date': date.today(),
                'expiry_date': date.today() - timedelta(days=10),  # Past date
            })

    def test_lc_amendment(self):
        """Test LC amendment creation."""
        lc = self.env['sd.lc.master'].create({
            'applicant_bank_id': self.bank.id,
            'beneficiary_id': self.supplier.id,
            'lc_value': 10000.0,
            'currency_id': self.currency_usd.id,
            'opening_date': date.today(),
            'expiry_date': date.today() + timedelta(days=90),
        })
        lc.action_apply()
        lc.lc_number = 'LC-TEST-002'
        lc.action_open()

        # Create amendment
        amendment = self.env['sd.lc.amendment'].create({
            'lc_id': lc.id,
            'amendment_type': 'value',
            'old_value': 10000.0,
            'new_value': 15000.0,
            'reason': 'Increase quantity',
        })

        self.assertEqual(amendment.state, 'draft')


@tagged('post_install', '-at_install')
class TestCreditControl(TransactionCase):
    """Test cases for Credit Control Module"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.customer = cls.env['res.partner'].create({
            'name': 'Test Customer',
            'customer_rank': 1,
        })

    def test_credit_limit_setting(self):
        """Test setting credit limit on partner."""
        self.customer.write({
            'credit_limit': 50000.0,
            'credit_limit_enabled': True,
        })

        self.assertEqual(self.customer.credit_limit, 50000.0)
        self.assertTrue(self.customer.credit_limit_enabled)

    def test_credit_check_on_sale(self):
        """Test credit check when creating sale order."""
        self.customer.write({
            'credit_limit': 1000.0,
            'credit_limit_enabled': True,
        })

        product = self.env['product.product'].create({
            'name': 'Test Product',
            'type': 'consu',
            'list_price': 2000.0,
        })

        # Create sale order exceeding credit limit
        sale = self.env['sale.order'].create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 1,
                'price_unit': 2000.0,
            })],
        })

        # Should require credit approval
        # Implementation depends on module design


@tagged('post_install', '-at_install')
class TestVatCalculation(TransactionCase):
    """Test cases for VAT/AIT Module"""

    def test_mushak_63_creation(self):
        """Test Mushak 6.3 creation from invoice."""
        # Create customer invoice
        partner = self.env['res.partner'].create({
            'name': 'Test Customer',
            'vat': '123456789012',  # BIN
        })

        product = self.env['product.product'].create({
            'name': 'Test Product',
            'type': 'consu',
            'list_price': 1000.0,
        })

        invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': partner.id,
            'invoice_line_ids': [(0, 0, {
                'product_id': product.id,
                'quantity': 1,
                'price_unit': 1000.0,
            })],
        })
        invoice.action_post()

        # Create Mushak 6.3
        mushak = self.env['sd.mushak.6.3'].create_from_invoice(invoice)

        self.assertTrue(mushak.name)
        self.assertEqual(mushak.invoice_id, invoice)
        self.assertEqual(mushak.customer_bin, '123456789012')

    def test_ait_calculation_with_tin(self):
        """Test AIT calculation for vendor with TIN."""
        vendor = self.env['res.partner'].create({
            'name': 'Test Vendor',
            'vat': '123456789',  # TIN
            'supplier_rank': 1,
        })

        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': vendor.id,
            'vendor_tin': vendor.vat,
            'transaction_type': 'goods',
            'base_amount': 10000.0,
        })

        # With TIN: 5%
        self.assertEqual(deduction.ait_rate, 5.0)
        self.assertEqual(deduction.ait_amount, 500.0)
        self.assertEqual(deduction.net_payable, 9500.0)

    def test_ait_calculation_without_tin(self):
        """Test AIT calculation for vendor without TIN."""
        vendor = self.env['res.partner'].create({
            'name': 'Test Vendor No TIN',
            'supplier_rank': 1,
        })

        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': vendor.id,
            'transaction_type': 'goods',
            'base_amount': 10000.0,
        })

        # Without TIN: 7.5%
        self.assertEqual(deduction.ait_rate, 7.5)
        self.assertEqual(deduction.ait_amount, 750.0)
        self.assertEqual(deduction.net_payable, 9250.0)
```

---

## 3. Milestone 2: Integration Testing

### 3.1 Integration Test Cases

```python
# tests/test_integration.py
from odoo.tests.common import TransactionCase, tagged
from datetime import date, timedelta


@tagged('post_install', '-at_install')
class TestLcToPurchaseIntegration(TransactionCase):
    """Integration tests: LC to Purchase flow"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.currency_usd = cls.env.ref('base.USD')
        cls.bank = cls.env['res.bank'].create({'name': 'Test Bank'})
        cls.supplier = cls.env['res.partner'].create({
            'name': 'Import Supplier',
            'supplier_rank': 1,
        })
        cls.product = cls.env['product.product'].create({
            'name': 'Imported Product',
            'type': 'product',
            'standard_price': 100.0,
        })

    def test_full_import_cycle(self):
        """Test complete import cycle: LC -> PO -> GRN -> Landing Cost."""
        # 1. Create LC
        lc = self.env['sd.lc.master'].create({
            'applicant_bank_id': self.bank.id,
            'beneficiary_id': self.supplier.id,
            'lc_value': 10000.0,
            'currency_id': self.currency_usd.id,
            'opening_date': date.today(),
            'expiry_date': date.today() + timedelta(days=90),
        })
        lc.action_apply()
        lc.lc_number = 'LC-INT-001'
        lc.action_open()

        # 2. Create Purchase Order linked to LC
        po = self.env['purchase.order'].create({
            'partner_id': self.supplier.id,
            'lc_id': lc.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_qty': 100,
                'price_unit': 100.0,
            })],
        })
        po.button_confirm()

        self.assertEqual(po.state, 'purchase')

        # 3. Receive goods
        picking = po.picking_ids[0]
        picking.move_ids.write({'quantity': 100})
        picking.button_validate()

        # 4. Create Landing Cost
        landing_cost = self.env['sd.landing.cost'].create({
            'lc_id': lc.id,
            'purchase_order_id': po.id,
            'fob_value': 10000.0,
            'freight_cost': 500.0,
            'insurance_cost': 100.0,
        })

        self.assertTrue(landing_cost.cif_value > landing_cost.fob_value)


@tagged('post_install', '-at_install')
class TestSaleToDeliveryIntegration(TransactionCase):
    """Integration tests: Sale to Delivery flow"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.customer = cls.env['res.partner'].create({
            'name': 'Test Customer',
            'customer_rank': 1,
            'credit_limit': 100000.0,
            'credit_limit_enabled': True,
        })
        cls.product = cls.env['product.product'].create({
            'name': 'Stock Product',
            'type': 'product',
            'list_price': 500.0,
            'standard_price': 300.0,
        })
        # Add stock
        cls.env['stock.quant'].create({
            'product_id': cls.product.id,
            'location_id': cls.env.ref('stock.stock_location_stock').id,
            'quantity': 100,
        })

    def test_complete_sale_cycle(self):
        """Test complete sale cycle: Quote -> Order -> Delivery -> Invoice."""
        # 1. Create quotation
        sale = self.env['sale.order'].create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10,
                'price_unit': 500.0,
            })],
        })

        self.assertEqual(sale.state, 'draft')

        # 2. Confirm order
        sale.action_confirm()
        self.assertEqual(sale.state, 'sale')
        self.assertTrue(sale.picking_ids)

        # 3. Deliver goods
        picking = sale.picking_ids[0]
        picking.move_ids.write({'quantity': 10})
        picking.button_validate()

        self.assertEqual(picking.state, 'done')

        # 4. Create invoice
        sale._create_invoices()
        invoice = sale.invoice_ids[0]

        self.assertEqual(invoice.state, 'draft')
        self.assertEqual(invoice.amount_total, 5000.0)

        # 5. Post invoice
        invoice.action_post()
        self.assertEqual(invoice.state, 'posted')

    def test_fefo_picking(self):
        """Test FEFO (First Expiry First Out) during picking."""
        # Create lots with different expiry dates
        lot1 = self.env['stock.lot'].create({
            'name': 'LOT-001',
            'product_id': self.product.id,
            'expiry_date': date.today() + timedelta(days=30),
        })
        lot2 = self.env['stock.lot'].create({
            'name': 'LOT-002',
            'product_id': self.product.id,
            'expiry_date': date.today() + timedelta(days=60),
        })

        location = self.env.ref('stock.stock_location_stock')

        # Add stock with lots
        self.env['stock.quant'].create({
            'product_id': self.product.id,
            'location_id': location.id,
            'lot_id': lot1.id,
            'quantity': 50,
        })
        self.env['stock.quant'].create({
            'product_id': self.product.id,
            'location_id': location.id,
            'lot_id': lot2.id,
            'quantity': 50,
        })

        # Create sale order
        sale = self.env['sale.order'].create({
            'partner_id': self.customer.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 30,
            })],
        })
        sale.action_confirm()

        # Check that FEFO allocated lot1 (earlier expiry)
        picking = sale.picking_ids[0]
        move_lines = picking.move_line_ids

        # Should prioritize lot1 (expires in 30 days) over lot2 (expires in 60 days)
```

---

## 4. Milestone 3: System Testing

### 4.1 System Test Scenarios

```python
# tests/test_system.py
from odoo.tests.common import TransactionCase, tagged
from odoo.tests import Form


@tagged('post_install', '-at_install')
class TestSystemScenarios(TransactionCase):
    """System-level test scenarios"""

    def test_multi_company_operations(self):
        """Test operations across multiple companies."""
        company1 = self.env['res.company'].create({'name': 'Company 1'})
        company2 = self.env['res.company'].create({'name': 'Company 2'})

        # Create product in company 1
        product = self.env['product.product'].with_company(company1).create({
            'name': 'Multi-Company Product',
            'type': 'product',
            'company_id': company1.id,
        })

        # Verify company separation
        self.assertEqual(product.company_id, company1)

    def test_multi_warehouse_transfer(self):
        """Test inter-warehouse transfer."""
        wh1 = self.env['stock.warehouse'].search([], limit=1)

        product = self.env['product.product'].create({
            'name': 'Transfer Product',
            'type': 'product',
        })

        # Add stock to WH1
        self.env['stock.quant'].create({
            'product_id': product.id,
            'location_id': wh1.lot_stock_id.id,
            'quantity': 100,
        })

        # Test internal transfer
        # Implementation depends on warehouse configuration

    def test_concurrent_order_processing(self):
        """Test handling concurrent orders for same product."""
        product = self.env['product.product'].create({
            'name': 'Limited Stock Product',
            'type': 'product',
        })

        location = self.env.ref('stock.stock_location_stock')
        self.env['stock.quant'].create({
            'product_id': product.id,
            'location_id': location.id,
            'quantity': 10,  # Limited stock
        })

        customer1 = self.env['res.partner'].create({'name': 'Customer 1'})
        customer2 = self.env['res.partner'].create({'name': 'Customer 2'})

        # Create two orders requesting more than available
        sale1 = self.env['sale.order'].create({
            'partner_id': customer1.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 8,
            })],
        })

        sale2 = self.env['sale.order'].create({
            'partner_id': customer2.id,
            'order_line': [(0, 0, {
                'product_id': product.id,
                'product_uom_qty': 8,
            })],
        })

        # Confirm first order
        sale1.action_confirm()

        # Second order should have availability issues
        sale2.action_confirm()
        # Check picking state for partial availability
```

---

## 5. Milestone 4: User Acceptance Testing (UAT)

### 5.1 UAT Test Cases Document

```markdown
# User Acceptance Testing (UAT) Test Cases
## Smart Distribution ERP

### 1. Sales Process UAT

#### TC-UAT-001: Create Sales Quotation
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Login as Sales User | Dashboard displayed | |
| 2 | Navigate to Sales > Quotations | Quotation list shown | |
| 3 | Click "Create" | New quotation form | |
| 4 | Select customer | Customer details auto-filled | |
| 5 | Add products | Product lines added | |
| 6 | Save quotation | Quotation saved with number | |

#### TC-UAT-002: Convert Quote to Sale Order
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Open quotation | Quotation displayed | |
| 2 | Click "Confirm" | Credit check performed | |
| 3 | If credit OK | Order confirmed, delivery created | |
| 4 | If credit exceeded | Approval workflow triggered | |

#### TC-UAT-003: Credit Limit Approval
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Login as Credit Manager | Dashboard displayed | |
| 2 | View pending approvals | List of orders awaiting approval | |
| 3 | Review order details | Customer credit, order amount shown | |
| 4 | Approve/Reject | Order status updated | |

### 2. Purchase & Import UAT

#### TC-UAT-010: Create LC Application
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Navigate to Import > LC | LC list displayed | |
| 2 | Click "Create" | New LC form | |
| 3 | Fill LC details | All fields validated | |
| 4 | Submit for approval | LC state changes to "Applied" | |

#### TC-UAT-011: LC Opening
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Login as Import Manager | Dashboard displayed | |
| 2 | View applied LCs | List of pending LCs | |
| 3 | Enter LC number from bank | LC number saved | |
| 4 | Mark as opened | LC state changes to "Opened" | |

#### TC-UAT-012: Landing Cost Calculation
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Create Landing Cost record | Form displayed | |
| 2 | Enter FOB, Freight, Insurance | CIF calculated | |
| 3 | Enter duty rates | Duty amounts calculated | |
| 4 | View total landed cost | Per-unit cost shown | |

### 3. Inventory UAT

#### TC-UAT-020: Goods Receipt
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Navigate to Inventory > Receipts | Receipt list displayed | |
| 2 | Open pending receipt | Receipt form shown | |
| 3 | Enter received quantities | Quantities validated | |
| 4 | Enter lot/batch info | Lot created/selected | |
| 5 | Validate receipt | Stock updated, GRN generated | |

#### TC-UAT-021: FEFO Validation
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Create delivery order | Picking created | |
| 2 | Check reserved lots | Earliest expiry lots reserved first | |
| 3 | Confirm delivery | Correct lots consumed | |

#### TC-UAT-022: Low Stock Alert
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Reduce product stock below minimum | Alert triggered | |
| 2 | Check notifications | Email/activity created | |

### 4. Finance UAT

#### TC-UAT-030: Create Customer Invoice
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Navigate to Accounting > Invoices | Invoice list displayed | |
| 2 | Create from sale order | Invoice created with lines | |
| 3 | Validate invoice | Journal entries created | |
| 4 | Check Mushak 6.3 | VAT challan generated | |

#### TC-UAT-031: Vendor Bill with AIT
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Create vendor bill | Bill form displayed | |
| 2 | Bill from vendor with TIN | AIT 5% calculated | |
| 3 | Bill from vendor without TIN | AIT 7.5% calculated | |
| 4 | Post bill | Journal entries with AIT deduction | |

### 5. Reports UAT

#### TC-UAT-040: Executive Dashboard
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Navigate to Dashboards | Executive dashboard displayed | |
| 2 | Verify sales KPI | Correct figures shown | |
| 3 | Verify receivables aging | Aging buckets accurate | |
| 4 | Change period filter | Data refreshed | |

#### TC-UAT-041: VAT Return Report
| Step | Action | Expected Result | Pass/Fail |
|------|--------|-----------------|-----------|
| 1 | Generate VAT return | Report wizard displayed | |
| 2 | Select month/year | Report generated | |
| 3 | Verify output VAT | Matches Mushak 6.3 totals | |
| 4 | Export to Excel | File downloaded | |
```

---

## 6. Milestone 5: Performance Testing

### 6.1 Performance Test Script

```python
# tests/test_performance.py
import time
import logging
from odoo.tests.common import TransactionCase, tagged

_logger = logging.getLogger(__name__)


@tagged('performance', 'post_install')
class TestPerformance(TransactionCase):
    """Performance test cases"""

    def test_bulk_sale_order_creation(self):
        """Test creating 100 sale orders."""
        customer = self.env['res.partner'].create({
            'name': 'Bulk Test Customer',
            'customer_rank': 1,
        })
        product = self.env['product.product'].create({
            'name': 'Bulk Test Product',
            'type': 'consu',
            'list_price': 100.0,
        })

        start_time = time.time()

        for i in range(100):
            self.env['sale.order'].create({
                'partner_id': customer.id,
                'order_line': [(0, 0, {
                    'product_id': product.id,
                    'product_uom_qty': 1,
                    'price_unit': 100.0,
                })],
            })

        elapsed = time.time() - start_time
        _logger.info(f"Created 100 sale orders in {elapsed:.2f} seconds")

        # Target: < 30 seconds
        self.assertLess(elapsed, 30, "Bulk order creation too slow")

    def test_product_search_performance(self):
        """Test product search with 1000+ products."""
        # Create products
        for i in range(1000):
            self.env['product.product'].create({
                'name': f'Performance Test Product {i}',
                'type': 'product',
                'default_code': f'PERF-{i:04d}',
            })

        start_time = time.time()

        # Search by name
        results = self.env['product.product'].search([
            ('name', 'ilike', 'Performance Test')
        ])

        elapsed = time.time() - start_time
        _logger.info(f"Product search returned {len(results)} in {elapsed:.3f} seconds")

        # Target: < 1 second
        self.assertLess(elapsed, 1, "Product search too slow")

    def test_report_generation_performance(self):
        """Test report generation time."""
        # Create test data
        customer = self.env['res.partner'].create({
            'name': 'Report Test Customer',
            'customer_rank': 1,
        })
        product = self.env['product.product'].create({
            'name': 'Report Test Product',
            'type': 'consu',
        })

        # Create 50 invoices
        for i in range(50):
            invoice = self.env['account.move'].create({
                'move_type': 'out_invoice',
                'partner_id': customer.id,
                'invoice_line_ids': [(0, 0, {
                    'product_id': product.id,
                    'quantity': 1,
                    'price_unit': 100.0,
                })],
            })
            invoice.action_post()

        start_time = time.time()

        # Generate report (dashboard data)
        self.env['sd.executive.dashboard'].get_dashboard_data('month')

        elapsed = time.time() - start_time
        _logger.info(f"Dashboard data generated in {elapsed:.2f} seconds")

        # Target: < 3 seconds
        self.assertLess(elapsed, 3, "Dashboard generation too slow")

    def test_concurrent_user_simulation(self):
        """Simulate concurrent user operations."""
        import threading

        errors = []
        results = []

        def create_order(thread_id):
            try:
                customer = self.env['res.partner'].search([], limit=1)
                product = self.env['product.product'].search([], limit=1)

                sale = self.env['sale.order'].create({
                    'partner_id': customer.id,
                    'order_line': [(0, 0, {
                        'product_id': product.id,
                        'product_uom_qty': 1,
                    })],
                })
                results.append(sale.id)
            except Exception as e:
                errors.append(str(e))

        threads = []
        for i in range(10):
            t = threading.Thread(target=create_order, args=(i,))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        self.assertEqual(len(errors), 0, f"Errors during concurrent access: {errors}")
        self.assertEqual(len(results), 10, "Not all orders created")
```

---

## 7. Milestone 6: Security Testing

### 7.1 Security Test Cases

```python
# tests/test_security.py
from odoo.tests.common import TransactionCase, tagged
from odoo.exceptions import AccessError


@tagged('security', 'post_install')
class TestSecurityAccess(TransactionCase):
    """Security access test cases"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Create test users with different roles
        cls.sales_user = cls.env['res.users'].create({
            'name': 'Sales User',
            'login': 'sales_test',
            'groups_id': [(6, 0, [cls.env.ref('sales_team.group_sale_salesman').id])],
        })
        cls.warehouse_user = cls.env['res.users'].create({
            'name': 'Warehouse User',
            'login': 'warehouse_test',
            'groups_id': [(6, 0, [cls.env.ref('stock.group_stock_user').id])],
        })
        cls.finance_user = cls.env['res.users'].create({
            'name': 'Finance User',
            'login': 'finance_test',
            'groups_id': [(6, 0, [cls.env.ref('account.group_account_user').id])],
        })

    def test_sales_user_cannot_access_accounting(self):
        """Sales user should not access accounting records."""
        with self.assertRaises(AccessError):
            self.env['account.move'].with_user(self.sales_user).search([])

    def test_warehouse_user_cannot_modify_sale_orders(self):
        """Warehouse user should not modify sale orders."""
        customer = self.env['res.partner'].create({'name': 'Test'})
        sale = self.env['sale.order'].create({
            'partner_id': customer.id,
        })

        with self.assertRaises(AccessError):
            sale.with_user(self.warehouse_user).write({'note': 'Modified'})

    def test_record_rule_company_isolation(self):
        """Test company isolation through record rules."""
        company1 = self.env['res.company'].create({'name': 'Company A'})
        company2 = self.env['res.company'].create({'name': 'Company B'})

        user_c1 = self.env['res.users'].create({
            'name': 'User C1',
            'login': 'user_c1',
            'company_ids': [(6, 0, [company1.id])],
            'company_id': company1.id,
        })

        # Create partner in Company 1
        partner = self.env['res.partner'].with_company(company1).create({
            'name': 'Company 1 Partner',
            'company_id': company1.id,
        })

        # User from Company 1 should access partner
        partners = self.env['res.partner'].with_user(user_c1).search([
            ('name', '=', 'Company 1 Partner')
        ])
        self.assertTrue(partners)

    def test_field_level_security(self):
        """Test field-level access restrictions."""
        # Cost price should be hidden from sales users
        product = self.env['product.product'].create({
            'name': 'Test Product',
            'standard_price': 100.0,
        })

        # This depends on field groups configuration


@tagged('security', 'post_install')
class TestDataValidation(TransactionCase):
    """Data validation security tests"""

    def test_sql_injection_prevention(self):
        """Test SQL injection is prevented."""
        # Attempt SQL injection through search
        malicious_input = "'; DROP TABLE res_partner; --"

        # Should not cause SQL error, just return empty results
        partners = self.env['res.partner'].search([
            ('name', '=', malicious_input)
        ])
        self.assertEqual(len(partners), 0)

    def test_xss_prevention(self):
        """Test XSS prevention in user inputs."""
        xss_input = "<script>alert('XSS')</script>"

        partner = self.env['res.partner'].create({
            'name': xss_input,
        })

        # Name should be stored but rendered safely
        self.assertIn('script', partner.name)
```

---

## 8-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M16.7: Regression Testing | Full regression suite |
| M16.8: Bug Tracking | Issue logging, resolution |
| M16.9: Documentation | Test reports, coverage |
| M16.10: Sign-off | UAT approval, release |

---

## 12. Test Coverage Requirements

| Module | Minimum Coverage | Target Coverage |
|--------|------------------|-----------------|
| sd_core | 80% | 90% |
| sd_lc_management | 85% | 95% |
| sd_landing_cost | 85% | 95% |
| OCA account_credit_control + partner_credit_limit (Credit Control) | 85% | 95% |
| sd_bangladesh_vat_ait | 90% | 95% |

> **Note (v2.0):** OCA Module Integration Testing — Credit control coverage targets now apply to OCA `account_credit_control` and `partner_credit_limit` modules. Integration tests must verify OCA module interoperability with existing Smart Distribution custom modules.
| sd_multi_warehouse | 80% | 90% |
| sd_ecommerce_integration | 75% | 85% |
| sd_mrp_extension | 75% | 85% |
| sd_hr_extension | 75% | 85% |
| sd_reports_dashboard | 70% | 80% |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Unit test coverage | 80%+ |
| Integration tests | All pass |
| UAT test cases | 100% pass |
| Performance benchmarks | All met |
| Security vulnerabilities | Zero critical |
| Bug backlog | Zero P1/P2 |

---

**END OF PHASE 16 DOCUMENT**
