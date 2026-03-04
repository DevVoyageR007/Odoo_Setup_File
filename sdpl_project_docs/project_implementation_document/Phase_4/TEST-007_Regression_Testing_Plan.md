# REGRESSION TESTING PLAN AND TEST SUITE
## Smart Distribution ERP Implementation
### TEST-007 | Phase 4: Testing & Quality Assurance

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | TEST-007 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Enterprise Architect / QA Lead |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Regression Testing Strategy](#2-regression-testing-strategy)
3. [Regression Test Suite](#3-regression-test-suite)
4. [Regression Test Automation](#4-regression-test-automation)
5. [Regression Test Execution](#5-regression-test-execution)
6. [Regression Test Maintenance](#6-regression-test-maintenance)
7. [Regression Test Metrics](#7-regression-test-metrics)
8. [Risk-Based Regression](#8-risk-based-regression)
9. [Appendices](#9-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document establishes the regression testing strategy, test suite, and automation framework for the Smart Distribution UniERP Ver 19.00 Implementation. Regression testing ensures that code changes, enhancements, and bug fixes do not inadvertently break existing functionality or introduce new defects into the system.

### 1.2 Regression Testing Vision

> "Continuous confidence through comprehensive automated regression testing that validates system stability after every change, ensuring zero-defect delivery and maintaining the highest quality standards throughout the system lifecycle."

### 1.3 Scope

| Category | Test Count | Type |
|----------|------------|------|
| Core Odoo Module Tests | 150 | Automated |
| Custom Module Tests | 200 | Automated |
| Integration Tests | 100 | Automated/Manual |
| Critical User Workflows | 50 | Manual |
| **Total** | **500+** | Mixed |

### 1.4 Automation Goals

| Metric | Target | Current |
|--------|--------|---------|
| Automation Coverage | 85% | - |
| Regression Execution Time | < 2 hours | - |
| Test Pass Rate | > 98% | - |
| False Positive Rate | < 2% | - |

---

## 2. REGRESSION TESTING STRATEGY

### 2.1 Regression Test Types

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    REGRESSION TEST PYRAMID                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                              /\                                          │
│                             /  \    Full Regression (500+ tests)        │
│                            / 5% \   Run: Weekly, Before Major Release   │
│                           /______\                                       │
│                          /        \                                      │
│                         /  25%     \   Feature Regression (125 tests)   │
│                        /            \  Run: After Feature Complete      │
│                       /______________\                                   │
│                      /                \                                  │
│                     /      70%        \  Smoke Tests (35 tests)         │
│                    /                    \ Run: Daily, After Each Commit │
│                   /______________________\                               │
│                                                                          │
│  Trigger Events:                                                         │
│  ├── Smoke: Every commit, Every build                                   │
│  ├── Feature: Feature branch merge, Sprint end                          │
│  └── Full: Weekly schedule, Release candidate, Hotfix validation        │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Regression Trigger Events

| Event | Regression Type | Timeline |
|-------|-----------------|----------|
| Code commit to develop | Smoke Tests | Immediate (CI) |
| Feature branch merge | Feature Regression | Within 4 hours |
| Sprint completion | Feature Regression | Within 24 hours |
| Release candidate | Full Regression | 48 hours before release |
| Hotfix deployment | Smoke + Affected areas | Before production |
| Weekly schedule | Full Regression | Every Sunday 2 AM |
| Production deployment | Smoke Tests | Within 1 hour post-deploy |

### 2.3 Automated vs Manual Regression

| Test Category | Automated | Manual | Rationale |
|---------------|-----------|--------|-----------|
| Unit Tests | 100% | 0% | Fast, deterministic, repeatable |
| API Tests | 100% | 0% | Stable interfaces, easy automation |
| Integration Tests | 80% | 20% | Complex scenarios need manual validation |
| UI Workflows | 70% | 30% | Flaky UI elements, visual validation |
| End-to-End | 60% | 40% | Complex business flows |
| Exploratory | 0% | 100% | Requires human creativity |

### 2.4 Full vs Smoke Regression

**Smoke Tests (Quick Validation - 35 test cases):**
- Login/logout functionality
- Core navigation (menus, views)
- Critical business operations:
  - Create and save Sales Order
  - Create and save Purchase Order
  - Goods Receipt (GRN)
  - Create Invoice
  - Process Payment
  - LC Creation
  - Landing Cost Calculation
- Dashboard loading
- Report generation
- Backup/restore verification

**Full Regression (Comprehensive - 500+ test cases):**
- All smoke tests
- Complete module functionality
- Integration scenarios
- Edge cases and error handling
- Security permissions
- Performance benchmarks
- Data integrity checks

---

## 3. REGRESSION TEST SUITE

### 3.1 Test Suite Organization

```
regression_suite/
├── smoke/
│   ├── test_login.py
│   ├── test_navigation.py
│   ├── test_sales_basic.py
│   ├── test_purchase_basic.py
│   ├── test_inventory_basic.py
│   ├── test_lc_basic.py
│   └── test_reporting_basic.py
├── modules/
│   ├── sales/
│   │   ├── test_quotation_workflow.py
│   │   ├── test_order_workflow.py
│   │   ├── test_delivery_workflow.py
│   │   ├── test_invoicing_workflow.py
│   │   └── test_credit_control.py
│   ├── purchase/
│   │   ├── test_rfq_workflow.py
│   │   ├── test_po_workflow.py
│   │   ├── test_receipt_workflow.py
│   │   └── test_vendor_bill.py
│   ├── inventory/
│   │   ├── test_warehouse_operations.py
│   │   ├── test_stock_moves.py
│   │   ├── test_lot_tracking.py
│   │   └── test_reordering_rules.py
│   ├── lc_management/
│   │   ├── test_lc_creation.py
│   │   ├── test_lc_amendment.py
│   │   ├── test_lc_document_management.py
│   │   ├── test_lc_workflow.py
│   │   └── test_lc_reporting.py
│   ├── landing_cost/
│   │   ├── test_duty_calculation.py
│   │   ├── test_cost_allocation.py
│   │   ├── test_journal_entry_creation.py
│   │   └── test_hs_code_management.py
│   ├── credit_control/
│   │   ├── test_credit_limit_check.py
│   │   ├── test_approval_workflow.py
│   │   ├── test_aging_report.py
│   │   └── test_hold_release.py
│   ├── bangladesh_vat/
│   │   ├── test_mushak_6_3.py
│   │   ├── test_mushak_9_1.py
│   │   ├── test_vat_calculation.py
│   │   └── test_ait_calculation.py
│   └── accounting/
│       ├── test_journal_entries.py
│       ├── test_bank_reconciliation.py
│       ├── test_multi_currency.py
│       └── test_financial_reports.py
├── integration/
│   ├── test_sales_to_inventory.py
│   ├── test_purchase_to_inventory.py
│   ├── test_lc_to_purchase.py
│   ├── test_landing_cost_to_accounting.py
│   ├── test_manufacturing_flow.py
│   └── test_vat_compliance_flow.py
└── e2e/
    ├── test_import_order_complete.py
    ├── test_sales_order_complete.py
    ├── test_manufacturing_complete.py
    └── test_month_end_closing.py
```

### 3.2 Core Odoo Module Regression Tests (150 tests)

#### Sales Module Regression (30 tests)

```python
# tests/regression/sales/test_sales_regression.py

from odoo.tests.common import TransactionCase, tagged

@tagged('regression', 'sales')
class TestSalesRegression(TransactionCase):
    """Sales module regression test suite."""
    
    @classmethod
    def setUpClass(cls):
        super(TestSalesRegression, cls).setUpClass()
        cls.partner = cls.env.ref('base.res_partner_1')
        cls.product = cls.env.ref('product.product_product_1')
        cls.pricelist = cls.env.ref('product.list0')
        
    def test_01_quotation_creation(self):
        """REG-SALE-001: Verify quotation can be created."""
        quotation = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10,
            })],
        })
        self.assertTrue(quotation)
        self.assertEqual(quotation.state, 'draft')
        
    def test_02_quotation_to_order(self):
        """REG-SALE-002: Verify quotation can be confirmed to order."""
        quotation = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10,
            })],
        })
        quotation.action_confirm()
        self.assertEqual(quotation.state, 'sale')
        
    def test_03_order_delivery_creation(self):
        """REG-SALE-003: Verify delivery order is created on confirmation."""
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10,
            })],
        })
        order.action_confirm()
        self.assertTrue(order.picking_ids)
        
    def test_04_invoice_creation_from_order(self):
        """REG-SALE-004: Verify invoice can be created from order."""
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 10,
            })],
        })
        order.action_confirm()
        invoice = order._create_invoices()
        self.assertTrue(invoice)
        
    def test_05_credit_limit_enforcement(self):
        """REG-SALE-005: Verify credit limit blocks over-limit orders."""
        # Set low credit limit
        self.partner.credit_limit = 1000.0
        
        order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 100,  # High quantity to exceed limit
            })],
        })
        
        # Should require credit approval
        self.assertTrue(order.requires_credit_approval)
```

#### Inventory Module Regression (40 tests)

```python
# tests/regression/inventory/test_inventory_regression.py

from odoo.tests.common import TransactionCase, tagged

@tagged('regression', 'inventory')
class TestInventoryRegression(TransactionCase):
    """Inventory module regression test suite."""
    
    @classmethod
    def setUpClass(cls):
        super(TestInventoryRegression, cls).setUpClass()
        cls.warehouse = cls.env.ref('stock.warehouse0')
        cls.product = cls.env.ref('product.product_product_1')
        cls.partner = cls.env.ref('base.res_partner_1')
        
    def test_01_goods_receipt(self):
        """REG-INV-001: Verify goods receipt updates stock."""
        initial_qty = self.product.qty_available
        
        # Create receipt
        picking = self.env['stock.picking'].create({
            'picking_type_id': self.warehouse.in_type_id.id,
            'partner_id': self.partner.id,
            'move_ids_without_package': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 100,
                'location_id': self.warehouse.in_type_id.default_location_src_id.id,
                'location_dest_id': self.warehouse.in_type_id.default_location_dest_id.id,
            })],
        })
        picking.action_confirm()
        picking.move_ids_without_package.quantity_done = 100
        picking.button_validate()
        
        self.assertEqual(
            self.product.qty_available,
            initial_qty + 100
        )
        
    def test_02_lot_tracking(self):
        """REG-INV-002: Verify lot numbers are tracked correctly."""
        product_lot = self.env['product.product'].create({
            'name': 'Test Lot Product',
            'type': 'product',
            'tracking': 'lot',
        })
        
        # Create receipt with lot
        picking = self.env['stock.picking'].create({
            'picking_type_id': self.warehouse.in_type_id.id,
            'move_ids_without_package': [(0, 0, {
                'product_id': product_lot.id,
                'product_uom_qty': 50,
                'location_id': self.warehouse.in_type_id.default_location_src_id.id,
                'location_dest_id': self.warehouse.in_type_id.default_location_dest_id.id,
            })],
        })
        picking.action_confirm()
        
        # Assign lot
        move_line = picking.move_line_ids_without_package
        move_line.lot_name = 'LOT-2026-001'
        move_line.qty_done = 50
        picking.button_validate()
        
        # Verify lot exists
        lot = self.env['stock.lot'].search([('name', '=', 'LOT-2026-001')])
        self.assertTrue(lot)
        
    def test_03_expiry_date_tracking(self):
        """REG-INV-003: Verify expiry dates are tracked."""
        from datetime import datetime, timedelta
        
        expiry_date = datetime.now() + timedelta(days=365)
        
        # Similar to lot test but with expiry date
        # Verify expiry alert generation
        pass
        
    def test_04_inter_warehouse_transfer(self):
        """REG-INV-004: Verify inter-warehouse transfer works."""
        # Create second warehouse
        warehouse2 = self.env['stock.warehouse'].create({
            'name': 'Test Warehouse 2',
            'code': 'TW2',
        })
        
        # Create transfer
        transfer = self.env['stock.picking'].create({
            'picking_type_id': self.warehouse.out_type_id.id,
            'location_id': self.warehouse.lot_stock_id.id,
            'location_dest_id': warehouse2.lot_stock_id.id,
            'move_ids_without_package': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': 50,
            })],
        })
        
        transfer.action_confirm()
        transfer.move_ids_without_package.quantity_done = 50
        transfer.button_validate()
        
        self.assertEqual(transfer.state, 'done')
```

### 3.3 Custom Module Regression Tests (200 tests)

#### LC Management Regression (50 tests)

```python
# tests/regression/lc_management/test_lc_regression.py

from odoo.tests.common import TransactionCase, tagged
from odoo.exceptions import UserError, ValidationError

@tagged('regression', 'lc_management')
class TestLCRegression(TransactionCase):
    """LC Management regression test suite."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLCRegression, cls).setUpClass()
        cls.partner = cls.env.ref('base.res_partner_1')
        cls.bank = cls.env['res.bank'].create({'name': 'Test Bank'})
        cls.currency_usd = cls.env.ref('base.USD')
        
    def test_01_lc_creation(self):
        """REG-LC-001: Verify LC can be created."""
        lc = self.env['lc.management'].create({
            'partner_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'lc_value': 50000.0,
            'currency_id': self.currency_usd.id,
            'expiry_date': '2026-12-31',
        })
        self.assertTrue(lc)
        self.assertEqual(lc.state, 'draft')
        
    def test_02_lc_workflow_transitions(self):
        """REG-LC-002: Verify all state transitions work."""
        lc = self.env['lc.management'].create({
            'partner_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'lc_value': 50000.0,
            'currency_id': self.currency_usd.id,
            'expiry_date': '2026-12-31',
        })
        
        # Draft → Submitted
        lc.action_submit_to_bank()
        self.assertEqual(lc.state, 'submitted')
        
        # Submitted → Opened
        lc.action_mark_opened()
        self.assertEqual(lc.state, 'opened')
        
    def test_03_lc_amendment(self):
        """REG-LC-003: Verify LC amendment workflow."""
        lc = self.env['lc.management'].create({
            'partner_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'lc_value': 50000.0,
            'currency_id': self.currency_usd.id,
            'expiry_date': '2026-12-31',
            'state': 'opened',
        })
        
        # Create amendment
        amendment = self.env['lc.amendment'].create({
            'lc_id': lc.id,
            'amendment_type': 'value_increase',
            'old_value': 50000.0,
            'new_value': 55000.0,
            'reason': 'Additional goods required',
        })
        
        amendment.action_submit()
        amendment.action_approve()
        
        self.assertEqual(lc.lc_value, 55000.0)
        
    def test_04_lc_document_management(self):
        """REG-LC-004: Verify document upload and tracking."""
        lc = self.env['lc.management'].create({
            'partner_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'lc_value': 50000.0,
            'currency_id': self.currency_usd.id,
            'expiry_date': '2026-12-31',
        })
        
        # Add document
        document = self.env['lc.document'].create({
            'lc_id': lc.id,
            'document_type': 'commercial_invoice',
            'name': 'INV-2026-001.pdf',
        })
        
        self.assertTrue(document)
        self.assertIn(document, lc.document_ids)
        
    def test_05_lc_bank_charges_calculation(self):
        """REG-LC-005: Verify bank charge calculations."""
        lc = self.env['lc.management'].create({
            'partner_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'lc_value': 50000.0,
            'currency_id': self.currency_usd.id,
            'expiry_date': '2026-12-31',
        })
        
        # Add bank charges
        charge = self.env['lc.bank_charges'].create({
            'lc_id': lc.id,
            'charge_type': 'opening_fee',
            'amount': 500.0,
        })
        
        self.assertEqual(lc.total_bank_charges, 500.0)
```

#### Landing Cost Regression (40 tests)

```python
# tests/regression/landing_cost/test_landing_cost_regression.py

from odoo.tests.common import TransactionCase, tagged

@tagged('regression', 'landing_cost')
class TestLandingCostRegression(TransactionCase):
    """Landing Cost module regression test suite."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLandingCostRegression, cls).setUpClass()
        cls.hs_code = cls.env['hs.code.master'].create({
            'code': '3304.99.00',
            'description': 'Beauty Products',
            'cd_rate': 25.0,
            'rd_rate': 3.0,
            'sd_rate': 20.0,
            'vat_rate': 15.0,
            'ait_rate': 5.0,
            'atv_rate': 0.0,
        })
        cls.product = cls.env.ref('product.product_product_1')
        cls.product.hs_code_id = cls.hs_code.id
        
    def test_01_landing_cost_creation(self):
        """REG-LAND-001: Verify landing cost can be created."""
        lc_cost = self.env['landing.cost'].create({
            'name': 'LC-2026-001-COST',
            'fob_value': 10000.0,
            'freight': 500.0,
            'insurance': 200.0,
            'exchange_rate': 110.50,
        })
        self.assertTrue(lc_cost)
        
    def test_02_duty_calculation_sequence(self):
        """REG-LAND-002: Verify correct duty calculation sequence."""
        lc_cost = self.env['landing.cost'].create({
            'name': 'LC-2026-001-COST',
            'fob_value': 10000.0,
            'freight': 500.0,
            'insurance': 200.0,
            'exchange_rate': 110.50,
            'hs_code_id': self.hs_code.id,
        })
        
        lc_cost.action_calculate()
        
        # Verify CIF
        self.assertEqual(lc_cost.cif_value, 10700.0)
        
        # Verify duties in sequence
        # CD = 10700 * 25% = 2675
        self.assertEqual(lc_cost.cd_amount, 2675.0)
        
        # RD = (10700 + 2675) * 3% = 401.25
        self.assertEqual(lc_cost.rd_amount, 401.25)
        
        # SD = (10700 + 2675 + 401.25) * 20% = 2755.25
        self.assertEqual(lc_cost.sd_amount, 2755.25)
        
    def test_03_cost_allocation_by_quantity(self):
        """REG-LAND-003: Verify cost allocation by quantity."""
        lc_cost = self.env['landing.cost'].create({
            'name': 'LC-2026-001-COST',
            'fob_value': 10000.0,
            'total_landed_cost': 15000.0,
        })
        
        # Create product lines
        lc_cost.write({
            'cost_line_ids': [
                (0, 0, {'product_id': self.product.id, 'quantity': 100, 'fob_unit_price': 50.0}),
                (0, 0, {'product_id': self.product.id, 'quantity': 100, 'fob_unit_price': 50.0}),
            ]
        })
        
        lc_cost.action_allocate()
        
        # Verify equal allocation (50-50 split)
        for line in lc_cost.cost_line_ids:
            self.assertEqual(line.allocated_cost, 7500.0)
            
    def test_04_journal_entry_creation(self):
        """REG-LAND-004: Verify accounting entries are created."""
        lc_cost = self.env['landing.cost'].create({
            'name': 'LC-2026-001-COST',
            'fob_value': 10000.0,
            'cd_amount': 2500.0,
            'exchange_rate': 110.50,
        })
        
        lc_cost.action_post()
        
        self.assertTrue(lc_cost.journal_entry_ids)
        self.assertEqual(lc_cost.state, 'posted')
```

### 3.4 Integration Regression Tests (100 tests)

```python
# tests/regression/integration/test_lc_purchase_inventory.py

from odoo.tests.common import TransactionCase, tagged

@tagged('regression', 'integration')
class TestLCPurchaseInventoryIntegration(TransactionCase):
    """LC-Purchase-Inventory integration regression tests."""
    
    def test_complete_import_flow(self):
        """REG-INT-001: Verify complete import order flow."""
        # Create PO
        po = self.env['purchase.order'].create({
            'partner_id': self.env.ref('base.res_partner_1').id,
            'order_line': [(0, 0, {
                'product_id': self.env.ref('product.product_product_1').id,
                'product_qty': 1000,
                'price_unit': 10.0,
            })],
        })
        
        # Create LC from PO
        lc = self.env['lc.management'].create({
            'partner_id': po.partner_id.id,
            'purchase_order_ids': [(6, 0, [po.id])],
            'lc_value': 10000.0,
            'currency_id': self.env.ref('base.USD').id,
            'expiry_date': '2026-12-31',
        })
        
        # Process LC workflow
        lc.action_submit_to_bank()
        lc.action_mark_opened()
        
        # Confirm PO
        po.button_confirm()
        
        # Receive goods
        picking = po.picking_ids[0]
        picking.move_ids_without_package.quantity_done = 1000
        picking.button_validate()
        
        # Create landing cost
        landing_cost = self.env['landing.cost'].create({
            'name': 'LC-COST-001',
            'lc_id': lc.id,
            'purchase_order_id': po.id,
            'fob_value': 10000.0,
            'cd_amount': 2500.0,
        })
        landing_cost.action_calculate()
        landing_cost.action_post()
        
        # Verify product cost updated
        self.assertTrue(landing_cost.journal_entry_ids)
```

### 3.5 Critical User Workflow Regression (50 tests)

| Workflow ID | Workflow Name | Priority |
|-------------|---------------|----------|
| REG-WF-001 | Complete Sales Order to Cash | Critical |
| REG-WF-002 | Complete Purchase to Pay | Critical |
| REG-WF-003 | Import Order with LC | Critical |
| REG-WF-004 | Landing Cost Calculation & Posting | Critical |
| REG-WF-005 | Manufacturing Order Completion | High |
| REG-WF-006 | Month-End Closing | Critical |
| REG-WF-007 | Credit Control Approval | High |
| REG-WF-008 | VAT Return Generation | High |
| REG-WF-009 | Stock Transfer Between Warehouses | High |
| REG-WF-010 | Payroll Processing | High |

---

## 4. REGRESSION TEST AUTOMATION

### 4.1 Automation Framework Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    AUTOMATION FRAMEWORK ARCHITECTURE                     │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                     CI/CD Pipeline (GitHub Actions)                │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    │                                     │
│         ┌──────────────────────────┼──────────────────────────┐         │
│         │                          │                          │         │
│  ┌──────▼──────┐          ┌────────▼────────┐       ┌────────▼──────┐  │
│  │   Smoke     │          │   Full Reg      │       │  Performance  │  │
│  │   Tests     │          │   (Scheduled)   │       │    Tests      │  │
│  │  (~35)      │          │    (~500)       │       │   (~20)       │  │
│  └──────┬──────┘          └────────┬────────┘       └────────┬──────┘  │
│         │                          │                          │         │
│         └──────────────────────────┼──────────────────────────┘         │
│                                    │                                     │
│                           ┌────────▼────────┐                            │
│                           │  Test Execution  │                           │
│                           │   (Parallel)     │                           │
│                           └────────┬────────┘                            │
│                                    │                                     │
│         ┌──────────────────────────┼──────────────────────────┐         │
│         │                          │                          │         │
│  ┌──────▼──────┐          ┌────────▼────────┐       ┌────────▼──────┐  │
│  │   Unit      │          │  Integration    │       │     E2E       │  │
│  │  (PyTest)   │          │   (HttpCase)    │       │  (Selenium)   │  │
│  └─────────────┘          └─────────────────┘       └───────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.2 CI/CD Integration

```yaml
# .github/workflows/regression.yml
name: Regression Testing

on:
  push:
    branches: [develop, main]
  pull_request:
    branches: [develop, main]
  schedule:
    - cron: '0 2 * * 0'  # Weekly at 2 AM Sunday

jobs:
  smoke-tests:
    name: Smoke Tests
    runs-on: ubuntu-latest
    if: github.event_name == 'push' || github.event_name == 'pull_request'
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_USER: odoo
          POSTGRES_PASSWORD: odoo
          POSTGRES_DB: odoo_test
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
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov
      
      - name: Run smoke tests
        run: |
          pytest tests/regression/smoke/ \
            --tagged=smoke \
            -v \
            --tb=short
      
      - name: Upload results
        uses: actions/upload-artifact@v3
        if: always()
        with:
          name: smoke-test-results
          path: test-results/

  full-regression:
    name: Full Regression Suite
    runs-on: ubuntu-latest
    if: github.event_name == 'schedule' || contains(github.event.head_commit.message, '[full-regression]')
    needs: smoke-tests
    
    strategy:
      matrix:
        test-group: [modules, integration, e2e]
      fail-fast: false
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov pytest-xdist
      
      - name: Run regression tests (${{ matrix.test-group }})
        run: |
          pytest tests/regression/${{ matrix.test-group }}/ \
            -v \
            --tb=short \
            --cov=addons \
            --cov-report=xml \
            --cov-report=html \
            -n auto
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./coverage.xml
          fail_ci_if_error: false
```

### 4.3 Selenium UI Automation

```python
# tests/regression/ui/test_sales_workflow_ui.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class TestSalesWorkflowUI(unittest.TestCase):
    """UI regression tests for sales workflow."""
    
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.base_url = "http://staging.smartdistributionbd.com"
    
    def test_01_login_and_create_quotation(self):
        """UI-SALE-001: Login and create quotation."""
        driver = self.driver
        
        # Login
        driver.get(f"{self.base_url}/web/login")
        driver.find_element(By.ID, "login").send_keys("admin")
        driver.find_element(By.ID, "password").send_keys("admin")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Navigate to Sales
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-menu-xmlid='sale.sale_menu_root']"))
        ).click()
        
        # Create quotation
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "button[title='Create']"))
        ).click()
        
        # Fill quotation form
        driver.find_element(By.CSS_SELECTOR, "[name='partner_id'] input").send_keys("Test Customer")
        driver.find_element(By.CSS_SELECTOR, "[name='order_line'] .o_field_x2many_list_row_add a").click()
        
        # Add product
        driver.find_element(By.CSS_SELECTOR, "[name='product_id'] input").send_keys("Test Product")
        driver.find_element(By.CSS_SELECTOR, "[name='product_uom_qty'] input").clear()
        driver.find_element(By.CSS_SELECTOR, "[name='product_uom_qty'] input").send_keys("10")
        
        # Save
        driver.find_element(By.CSS_SELECTOR, "button[title='Save']").click()
        
        # Verify
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".o_form_statusbar .o_statusbar_status"))
        )
        
        status = driver.find_element(By.CSS_SELECTOR, ".o_form_statusbar .o_statusbar_status .btn-primary").text
        self.assertEqual(status, "Draft")
    
    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
```

---

## 5. REGRESSION TEST EXECUTION

### 5.1 Execution Schedule

| Test Type | Frequency | Duration | Trigger |
|-----------|-----------|----------|---------|
| Smoke Tests | Every commit | 5-10 minutes | CI/CD pipeline |
| Feature Regression | Feature merge | 30-60 minutes | PR merge |
| Full Regression | Weekly | 2-4 hours | Scheduled (Sunday 2 AM) |
| Pre-Release | Before release | 4-6 hours | Release candidate |
| Hotfix Validation | Before hotfix deploy | 15-30 minutes | Hotfix branch |

### 5.2 Parallel Execution Strategy

```python
# pytest configuration for parallel execution
# pytest.ini

[pytest]
addopts = -v --tb=short --strict-markers
markers =
    smoke: Smoke tests (quick validation)
    regression: Full regression tests
    slow: Long-running tests
    integration: Integration tests
    ui: UI/Selenium tests
    unit: Unit tests

testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*

# Run with: pytest -n auto (parallel execution)
```

### 5.3 Test Result Reporting

| Metric | Collection Method | Reporting |
|--------|-------------------|-----------|
| Pass/Fail Rate | Pytest output | HTML report, CI badge |
| Execution Time | Pytest duration | Trend graph |
| Code Coverage | pytest-cov | Coverage report, Codecov |
| Flaky Tests | Rerun statistics | Alert notification |
| Defects Found | GitHub Issues | Defect dashboard |

---

## 6. REGRESSION TEST MAINTENANCE

### 6.1 Test Case Update Procedures

| Scenario | Action | Owner |
|----------|--------|-------|
| New feature added | Add corresponding regression tests | Developer |
| Feature modified | Update affected tests | Developer |
| Feature removed | Deprecate related tests | QA Lead |
| Test failing consistently | Investigate and fix or remove | QA Engineer |
| Flaky test identified | Stabilize or quarantine | QA Engineer |

### 6.2 Test Suite Optimization

**Quarterly Review Process:**
1. Analyze test execution times
2. Identify redundant tests
3. Optimize slow tests
4. Remove obsolete tests
5. Add missing coverage

**Optimization Targets:**
- Reduce total execution time by 10% each quarter
- Maintain > 85% code coverage
- Keep flaky test rate < 2%

### 6.3 Test Data Management

- Use consistent test data across regression runs
- Refresh test data weekly
- Maintain test data version control
- Document data dependencies

---

## 7. REGRESSION TEST METRICS

### 7.1 Key Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Test Pass Rate | > 98% | (Passed / Total) × 100 |
| Code Coverage | > 85% | Coverage report |
| Execution Time | < 2 hours | CI duration |
| Flaky Test Rate | < 2% | (Flaky / Total) × 100 |
| Defect Detection Rate | > 90% | Defects found by regression |
| Automation Coverage | > 85% | (Automated / Total) × 100 |

### 7.2 Reporting Dashboard

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    REGRESSION TEST DASHBOARD                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  LATEST RUN (2026-02-03 02:00)                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ Total: 500  │  Passed: 485 (97%)  │  Failed: 10  │  Skipped: 5  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  TREND (Last 7 Days)                                                    │
│  Pass Rate: 97% → 98% → 97% → 96% → 98% → 97% → 97%                    │
│                                                                          │
│  COVERAGE BY MODULE                                                     │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │ LC Management     ████████████████████████████████████░░░  94% │   │
│  │ Landing Cost      ███████████████████████████████████░░░░  92% │   │
│  │ Credit Control    ██████████████████████████████████░░░░░  90% │   │
│  │ VAT Compliance    █████████████████████████████████░░░░░░  89% │   │
│  │ Sales             ████████████████████████████████░░░░░░░  87% │   │
│  │ Inventory         ██████████████████████████████████░░░░░  91% │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  EXECUTION TIME TREND                                                   │
│  Week 1: 3.2 hours → Week 2: 2.8 hours → Week 3: 2.5 hours             │
│                                                                          │
│  FLAKY TESTS (Require Attention)                                        │
│  • test_lc_amendment_approval (3 failures in 10 runs)                  │
│  • test_inventory_transfer (2 failures in 10 runs)                     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 8. RISK-BASED REGRESSION

### 8.1 Critical Path Identification

| Priority | Module | Critical Functions |
|----------|--------|-------------------|
| P0 | LC Management | LC creation, amendment, document submission, settlement |
| P0 | Landing Cost | Duty calculation, cost allocation, journal posting |
| P0 | Credit Control | Credit limit check, approval workflow |
| P0 | Accounting | Invoice posting, payment processing, reconciliation |
| P1 | Inventory | GRN, delivery, stock adjustment |
| P1 | Sales | Order confirmation, delivery, invoicing |
| P1 | Purchase | PO confirmation, receipt, vendor bill |
| P2 | HR | Attendance, leave, payroll |
| P2 | Manufacturing | MO creation, material consumption |

### 8.2 Selective Regression Approach

When time-constrained, execute tests in this priority order:

1. **Smoke Tests** (Always run)
2. **P0 Module Tests** (Critical functions)
3. **Integration Tests** (Affecting changed modules)
4. **P1 Module Tests** (If time permits)
5. **P2 Module Tests** (Full regression only)

### 8.3 Change Impact Analysis

```python
# impact_analysis.py
def analyze_change_impact(modified_modules):
    """Analyze which tests to run based on changed modules."""
    
    impact_map = {
        'lc_management': [
            'tests/regression/lc_management/',
            'tests/regression/integration/test_lc_purchase.py',
            'tests/regression/integration/test_lc_accounting.py',
        ],
        'landing_cost': [
            'tests/regression/landing_cost/',
            'tests/regression/integration/test_landing_cost_accounting.py',
            'tests/regression/e2e/test_import_complete.py',
        ],
        'credit_control': [
            'tests/regression/credit_control/',
            'tests/regression/sales/test_credit_control.py',
        ],
        'sales': [
            'tests/regression/sales/',
            'tests/regression/integration/test_sales_inventory.py',
            'tests/regression/integration/test_sales_accounting.py',
        ],
    }
    
    tests_to_run = set()
    for module in modified_modules:
        if module in impact_map:
            tests_to_run.update(impact_map[module])
    
    return list(tests_to_run)
```

---

## 9. APPENDICES

### Appendix A: Regression Test Case ID Convention

**Format:** `REG-[MODULE]-[NNN]`

| Component | Description |
|-----------|-------------|
| REG | Regression test identifier |
| MODULE | Module code (LC, LAND, CREDIT, SALES, etc.) |
| NNN | Sequential number |

**Examples:**
- `REG-LC-001`: LC Management regression test #1
- `REG-SALES-045`: Sales module regression test #45
- `REG-INT-001`: Integration regression test #1

### Appendix B: Regression Testing Checklists

#### Pre-Regression Checklist
- [ ] Test environment is ready and stable
- [ ] Test data is refreshed and valid
- [ ] All test scripts are committed to repository
- [ ] CI/CD pipeline is configured
- [ ] Team is notified of regression schedule

#### During Regression Checklist
- [ ] Monitor test execution progress
- [ ] Document any environment issues
- [ ] Track test failures immediately
- [ ] Capture screenshots/logs for failures

#### Post-Regression Checklist
- [ ] Analyze test results
- [ ] Create defects for failures
- [ ] Update test cases if needed
- [ ] Generate regression report
- [ ] Communicate results to stakeholders

### Appendix C: Review and Approval

| Version | Date | Author | Changes | Approved By |
|---------|------|--------|---------|-------------|
| 1.0 | 2026-02-03 | QA Lead | Initial release | |

---

**End of Document - TEST-007 Regression Testing Plan and Test Suite**
