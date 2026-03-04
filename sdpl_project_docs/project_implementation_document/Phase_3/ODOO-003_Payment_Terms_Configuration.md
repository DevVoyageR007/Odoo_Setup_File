# ODOO-003: Payment Terms Configuration

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-003 |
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
2. [Payment Terms Overview](#2-payment-terms-overview)
3. [Payment Terms XML Configuration](#3-payment-terms-xml-configuration)
4. [Due Date Calculation Logic](#4-due-date-calculation-logic)
5. [Customer/Vendor Defaults](#5-customervendor-defaults)
6. [Implementation Guidelines](#6-implementation-guidelines)
7. [Appendices](#7-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete payment terms configuration for Smart Distribution's Odoo 19 ERP implementation. It establishes:

- Standard payment terms for customers and suppliers
- Due date calculation methods
- Split payment configurations
- Default payment term assignments by partner type

### 1.2 Payment Terms Overview

| Payment Term | Days | Use Case |
|--------------|------|----------|
| Immediate | 0 | Cash sales, COD |
| Net 15 | 15 | Quick turnover customers |
| Net 30 | 30 | Standard credit term |
| Net 45 | 45 | Distributors |
| Net 60 | 60 | Large accounts |
| 50% Advance + 50% Net 30 | 0/30 | New customers, LC |
| 30% Advance + 70% Net 45 | 0/45 | Import purchases |

### 1.3 Key Considerations

- **Bangladesh Market**: Credit periods typically 15-60 days
- **Credit Control**: Integration with credit limit management
- **Cash Flow**: Balance between sales growth and working capital
- **LC Terms**: Special terms for import transactions

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| CFG-002 | Bangladesh Chart of Accounts XML |
| MIG-001 | Master Data Import Templates |
| MOD-003 | Credit Limit Management Module |

---

## 2. Payment Terms Overview

### 2.1 Payment Terms Categories

| Category | Description | Typical Terms |
|----------|-------------|---------------|
| Immediate | Payment at time of sale | Cash, COD |
| Short-term | 1-15 days credit | Net 7, Net 15 |
| Standard | 16-30 days credit | Net 30 |
| Extended | 31-60 days credit | Net 45, Net 60 |
| Split | Multiple payment dates | Advance + Balance |
| LC-specific | Letter of Credit terms | Various |

### 2.2 Payment Terms by Customer Type

| Customer Type | Default Term | Alternative Terms |
|---------------|--------------|-------------------|
| Retailer | Net 15 | Cash, Net 7 |
| Distributor | Net 30 | Net 45 |
| Large Account | Net 45 | Net 60 |
| E-Commerce | Immediate | Net 7 |
| New Customer | 50% Advance | Net 15 |
| Export Customer | LC Terms | Advance |

### 2.3 Payment Terms by Vendor Type

| Vendor Type | Default Term | Alternative Terms |
|-------------|--------------|-------------------|
| Local Supplier | Net 30 | Net 15 |
| Foreign Supplier | LC Terms | Advance |
| Service Provider | Net 15 | Immediate |
| Utility | Immediate | - |

---

## 3. Payment Terms XML Configuration

### 3.1 Standard Payment Terms

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - PAYMENT TERMS            -->
        <!-- Document: ODOO-003                            -->
        <!-- Payment Terms Configuration                   -->
        <!-- ============================================== -->

        <!-- ========== IMMEDIATE PAYMENT ========== -->

        <record id="sd_payment_term_immediate" model="account.payment.term">
            <field name="name">Immediate Payment</field>
            <field name="note">Payment is due immediately upon invoice.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_immediate_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_immediate"/>
            <field name="value">balance</field>
            <field name="nb_days">0</field>
        </record>

        <!-- ========== CASH ON DELIVERY (COD) ========== -->

        <record id="sd_payment_term_cod" model="account.payment.term">
            <field name="name">Cash on Delivery (COD)</field>
            <field name="note">Payment due upon delivery of goods.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_cod_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_cod"/>
            <field name="value">balance</field>
            <field name="nb_days">0</field>
        </record>

        <!-- ========== NET 7 DAYS ========== -->

        <record id="sd_payment_term_net_7" model="account.payment.term">
            <field name="name">Net 7 Days</field>
            <field name="note">Payment is due within 7 days from invoice date.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_net_7_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_net_7"/>
            <field name="value">balance</field>
            <field name="nb_days">7</field>
        </record>

        <!-- ========== NET 15 DAYS ========== -->

        <record id="sd_payment_term_net_15" model="account.payment.term">
            <field name="name">Net 15 Days</field>
            <field name="note">Payment is due within 15 days from invoice date.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_net_15_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_net_15"/>
            <field name="value">balance</field>
            <field name="nb_days">15</field>
        </record>

        <!-- ========== NET 30 DAYS ========== -->

        <record id="sd_payment_term_net_30" model="account.payment.term">
            <field name="name">Net 30 Days</field>
            <field name="note">Payment is due within 30 days from invoice date.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_net_30_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_net_30"/>
            <field name="value">balance</field>
            <field name="nb_days">30</field>
        </record>

        <!-- ========== NET 45 DAYS ========== -->

        <record id="sd_payment_term_net_45" model="account.payment.term">
            <field name="name">Net 45 Days</field>
            <field name="note">Payment is due within 45 days from invoice date.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_net_45_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_net_45"/>
            <field name="value">balance</field>
            <field name="nb_days">45</field>
        </record>

        <!-- ========== NET 60 DAYS ========== -->

        <record id="sd_payment_term_net_60" model="account.payment.term">
            <field name="name">Net 60 Days</field>
            <field name="note">Payment is due within 60 days from invoice date.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_net_60_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_net_60"/>
            <field name="value">balance</field>
            <field name="nb_days">60</field>
        </record>

        <!-- ========== NET 90 DAYS ========== -->

        <record id="sd_payment_term_net_90" model="account.payment.term">
            <field name="name">Net 90 Days</field>
            <field name="note">Payment is due within 90 days from invoice date.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_net_90_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_net_90"/>
            <field name="value">balance</field>
            <field name="nb_days">90</field>
        </record>

    </data>
</odoo>
```

### 3.2 Split Payment Terms

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - SPLIT PAYMENT TERMS      -->
        <!-- Multiple Payment Dates                        -->
        <!-- ============================================== -->

        <!-- ========== 50% ADVANCE + 50% NET 30 ========== -->

        <record id="sd_payment_term_50_advance_50_30" model="account.payment.term">
            <field name="name">50% Advance + 50% in 30 Days</field>
            <field name="note">50% payment due immediately, remaining 50% due within 30 days.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_50_advance_50_30_line1" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_50_advance_50_30"/>
            <field name="value">percent</field>
            <field name="value_amount">50</field>
            <field name="nb_days">0</field>
        </record>

        <record id="sd_payment_term_50_advance_50_30_line2" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_50_advance_50_30"/>
            <field name="value">balance</field>
            <field name="nb_days">30</field>
        </record>

        <!-- ========== 30% ADVANCE + 70% NET 45 ========== -->

        <record id="sd_payment_term_30_advance_70_45" model="account.payment.term">
            <field name="name">30% Advance + 70% in 45 Days</field>
            <field name="note">30% payment due immediately, remaining 70% due within 45 days.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_30_advance_70_45_line1" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_30_advance_70_45"/>
            <field name="value">percent</field>
            <field name="value_amount">30</field>
            <field name="nb_days">0</field>
        </record>

        <record id="sd_payment_term_30_advance_70_45_line2" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_30_advance_70_45"/>
            <field name="value">balance</field>
            <field name="nb_days">45</field>
        </record>

        <!-- ========== 100% ADVANCE ========== -->

        <record id="sd_payment_term_100_advance" model="account.payment.term">
            <field name="name">100% Advance Payment</field>
            <field name="note">Full payment due before goods dispatch.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_100_advance_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_100_advance"/>
            <field name="value">balance</field>
            <field name="nb_days">0</field>
        </record>

        <!-- ========== 3 EQUAL INSTALLMENTS ========== -->

        <record id="sd_payment_term_3_installments" model="account.payment.term">
            <field name="name">3 Equal Monthly Installments</field>
            <field name="note">Payment in 3 equal installments at 0, 30, and 60 days.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_3_installments_line1" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_3_installments"/>
            <field name="value">percent</field>
            <field name="value_amount">33.33</field>
            <field name="nb_days">0</field>
        </record>

        <record id="sd_payment_term_3_installments_line2" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_3_installments"/>
            <field name="value">percent</field>
            <field name="value_amount">33.33</field>
            <field name="nb_days">30</field>
        </record>

        <record id="sd_payment_term_3_installments_line3" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_3_installments"/>
            <field name="value">balance</field>
            <field name="nb_days">60</field>
        </record>

    </data>
</odoo>
```

### 3.3 LC-Specific Payment Terms

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - LC PAYMENT TERMS         -->
        <!-- Letter of Credit Specific Terms               -->
        <!-- ============================================== -->

        <!-- ========== SIGHT LC ========== -->

        <record id="sd_payment_term_lc_sight" model="account.payment.term">
            <field name="name">LC at Sight</field>
            <field name="note">Payment upon presentation of documents (Sight LC).</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_lc_sight_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_lc_sight"/>
            <field name="value">balance</field>
            <field name="nb_days">0</field>
        </record>

        <!-- ========== USANCE LC 30 DAYS ========== -->

        <record id="sd_payment_term_lc_usance_30" model="account.payment.term">
            <field name="name">Usance LC - 30 Days</field>
            <field name="note">Payment due 30 days after document presentation (Usance LC).</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_lc_usance_30_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_lc_usance_30"/>
            <field name="value">balance</field>
            <field name="nb_days">30</field>
        </record>

        <!-- ========== USANCE LC 60 DAYS ========== -->

        <record id="sd_payment_term_lc_usance_60" model="account.payment.term">
            <field name="name">Usance LC - 60 Days</field>
            <field name="note">Payment due 60 days after document presentation (Usance LC).</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_lc_usance_60_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_lc_usance_60"/>
            <field name="value">balance</field>
            <field name="nb_days">60</field>
        </record>

        <!-- ========== USANCE LC 90 DAYS ========== -->

        <record id="sd_payment_term_lc_usance_90" model="account.payment.term">
            <field name="name">Usance LC - 90 Days</field>
            <field name="note">Payment due 90 days after document presentation (Usance LC).</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_lc_usance_90_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_lc_usance_90"/>
            <field name="value">balance</field>
            <field name="nb_days">90</field>
        </record>

        <!-- ========== USANCE LC 120 DAYS ========== -->

        <record id="sd_payment_term_lc_usance_120" model="account.payment.term">
            <field name="name">Usance LC - 120 Days</field>
            <field name="note">Payment due 120 days after document presentation (Usance LC).</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_lc_usance_120_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_lc_usance_120"/>
            <field name="value">balance</field>
            <field name="nb_days">120</field>
        </record>

        <!-- ========== DEFERRED LC 180 DAYS ========== -->

        <record id="sd_payment_term_lc_deferred_180" model="account.payment.term">
            <field name="name">Deferred LC - 180 Days</field>
            <field name="note">Payment due 180 days after B/L date (Deferred LC).</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_lc_deferred_180_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_lc_deferred_180"/>
            <field name="value">balance</field>
            <field name="nb_days">180</field>
        </record>

    </data>
</odoo>
```

### 3.4 End of Month Terms

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - END OF MONTH TERMS       -->
        <!-- Due at End of Month                           -->
        <!-- ============================================== -->

        <!-- ========== END OF MONTH ========== -->

        <record id="sd_payment_term_eom" model="account.payment.term">
            <field name="name">End of Month</field>
            <field name="note">Payment due at the end of the invoice month.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_eom_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_eom"/>
            <field name="value">balance</field>
            <field name="nb_days">0</field>
            <field name="end_month" eval="True"/>
        </record>

        <!-- ========== END OF FOLLOWING MONTH ========== -->

        <record id="sd_payment_term_eofm" model="account.payment.term">
            <field name="name">End of Following Month</field>
            <field name="note">Payment due at the end of the month following invoice.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_eofm_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_eofm"/>
            <field name="value">balance</field>
            <field name="nb_days">0</field>
            <field name="end_month" eval="True"/>
            <field name="months" eval="1"/>
        </record>

        <!-- ========== 15TH OF FOLLOWING MONTH ========== -->

        <record id="sd_payment_term_15th_next" model="account.payment.term">
            <field name="name">15th of Following Month</field>
            <field name="note">Payment due on the 15th of the month following invoice.</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_payment_term_15th_next_line" model="account.payment.term.line">
            <field name="payment_id" ref="sd_payment_term_15th_next"/>
            <field name="value">balance</field>
            <field name="nb_days">15</field>
            <field name="delay_type">days_after_end_of_next_month</field>
        </record>

    </data>
</odoo>
```

---

## 4. Due Date Calculation Logic

### 4.1 Calculation Methods

| Method | Description | Example |
|--------|-------------|---------|
| Fixed Days | Add N days to invoice date | Invoice 01/15, Net 30 → Due 02/14 |
| End of Month | Due at month end | Invoice 01/15 → Due 01/31 |
| Day of Month | Due on specific day | Invoice 01/15, 15th Next → Due 02/15 |
| Following Month | Due at end of next month | Invoice 01/15 → Due 02/28 |

### 4.2 Calculation Examples

**Example 1: Net 30 Days**
```
Invoice Date: January 15, 2025
Payment Term: Net 30 Days
Calculation: Jan 15 + 30 days = February 14, 2025
Due Date: February 14, 2025
```

**Example 2: 50% Advance + 50% Net 30**
```
Invoice Date: January 15, 2025
Invoice Amount: BDT 100,000
Payment Term: 50% Advance + 50% Net 30

Payment Schedule:
1. BDT 50,000 due on January 15, 2025 (Advance)
2. BDT 50,000 due on February 14, 2025 (Balance)
```

**Example 3: End of Following Month**
```
Invoice Date: January 15, 2025
Payment Term: End of Following Month
Calculation: End of February 2025
Due Date: February 28, 2025
```

### 4.3 Split Payment Calculation

```
Invoice Total: BDT 300,000
Payment Term: 3 Equal Monthly Installments

Installment 1: BDT 99,990 (33.33%) - Due Day 0
Installment 2: BDT 99,990 (33.33%) - Due Day 30
Installment 3: BDT 100,020 (Balance) - Due Day 60
```

---

## 5. Customer/Vendor Defaults

### 5.1 Customer Payment Term Defaults

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - PARTNER DEFAULT TERMS    -->
        <!-- Default Payment Terms by Customer Type        -->
        <!-- ============================================== -->

        <!-- Note: These are set via partner category or individual partner -->
        <!-- This documents the recommended defaults -->

        <!--
        Customer Type Defaults:

        1. Retailer
           - Default: Net 15 Days
           - Credit Limit: BDT 100,000

        2. Distributor
           - Default: Net 30 Days
           - Credit Limit: BDT 500,000

        3. Large Account
           - Default: Net 45 Days
           - Credit Limit: BDT 1,000,000+

        4. E-Commerce
           - Default: Immediate Payment
           - Credit Limit: N/A (Prepaid)

        5. New Customer
           - Default: 50% Advance + 50% Net 30
           - Credit Limit: BDT 50,000

        6. Export Customer
           - Default: LC at Sight
           - Credit Limit: Per LC Value
        -->

    </data>
</odoo>
```

### 5.2 Vendor Payment Term Defaults

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- VENDOR DEFAULT PAYMENT TERMS                  -->
        <!-- ============================================== -->

        <!--
        Vendor Type Defaults:

        1. Local Supplier
           - Default: Net 30 Days

        2. Foreign Supplier
           - Default: Usance LC - 90 Days

        3. Service Provider
           - Default: Net 15 Days

        4. Utility Provider
           - Default: Immediate Payment

        5. Freight/Logistics
           - Default: Net 15 Days

        6. C&F Agent
           - Default: Immediate Payment
        -->

    </data>
</odoo>
```

### 5.3 Partner Category Configuration

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- PARTNER CATEGORIES WITH DEFAULT TERMS         -->
        <!-- ============================================== -->

        <!-- Customer Categories -->
        <record id="sd_partner_category_retailer" model="res.partner.category">
            <field name="name">Retailer</field>
            <field name="color">1</field>
        </record>

        <record id="sd_partner_category_distributor" model="res.partner.category">
            <field name="name">Distributor</field>
            <field name="color">2</field>
        </record>

        <record id="sd_partner_category_large_account" model="res.partner.category">
            <field name="name">Large Account</field>
            <field name="color">3</field>
        </record>

        <record id="sd_partner_category_ecommerce" model="res.partner.category">
            <field name="name">E-Commerce</field>
            <field name="color">4</field>
        </record>

        <!-- Vendor Categories -->
        <record id="sd_partner_category_local_supplier" model="res.partner.category">
            <field name="name">Local Supplier</field>
            <field name="color">5</field>
        </record>

        <record id="sd_partner_category_foreign_supplier" model="res.partner.category">
            <field name="name">Foreign Supplier</field>
            <field name="color">6</field>
        </record>

        <record id="sd_partner_category_service_provider" model="res.partner.category">
            <field name="name">Service Provider</field>
            <field name="color">7</field>
        </record>

    </data>
</odoo>
```

---

## 6. Implementation Guidelines

### 6.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_payment_terms/
   ├── __manifest__.py
   ├── __init__.py
   └── data/
       ├── payment_terms_standard.xml
       ├── payment_terms_split.xml
       ├── payment_terms_lc.xml
       ├── payment_terms_eom.xml
       └── partner_categories.xml
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Payment Terms',
       'version': '19.0.1.0.0',
       'category': 'Accounting/Accounting',
       'summary': 'Payment Terms Configuration for Smart Distribution',
       'depends': ['account', 'base'],
       'data': [
           'data/payment_terms_standard.xml',
           'data/payment_terms_split.xml',
           'data/payment_terms_lc.xml',
           'data/payment_terms_eom.xml',
           'data/partner_categories.xml',
       ],
       'installable': True,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_payment_terms -d smart_distribution
   ```

### 6.2 Verification Checklist

| Check | Expected Result |
|-------|-----------------|
| Payment Terms Count | ~15 terms |
| Split Terms | Calculate correctly |
| Due Date Accuracy | Verify calculations |
| Partner Categories | 7 categories |

### 6.3 Testing Scenarios

| Scenario | Payment Term | Expected Due Date |
|----------|--------------|-------------------|
| Standard Credit | Net 30 | Invoice + 30 days |
| New Customer | 50% Advance | 2 due dates |
| LC Import | Usance 90 | Doc date + 90 days |
| Month End | EOM | Last day of month |

---

## 7. Appendices

### Appendix A: Payment Term Quick Reference

| XML ID | Name | Days |
|--------|------|------|
| sd_payment_term_immediate | Immediate | 0 |
| sd_payment_term_cod | COD | 0 |
| sd_payment_term_net_7 | Net 7 | 7 |
| sd_payment_term_net_15 | Net 15 | 15 |
| sd_payment_term_net_30 | Net 30 | 30 |
| sd_payment_term_net_45 | Net 45 | 45 |
| sd_payment_term_net_60 | Net 60 | 60 |
| sd_payment_term_net_90 | Net 90 | 90 |
| sd_payment_term_50_advance_50_30 | 50/50 Split | 0/30 |
| sd_payment_term_30_advance_70_45 | 30/70 Split | 0/45 |
| sd_payment_term_lc_sight | LC Sight | 0 |
| sd_payment_term_lc_usance_90 | Usance 90 | 90 |
| sd_payment_term_eom | End of Month | EOM |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| CFG-002 | Chart of Accounts |
| MIG-001 | Master Data Import |
| MOD-003 | Credit Limit Management |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-003: Payment Terms Configuration*
