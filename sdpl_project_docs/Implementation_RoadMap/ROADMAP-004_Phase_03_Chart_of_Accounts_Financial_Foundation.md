# Phase 3: Chart of Accounts & Financial Foundation
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-004 |
| **Version** | 1.0 |
| **Phase Number** | Phase 3 |
| **Phase Duration** | Week 5 - Week 6 (1.5 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Financial reporting capabilities enhanced by OCA `account_financial_report` (GL, Trial Balance, Aged Balance) and `mis_builder` (KPI/financial report builder). Bank reconciliation UI restored by OCA `account_reconciliation_widget`. Accounting dashboard provided by marketplace `om_account_accountant`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## Table of Contents

1. [Phase Overview](#1-phase-overview)
2. [Milestone 1: Chart of Accounts Design](#2-milestone-1-chart-of-accounts-design)
3. [Milestone 2: Account Types Configuration](#3-milestone-2-account-types-configuration)
4. [Milestone 3: Bangladesh COA XML Creation](#4-milestone-3-bangladesh-coa-xml-creation)
5. [Milestone 4: Account Groups Setup](#5-milestone-4-account-groups-setup)
6. [Milestone 5: Default Account Mappings](#6-milestone-5-default-account-mappings)
7. [Milestone 6: Fiscal Year Configuration](#7-milestone-6-fiscal-year-configuration)
8. [Milestone 7: Journal Configuration](#8-milestone-7-journal-configuration)
9. [Milestone 8: Tax Account Integration](#9-milestone-8-tax-account-integration)
10. [Milestone 9: Testing & Verification](#10-milestone-9-testing--verification)
11. [Milestone 10: Phase Review & Sign-off](#11-milestone-10-phase-review--sign-off)
12. [Phase Dependencies Matrix](#12-phase-dependencies-matrix)
13. [Risk Assessment & Mitigation](#13-risk-assessment--mitigation)
14. [Quality Gates & Checkpoints](#14-quality-gates--checkpoints)
15. [Testing Requirements](#15-testing-requirements)
16. [Documentation Requirements](#16-documentation-requirements)
17. [Phase Completion Criteria](#17-phase-completion-criteria)

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Design Bangladesh-compliant Chart of Accounts | Critical |
| 2 | Configure account types for proper categorization | Critical |
| 3 | Create COA XML for automated import | Critical |
| 4 | Set up account groups for reporting | High |
| 5 | Configure default account mappings | High |
| 6 | Configure fiscal year (July-June) | High |
| 7 | Set up accounting journals | High |
| 8 | Prepare tax account integration | High |
| 9 | Verify all account configurations | Critical |
| 10 | Document accounting setup | Medium |

### 1.2 Scope Definition

#### In Scope
- ~82 Chart of Accounts entries
- Account types configuration
- Account groups for balance sheet/P&L
- Default account mappings (receivable, payable, stock, etc.)
- Fiscal year periods (July-June)
- Accounting journals (Sales, Purchase, Bank, Cash, Misc)
- Tax account links for VAT/AIT
- Account reconciliation settings

#### Out of Scope
- Tax rate configuration (Phase 9)
- User security for accounting (Phase 4)
- Actual transaction entry
- Financial reports development (Phase 14)

### 1.3 Prerequisites & Dependencies

| Prerequisite | Status | Owner |
|--------------|--------|-------|
| Phase 1 & 2 completed | Required | Lead Dev |
| Accounting module installed | Required | Lead Dev |
| Company configured | Required | Lead Dev |
| Currency (BDT) configured | Required | Lead Dev |

### 1.4 Key Deliverables

| # | Deliverable | Format | Owner |
|---|-------------|--------|-------|
| 1 | Chart of Accounts XML | Odoo XML | Lead Dev |
| 2 | Account types configuration | Configuration | Lead Dev |
| 3 | Account groups | Configuration | Lead Dev |
| 4 | Journal configuration | Configuration | Dev 2 |
| 5 | Fiscal year setup | Configuration | Lead Dev |
| 6 | COA verification report | Document | Dev 2 |

### 1.5 Success Criteria

| Criteria | Measurement | Target |
|----------|-------------|--------|
| All accounts created | Account count | 82 |
| No duplicate codes | Validation | Pass |
| Journals created | Journal count | 6+ |
| Fiscal year active | Configuration | Active |
| Trial balance zero | Report | Zero |

### 1.6 Resource Allocation

| Resource | Allocation | Primary Tasks |
|----------|------------|---------------|
| Lead Developer | 100% | COA design, XML creation |
| Developer 2 | 70% | Journals, testing |
| Developer 3 | 50% | Documentation |

---

## 2. Milestone 1: Chart of Accounts Design

### 2.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M3.1 |
| **Milestone Name** | Chart of Accounts Design |
| **Duration** | 0.5 days |
| **Assigned To** | Lead Developer |

### 2.2 Task 1.1: Define Account Structure

**Description**: Design the complete Chart of Accounts structure.

**Account Structure**:

```
ASSETS (1000-1999)
├── 1001-1099: Cash & Bank Accounts
│   ├── 1001: Petty Cash - Dhaka
│   ├── 1002: Petty Cash - Chittagong
│   ├── 1010: SCB Bank Account
│   ├── 1011: DBBL Bank Account
│   └── 1012: BRAC Bank Account
├── 1100-1199: Accounts Receivable
│   ├── 1100: Trade Receivables - Local
│   ├── 1101: Trade Receivables - Export
│   ├── 1110: Employee Receivables
│   └── 1120: Other Receivables
├── 1200-1299: Inventory
│   ├── 1200: Finished Goods Inventory
│   ├── 1210: Raw Materials Inventory
│   ├── 1220: Work in Progress
│   ├── 1230: Goods in Transit
│   └── 1240: Packing Materials
├── 1300-1399: Advances & Prepayments
│   ├── 1300: Advances to Suppliers
│   ├── 1310: Advance Income Tax (AIT)
│   ├── 1320: Prepaid Expenses
│   ├── 1330: LC Margin Deposits
│   └── 1340: Input VAT Receivable
├── 1500-1599: Fixed Assets
│   ├── 1500: Land
│   ├── 1510: Buildings
│   ├── 1520: Machinery & Equipment
│   ├── 1530: Furniture & Fixtures
│   ├── 1540: Vehicles
│   └── 1550: Computer Equipment
└── 1600-1699: Accumulated Depreciation
    ├── 1600: Accum. Dep. - Buildings
    ├── 1610: Accum. Dep. - Machinery
    ├── 1620: Accum. Dep. - Furniture
    ├── 1630: Accum. Dep. - Vehicles
    └── 1640: Accum. Dep. - Computers

LIABILITIES (2000-2999)
├── 2000-2099: Accounts Payable
│   ├── 2000: Trade Payables - Local
│   ├── 2001: Trade Payables - Foreign
│   └── 2010: Accrued Expenses
├── 2100-2199: Tax Liabilities
│   ├── 2100: Output VAT Payable
│   ├── 2110: AIT Payable (Deducted)
│   ├── 2120: Withholding Tax Payable
│   └── 2130: Corporate Tax Payable
├── 2200-2299: LC Liabilities
│   ├── 2200: LC Payment Obligation
│   ├── 2210: Sight LC Payable
│   └── 2220: Usance LC Payable
└── 2300-2399: Other Liabilities
    ├── 2300: Salary Payable
    ├── 2310: Bonus Payable
    ├── 2320: Provident Fund Payable
    └── 2330: Customer Deposits

EQUITY (3000-3999)
├── 3000: Share Capital
├── 3100: Retained Earnings
├── 3200: Current Year Profit/Loss
└── 3300: Reserves

REVENUE (4000-4999)
├── 4000-4099: Sales Revenue
│   ├── 4000: Sales - Baby Care
│   ├── 4010: Sales - Adult Care
│   ├── 4020: Sales - Household
│   ├── 4030: Sales - Food & Beverage
│   ├── 4040: Sales - Oral Care
│   └── 4050: Sales - Medical
├── 4100: E-Commerce Sales
├── 4200: Sales Returns
├── 4300: Sales Discounts
└── 4900: Other Income

COST OF GOODS SOLD (5000-5999)
├── 5000: Cost of Goods Sold
├── 5100: Opening Stock
├── 5200: Purchases
├── 5300: Freight Inward
├── 5400: Customs Duty
├── 5500: Supplementary Duty
├── 5600: AIT on Imports
├── 5700: Other Landing Costs
└── 5900: Closing Stock

EXPENSES (6000-6999)
├── 6000-6099: Personnel Expenses
│   ├── 6000: Salaries & Wages
│   ├── 6010: Bonuses
│   ├── 6020: Provident Fund Contribution
│   └── 6030: Staff Welfare
├── 6100-6199: Logistics Expenses
│   ├── 6100: Freight Outward
│   ├── 6110: Delivery Charges
│   └── 6120: Warehouse Expenses
├── 6200-6299: Administrative Expenses
│   ├── 6200: Rent
│   ├── 6210: Utilities
│   ├── 6220: Communication
│   ├── 6230: Office Supplies
│   └── 6240: Professional Fees
├── 6300-6399: Banking & LC Charges
│   ├── 6300: Bank Charges
│   ├── 6310: LC Opening Commission
│   ├── 6320: LC Amendment Fees
│   ├── 6330: SWIFT Charges
│   └── 6340: Interest Expense
└── 6700: Depreciation Expense
```

**Acceptance Criteria**:
- [ ] Account structure documented
- [ ] Account codes assigned
- [ ] Account types identified

**Estimated Duration**: 3 hours

---

### 2.3 Task 1.2: Map to Odoo Account Types

**Description**: Map accounts to appropriate Odoo account types.

**Account Type Mapping**:

| Code Range | Account Type | Internal Type |
|------------|--------------|---------------|
| 1001-1099 | Bank and Cash | asset_cash |
| 1100-1199 | Receivable | asset_receivable |
| 1200-1299 | Current Assets | asset_current |
| 1300-1399 | Current Assets | asset_current |
| 1500-1599 | Non-current Assets | asset_non_current |
| 1600-1699 | Non-current Assets | asset_non_current |
| 2000-2099 | Payable | liability_payable |
| 2100-2399 | Current Liabilities | liability_current |
| 3000-3999 | Equity | equity |
| 4000-4999 | Income | income |
| 5000-5999 | Cost of Revenue | expense_direct_cost |
| 6000-6999 | Expenses | expense |

**Acceptance Criteria**:
- [ ] All accounts mapped to types
- [ ] Internal types correct

**Estimated Duration**: 1 hour

---

### 2.4 Milestone Deliverables

| Deliverable | Format | Status |
|-------------|--------|--------|
| Account structure document | Markdown | [ ] |
| Account type mapping | Table | [ ] |

---

## 3. Milestone 2: Account Types Configuration

### 3.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M3.2 |
| **Milestone Name** | Account Types Configuration |
| **Duration** | 0.5 days |
| **Assigned To** | Lead Developer |

### 3.2 Task 2.1: Create Account Type XML

**Description**: Create XML configuration for account types.

**XML Configuration**:

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Custom Account Types for Smart Distribution -->

    <!-- Asset Types -->
    <record id="account_type_cash_bd" model="account.account.type">
        <field name="name">Cash and Bank</field>
        <field name="type">asset_cash</field>
        <field name="internal_group">asset</field>
    </record>

    <record id="account_type_receivable_bd" model="account.account.type">
        <field name="name">Receivable</field>
        <field name="type">asset_receivable</field>
        <field name="internal_group">asset</field>
    </record>

    <record id="account_type_inventory_bd" model="account.account.type">
        <field name="name">Inventory</field>
        <field name="type">asset_current</field>
        <field name="internal_group">asset</field>
    </record>

    <!-- Liability Types -->
    <record id="account_type_payable_bd" model="account.account.type">
        <field name="name">Payable</field>
        <field name="type">liability_payable</field>
        <field name="internal_group">liability</field>
    </record>

    <record id="account_type_tax_liability_bd" model="account.account.type">
        <field name="name">Tax Liabilities</field>
        <field name="type">liability_current</field>
        <field name="internal_group">liability</field>
    </record>

    <!-- Equity Types -->
    <record id="account_type_equity_bd" model="account.account.type">
        <field name="name">Equity</field>
        <field name="type">equity</field>
        <field name="internal_group">equity</field>
    </record>

    <!-- Income Types -->
    <record id="account_type_revenue_bd" model="account.account.type">
        <field name="name">Revenue</field>
        <field name="type">income</field>
        <field name="internal_group">income</field>
    </record>

    <!-- Expense Types -->
    <record id="account_type_cogs_bd" model="account.account.type">
        <field name="name">Cost of Goods Sold</field>
        <field name="type">expense_direct_cost</field>
        <field name="internal_group">expense</field>
    </record>

    <record id="account_type_expense_bd" model="account.account.type">
        <field name="name">Operating Expenses</field>
        <field name="type">expense</field>
        <field name="internal_group">expense</field>
    </record>
</odoo>
```

**Acceptance Criteria**:
- [ ] All account types created
- [ ] Internal groups correct

**Estimated Duration**: 2 hours

---

## 4. Milestone 3: Bangladesh COA XML Creation

### 4.1 Milestone Overview

| Field | Value |
|-------|-------|
| **Milestone ID** | M3.3 |
| **Milestone Name** | Bangladesh COA XML Creation |
| **Duration** | 1 day |
| **Assigned To** | Lead Developer |

### 4.2 Task 3.1: Create Chart of Accounts XML

**Description**: Create complete COA XML for import.

**Sample XML Structure**:

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Smart Distribution Chart of Accounts -->

    <!-- ASSETS -->
    <!-- Cash & Bank Accounts -->
    <record id="account_1001" model="account.account">
        <field name="code">1001</field>
        <field name="name">Petty Cash - Dhaka</field>
        <field name="account_type">asset_cash</field>
        <field name="reconcile">False</field>
    </record>

    <record id="account_1010" model="account.account">
        <field name="code">1010</field>
        <field name="name">SCB Bank Account</field>
        <field name="account_type">asset_cash</field>
        <field name="reconcile">True</field>
    </record>

    <!-- Accounts Receivable -->
    <record id="account_1100" model="account.account">
        <field name="code">1100</field>
        <field name="name">Trade Receivables - Local</field>
        <field name="account_type">asset_receivable</field>
        <field name="reconcile">True</field>
    </record>

    <!-- Inventory -->
    <record id="account_1200" model="account.account">
        <field name="code">1200</field>
        <field name="name">Finished Goods Inventory</field>
        <field name="account_type">asset_current</field>
        <field name="reconcile">False</field>
    </record>

    <!-- VAT Receivable -->
    <record id="account_1340" model="account.account">
        <field name="code">1340</field>
        <field name="name">Input VAT Receivable</field>
        <field name="account_type">asset_current</field>
        <field name="reconcile">True</field>
    </record>

    <!-- LIABILITIES -->
    <!-- Accounts Payable -->
    <record id="account_2000" model="account.account">
        <field name="code">2000</field>
        <field name="name">Trade Payables - Local</field>
        <field name="account_type">liability_payable</field>
        <field name="reconcile">True</field>
    </record>

    <!-- VAT Payable -->
    <record id="account_2100" model="account.account">
        <field name="code">2100</field>
        <field name="name">Output VAT Payable</field>
        <field name="account_type">liability_current</field>
        <field name="reconcile">True</field>
    </record>

    <!-- AIT Payable -->
    <record id="account_2110" model="account.account">
        <field name="code">2110</field>
        <field name="name">AIT Payable (Deducted)</field>
        <field name="account_type">liability_current</field>
        <field name="reconcile">True</field>
    </record>

    <!-- EQUITY -->
    <record id="account_3000" model="account.account">
        <field name="code">3000</field>
        <field name="name">Share Capital</field>
        <field name="account_type">equity</field>
        <field name="reconcile">False</field>
    </record>

    <record id="account_3100" model="account.account">
        <field name="code">3100</field>
        <field name="name">Retained Earnings</field>
        <field name="account_type">equity_unaffected</field>
        <field name="reconcile">False</field>
    </record>

    <!-- REVENUE -->
    <record id="account_4000" model="account.account">
        <field name="code">4000</field>
        <field name="name">Sales - Baby Care</field>
        <field name="account_type">income</field>
        <field name="reconcile">False</field>
    </record>

    <!-- COGS -->
    <record id="account_5000" model="account.account">
        <field name="code">5000</field>
        <field name="name">Cost of Goods Sold</field>
        <field name="account_type">expense_direct_cost</field>
        <field name="reconcile">False</field>
    </record>

    <!-- EXPENSES -->
    <record id="account_6000" model="account.account">
        <field name="code">6000</field>
        <field name="name">Salaries &amp; Wages</field>
        <field name="account_type">expense</field>
        <field name="reconcile">False</field>
    </record>

    <record id="account_6700" model="account.account">
        <field name="code">6700</field>
        <field name="name">Depreciation Expense</field>
        <field name="account_type">expense</field>
        <field name="reconcile">False</field>
    </record>

    <!-- Continue for all 82 accounts... -->
</odoo>
```

**Acceptance Criteria**:
- [ ] All 82 accounts defined
- [ ] No duplicate codes
- [ ] XML syntax valid
- [ ] Import successful

**Estimated Duration**: 4 hours

---

## 5-11. Remaining Milestones Summary

| Milestone | Key Tasks | Duration |
|-----------|-----------|----------|
| M3.4: Account Groups | Create groups for BS/P&L | 0.5 days |
| M3.5: Default Mappings | Configure product, partner defaults | 0.5 days |
| M3.6: Fiscal Year | July-June fiscal, periods | 0.5 days |
| M3.7: Journals | Sales, Purchase, Bank, Cash journals | 0.5 days |
| M3.8: Tax Integration | Link accounts for VAT/AIT | 0.5 days |
| M3.9: Testing | Verify all configurations | 0.5 days |
| M3.10: Sign-off | Review and documentation | 0.5 days |

---

## 12. Phase Dependencies Matrix

| Milestone | Depends On | Required For |
|-----------|------------|--------------|
| M3.1 | Phase 2 | M3.2, M3.3 |
| M3.2 | M3.1 | M3.3 |
| M3.3 | M3.2 | M3.4, M3.5 |
| M3.4 | M3.3 | M3.9 |
| M3.5 | M3.3 | M3.7 |
| M3.6 | M3.3 | M3.7 |
| M3.7 | M3.5, M3.6 | M3.8 |
| M3.8 | M3.7 | M3.9 |
| M3.9 | M3.4-M3.8 | M3.10 |
| M3.10 | M3.9 | Phase 4 |

---

## 13-17. Quality & Completion

### Testing Requirements
- [ ] All accounts importable
- [ ] No duplicate account codes
- [ ] Trial balance shows zero
- [ ] Journals post correctly
- [ ] Tax accounts linked

### Documentation Requirements
- [ ] COA documentation
- [ ] Journal configuration guide
- [ ] Fiscal year setup guide

### Phase Completion Criteria
| Criteria | Target |
|----------|--------|
| Account count | 82 |
| Journal count | 6+ |
| Import errors | 0 |
| Trial balance | Zero |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `account_financial_report` | OCA/account-financial-reporting | AGPL-3 | GL, Trial Balance, Aged Receivable/Payable, Partner Ledger |
| `mis_builder` | OCA/mis-builder | AGPL-3 | KPI/Financial report builder with formulas and comparison periods |
| `account_reconciliation_widget` | OCA/account-reconcile | AGPL-3 | Bank reconciliation UI for Community Edition |
| `account_reconcile_oca` | OCA/account-reconcile | AGPL-3 | Enhanced reconciliation engine |
| `om_account_accountant` | Odoo Mates (Tier 2B) | LGPL-3 | Full accounting dashboard for CE |
| `accounting_pdf_reports` | Cybrosys (Tier 2B) | LGPL-3 | PDF financial reports |
| `base_accounting_kit` | Cybrosys (Tier 2B) | LGPL-3 | Comprehensive accounting toolkit for CE |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.6.1 | Chart of Accounts (Bangladesh-Specific) | Full Bangladesh COA with account types and groups | Full |
| RFP 6.6.2 | General Ledger | Foundation via COA; enhanced by OCA account_financial_report | Full |
| RFP 6.6.10 | Financial Reporting | OCA mis_builder + account_financial_report | Full |
| BRD 5.6 | Accounting & Finance Module | Financial foundation for all accounting operations | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| CFG-001 | Odoo Configuration Templates | Server and company configuration for accounting |
| CFG-002 | Bangladesh Chart of Accounts XML | Detailed COA XML data with account mappings |
| ODOO-004 | Tax Configuration VAT AIT Rates | Tax accounts that reference this COA |
| DB-001 | Complete Database Schema Design | Accounting module ERD and schema design |

**END OF PHASE 3 DOCUMENT**
