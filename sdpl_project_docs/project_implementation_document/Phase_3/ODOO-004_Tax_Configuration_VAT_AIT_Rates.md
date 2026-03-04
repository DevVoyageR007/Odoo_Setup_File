# ODOO-004: Tax Configuration (VAT/AIT Rates)

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-004 |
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
2. [Bangladesh Tax Framework](#2-bangladesh-tax-framework)
3. [Tax Definitions XML](#3-tax-definitions-xml)
4. [Tax Account Mappings](#4-tax-account-mappings)
5. [Fiscal Position Configuration](#5-fiscal-position-configuration)
6. [Tax Groups Configuration](#6-tax-groups-configuration)
7. [Implementation Guidelines](#7-implementation-guidelines)
8. [Appendices](#8-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete tax configuration for Smart Distribution's Odoo 19 ERP implementation, covering Bangladesh VAT Act 2012 and Advance Income Tax (AIT) requirements.

### 1.2 Tax Types Overview

| Tax Type | Rate | Direction | Account |
|----------|------|-----------|---------|
| VAT - Sales (Output) | 15% | Sales | 2100 |
| VAT - Purchase (Input) | 15% | Purchase | 1340 |
| VAT - Zero Rated | 0% | Export | - |
| VAT - Exempt | N/A | Various | - |
| AIT - Goods (TIN) | 5% | Purchase | 2110 |
| AIT - Goods (No TIN) | 7.5% | Purchase | 2110 |
| AIT - Services (TIN) | 7.5% | Purchase | 2110 |
| AIT - Services (No TIN) | 10% | Purchase | 2110 |
| Import VAT | 15% | Import | 1342 |
| Import Duty | Variable | Import | 5320 |

### 1.3 Compliance Requirements

- **VAT Act 2012**: Mandatory 15% VAT on most goods/services
- **NBR Registration**: BIN required for VAT compliance
- **Mushak Forms**: 6.3 (Sales), 6.4 (Purchases), 6.5 (Sales Return)
- **Monthly Filing**: Due by 15th of following month
- **AIT Deduction**: At source for qualifying payments

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| CFG-002 | Bangladesh Chart of Accounts XML |
| MOD-004 | Bangladesh VAT/AIT Compliance Technical Spec |
| CFG-004 | System Parameters Configuration Guide |

---

## 2. Bangladesh Tax Framework

### 2.1 VAT Categories

| Category | Rate | Description | Mushak Form |
|----------|------|-------------|-------------|
| Standard | 15% | Most goods/services | 6.3/6.4 |
| Zero-Rated | 0% | Exports | 6.3 |
| Exempt | N/A | Essential goods | - |
| Non-VAT | N/A | Outside VAT scope | - |

### 2.2 AIT Rate Structure

| Transaction Type | With TIN | Without TIN |
|------------------|----------|-------------|
| Goods Supply | 5% | 7.5% |
| Service Supply | 7.5% | 10% |
| Commission/Agency | 10% | 15% |
| Transport | 3% | 5% |
| Contractor | 2% | 4% |

### 2.3 Import Duty Structure

| Product Category | CD Rate | RD Rate | SD Rate | VAT Rate |
|------------------|---------|---------|---------|----------|
| Baby Diapers (HS 9619) | 25% | 3% | 20% | 15% |
| FMCG General | 25% | 3% | Varies | 15% |
| Raw Materials | 5-10% | 3% | 0% | 15% |

---

## 3. Tax Definitions XML

### 3.1 Sales Taxes (Output VAT)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - TAX CONFIGURATION        -->
        <!-- Document: ODOO-004                            -->
        <!-- Bangladesh VAT/AIT Tax Definitions            -->
        <!-- ============================================== -->

        <!-- ========== TAX GROUPS ========== -->

        <record id="sd_tax_group_vat" model="account.tax.group">
            <field name="name">VAT</field>
            <field name="sequence">1</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_tax_group_ait" model="account.tax.group">
            <field name="name">AIT (Advance Income Tax)</field>
            <field name="sequence">2</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_tax_group_import" model="account.tax.group">
            <field name="name">Import Duties</field>
            <field name="sequence">3</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== SALES TAXES (OUTPUT VAT) ========== -->

        <!-- VAT 15% - Sales -->
        <record id="sd_tax_vat_sales_15" model="account.tax">
            <field name="name">VAT 15% (Sales)</field>
            <field name="description">VAT15S</field>
            <field name="type_tax_use">sale</field>
            <field name="amount_type">percent</field>
            <field name="amount">15</field>
            <field name="tax_group_id" ref="sd_tax_group_vat"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">10</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Invoice Line for VAT 15% Sales -->
        <record id="sd_tax_vat_sales_15_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_sales_15"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_vat_sales_15_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_sales_15"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_2100"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- Refund Lines for VAT 15% Sales -->
        <record id="sd_tax_vat_sales_15_refund" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_sales_15"/>
            <field name="repartition_type">base</field>
            <field name="document_type">refund</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_vat_sales_15_refund_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_sales_15"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">refund</field>
            <field name="account_id" ref="sd_coa.sd_account_2100"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- VAT 0% - Zero-Rated (Exports) -->
        <record id="sd_tax_vat_sales_0" model="account.tax">
            <field name="name">VAT 0% (Zero-Rated/Export)</field>
            <field name="description">VAT0S</field>
            <field name="type_tax_use">sale</field>
            <field name="amount_type">percent</field>
            <field name="amount">0</field>
            <field name="tax_group_id" ref="sd_tax_group_vat"/>
            <field name="price_include" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">20</field>
            <field name="active" eval="True"/>
        </record>

        <!-- VAT Exempt - Sales -->
        <record id="sd_tax_vat_sales_exempt" model="account.tax">
            <field name="name">VAT Exempt (Sales)</field>
            <field name="description">VATES</field>
            <field name="type_tax_use">sale</field>
            <field name="amount_type">percent</field>
            <field name="amount">0</field>
            <field name="tax_group_id" ref="sd_tax_group_vat"/>
            <field name="price_include" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">30</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

### 3.2 Purchase Taxes (Input VAT)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- PURCHASE TAXES (INPUT VAT)                    -->
        <!-- ============================================== -->

        <!-- VAT 15% - Purchase -->
        <record id="sd_tax_vat_purchase_15" model="account.tax">
            <field name="name">VAT 15% (Purchase)</field>
            <field name="description">VAT15P</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">15</field>
            <field name="tax_group_id" ref="sd_tax_group_vat"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">10</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Invoice Line for VAT 15% Purchase -->
        <record id="sd_tax_vat_purchase_15_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_purchase_15"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_vat_purchase_15_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_purchase_15"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_1340"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- Refund Lines for VAT 15% Purchase -->
        <record id="sd_tax_vat_purchase_15_refund" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_purchase_15"/>
            <field name="repartition_type">base</field>
            <field name="document_type">refund</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_vat_purchase_15_refund_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_vat_purchase_15"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">refund</field>
            <field name="account_id" ref="sd_coa.sd_account_1340"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- VAT 0% - Purchase (Zero-Rated Goods) -->
        <record id="sd_tax_vat_purchase_0" model="account.tax">
            <field name="name">VAT 0% (Purchase)</field>
            <field name="description">VAT0P</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">0</field>
            <field name="tax_group_id" ref="sd_tax_group_vat"/>
            <field name="price_include" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">20</field>
            <field name="active" eval="True"/>
        </record>

        <!-- VAT Exempt - Purchase -->
        <record id="sd_tax_vat_purchase_exempt" model="account.tax">
            <field name="name">VAT Exempt (Purchase)</field>
            <field name="description">VATEP</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">0</field>
            <field name="tax_group_id" ref="sd_tax_group_vat"/>
            <field name="price_include" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">30</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

### 3.3 AIT Taxes (Advance Income Tax)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- AIT TAXES (ADVANCE INCOME TAX)                -->
        <!-- ============================================== -->

        <!-- AIT 5% - Goods (With TIN) -->
        <record id="sd_tax_ait_goods_5" model="account.tax">
            <field name="name">AIT 5% - Goods (TIN)</field>
            <field name="description">AIT5G</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">5</field>
            <field name="tax_group_id" ref="sd_tax_group_ait"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">100</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_tax_ait_goods_5_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_goods_5"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_ait_goods_5_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_goods_5"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_2110"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- AIT 7.5% - Goods (No TIN) -->
        <record id="sd_tax_ait_goods_7_5" model="account.tax">
            <field name="name">AIT 7.5% - Goods (No TIN)</field>
            <field name="description">AIT75G</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">7.5</field>
            <field name="tax_group_id" ref="sd_tax_group_ait"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">101</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_tax_ait_goods_7_5_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_goods_7_5"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_ait_goods_7_5_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_goods_7_5"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_2110"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- AIT 7.5% - Services (With TIN) -->
        <record id="sd_tax_ait_services_7_5" model="account.tax">
            <field name="name">AIT 7.5% - Services (TIN)</field>
            <field name="description">AIT75S</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">7.5</field>
            <field name="tax_group_id" ref="sd_tax_group_ait"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">110</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_tax_ait_services_7_5_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_services_7_5"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_ait_services_7_5_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_services_7_5"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_2110"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- AIT 10% - Services (No TIN) -->
        <record id="sd_tax_ait_services_10" model="account.tax">
            <field name="name">AIT 10% - Services (No TIN)</field>
            <field name="description">AIT10S</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">10</field>
            <field name="tax_group_id" ref="sd_tax_group_ait"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">111</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_tax_ait_services_10_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_services_10"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_ait_services_10_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_ait_services_10"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_2110"/>
            <field name="factor_percent">100</field>
        </record>

    </data>
</odoo>
```

### 3.4 Import Taxes

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- IMPORT TAXES                                  -->
        <!-- ============================================== -->

        <!-- Import VAT 15% -->
        <record id="sd_tax_import_vat_15" model="account.tax">
            <field name="name">Import VAT 15%</field>
            <field name="description">IVAT15</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">15</field>
            <field name="tax_group_id" ref="sd_tax_group_import"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">200</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_tax_import_vat_15_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_import_vat_15"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_import_vat_15_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_import_vat_15"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_1342"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- Customs Duty 25% -->
        <record id="sd_tax_customs_duty_25" model="account.tax">
            <field name="name">Customs Duty 25%</field>
            <field name="description">CD25</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">25</field>
            <field name="tax_group_id" ref="sd_tax_group_import"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">201</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_tax_customs_duty_25_invoice" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_customs_duty_25"/>
            <field name="repartition_type">base</field>
            <field name="document_type">invoice</field>
            <field name="factor_percent">100</field>
        </record>

        <record id="sd_tax_customs_duty_25_invoice_tax" model="account.tax.repartition.line">
            <field name="tax_id" ref="sd_tax_customs_duty_25"/>
            <field name="repartition_type">tax</field>
            <field name="document_type">invoice</field>
            <field name="account_id" ref="sd_coa.sd_account_5320"/>
            <field name="factor_percent">100</field>
        </record>

        <!-- Regulatory Duty 3% -->
        <record id="sd_tax_regulatory_duty_3" model="account.tax">
            <field name="name">Regulatory Duty 3%</field>
            <field name="description">RD3</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">3</field>
            <field name="tax_group_id" ref="sd_tax_group_import"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">202</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Supplementary Duty 20% -->
        <record id="sd_tax_supplementary_duty_20" model="account.tax">
            <field name="name">Supplementary Duty 20%</field>
            <field name="description">SD20</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">20</field>
            <field name="tax_group_id" ref="sd_tax_group_import"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">203</field>
            <field name="active" eval="True"/>
        </record>

        <!-- AIT on Import 5% -->
        <record id="sd_tax_ait_import_5" model="account.tax">
            <field name="name">AIT on Import 5%</field>
            <field name="description">AITIMP5</field>
            <field name="type_tax_use">purchase</field>
            <field name="amount_type">percent</field>
            <field name="amount">5</field>
            <field name="tax_group_id" ref="sd_tax_group_ait"/>
            <field name="price_include" eval="False"/>
            <field name="include_base_amount" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">204</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

---

## 4. Tax Account Mappings

### 4.1 Account Mapping Summary

| Tax | Type | Account Code | Account Name |
|-----|------|--------------|--------------|
| VAT Sales 15% | Output | 2100 | VAT Payable |
| VAT Purchase 15% | Input | 1340 | VAT Receivable |
| Import VAT | Input | 1342 | Import VAT Receivable |
| AIT (All types) | Payable | 2110 | AIT Payable |
| Customs Duty | Expense | 5320 | Import Duty |
| Regulatory Duty | Expense | 5320 | Import Duty |
| Supplementary Duty | Payable | 2130 | SD Payable |

---

## 5. Fiscal Position Configuration

### 5.1 Fiscal Positions XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- FISCAL POSITIONS                              -->
        <!-- ============================================== -->

        <!-- ========== DOMESTIC (VAT REGISTERED) ========== -->

        <record id="sd_fiscal_domestic_vat" model="account.fiscal.position">
            <field name="name">Domestic - VAT Registered</field>
            <field name="auto_apply" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="note">Standard domestic sales/purchases with VAT</field>
        </record>

        <!-- ========== DOMESTIC (NON-VAT) ========== -->

        <record id="sd_fiscal_domestic_non_vat" model="account.fiscal.position">
            <field name="name">Domestic - Non-VAT Registered</field>
            <field name="auto_apply" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="note">Domestic transactions without VAT</field>
        </record>

        <!-- Tax mapping: VAT 15% → VAT Exempt -->
        <record id="sd_fiscal_domestic_non_vat_map_1" model="account.fiscal.position.tax">
            <field name="position_id" ref="sd_fiscal_domestic_non_vat"/>
            <field name="tax_src_id" ref="sd_tax_vat_sales_15"/>
            <field name="tax_dest_id" ref="sd_tax_vat_sales_exempt"/>
        </record>

        <!-- ========== EXPORT (ZERO-RATED) ========== -->

        <record id="sd_fiscal_export" model="account.fiscal.position">
            <field name="name">Export - Zero Rated</field>
            <field name="auto_apply" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="note">Export sales - Zero rated VAT</field>
        </record>

        <!-- Tax mapping: VAT 15% → VAT 0% -->
        <record id="sd_fiscal_export_map_1" model="account.fiscal.position.tax">
            <field name="position_id" ref="sd_fiscal_export"/>
            <field name="tax_src_id" ref="sd_tax_vat_sales_15"/>
            <field name="tax_dest_id" ref="sd_tax_vat_sales_0"/>
        </record>

        <!-- ========== IMPORT (FOREIGN SUPPLIER) ========== -->

        <record id="sd_fiscal_import" model="account.fiscal.position">
            <field name="name">Import - Foreign Supplier</field>
            <field name="auto_apply" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="note">Import purchases - Customs and Import VAT applicable</field>
        </record>

        <!-- Tax mapping: Regular VAT → Import VAT -->
        <record id="sd_fiscal_import_map_1" model="account.fiscal.position.tax">
            <field name="position_id" ref="sd_fiscal_import"/>
            <field name="tax_src_id" ref="sd_tax_vat_purchase_15"/>
            <field name="tax_dest_id" ref="sd_tax_import_vat_15"/>
        </record>

        <!-- ========== SERVICE PROVIDER (WITH TIN) ========== -->

        <record id="sd_fiscal_service_tin" model="account.fiscal.position">
            <field name="name">Service Provider - With TIN</field>
            <field name="auto_apply" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="note">Service provider with valid TIN - AIT 7.5%</field>
        </record>

        <!-- ========== SERVICE PROVIDER (NO TIN) ========== -->

        <record id="sd_fiscal_service_no_tin" model="account.fiscal.position">
            <field name="name">Service Provider - No TIN</field>
            <field name="auto_apply" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="note">Service provider without TIN - AIT 10%</field>
        </record>

        <!-- Tax mapping for No TIN -->
        <record id="sd_fiscal_service_no_tin_map_1" model="account.fiscal.position.tax">
            <field name="position_id" ref="sd_fiscal_service_no_tin"/>
            <field name="tax_src_id" ref="sd_tax_ait_services_7_5"/>
            <field name="tax_dest_id" ref="sd_tax_ait_services_10"/>
        </record>

    </data>
</odoo>
```

---

## 6. Tax Groups Configuration

### 6.1 Tax Groups Summary

| Group | Purpose | Taxes Included |
|-------|---------|----------------|
| VAT | Value Added Tax | VAT 15%, 0%, Exempt |
| AIT | Advance Income Tax | AIT 5%, 7.5%, 10% |
| Import Duties | Customs/Import | CD, RD, SD, Import VAT |

---

## 7. Implementation Guidelines

### 7.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_taxes/
   ├── __manifest__.py
   ├── __init__.py
   └── data/
       ├── tax_groups.xml
       ├── taxes_sales.xml
       ├── taxes_purchase.xml
       ├── taxes_ait.xml
       ├── taxes_import.xml
       └── fiscal_positions.xml
   ```

2. **Module Manifest**
   ```python
   {
       'name': 'Smart Distribution - Tax Configuration',
       'version': '19.0.1.0.0',
       'depends': ['account', 'sd_coa'],
       'data': [
           'data/tax_groups.xml',
           'data/taxes_sales.xml',
           'data/taxes_purchase.xml',
           'data/taxes_ait.xml',
           'data/taxes_import.xml',
           'data/fiscal_positions.xml',
       ],
   }
   ```

### 7.2 Verification Checklist

| Check | Expected |
|-------|----------|
| Tax Count | ~15 taxes |
| Tax Groups | 3 groups |
| Fiscal Positions | 6 positions |
| Account Mappings | All linked |

---

## 8. Appendices

### Appendix A: Tax Quick Reference

| Code | Name | Rate | Use |
|------|------|------|-----|
| VAT15S | VAT 15% Sales | 15% | Sale |
| VAT15P | VAT 15% Purchase | 15% | Purchase |
| AIT5G | AIT Goods TIN | 5% | Purchase |
| AIT75G | AIT Goods No TIN | 7.5% | Purchase |
| IVAT15 | Import VAT | 15% | Import |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| CFG-002 | Chart of Accounts |
| MOD-004 | VAT/AIT Compliance |
| CFG-004 | System Parameters |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-004: Tax Configuration (VAT/AIT Rates)*
