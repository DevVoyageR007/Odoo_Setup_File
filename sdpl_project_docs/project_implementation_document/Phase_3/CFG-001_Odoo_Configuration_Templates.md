# ODOO CONFIGURATION TEMPLATES
## Smart Distribution ERP Implementation
### CFG-001 | Phase 3: Configuration & Initial Data

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | CFG-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 05, 2026 |
| Priority | Medium |
| Classification | Internal Use |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Odoo Configuration File (odoo.conf)](#2-odoo-configuration-file-odooconf)
3. [Company Configuration](#3-company-configuration)
4. [Localization Settings](#4-localization-settings)
5. [General Settings](#5-general-settings)
6. [Module-Specific Configuration](#6-module-specific-configuration)
7. [Email Server Configuration](#7-email-server-configuration)
8. [Scheduled Actions Configuration](#8-scheduled-actions-configuration)
9. [Implementation Guidelines](#9-implementation-guidelines)
10. [Appendices](#10-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Document Purpose

This document provides comprehensive configuration templates for the Smart Distribution ERP system built on Odoo 19 Community Edition. It includes server configuration, company setup, localization settings, and module-specific configurations required for the Bangladesh FMCG import and distribution business.

### 1.2 Configuration Scope

| Configuration Area | Purpose | Priority |
|-------------------|---------|----------|
| Server Configuration | odoo.conf performance tuning | Critical |
| Company Settings | Organization identity and branding | Critical |
| Localization | Bangladesh-specific settings | Critical |
| Module Settings | Sales, Purchase, Inventory, Accounting | High |
| Email Configuration | SMTP server for notifications | High |
| Scheduled Actions | Automated tasks and alerts | Medium |

### 1.3 Technology Stack

| Component | Version | Configuration File |
|-----------|---------|-------------------|
| Odoo | 19.0 Community Edition | odoo.conf |
| PostgreSQL | 15+ | postgresql.conf |
| Python | 3.11+ | - |
| Nginx | Latest | nginx.conf |
| Ubuntu | 22.04 LTS | - |

---

## 2. ODOO CONFIGURATION FILE (odoo.conf)

### 2.1 Complete odoo.conf Template

```ini
;==============================================================================
; SMART DISTRIBUTION ERP - ODOO 19 CONFIGURATION
; Environment: Production
; Last Updated: February 2026
;==============================================================================

[options]

;------------------------------------------------------------------------------
; DATABASE CONFIGURATION
;------------------------------------------------------------------------------
; PostgreSQL connection settings
db_host = localhost
db_port = 5432
db_user = odoo19_sd
db_password = ${DB_PASSWORD}
db_name = smart_distribution_prod
db_maxconn = 64
db_template = template0
db_sslmode = prefer

; Database management
list_db = False
admin_passwd = ${ADMIN_MASTER_PASSWORD}

;------------------------------------------------------------------------------
; SERVER CONFIGURATION
;------------------------------------------------------------------------------
; HTTP Server
http_enable = True
http_interface = 127.0.0.1
http_port = 8069
longpolling_port = 8072

; Proxy Mode (Required when behind Nginx)
proxy_mode = True
x_sendfile = False

;------------------------------------------------------------------------------
; WORKER CONFIGURATION (Multi-Processing)
;------------------------------------------------------------------------------
; For production with 4-core CPU, 8GB RAM
workers = 4
max_cron_threads = 2

; Worker limits
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 8192
limit_time_cpu = 120
limit_time_real = 240
limit_time_real_cron = 0

;------------------------------------------------------------------------------
; PERFORMANCE TUNING
;------------------------------------------------------------------------------
; Data directory
data_dir = /var/lib/odoo/.local/share/Odoo

; Server-wide modules
server_wide_modules = base,web

; Unaccent search
unaccent = True

;------------------------------------------------------------------------------
; LOGGING CONFIGURATION
;------------------------------------------------------------------------------
logfile = /var/log/odoo/odoo-server.log
log_level = info
log_handler = :INFO
log_db = False
log_db_level = warning
logrotate = True

; Detailed logging for debugging (disable in production)
; log_handler = odoo.modules.loading:DEBUG

;------------------------------------------------------------------------------
; SECURITY CONFIGURATION
;------------------------------------------------------------------------------
; Session
session_cookie_secure = True
session_cookie_httponly = True
session_cookie_samesite = Strict

; CSRF Protection
csrf_token_expiration = 28800

; CSV Import
import_partial =

;------------------------------------------------------------------------------
; EMAIL CONFIGURATION
;------------------------------------------------------------------------------
email_from = erp@smartdistributionbd.com
smtp_server = mail.smartdistributionbd.com
smtp_port = 587
smtp_ssl = True
smtp_ssl_certificate_filename = False
smtp_user = erp@smartdistributionbd.com
smtp_password = ${SMTP_PASSWORD}

;------------------------------------------------------------------------------
; INTERNATIONALIZATION
;------------------------------------------------------------------------------
; Language
language = en_US
timezone = Asia/Dhaka

;------------------------------------------------------------------------------
; REPORTING
;------------------------------------------------------------------------------
; PDF Reports using wkhtmltopdf
wkhtmltopdf_path = /usr/local/bin/wkhtmltopdf

;------------------------------------------------------------------------------
; ADDONS PATH
;------------------------------------------------------------------------------
addons_path = /opt/odoo19/odoo/addons,/opt/odoo19/odoo/odoo/addons,/opt/odoo19/custom_addons

;------------------------------------------------------------------------------
; DEVELOPMENT OPTIONS (Disable in Production)
;------------------------------------------------------------------------------
; dev_mode = reload,qweb,werkzeug,xml
; demo = {}
```

### 2.2 Environment-Specific Configurations

#### 2.2.1 Development Environment

```ini
[options]
; Database
db_host = localhost
db_port = 5432
db_user = odoo19_dev
db_password = dev_password
db_name = smart_distribution_dev
db_maxconn = 32
list_db = True

; Server
http_port = 8069
longpolling_port = 8072
workers = 0

; Logging
log_level = debug
log_handler = :DEBUG

; Development Mode
dev_mode = reload,qweb,werkzeug,xml

; Demo Data
demo = {'all': True}
```

#### 2.2.2 Staging/UAT Environment

```ini
[options]
; Database
db_host = staging-db.smartdistributionbd.com
db_port = 5432
db_user = odoo19_staging
db_password = ${DB_PASSWORD}
db_name = smart_distribution_staging
db_maxconn = 48
list_db = False

; Server
http_port = 8069
workers = 2

; Logging
log_level = info
log_handler = :INFO

; Development Mode
dev_mode = False
```

### 2.3 Worker Configuration Guide

| Server Specs | Workers | Cron Threads | Memory Hard | Memory Soft |
|--------------|---------|--------------|-------------|-------------|
| 2 CPU, 4GB RAM | 2 | 1 | 1.5 GB | 1 GB |
| 4 CPU, 8GB RAM | 4 | 2 | 2.5 GB | 2 GB |
| 8 CPU, 16GB RAM | 8 | 2 | 2.5 GB | 2 GB |
| 16 CPU, 32GB RAM | 16 | 4 | 2.5 GB | 2 GB |

**Formula:**
```
workers = (CPU cores × 2) + 1
max_cron_threads = min(workers, 2)
```

---

## 3. COMPANY CONFIGURATION

### 3.1 Company Master Data XML

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             COMPANY CONFIGURATION
             Smart Distribution (Pvt.) Ltd - Primary Company
             ================================================================ -->

        <!-- Company Record -->
        <record id="company_smart_distribution" model="res.company">
            <field name="name">Smart Distribution (Pvt.) Ltd</field>
            <field name="street">House 25, Road 7, Block C</field>
            <field name="street2">Banani Commercial Area</field>
            <field name="city">Dhaka</field>
            <field name="zip">1213</field>
            <field name="country_id" ref="base.bd"/>
            <field name="state_id" ref="base.state_bd_dhaka"/>
            <field name="phone">+880-2-9876543</field>
            <field name="mobile">+880-1711-123456</field>
            <field name="email">info@smartdistributionbd.com</field>
            <field name="website">https://smartdistributionbd.com</field>
            <field name="vat">TIN: 123456789012</field>
            <field name="company_registry">C-123456/2020</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="font">Lato</field>
            <field name="layout_background">Geometric</field>
            <field name="primary_color">#1e88e5</field>
            <field name="secondary_color">#37474f</field>
        </record>

        <!-- Company Partner Record -->
        <record id="partner_smart_distribution" model="res.partner">
            <field name="name">Smart Distribution (Pvt.) Ltd</field>
            <field name="is_company" eval="True"/>
            <field name="company_id" ref="company_smart_distribution"/>
            <field name="type">contact</field>
            <field name="street">House 25, Road 7, Block C</field>
            <field name="street2">Banani Commercial Area</field>
            <field name="city">Dhaka</field>
            <field name="zip">1213</field>
            <field name="country_id" ref="base.bd"/>
            <field name="state_id" ref="base.state_bd_dhaka"/>
            <field name="phone">+880-2-9876543</field>
            <field name="mobile">+880-1711-123456</field>
            <field name="email">info@smartdistributionbd.com</field>
            <field name="website">https://smartdistributionbd.com</field>
            <field name="vat">TIN: 123456789012</field>
            <field name="lang">en_US</field>
            <field name="tz">Asia/Dhaka</field>
        </record>

    </data>
</odoo>
```

### 3.2 Company Custom Fields

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             COMPANY CUSTOM FIELDS
             Bangladesh-Specific Company Information
             ================================================================ -->

        <!-- Custom Fields for res.company -->
        <record id="field_res_company_x_sd_tin" model="ir.model.fields">
            <field name="name">x_sd_tin</field>
            <field name="field_description">TIN Number</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">char</field>
            <field name="size">12</field>
            <field name="help">12-digit Taxpayer Identification Number</field>
        </record>

        <record id="field_res_company_x_sd_bin" model="ir.model.fields">
            <field name="name">x_sd_bin</field>
            <field name="field_description">BIN Number</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">char</field>
            <field name="size">17</field>
            <field name="help">Business Identification Number (13 or 17 digits)</field>
        </record>

        <record id="field_res_company_x_sd_trade_license" model="ir.model.fields">
            <field name="name">x_sd_trade_license</field>
            <field name="field_description">Trade License Number</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">char</field>
            <field name="size">64</field>
        </record>

        <record id="field_res_company_x_sd_irc" model="ir.model.fields">
            <field name="name">x_sd_irc</field>
            <field name="field_description">Import Registration Certificate</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">char</field>
            <field name="size">64</field>
        </record>

        <record id="field_res_company_x_sd_vat_registration_date" model="ir.model.fields">
            <field name="name">x_sd_vat_registration_date</field>
            <field name="field_description">VAT Registration Date</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">date</field>
        </record>

        <record id="field_res_company_x_sd_customs_code" model="ir.model.fields">
            <field name="name">x_sd_customs_code</field>
            <field name="field_description">Customs Code</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">char</field>
            <field name="size">32</field>
        </record>

        <record id="field_res_company_x_sd_default_bank" model="ir.model.fields">
            <field name="name">x_sd_default_bank</field>
            <field name="field_description">Default LC Bank</field>
            <field name="model_id" ref="base.model_res_company"/>
            <field name="ttype">many2one</field>
            <field name="relation">res.partner.bank</field>
        </record>

    </data>
</odoo>
```

### 3.3 Company Data Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- Set Company Custom Field Values -->
        <record id="company_smart_distribution" model="res.company">
            <field name="x_sd_tin">123456789012</field>
            <field name="x_sd_bin">0021647890101</field>
            <field name="x_sd_trade_license">TRAD/DNCC/2020/123456</field>
            <field name="x_sd_irc">IRC-271205-2020</field>
            <field name="x_sd_vat_registration_date">2020-01-15</field>
            <field name="x_sd_customs_code">SD2020CTG</field>
        </record>

    </data>
</odoo>
```

---

## 4. LOCALIZATION SETTINGS

### 4.1 Bangladesh Localization Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             BANGLADESH LOCALIZATION SETTINGS
             Currency, Language, Timezone, Formats
             ================================================================ -->

        <!-- Activate BDT Currency -->
        <record id="base.BDT" model="res.currency">
            <field name="name">BDT</field>
            <field name="symbol">৳</field>
            <field name="rounding">0.01</field>
            <field name="decimal_places">2</field>
            <field name="position">before</field>
            <field name="active" eval="True"/>
        </record>

        <!-- USD for International Transactions -->
        <record id="base.USD" model="res.currency">
            <field name="name">USD</field>
            <field name="symbol">$</field>
            <field name="rounding">0.01</field>
            <field name="decimal_places">2</field>
            <field name="position">before</field>
            <field name="active" eval="True"/>
        </record>

        <!-- EUR for European Suppliers -->
        <record id="base.EUR" model="res.currency">
            <field name="name">EUR</field>
            <field name="symbol">€</field>
            <field name="rounding">0.01</field>
            <field name="decimal_places">2</field>
            <field name="position">before</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Bangladesh Country Configuration -->
        <record id="base.bd" model="res.country">
            <field name="name">Bangladesh</field>
            <field name="code">BD</field>
            <field name="currency_id" ref="base.BDT"/>
            <field name="phone_code">880</field>
            <field name="vat_label">TIN</field>
            <field name="address_format">%(street)s
%(street2)s
%(city)s-%(zip)s
%(state_name)s
%(country_name)s</field>
        </record>

        <!-- Bangladesh States/Divisions -->
        <record id="base.state_bd_dhaka" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Dhaka</field>
            <field name="code">DAC</field>
        </record>
        <record id="state_bd_chittagong" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Chittagong</field>
            <field name="code">CGP</field>
        </record>
        <record id="state_bd_rajshahi" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Rajshahi</field>
            <field name="code">RAJ</field>
        </record>
        <record id="state_bd_khulna" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Khulna</field>
            <field name="code">KHL</field>
        </record>
        <record id="state_bd_sylhet" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Sylhet</field>
            <field name="code">SYL</field>
        </record>
        <record id="state_bd_barisal" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Barisal</field>
            <field name="code">BAR</field>
        </record>
        <record id="state_bd_rangpur" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Rangpur</field>
            <field name="code">RNG</field>
        </record>
        <record id="state_bd_mymensingh" model="res.country.state">
            <field name="country_id" ref="base.bd"/>
            <field name="name">Mymensingh</field>
            <field name="code">MYM</field>
        </record>

    </data>
</odoo>
```

### 4.2 Fiscal Year Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             FISCAL YEAR CONFIGURATION
             Bangladesh Fiscal Year: July 1 - June 30
             ================================================================ -->

        <!-- Fiscal Year 2025-2026 -->
        <record id="fiscal_year_2025_2026" model="account.fiscal.year">
            <field name="name">FY 2025-2026</field>
            <field name="date_from">2025-07-01</field>
            <field name="date_to">2026-06-30</field>
            <field name="company_id" ref="company_smart_distribution"/>
        </record>

        <!-- Fiscal Year 2026-2027 -->
        <record id="fiscal_year_2026_2027" model="account.fiscal.year">
            <field name="name">FY 2026-2027</field>
            <field name="date_from">2026-07-01</field>
            <field name="date_to">2027-06-30</field>
            <field name="company_id" ref="company_smart_distribution"/>
        </record>

        <!-- Date Formats for Bangladesh -->
        <record id="res_lang_en_BD" model="res.lang">
            <field name="name">English (Bangladesh)</field>
            <field name="code">en_BD</field>
            <field name="iso_code">en_BD</field>
            <field name="direction">ltr</field>
            <field name="date_format">%d-%m-%Y</field>
            <field name="time_format">%I:%M:%S %p</field>
            <field name="thousands_sep">,</field>
            <field name="decimal_point">.</field>
            <field name="grouping">[3, 2, -1]</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

### 4.3 Number Formatting

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             NUMBER FORMATTING
             Bangladesh/Indian Numbering System (Lakhs, Crores)
             ================================================================ -->

        <!-- Configure number grouping for BDT -->
        <!-- Bangladesh uses: XX,XX,XX,XXX (Crore, Lakh, Thousand) -->

        <function model="res.lang" name="write">
            <function model="res.lang" name="search">
                <value eval="[('code', '=', 'en_US')]"/>
            </function>
            <value eval="{
                'thousands_sep': ',',
                'decimal_point': '.',
                'grouping': '[3, 2, -1]'
            }"/>
        </function>

    </data>
</odoo>
```

---

## 5. GENERAL SETTINGS

### 5.1 System Settings Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             GENERAL SYSTEM SETTINGS
             ================================================================ -->

        <!-- Base URL Configuration -->
        <record id="config_base_url" model="ir.config_parameter">
            <field name="key">web.base.url</field>
            <field name="value">https://erp.smartdistributionbd.com</field>
        </record>

        <!-- Report URL -->
        <record id="config_report_url" model="ir.config_parameter">
            <field name="key">report.url</field>
            <field name="value">https://erp.smartdistributionbd.com</field>
        </record>

        <!-- Database Expiration Warning -->
        <record id="config_db_expiration" model="ir.config_parameter">
            <field name="key">database.expiration_date</field>
            <field name="value">2099-12-31</field>
        </record>

        <!-- Database UUID -->
        <record id="config_db_uuid" model="ir.config_parameter">
            <field name="key">database.uuid</field>
            <field name="value">smart-distribution-prod-uuid</field>
        </record>

    </data>
</odoo>
```

### 5.2 Document Layout Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             DOCUMENT LAYOUT SETTINGS
             PDF Reports, Headers, Footers
             ================================================================ -->

        <!-- Company Document Layout -->
        <record id="company_smart_distribution" model="res.company">
            <!-- Logo settings -->
            <field name="logo_web"><!-- Base64 encoded logo --></field>

            <!-- Paper format -->
            <field name="paperformat_id" ref="base.paperformat_euro"/>

            <!-- Report layout -->
            <field name="external_report_layout_id" ref="web.external_layout_standard"/>

            <!-- Colors -->
            <field name="primary_color">#1e88e5</field>
            <field name="secondary_color">#37474f</field>

            <!-- Font -->
            <field name="font">Lato</field>

            <!-- Report footer -->
            <field name="report_footer">Smart Distribution (Pvt.) Ltd | TIN: 123456789012 | BIN: 0021647890101
House 25, Road 7, Block C, Banani, Dhaka-1213 | Tel: +880-2-9876543 | www.smartdistributionbd.com</field>

            <!-- Report header -->
            <field name="report_header">Authorized Distributor of Premium FMCG Products in Bangladesh</field>
        </record>

        <!-- A4 Paper Format (Default) -->
        <record id="paperformat_a4_sd" model="report.paperformat">
            <field name="name">Smart Distribution A4</field>
            <field name="default" eval="True"/>
            <field name="format">A4</field>
            <field name="orientation">Portrait</field>
            <field name="margin_top">40</field>
            <field name="margin_bottom">25</field>
            <field name="margin_left">7</field>
            <field name="margin_right">7</field>
            <field name="header_line" eval="False"/>
            <field name="header_spacing">35</field>
            <field name="dpi">90</field>
        </record>

    </data>
</odoo>
```

### 5.3 User Interface Settings

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             USER INTERFACE SETTINGS
             ================================================================ -->

        <!-- Pagination Settings -->
        <record id="config_ui_pagination" model="ir.config_parameter">
            <field name="key">web.pagination_limit</field>
            <field name="value">80</field>
        </record>

        <!-- Show DB Name in Menu -->
        <record id="config_show_db" model="ir.config_parameter">
            <field name="key">web.show_db_name</field>
            <field name="value">True</field>
        </record>

        <!-- Enable Chatter on Forms -->
        <record id="config_chatter" model="ir.config_parameter">
            <field name="key">mail.show_chatter</field>
            <field name="value">True</field>
        </record>

    </data>
</odoo>
```

---

## 6. MODULE-SPECIFIC CONFIGURATION

### 6.1 Sales Module Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             SALES MODULE CONFIGURATION
             ================================================================ -->

        <!-- Sales Configuration Settings -->
        <record id="config_sales_settings" model="res.config.settings">
            <!-- Quotation Templates -->
            <field name="use_quotation_validity_days" eval="True"/>
            <field name="quotation_validity_days">30</field>

            <!-- Invoicing Policy -->
            <field name="default_invoice_policy">delivery</field>

            <!-- Sale Order Warnings -->
            <field name="sale_order_done_message">Thank you for your order!</field>

            <!-- Customer Portal -->
            <field name="portal_allow_api_keys" eval="True"/>

            <!-- Credit Control -->
            <field name="group_sale_credit_limit" eval="True"/>
        </record>

        <!-- Default Sales Journal -->
        <record id="sales_journal_default" model="ir.default">
            <field name="field_id" ref="sale.field_sale_order__journal_id"/>
            <field name="json_value">"sales_journal"</field>
            <field name="company_id" ref="company_smart_distribution"/>
        </record>

    </data>
</odoo>
```

### 6.2 Purchase Module Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             PURCHASE MODULE CONFIGURATION
             ================================================================ -->

        <!-- Purchase Configuration Settings -->
        <record id="config_purchase_settings" model="res.config.settings">
            <!-- Purchase Order Approval -->
            <field name="po_order_approval" eval="True"/>
            <field name="po_double_validation" eval="True"/>
            <field name="po_double_validation_amount">100000</field>

            <!-- Lead Time -->
            <field name="po_lead">1</field>

            <!-- Lock Confirmed Orders -->
            <field name="lock_confirmed_po" eval="True"/>

            <!-- Bill Control -->
            <field name="default_purchase_method">receive</field>
        </record>

        <!-- Purchase Price List -->
        <record id="config_purchase_pricelist" model="ir.config_parameter">
            <field name="key">purchase.use_purchase_price_list</field>
            <field name="value">True</field>
        </record>

    </data>
</odoo>
```

### 6.3 Inventory Module Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             INVENTORY MODULE CONFIGURATION
             ================================================================ -->

        <!-- Inventory Configuration Settings -->
        <record id="config_inventory_settings" model="res.config.settings">
            <!-- Traceability -->
            <field name="group_stock_lot_print_gs1" eval="True"/>
            <field name="group_stock_production_lot" eval="True"/>
            <field name="group_lot_on_delivery_slip" eval="True"/>

            <!-- Multi-Location -->
            <field name="group_stock_multi_locations" eval="True"/>

            <!-- Warehouse -->
            <field name="group_stock_multi_warehouses" eval="True"/>

            <!-- Valuation -->
            <field name="group_stock_accounting" eval="True"/>

            <!-- Packaging -->
            <field name="group_stock_packaging" eval="True"/>

            <!-- Barcode -->
            <field name="module_stock_barcode" eval="True"/>

            <!-- Annual Inventory -->
            <field name="annual_inventory_month">6</field>
            <field name="annual_inventory_day">30</field>
        </record>

        <!-- Default Valuation Method: FIFO -->
        <record id="config_inventory_valuation" model="ir.config_parameter">
            <field name="key">stock.default_valuation_method</field>
            <field name="value">fifo</field>
        </record>

        <!-- Expiry Date Tracking -->
        <record id="config_expiry_tracking" model="ir.config_parameter">
            <field name="key">stock.expiry_tracking</field>
            <field name="value">True</field>
        </record>

    </data>
</odoo>
```

### 6.4 Accounting Module Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             ACCOUNTING MODULE CONFIGURATION
             ================================================================ -->

        <!-- Accounting Configuration Settings -->
        <record id="config_accounting_settings" model="res.config.settings">
            <!-- Multi-Currency -->
            <field name="group_multi_currency" eval="True"/>

            <!-- Analytic Accounting -->
            <field name="group_analytic_accounting" eval="True"/>

            <!-- Tax Calculation -->
            <field name="tax_calculation_rounding_method">round_globally</field>

            <!-- Lock Dates -->
            <field name="period_lock_date">2026-01-01</field>
            <field name="fiscalyear_lock_date">2025-06-30</field>

            <!-- Invoice Policy -->
            <field name="invoice_is_print" eval="True"/>
            <field name="invoice_is_email" eval="True"/>

            <!-- Bank Feeds -->
            <field name="account_bank_reconciliation_start">last_statement</field>
        </record>

        <!-- Default Currency -->
        <record id="config_default_currency" model="ir.default">
            <field name="field_id" ref="base.field_res_company__currency_id"/>
            <field name="json_value">"BDT"</field>
            <field name="company_id" ref="company_smart_distribution"/>
        </record>

        <!-- Fiscal Position for Bangladesh -->
        <record id="fiscal_position_bangladesh" model="account.fiscal.position">
            <field name="name">Bangladesh Domestic</field>
            <field name="company_id" ref="company_smart_distribution"/>
            <field name="auto_apply" eval="True"/>
            <field name="country_id" ref="base.bd"/>
        </record>

    </data>
</odoo>
```

---

## 7. EMAIL SERVER CONFIGURATION

### 7.1 Outgoing Mail Server

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             OUTGOING MAIL SERVER (SMTP)
             ================================================================ -->

        <record id="outgoing_mail_server_sd" model="ir.mail_server">
            <field name="name">Smart Distribution SMTP</field>
            <field name="sequence">10</field>
            <field name="smtp_host">mail.smartdistributionbd.com</field>
            <field name="smtp_port">587</field>
            <field name="smtp_encryption">starttls</field>
            <field name="smtp_user">erp@smartdistributionbd.com</field>
            <field name="smtp_pass">${SMTP_PASSWORD}</field>
            <field name="smtp_ssl_certificate">False</field>
            <field name="smtp_debug">False</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Alternative SMTP (Backup) -->
        <record id="outgoing_mail_server_backup" model="ir.mail_server">
            <field name="name">Smart Distribution SMTP Backup</field>
            <field name="sequence">20</field>
            <field name="smtp_host">smtp.gmail.com</field>
            <field name="smtp_port">587</field>
            <field name="smtp_encryption">starttls</field>
            <field name="smtp_user">erp.backup@smartdistributionbd.com</field>
            <field name="smtp_pass">${BACKUP_SMTP_PASSWORD}</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

### 7.2 Incoming Mail Server

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             INCOMING MAIL SERVER (IMAP)
             ================================================================ -->

        <record id="incoming_mail_server_sd" model="fetchmail.server">
            <field name="name">Smart Distribution Incoming Mail</field>
            <field name="server_type">imap</field>
            <field name="server">mail.smartdistributionbd.com</field>
            <field name="port">993</field>
            <field name="is_ssl" eval="True"/>
            <field name="user">erp@smartdistributionbd.com</field>
            <field name="password">${IMAP_PASSWORD}</field>
            <field name="attach" eval="True"/>
            <field name="original" eval="True"/>
            <field name="active" eval="True"/>
            <field name="state">done</field>
        </record>

    </data>
</odoo>
```

### 7.3 Mail Alias Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             MAIL ALIAS CONFIGURATION
             ================================================================ -->

        <!-- Mail Alias Domain -->
        <record id="mail_alias_domain_sd" model="mail.alias.domain">
            <field name="name">smartdistributionbd.com</field>
            <field name="company_ids" eval="[(4, ref('company_smart_distribution'))]"/>
        </record>

        <!-- Sales Alias -->
        <record id="mail_alias_sales" model="mail.alias">
            <field name="alias_name">sales</field>
            <field name="alias_domain_id" ref="mail_alias_domain_sd"/>
            <field name="alias_model_id" ref="crm.model_crm_lead"/>
        </record>

        <!-- Purchase Alias -->
        <record id="mail_alias_purchase" model="mail.alias">
            <field name="alias_name">purchase</field>
            <field name="alias_domain_id" ref="mail_alias_domain_sd"/>
            <field name="alias_model_id" ref="purchase.model_purchase_order"/>
        </record>

        <!-- Support Alias -->
        <record id="mail_alias_support" model="mail.alias">
            <field name="alias_name">support</field>
            <field name="alias_domain_id" ref="mail_alias_domain_sd"/>
            <field name="alias_model_id" ref="helpdesk.model_helpdesk_ticket"/>
        </record>

    </data>
</odoo>
```

---

## 8. SCHEDULED ACTIONS CONFIGURATION

### 8.1 Automated Scheduled Actions

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">

        <!-- ================================================================
             SCHEDULED ACTIONS (CRON JOBS)
             ================================================================ -->

        <!-- Currency Rate Update - Daily -->
        <record id="ir_cron_currency_update" model="ir.cron">
            <field name="name">Currency: Update Exchange Rates (Bangladesh Bank)</field>
            <field name="model_id" ref="base.model_res_currency"/>
            <field name="state">code</field>
            <field name="code">model._update_currency_rates()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="doall" eval="False"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 06:00:00')"/>
        </record>

        <!-- Stock Expiry Alert - Daily -->
        <record id="ir_cron_expiry_alert" model="ir.cron">
            <field name="name">Inventory: Check Product Expiry Dates</field>
            <field name="model_id" ref="stock.model_stock_lot"/>
            <field name="state">code</field>
            <field name="code">model._check_expiry_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 08:00:00')"/>
        </record>

        <!-- Low Stock Alert - Daily -->
        <record id="ir_cron_low_stock_alert" model="ir.cron">
            <field name="name">Inventory: Check Low Stock Levels</field>
            <field name="model_id" ref="stock.model_stock_warehouse_orderpoint"/>
            <field name="state">code</field>
            <field name="code">model._check_stock_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 08:30:00')"/>
        </record>

        <!-- LC Expiry Alert - Daily -->
        <record id="ir_cron_lc_expiry_alert" model="ir.cron">
            <field name="name">LC: Check LC Expiry Dates</field>
            <field name="model_id" ref="model_lc_management"/>
            <field name="state">code</field>
            <field name="code">model._check_lc_expiry_alerts()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 09:00:00')"/>
        </record>

        <!-- Overdue Invoice Alert - Daily -->
        <record id="ir_cron_overdue_invoice" model="ir.cron">
            <field name="name">Accounting: Check Overdue Invoices</field>
            <field name="model_id" ref="account.model_account_move"/>
            <field name="state">code</field>
            <field name="code">model._check_overdue_invoices()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 09:30:00')"/>
        </record>

        <!-- Database Backup - Daily -->
        <record id="ir_cron_db_backup" model="ir.cron">
            <field name="name">System: Database Backup</field>
            <field name="model_id" ref="base.model_ir_cron"/>
            <field name="state">code</field>
            <field name="code">model._run_database_backup()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">days</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(days=1)).strftime('%Y-%m-%d 02:00:00')"/>
            <field name="priority">1</field>
        </record>

        <!-- Clean Old Sessions - Weekly -->
        <record id="ir_cron_clean_sessions" model="ir.cron">
            <field name="name">System: Clean Old Sessions</field>
            <field name="model_id" ref="base.model_ir_sessions"/>
            <field name="state">code</field>
            <field name="code">model._gc_sessions()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">weeks</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now() + relativedelta(weeks=1)).strftime('%Y-%m-%d 03:00:00')"/>
        </record>

        <!-- VAT Return Reminder - Monthly -->
        <record id="ir_cron_vat_reminder" model="ir.cron">
            <field name="name">VAT: Monthly Return Reminder</field>
            <field name="model_id" ref="model_vat_transaction"/>
            <field name="state">code</field>
            <field name="code">model._send_vat_return_reminder()</field>
            <field name="interval_number">1</field>
            <field name="interval_type">months</field>
            <field name="numbercall">-1</field>
            <field name="active" eval="True"/>
            <field name="nextcall" eval="(DateTime.now().replace(day=10) + relativedelta(months=1)).strftime('%Y-%m-%d 09:00:00')"/>
        </record>

    </data>
</odoo>
```

---

## 9. IMPLEMENTATION GUIDELINES

### 9.1 Installation Order

| Step | Configuration | File | Priority |
|------|---------------|------|----------|
| 1 | Deploy odoo.conf | /etc/odoo/odoo.conf | Critical |
| 2 | Company Setup | company_data.xml | Critical |
| 3 | Localization | localization_data.xml | Critical |
| 4 | General Settings | settings_data.xml | High |
| 5 | Module Settings | module_config_data.xml | High |
| 6 | Email Configuration | mail_server_data.xml | Medium |
| 7 | Scheduled Actions | cron_data.xml | Medium |

### 9.2 Configuration Validation Checklist

| # | Validation Item | Method | Expected Result |
|---|-----------------|--------|-----------------|
| 1 | Odoo server starts | systemctl status odoo | Running |
| 2 | Database connection | psql connection test | Connected |
| 3 | Company name displays | UI check | "Smart Distribution (Pvt.) Ltd" |
| 4 | Currency is BDT | Settings > Currencies | BDT active and default |
| 5 | Timezone is Asia/Dhaka | User preferences | UTC+6 |
| 6 | Email sends | Test email | Delivered |
| 7 | Cron jobs run | Scheduled Actions | Next call dates set |

### 9.3 Environment Variables

```bash
# /etc/odoo/odoo.env
# Environment variables for Odoo configuration

# Database
DB_PASSWORD=secure_database_password_here
ADMIN_MASTER_PASSWORD=secure_admin_password_here

# Email
SMTP_PASSWORD=smtp_password_here
BACKUP_SMTP_PASSWORD=backup_smtp_password_here
IMAP_PASSWORD=imap_password_here

# Security
SECRET_KEY=random_secret_key_for_sessions

# API Keys (Optional)
BANGLADESH_BANK_API_KEY=api_key_for_exchange_rates
```

### 9.4 Post-Installation Steps

1. **Verify Server Configuration:**
   ```bash
   sudo systemctl restart odoo
   sudo systemctl status odoo
   tail -f /var/log/odoo/odoo-server.log
   ```

2. **Test Database Connection:**
   ```bash
   sudo -u odoo psql -h localhost -U odoo19_sd -d smart_distribution_prod -c "SELECT 1"
   ```

3. **Verify Company Settings:**
   - Navigate to Settings > General Settings
   - Confirm company name, address, and tax IDs
   - Check currency is BDT

4. **Test Email Configuration:**
   - Go to Settings > Email > Outgoing Mail Servers
   - Click "Test Connection"
   - Send test email

5. **Enable Scheduled Actions:**
   - Navigate to Settings > Technical > Automation > Scheduled Actions
   - Verify all cron jobs are active
   - Check next execution dates

---

## 10. APPENDICES

### Appendix A: Configuration File Locations

| Configuration | Location | Permissions |
|---------------|----------|-------------|
| odoo.conf | /etc/odoo/odoo.conf | 640 (odoo:odoo) |
| Environment vars | /etc/odoo/odoo.env | 600 (odoo:odoo) |
| Log files | /var/log/odoo/ | 755 (odoo:odoo) |
| Data directory | /var/lib/odoo/ | 755 (odoo:odoo) |
| Custom addons | /opt/odoo19/custom_addons/ | 755 (odoo:odoo) |

### Appendix B: System Requirements

| Component | Minimum | Recommended | Production |
|-----------|---------|-------------|------------|
| CPU | 2 cores | 4 cores | 8 cores |
| RAM | 4 GB | 8 GB | 16 GB |
| Storage | 50 GB SSD | 100 GB SSD | 200 GB SSD |
| OS | Ubuntu 20.04 | Ubuntu 22.04 | Ubuntu 22.04 LTS |
| PostgreSQL | 13 | 15 | 15 |
| Python | 3.10 | 3.11 | 3.11 |

### Appendix C: Nginx Configuration Template

```nginx
# /etc/nginx/sites-available/odoo
upstream odoo {
    server 127.0.0.1:8069;
}

upstream odoochat {
    server 127.0.0.1:8072;
}

server {
    listen 80;
    server_name erp.smartdistributionbd.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name erp.smartdistributionbd.com;

    ssl_certificate /etc/letsencrypt/live/erp.smartdistributionbd.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/erp.smartdistributionbd.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;

    access_log /var/log/nginx/odoo.access.log;
    error_log /var/log/nginx/odoo.error.log;

    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;

    location / {
        proxy_pass http://odoo;
        proxy_set_header X-Forwarded-Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_redirect off;
    }

    location /longpolling {
        proxy_pass http://odoochat;
    }

    location ~* /web/static/ {
        proxy_cache_valid 200 90m;
        proxy_buffering on;
        expires 864000;
        proxy_pass http://odoo;
    }

    gzip on;
    gzip_types text/css text/plain text/xml application/xml application/javascript application/json;
}
```

### Appendix D: Systemd Service File

```ini
# /etc/systemd/system/odoo.service
[Unit]
Description=Odoo 19 - Smart Distribution ERP
After=network.target postgresql.service

[Service]
Type=simple
SyslogIdentifier=odoo
PermissionsStartOnly=true
User=odoo
Group=odoo
ExecStart=/opt/odoo19/venv/bin/python3 /opt/odoo19/odoo/odoo-bin -c /etc/odoo/odoo.conf
StandardOutput=journal+console
EnvironmentFile=/etc/odoo/odoo.env
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

---

## DOCUMENT APPROVAL

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Prepared By | Lead Technical Architect | | February 05, 2026 |
| Reviewed By | DevOps Engineer | | |
| Approved By | IT Director | | |

---

## REVISION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-05 | Lead Technical Architect | Initial creation |

---

**END OF DOCUMENT**

*This document is part of the Smart Distribution ERP Implementation project and should be read in conjunction with CFG-002 (Chart of Accounts), CFG-003 (User Permissions), and CFG-004 (System Parameters).*
