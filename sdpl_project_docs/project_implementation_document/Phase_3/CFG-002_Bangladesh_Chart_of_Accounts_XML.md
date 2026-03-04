# CFG-002: Bangladesh Chart of Accounts XML

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | CFG-002 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Author** | Smart Distribution ERP Implementation Team |
| **Created Date** | 2025-02-05 |
| **Last Updated** | 2025-02-05 |
| **Classification** | Internal Use |
| **Priority** | Medium (Required Before Go-Live) |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Account Types Configuration](#2-account-types-configuration)
3. [Chart of Accounts - Assets](#3-chart-of-accounts---assets)
4. [Chart of Accounts - Liabilities](#4-chart-of-accounts---liabilities)
5. [Chart of Accounts - Equity](#5-chart-of-accounts---equity)
6. [Chart of Accounts - Revenue](#6-chart-of-accounts---revenue)
7. [Chart of Accounts - Cost of Goods Sold](#7-chart-of-accounts---cost-of-goods-sold)
8. [Chart of Accounts - Expenses](#8-chart-of-accounts---expenses)
9. [Account Reconciliation Settings](#9-account-reconciliation-settings)
10. [Default Account Mappings](#10-default-account-mappings)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete Bangladesh-compliant Chart of Accounts (COA) configuration for Smart Distribution (Pvt.) Ltd's Odoo 19 ERP implementation. The COA is designed to:

- Comply with Bangladesh Financial Reporting Standards (BFRS)
- Support VAT Act 2012 reporting requirements
- Enable Mushak form generation
- Facilitate multi-currency transactions
- Support FMCG distribution business operations

### 1.2 Scope

The Chart of Accounts covers approximately 80 accounts across six main categories:

| Category | Code Range | Account Count |
|----------|------------|---------------|
| Assets | 1000-1999 | 25 |
| Liabilities | 2000-2999 | 15 |
| Equity | 3000-3999 | 5 |
| Revenue | 4000-4999 | 10 |
| Cost of Goods Sold | 5000-5999 | 12 |
| Expenses | 6000-6999 | 15 |
| **Total** | - | **~82** |

### 1.3 Key Features

- **Bangladesh Taka (BDT)** as primary currency
- **July-June fiscal year** alignment
- **VAT/AIT tracking accounts** for compliance
- **LC (Letter of Credit)** specific accounts
- **Multi-warehouse inventory** valuation support

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| FND-001 | System Architecture Document |
| MOD-004 | Bangladesh VAT/AIT Compliance Technical Specification |
| DB-002 | Data Dictionary |
| CFG-001 | Odoo Configuration Templates |

---

## 2. Account Types Configuration

### 2.1 Odoo Account Types Overview

Before defining individual accounts, we must configure the account types that determine financial statement presentation and system behavior.

### 2.2 Account Types XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="1">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - ACCOUNT TYPES            -->
        <!-- Document: CFG-002                             -->
        <!-- Bangladesh Chart of Accounts Configuration    -->
        <!-- ============================================== -->

        <!--
            Odoo 19 uses predefined account types.
            This section documents the types used by Smart Distribution.

            Asset Types:
            - asset_receivable: Accounts Receivable
            - asset_cash: Cash and Bank
            - asset_current: Current Assets
            - asset_non_current: Non-Current Assets
            - asset_prepayments: Prepaid Expenses
            - asset_fixed: Fixed Assets

            Liability Types:
            - liability_payable: Accounts Payable
            - liability_credit_card: Credit Card
            - liability_current: Current Liabilities
            - liability_non_current: Non-Current Liabilities

            Equity Types:
            - equity: Equity
            - equity_unaffected: Unaffected Earnings

            Income Types:
            - income: Income
            - income_other: Other Income

            Expense Types:
            - expense: Expenses
            - expense_depreciation: Depreciation
            - expense_direct_cost: Cost of Revenue (COGS)
        -->

    </data>
</odoo>
```

### 2.3 Account Type Mapping Table

| Account Type | Odoo Internal Type | Balance Sheet/P&L | Normal Balance |
|--------------|-------------------|-------------------|----------------|
| Cash & Bank | asset_cash | Balance Sheet - Current Assets | Debit |
| Accounts Receivable | asset_receivable | Balance Sheet - Current Assets | Debit |
| Current Assets | asset_current | Balance Sheet - Current Assets | Debit |
| Prepayments | asset_prepayments | Balance Sheet - Current Assets | Debit |
| Fixed Assets | asset_fixed | Balance Sheet - Non-Current Assets | Debit |
| Accumulated Depreciation | asset_non_current | Balance Sheet - Non-Current Assets | Credit |
| Accounts Payable | liability_payable | Balance Sheet - Current Liabilities | Credit |
| Current Liabilities | liability_current | Balance Sheet - Current Liabilities | Credit |
| Non-Current Liabilities | liability_non_current | Balance Sheet - Non-Current Liabilities | Credit |
| Equity | equity | Balance Sheet - Equity | Credit |
| Retained Earnings | equity_unaffected | Balance Sheet - Equity | Credit |
| Revenue | income | Profit & Loss - Income | Credit |
| Other Income | income_other | Profit & Loss - Other Income | Credit |
| COGS | expense_direct_cost | Profit & Loss - COGS | Debit |
| Operating Expenses | expense | Profit & Loss - Expenses | Debit |
| Depreciation | expense_depreciation | Profit & Loss - Expenses | Debit |

---

## 3. Chart of Accounts - Assets

### 3.1 Assets Overview (1000-1999)

The Assets section includes all resources owned by Smart Distribution that have future economic value.

### 3.2 Assets XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- ASSETS (1000-1999)                            -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- ========== CASH & BANK ACCOUNTS (1001-1099) ========== -->

        <record id="sd_account_1001" model="account.account">
            <field name="code">1001</field>
            <field name="name">Cash in Hand - Main Office</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1002" model="account.account">
            <field name="code">1002</field>
            <field name="name">Cash in Hand - Warehouse Dhaka</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1003" model="account.account">
            <field name="code">1003</field>
            <field name="name">Cash in Hand - Warehouse Chittagong</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1010" model="account.account">
            <field name="code">1010</field>
            <field name="name">Petty Cash - Main Office</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1011" model="account.account">
            <field name="code">1011</field>
            <field name="name">Petty Cash - Warehouse</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Bank Accounts - BDT -->
        <record id="sd_account_1020" model="account.account">
            <field name="code">1020</field>
            <field name="name">Bank - BRAC Bank Current Account (BDT)</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1021" model="account.account">
            <field name="code">1021</field>
            <field name="name">Bank - Dutch Bangla Bank Current Account (BDT)</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1022" model="account.account">
            <field name="code">1022</field>
            <field name="name">Bank - City Bank LC Account (BDT)</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Bank Accounts - Foreign Currency -->
        <record id="sd_account_1030" model="account.account">
            <field name="code">1030</field>
            <field name="name">Bank - BRAC Bank USD Account</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.USD"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1031" model="account.account">
            <field name="code">1031</field>
            <field name="name">Bank - City Bank USD Account (LC)</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.USD"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1032" model="account.account">
            <field name="code">1032</field>
            <field name="name">Bank - EUR Account</field>
            <field name="account_type">asset_cash</field>
            <field name="currency_id" ref="base.EUR"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== ACCOUNTS RECEIVABLE (1100-1199) ========== -->

        <record id="sd_account_1100" model="account.account">
            <field name="code">1100</field>
            <field name="name">Accounts Receivable - Trade</field>
            <field name="account_type">asset_receivable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1101" model="account.account">
            <field name="code">1101</field>
            <field name="name">Accounts Receivable - Distributors</field>
            <field name="account_type">asset_receivable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1102" model="account.account">
            <field name="code">1102</field>
            <field name="name">Accounts Receivable - Retailers</field>
            <field name="account_type">asset_receivable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1103" model="account.account">
            <field name="code">1103</field>
            <field name="name">Accounts Receivable - E-Commerce</field>
            <field name="account_type">asset_receivable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1110" model="account.account">
            <field name="code">1110</field>
            <field name="name">Allowance for Doubtful Accounts</field>
            <field name="account_type">asset_receivable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== INVENTORY (1200-1299) ========== -->

        <record id="sd_account_1200" model="account.account">
            <field name="code">1200</field>
            <field name="name">Inventory - Finished Goods</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1201" model="account.account">
            <field name="code">1201</field>
            <field name="name">Inventory - Baby Care Products</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1202" model="account.account">
            <field name="code">1202</field>
            <field name="name">Inventory - Adult Care Products</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1203" model="account.account">
            <field name="code">1203</field>
            <field name="name">Inventory - Household Products</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1204" model="account.account">
            <field name="code">1204</field>
            <field name="name">Inventory - Food & Beverage</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1210" model="account.account">
            <field name="code">1210</field>
            <field name="name">Inventory - Raw Materials</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1211" model="account.account">
            <field name="code">1211</field>
            <field name="name">Inventory - Work in Progress</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1212" model="account.account">
            <field name="code">1212</field>
            <field name="name">Inventory - Packaging Materials</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1220" model="account.account">
            <field name="code">1220</field>
            <field name="name">Inventory - In Transit</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1230" model="account.account">
            <field name="code">1230</field>
            <field name="name">Inventory Valuation Adjustment</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== ADVANCES & PREPAYMENTS (1300-1399) ========== -->

        <record id="sd_account_1300" model="account.account">
            <field name="code">1300</field>
            <field name="name">Advances to Suppliers</field>
            <field name="account_type">asset_prepayments</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1301" model="account.account">
            <field name="code">1301</field>
            <field name="name">Advances to Employees</field>
            <field name="account_type">asset_prepayments</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1310" model="account.account">
            <field name="code">1310</field>
            <field name="name">Prepaid Insurance</field>
            <field name="account_type">asset_prepayments</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1311" model="account.account">
            <field name="code">1311</field>
            <field name="name">Prepaid Rent</field>
            <field name="account_type">asset_prepayments</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1312" model="account.account">
            <field name="code">1312</field>
            <field name="name">Prepaid Expenses - Other</field>
            <field name="account_type">asset_prepayments</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- VAT/AIT Receivable Accounts -->
        <record id="sd_account_1340" model="account.account">
            <field name="code">1340</field>
            <field name="name">VAT Receivable (Input VAT)</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1341" model="account.account">
            <field name="code">1341</field>
            <field name="name">AIT Receivable (Advance Tax)</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1342" model="account.account">
            <field name="code">1342</field>
            <field name="name">Import VAT Receivable</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- LC Related Assets -->
        <record id="sd_account_1350" model="account.account">
            <field name="code">1350</field>
            <field name="name">LC Margin Deposit</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1351" model="account.account">
            <field name="code">1351</field>
            <field name="name">LC - Goods in Transit</field>
            <field name="account_type">asset_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== FIXED ASSETS (1500-1699) ========== -->

        <record id="sd_account_1500" model="account.account">
            <field name="code">1500</field>
            <field name="name">Land</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1510" model="account.account">
            <field name="code">1510</field>
            <field name="name">Buildings</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1511" model="account.account">
            <field name="code">1511</field>
            <field name="name">Accumulated Depreciation - Buildings</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1520" model="account.account">
            <field name="code">1520</field>
            <field name="name">Machinery & Equipment</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1521" model="account.account">
            <field name="code">1521</field>
            <field name="name">Accumulated Depreciation - Machinery</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1530" model="account.account">
            <field name="code">1530</field>
            <field name="name">Vehicles</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1531" model="account.account">
            <field name="code">1531</field>
            <field name="name">Accumulated Depreciation - Vehicles</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1540" model="account.account">
            <field name="code">1540</field>
            <field name="name">Office Equipment</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1541" model="account.account">
            <field name="code">1541</field>
            <field name="name">Accumulated Depreciation - Office Equipment</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1550" model="account.account">
            <field name="code">1550</field>
            <field name="name">Computer & IT Equipment</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1551" model="account.account">
            <field name="code">1551</field>
            <field name="name">Accumulated Depreciation - Computer & IT</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1560" model="account.account">
            <field name="code">1560</field>
            <field name="name">Furniture & Fixtures</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1561" model="account.account">
            <field name="code">1561</field>
            <field name="name">Accumulated Depreciation - Furniture</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1570" model="account.account">
            <field name="code">1570</field>
            <field name="name">Warehouse Equipment</field>
            <field name="account_type">asset_fixed</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_1571" model="account.account">
            <field name="code">1571</field>
            <field name="name">Accumulated Depreciation - Warehouse Equipment</field>
            <field name="account_type">asset_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 3.3 Assets Account Summary

| Code | Account Name | Type | Reconcile |
|------|--------------|------|-----------|
| 1001 | Cash in Hand - Main Office | asset_cash | No |
| 1002 | Cash in Hand - Warehouse Dhaka | asset_cash | No |
| 1003 | Cash in Hand - Warehouse Chittagong | asset_cash | No |
| 1010 | Petty Cash - Main Office | asset_cash | No |
| 1011 | Petty Cash - Warehouse | asset_cash | No |
| 1020 | Bank - BRAC Bank Current (BDT) | asset_cash | Yes |
| 1021 | Bank - Dutch Bangla Bank (BDT) | asset_cash | Yes |
| 1022 | Bank - City Bank LC Account | asset_cash | Yes |
| 1030 | Bank - BRAC Bank USD Account | asset_cash | Yes |
| 1031 | Bank - City Bank USD (LC) | asset_cash | Yes |
| 1032 | Bank - EUR Account | asset_cash | Yes |
| 1100 | Accounts Receivable - Trade | asset_receivable | Yes |
| 1101 | AR - Distributors | asset_receivable | Yes |
| 1102 | AR - Retailers | asset_receivable | Yes |
| 1103 | AR - E-Commerce | asset_receivable | Yes |
| 1110 | Allowance for Doubtful Accounts | asset_receivable | No |
| 1200 | Inventory - Finished Goods | asset_current | No |
| 1201-1204 | Inventory by Category | asset_current | No |
| 1210-1212 | Raw Materials/WIP/Packaging | asset_current | No |
| 1220 | Inventory - In Transit | asset_current | No |
| 1230 | Inventory Valuation Adjustment | asset_current | No |
| 1300-1312 | Advances & Prepayments | asset_prepayments | Mixed |
| 1340-1342 | VAT/AIT Receivable | asset_current | No |
| 1350-1351 | LC Margin & Goods in Transit | asset_current | Yes |
| 1500-1571 | Fixed Assets & Depreciation | asset_fixed | No |

---

## 4. Chart of Accounts - Liabilities

### 4.1 Liabilities Overview (2000-2999)

The Liabilities section includes all obligations owed by Smart Distribution to external parties.

### 4.2 Liabilities XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- LIABILITIES (2000-2999)                       -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- ========== ACCOUNTS PAYABLE (2000-2099) ========== -->

        <record id="sd_account_2000" model="account.account">
            <field name="code">2000</field>
            <field name="name">Accounts Payable - Trade</field>
            <field name="account_type">liability_payable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2001" model="account.account">
            <field name="code">2001</field>
            <field name="name">Accounts Payable - Foreign Suppliers</field>
            <field name="account_type">liability_payable</field>
            <field name="currency_id" ref="base.USD"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2002" model="account.account">
            <field name="code">2002</field>
            <field name="name">Accounts Payable - Local Suppliers</field>
            <field name="account_type">liability_payable</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2010" model="account.account">
            <field name="code">2010</field>
            <field name="name">Accrued Expenses</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2011" model="account.account">
            <field name="code">2011</field>
            <field name="name">Accrued Salaries & Wages</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2020" model="account.account">
            <field name="code">2020</field>
            <field name="name">Customer Deposits/Advances</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== TAX LIABILITIES (2100-2199) ========== -->

        <record id="sd_account_2100" model="account.account">
            <field name="code">2100</field>
            <field name="name">VAT Payable (Output VAT)</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2110" model="account.account">
            <field name="code">2110</field>
            <field name="name">AIT Payable (Withheld at Source)</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2120" model="account.account">
            <field name="code">2120</field>
            <field name="name">Income Tax Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2130" model="account.account">
            <field name="code">2130</field>
            <field name="name">Supplementary Duty Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== LC LIABILITIES (2200-2299) ========== -->

        <record id="sd_account_2200" model="account.account">
            <field name="code">2200</field>
            <field name="name">LC Liability - Principal</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2201" model="account.account">
            <field name="code">2201</field>
            <field name="name">LC Liability - USD</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.USD"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2210" model="account.account">
            <field name="code">2210</field>
            <field name="name">LC Interest Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2220" model="account.account">
            <field name="code">2220</field>
            <field name="name">Import Duty Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== OTHER CURRENT LIABILITIES (2300-2399) ========== -->

        <record id="sd_account_2300" model="account.account">
            <field name="code">2300</field>
            <field name="name">Short-term Loans Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2310" model="account.account">
            <field name="code">2310</field>
            <field name="name">Provident Fund Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2320" model="account.account">
            <field name="code">2320</field>
            <field name="name">Gratuity Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2330" model="account.account">
            <field name="code">2330</field>
            <field name="name">Dividend Payable</field>
            <field name="account_type">liability_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== NON-CURRENT LIABILITIES (2500-2599) ========== -->

        <record id="sd_account_2500" model="account.account">
            <field name="code">2500</field>
            <field name="name">Long-term Loans Payable</field>
            <field name="account_type">liability_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_2510" model="account.account">
            <field name="code">2510</field>
            <field name="name">Deferred Tax Liability</field>
            <field name="account_type">liability_non_current</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 5. Chart of Accounts - Equity

### 5.1 Equity Overview (3000-3999)

The Equity section represents the owners' residual interest in the company's assets after deducting liabilities.

### 5.2 Equity XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- EQUITY (3000-3999)                            -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <record id="sd_account_3000" model="account.account">
            <field name="code">3000</field>
            <field name="name">Share Capital</field>
            <field name="account_type">equity</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_3010" model="account.account">
            <field name="code">3010</field>
            <field name="name">Share Premium</field>
            <field name="account_type">equity</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_3100" model="account.account">
            <field name="code">3100</field>
            <field name="name">Retained Earnings</field>
            <field name="account_type">equity_unaffected</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_3110" model="account.account">
            <field name="code">3110</field>
            <field name="name">Current Year Earnings</field>
            <field name="account_type">equity_unaffected</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_3200" model="account.account">
            <field name="code">3200</field>
            <field name="name">General Reserve</field>
            <field name="account_type">equity</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_3300" model="account.account">
            <field name="code">3300</field>
            <field name="name">Foreign Currency Translation Reserve</field>
            <field name="account_type">equity</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 6. Chart of Accounts - Revenue

### 6.1 Revenue Overview (4000-4999)

The Revenue section captures all income from Smart Distribution's business operations.

### 6.2 Revenue XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- REVENUE (4000-4999)                           -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- ========== SALES REVENUE (4000-4099) ========== -->

        <record id="sd_account_4000" model="account.account">
            <field name="code">4000</field>
            <field name="name">Sales Revenue - General</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4001" model="account.account">
            <field name="code">4001</field>
            <field name="name">Sales Revenue - Baby Care</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4002" model="account.account">
            <field name="code">4002</field>
            <field name="name">Sales Revenue - Adult Care</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4003" model="account.account">
            <field name="code">4003</field>
            <field name="name">Sales Revenue - Household</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4004" model="account.account">
            <field name="code">4004</field>
            <field name="name">Sales Revenue - Food & Beverage</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4005" model="account.account">
            <field name="code">4005</field>
            <field name="name">Sales Revenue - Oral Care</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4006" model="account.account">
            <field name="code">4006</field>
            <field name="name">Sales Revenue - Medical</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4010" model="account.account">
            <field name="code">4010</field>
            <field name="name">Sales Revenue - Manufactured Products</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- E-Commerce Sales -->
        <record id="sd_account_4100" model="account.account">
            <field name="code">4100</field>
            <field name="name">Sales Revenue - E-Commerce</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== SALES ADJUSTMENTS (4200-4299) ========== -->

        <record id="sd_account_4200" model="account.account">
            <field name="code">4200</field>
            <field name="name">Sales Returns & Allowances</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4210" model="account.account">
            <field name="code">4210</field>
            <field name="name">Sales Discounts</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4220" model="account.account">
            <field name="code">4220</field>
            <field name="name">Trade Discounts</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4230" model="account.account">
            <field name="code">4230</field>
            <field name="name">Volume Rebates</field>
            <field name="account_type">income</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== OTHER INCOME (4900-4999) ========== -->

        <record id="sd_account_4900" model="account.account">
            <field name="code">4900</field>
            <field name="name">Other Income</field>
            <field name="account_type">income_other</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4910" model="account.account">
            <field name="code">4910</field>
            <field name="name">Interest Income</field>
            <field name="account_type">income_other</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4920" model="account.account">
            <field name="code">4920</field>
            <field name="name">Foreign Exchange Gain</field>
            <field name="account_type">income_other</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4930" model="account.account">
            <field name="code">4930</field>
            <field name="name">Gain on Asset Disposal</field>
            <field name="account_type">income_other</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_4940" model="account.account">
            <field name="code">4940</field>
            <field name="name">Commission Income</field>
            <field name="account_type">income_other</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 7. Chart of Accounts - Cost of Goods Sold

### 7.1 COGS Overview (5000-5999)

The COGS section captures all direct costs attributable to the production and sale of goods.

### 7.2 COGS XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- COST OF GOODS SOLD (5000-5999)               -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- ========== DIRECT COSTS (5000-5099) ========== -->

        <record id="sd_account_5000" model="account.account">
            <field name="code">5000</field>
            <field name="name">Cost of Goods Sold - General</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5001" model="account.account">
            <field name="code">5001</field>
            <field name="name">COGS - Baby Care Products</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5002" model="account.account">
            <field name="code">5002</field>
            <field name="name">COGS - Adult Care Products</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5003" model="account.account">
            <field name="code">5003</field>
            <field name="name">COGS - Household Products</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5004" model="account.account">
            <field name="code">5004</field>
            <field name="name">COGS - Food & Beverage</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5005" model="account.account">
            <field name="code">5005</field>
            <field name="name">COGS - Oral Care Products</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5006" model="account.account">
            <field name="code">5006</field>
            <field name="name">COGS - Medical Products</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5010" model="account.account">
            <field name="code">5010</field>
            <field name="name">COGS - Manufactured Products</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== INVENTORY ACCOUNTS (5100-5199) ========== -->

        <record id="sd_account_5100" model="account.account">
            <field name="code">5100</field>
            <field name="name">Opening Stock</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5110" model="account.account">
            <field name="code">5110</field>
            <field name="name">Purchases - Trading Goods</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5120" model="account.account">
            <field name="code">5120</field>
            <field name="name">Purchases - Raw Materials</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5130" model="account.account">
            <field name="code">5130</field>
            <field name="name">Purchases - Packaging Materials</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5190" model="account.account">
            <field name="code">5190</field>
            <field name="name">Purchase Returns & Allowances</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5195" model="account.account">
            <field name="code">5195</field>
            <field name="name">Purchase Discounts</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== IMPORT COSTS (5300-5399) ========== -->

        <record id="sd_account_5300" model="account.account">
            <field name="code">5300</field>
            <field name="name">Freight Inward - Local</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5310" model="account.account">
            <field name="code">5310</field>
            <field name="name">Freight Inward - International</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5320" model="account.account">
            <field name="code">5320</field>
            <field name="name">Import Duty</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5330" model="account.account">
            <field name="code">5330</field>
            <field name="name">Customs Clearance Charges</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5340" model="account.account">
            <field name="code">5340</field>
            <field name="name">Port Charges</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5350" model="account.account">
            <field name="code">5350</field>
            <field name="name">Landing Costs - Other</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CLOSING STOCK (5900-5999) ========== -->

        <record id="sd_account_5900" model="account.account">
            <field name="code">5900</field>
            <field name="name">Closing Stock</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5910" model="account.account">
            <field name="code">5910</field>
            <field name="name">Stock Adjustment</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_5920" model="account.account">
            <field name="code">5920</field>
            <field name="name">Inventory Write-Off (Expired/Damaged)</field>
            <field name="account_type">expense_direct_cost</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 8. Chart of Accounts - Expenses

### 8.1 Expenses Overview (6000-6999)

The Expenses section captures all operating costs not directly attributable to production.

### 8.2 Expenses XML Data

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- EXPENSES (6000-6999)                          -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- ========== PERSONNEL COSTS (6000-6099) ========== -->

        <record id="sd_account_6000" model="account.account">
            <field name="code">6000</field>
            <field name="name">Salaries & Wages</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6010" model="account.account">
            <field name="code">6010</field>
            <field name="name">Employee Benefits</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6020" model="account.account">
            <field name="code">6020</field>
            <field name="name">Provident Fund Contribution</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6030" model="account.account">
            <field name="code">6030</field>
            <field name="name">Gratuity Expense</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6040" model="account.account">
            <field name="code">6040</field>
            <field name="name">Staff Welfare</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6050" model="account.account">
            <field name="code">6050</field>
            <field name="name">Training & Development</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== LOGISTICS & DISTRIBUTION (6100-6199) ========== -->

        <record id="sd_account_6100" model="account.account">
            <field name="code">6100</field>
            <field name="name">Freight Outward - Local Delivery</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6110" model="account.account">
            <field name="code">6110</field>
            <field name="name">Vehicle Running Expenses</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6120" model="account.account">
            <field name="code">6120</field>
            <field name="name">Vehicle Maintenance & Repairs</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6130" model="account.account">
            <field name="code">6130</field>
            <field name="name">Warehouse Expenses</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== ADMINISTRATIVE EXPENSES (6200-6299) ========== -->

        <record id="sd_account_6200" model="account.account">
            <field name="code">6200</field>
            <field name="name">Rent Expense</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6210" model="account.account">
            <field name="code">6210</field>
            <field name="name">Utilities (Electricity, Water, Gas)</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6220" model="account.account">
            <field name="code">6220</field>
            <field name="name">Telephone & Internet</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6230" model="account.account">
            <field name="code">6230</field>
            <field name="name">Office Supplies & Stationery</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6240" model="account.account">
            <field name="code">6240</field>
            <field name="name">Printing & Reproduction</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6250" model="account.account">
            <field name="code">6250</field>
            <field name="name">Repairs & Maintenance - General</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6260" model="account.account">
            <field name="code">6260</field>
            <field name="name">Insurance Expense</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6270" model="account.account">
            <field name="code">6270</field>
            <field name="name">Travel & Conveyance</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6280" model="account.account">
            <field name="code">6280</field>
            <field name="name">Entertainment Expense</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== LC & BANKING CHARGES (6300-6399) ========== -->

        <record id="sd_account_6300" model="account.account">
            <field name="code">6300</field>
            <field name="name">LC Opening Charges</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6310" model="account.account">
            <field name="code">6310</field>
            <field name="name">LC Amendment Charges</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6320" model="account.account">
            <field name="code">6320</field>
            <field name="name">LC Interest Expense</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6330" model="account.account">
            <field name="code">6330</field>
            <field name="name">Bank Charges & Fees</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6340" model="account.account">
            <field name="code">6340</field>
            <field name="name">Interest Expense - Bank Loans</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== PROFESSIONAL FEES (6400-6499) ========== -->

        <record id="sd_account_6400" model="account.account">
            <field name="code">6400</field>
            <field name="name">Legal & Professional Fees</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6410" model="account.account">
            <field name="code">6410</field>
            <field name="name">Audit Fees</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6420" model="account.account">
            <field name="code">6420</field>
            <field name="name">Consultancy Fees</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== SALES & MARKETING (6500-6599) ========== -->

        <record id="sd_account_6500" model="account.account">
            <field name="code">6500</field>
            <field name="name">Advertising & Promotion</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6510" model="account.account">
            <field name="code">6510</field>
            <field name="name">Sales Commission</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6520" model="account.account">
            <field name="code">6520</field>
            <field name="name">Marketing Expenses</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== IT EXPENSES (6600-6699) ========== -->

        <record id="sd_account_6600" model="account.account">
            <field name="code">6600</field>
            <field name="name">Software Licenses & Subscriptions</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6610" model="account.account">
            <field name="code">6610</field>
            <field name="name">IT Support & Maintenance</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== DEPRECIATION (6700-6799) ========== -->

        <record id="sd_account_6700" model="account.account">
            <field name="code">6700</field>
            <field name="name">Depreciation Expense</field>
            <field name="account_type">expense_depreciation</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== OTHER EXPENSES (6800-6899) ========== -->

        <record id="sd_account_6800" model="account.account">
            <field name="code">6800</field>
            <field name="name">Bad Debt Expense</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6810" model="account.account">
            <field name="code">6810</field>
            <field name="name">Foreign Exchange Loss</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6820" model="account.account">
            <field name="code">6820</field>
            <field name="name">Loss on Asset Disposal</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_account_6900" model="account.account">
            <field name="code">6900</field>
            <field name="name">Miscellaneous Expenses</field>
            <field name="account_type">expense</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 9. Account Reconciliation Settings

### 9.1 Reconciliation Overview

Bank and partner accounts require reconciliation to match transactions with bank statements and invoices.

### 9.2 Reconciliation Configuration

| Account Type | Reconcile | Reason |
|--------------|-----------|--------|
| Bank Accounts (1020-1032) | Yes | Bank statement reconciliation |
| Accounts Receivable (1100-1103) | Yes | Invoice/payment matching |
| Accounts Payable (2000-2002) | Yes | Bill/payment matching |
| Advances (1300-1301) | Yes | Advance settlement tracking |
| LC Accounts (1350-1351, 2200-2201) | Yes | LC document tracking |
| Customer Deposits (2020) | Yes | Deposit application |
| Loans (2300, 2500) | Yes | Loan repayment tracking |

### 9.3 Reconciliation Models XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- RECONCILIATION MODELS                         -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- Bank Fee Reconciliation Model -->
        <record id="sd_reconcile_model_bank_fees" model="account.reconcile.model">
            <field name="name">Bank Fees & Charges</field>
            <field name="rule_type">writeoff_suggestion</field>
            <field name="match_nature">amount_received_lower</field>
            <field name="auto_reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_reconcile_model_bank_fees_line" model="account.reconcile.model.line">
            <field name="model_id" ref="sd_reconcile_model_bank_fees"/>
            <field name="account_id" ref="sd_account_6330"/>
            <field name="amount_type">percentage</field>
            <field name="amount" eval="100"/>
            <field name="label">Bank Charges</field>
        </record>

        <!-- Interest Income Reconciliation Model -->
        <record id="sd_reconcile_model_interest" model="account.reconcile.model">
            <field name="name">Bank Interest Income</field>
            <field name="rule_type">writeoff_suggestion</field>
            <field name="match_nature">amount_received_higher</field>
            <field name="auto_reconcile" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_reconcile_model_interest_line" model="account.reconcile.model.line">
            <field name="model_id" ref="sd_reconcile_model_interest"/>
            <field name="account_id" ref="sd_account_4910"/>
            <field name="amount_type">percentage</field>
            <field name="amount" eval="100"/>
            <field name="label">Interest Received</field>
        </record>

    </data>
</odoo>
```

---

## 10. Default Account Mappings

### 10.1 Product Category Account Defaults

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- DEFAULT ACCOUNT MAPPINGS                      -->
        <!-- Smart Distribution Chart of Accounts          -->
        <!-- ============================================== -->

        <!-- Default Product Category Accounts -->
        <record id="sd_product_category_all" model="product.category">
            <field name="name">All Products</field>
            <field name="property_account_income_categ_id" ref="sd_account_4000"/>
            <field name="property_account_expense_categ_id" ref="sd_account_5000"/>
            <field name="property_stock_valuation_account_id" ref="sd_account_1200"/>
            <field name="property_stock_account_input_categ_id" ref="sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_account_1220"/>
        </record>

    </data>
</odoo>
```

### 10.2 Journal Default Accounts

| Journal | Type | Default Debit | Default Credit |
|---------|------|---------------|----------------|
| Bank - BRAC BDT | Bank | 1020 | 1020 |
| Bank - City Bank LC | Bank | 1022 | 1022 |
| Bank - USD | Bank | 1030 | 1030 |
| Cash | Cash | 1001 | 1001 |
| Sales | Sale | 1100 | 4000 |
| Purchases | Purchase | 5110 | 2000 |
| Miscellaneous | General | - | - |

### 10.3 Partner Default Accounts

| Partner Type | Receivable Account | Payable Account |
|--------------|-------------------|-----------------|
| Distributor | 1101 | 2000 |
| Retailer | 1102 | 2000 |
| E-Commerce | 1103 | 2000 |
| Foreign Supplier | 1100 | 2001 |
| Local Supplier | 1100 | 2002 |

---

## 11. Implementation Guidelines

### 11.1 Installation Steps

1. **Backup Existing Data**
   ```bash
   pg_dump -U odoo smart_distribution > backup_before_coa.sql
   ```

2. **Create XML Data File**
   - Save all XML sections to: `smart_distribution_addons/sd_coa/data/`
   - File structure:
     ```
     sd_coa/
     ├── __manifest__.py
     ├── __init__.py
     └── data/
         ├── account_types.xml
         ├── chart_of_accounts_assets.xml
         ├── chart_of_accounts_liabilities.xml
         ├── chart_of_accounts_equity.xml
         ├── chart_of_accounts_revenue.xml
         ├── chart_of_accounts_cogs.xml
         ├── chart_of_accounts_expenses.xml
         └── reconciliation_models.xml
     ```

3. **Create Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Chart of Accounts',
       'version': '19.0.1.0.0',
       'category': 'Accounting/Localizations',
       'summary': 'Bangladesh Chart of Accounts for Smart Distribution',
       'description': """
           Bangladesh-compliant Chart of Accounts
           - BFRS compliant account structure
           - VAT Act 2012 support
           - Multi-currency support
           - LC accounting support
       """,
       'depends': ['account', 'base'],
       'data': [
           'data/account_types.xml',
           'data/chart_of_accounts_assets.xml',
           'data/chart_of_accounts_liabilities.xml',
           'data/chart_of_accounts_equity.xml',
           'data/chart_of_accounts_revenue.xml',
           'data/chart_of_accounts_cogs.xml',
           'data/chart_of_accounts_expenses.xml',
           'data/reconciliation_models.xml',
       ],
       'installable': True,
       'application': False,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

4. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_coa -d smart_distribution
   ```

### 11.2 Verification Checklist

| Check | Command/Action | Expected Result |
|-------|----------------|-----------------|
| Account Count | Settings > Accounting > Chart of Accounts | ~82 accounts |
| No Duplicates | Check for duplicate codes | All codes unique |
| Type Verification | Filter by account type | Correct categorization |
| Currency Assignment | Check multi-currency accounts | USD/EUR assigned correctly |
| Reconciliation | Filter reconcilable accounts | Bank/AR/AP reconcilable |

### 11.3 Post-Installation Tasks

1. **Set Default Accounts in Settings**
   - Navigate to: Accounting > Configuration > Settings
   - Configure default accounts for:
     - Default Sales Tax
     - Default Purchase Tax
     - Inter-Company Transfer Account
     - Currency Exchange Gain/Loss

2. **Configure Journals**
   - Create journals with appropriate default accounts
   - Link bank accounts to corresponding journals

3. **Set Partner Defaults**
   - Configure default receivable/payable accounts by partner category

---

## 12. Appendices

### Appendix A: Account Code Structure

```
1XXX - Assets
  10XX - Cash & Bank
  11XX - Accounts Receivable
  12XX - Inventory
  13XX - Advances & Prepayments
  15XX - Fixed Assets

2XXX - Liabilities
  20XX - Accounts Payable & Accruals
  21XX - Tax Liabilities
  22XX - LC Liabilities
  23XX - Other Current Liabilities
  25XX - Non-Current Liabilities

3XXX - Equity
  30XX - Share Capital & Premium
  31XX - Retained Earnings
  32XX - Reserves

4XXX - Revenue
  40XX - Sales Revenue
  42XX - Sales Adjustments
  49XX - Other Income

5XXX - Cost of Goods Sold
  50XX - Direct Costs
  51XX - Purchases
  53XX - Import/Landing Costs
  59XX - Closing Stock & Adjustments

6XXX - Operating Expenses
  60XX - Personnel
  61XX - Logistics
  62XX - Administrative
  63XX - Banking & LC
  64XX - Professional Fees
  65XX - Sales & Marketing
  66XX - IT Expenses
  67XX - Depreciation
  68XX - Other Expenses
```

### Appendix B: VAT Account Flow

```
Purchase with VAT:
  Dr. 5110 Purchases           XXX
  Dr. 1340 VAT Receivable      XXX (15%)
      Cr. 2000 Accounts Payable    XXX

Sale with VAT:
  Dr. 1100 Accounts Receivable XXX
      Cr. 4000 Sales Revenue       XXX
      Cr. 2100 VAT Payable         XXX (15%)

Monthly VAT Settlement:
  Dr. 2100 VAT Payable         XXX
      Cr. 1340 VAT Receivable      XXX
      Cr. 1020 Bank (Net Payable)  XXX
```

### Appendix C: Related Documents

| Document ID | Document Name | Relationship |
|-------------|---------------|--------------|
| CFG-001 | Odoo Configuration Templates | Base configuration |
| CFG-003 | User Permissions Matrix | Account access control |
| ODOO-004 | Tax Configuration | Tax account mappings |
| MOD-004 | VAT/AIT Compliance | Tax calculation logic |
| DB-002 | Data Dictionary | Field definitions |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - CFG-002: Bangladesh Chart of Accounts XML*
