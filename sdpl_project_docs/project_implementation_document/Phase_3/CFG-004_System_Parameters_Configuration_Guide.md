# CFG-004: System Parameters Configuration Guide

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | CFG-004 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Author** | Smart Distribution ERP Implementation Team |
| **Created Date** | 2025-02-05 |
| **Last Updated** | 2025-02-05 |
| **Classification** | Internal Use |
| **Priority** | Medium (Required Before Go-Live) |

> **v2.0 Update (March 01, 2026):** This document contains `ir.config_parameter` keys with `sd.credit.limit.*` and `sd.credit.approval.*` prefixes.
> These parameter keys are **retained for backward compatibility** during data migration from legacy systems.
> In v2.0, credit control functionality is provided by OCA `account_credit_control` + `partner_credit_limit` modules,
> and approval workflows use OCA `base_tier_validation`. New installations should configure these modules directly
> rather than relying on these legacy parameters.
> See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for module details.

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Bangladesh-Specific Parameters](#2-bangladesh-specific-parameters)
3. [LC Module Parameters](#3-lc-module-parameters)
4. [Credit Control Parameters](#4-credit-control-parameters)
5. [Inventory Parameters](#5-inventory-parameters)
6. [Email/Notification Parameters](#6-emailnotification-parameters)
7. [Security Parameters](#7-security-parameters)
8. [Performance Parameters](#8-performance-parameters)
9. [Implementation Guidelines](#9-implementation-guidelines)
10. [Appendices](#10-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete system parameter configuration for Smart Distribution's Odoo 19 ERP. System parameters (ir.config_parameter) control various business rules, thresholds, and system behaviors.

### 1.2 Parameter Categories

| Category | Purpose | Count |
|----------|---------|-------|
| Bangladesh-Specific | VAT/AIT, TIN/BIN, Fiscal | 15 |
| LC Module | Letter of Credit settings | 12 |
| Credit Control | Credit limits, aging | 10 |
| Inventory | FEFO, reorder, expiry | 12 |
| Email/Notification | Alerts, reminders | 10 |
| Security | Sessions, passwords | 8 |
| Performance | Caching, timeouts | 8 |
| **Total** | - | **~75** |

### 1.3 References

| Document ID | Document Name |
|-------------|---------------|
| CFG-001 | Odoo Configuration Templates |
| MOD-004 | Bangladesh VAT/AIT Compliance |
| FND-002 | Security Architecture Guide |

---

## 2. Bangladesh-Specific Parameters

### 2.1 Company Registration Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - SYSTEM PARAMETERS        -->
        <!-- Document: CFG-004                             -->
        <!-- Bangladesh-Specific Configuration             -->
        <!-- ============================================== -->

        <!-- ========== COMPANY REGISTRATION ========== -->

        <!-- Company TIN (Tax Identification Number) -->
        <record id="sd_param_company_tin" model="ir.config_parameter">
            <field name="key">sd.company.tin</field>
            <field name="value">123456789012</field>
        </record>

        <!-- Company BIN (Business Identification Number) -->
        <record id="sd_param_company_bin" model="ir.config_parameter">
            <field name="key">sd.company.bin</field>
            <field name="value">001234567-0101</field>
        </record>

        <!-- NBR Circle/Zone -->
        <record id="sd_param_nbr_circle" model="ir.config_parameter">
            <field name="key">sd.nbr.circle</field>
            <field name="value">Dhaka-1</field>
        </record>

        <!-- VAT Registration Date -->
        <record id="sd_param_vat_reg_date" model="ir.config_parameter">
            <field name="key">sd.vat.registration.date</field>
            <field name="value">2020-01-01</field>
        </record>

        <!-- Trade License Number -->
        <record id="sd_param_trade_license" model="ir.config_parameter">
            <field name="key">sd.trade.license</field>
            <field name="value">TRAD-2020-123456</field>
        </record>

    </data>
</odoo>
```

### 2.2 VAT/AIT Rate Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- VAT/AIT RATE PARAMETERS                       -->
        <!-- ============================================== -->

        <!-- Standard VAT Rate -->
        <record id="sd_param_vat_rate_standard" model="ir.config_parameter">
            <field name="key">sd.vat.rate.standard</field>
            <field name="value">15.0</field>
        </record>

        <!-- AIT Rate - Goods with TIN -->
        <record id="sd_param_ait_goods_tin" model="ir.config_parameter">
            <field name="key">sd.ait.rate.goods.tin</field>
            <field name="value">5.0</field>
        </record>

        <!-- AIT Rate - Goods without TIN -->
        <record id="sd_param_ait_goods_no_tin" model="ir.config_parameter">
            <field name="key">sd.ait.rate.goods.no_tin</field>
            <field name="value">7.5</field>
        </record>

        <!-- AIT Rate - Services with TIN -->
        <record id="sd_param_ait_services_tin" model="ir.config_parameter">
            <field name="key">sd.ait.rate.services.tin</field>
            <field name="value">7.5</field>
        </record>

        <!-- AIT Rate - Services without TIN -->
        <record id="sd_param_ait_services_no_tin" model="ir.config_parameter">
            <field name="key">sd.ait.rate.services.no_tin</field>
            <field name="value">10.0</field>
        </record>

        <!-- VAT Filing Frequency -->
        <record id="sd_param_vat_filing_freq" model="ir.config_parameter">
            <field name="key">sd.vat.filing.frequency</field>
            <field name="value">monthly</field>
        </record>

        <!-- VAT Filing Due Day -->
        <record id="sd_param_vat_due_day" model="ir.config_parameter">
            <field name="key">sd.vat.filing.due.day</field>
            <field name="value">15</field>
        </record>

    </data>
</odoo>
```

### 2.3 Fiscal Year Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- FISCAL YEAR PARAMETERS                        -->
        <!-- Bangladesh: July 1 - June 30                  -->
        <!-- ============================================== -->

        <!-- Fiscal Year Start Month -->
        <record id="sd_param_fy_start_month" model="ir.config_parameter">
            <field name="key">sd.fiscal.year.start.month</field>
            <field name="value">7</field>
        </record>

        <!-- Fiscal Year Start Day -->
        <record id="sd_param_fy_start_day" model="ir.config_parameter">
            <field name="key">sd.fiscal.year.start.day</field>
            <field name="value">1</field>
        </record>

        <!-- Current Fiscal Year -->
        <record id="sd_param_current_fy" model="ir.config_parameter">
            <field name="key">sd.fiscal.year.current</field>
            <field name="value">2024-25</field>
        </record>

    </data>
</odoo>
```

---

## 3. LC Module Parameters

### 3.1 LC Processing Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- LC MODULE PARAMETERS                          -->
        <!-- ============================================== -->

        <!-- ========== APPROVAL THRESHOLDS ========== -->

        <!-- LC Amount Threshold - Level 1 (LC Admin) -->
        <record id="sd_param_lc_threshold_l1" model="ir.config_parameter">
            <field name="key">sd.lc.approval.threshold.level1</field>
            <field name="value">50000</field>
        </record>

        <!-- LC Amount Threshold - Level 2 (Finance Director) -->
        <record id="sd_param_lc_threshold_l2" model="ir.config_parameter">
            <field name="key">sd.lc.approval.threshold.level2</field>
            <field name="value">100000</field>
        </record>

        <!-- LC Currency (USD for threshold) -->
        <record id="sd_param_lc_threshold_currency" model="ir.config_parameter">
            <field name="key">sd.lc.approval.threshold.currency</field>
            <field name="value">USD</field>
        </record>

        <!-- ========== LC MARGIN SETTINGS ========== -->

        <!-- Default LC Margin Percentage -->
        <record id="sd_param_lc_margin_default" model="ir.config_parameter">
            <field name="key">sd.lc.margin.default.percent</field>
            <field name="value">10</field>
        </record>

        <!-- Minimum LC Margin -->
        <record id="sd_param_lc_margin_min" model="ir.config_parameter">
            <field name="key">sd.lc.margin.minimum.percent</field>
            <field name="value">5</field>
        </record>

        <!-- Maximum LC Margin -->
        <record id="sd_param_lc_margin_max" model="ir.config_parameter">
            <field name="key">sd.lc.margin.maximum.percent</field>
            <field name="value">30</field>
        </record>

        <!-- ========== LC VALIDITY SETTINGS ========== -->

        <!-- Default LC Validity (days) -->
        <record id="sd_param_lc_validity_default" model="ir.config_parameter">
            <field name="key">sd.lc.validity.default.days</field>
            <field name="value">90</field>
        </record>

        <!-- LC Expiry Alert (days before) -->
        <record id="sd_param_lc_expiry_alert" model="ir.config_parameter">
            <field name="key">sd.lc.expiry.alert.days</field>
            <field name="value">14</field>
        </record>

        <!-- ========== USANCE SETTINGS ========== -->

        <!-- Default Usance Period (days) -->
        <record id="sd_param_lc_usance_default" model="ir.config_parameter">
            <field name="key">sd.lc.usance.default.days</field>
            <field name="value">90</field>
        </record>

        <!-- Maximum Usance Period (days) -->
        <record id="sd_param_lc_usance_max" model="ir.config_parameter">
            <field name="key">sd.lc.usance.maximum.days</field>
            <field name="value">180</field>
        </record>

        <!-- ========== DOCUMENT SETTINGS ========== -->

        <!-- Required Document Days After Shipment -->
        <record id="sd_param_lc_doc_days" model="ir.config_parameter">
            <field name="key">sd.lc.document.submission.days</field>
            <field name="value">21</field>
        </record>

    </data>
</odoo>
```

---

## 4. Credit Control Parameters

### 4.1 Credit Limit Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- CREDIT CONTROL PARAMETERS                     -->
        <!-- ============================================== -->

        <!-- ========== CREDIT LIMITS ========== -->

        <!-- Default Credit Limit - New Customer (BDT) -->
        <record id="sd_param_credit_default_new" model="ir.config_parameter">
            <field name="key">sd.credit.limit.default.new</field>
            <field name="value">50000</field>
        </record>

        <!-- Minimum Credit Limit (BDT) -->
        <record id="sd_param_credit_min" model="ir.config_parameter">
            <field name="key">sd.credit.limit.minimum</field>
            <field name="value">10000</field>
        </record>

        <!-- Maximum Credit Limit - Single Approval (BDT) -->
        <record id="sd_param_credit_single_approval" model="ir.config_parameter">
            <field name="key">sd.credit.limit.single.approval</field>
            <field name="value">500000</field>
        </record>

        <!-- ========== CREDIT APPROVAL THRESHOLDS ========== -->

        <!-- Credit Officer Max Approval (BDT) -->
        <record id="sd_param_credit_officer_max" model="ir.config_parameter">
            <field name="key">sd.credit.approval.officer.max</field>
            <field name="value">100000</field>
        </record>

        <!-- Credit Manager Max Approval (BDT) -->
        <record id="sd_param_credit_manager_max" model="ir.config_parameter">
            <field name="key">sd.credit.approval.manager.max</field>
            <field name="value">500000</field>
        </record>

        <!-- ========== CREDIT HOLD SETTINGS ========== -->

        <!-- Credit Hold Warning Threshold (%) -->
        <record id="sd_param_credit_warning_pct" model="ir.config_parameter">
            <field name="key">sd.credit.hold.warning.percent</field>
            <field name="value">80</field>
        </record>

        <!-- Credit Hold Block Threshold (%) -->
        <record id="sd_param_credit_block_pct" model="ir.config_parameter">
            <field name="key">sd.credit.hold.block.percent</field>
            <field name="value">100</field>
        </record>

        <!-- ========== AGING SETTINGS ========== -->

        <!-- Overdue Alert Days -->
        <record id="sd_param_overdue_alert_days" model="ir.config_parameter">
            <field name="key">sd.credit.overdue.alert.days</field>
            <field name="value">7</field>
        </record>

        <!-- Auto Credit Block Days Overdue -->
        <record id="sd_param_auto_block_days" model="ir.config_parameter">
            <field name="key">sd.credit.auto.block.days</field>
            <field name="value">30</field>
        </record>

        <!-- Grace Period Days -->
        <record id="sd_param_grace_period" model="ir.config_parameter">
            <field name="key">sd.credit.grace.period.days</field>
            <field name="value">3</field>
        </record>

    </data>
</odoo>
```

---

## 5. Inventory Parameters

### 5.1 Stock Management Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- INVENTORY PARAMETERS                          -->
        <!-- ============================================== -->

        <!-- ========== FEFO SETTINGS ========== -->

        <!-- Enable FEFO (First Expiry First Out) -->
        <record id="sd_param_fefo_enabled" model="ir.config_parameter">
            <field name="key">sd.inventory.fefo.enabled</field>
            <field name="value">True</field>
        </record>

        <!-- Near Expiry Alert Days -->
        <record id="sd_param_expiry_alert_days" model="ir.config_parameter">
            <field name="key">sd.inventory.expiry.alert.days</field>
            <field name="value">30</field>
        </record>

        <!-- Expiry Block Days (No Sale) -->
        <record id="sd_param_expiry_block_days" model="ir.config_parameter">
            <field name="key">sd.inventory.expiry.block.days</field>
            <field name="value">15</field>
        </record>

        <!-- ========== REORDER SETTINGS ========== -->

        <!-- Default Safety Stock Days -->
        <record id="sd_param_safety_stock_days" model="ir.config_parameter">
            <field name="key">sd.inventory.safety.stock.days</field>
            <field name="value">14</field>
        </record>

        <!-- Reorder Point Calculation Method -->
        <record id="sd_param_reorder_method" model="ir.config_parameter">
            <field name="key">sd.inventory.reorder.method</field>
            <field name="value">average_demand</field>
        </record>

        <!-- Lead Time Buffer Days -->
        <record id="sd_param_lead_time_buffer" model="ir.config_parameter">
            <field name="key">sd.inventory.lead.time.buffer.days</field>
            <field name="value">7</field>
        </record>

        <!-- ========== LOW STOCK ALERTS ========== -->

        <!-- Low Stock Alert Threshold (%) -->
        <record id="sd_param_low_stock_pct" model="ir.config_parameter">
            <field name="key">sd.inventory.low.stock.percent</field>
            <field name="value">20</field>
        </record>

        <!-- Critical Stock Alert Threshold (%) -->
        <record id="sd_param_critical_stock_pct" model="ir.config_parameter">
            <field name="key">sd.inventory.critical.stock.percent</field>
            <field name="value">10</field>
        </record>

        <!-- ========== VALUATION SETTINGS ========== -->

        <!-- Default Costing Method -->
        <record id="sd_param_costing_method" model="ir.config_parameter">
            <field name="key">sd.inventory.costing.method</field>
            <field name="value">average</field>
        </record>

        <!-- Inventory Valuation Mode -->
        <record id="sd_param_valuation_mode" model="ir.config_parameter">
            <field name="key">sd.inventory.valuation.mode</field>
            <field name="value">real_time</field>
        </record>

        <!-- ========== BATCH/LOT SETTINGS ========== -->

        <!-- Require Lot Tracking for FMCG -->
        <record id="sd_param_lot_tracking" model="ir.config_parameter">
            <field name="key">sd.inventory.lot.tracking.required</field>
            <field name="value">True</field>
        </record>

        <!-- Auto Generate Lot Numbers -->
        <record id="sd_param_auto_lot" model="ir.config_parameter">
            <field name="key">sd.inventory.lot.auto.generate</field>
            <field name="value">True</field>
        </record>

    </data>
</odoo>
```

---

## 6. Email/Notification Parameters

### 6.1 Alert Configuration Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- EMAIL/NOTIFICATION PARAMETERS                 -->
        <!-- ============================================== -->

        <!-- ========== GENERAL EMAIL SETTINGS ========== -->

        <!-- Email From Address -->
        <record id="sd_param_email_from" model="ir.config_parameter">
            <field name="key">sd.email.from.address</field>
            <field name="value">noreply@smartdistribution.com.bd</field>
        </record>

        <!-- Email Reply-To Address -->
        <record id="sd_param_email_reply_to" model="ir.config_parameter">
            <field name="key">sd.email.reply.to</field>
            <field name="value">support@smartdistribution.com.bd</field>
        </record>

        <!-- ========== ALERT RECIPIENTS ========== -->

        <!-- Finance Alert Email -->
        <record id="sd_param_alert_finance" model="ir.config_parameter">
            <field name="key">sd.alert.email.finance</field>
            <field name="value">finance@smartdistribution.com.bd</field>
        </record>

        <!-- Inventory Alert Email -->
        <record id="sd_param_alert_inventory" model="ir.config_parameter">
            <field name="key">sd.alert.email.inventory</field>
            <field name="value">warehouse@smartdistribution.com.bd</field>
        </record>

        <!-- Credit Alert Email -->
        <record id="sd_param_alert_credit" model="ir.config_parameter">
            <field name="key">sd.alert.email.credit</field>
            <field name="value">credit@smartdistribution.com.bd</field>
        </record>

        <!-- ========== NOTIFICATION TIMING ========== -->

        <!-- Daily Digest Send Time (24h format) -->
        <record id="sd_param_digest_time" model="ir.config_parameter">
            <field name="key">sd.notification.digest.time</field>
            <field name="value">08:00</field>
        </record>

        <!-- Weekly Report Day (0=Monday) -->
        <record id="sd_param_weekly_report_day" model="ir.config_parameter">
            <field name="key">sd.notification.weekly.day</field>
            <field name="value">0</field>
        </record>

        <!-- ========== REMINDER SETTINGS ========== -->

        <!-- Payment Reminder - First (days before due) -->
        <record id="sd_param_reminder_first" model="ir.config_parameter">
            <field name="key">sd.reminder.payment.first.days</field>
            <field name="value">7</field>
        </record>

        <!-- Payment Reminder - Second (days after due) -->
        <record id="sd_param_reminder_second" model="ir.config_parameter">
            <field name="key">sd.reminder.payment.second.days</field>
            <field name="value">7</field>
        </record>

        <!-- Payment Reminder - Final (days after due) -->
        <record id="sd_param_reminder_final" model="ir.config_parameter">
            <field name="key">sd.reminder.payment.final.days</field>
            <field name="value">14</field>
        </record>

    </data>
</odoo>
```

---

## 7. Security Parameters

### 7.1 Session and Password Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SECURITY PARAMETERS                           -->
        <!-- ============================================== -->

        <!-- ========== SESSION SETTINGS ========== -->

        <!-- Session Timeout (minutes) -->
        <record id="sd_param_session_timeout" model="ir.config_parameter">
            <field name="key">sd.security.session.timeout</field>
            <field name="value">60</field>
        </record>

        <!-- Max Concurrent Sessions Per User -->
        <record id="sd_param_max_sessions" model="ir.config_parameter">
            <field name="key">sd.security.session.max.concurrent</field>
            <field name="value">3</field>
        </record>

        <!-- ========== PASSWORD POLICY ========== -->

        <!-- Minimum Password Length -->
        <record id="sd_param_pwd_min_length" model="ir.config_parameter">
            <field name="key">sd.security.password.min.length</field>
            <field name="value">12</field>
        </record>

        <!-- Require Uppercase -->
        <record id="sd_param_pwd_uppercase" model="ir.config_parameter">
            <field name="key">sd.security.password.require.uppercase</field>
            <field name="value">True</field>
        </record>

        <!-- Require Number -->
        <record id="sd_param_pwd_number" model="ir.config_parameter">
            <field name="key">sd.security.password.require.number</field>
            <field name="value">True</field>
        </record>

        <!-- Require Special Character -->
        <record id="sd_param_pwd_special" model="ir.config_parameter">
            <field name="key">sd.security.password.require.special</field>
            <field name="value">True</field>
        </record>

        <!-- Password Expiry (days) -->
        <record id="sd_param_pwd_expiry" model="ir.config_parameter">
            <field name="key">sd.security.password.expiry.days</field>
            <field name="value">90</field>
        </record>

        <!-- Password History (prevent reuse) -->
        <record id="sd_param_pwd_history" model="ir.config_parameter">
            <field name="key">sd.security.password.history.count</field>
            <field name="value">5</field>
        </record>

        <!-- ========== FAILED LOGIN SETTINGS ========== -->

        <!-- Max Failed Login Attempts -->
        <record id="sd_param_max_failed_login" model="ir.config_parameter">
            <field name="key">sd.security.login.max.attempts</field>
            <field name="value">5</field>
        </record>

        <!-- Account Lockout Duration (minutes) -->
        <record id="sd_param_lockout_duration" model="ir.config_parameter">
            <field name="key">sd.security.lockout.duration</field>
            <field name="value">30</field>
        </record>

    </data>
</odoo>
```

---

## 8. Performance Parameters

### 8.1 System Performance Parameters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- PERFORMANCE PARAMETERS                        -->
        <!-- ============================================== -->

        <!-- ========== CACHING SETTINGS ========== -->

        <!-- Enable Query Caching -->
        <record id="sd_param_cache_enabled" model="ir.config_parameter">
            <field name="key">sd.performance.cache.enabled</field>
            <field name="value">True</field>
        </record>

        <!-- Cache TTL (seconds) -->
        <record id="sd_param_cache_ttl" model="ir.config_parameter">
            <field name="key">sd.performance.cache.ttl</field>
            <field name="value">3600</field>
        </record>

        <!-- ========== BATCH PROCESSING ========== -->

        <!-- Batch Size for Imports -->
        <record id="sd_param_batch_import" model="ir.config_parameter">
            <field name="key">sd.performance.batch.import.size</field>
            <field name="value">1000</field>
        </record>

        <!-- Batch Size for Exports -->
        <record id="sd_param_batch_export" model="ir.config_parameter">
            <field name="key">sd.performance.batch.export.size</field>
            <field name="value">5000</field>
        </record>

        <!-- ========== REPORT SETTINGS ========== -->

        <!-- Report Timeout (seconds) -->
        <record id="sd_param_report_timeout" model="ir.config_parameter">
            <field name="key">sd.performance.report.timeout</field>
            <field name="value">120</field>
        </record>

        <!-- Max Report Records -->
        <record id="sd_param_report_max_records" model="ir.config_parameter">
            <field name="key">sd.performance.report.max.records</field>
            <field name="value">50000</field>
        </record>

        <!-- ========== SCHEDULER SETTINGS ========== -->

        <!-- Cron Job Timeout (minutes) -->
        <record id="sd_param_cron_timeout" model="ir.config_parameter">
            <field name="key">sd.performance.cron.timeout</field>
            <field name="value">30</field>
        </record>

        <!-- Concurrent Cron Workers -->
        <record id="sd_param_cron_workers" model="ir.config_parameter">
            <field name="key">sd.performance.cron.workers</field>
            <field name="value">2</field>
        </record>

    </data>
</odoo>
```

---

## 9. Implementation Guidelines

### 9.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_parameters/
   ├── __manifest__.py
   ├── __init__.py
   └── data/
       ├── params_bangladesh.xml
       ├── params_lc.xml
       ├── params_credit.xml
       ├── params_inventory.xml
       ├── params_notification.xml
       ├── params_security.xml
       └── params_performance.xml
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - System Parameters',
       'version': '19.0.1.0.0',
       'category': 'Technical',
       'summary': 'System Parameter Configuration',
       'depends': ['base'],
       'data': [
           'data/params_bangladesh.xml',
           'data/params_lc.xml',
           'data/params_credit.xml',
           'data/params_inventory.xml',
           'data/params_notification.xml',
           'data/params_security.xml',
           'data/params_performance.xml',
       ],
       'installable': True,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_parameters -d smart_distribution
   ```

### 9.2 Accessing Parameters in Code

```python
# Get parameter value
def get_param(self, key, default=None):
    ICP = self.env['ir.config_parameter'].sudo()
    return ICP.get_param(key, default)

# Example usage
vat_rate = float(self.get_param('sd.vat.rate.standard', '15.0'))
credit_limit = float(self.get_param('sd.credit.limit.default.new', '50000'))
```

### 9.3 Verification Checklist

| Check | Expected Result |
|-------|-----------------|
| Parameter Count | ~75 parameters |
| Key Format | sd.category.name |
| Values | All populated |

---

## 10. Appendices

### Appendix A: Parameter Quick Reference

| Key | Default Value | Description |
|-----|---------------|-------------|
| sd.vat.rate.standard | 15.0 | Standard VAT rate |
| sd.credit.limit.default.new | 50000 | New customer credit |
| sd.inventory.fefo.enabled | True | FEFO enabled |
| sd.security.session.timeout | 60 | Session timeout min |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| CFG-001 | Odoo Configuration |
| MOD-004 | VAT/AIT Compliance |
| FND-002 | Security Architecture |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - CFG-004: System Parameters Configuration Guide*
