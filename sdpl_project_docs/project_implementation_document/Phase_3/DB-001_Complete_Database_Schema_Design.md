# COMPLETE DATABASE SCHEMA DESIGN
## Smart Distribution ERP Implementation
### DB-001 | Phase 3: Database Design & Architecture

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | DB-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Database Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Specification |
| Review Cycle | Technical Review, Security Review |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.
> Credit Control database objects are now managed by OCA `account_credit_control` + `partner_credit_limit` modules.
> Approval workflow objects use OCA `base_tier_validation` (tier.review, tier.definition models).
> See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for full module catalog.

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Core Odoo Models](#2-core-odoo-models)
3. [Sales Module ERD](#3-sales-module-erd)
4. [Purchase Module ERD](#4-purchase-module-erd)
5. [Inventory Module ERD](#5-inventory-module-erd)
6. [Manufacturing Module ERD](#6-manufacturing-module-erd)
7. [Accounting Module ERD](#7-accounting-module-erd)
8. [Custom Module ERDs](#8-custom-module-erds)
9. [Entity Relationship Matrix](#9-entity-relationship-matrix)
10. [Index Strategy](#10-index-strategy)
11. [Database Views for Reporting](#11-database-views-for-reporting)
12. [Database Sizing Estimates](#12-database-sizing-estimates)
13. [Appendices](#13-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document provides the complete database schema design for the Smart Distribution ERP Implementation project. It serves as the authoritative reference for all database structures, relationships, and constraints used in the Odoo 19 Community Edition implementation.

### 1.2 Scope

This schema design covers:
- **Core Odoo Models**: Standard Odoo 19 CE tables (res_partner, res_users, product_template, etc.)
- **Standard Module Tables**: Sales, Purchase, Inventory, MRP, Accounting modules
- **Custom Module Tables**: LC Management, Landing Cost, Bangladesh VAT, Mobile Sales, Reports (5 Tier 3 custom modules). Credit Control objects are provided by OCA modules.
- **Supporting Objects**: Indexes, views, constraints, and sequences

### 1.3 Database Platform

| Specification | Value |
|--------------|-------|
| **Database** | PostgreSQL 15+ |
| **Character Set** | UTF-8 |
| **Collation** | en_US.UTF-8 |
| **Time Zone** | UTC (application layer converts to BST) |
| **Transaction Isolation** | Read Committed |

### 1.4 High-Level ERD Overview

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                         SMART DISTRIBUTION ERP - DATABASE OVERVIEW                   │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐     │
│   │  res_partner │───▶│  sale_order  │───▶│ account_move │◄───│purchase_order│     │
│   │  (Customers) │    │  (Sales)     │    │ (Accounting) │    │  (Purchase)  │     │
│   └──────┬───────┘    └──────┬───────┘    └──────┬───────┘    └──────┬───────┘     │
│          │                   │                   │                   │             │
│          │         ┌─────────┴─────────┐         │         ┌─────────┴─────────┐   │
│          │         │                   │         │         │                   │   │
│          ▼         ▼                   ▼         ▼         ▼                   ▼   │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐     │
│   │ credit_approv│    │sale_order_lin│    │account_move_l│    │purchase_order│     │
│   │    al        │    │     e        │    │    ine       │    │   _line      │     │
│   └──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘     │
│                                                                                     │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐     │
│   │lc_management │───▶│landing_cost  │◄───│stock_picking │───▶│mrp_production│     │
│   │   (Custom)   │    │   (Custom)   │    │ (Inventory)  │    │    (MRP)     │     │
│   └──────┬───────┘    └──────┬───────┘    └──────┬───────┘    └──────┬───────┘     │
│          │                   │                   │                   │             │
│          ▼                   ▼                   ▼                   ▼             │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐     │
│   │ lc_amendment │    │landing_cost_l│    │  stock_move  │    │ mrp_workorder│     │
│   │ lc_document  │    │     ine      │    │  stock_quant │    │   mrp_bom    │     │
│   │ lc_cost_line │    │hs_code_master│    │  stock_lot   │    │              │     │
│   └──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘     │
│                                                                                     │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                          │
│   │mushak_six_thr│    │mushak_nine_on│    │mushak_six_two│                          │
│   │     ee       │    │      e       │    │    _one      │                          │
│   │ (VAT Custom) │    │ (VAT Custom) │    │ (VAT Custom) │                          │
│   └──────────────┘    └──────────────┘    └──────────────┘                          │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. CORE ODOO MODELS

### 2.1 res_partner (Customer/Supplier Master)

**Table Name:** `res_partner`
**Purpose:** Master data for all business partners (customers, suppliers, banks)
**Estimated Rows:** 5,000 (Year 1), 25,000 (Year 5)

```sql
-- Core fields only; full table has 100+ columns
CREATE TABLE res_partner (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    display_name VARCHAR(255),
    ref VARCHAR(64),
    lang VARCHAR(16),
    tz VARCHAR(64),
    vat VARCHAR(64),
    company_registry VARCHAR(64),
    website VARCHAR(255),
    comment TEXT,
    street VARCHAR(255),
    street2 VARCHAR(255),
    zip VARCHAR(24),
    city VARCHAR(128),
    state_id INTEGER REFERENCES res_country_state(id) ON DELETE SET NULL,
    country_id INTEGER REFERENCES res_country(id) ON DELETE SET NULL,
    partner_share BOOLEAN DEFAULT TRUE,
    mobile VARCHAR(128),
    email VARCHAR(256),
    phone VARCHAR(128),
    type VARCHAR(255) DEFAULT 'contact',
    is_company BOOLEAN DEFAULT FALSE,
    industry_id INTEGER REFERENCES res_partner_industry(id) ON DELETE SET NULL,
    color INTEGER DEFAULT 0,
    partner_latitude NUMERIC(10,6),
    partner_longitude NUMERIC(10,6),
    active BOOLEAN DEFAULT TRUE,
    employee BOOLEAN DEFAULT FALSE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_res_partner_name ON res_partner USING gin(name gin_trgm_ops);
CREATE INDEX idx_res_partner_ref ON res_partner(ref);
CREATE INDEX idx_res_partner_country ON res_partner(country_id);
CREATE INDEX idx_res_partner_company ON res_partner(company_id);
CREATE INDEX idx_res_partner_active ON res_partner(active) WHERE active = TRUE;
CREATE INDEX idx_res_partner_type ON res_partner(type);
```

### 2.2 res_users (System Users)

**Table Name:** `res_users`
**Purpose:** System user accounts and authentication
**Estimated Rows:** 100 (Year 1), 300 (Year 5)

```sql
CREATE TABLE res_users (
    id SERIAL PRIMARY KEY,
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    login VARCHAR(64) NOT NULL,
    password VARCHAR(255),
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    notification_type VARCHAR(255) DEFAULT 'email',
    odoobot_state VARCHAR(255),
    share BOOLEAN DEFAULT FALSE,
    action_id INTEGER REFERENCES ir_actions(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT unique_login UNIQUE (login)
);

-- Indexes
CREATE UNIQUE INDEX idx_res_users_login ON res_users(login);
CREATE INDEX idx_res_users_partner ON res_users(partner_id);
CREATE INDEX idx_res_users_company ON res_users(company_id);
```

### 2.3 res_company (Company Master)

**Table Name:** `res_company`
**Purpose:** Company/organization master data
**Estimated Rows:** 1-5

```sql
CREATE TABLE res_company (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    sequence INTEGER DEFAULT 1,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);
```

### 2.4 product_template (Product Master)

**Table Name:** `product_template`
**Purpose:** Product template master (product definition)
**Estimated Rows:** 500 (Year 1), 2,000 (Year 5)

```sql
CREATE TABLE product_template (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sequence INTEGER DEFAULT 1,
    description TEXT,
    description_purchase TEXT,
    description_sale TEXT,
    type VARCHAR(255) DEFAULT 'consu',
    categ_id INTEGER NOT NULL REFERENCES product_category(id) ON DELETE CASCADE,
    list_price NUMERIC(16,4) DEFAULT 0,
    standard_price NUMERIC(16,4) DEFAULT 0,
    volume NUMERIC(16,4) DEFAULT 0,
    weight NUMERIC(16,4) DEFAULT 0,
    sale_ok BOOLEAN DEFAULT TRUE,
    purchase_ok BOOLEAN DEFAULT TRUE,
    uom_id INTEGER NOT NULL REFERENCES uom_uom(id) ON DELETE RESTRICT,
    uom_po_id INTEGER NOT NULL REFERENCES uom_uom(id) ON DELETE RESTRICT,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    active BOOLEAN DEFAULT TRUE,
    color INTEGER,
    default_code VARCHAR(64),
    barcode VARCHAR(64),
    tracking VARCHAR(255) DEFAULT 'none',
    invoice_policy VARCHAR(255) DEFAULT 'order',
    expense_policy VARCHAR(255) DEFAULT 'no',
    sale_delay NUMERIC(16,4) DEFAULT 0,
    available_in_pos BOOLEAN DEFAULT FALSE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_product_template_name ON product_template USING gin(name gin_trgm_ops);
CREATE INDEX idx_product_template_categ ON product_template(categ_id);
CREATE INDEX idx_product_template_default_code ON product_template(default_code);
CREATE INDEX idx_product_template_barcode ON product_template(barcode);
CREATE INDEX idx_product_template_active ON product_template(active) WHERE active = TRUE;
CREATE INDEX idx_product_template_company ON product_template(company_id);
```

### 2.5 product_product (Product Variants)

**Table Name:** `product_product`
**Purpose:** Product variants (actual stockable items)
**Estimated Rows:** 1,000 (Year 1), 5,000 (Year 5)

```sql
CREATE TABLE product_product (
    id SERIAL PRIMARY KEY,
    product_tmpl_id INTEGER NOT NULL REFERENCES product_template(id) ON DELETE CASCADE,
    default_code VARCHAR(64),
    barcode VARCHAR(64),
    combination_index VARCHAR(255),
    active BOOLEAN DEFAULT TRUE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_product_product_tmpl ON product_product(product_tmpl_id);
CREATE INDEX idx_product_product_default_code ON product_product(default_code);
CREATE INDEX idx_product_product_barcode ON product_product(barcode);
CREATE INDEX idx_product_product_active ON product_product(active) WHERE active = TRUE;
```

---

## 3. SALES MODULE ERD

### 3.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          SALES MODULE ERD                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │    res_partner      │          │    sale_order       │                  │
│   │    (Customer)       │1       * │    (Sales Order)    │                  │
│   │─────────────────────│◄─────────│─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ name                │          │ name                │                  │
│   │ customer_rank       │          │ partner_id (FK)     │                  │
│   │ credit_limit        │          │ user_id (FK)        │                  │
│   └─────────────────────┘          │ team_id (FK)        │                  │
│                                    │ state               │                  │
│                                    │ amount_total        │                  │
│                                    └──────────┬──────────┘                  │
│                                               │                             │
│                                               │ 1:*                         │
│                                               ▼                             │
│                                    ┌─────────────────────┐                  │
│                                    │  sale_order_line    │                  │
│   ┌─────────────────────┐          │─────────────────────│                  │
│   │   crm_lead          │          │ id (PK)             │                  │
│   │   (Lead/Opportunity)│          │ order_id (FK)       │                  │
│   │─────────────────────│          │ product_id (FK)     │                  │
│   │ id (PK)             │          │ product_uom_qty     │                  │
│   │ name                │          │ price_unit          │                  │
│   │ partner_id (FK)     │          │ price_subtotal      │                  │
│   │ user_id (FK)        │          └─────────────────────┘                  │
│   │ stage_id (FK)       │                                                   │
│   │ probability         │                                                   │
│   │ expected_revenue    │                                                   │
│   └─────────────────────┘                                                   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 3.2 sale_order (Sales Order Header)

**Table Name:** `sale_order`
**Purpose:** Sales order header information
**Estimated Rows:** 50,000 (Year 1), 500,000 (Year 5)

```sql
CREATE TABLE sale_order (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    origin VARCHAR(255),
    client_order_ref VARCHAR(255),
    state VARCHAR(255) DEFAULT 'draft',
    date_order TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    validity_date DATE,
    is_expired BOOLEAN DEFAULT FALSE,
    require_signature BOOLEAN DEFAULT FALSE,
    require_payment BOOLEAN DEFAULT FALSE,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    partner_invoice_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    partner_shipping_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    pricelist_id INTEGER NOT NULL REFERENCES product_pricelist(id) ON DELETE RESTRICT,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    analytic_account_id INTEGER REFERENCES account_analytic_account(id) ON DELETE SET NULL,
    team_id INTEGER REFERENCES crm_team(id) ON DELETE SET NULL,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    commitment_date TIMESTAMP WITHOUT TIME ZONE,
    note TEXT,
    amount_untaxed NUMERIC(16,4) DEFAULT 0,
    amount_tax NUMERIC(16,4) DEFAULT 0,
    amount_total NUMERIC(16,4) DEFAULT 0,
    currency_rate NUMERIC(16,6) DEFAULT 1,
    payment_term_id INTEGER REFERENCES account_payment_term(id) ON DELETE SET NULL,
    fiscal_position_id INTEGER REFERENCES account_fiscal_position(id) ON DELETE SET NULL,
    invoice_status VARCHAR(255),
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT unique_sale_order_name UNIQUE (name, company_id)
);

-- Indexes
CREATE UNIQUE INDEX idx_sale_order_name ON sale_order(name);
CREATE INDEX idx_sale_order_partner ON sale_order(partner_id);
CREATE INDEX idx_sale_order_state ON sale_order(state);
CREATE INDEX idx_sale_order_date ON sale_order(date_order);
CREATE INDEX idx_sale_order_user ON sale_order(user_id);
CREATE INDEX idx_sale_order_company ON sale_order(company_id);
CREATE INDEX idx_sale_order_team ON sale_order(team_id);
CREATE INDEX idx_sale_order_invoice_status ON sale_order(invoice_status);
CREATE INDEX idx_sale_order_validity ON sale_order(validity_date) 
    WHERE state IN ('draft', 'sent');
```

### 3.3 sale_order_line (Sales Order Lines)

**Table Name:** `sale_order_line`
**Purpose:** Individual line items in sales orders
**Estimated Rows:** 200,000 (Year 1), 2,000,000 (Year 5)

```sql
CREATE TABLE sale_order_line (
    id SERIAL PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES sale_order(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    sequence INTEGER DEFAULT 10,
    invoice_status VARCHAR(255),
    price_unit NUMERIC(16,4) DEFAULT 0,
    price_subtotal NUMERIC(16,4) DEFAULT 0,
    price_tax NUMERIC(16,4) DEFAULT 0,
    price_total NUMERIC(16,4) DEFAULT 0,
    price_reduce NUMERIC(16,4) DEFAULT 0,
    tax_id INTEGER REFERENCES account_tax(id) ON DELETE SET NULL,
    discount NUMERIC(16,4) DEFAULT 0,
    product_id INTEGER REFERENCES product_product(id) ON DELETE SET NULL,
    product_uom_qty NUMERIC(16,4) DEFAULT 1,
    product_uom INTEGER REFERENCES uom_uom(id) ON DELETE SET NULL,
    qty_delivered NUMERIC(16,4) DEFAULT 0,
    qty_delivered_manual NUMERIC(16,4) DEFAULT 0,
    qty_to_invoice NUMERIC(16,4) DEFAULT 0,
    qty_invoiced NUMERIC(16,4) DEFAULT 0,
    salesman_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    order_partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_sale_order_line_order ON sale_order_line(order_id);
CREATE INDEX idx_sale_order_line_product ON sale_order_line(product_id);
CREATE INDEX idx_sale_order_line_invoice ON sale_order_line(invoice_status);
CREATE INDEX idx_sale_order_line_partner ON sale_order_line(order_partner_id);
CREATE INDEX idx_sale_order_line_company ON sale_order_line(company_id);
```

### 3.4 crm_lead (CRM Leads/Opportunities)

**Table Name:** `crm_lead`
**Purpose:** Lead and opportunity tracking
**Estimated Rows:** 10,000 (Year 1), 50,000 (Year 5)

```sql
CREATE TABLE crm_lead (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    active BOOLEAN DEFAULT TRUE,
    date_action_last TIMESTAMP WITHOUT TIME ZONE,
    date_open TIMESTAMP WITHOUT TIME ZONE,
    date_closed TIMESTAMP WITHOUT TIME ZONE,
    date_last_stage_update TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    date_conversion TIMESTAMP WITHOUT TIME ZONE,
    date_deadline DATE,
    probability NUMERIC(16,4) DEFAULT 0,
    automated_probability NUMERIC(16,4) DEFAULT 0,
    is_automated_probability BOOLEAN DEFAULT FALSE,
    barney_probability NUMERIC(16,4),
    stage_id INTEGER NOT NULL REFERENCES crm_stage(id) ON DELETE CASCADE,
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    referred VARCHAR(255),
    type VARCHAR(255) DEFAULT 'lead',
    priority VARCHAR(255) DEFAULT '0',
    team_id INTEGER REFERENCES crm_team(id) ON DELETE SET NULL,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    planned_revenue NUMERIC(16,4) DEFAULT 0,
    expected_revenue NUMERIC(16,4) DEFAULT 0,
    color INTEGER DEFAULT 0,
    street VARCHAR(255),
    street2 VARCHAR(255),
    zip VARCHAR(24),
    city VARCHAR(128),
    state_id INTEGER REFERENCES res_country_state(id) ON DELETE SET NULL,
    country_id INTEGER REFERENCES res_country(id) ON DELETE SET NULL,
    phone VARCHAR(64),
    mobile VARCHAR(64),
    email_from VARCHAR(128),
    website VARCHAR(255),
    description TEXT,
    contact_name VARCHAR(255),
    partner_name VARCHAR(255),
    function VARCHAR(255),
    title INTEGER REFERENCES res_partner_title(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_crm_lead_partner ON crm_lead(partner_id);
CREATE INDEX idx_crm_lead_user ON crm_lead(user_id);
CREATE INDEX idx_crm_lead_stage ON crm_lead(stage_id);
CREATE INDEX idx_crm_lead_team ON crm_lead(team_id);
CREATE INDEX idx_crm_lead_type ON crm_lead(type);
CREATE INDEX idx_crm_lead_active ON crm_lead(active) WHERE active = TRUE;
CREATE INDEX idx_crm_lead_date_deadline ON crm_lead(date_deadline);
```

---

## 4. PURCHASE MODULE ERD

### 4.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        PURCHASE MODULE ERD                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │    res_partner      │          │   purchase_order    │                  │
│   │    (Supplier)       │1       * │   (Purchase Order)  │                  │
│   │─────────────────────│◄─────────│─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ name                │          │ name                │                  │
│   │ supplier_rank       │          │ partner_id (FK)     │                  │
│   │ property_supplier_p │          │ user_id (FK)        │                  │
│   │ ayment_term_id      │          │ state               │                  │
│   └─────────────────────┘          │ date_order          │                  │
│                                    │ amount_total        │                  │
│                                    └──────────┬──────────┘                  │
│                                               │                             │
│                                               │ 1:*                         │
│                                               ▼                             │
│                                    ┌─────────────────────┐                  │
│                                    │purchase_order_line  │                  │
│   ┌─────────────────────┐          │─────────────────────│                  │
│   │  purchase_requisit  │          │ id (PK)             │                  │
│   │     ion             │          │ order_id (FK)       │                  │
│   │─────────────────────│          │ product_id (FK)     │                  │
│   │ id (PK)             │          │ product_qty         │                  │
│   │ name                │          │ price_unit          │                  │
│   │ origin              │          │ price_subtotal      │                  │
│   │ state               │          │ date_planned        │                  │
│   │ user_id (FK)        │          └─────────────────────┘                  │
│   └─────────────────────┘                                                   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 purchase_order (Purchase Order Header)

**Table Name:** `purchase_order`
**Purpose:** Purchase order header information
**Estimated Rows:** 10,000 (Year 1), 60,000 (Year 5)

```sql
CREATE TABLE purchase_order (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    origin VARCHAR(255),
    partner_ref VARCHAR(255),
    state VARCHAR(255) DEFAULT 'draft',
    date_order TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    date_approve TIMESTAMP WITHOUT TIME ZONE,
    date_planned TIMESTAMP WITHOUT TIME ZONE,
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    dest_address_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    picking_type_id INTEGER REFERENCES stock_picking_type(id) ON DELETE SET NULL,
    incoterm_id INTEGER REFERENCES account_incoterms(id) ON DELETE SET NULL,
    payment_term_id INTEGER REFERENCES account_payment_term(id) ON DELETE SET NULL,
    fiscal_position_id INTEGER REFERENCES account_fiscal_position(id) ON DELETE SET NULL,
    notes TEXT,
    amount_untaxed NUMERIC(16,4) DEFAULT 0,
    amount_tax NUMERIC(16,4) DEFAULT 0,
    amount_total NUMERIC(16,4) DEFAULT 0,
    currency_rate NUMERIC(16,6) DEFAULT 1,
    invoice_status VARCHAR(255),
    requisition_id INTEGER REFERENCES purchase_requisition(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT unique_purchase_order_name UNIQUE (name, company_id)
);

-- Indexes
CREATE UNIQUE INDEX idx_purchase_order_name ON purchase_order(name);
CREATE INDEX idx_purchase_order_partner ON purchase_order(partner_id);
CREATE INDEX idx_purchase_order_state ON purchase_order(state);
CREATE INDEX idx_purchase_order_date ON purchase_order(date_order);
CREATE INDEX idx_purchase_order_user ON purchase_order(user_id);
CREATE INDEX idx_purchase_order_company ON purchase_order(company_id);
CREATE INDEX idx_purchase_order_invoice ON purchase_order(invoice_status);
```

### 4.3 purchase_order_line (Purchase Order Lines)

**Table Name:** `purchase_order_line`
**Purpose:** Individual line items in purchase orders
**Estimated Rows:** 50,000 (Year 1), 300,000 (Year 5)

```sql
CREATE TABLE purchase_order_line (
    id SERIAL PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES purchase_order(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    sequence INTEGER DEFAULT 10,
    product_qty NUMERIC(16,4) NOT NULL DEFAULT 1,
    product_uom INTEGER REFERENCES uom_uom(id) ON DELETE SET NULL,
    product_id INTEGER REFERENCES product_product(id) ON DELETE SET NULL,
    price_unit NUMERIC(16,4) DEFAULT 0,
    price_subtotal NUMERIC(16,4) DEFAULT 0,
    price_total NUMERIC(16,4) DEFAULT 0,
    price_tax NUMERIC(16,4) DEFAULT 0,
    discount NUMERIC(16,4) DEFAULT 0,
    taxes_id INTEGER REFERENCES account_tax(id) ON DELETE SET NULL,
    date_planned TIMESTAMP WITHOUT TIME ZONE,
    qty_received NUMERIC(16,4) DEFAULT 0,
    qty_received_manual NUMERIC(16,4) DEFAULT 0,
    qty_invoiced NUMERIC(16,4) DEFAULT 0,
    qty_to_invoice NUMERIC(16,4) DEFAULT 0,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    state VARCHAR(255),
    invoice_lines INTEGER REFERENCES account_move_line(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_purchase_order_line_order ON purchase_order_line(order_id);
CREATE INDEX idx_purchase_order_line_product ON purchase_order_line(product_id);
CREATE INDEX idx_purchase_order_line_partner ON purchase_order_line(partner_id);
CREATE INDEX idx_purchase_order_line_company ON purchase_order_line(company_id);
CREATE INDEX idx_purchase_order_line_date ON purchase_order_line(date_planned);
```

---

## 5. INVENTORY MODULE ERD

### 5.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        INVENTORY MODULE ERD                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │   stock_warehouse   │          │   stock_location    │                  │
│   │─────────────────────│          │─────────────────────│                  │
│   │ id (PK)             │1       * │ id (PK)             │                  │
│   │ name                │◄─────────│ name                │                  │
│   │ code                │          │ location_id (FK)    │──┐               │
│   │ company_id (FK)     │          │ warehouse_id (FK)   │  │               │
│   │ partner_id (FK)     │          │ usage               │  │               │
│   └─────────────────────┘          │ scrap_location      │  │               │
│                                    └─────────────────────┘  │               │
│                                                             │               │
│                                    ┌─────────────────────┐  │               │
│   ┌─────────────────────┐          │   stock_picking     │  │               │
│   │   stock_picking_ty  │          │─────────────────────│  │               │
│   │        pe           │1       * │ id (PK)             │  │               │
│   │─────────────────────│◄─────────│ name                │  │               │
│   │ id (PK)             │          │ location_id (FK)    │──┘               │
│   │ name                │          │ location_dest_id(FK)│──┐               │
│   │ warehouse_id (FK)   │          │ state               │  │               │
│   │ code                │          │ scheduled_date      │  │               │
│   └─────────────────────┘          └──────────┬──────────┘  │               │
│                                               │             │               │
│                                               │ 1:*         │               │
│                                               ▼             │               │
│                                    ┌─────────────────────┐  │               │
│                                    │  stock_move         │  │               │
│   ┌─────────────────────┐          │─────────────────────│  │               │
│   │     stock_lot       │1       * │ id (PK)             │  │               │
│   │─────────────────────│◄─────────│ name                │  │               │
│   │ id (PK)             │          │ product_id (FK)     │──┘               │
│   │ name                │          │ product_uom_qty     │                  │
│   │ product_id (FK)     │          │ location_id (FK)    │──┘               │
│   │ company_id (FK)     │          │ location_dest_id(FK)│                  │
│   │ expiration_date     │          │ state               │                  │
│   └─────────────────────┘          └──────────┬──────────┘                  │
│                                               │                             │
│                                               │ 1:*                         │
│                                               ▼                             │
│                                    ┌─────────────────────┐                  │
│                                    │  stock_quant        │                  │
│                                    │─────────────────────│                  │
│                                    │ id (PK)             │                  │
│                                    │ product_id (FK)     │                  │
│                                    │ location_id (FK)    │                  │
│                                    │ lot_id (FK)         │                  │
│                                    │ quantity            │                  │
│                                    │ reserved_quantity   │                  │
│                                    └─────────────────────┘                  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.2 stock_warehouse (Warehouse Master)

**Table Name:** `stock_warehouse`
**Purpose:** Warehouse definitions
**Estimated Rows:** 3-10

```sql
CREATE TABLE stock_warehouse (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    active BOOLEAN DEFAULT TRUE,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    view_location_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    lot_stock_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    wh_input_stock_loc_id INTEGER REFERENCES stock_location(id) ON DELETE CASCADE,
    wh_qc_stock_loc_id INTEGER REFERENCES stock_location(id) ON DELETE CASCADE,
    wh_output_stock_loc_id INTEGER REFERENCES stock_location(id) ON DELETE CASCADE,
    wh_pack_stock_loc_id INTEGER REFERENCES stock_location(id) ON DELETE CASCADE,
    reception_steps VARCHAR(255) DEFAULT 'one_step',
    delivery_steps VARCHAR(255) DEFAULT 'ship_only',
    sequence INTEGER DEFAULT 0,
    buy_to_resupply BOOLEAN DEFAULT TRUE,
    buy_pull_id INTEGER REFERENCES stock_rule(id) ON DELETE SET NULL,
    mto_pull_id INTEGER REFERENCES stock_rule(id) ON DELETE SET NULL,
    pickup_location_id INTEGER REFERENCES stock_location(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_stock_warehouse_company ON stock_warehouse(company_id);
CREATE INDEX idx_stock_warehouse_active ON stock_warehouse(active) WHERE active = TRUE;
```

### 5.3 stock_location (Storage Locations)

**Table Name:** `stock_location`
**Purpose:** Storage locations within warehouses
**Estimated Rows:** 100-500

```sql
CREATE TABLE stock_location (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    complete_name VARCHAR(255),
    active BOOLEAN DEFAULT TRUE,
    usage VARCHAR(255) NOT NULL DEFAULT 'internal',
    location_id INTEGER REFERENCES stock_location(id) ON DELETE CASCADE,
    posz INTEGER DEFAULT 0,
    posx INTEGER DEFAULT 0,
    posy INTEGER DEFAULT 0,
    scrap_location BOOLEAN DEFAULT FALSE,
    return_location BOOLEAN DEFAULT FALSE,
    barcode VARCHAR(32),
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    valuation_in_account_id INTEGER REFERENCES account_account(id) ON DELETE SET NULL,
    valuation_out_account_id INTEGER REFERENCES account_account(id) ON DELETE SET NULL,
    warehouse_id INTEGER REFERENCES stock_warehouse(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_stock_location_parent ON stock_location(location_id);
CREATE INDEX idx_stock_location_warehouse ON stock_location(warehouse_id);
CREATE INDEX idx_stock_location_company ON stock_location(company_id);
CREATE INDEX idx_stock_location_usage ON stock_location(usage);
CREATE INDEX idx_stock_location_barcode ON stock_location(barcode);
```

### 5.4 stock_picking (Stock Picking/Delivery Orders)

**Table Name:** `stock_picking`
**Purpose:** Picking, packing, and delivery operations
**Estimated Rows:** 100,000 (Year 1), 1,000,000 (Year 5)

```sql
CREATE TABLE stock_picking (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    origin VARCHAR(255),
    note TEXT,
    move_type VARCHAR(255) DEFAULT 'direct',
    state VARCHAR(255) DEFAULT 'draft',
    date DATE,
    date_done TIMESTAMP WITHOUT TIME ZONE,
    location_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    location_dest_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    picking_type_id INTEGER NOT NULL REFERENCES stock_picking_type(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    group_id INTEGER REFERENCES procurement_group(id) ON DELETE SET NULL,
    priority VARCHAR(255) DEFAULT '0',
    printed BOOLEAN DEFAULT FALSE,
    is_locked BOOLEAN DEFAULT TRUE,
    immediate_transfer BOOLEAN DEFAULT FALSE,
    sale_id INTEGER REFERENCES sale_order(id) ON DELETE SET NULL,
    purchase_id INTEGER REFERENCES purchase_order(id) ON DELETE SET NULL,
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    scheduled_date TIMESTAMP WITHOUT TIME ZONE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE UNIQUE INDEX idx_stock_picking_name ON stock_picking(name);
CREATE INDEX idx_stock_picking_state ON stock_picking(state);
CREATE INDEX idx_stock_picking_location ON stock_picking(location_id);
CREATE INDEX idx_stock_picking_dest ON stock_picking(location_dest_id);
CREATE INDEX idx_stock_picking_partner ON stock_picking(partner_id);
CREATE INDEX idx_stock_picking_type ON stock_picking(picking_type_id);
CREATE INDEX idx_stock_picking_company ON stock_picking(company_id);
CREATE INDEX idx_stock_picking_scheduled ON stock_picking(scheduled_date);
CREATE INDEX idx_stock_picking_sale ON stock_picking(sale_id);
CREATE INDEX idx_stock_picking_purchase ON stock_picking(purchase_id);
CREATE INDEX idx_stock_picking_user ON stock_picking(user_id);
```

### 5.5 stock_move (Stock Movements)

**Table Name:** `stock_move`
**Purpose:** Individual stock movement transactions
**Estimated Rows:** 500,000 (Year 1), 5,000,000 (Year 5)

```sql
CREATE TABLE stock_move (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    priority VARCHAR(255) DEFAULT '0',
    state VARCHAR(255) DEFAULT 'draft',
    date DATE,
    date_deadline TIMESTAMP WITHOUT TIME ZONE,
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
    product_uom_qty NUMERIC(16,4) DEFAULT 0,
    product_uom INTEGER NOT NULL REFERENCES uom_uom(id) ON DELETE CASCADE,
    product_qty NUMERIC(16,4) DEFAULT 0,
    product_tmpl_id INTEGER REFERENCES product_template(id) ON DELETE CASCADE,
    location_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    location_dest_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    picking_id INTEGER REFERENCES stock_picking(id) ON DELETE CASCADE,
    note TEXT,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    picking_type_id INTEGER REFERENCES stock_picking_type(id) ON DELETE CASCADE,
    origin VARCHAR(255),
    group_id INTEGER REFERENCES procurement_group(id) ON DELETE SET NULL,
    rule_id INTEGER REFERENCES stock_rule(id) ON DELETE SET NULL,
    propagate_cancel BOOLEAN DEFAULT TRUE,
    delay_alert_date TIMESTAMP WITHOUT TIME ZONE,
    quantity_done NUMERIC(16,4) DEFAULT 0,
    sale_line_id INTEGER REFERENCES sale_order_line(id) ON DELETE SET NULL,
    purchase_line_id INTEGER REFERENCES purchase_order_line(id) ON DELETE SET NULL,
    reference VARCHAR(255),
    reservation_date DATE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_stock_move_picking ON stock_move(picking_id);
CREATE INDEX idx_stock_move_product ON stock_move(product_id);
CREATE INDEX idx_stock_move_location ON stock_move(location_id);
CREATE INDEX idx_stock_move_location_dest ON stock_move(location_dest_id);
CREATE INDEX idx_stock_move_state ON stock_move(state);
CREATE INDEX idx_stock_move_company ON stock_move(company_id);
CREATE INDEX idx_stock_move_date ON stock_move(date);
CREATE INDEX idx_stock_move_partner ON stock_move(partner_id);
CREATE INDEX idx_stock_move_sale_line ON stock_move(sale_line_id);
CREATE INDEX idx_stock_move_purchase_line ON stock_move(purchase_line_id);
```

### 5.6 stock_lot (Lot/Serial Numbers)

**Table Name:** `stock_lot`
**Purpose:** Lot and serial number tracking for products
**Estimated Rows:** 50,000 (Year 1), 300,000 (Year 5)

```sql
CREATE TABLE stock_lot (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    ref VARCHAR(255),
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    expiration_date DATE,
    use_date DATE,
    removal_date DATE,
    alert_date DATE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT unique_lot_product_company UNIQUE (name, product_id, company_id)
);

-- Indexes
CREATE INDEX idx_stock_lot_product ON stock_lot(product_id);
CREATE INDEX idx_stock_lot_company ON stock_lot(company_id);
CREATE INDEX idx_stock_lot_expiration ON stock_lot(expiration_date);
CREATE INDEX idx_stock_lot_name ON stock_lot(name);
```

### 5.7 stock_quant (Current Stock Quantities)

**Table Name:** `stock_quant`
**Purpose:** Current stock quantities by location and lot
**Estimated Rows:** 10,000-50,000

```sql
CREATE TABLE stock_quant (
    id SERIAL PRIMARY KEY,
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    location_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    lot_id INTEGER REFERENCES stock_lot(id) ON DELETE CASCADE,
    package_id INTEGER REFERENCES stock_quant_package(id) ON DELETE CASCADE,
    owner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    quantity NUMERIC(16,4) DEFAULT 0,
    reserved_quantity NUMERIC(16,4) DEFAULT 0,
    in_date TIMESTAMP WITHOUT TIME ZONE,
    tracking VARCHAR(255),
    on_hand BOOLEAN DEFAULT FALSE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT unique_quant UNIQUE (product_id, location_id, lot_id, package_id, owner_id)
);

-- Indexes
CREATE INDEX idx_stock_quant_product ON stock_quant(product_id);
CREATE INDEX idx_stock_quant_location ON stock_quant(location_id);
CREATE INDEX idx_stock_quant_lot ON stock_quant(lot_id);
CREATE INDEX idx_stock_quant_company ON stock_quant(company_id);
CREATE INDEX idx_stock_quant_in_date ON stock_quant(in_date);
```

---

## 6. MANUFACTURING MODULE ERD

### 6.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      MANUFACTURING MODULE ERD                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │      mrp_bom        │          │   mrp_production    │                  │
│   │   (Bill of Material)│1       * │  (Manufacturing     │                  │
│   │─────────────────────│◄─────────│       Order)        │                  │
│   │ id (PK)             │          │─────────────────────│                  │
│   │ product_tmpl_id(FK) │          │ id (PK)             │                  │
│   │ product_qty         │          │ name                │                  │
│   │ product_uom_id(FK)  │          │ product_id (FK)     │                  │
│   │ company_id (FK)     │          │ product_qty         │                  │
│   │ ready_to_produce    │          │ state               │                  │
│   └──────────┬──────────┘          │ date_planned_start  │                  │
│              │                     │ date_finished       │                  │
│              │ 1:*                 │ workcenter_id (FK)  │                  │
│              ▼                     └──────────┬──────────┘                  │
│   ┌─────────────────────┐                     │                             │
│   │    mrp_bom_line     │                     │ 1:*                         │
│   │─────────────────────│                     ▼                             │
│   │ id (PK)             │          ┌─────────────────────┐                  │
│   │ bom_id (FK)         │          │   mrp_workorder     │                  │
│   │ product_id (FK)     │          │─────────────────────│                  │
│   │ product_qty         │          │ id (PK)             │                  │
│   │ product_uom_id(FK)  │          │ name                │                  │
│   └─────────────────────┘          │ workcenter_id (FK)  │                  │
│                                    │ production_id (FK)  │                  │
│   ┌─────────────────────┐          │ state               │                  │
│   │   mrp_workcenter    │          │ date_planned_start  │                  │
│   │─────────────────────│1       * │ duration_expected   │                  │
│   │ id (PK)             │◄─────────│ duration            │                  │
│   │ name                │          └─────────────────────┘                  │
│   │ code                │                                                   │
│   │ company_id (FK)     │                                                   │
│   └─────────────────────┘                                                   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.2 mrp_bom (Bill of Materials)

**Table Name:** `mrp_bom`
**Purpose:** Product manufacturing recipes
**Estimated Rows:** 200-1,000

```sql
CREATE TABLE mrp_bom (
    id SERIAL PRIMARY KEY,
    product_tmpl_id INTEGER NOT NULL REFERENCES product_template(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES product_product(id) ON DELETE CASCADE,
    product_qty NUMERIC(16,4) DEFAULT 1,
    product_uom_id INTEGER NOT NULL REFERENCES uom_uom(id) ON DELETE CASCADE,
    sequence INTEGER DEFAULT 1,
    code VARCHAR(64),
    active BOOLEAN DEFAULT TRUE,
    type VARCHAR(255) DEFAULT 'normal',
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    ready_to_produce VARCHAR(255) DEFAULT 'all_available',
    picking_type_id INTEGER REFERENCES stock_picking_type(id) ON DELETE SET NULL,
    consumption VARCHAR(255) DEFAULT 'flexible',
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_mrp_bom_product_tmpl ON mrp_bom(product_tmpl_id);
CREATE INDEX idx_mrp_bom_product ON mrp_bom(product_id);
CREATE INDEX idx_mrp_bom_company ON mrp_bom(company_id);
CREATE INDEX idx_mrp_bom_active ON mrp_bom(active) WHERE active = TRUE;
```

### 6.3 mrp_bom_line (BOM Components)

**Table Name:** `mrp_bom_line`
**Purpose:** Individual components in BOMs
**Estimated Rows:** 1,000-5,000

```sql
CREATE TABLE mrp_bom_line (
    id SERIAL PRIMARY KEY,
    bom_id INTEGER NOT NULL REFERENCES mrp_bom(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
    product_qty NUMERIC(16,4) DEFAULT 1,
    product_uom_id INTEGER NOT NULL REFERENCES uom_uom(id) ON DELETE CASCADE,
    sequence INTEGER DEFAULT 1,
    manual_consumption BOOLEAN DEFAULT FALSE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_mrp_bom_line_bom ON mrp_bom_line(bom_id);
CREATE INDEX idx_mrp_bom_line_product ON mrp_bom_line(product_id);
```

### 6.4 mrp_production (Manufacturing Orders)

**Table Name:** `mrp_production`
**Purpose:** Manufacturing order headers
**Estimated Rows:** 5,000 (Year 1), 30,000 (Year 5)

```sql
CREATE TABLE mrp_production (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    priority VARCHAR(255) DEFAULT '0',
    backorder_sequence INTEGER DEFAULT 0,
    origin VARCHAR(255),
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
    product_tmpl_id INTEGER REFERENCES product_template(id) ON DELETE CASCADE,
    product_qty NUMERIC(16,4) NOT NULL DEFAULT 1,
    product_uom_id INTEGER NOT NULL REFERENCES uom_uom(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    bom_id INTEGER REFERENCES mrp_bom(id) ON DELETE SET NULL,
    state VARCHAR(255) DEFAULT 'draft',
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    location_src_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    location_dest_id INTEGER NOT NULL REFERENCES stock_location(id) ON DELETE CASCADE,
    location_final_id INTEGER REFERENCES stock_location(id) ON DELETE CASCADE,
    date_planned_start TIMESTAMP WITHOUT TIME ZONE,
    date_planned_finished TIMESTAMP WITHOUT TIME ZONE,
    date_deadline TIMESTAMP WITHOUT TIME ZONE,
    date_start TIMESTAMP WITHOUT TIME ZONE,
    date_finished TIMESTAMP WITHOUT TIME ZONE,
    delay_alert_date TIMESTAMP WITHOUT TIME ZONE,
    procurement_group_id INTEGER REFERENCES procurement_group(id) ON DELETE SET NULL,
    reservation_state VARCHAR(255),
    workorder_id INTEGER REFERENCES mrp_workorder(id) ON DELETE SET NULL,
    picking_type_id INTEGER REFERENCES stock_picking_type(id) ON DELETE SET NULL,
    is_locked BOOLEAN DEFAULT TRUE,
    is_planned BOOLEAN DEFAULT FALSE,
    allow_workorder_dependencies BOOLEAN DEFAULT FALSE,
    consumption VARCHAR(255),
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE UNIQUE INDEX idx_mrp_production_name ON mrp_production(name);
CREATE INDEX idx_mrp_production_product ON mrp_production(product_id);
CREATE INDEX idx_mrp_production_state ON mrp_production(state);
CREATE INDEX idx_mrp_production_company ON mrp_production(company_id);
CREATE INDEX idx_mrp_production_bom ON mrp_production(bom_id);
CREATE INDEX idx_mrp_production_planned ON mrp_production(date_planned_start);
CREATE INDEX idx_mrp_production_user ON mrp_production(user_id);
```

### 6.5 mrp_workorder (Work Orders)

**Table Name:** `mrp_workorder`
**Purpose:** Individual work orders for manufacturing operations
**Estimated Rows:** 10,000 (Year 1), 60,000 (Year 5)

```sql
CREATE TABLE mrp_workorder (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    workcenter_id INTEGER NOT NULL REFERENCES mrp_workcenter(id) ON DELETE CASCADE,
    production_id INTEGER NOT NULL REFERENCES mrp_production(id) ON DELETE CASCADE,
    operation_id INTEGER REFERENCES mrp_routing_workcenter(id) ON DELETE SET NULL,
    state VARCHAR(255) DEFAULT 'pending',
    date_start TIMESTAMP WITHOUT TIME ZONE,
    date_finished TIMESTAMP WITHOUT TIME ZONE,
    date_planned_start TIMESTAMP WITHOUT TIME ZONE,
    date_planned_finished TIMESTAMP WITHOUT TIME ZONE,
    duration_expected NUMERIC(16,4) DEFAULT 0,
    duration NUMERIC(16,4) DEFAULT 0,
    delay VARCHAR(255),
    qty_production NUMERIC(16,4) DEFAULT 0,
    qty_producing NUMERIC(16,4) DEFAULT 0,
    qty_produced NUMERIC(16,4) DEFAULT 0,
    is_user_working BOOLEAN DEFAULT FALSE,
    working_user_ids INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    production_bom_id INTEGER REFERENCES mrp_bom(id) ON DELETE SET NULL,
    productivity_ids INTEGER REFERENCES mrp_workcenter_productivity(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_mrp_workorder_production ON mrp_workorder(production_id);
CREATE INDEX idx_mrp_workorder_workcenter ON mrp_workorder(workcenter_id);
CREATE INDEX idx_mrp_workorder_state ON mrp_workorder(state);
CREATE INDEX idx_mrp_workorder_company ON mrp_workorder(company_id);
CREATE INDEX idx_mrp_workorder_planned ON mrp_workorder(date_planned_start);
```

### 6.6 mrp_workcenter (Work Centers)

**Table Name:** `mrp_workcenter`
**Purpose:** Manufacturing work center definitions
**Estimated Rows:** 5-20

```sql
CREATE TABLE mrp_workcenter (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    code VARCHAR(64),
    note TEXT,
    capacity NUMERIC(16,4) DEFAULT 1,
    sequence INTEGER DEFAULT 1,
    color INTEGER DEFAULT 0,
    time_start NUMERIC(16,4) DEFAULT 0,
    time_stop NUMERIC(16,4) DEFAULT 0,
    oee_target NUMERIC(16,4) DEFAULT 90,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    working_state VARCHAR(255),
    resource_id INTEGER NOT NULL REFERENCES resource_resource(id) ON DELETE CASCADE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_mrp_workcenter_company ON mrp_workcenter(company_id);
CREATE INDEX idx_mrp_workcenter_resource ON mrp_workcenter(resource_id);
```

---

## 7. ACCOUNTING MODULE ERD

### 7.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       ACCOUNTING MODULE ERD                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │   account_account   │          │    account_move     │                  │
│   │   (Chart of Accounts│1       * │   (Journal Entries) │                  │
│   │─────────────────────│◄─────────│─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ name                │          │ name                │                  │
│   │ code                │          │ state               │                  │
│   │ account_type        │          │ date                │                  │
│   │ company_id (FK)     │          │ journal_id (FK)     │                  │
│   └─────────────────────┘          │ company_id (FK)     │                  │
│                                    │ amount_total        │                  │
│   ┌─────────────────────┐          └──────────┬──────────┘                  │
│   │   account_journal   │                     │                             │
│   │─────────────────────│                     │ 1:*                         │
│   │ id (PK)             │                     ▼                             │
│   │ name                │          ┌─────────────────────┐                  │
│   │ code                │          │  account_move_line  │                  │
│   │ type                │          │─────────────────────│                  │
│   │ company_id (FK)     │          │ id (PK)             │                  │
│   └─────────────────────┘          │ move_id (FK)        │                  │
│                                    │ account_id (FK)     │──┐               │
│   ┌─────────────────────┐          │ partner_id (FK)     │  │               │
│   │  account_payment    │          │ debit               │  │               │
│   │─────────────────────│          │ credit              │  │               │
│   │ id (PK)             │          │ balance             │  │               │
│   │ move_id (FK)        │          │ currency_id (FK)    │  │               │
│   │ amount              │          └─────────────────────┘  │               │
│   │ payment_type        │                                   │               │
│   │ partner_id (FK)     │◄──────────────────────────────────┘               │
│   └─────────────────────┘                                                   │
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │account_bank_stateme │          │account_bank_stateme │                  │
│   │       nt            │1       * │    nt_line          │                  │
│   │─────────────────────│◄─────────│─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ name                │          │ statement_id (FK)   │                  │
│   │ journal_id (FK)     │          │ payment_ref         │                  │
│   │ balance_start       │          │ amount              │                  │
│   │ balance_end_real    │          │ date                │                  │
│   └─────────────────────┘          └─────────────────────┘                  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 7.2 account_account (Chart of Accounts)

**Table Name:** `account_account`
**Purpose:** General ledger accounts
**Estimated Rows:** 500-1,000

```sql
CREATE TABLE account_account (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    code VARCHAR(64) NOT NULL,
    deprecated BOOLEAN DEFAULT FALSE,
    used BOOLEAN DEFAULT FALSE,
    account_type VARCHAR(255) NOT NULL,
    note TEXT,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    CONSTRAINT unique_account_code_company UNIQUE (code, company_id)
);

-- Indexes
CREATE INDEX idx_account_account_code ON account_account(code);
CREATE INDEX idx_account_account_company ON account_account(company_id);
CREATE INDEX idx_account_account_type ON account_account(account_type);
```

### 7.3 account_move (Journal Entries)

**Table Name:** `account_move`
**Purpose:** Accounting journal entry headers
**Estimated Rows:** 200,000 (Year 1), 2,000,000 (Year 5)

```sql
CREATE TABLE account_move (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    ref VARCHAR(255),
    state VARCHAR(255) DEFAULT 'draft',
    move_type VARCHAR(255),
    to_check BOOLEAN DEFAULT FALSE,
    journal_id INTEGER NOT NULL REFERENCES account_journal(id) ON DELETE CASCADE,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    company_currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    commercial_partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    amount_untaxed NUMERIC(16,4) DEFAULT 0,
    amount_tax NUMERIC(16,4) DEFAULT 0,
    amount_total NUMERIC(16,4) DEFAULT 0,
    amount_residual NUMERIC(16,4) DEFAULT 0,
    amount_untaxed_signed NUMERIC(16,4) DEFAULT 0,
    amount_tax_signed NUMERIC(16,4) DEFAULT 0,
    amount_total_signed NUMERIC(16,4) DEFAULT 0,
    amount_residual_signed NUMERIC(16,4) DEFAULT 0,
    payment_state VARCHAR(255),
    invoice_payment_term_id INTEGER REFERENCES account_payment_term(id) ON DELETE SET NULL,
    invoice_partner_display_name VARCHAR(255),
    invoice_origin VARCHAR(255),
    date DATE NOT NULL,
    invoice_date DATE,
    invoice_date_due DATE,
    narration TEXT,
    reversed_entry_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_account_move_name ON account_move(name);
CREATE INDEX idx_account_move_state ON account_move(state);
CREATE INDEX idx_account_move_journal ON account_move(journal_id);
CREATE INDEX idx_account_move_company ON account_move(company_id);
CREATE INDEX idx_account_move_partner ON account_move(partner_id);
CREATE INDEX idx_account_move_date ON account_move(date);
CREATE INDEX idx_account_move_invoice_date ON account_move(invoice_date);
CREATE INDEX idx_account_move_due_date ON account_move(invoice_date_due);
CREATE INDEX idx_account_move_type ON account_move(move_type);
CREATE INDEX idx_account_move_payment ON account_move(payment_state);
```

### 7.4 account_move_line (Journal Entry Lines)

**Table Name:** `account_move_line`
**Purpose:** Individual journal entry lines
**Estimated Rows:** 1,000,000 (Year 1), 10,000,000 (Year 5)

```sql
CREATE TABLE account_move_line (
    id SERIAL PRIMARY KEY,
    move_id INTEGER NOT NULL REFERENCES account_move(id) ON DELETE CASCADE,
    move_name VARCHAR(255),
    date DATE NOT NULL,
    ref VARCHAR(255),
    parent_state VARCHAR(255),
    journal_id INTEGER NOT NULL REFERENCES account_journal(id) ON DELETE CASCADE,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    company_currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    account_id INTEGER NOT NULL REFERENCES account_account(id) ON DELETE CASCADE,
    account_root_id INTEGER REFERENCES account_account(id) ON DELETE SET NULL,
    sequence INTEGER DEFAULT 10,
    name TEXT,
    quantity NUMERIC(16,4) DEFAULT 1,
    price_unit NUMERIC(16,4) DEFAULT 0,
    discount NUMERIC(16,4) DEFAULT 0,
    debit NUMERIC(16,4) DEFAULT 0,
    credit NUMERIC(16,4) DEFAULT 0,
    balance NUMERIC(16,4) DEFAULT 0,
    amount_currency NUMERIC(16,4) DEFAULT 0,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    amount_residual NUMERIC(16,4) DEFAULT 0,
    amount_residual_currency NUMERIC(16,4) DEFAULT 0,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    product_uom_id INTEGER REFERENCES uom_uom(id) ON DELETE SET NULL,
    product_id INTEGER REFERENCES product_product(id) ON DELETE CASCADE,
    reconciled BOOLEAN DEFAULT FALSE,
    matching_number VARCHAR(255),
    full_reconcile_id INTEGER REFERENCES account_full_reconcile(id) ON DELETE SET NULL,
    tax_line_id INTEGER REFERENCES account_tax(id) ON DELETE SET NULL,
    tax_group_id INTEGER REFERENCES account_tax_group(id) ON DELETE SET NULL,
    tax_base_amount NUMERIC(16,4) DEFAULT 0,
    is_rounding_line BOOLEAN DEFAULT FALSE,
    exclude_from_invoice_tab BOOLEAN DEFAULT FALSE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_account_move_line_move ON account_move_line(move_id);
CREATE INDEX idx_account_move_line_account ON account_move_line(account_id);
CREATE INDEX idx_account_move_line_partner ON account_move_line(partner_id);
CREATE INDEX idx_account_move_line_date ON account_move_line(date);
CREATE INDEX idx_account_move_line_company ON account_move_line(company_id);
CREATE INDEX idx_account_move_line_journal ON account_move_line(journal_id);
CREATE INDEX idx_account_move_line_product ON account_move_line(product_id);
CREATE INDEX idx_account_move_line_reconciled ON account_move_line(reconciled);
CREATE INDEX idx_account_move_line_reconcile ON account_move_line(full_reconcile_id);
CREATE INDEX idx_account_move_line_amount_residual ON account_move_line(amount_residual) 
    WHERE reconciled = FALSE;
```

### 7.5 account_payment (Payments)

**Table Name:** `account_payment`
**Purpose:** Customer and supplier payments
**Estimated Rows:** 100,000 (Year 1), 1,000,000 (Year 5)

```sql
CREATE TABLE account_payment (
    id SERIAL PRIMARY KEY,
    move_id INTEGER REFERENCES account_move(id) ON DELETE CASCADE,
    is_reconciled BOOLEAN DEFAULT FALSE,
    is_matched BOOLEAN DEFAULT FALSE,
    is_internal_transfer BOOLEAN DEFAULT FALSE,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    amount NUMERIC(16,4) DEFAULT 0,
    payment_type VARCHAR(255),
    partner_type VARCHAR(255),
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    date DATE,
    payment_reference VARCHAR(255),
    payment_method_id INTEGER REFERENCES account_payment_method(id) ON DELETE CASCADE,
    destination_account_id INTEGER REFERENCES account_account(id) ON DELETE CASCADE,
    destination_journal_id INTEGER REFERENCES account_journal(id) ON DELETE SET NULL,
    write_off_amount NUMERIC(16,4) DEFAULT 0,
    write_off_account_id INTEGER REFERENCES account_account(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_account_payment_move ON account_payment(move_id);
CREATE INDEX idx_account_payment_partner ON account_payment(partner_id);
CREATE INDEX idx_account_payment_date ON account_payment(date);
CREATE INDEX idx_account_payment_type ON account_payment(payment_type);
```

### 7.6 account_bank_statement (Bank Statements)

**Table Name:** `account_bank_statement`
**Purpose:** Bank statement headers
**Estimated Rows:** 5,000 (Year 1), 30,000 (Year 5)

```sql
CREATE TABLE account_bank_statement (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    reference VARCHAR(255),
    date DATE,
    balance_start NUMERIC(16,4) DEFAULT 0,
    balance_end NUMERIC(16,4) DEFAULT 0,
    balance_end_real NUMERIC(16,4) DEFAULT 0,
    total_entry_encoding NUMERIC(16,4) DEFAULT 0,
    is_complete BOOLEAN DEFAULT FALSE,
    is_validated BOOLEAN DEFAULT FALSE,
    journal_id INTEGER NOT NULL REFERENCES account_journal(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_account_bank_statement_journal ON account_bank_statement(journal_id);
CREATE INDEX idx_account_bank_statement_date ON account_bank_statement(date);
CREATE INDEX idx_account_bank_statement_company ON account_bank_statement(company_id);
```

### 7.7 account_bank_statement_line (Statement Lines)

**Table Name:** `account_bank_statement_line`
**Purpose:** Individual bank statement lines
**Estimated Rows:** 50,000 (Year 1), 500,000 (Year 5)

```sql
CREATE TABLE account_bank_statement_line (
    id SERIAL PRIMARY KEY,
    statement_id INTEGER NOT NULL REFERENCES account_bank_statement(id) ON DELETE CASCADE,
    sequence INTEGER DEFAULT 1,
    payment_ref TEXT,
    ref VARCHAR(255),
    narration TEXT,
    amount NUMERIC(16,4) DEFAULT 0,
    amount_currency NUMERIC(16,4) DEFAULT 0,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE CASCADE,
    transaction_type VARCHAR(255),
    journal_id INTEGER NOT NULL REFERENCES account_journal(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    date DATE,
    internal_index VARCHAR(255),
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_account_bank_statement_line_statement ON account_bank_statement_line(statement_id);
CREATE INDEX idx_account_bank_statement_line_partner ON account_bank_statement_line(partner_id);
CREATE INDEX idx_account_bank_statement_line_date ON account_bank_statement_line(date);
CREATE INDEX idx_account_bank_statement_line_company ON account_bank_statement_line(company_id);
```

---

## 8. CUSTOM MODULE ERDS

### 8.1 LC Management Module

#### 8.1.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      LC MANAGEMENT MODULE ERD                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │   lc_management     │          │   lc_amendment      │                  │
│   │─────────────────────│1       * │─────────────────────│                  │
│   │ id (PK)             │◄─────────│ id (PK)             │                  │
│   │ name (LC Number)    │          │ lc_id (FK)          │                  │
│   │ partner_id (FK)     │          │ amendment_type      │                  │
│   │ lc_type             │          │ old_value           │                  │
│   │ lc_value            │          │ new_value           │                  │
│   │ currency_id (FK)    │          │ amendment_date      │                  │
│   │ state               │          │ bank_charge         │                  │
│   │ opening_date        │          └─────────────────────┘                  │
│   │ expiry_date         │                                                   │
│   │ shipment_date       │          ┌─────────────────────┐                  │
│   │ issuing_bank_id(FK) │1       * │   lc_document       │                  │
│   │ advising_bank_id(FK)│◄─────────│─────────────────────│                  │
│   │ incoterm            │          │ id (PK)             │                  │
│   │ exchange_rate_open  │          │ lc_id (FK)          │                  │
│   │ exchange_rate_settl │          │ document_type       │                  │
│   └──────────┬──────────┘          │ document_name       │                  │
│              │                     │ file_data           │                  │
│              │ 1:*                 │ upload_date         │                  │
│              ▼                     └─────────────────────┘                  │
│   ┌─────────────────────┐                                                   │
│   │   lc_cost_line      │          ┌─────────────────────┐                  │
│   │─────────────────────│          │   lc_bank_charges   │                  │
│   │ id (PK)             │          │─────────────────────│                  │
│   │ lc_id (FK)          │          │ id (PK)             │                  │
│   │ cost_type           │          │ lc_id (FK)          │                  │
│   │ amount              │          │ charge_type         │                  │
│   │ currency_id (FK)    │          │ amount              │                  │
│   │ exchange_rate       │          │ charge_date         │                  │
│   │ amount_bdt          │          │ bank_reference      │                  │
│   └─────────────────────┘          └─────────────────────┘                  │
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │     lc_alert        │          │   purchase_order    │                  │
│   │─────────────────────│          │─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ lc_id (FK)          │          │ lc_id (FK)          │                  │
│   │ alert_type          │          │ name                │                  │
│   │ alert_date          │          │ partner_id          │                  │
│   │ alert_message       │          │ amount_total        │                  │
│   │ is_resolved         │          └─────────────────────┘                  │
│   └─────────────────────┘                                                   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 8.1.2 lc_management (Main LC Table)

**Table Name:** `lc_management`
**Purpose:** Primary Letter of Credit master data
**Estimated Rows:** 500 (Year 1), 3,000 (Year 5)

```sql
CREATE TABLE lc_management (
    id SERIAL PRIMARY KEY,
    
    -- LC Identification
    name VARCHAR(64) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- LC Type and Status
    lc_type VARCHAR(20) NOT NULL DEFAULT 'sight',
    state VARCHAR(30) NOT NULL DEFAULT 'draft',
    
    -- Financial Information
    lc_value NUMERIC(16,4) NOT NULL DEFAULT 0,
    lc_value_bdt NUMERIC(16,4) DEFAULT 0,
    currency_id INTEGER NOT NULL REFERENCES res_currency(id) ON DELETE RESTRICT,
    bdt_currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    exchange_rate_opening NUMERIC(12,6) DEFAULT 0,
    exchange_rate_settlement NUMERIC(12,6) DEFAULT 0,
    exchange_rate_customs NUMERIC(12,6) DEFAULT 0,
    
    -- Parties
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE RESTRICT,
    issuing_bank_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE RESTRICT,
    advising_bank_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    
    -- Dates
    application_date DATE NOT NULL DEFAULT CURRENT_DATE,
    opening_date DATE,
    expiry_date DATE NOT NULL,
    latest_shipment_date DATE,
    actual_shipment_date DATE,
    expected_arrival_date DATE,
    actual_arrival_date DATE,
    payment_due_date DATE,
    
    -- Shipping Information
    incoterm VARCHAR(10) DEFAULT 'fob',
    port_of_loading VARCHAR(100),
    port_of_discharge VARCHAR(100) DEFAULT 'Chittagong, Bangladesh',
    country_of_origin INTEGER REFERENCES res_country(id) ON DELETE SET NULL,
    
    -- Shipment Terms
    partial_shipment VARCHAR(20) DEFAULT 'allowed',
    transhipment VARCHAR(20) DEFAULT 'allowed',
    usance_days INTEGER DEFAULT 0,
    
    -- Linked Documents
    purchase_order_id INTEGER REFERENCES purchase_order(id) ON DELETE SET NULL,
    landed_cost_id INTEGER REFERENCES landing_cost(id) ON DELETE SET NULL,
    
    -- Approval Workflow
    requested_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    requested_date TIMESTAMP WITHOUT TIME ZONE,
    pm_approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    pm_approved_date TIMESTAMP WITHOUT TIME ZONE,
    fd_approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    fd_approved_date TIMESTAMP WITHOUT TIME ZONE,
    md_approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    md_approved_date TIMESTAMP WITHOUT TIME ZONE,
    
    -- Bank Information
    lc_margin_percentage NUMERIC(5,2) DEFAULT 0,
    lc_margin_amount NUMERIC(16,4) DEFAULT 0,
    swift_code VARCHAR(20),
    
    -- Totals and Calculations
    total_bank_charges NUMERIC(16,4) DEFAULT 0,
    total_landed_cost NUMERIC(16,4) DEFAULT 0,
    
    -- Notes
    purpose TEXT,
    remarks TEXT,
    cancellation_reason TEXT,
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_lc_number_company UNIQUE (name, company_id),
    CONSTRAINT check_lc_value_positive CHECK (lc_value > 0),
    CONSTRAINT check_expiry_after_opening CHECK (expiry_date >= opening_date),
    CONSTRAINT check_usance_days CHECK (usance_days >= 0)
);

-- Indexes
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_partner ON lc_management(partner_id);
CREATE INDEX idx_lc_management_issuing_bank ON lc_management(issuing_bank_id);
CREATE INDEX idx_lc_management_currency ON lc_management(currency_id);
CREATE INDEX idx_lc_management_company ON lc_management(company_id);
CREATE INDEX idx_lc_management_expiry ON lc_management(expiry_date);
CREATE INDEX idx_lc_management_opening ON lc_management(opening_date);
CREATE INDEX idx_lc_management_dates ON lc_management(opening_date, expiry_date);
CREATE INDEX idx_lc_management_expiring ON lc_management(expiry_date) 
    WHERE state IN ('opened', 'submitted', 'shipped');
CREATE INDEX idx_lc_management_po ON lc_management(purchase_order_id);

-- Comments
COMMENT ON TABLE lc_management IS 'Letter of Credit master table for import operations';
COMMENT ON COLUMN lc_management.lc_type IS 'LC Type: sight, usance_30, usance_60, usance_90, deferred, revolving';
COMMENT ON COLUMN lc_management.state IS 'State: draft, submitted, pm_approved, fd_approved, md_approved, bank_submitted, opened, shipped, docs_received, accepted, settled, closed, cancelled';
COMMENT ON COLUMN lc_management.exchange_rate_opening IS 'Exchange rate at LC opening date';
COMMENT ON COLUMN lc_management.exchange_rate_settlement IS 'Exchange rate at payment settlement';
```

#### 8.1.3 lc_amendment (LC Amendments)

**Table Name:** `lc_amendment`
**Purpose:** LC amendment tracking
**Estimated Rows:** 100 (Year 1), 600 (Year 5)

```sql
CREATE TABLE lc_amendment (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    lc_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Amendment Details
    amendment_number VARCHAR(20) NOT NULL,
    amendment_date DATE NOT NULL DEFAULT CURRENT_DATE,
    amendment_type VARCHAR(50) NOT NULL,
    
    -- Value Changes
    old_lc_value NUMERIC(16,4),
    new_lc_value NUMERIC(16,4),
    old_expiry_date DATE,
    new_expiry_date DATE,
    old_shipment_date DATE,
    new_shipment_date DATE,
    old_usance_days INTEGER,
    new_usance_days INTEGER,
    
    -- Amendment Reason
    reason TEXT NOT NULL,
    description TEXT,
    
    -- Bank Charges
    bank_charge_amount NUMERIC(16,4) DEFAULT 0,
    bank_charge_currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    
    -- Approval
    requested_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_date TIMESTAMP WITHOUT TIME ZONE,
    
    -- Status
    state VARCHAR(30) DEFAULT 'draft',
    bank_reference VARCHAR(100),
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_amendment_number_lc UNIQUE (amendment_number, lc_id),
    CONSTRAINT check_amendment_value CHECK (new_lc_value > 0),
    CONSTRAINT check_old_new_values CHECK (
        (old_lc_value IS NOT NULL AND new_lc_value IS NOT NULL) OR
        (old_expiry_date IS NOT NULL AND new_expiry_date IS NOT NULL) OR
        (old_shipment_date IS NOT NULL AND new_shipment_date IS NOT NULL)
    )
);

-- Indexes
CREATE INDEX idx_lc_amendment_lc ON lc_amendment(lc_id);
CREATE INDEX idx_lc_amendment_date ON lc_amendment(amendment_date);
CREATE INDEX idx_lc_amendment_state ON lc_amendment(state);
CREATE INDEX idx_lc_amendment_company ON lc_amendment(company_id);

-- Comments
COMMENT ON TABLE lc_amendment IS 'Tracks all amendments made to Letters of Credit';
COMMENT ON COLUMN lc_amendment.amendment_type IS 'Type: amount_increase, amount_decrease, expiry_extension, shipment_extension, terms_change';
```

#### 8.1.4 lc_document (LC Documents)

**Table Name:** `lc_document`
**Purpose:** Document storage for LC files
**Estimated Rows:** 2,000 (Year 1), 12,000 (Year 5)

```sql
CREATE TABLE lc_document (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    lc_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Document Details
    document_type VARCHAR(50) NOT NULL,
    document_name VARCHAR(255) NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    file_data BYTEA NOT NULL,
    file_size INTEGER NOT NULL,
    mime_type VARCHAR(100) DEFAULT 'application/pdf',
    
    -- Document Status
    is_received BOOLEAN DEFAULT FALSE,
    received_date DATE,
    verified_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    verified_date TIMESTAMP WITHOUT TIME ZONE,
    verification_status VARCHAR(30) DEFAULT 'pending',
    remarks TEXT,
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_lc_document_lc ON lc_document(lc_id);
CREATE INDEX idx_lc_document_type ON lc_document(document_type);
CREATE INDEX idx_lc_document_status ON lc_document(verification_status);
CREATE INDEX idx_lc_document_company ON lc_document(company_id);

-- Comments
COMMENT ON TABLE lc_document IS 'Stores all documents related to LC processing';
COMMENT ON COLUMN lc_document.document_type IS 'Document type: lc_application, lc_opening_confirmation, bill_of_lading, commercial_invoice, packing_list, certificate_of_origin, insurance_certificate, inspection_certificate, gsp_certificate, bank_advice';
```

#### 8.1.5 lc_bank_charges (Bank Charges)

**Table Name:** `lc_bank_charges`
**Purpose:** LC bank charge tracking
**Estimated Rows:** 2,000 (Year 1), 12,000 (Year 5)

```sql
CREATE TABLE lc_bank_charges (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    lc_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Charge Details
    charge_type VARCHAR(50) NOT NULL,
    charge_description VARCHAR(255),
    charge_date DATE NOT NULL DEFAULT CURRENT_DATE,
    
    -- Amounts
    amount NUMERIC(16,4) NOT NULL DEFAULT 0,
    currency_id INTEGER NOT NULL REFERENCES res_currency(id) ON DELETE RESTRICT,
    exchange_rate NUMERIC(12,6) DEFAULT 1,
    amount_bdt NUMERIC(16,4) DEFAULT 0,
    
    -- Bank Reference
    bank_reference VARCHAR(100),
    debit_advice_number VARCHAR(50),
    
    -- Allocation
    is_allocated_to_landed_cost BOOLEAN DEFAULT FALSE,
    landed_cost_id INTEGER REFERENCES landing_cost(id) ON DELETE SET NULL,
    
    -- Accounting
    journal_entry_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT check_bank_charge_positive CHECK (amount >= 0)
);

-- Indexes
CREATE INDEX idx_lc_bank_charges_lc ON lc_bank_charges(lc_id);
CREATE INDEX idx_lc_bank_charges_type ON lc_bank_charges(charge_type);
CREATE INDEX idx_lc_bank_charges_date ON lc_bank_charges(charge_date);
CREATE INDEX idx_lc_bank_charges_landed_cost ON lc_bank_charges(landed_cost_id);
CREATE INDEX idx_lc_bank_charges_company ON lc_bank_charges(company_id);

-- Comments
COMMENT ON TABLE lc_bank_charges IS 'Tracks all bank charges associated with LC operations';
COMMENT ON COLUMN lc_bank_charges.charge_type IS 'Charge type: opening_commission, amendment, acceptance, deferred_interest, swift, reimbursement, other';
```

#### 8.1.6 lc_cost_line (LC Cost Breakdown)

**Table Name:** `lc_cost_line`
**Purpose:** Detailed cost allocation for LC
**Estimated Rows:** 2,000 (Year 1), 12,000 (Year 5)

```sql
CREATE TABLE lc_cost_line (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    lc_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Cost Details
    cost_type VARCHAR(50) NOT NULL,
    cost_description VARCHAR(255),
    
    -- Amounts
    amount_foreign NUMERIC(16,4) DEFAULT 0,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    exchange_rate NUMERIC(12,6) DEFAULT 1,
    amount_bdt NUMERIC(16,4) DEFAULT 0,
    
    -- Allocation
    allocated_to_product_id INTEGER REFERENCES product_product(id) ON DELETE SET NULL,
    allocation_percentage NUMERIC(5,2) DEFAULT 0,
    
    -- Status
    is_invoiced BOOLEAN DEFAULT FALSE,
    invoice_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    
    -- System Fields
    sequence INTEGER DEFAULT 10,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_lc_cost_line_lc ON lc_cost_line(lc_id);
CREATE INDEX idx_lc_cost_line_type ON lc_cost_line(cost_type);
CREATE INDEX idx_lc_cost_line_product ON lc_cost_line(allocated_to_product_id);
CREATE INDEX idx_lc_cost_line_company ON lc_cost_line(company_id);

-- Comments
COMMENT ON TABLE lc_cost_line IS 'Detailed cost breakdown for landed cost calculation';
COMMENT ON COLUMN lc_cost_line.cost_type IS 'Cost type: fob, freight, insurance, customs_duty, vat, ait, cnf_charges, port_charges, transport, lc_charges';
```

#### 8.1.7 lc_alert (LC Alerts and Notifications)

**Table Name:** `lc_alert`
**Purpose:** Automated alert tracking for LC events
**Estimated Rows:** 5,000 (Year 1), 30,000 (Year 5)

```sql
CREATE TABLE lc_alert (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    lc_id INTEGER NOT NULL REFERENCES lc_management(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Alert Details
    alert_type VARCHAR(50) NOT NULL,
    alert_category VARCHAR(30) NOT NULL,
    alert_date DATE NOT NULL,
    alert_message TEXT NOT NULL,
    
    -- Priority and Status
    priority VARCHAR(20) DEFAULT 'medium',
    is_resolved BOOLEAN DEFAULT FALSE,
    resolved_date TIMESTAMP WITHOUT TIME ZONE,
    resolved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    resolution_notes TEXT,
    
    -- Notification
    notification_sent BOOLEAN DEFAULT FALSE,
    notification_sent_date TIMESTAMP WITHOUT TIME ZONE,
    notified_users INTEGER[],
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_lc_alert_lc ON lc_alert(lc_id);
CREATE INDEX idx_lc_alert_type ON lc_alert(alert_type);
CREATE INDEX idx_lc_alert_date ON lc_alert(alert_date);
CREATE INDEX idx_lc_alert_resolved ON lc_alert(is_resolved) WHERE is_resolved = FALSE;
CREATE INDEX idx_lc_alert_priority ON lc_alert(priority);
CREATE INDEX idx_lc_alert_company ON lc_alert(company_id);

-- Comments
COMMENT ON TABLE lc_alert IS 'Tracks automated alerts for LC events and due dates';
COMMENT ON COLUMN lc_alert.alert_type IS 'Alert type: expiry_90d, expiry_60d, expiry_30d, expiry_7d, expiry_overdue, payment_30d, payment_7d, payment_1d, payment_overdue, shipment_due, shipment_overdue, arrival_expected';
COMMENT ON COLUMN lc_alert.priority IS 'Priority: low, medium, high, critical';
```



### 8.2 Landing Cost Module

#### 8.2.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      LANDING COST MODULE ERD                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │   lc_management     │1       1 │   landing_cost      │                  │
│   │─────────────────────│◄─────────│─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ name                │          │ lc_id (FK)          │                  │
│   │ lc_value            │          │ name                │                  │
│   │ currency_id         │          │ state               │                  │
│   └─────────────────────┘          │ total_fob_value     │                  │
│                                    │ total_cif_value     │                  │
│   ┌─────────────────────┐          │ total_duties        │                  │
│   │   purchase_order    │1       * │ total_landed_cost   │                  │
│   │─────────────────────│◄─────────│ exchange_rate_custom│                  │
│   │ id (PK)             │          └──────────┬──────────┘                  │
│   │ name                │                     │                             │
│   └─────────────────────┘                     │ 1:*                         │
│                                               ▼                             │
│                                    ┌─────────────────────┐                  │
│                                    │  landing_cost_line  │                  │
│   ┌─────────────────────┐          │─────────────────────│                  │
│   │   hs_code_master    │1       * │ id (PK)             │                  │
│   │─────────────────────│◄─────────│ landing_cost_id (FK)│                  │
│   │ id (PK)             │          │ product_id (FK)     │                  │
│   │ code                │          │ hs_code_id (FK)     │──┐               │
│   │ description         │          │ quantity            │  │               │
│   │ cd_rate             │          │ fob_value           │  │               │
│   │ rd_rate             │          │ freight_allocated   │  │               │
│   │ sd_rate             │          │ insurance_allocated │  │               │
│   │ vat_rate            │          │ cif_value           │  │               │
│   │ ait_rate            │          │ assessable_value    │  │               │
│   │ atv_rate            │          │ cd_amount           │  │               │
│   └─────────────────────┘          │ rd_amount           │  │               │
│                                    │ sd_amount           │  │               │
│   ┌─────────────────────┐          │ vat_amount          │  │               │
│   │landing_cost_componen│          │ ait_amount          │  │               │
│   │        t            │1       * │ atv_amount          │  │               │
│   │─────────────────────│◄─────────│ total_duties        │  │               │
│   │ id (PK)             │          │ local_charges       │  │               │
│   │ landing_cost_id(FK) │          │ lc_charges          │  │               │
│   │ component_type      │          │ landed_cost_total   │  │               │
│   │ amount              │          │ per_unit_cost       │  │               │
│   │ allocation_method   │          └─────────────────────┘  │               │
│   └─────────────────────┘                                   │               │
│                                                             │               │
│                                                             ▼               │
│                                                  ┌─────────────────────┐   │
│                                                  │  product_template   │   │
│                                                  │─────────────────────│   │
│                                                  │ id (PK)             │   │
│                                                  │ standard_price      │   │
│                                                  │ hs_code_id (FK)     │───┘
│                                                  └─────────────────────┘
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 8.2.2 landing_cost (Landing Cost Header)

**Table Name:** `landing_cost`
**Purpose:** Landing cost calculation header
**Estimated Rows:** 300 (Year 1), 1,800 (Year 5)

```sql
CREATE TABLE landing_cost (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    name VARCHAR(64) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    lc_id INTEGER REFERENCES lc_management(id) ON DELETE SET NULL,
    purchase_order_id INTEGER REFERENCES purchase_order(id) ON DELETE SET NULL,
    
    -- Status
    state VARCHAR(30) DEFAULT 'draft',
    
    -- Exchange Rates
    exchange_rate_opening NUMERIC(12,6) DEFAULT 0,
    exchange_rate_bl NUMERIC(12,6) DEFAULT 0,
    exchange_rate_customs NUMERIC(12,6) NOT NULL DEFAULT 0,
    exchange_rate_settlement NUMERIC(12,6) DEFAULT 0,
    
    -- FOB and CIF Values (Foreign Currency)
    total_fob_value_foreign NUMERIC(16,4) DEFAULT 0,
    total_freight_foreign NUMERIC(16,4) DEFAULT 0,
    total_insurance_foreign NUMERIC(16,4) DEFAULT 0,
    total_cif_value_foreign NUMERIC(16,4) DEFAULT 0,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    
    -- Assessable Value (BDT)
    total_assessable_value NUMERIC(16,4) DEFAULT 0,
    
    -- Bangladesh Customs Duties (BDT)
    total_cd_amount NUMERIC(16,4) DEFAULT 0,
    total_rd_amount NUMERIC(16,4) DEFAULT 0,
    total_sd_amount NUMERIC(16,4) DEFAULT 0,
    total_vat_amount NUMERIC(16,4) DEFAULT 0,
    total_ait_amount NUMERIC(16,4) DEFAULT 0,
    total_atv_amount NUMERIC(16,4) DEFAULT 0,
    total_duties NUMERIC(16,4) DEFAULT 0,
    
    -- Local Charges (BDT)
    total_cnf_charges NUMERIC(16,4) DEFAULT 0,
    total_port_charges NUMERIC(16,4) DEFAULT 0,
    total_transport_charges NUMERIC(16,4) DEFAULT 0,
    total_local_charges NUMERIC(16,4) DEFAULT 0,
    
    -- LC and Bank Charges (BDT)
    total_lc_charges NUMERIC(16,4) DEFAULT 0,
    
    -- Final Totals (BDT)
    total_landed_cost NUMERIC(16,4) DEFAULT 0,
    
    -- Shipment Information
    bl_number VARCHAR(50),
    bl_date DATE,
    container_number VARCHAR(50),
    arrival_date DATE,
    customs_entry_date DATE,
    
    -- Approval Workflow
    prepared_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    prepared_date TIMESTAMP WITHOUT TIME ZONE,
    checked_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    checked_date TIMESTAMP WITHOUT TIME ZONE,
    approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_date TIMESTAMP WITHOUT TIME ZONE,
    
    -- Accounting
    journal_entry_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    
    -- Notes
    remarks TEXT,
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_landing_cost_name UNIQUE (name, company_id),
    CONSTRAINT check_customs_rate_positive CHECK (exchange_rate_customs > 0),
    CONSTRAINT check_landed_cost_positive CHECK (total_landed_cost >= 0)
);

-- Indexes
CREATE INDEX idx_landing_cost_state ON landing_cost(state);
CREATE INDEX idx_landing_cost_lc ON landing_cost(lc_id);
CREATE INDEX idx_landing_cost_po ON landing_cost(purchase_order_id);
CREATE INDEX idx_landing_cost_company ON landing_cost(company_id);
CREATE INDEX idx_landing_cost_arrival ON landing_cost(arrival_date);
CREATE INDEX idx_landing_cost_bl ON landing_cost(bl_number);

-- Comments
COMMENT ON TABLE landing_cost IS 'Landing cost calculation header for imported goods';
COMMENT ON COLUMN landing_cost.state IS 'State: draft, calculated, pending_approval, approved, posted, cancelled';
COMMENT ON COLUMN landing_cost.exchange_rate_customs IS 'Exchange rate used for customs duty calculation (Bangladesh Bank rate)';
```

#### 8.2.3 landing_cost_line (Landing Cost Product Lines)

**Table Name:** `landing_cost_line`
**Purpose:** Per-product landing cost details
**Estimated Rows:** 2,000 (Year 1), 12,000 (Year 5)

```sql
CREATE TABLE landing_cost_line (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    landing_cost_id INTEGER NOT NULL REFERENCES landing_cost(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Product Information
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE CASCADE,
    product_uom INTEGER REFERENCES uom_uom(id) ON DELETE SET NULL,
    quantity NUMERIC(16,4) NOT NULL DEFAULT 0,
    
    -- HS Code
    hs_code_id INTEGER REFERENCES hs_code_master(id) ON DELETE SET NULL,
    hs_code_display VARCHAR(20),
    
    -- FOB Value (Foreign Currency)
    fob_value_foreign NUMERIC(16,4) DEFAULT 0,
    unit_price_foreign NUMERIC(16,4) DEFAULT 0,
    
    -- Freight and Insurance Allocation (Foreign Currency)
    freight_allocated_foreign NUMERIC(16,4) DEFAULT 0,
    insurance_allocated_foreign NUMERIC(16,4) DEFAULT 0,
    cif_value_foreign NUMERIC(16,4) DEFAULT 0,
    
    -- Assessable Value (BDT)
    assessable_value NUMERIC(16,4) DEFAULT 0,
    
    -- Bangladesh Customs Duties (BDT)
    cd_rate NUMERIC(5,2) DEFAULT 0,
    cd_amount NUMERIC(16,4) DEFAULT 0,
    rd_rate NUMERIC(5,2) DEFAULT 0,
    rd_amount NUMERIC(16,4) DEFAULT 0,
    sd_rate NUMERIC(5,2) DEFAULT 0,
    sd_amount NUMERIC(16,4) DEFAULT 0,
    vat_rate NUMERIC(5,2) DEFAULT 15.00,
    vat_amount NUMERIC(16,4) DEFAULT 0,
    ait_rate NUMERIC(5,2) DEFAULT 0,
    ait_amount NUMERIC(16,4) DEFAULT 0,
    atv_rate NUMERIC(5,2) DEFAULT 0,
    atv_amount NUMERIC(16,4) DEFAULT 0,
    total_duties NUMERIC(16,4) DEFAULT 0,
    
    -- Local Charges Allocation (BDT)
    cnf_charges_allocated NUMERIC(16,4) DEFAULT 0,
    port_charges_allocated NUMERIC(16,4) DEFAULT 0,
    transport_charges_allocated NUMERIC(16,4) DEFAULT 0,
    total_local_charges NUMERIC(16,4) DEFAULT 0,
    
    -- LC Charges Allocation (BDT)
    lc_charges_allocated NUMERIC(16,4) DEFAULT 0,
    
    -- Final Costs (BDT)
    landed_cost_total NUMERIC(16,4) DEFAULT 0,
    landed_cost_per_unit NUMERIC(16,4) DEFAULT 0,
    
    -- System Fields
    sequence INTEGER DEFAULT 10,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT check_quantity_positive CHECK (quantity > 0),
    CONSTRAINT check_fob_positive CHECK (fob_value_foreign >= 0)
);

-- Indexes
CREATE INDEX idx_landing_cost_line_landing ON landing_cost_line(landing_cost_id);
CREATE INDEX idx_landing_cost_line_product ON landing_cost_line(product_id);
CREATE INDEX idx_landing_cost_line_hs ON landing_cost_line(hs_code_id);
CREATE INDEX idx_landing_cost_line_company ON landing_cost_line(company_id);

-- Comments
COMMENT ON TABLE landing_cost_line IS 'Per-product landing cost calculation details';
COMMENT ON COLUMN landing_cost_line.landed_cost_per_unit IS 'Final landed cost per unit in BDT for inventory valuation';
```

#### 8.2.4 hs_code_master (HS Code Master)

**Table Name:** `hs_code_master`
**Purpose:** Harmonized System code master with Bangladesh duty rates
**Estimated Rows:** 500 (Year 1), 1,000 (Year 5)

```sql
CREATE TABLE hs_code_master (
    id SERIAL PRIMARY KEY,
    
    -- HS Code Information
    code VARCHAR(12) NOT NULL,
    description TEXT NOT NULL,
    description_bangla TEXT,
    
    -- Category
    chapter VARCHAR(2) NOT NULL,
    heading VARCHAR(4) NOT NULL,
    subheading VARCHAR(6),
    
    -- Bangladesh Customs Duty Rates
    cd_rate NUMERIC(5,2) DEFAULT 0 COMMENT 'Customs Duty rate %',
    rd_rate NUMERIC(5,2) DEFAULT 0 COMMENT 'Regulatory Duty rate %',
    sd_rate NUMERIC(5,2) DEFAULT 0 COMMENT 'Supplementary Duty rate %',
    vat_rate NUMERIC(5,2) DEFAULT 15.00 COMMENT 'VAT rate % (standard 15%)',
    ait_rate NUMERIC(5,2) DEFAULT 0 COMMENT 'Advance Income Tax rate %',
    atv_rate NUMERIC(5,2) DEFAULT 0 COMMENT 'Advance Trade VAT rate %',
    add_rate NUMERIC(5,2) DEFAULT 0 COMMENT 'Anti-dumping Duty rate %',
    
    -- Specific Duty (if applicable)
    specific_duty NUMERIC(16,4) DEFAULT 0 COMMENT 'Specific duty per unit',
    specific_duty_uom INTEGER REFERENCES uom_uom(id) ON DELETE SET NULL,
    
    -- Additional Information
    hs_code_version VARCHAR(10) DEFAULT '2022',
    effective_date DATE DEFAULT CURRENT_DATE,
    expiry_date DATE,
    is_active BOOLEAN DEFAULT TRUE,
    
    -- Regulatory Information
    regulatory_reference VARCHAR(255),
    sro_number VARCHAR(50),
    sro_date DATE,
    
    -- Product Link
    default_product_category_id INTEGER REFERENCES product_category(id) ON DELETE SET NULL,
    
    -- System Fields
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_hs_code UNIQUE (code, company_id),
    CONSTRAINT check_rates_positive CHECK (
        cd_rate >= 0 AND rd_rate >= 0 AND sd_rate >= 0 AND 
        vat_rate >= 0 AND ait_rate >= 0 AND atv_rate >= 0
    )
);

-- Indexes
CREATE INDEX idx_hs_code_master_code ON hs_code_master(code);
CREATE INDEX idx_hs_code_master_chapter ON hs_code_master(chapter);
CREATE INDEX idx_hs_code_master_active ON hs_code_master(is_active) WHERE is_active = TRUE;
CREATE INDEX idx_hs_code_master_company ON hs_code_master(company_id);
CREATE INDEX idx_hs_code_master_description ON hs_code_master USING gin(description gin_trgm_ops);

-- Comments
COMMENT ON TABLE hs_code_master IS 'Harmonized System code master with Bangladesh customs duty rates';
COMMENT ON COLUMN hs_code_master.sd_rate IS 'Supplementary Duty calculated on (AV + CD + RD)';
COMMENT ON COLUMN hs_code_master.vat_rate IS 'VAT calculated on (AV + CD + RD + SD), standard rate 15%';
```

#### 8.2.5 landing_cost_component (Common Cost Components)

**Table Name:** `landing_cost_component`
**Purpose:** Common cost components allocation tracking
**Estimated Rows:** 1,000 (Year 1), 6,000 (Year 5)

```sql
CREATE TABLE landing_cost_component (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    landing_cost_id INTEGER NOT NULL REFERENCES landing_cost(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Component Details
    component_type VARCHAR(50) NOT NULL,
    component_description VARCHAR(255),
    
    -- Amount
    amount NUMERIC(16,4) NOT NULL DEFAULT 0,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE SET NULL,
    amount_bdt NUMERIC(16,4) DEFAULT 0,
    
    -- Allocation Method
    allocation_method VARCHAR(30) NOT NULL DEFAULT 'by_value',
    -- by_quantity, by_weight, by_volume, by_value, equal, manual
    
    -- Allocation Base
    total_quantity NUMERIC(16,4),
    total_weight NUMERIC(16,4),
    total_volume NUMERIC(16,4),
    total_value NUMERIC(16,4),
    
    -- Vendor Information
    vendor_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    invoice_number VARCHAR(50),
    invoice_date DATE,
    
    -- Status
    is_paid BOOLEAN DEFAULT FALSE,
    payment_date DATE,
    
    -- Accounting
    expense_account_id INTEGER REFERENCES account_account(id) ON DELETE SET NULL,
    
    -- System Fields
    sequence INTEGER DEFAULT 10,
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT check_component_amount_positive CHECK (amount >= 0)
);

-- Indexes
CREATE INDEX idx_landing_cost_component_landing ON landing_cost_component(landing_cost_id);
CREATE INDEX idx_landing_cost_component_type ON landing_cost_component(component_type);
CREATE INDEX idx_landing_cost_component_vendor ON landing_cost_component(vendor_id);
CREATE INDEX idx_landing_cost_component_company ON landing_cost_component(company_id);

-- Comments
COMMENT ON TABLE landing_cost_component IS 'Common cost components for landed cost allocation';
COMMENT ON COLUMN landing_cost_component.component_type IS 'Component type: ocean_freight, air_freight, insurance, baf, caf, cnf_fee, port_handling, customs_clearance, documentation, unloading, demurrage, other';
COMMENT ON COLUMN landing_cost_component.allocation_method IS 'Allocation method: by_quantity, by_weight, by_volume, by_value, equal, manual';
```

### 8.3 Credit Control Module

#### 8.3.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     CREDIT CONTROL MODULE ERD                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │    res_partner      │1       * │   credit_approval   │                  │
│   │    (Customer)       │◄─────────│─────────────────────│                  │
│   │─────────────────────│          │ id (PK)             │                  │
│   │ id (PK)             │          │ customer_id (FK)    │                  │
│   │ name                │          │ sale_order_id (FK)  │──┐               │
│   │ credit_limit        │          │ account_move_id(FK) │  │               │
│   │ total_outstanding   │          │ request_type        │  │               │
│   │ total_exposure      │          │ requested_amount    │  │               │
│   │ credit_status       │          │ approved_amount     │  │               │
│   └─────────────────────┘          │ approval_state      │  │               │
│                                    │ requested_by (FK)   │  │               │
│   ┌─────────────────────┐          │ approved_by (FK)    │  │               │
│   │ credit_limit_history│          │ approved_date       │  │               │
│   │─────────────────────│          │ rejection_reason    │  │               │
│   │ id (PK)             │          └─────────────────────┘  │               │
│   │ customer_id (FK)    │                                   │               │
│   │ old_limit           │                                   │               │
│   │ new_limit           │                                   │               │
│   │ change_reason       │                                   │               │
│   │ changed_by (FK)     │                                   │               │
│   │ changed_date        │                                   │               │
│   └─────────────────────┘                                   │               │
│                                                             │               │
│                                                             ▼               │
│                                                  ┌─────────────────────┐   │
│                                                  │    sale_order       │   │
│                                                  │─────────────────────│   │
│                                                  │ id (PK)             │   │
│                                                  │ name                │   │
│                                                  │ credit_check_status │   │
│                                                  │ approved_for_deliver│   │
│                                                  └─────────────────────┘   │
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │  credit_commitment  │          │   credit_aging      │                  │
│   │─────────────────────│          │─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ customer_id (FK)    │          │ customer_id (FK)    │                  │
│   │ commitment_type     │          │ report_date         │                  │
│   │ description         │          │ current_amount      │                  │
│   │ due_date            │          │ bucket_1_amount     │                  │
│   │ state               │          │ bucket_2_amount     │                  │
│   │ fulfilled_date      │          │ bucket_3_amount     │                  │
│   └─────────────────────┘          │ over_120_amount     │                  │
│                                    │ total_outstanding   │                  │
│                                    └─────────────────────┘                  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 8.3.2 credit_approval (Credit Approval Workflow)

**Table Name:** `credit_approval`
**Purpose:** Credit approval requests and decisions
**Estimated Rows:** 1,000 (Year 1), 6,000 (Year 5)

```sql
CREATE TABLE credit_approval (
    id SERIAL PRIMARY KEY,
    
    -- Reference Information
    name VARCHAR(64) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Customer Information
    customer_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    customer_credit_limit NUMERIC(16,4) DEFAULT 0,
    
    -- Request Type and Reference
    request_type VARCHAR(30) NOT NULL,
    -- 'sales_order', 'invoice', 'credit_limit_increase', 'temporary_override'
    sale_order_id INTEGER REFERENCES sale_order(id) ON DELETE SET NULL,
    account_move_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    
    -- Amount Information
    requested_amount NUMERIC(16,4) NOT NULL DEFAULT 0,
    current_exposure NUMERIC(16,4) DEFAULT 0,
    new_exposure NUMERIC(16,4) DEFAULT 0,
    excess_amount NUMERIC(16,4) DEFAULT 0,
    utilization_percentage NUMERIC(5,2) DEFAULT 0,
    
    -- Approval Amount
    approved_amount NUMERIC(16,4) DEFAULT 0,
    approved_credit_limit NUMERIC(16,4) DEFAULT 0,
    
    -- Request Details
    request_reason TEXT,
    supporting_documents TEXT,
    
    -- Approval Workflow
    state VARCHAR(30) DEFAULT 'pending',
    approval_level VARCHAR(30),
    -- 'auto_approved', 'credit_officer', 'credit_manager', 'finance_director'
    
    -- Requester
    requested_by INTEGER NOT NULL REFERENCES res_users(id) ON DELETE CASCADE,
    requested_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Approver
    approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_date TIMESTAMP WITHOUT TIME ZONE,
    
    -- Rejection
    rejected_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    rejected_date TIMESTAMP WITHOUT TIME ZONE,
    rejection_reason TEXT,
    
    -- Override Details (for temporary overrides)
    override_expiry_date DATE,
    override_notes TEXT,
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_credit_approval_name UNIQUE (name, company_id),
    CONSTRAINT check_requested_amount_positive CHECK (requested_amount > 0),
    CONSTRAINT check_approved_amount_not_negative CHECK (approved_amount >= 0)
);

-- Indexes
CREATE INDEX idx_credit_approval_state ON credit_approval(state);
CREATE INDEX idx_credit_approval_customer ON credit_approval(customer_id);
CREATE INDEX idx_credit_approval_sale_order ON credit_approval(sale_order_id);
CREATE INDEX idx_credit_approval_invoice ON credit_approval(account_move_id);
CREATE INDEX idx_credit_approval_requested_by ON credit_approval(requested_by);
CREATE INDEX idx_credit_approval_pending ON credit_approval(state) WHERE state = 'pending';
CREATE INDEX idx_credit_approval_company ON credit_approval(company_id);
CREATE INDEX idx_credit_approval_date ON credit_approval(requested_date);

-- Comments
COMMENT ON TABLE credit_approval IS 'Credit approval workflow tracking for sales orders and credit limit overrides';
COMMENT ON COLUMN credit_approval.request_type IS 'Request type: sales_order, invoice, credit_limit_increase, temporary_override';
COMMENT ON COLUMN credit_approval.state IS 'State: draft, pending, approved, rejected, expired, cancelled';
COMMENT ON COLUMN credit_approval.approval_level IS 'Approval level: auto_approved, credit_officer, credit_manager, finance_director';
```

#### 8.3.3 credit_limit_history (Credit Limit Change History)

**Table Name:** `credit_limit_history`
**Purpose:** Audit trail for credit limit changes
**Estimated Rows:** 2,000 (Year 1), 12,000 (Year 5)

```sql
CREATE TABLE credit_limit_history (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    customer_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    
    -- Credit Limit Changes
    old_credit_limit NUMERIC(16,4) NOT NULL DEFAULT 0,
    new_credit_limit NUMERIC(16,4) NOT NULL DEFAULT 0,
    change_amount NUMERIC(16,4) GENERATED ALWAYS AS (new_credit_limit - old_credit_limit) STORED,
    
    -- Change Details
    change_type VARCHAR(30) NOT NULL,
    -- 'initial', 'increase', 'decrease', 'temporary_override', 'review', 'manual_adjustment'
    change_reason TEXT NOT NULL,
    supporting_document VARCHAR(255),
    
    -- Review Information
    review_date DATE,
    next_review_date DATE,
    
    -- Risk Assessment
    risk_category VARCHAR(20),
    -- 'low', 'medium', 'high', 'very_high'
    payment_behavior_score INTEGER,
    
    -- Approval
    approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_date TIMESTAMP WITHOUT TIME ZONE,
    approval_reference VARCHAR(100),
    
    -- Changed By
    changed_by INTEGER NOT NULL REFERENCES res_users(id) ON DELETE CASCADE,
    changed_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_credit_limit_history_customer ON credit_limit_history(customer_id);
CREATE INDEX idx_credit_limit_history_date ON credit_limit_history(changed_date);
CREATE INDEX idx_credit_limit_history_type ON credit_limit_history(change_type);
CREATE INDEX idx_credit_limit_history_company ON credit_limit_history(company_id);

-- Comments
COMMENT ON TABLE credit_limit_history IS 'Audit trail for all credit limit changes';
COMMENT ON COLUMN credit_limit_history.change_type IS 'Change type: initial, increase, decrease, temporary_override, review, manual_adjustment';
```

### 8.4 Bangladesh VAT/AIT Compliance Module

#### 8.4.1 Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                   BANGLADESH VAT/AIT MODULE ERD                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │    account_move     │1       1 │   mushak_six_three  │                  │
│   │   (Sales Invoice)   │◄─────────│    (Tax Invoice)    │                  │
│   │─────────────────────│          │─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ name                │          │ move_id (FK)        │                  │
│   │ partner_id          │          │ form_number         │                  │
│   │ amount_total        │          │ partner_bin         │                  │
│   │ vat_amount          │          │ total_taxable_value │                  │
│   │ vat_status          │          │ total_vat_amount    │                  │
│   └─────────────────────┘          │ total_amount        │                  │
│                                    │ mushak_date         │                  │
│   ┌─────────────────────┐          └─────────────────────┘                  │
│   │   mushak_nine_one   │                                                   │
│   │   (Monthly Return)  │          ┌─────────────────────┐                  │
│   │─────────────────────│          │  mushak_six_two_one │                  │
│   │ id (PK)             │          │  (Purchase Register)│                  │
│   │ form_number         │          │─────────────────────│                  │
│   │ report_month        │          │ id (PK)             │                  │
│   │ report_year         │          │ mushak_form_id (FK) │──┐               │
│   │ total_sales_value   │          │ move_id (FK)        │  │               │
│   │ total_vat_output    │          │ partner_id (FK)     │  │               │
│   │ total_vat_input     │          │ partner_bin         │  │               │
│   │ net_vat_payable     │          │ invoice_number      │  │               │
│   └─────────────────────┘          │ taxable_value       │  │               │
│                                    │ vat_amount          │  │               │
│                                    └─────────────────────┘  │               │
│                                                             │               │
│                                    ┌─────────────────────┐  │               │
│                                    │   vat_transaction   │  │               │
│                                    │─────────────────────│  │               │
│                                    │ id (PK)             │  │               │
│                                    │ move_id (FK)        │──┘               │
│                                    │ move_line_id (FK)   │                  │
│                                    │ partner_id (FK)     │                  │
│                                    │ vat_amount          │                  │
│                                    │ taxable_amount      │                  │
│                                    │ vat_nature          │                  │
│                                    └─────────────────────┘                  │
│                                                                              │
│   ┌─────────────────────┐          ┌─────────────────────┐                  │
│   │     vat_challan     │          │     ait_challan     │                  │
│   │─────────────────────│          │─────────────────────│                  │
│   │ id (PK)             │          │ id (PK)             │                  │
│   │ challan_number      │          │ challan_number      │                  │
│   │ challan_date        │          │ challan_date        │                  │
│   │ amount              │          │ amount              │                  │
│   │ tax_period          │          │ tax_period          │                  │
│   │ move_ids (M2M)      │          │ move_ids (M2M)      │                  │
│   └─────────────────────┘          └─────────────────────┘                  │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

#### 8.4.2 mushak_six_three (Mushak 6.3 - Tax Invoice)

**Table Name:** `mushak_six_three`
**Purpose:** Bangladesh VAT Tax Invoice (Mushak 6.3)
**Estimated Rows:** 50,000 (Year 1), 500,000 (Year 5)

```sql
CREATE TABLE mushak_six_three (
    id SERIAL PRIMARY KEY,
    
    -- Document Reference
    name VARCHAR(64) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Linked Invoice
    move_id INTEGER NOT NULL REFERENCES account_move(id) ON DELETE CASCADE,
    
    -- Form Identification
    form_number VARCHAR(50) NOT NULL,
    form_date DATE NOT NULL DEFAULT CURRENT_DATE,
    form_serial_number VARCHAR(20),
    
    -- Seller Information (Company)
    seller_name VARCHAR(255) NOT NULL,
    seller_address TEXT,
    seller_bin VARCHAR(17) NOT NULL,
    seller_tin VARCHAR(12),
    
    -- Buyer Information
    partner_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE CASCADE,
    buyer_name VARCHAR(255) NOT NULL,
    buyer_address TEXT,
    buyer_bin VARCHAR(17),
    buyer_tin VARCHAR(12),
    buyer_phone VARCHAR(20),
    
    -- Invoice Details
    invoice_number VARCHAR(50) NOT NULL,
    invoice_date DATE NOT NULL,
    date_of_supply DATE,
    
    -- Value Details
    total_taxable_value NUMERIC(16,4) DEFAULT 0,
    total_vat_amount NUMERIC(16,4) DEFAULT 0,
    total_sd_amount NUMERIC(16,4) DEFAULT 0,
    total_amount NUMERIC(16,4) DEFAULT 0,
    
    -- Amount in Words
    amount_in_words TEXT,
    
    -- Status
    state VARCHAR(30) DEFAULT 'draft',
    -- 'draft', 'validated', 'printed', 'submitted'
    
    -- Authorized Person
    authorized_person_name VARCHAR(255),
    authorized_person_designation VARCHAR(100),
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_mushak_6_3_number UNIQUE (form_number, company_id),
    CONSTRAINT unique_mushak_6_3_move UNIQUE (move_id),
    CONSTRAINT check_mushak_6_3_amounts CHECK (total_amount >= 0)
);

-- Indexes
CREATE INDEX idx_mushak_six_three_move ON mushak_six_three(move_id);
CREATE INDEX idx_mushak_six_three_partner ON mushak_six_three(partner_id);
CREATE INDEX idx_mushak_six_three_date ON mushak_six_three(form_date);
CREATE INDEX idx_mushak_six_three_invoice ON mushak_six_three(invoice_number);
CREATE INDEX idx_mushak_six_three_state ON mushak_six_three(state);
CREATE INDEX idx_mushak_six_three_company ON mushak_six_three(company_id);
CREATE INDEX idx_mushak_six_three_buyer_bin ON mushak_six_three(buyer_bin);

-- Comments
COMMENT ON TABLE mushak_six_three IS 'Bangladesh VAT Tax Invoice (Mushak 6.3) as per NBR requirements';
COMMENT ON COLUMN mushak_six_three.state IS 'State: draft, validated, printed, submitted';
```

#### 8.4.3 mushak_nine_one (Mushak 9.1 - VAT Return)

**Table Name:** `mushak_nine_one`
**Purpose:** Bangladesh Monthly VAT Return (Mushak 9.1)
**Estimated Rows:** 60 (Year 1), 300 (Year 5)

```sql
CREATE TABLE mushak_nine_one (
    id SERIAL PRIMARY KEY,
    
    -- Document Reference
    name VARCHAR(64) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Reporting Period
    report_month INTEGER NOT NULL,
    report_year INTEGER NOT NULL,
    date_from DATE NOT NULL,
    date_to DATE NOT NULL,
    
    -- Form Identification
    form_number VARCHAR(50) NOT NULL,
    submission_date DATE,
    
    -- Part 1: Taxpayer Information
    taxpayer_name VARCHAR(255) NOT NULL,
    taxpayer_bin VARCHAR(17) NOT NULL,
    taxpayer_address TEXT,
    
    -- Part 2: Supply/Input Tax Calculation
    
    -- 2.1 Zero Rated Goods/Service
    zero_rated_sales_value NUMERIC(16,4) DEFAULT 0,
    zero_rated_sales_vat NUMERIC(16,4) DEFAULT 0,
    
    -- 2.2 Exempted Goods/Service
    exempted_sales_value NUMERIC(16,4) DEFAULT 0,
    exempted_sales_vat NUMERIC(16,4) DEFAULT 0,
    
    -- 2.3 Standard Rated Goods/Service (15%)
    standard_rated_sales_value NUMERIC(16,4) DEFAULT 0,
    standard_rated_sales_vat NUMERIC(16,4) DEFAULT 0,
    
    -- 2.4 Goods/Service Based on Specific VAT
    specific_vat_sales_value NUMERIC(16,4) DEFAULT 0,
    specific_vat_amount NUMERIC(16,4) DEFAULT 0,
    
    -- Total Output Tax
    total_output_tax NUMERIC(16,4) DEFAULT 0,
    
    -- Part 3: Input Tax Calculation
    -- 3.1 Against Supply Value
    input_tax_on_supply NUMERIC(16,4) DEFAULT 0,
    
    -- 3.2 Against Import Value
    input_tax_on_import NUMERIC(16,4) DEFAULT 0,
    
    -- Total Input Tax
    total_input_tax NUMERIC(16,4) DEFAULT 0,
    
    -- Part 4: Net Tax Calculation
    net_vat_payable NUMERIC(16,4) DEFAULT 0,
    vat_adjustment_from_previous NUMERIC(16,4) DEFAULT 0,
    adjusted_net_vat_payable NUMERIC(16,4) DEFAULT 0,
    
    -- Part 5: Adjustment Details
    adjustment_increasing NUMERIC(16,4) DEFAULT 0,
    adjustment_decreasing NUMERIC(16,4) DEFAULT 0,
    
    -- Part 6: Challan Information
    challan_number VARCHAR(50),
    challan_date DATE,
    challan_amount NUMERIC(16,4) DEFAULT 0,
    bank_name VARCHAR(255),
    
    -- Status
    state VARCHAR(30) DEFAULT 'draft',
    -- 'draft', 'calculated', 'verified', 'submitted', 'assessed'
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_mushak_9_1_period UNIQUE (company_id, report_month, report_year),
    CONSTRAINT unique_mushak_9_1_number UNIQUE (form_number, company_id),
    CONSTRAINT check_report_month CHECK (report_month BETWEEN 1 AND 12),
    CONSTRAINT check_report_year CHECK (report_year BETWEEN 2000 AND 2100)
);

-- Indexes
CREATE INDEX idx_mushak_nine_one_period ON mushak_nine_one(report_year, report_month);
CREATE INDEX idx_mushak_nine_one_state ON mushak_nine_one(state);
CREATE INDEX idx_mushak_nine_one_company ON mushak_nine_one(company_id);
CREATE INDEX idx_mushak_nine_one_submission ON mushak_nine_one(submission_date);

-- Comments
COMMENT ON TABLE mushak_nine_one IS 'Bangladesh Monthly VAT Return (Mushak 9.1) as per NBR requirements';
COMMENT ON COLUMN mushak_nine_one.state IS 'State: draft, calculated, verified, submitted, assessed';
```

#### 8.4.4 mushak_six_two_one (Mushak 6.2.1 - Purchase Register)

**Table Name:** `mushak_six_two_one`
**Purpose:** Bangladesh Purchase Register (Mushak 6.2.1)
**Estimated Rows:** 60 headers (Year 1), 300 headers (Year 5)

```sql
CREATE TABLE mushak_six_two_one (
    id SERIAL PRIMARY KEY,
    
    -- Document Reference
    name VARCHAR(64) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Reporting Period
    report_month INTEGER NOT NULL,
    report_year INTEGER NOT NULL,
    date_from DATE NOT NULL,
    date_to DATE NOT NULL,
    
    -- Status
    state VARCHAR(30) DEFAULT 'draft',
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_mushak_6_2_1_period UNIQUE (company_id, report_month, report_year),
    CONSTRAINT check_mushak_6_2_1_month CHECK (report_month BETWEEN 1 AND 12)
);

-- Purchase Register Lines
CREATE TABLE mushak_six_two_one_line (
    id SERIAL PRIMARY KEY,
    
    -- Reference
    mushak_form_id INTEGER NOT NULL REFERENCES mushak_six_two_one(id) ON DELETE CASCADE,
    company_id INTEGER REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Line Number
    line_number INTEGER NOT NULL,
    
    -- Supplier Information
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    supplier_name VARCHAR(255) NOT NULL,
    supplier_address TEXT,
    supplier_bin VARCHAR(17),
    supplier_tin VARCHAR(12),
    
    -- Invoice Details
    move_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    invoice_number VARCHAR(50) NOT NULL,
    invoice_date DATE NOT NULL,
    date_of_supply DATE,
    
    -- Value Details
    taxable_value NUMERIC(16,4) DEFAULT 0,
    vat_amount NUMERIC(16,4) DEFAULT 0,
    sd_amount NUMERIC(16,4) DEFAULT 0,
    total_amount NUMERIC(16,4) DEFAULT 0,
    
    -- System Fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW(),
    
    -- Constraints
    CONSTRAINT unique_mushak_6_2_1_line UNIQUE (mushak_form_id, line_number)
);

-- Indexes for Purchase Register
CREATE INDEX idx_mushak_six_two_one_period ON mushak_six_two_one(report_year, report_month);
CREATE INDEX idx_mushak_six_two_one_state ON mushak_six_two_one(state);
CREATE INDEX idx_mushak_six_two_one_company ON mushak_six_two_one(company_id);

-- Indexes for Purchase Register Lines
CREATE INDEX idx_mushak_six_two_one_line_form ON mushak_six_two_one_line(mushak_form_id);
CREATE INDEX idx_mushak_six_two_one_line_partner ON mushak_six_two_one_line(partner_id);
CREATE INDEX idx_mushak_six_two_one_line_invoice ON mushak_six_two_one_line(invoice_number);
CREATE INDEX idx_mushak_six_two_one_line_company ON mushak_six_two_one_line(company_id);

-- Comments
COMMENT ON TABLE mushak_six_two_one IS 'Bangladesh Purchase Register (Mushak 6.2.1) header';
COMMENT ON TABLE mushak_six_two_one_line IS 'Bangladesh Purchase Register (Mushak 6.2.1) line items';
```

---

## 9. ENTITY RELATIONSHIP MATRIX

### 9.1 Core Module Relationships

| Parent Table | Child Table | Relationship | Foreign Key | On Delete |
|--------------|-------------|--------------|-------------|-----------|
| res_partner | sale_order | 1:* | partner_id | CASCADE |
| res_partner | purchase_order | 1:* | partner_id | CASCADE |
| res_partner | account_move | 1:* | partner_id | CASCADE |
| res_users | sale_order | 1:* | user_id | SET NULL |
| res_users | purchase_order | 1:* | user_id | SET NULL |
| res_company | All tables | 1:* | company_id | CASCADE |
| product_template | product_product | 1:* | product_tmpl_id | CASCADE |
| product_product | sale_order_line | 1:* | product_id | SET NULL |
| product_product | purchase_order_line | 1:* | product_id | SET NULL |
| product_product | stock_move | 1:* | product_id | CASCADE |
| product_product | stock_quant | 1:* | product_id | CASCADE |
| product_product | stock_lot | 1:* | product_id | CASCADE |

### 9.2 Custom Module Relationships

| Parent Table | Child Table | Relationship | Foreign Key | On Delete |
|--------------|-------------|--------------|-------------|-----------|
| lc_management | lc_amendment | 1:* | lc_id | CASCADE |
| lc_management | lc_document | 1:* | lc_id | CASCADE |
| lc_management | lc_bank_charges | 1:* | lc_id | CASCADE |
| lc_management | lc_cost_line | 1:* | lc_id | CASCADE |
| lc_management | lc_alert | 1:* | lc_id | CASCADE |
| lc_management | landing_cost | 1:1 | lc_id | SET NULL |
| landing_cost | landing_cost_line | 1:* | landing_cost_id | CASCADE |
| landing_cost | landing_cost_component | 1:* | landing_cost_id | CASCADE |
| hs_code_master | landing_cost_line | 1:* | hs_code_id | SET NULL |
| hs_code_master | product_template | 1:* | hs_code_id | SET NULL |
| res_partner | credit_approval | 1:* | customer_id | CASCADE |
| res_partner | credit_limit_history | 1:* | customer_id | CASCADE |
| sale_order | credit_approval | 1:1 | sale_order_id | SET NULL |
| account_move | mushak_six_three | 1:1 | move_id | CASCADE |
| account_move | mushak_six_two_one_line | 1:* | move_id | SET NULL |
| mushak_nine_one | mushak_six_two_one | 1:* | report_period | - |

### 9.3 Cross-Module Integration Relationships

| Source Module | Target Module | Relationship | Via Table/Field |
|---------------|---------------|--------------|-----------------|
| LC Management | Purchase | 1:* | lc_management.purchase_order_id |
| LC Management | Landing Cost | 1:1 | landing_cost.lc_id |
| LC Management | Accounting | 1:* | lc_bank_charges.journal_entry_id |
| Landing Cost | Inventory | 1:* | landing_cost_line.product_id |
| Landing Cost | Accounting | 1:1 | landing_cost.journal_entry_id |
| Sales | Credit Control | 1:1 | sale_order.credit_approval_id |
| Sales | VAT | 1:1 | account_move.mushak_6_3_id |
| Purchase | VAT | 1:* | mushak_six_two_one_line.move_id |
| Accounting | VAT | 1:* | vat_transaction.move_id |

---

## 10. INDEX STRATEGY

### 10.1 Standard Index Patterns

```sql
-- Primary Key Indexes (Auto-created)
-- CREATE UNIQUE INDEX table_pkey ON table(id);

-- Foreign Key Indexes (Recommended)
CREATE INDEX idx_<table>_<foreign_key> ON <table>(<foreign_key_column>);

-- Common Query Pattern Indexes
CREATE INDEX idx_<table>_<column1>_<column2> ON <table>(<column1>, <column2>);

-- Partial Indexes for Common Filters
CREATE INDEX idx_<table>_<column>_active ON <table>(<column>) WHERE active = TRUE;

-- Date Range Indexes
CREATE INDEX idx_<table>_<date_column> ON <table>(<date_column>);
```

### 10.2 Critical Indexes by Module

#### LC Management Module
```sql
-- High-frequency query indexes
CREATE INDEX idx_lc_management_state_partner ON lc_management(state, partner_id);
CREATE INDEX idx_lc_management_expiry_alert ON lc_management(expiry_date, state) 
    WHERE state IN ('opened', 'submitted', 'shipped', 'docs_received');
CREATE INDEX idx_lc_management_payment_due ON lc_management(payment_due_date, state)
    WHERE state IN ('accepted', 'payment_due');

-- Reporting indexes
CREATE INDEX idx_lc_management_monthly ON lc_management(DATE_TRUNC('month', opening_date), state);
CREATE INDEX idx_lc_management_bank_value ON lc_management(issuing_bank_id, lc_value);
```

#### Landing Cost Module
```sql
-- Product cost lookup
CREATE INDEX idx_landing_cost_line_product_cost ON landing_cost_line(product_id, landed_cost_per_unit);

-- HS Code reporting
CREATE INDEX idx_landing_cost_line_hs_value ON landing_cost_line(hs_code_id, assessable_value);

-- Date-based analysis
CREATE INDEX idx_landing_cost_arrival_analysis ON landing_cost(arrival_date, total_landed_cost);
```

#### Credit Control Module
```sql
-- Pending approvals
CREATE INDEX idx_credit_approval_pending ON credit_approval(state, approval_level) 
    WHERE state = 'pending';

-- Customer exposure
CREATE INDEX idx_credit_approval_customer_date ON credit_approval(customer_id, requested_date);

-- Overdue check
CREATE INDEX idx_credit_approval_override ON credit_approval(override_expiry_date, state)
    WHERE state = 'approved' AND override_expiry_date IS NOT NULL;
```

#### VAT Module
```sql
-- Monthly reporting
CREATE INDEX idx_mushak_six_three_month ON mushak_six_three(company_id, DATE_TRUNC('month', form_date));
CREATE INDEX idx_mushak_six_two_one_line_invoice ON mushak_six_two_one_line(invoice_date, partner_id);

-- BIN validation
CREATE INDEX idx_mushak_six_three_buyer_bin ON mushak_six_three(buyer_bin) WHERE buyer_bin IS NOT NULL;
```

### 10.3 Index Maintenance Procedures

```sql
-- Weekly index statistics update
ANALYZE lc_management;
ANALYZE landing_cost;
ANALYZE landing_cost_line;
ANALYZE credit_approval;
ANALYZE mushak_six_three;

-- Monthly index reindexing (low activity period)
REINDEX INDEX CONCURRENTLY idx_lc_management_state;
REINDEX INDEX CONCURRENTLY idx_landing_cost_line_product;

-- Index usage monitoring
SELECT 
    schemaname,
    tablename,
    indexname,
    idx_scan,
    idx_tup_read,
    idx_tup_fetch,
    pg_size_pretty(pg_relation_size(indexrelid)) as index_size
FROM pg_stat_user_indexes
WHERE tablename IN ('lc_management', 'landing_cost', 'credit_approval', 'mushak_six_three')
ORDER BY idx_scan DESC;
```

---

## 11. DATABASE VIEWS FOR REPORTING

### 11.1 LC Status Dashboard View

```sql
CREATE OR REPLACE VIEW v_lc_status_dashboard AS
SELECT 
    lc.id,
    lc.name AS lc_number,
    lc.state,
    lc.lc_type,
    rp.name AS supplier_name,
    rb.name AS issuing_bank,
    lc.lc_value,
    rc.name AS currency,
    lc.lc_value_bdt,
    lc.opening_date,
    lc.expiry_date,
    lc.latest_shipment_date,
    lc.actual_shipment_date,
    lc.payment_due_date,
    CASE 
        WHEN lc.state = 'opened' AND lc.expiry_date < CURRENT_DATE + INTERVAL '30 days' 
        THEN 'Expiring Soon'
        WHEN lc.state = 'accepted' AND lc.payment_due_date < CURRENT_DATE + INTERVAL '7 days'
        THEN 'Payment Due'
        ELSE 'Normal'
    END AS alert_status,
    lc.company_id
FROM lc_management lc
JOIN res_partner rp ON lc.partner_id = rp.id
LEFT JOIN res_partner rb ON lc.issuing_bank_id = rb.id
LEFT JOIN res_currency rc ON lc.currency_id = rc.id
WHERE lc.state NOT IN ('closed', 'cancelled');

COMMENT ON VIEW v_lc_status_dashboard IS 'Real-time LC status for dashboard display';
```

### 11.2 Landed Cost Analysis View

```sql
CREATE OR REPLACE VIEW v_landed_cost_analysis AS
SELECT 
    lc.id AS landing_cost_id,
    lc.name AS landing_cost_number,
    lcm.name AS lc_number,
    po.name AS po_number,
    lc.bl_number,
    lc.arrival_date,
    rp.name AS supplier_name,
    
    -- Cost breakdown
    lc.total_fob_value_foreign,
    lc.total_freight_foreign,
    lc.total_insurance_foreign,
    lc.total_cif_value_foreign,
    
    lc.total_assessable_value,
    lc.total_cd_amount,
    lc.total_rd_amount,
    lc.total_sd_amount,
    lc.total_vat_amount,
    lc.total_ait_amount,
    lc.total_atv_amount,
    lc.total_duties,
    lc.total_local_charges,
    lc.total_lc_charges,
    lc.total_landed_cost,
    
    -- Duty percentages
    CASE WHEN lc.total_assessable_value > 0 
         THEN ROUND((lc.total_duties / lc.total_assessable_value) * 100, 2)
         ELSE 0 
    END AS effective_duty_rate,
    
    lc.company_id
FROM landing_cost lc
LEFT JOIN lc_management lcm ON lc.lc_id = lcm.id
LEFT JOIN purchase_order po ON lc.purchase_order_id = po.id
LEFT JOIN res_partner rp ON lcm.partner_id = rp.id
WHERE lc.state = 'posted';

COMMENT ON VIEW v_landed_cost_analysis IS 'Landed cost breakdown for management reporting';
```

### 11.3 Credit Exposure Summary View

```sql
CREATE OR REPLACE VIEW v_credit_exposure_summary AS
SELECT 
    rp.id AS partner_id,
    rp.name AS customer_name,
    rp.credit_limit,
    
    -- Outstanding calculation
    COALESCE(SUM(CASE 
        WHEN am.move_type = 'out_invoice' 
        AND am.payment_state IN ('not_paid', 'partial')
        AND am.state = 'posted'
        THEN am.amount_residual 
        ELSE 0 
    END), 0) AS total_outstanding,
    
    -- Pending SO calculation
    COALESCE(SUM(CASE 
        WHEN so.state = 'sale' 
        AND so.delivery_status != 'full'
        THEN so.amount_total 
        ELSE 0 
    END), 0) AS pending_so_value,
    
    -- Total exposure
    COALESCE(SUM(CASE 
        WHEN am.move_type = 'out_invoice' 
        AND am.payment_state IN ('not_paid', 'partial')
        AND am.state = 'posted'
        THEN am.amount_residual 
        ELSE 0 
    END), 0) +
    COALESCE(SUM(CASE 
        WHEN so.state = 'sale' 
        AND so.delivery_status != 'full'
        THEN so.amount_total 
        ELSE 0 
    END), 0) AS total_exposure,
    
    rp.credit_limit - (
        COALESCE(SUM(CASE 
            WHEN am.move_type = 'out_invoice' 
            AND am.payment_state IN ('not_paid', 'partial')
            AND am.state = 'posted'
            THEN am.amount_residual 
            ELSE 0 
        END), 0) +
        COALESCE(SUM(CASE 
            WHEN so.state = 'sale' 
            AND so.delivery_status != 'full'
            THEN so.amount_total 
            ELSE 0 
        END), 0)
    ) AS available_credit,
    
    CASE 
        WHEN rp.credit_limit > 0 
        THEN ROUND((
            COALESCE(SUM(CASE 
                WHEN am.move_type = 'out_invoice' 
                AND am.payment_state IN ('not_paid', 'partial')
                AND am.state = 'posted'
                THEN am.amount_residual 
                ELSE 0 
            END), 0) +
            COALESCE(SUM(CASE 
                WHEN so.state = 'sale' 
                AND so.delivery_status != 'full'
                THEN so.amount_total 
                ELSE 0 
            END), 0)
        ) / rp.credit_limit * 100, 2)
        ELSE 0 
    END AS utilization_percentage,
    
    rp.company_id
FROM res_partner rp
LEFT JOIN account_move am ON rp.id = am.partner_id AND am.company_id = rp.company_id
LEFT JOIN sale_order so ON rp.id = so.partner_id AND so.company_id = rp.company_id
WHERE rp.customer_rank > 0
GROUP BY rp.id, rp.name, rp.credit_limit, rp.company_id;

COMMENT ON VIEW v_credit_exposure_summary IS 'Real-time credit exposure by customer';
```

### 11.4 VAT Summary View

```sql
CREATE OR REPLACE VIEW v_vat_monthly_summary AS
SELECT 
    vt.company_id,
    DATE_TRUNC('month', vt.transaction_date) AS month,
    SUM(CASE WHEN vt.vat_nature = 'output' THEN vt.vat_amount ELSE 0 END) AS output_vat,
    SUM(CASE WHEN vt.vat_nature = 'input' THEN vt.vat_amount ELSE 0 END) AS input_vat,
    SUM(CASE WHEN vt.vat_nature = 'input_fixed' THEN vt.vat_amount ELSE 0 END) AS input_vat_fixed,
    SUM(CASE WHEN vt.vat_nature = 'output' THEN vt.vat_amount ELSE 0 END) -
    SUM(CASE WHEN vt.vat_nature IN ('input', 'input_fixed') THEN vt.vat_amount ELSE 0 END) AS net_vat
FROM vat_transaction vt
WHERE vt.state = 'posted'
GROUP BY vt.company_id, DATE_TRUNC('month', vt.transaction_date)
ORDER BY month DESC;

COMMENT ON VIEW v_vat_monthly_summary IS 'Monthly VAT input/output summary for reconciliation';
```

### 11.5 Product Cost History View

```sql
CREATE OR REPLACE VIEW v_product_cost_history AS
SELECT 
    lcl.product_id,
    pt.name AS product_name,
    pp.default_code AS product_code,
    lc.arrival_date,
    lcm.name AS lc_number,
    lcl.fob_value_foreign AS fob_value,
    lcl.cif_value_foreign AS cif_value,
    lcl.assessable_value,
    lcl.total_duties,
    lcl.total_local_charges,
    lcl.lc_charges_allocated AS lc_charges,
    lcl.landed_cost_total,
    lcl.landed_cost_per_unit,
    lc.exchange_rate_customs,
    hcm.code AS hs_code,
    lc.company_id
FROM landing_cost_line lcl
JOIN landing_cost lc ON lcl.landing_cost_id = lc.id
LEFT JOIN lc_management lcm ON lc.lc_id = lcm.id
JOIN product_product pp ON lcl.product_id = pp.id
JOIN product_template pt ON pp.product_tmpl_id = pt.id
LEFT JOIN hs_code_master hcm ON lcl.hs_code_id = hcm.id
WHERE lc.state = 'posted'
ORDER BY lc.arrival_date DESC, lcl.product_id;

COMMENT ON VIEW v_product_cost_history IS 'Historical landed costs by product for pricing analysis';
```

---

## 12. DATABASE SIZING ESTIMATES

### 12.1 Table Size Estimates

| Table Category | Table Name | Initial Rows | 5-Year Rows | Avg Row Size | Initial Size | 5-Year Size |
|----------------|------------|--------------|-------------|--------------|--------------|-------------|
| **Core Master** | res_partner | 5,000 | 25,000 | 2 KB | 10 MB | 50 MB |
| **Core Master** | product_template | 500 | 2,000 | 1.5 KB | 750 KB | 3 MB |
| **Core Master** | product_product | 1,000 | 5,000 | 500 B | 500 KB | 2.5 MB |
| **Sales** | sale_order | 50,000 | 500,000 | 800 B | 40 MB | 400 MB |
| **Sales** | sale_order_line | 200,000 | 2,000,000 | 600 B | 120 MB | 1.2 GB |
| **Sales** | crm_lead | 10,000 | 50,000 | 1.5 KB | 15 MB | 75 MB |
| **Purchase** | purchase_order | 10,000 | 60,000 | 800 B | 8 MB | 48 MB |
| **Purchase** | purchase_order_line | 50,000 | 300,000 | 600 B | 30 MB | 180 MB |
| **Inventory** | stock_picking | 100,000 | 1,000,000 | 600 B | 60 MB | 600 MB |
| **Inventory** | stock_move | 500,000 | 5,000,000 | 400 B | 200 MB | 2 GB |
| **Inventory** | stock_quant | 10,000 | 50,000 | 200 B | 2 MB | 10 MB |
| **Inventory** | stock_lot | 50,000 | 300,000 | 300 B | 15 MB | 90 MB |
| **MRP** | mrp_production | 5,000 | 30,000 | 800 B | 4 MB | 24 MB |
| **MRP** | mrp_workorder | 10,000 | 60,000 | 600 B | 6 MB | 36 MB |
| **MRP** | mrp_bom | 200 | 1,000 | 500 B | 100 KB | 500 KB |
| **Accounting** | account_move | 200,000 | 2,000,000 | 800 B | 160 MB | 1.6 GB |
| **Accounting** | account_move_line | 1,000,000 | 10,000,000 | 500 B | 500 MB | 5 GB |
| **Accounting** | account_payment | 100,000 | 1,000,000 | 400 B | 40 MB | 400 MB |
| **LC Management** | lc_management | 500 | 3,000 | 1.5 KB | 750 KB | 4.5 MB |
| **LC Management** | lc_amendment | 100 | 600 | 800 B | 80 KB | 480 KB |
| **LC Management** | lc_document | 2,000 | 12,000 | 5 KB* | 10 MB | 60 MB* |
| **LC Management** | lc_bank_charges | 2,000 | 12,000 | 500 B | 1 MB | 6 MB |
| **LC Management** | lc_cost_line | 2,000 | 12,000 | 600 B | 1.2 MB | 7.2 MB |
| **LC Management** | lc_alert | 5,000 | 30,000 | 400 B | 2 MB | 12 MB |
| **Landing Cost** | landing_cost | 300 | 1,800 | 1 KB | 300 KB | 1.8 MB |
| **Landing Cost** | landing_cost_line | 2,000 | 12,000 | 800 B | 1.6 MB | 9.6 MB |
| **Landing Cost** | landing_cost_component | 1,000 | 6,000 | 500 B | 500 KB | 3 MB |
| **Landing Cost** | hs_code_master | 500 | 1,000 | 800 B | 400 KB | 800 KB |
| **Credit Control** | credit_approval | 1,000 | 6,000 | 800 B | 800 KB | 4.8 MB |
| **Credit Control** | credit_limit_history | 2,000 | 12,000 | 600 B | 1.2 MB | 7.2 MB |
| **VAT** | mushak_six_three | 50,000 | 500,000 | 800 B | 40 MB | 400 MB |
| **VAT** | mushak_nine_one | 60 | 300 | 2 KB | 120 KB | 600 KB |
| **VAT** | mushak_six_two_one | 60 | 300 | 500 B | 30 KB | 150 KB |
| **VAT** | mushak_six_two_one_line | 50,000 | 300,000 | 600 B | 30 MB | 180 MB |
| **VAT** | vat_transaction | 200,000 | 1,200,000 | 400 B | 80 MB | 480 MB |

**Note:** * Document sizes include file attachments stored in BYTEA

### 12.2 Total Database Size Estimate

| Timeframe | Core Tables | Custom Tables | Indexes | Total |
|-----------|-------------|---------------|---------|-------|
| **Initial (Year 0)** | 350 MB | 100 MB | 150 MB | **600 MB** |
| **Year 1** | 500 MB | 150 MB | 200 MB | **850 MB** |
| **Year 3** | 2 GB | 400 MB | 600 MB | **3 GB** |
| **Year 5** | 10 GB | 1 GB | 2 GB | **13 GB** |

### 12.3 Growth Projections

```
Year 1:    850 MB   (Base operations)
Year 2:    1.5 GB   (Growth phase)
Year 3:    3 GB     (Expanded operations)
Year 4:    6 GB     (3x growth target)
Year 5:    13 GB    (Full capacity)
Year 6-10: 25-50 GB (Long-term retention)
```

### 12.4 Storage Recommendations

| Component | Recommendation |
|-----------|----------------|
| **Database Storage** | 100 GB SSD (NVMe preferred) |
| **Archive Storage** | 500 GB for 7-year retention |
| **Backup Storage** | 200 GB (incremental backups) |
| **File Store** | 50 GB for attachments |
| **Log Storage** | 20 GB for audit logs |

---

## 13. APPENDICES

### Appendix A: Complete Custom Module Table Summary

| Module | Table Name | Purpose | Key Fields | Est. Rows (5Yr) |
|--------|------------|---------|------------|-----------------|
| LC | lc_management | LC master | name, lc_value, state, partner_id | 3,000 |
| LC | lc_amendment | Amendment tracking | lc_id, amendment_type, old/new values | 600 |
| LC | lc_document | Document storage | lc_id, document_type, file_data | 12,000 |
| LC | lc_bank_charges | Bank charge tracking | lc_id, charge_type, amount | 12,000 |
| LC | lc_cost_line | Cost breakdown | lc_id, cost_type, amount_bdt | 12,000 |
| LC | lc_alert | Alert tracking | lc_id, alert_type, alert_date | 30,000 |
| Landing | landing_cost | Landing cost header | lc_id, total_landed_cost, state | 1,800 |
| Landing | landing_cost_line | Per-product costs | landing_cost_id, product_id, landed_cost_per_unit | 12,000 |
| Landing | landing_cost_component | Common cost allocation | landing_cost_id, component_type, amount | 6,000 |
| Landing | hs_code_master | HS code with duty rates | code, cd_rate, rd_rate, sd_rate, vat_rate | 1,000 |
| Credit | credit_approval | Approval workflow | customer_id, requested_amount, state | 6,000 |
| Credit | credit_limit_history | Limit change audit | customer_id, old/new_limit, change_reason | 12,000 |
| VAT | mushak_six_three | Tax invoice | move_id, form_number, total_vat_amount | 500,000 |
| VAT | mushak_nine_one | Monthly return | report_month/year, net_vat_payable | 300 |
| VAT | mushak_six_two_one | Purchase register header | report_month/year | 300 |
| VAT | mushak_six_two_one_line | Purchase register lines | mushak_form_id, invoice_number, vat_amount | 300,000 |
| VAT | vat_transaction | VAT transaction log | move_id, vat_nature, vat_amount | 1,200,000 |
| VAT | ait_transaction | AIT transaction log | move_id, ait_amount | 600,000 |

### Appendix B: Database Creation Script Template

```sql
-- =====================================================
-- Smart Distribution ERP Database Creation Script
-- PostgreSQL 15+
-- =====================================================

-- Create database
CREATE DATABASE smart_distribution_erp
    WITH 
    OWNER = odoo
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.UTF-8'
    LC_CTYPE = 'en_US.UTF-8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- Connect to database
\c smart_distribution_erp;

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS pg_trgm;      -- For text search
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;  -- For query stats
CREATE EXTENSION IF NOT EXISTS btree_gin;    -- For GIN indexes

-- Create schema for custom modules
CREATE SCHEMA IF NOT EXISTS sd_custom;

-- Set default privileges
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO odoo;
ALTER DEFAULT PRIVILEGES IN SCHEMA sd_custom GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO odoo;

-- Create tablespace for large tables (if separate storage available)
-- CREATE TABLESPACE ts_large LOCATION '/var/lib/postgresql/data/large';
```

### Appendix C: Migration Checklist

| # | Task | Verification |
|---|------|------------|
| 1 | Create all custom tables | `\dt sd_custom.*` |
| 2 | Create all indexes | `\di` shows indexes |
| 3 | Verify foreign key constraints | `\d <table>` shows FKs |
| 4 | Create views | `\dv` shows views |
| 5 | Set table comments | `\dd+ <table>` |
| 6 | Grant permissions | `\dp` shows permissions |
| 7 | Run ANALYZE | Query planner stats updated |
| 8 | Test sample queries | Performance < 100ms |

### Appendix D: Performance Benchmarks

| Query Type | Target Time | Test Query |
|------------|-------------|------------|
| LC list by state | < 50ms | `SELECT * FROM lc_management WHERE state = 'opened'` |
| Customer credit check | < 20ms | `SELECT * FROM v_credit_exposure_summary WHERE partner_id = X` |
| Product cost lookup | < 30ms | `SELECT * FROM v_product_cost_history WHERE product_id = X` |
| Monthly VAT summary | < 100ms | `SELECT * FROM v_vat_monthly_summary WHERE month = '2026-01'` |
| Landing cost report | < 200ms | `SELECT * FROM v_landed_cost_analysis WHERE arrival_date >= '2026-01-01'` |
| Dashboard stats | < 500ms | `SELECT COUNT(*), SUM(lc_value) FROM lc_management WHERE state = 'opened'` |

---

**End of Document - DB-001 Complete Database Schema Design**

**Document Control:**
- Version: 1.0
- Last Updated: February 03, 2026
- Next Review: March 03, 2026
- Approved By: Lead Technical Architect, Unisoft Solutions

