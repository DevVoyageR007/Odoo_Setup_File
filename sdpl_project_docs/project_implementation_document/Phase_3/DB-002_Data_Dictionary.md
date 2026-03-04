# DATA DICTIONARY (DB-002)
## Smart Distribution ERP Implementation
### Enterprise Data Model Reference

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | DB-002 |
| Version | 1.0 |
| Status | Final |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Custom `sd_credit_control` replaced by OCA `account_credit_control` + `partner_credit_limit`; `sd_approval_workflow` replaced by OCA `base_tier_validation`; `sd_expiry_alert` replaced by native Odoo 19 `product_expiry`.
| Author | Lead Database Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Reference |
| Related Documents | DEV-003 Database Design Standards, BRD, URD |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [How to Use This Dictionary](#2-how-to-use-this-dictionary)
3. [Data Dictionary Organization](#3-data-dictionary-organization)
4. [Core Odoo Models](#4-core-odoo-models)
5. [Sales Module Models](#5-sales-module-models)
6. [Purchase Module Models](#6-purchase-module-models)
7. [Inventory Module Models](#7-inventory-module-models)
8. [Manufacturing Module Models](#8-manufacturing-module-models)
9. [Accounting Module Models](#9-accounting-module-models)
10. [Custom Module Models - LC Management](#10-custom-module-models---lc-management)
11. [Custom Module Models - Landing Cost](#11-custom-module-models---landing-cost)
12. [Custom Module Models - Credit Control](#12-custom-module-models---credit-control)
13. [Custom Module Models - Bangladesh VAT](#13-custom-module-models---bangladesh-vat)
14. [Field Conventions and Naming Patterns](#14-field-conventions-and-naming-patterns)
15. [Constraints Summary](#15-constraints-summary)
16. [Selection Values Reference](#16-selection-values-reference)
17. [Sample Data](#17-sample-data)
18. [Appendices](#18-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This Data Dictionary provides a comprehensive reference of all database entities, attributes, relationships, and constraints for the Smart Distribution ERP Implementation. It serves as the authoritative source for:

- Database schema understanding
- Field definitions and data types
- Relationship mappings between entities
- Data validation rules and constraints
- Sample data patterns

### 1.2 Scope

This dictionary documents **27+ data models** with **350+ fields** across:

| Category | Models | Fields | Description |
|----------|--------|--------|-------------|
| Core Odoo | 5 | 85+ | Base entity models |
| Sales | 2 | 45+ | Order-to-cash process |
| Purchase | 2 | 40+ | Procure-to-pay process |
| Inventory | 6 | 90+ | Stock management |
| Manufacturing | 2 | 35+ | Production planning |
| Accounting | 3 | 55+ | Financial transactions |
| LC Management | 6 | 85+ | Letter of Credit lifecycle |
| Landing Cost | 4 | 60+ | Import duty calculation |
| Credit Control | 2 | 25+ | Credit approval workflow |
| Bangladesh VAT | 3 | 35+ | Tax compliance |

### 1.3 Target Audience

- **Database Administrators:** Schema management and optimization
- **Backend Developers:** Model development and API integration
- **Report Developers:** Data extraction and reporting
- **Data Migration Team:** Mapping source to target systems
- **Quality Assurance:** Test data generation and validation

---

## 2. HOW TO USE THIS DICTIONARY

### 2.1 Field Documentation Format

Each field is documented using the following format:

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |

**Legend:**
- **Field Name:** Technical name (snake_case) used in code
- **Label:** Display name shown in UI
- **Type:** Odoo field type (PostgreSQL type in parentheses)
- **Stored:** Y (stored in database) / N (computed on-the-fly)
- **Required:** Y (mandatory) / N (optional)
- **Default:** Default value if not specified
- **Constraints:** Validation rules (unique, check constraints)
- **Help Text:** Description for end users
- **Related Model:** Target model for relational fields
- **Index:** Y (indexed for performance) / N (not indexed)

### 2.2 Model Documentation Format

Each model includes:
1. **Overview:** Purpose and business context
2. **Technical Details:** Table name, module, row estimates
3. **Field Definitions:** Complete field documentation table
4. **Relationships:** Connected models and relationship types
5. **Constraints:** Unique constraints and check constraints
6. **Indexes:** Performance optimization indexes

---

## 3. DATA DICTIONARY ORGANIZATION

Models are documented in alphabetical order by model name within each module category:

### 3.1 Model Categories

| Category | Prefix | Example |
|----------|--------|---------|
| Core | `res_` | res_partner, res_users |
| Sales | `sale_` | sale_order, sale_order_line |
| Purchase | `purchase_` | purchase_order, purchase_order_line |
| Inventory | `stock_` | stock_picking, stock_move |
| Manufacturing | `mrp_` | mrp_bom, mrp_production |
| Accounting | `account_` | account_move, account_move_line |
| LC Management | `lc_` | lc_management, lc_amendment |
| Landing Cost | `landing_` | landing_cost, landing_cost_line |
| Credit Control | `credit_` | credit_approval |
| Bangladesh VAT | `mushak_` | mushak_six_three, mushak_nine_one |

---

## 4. CORE ODOO MODELS

### 4.1 RES_PARTNER (res_partner)

**Overview:** Master data for all business partners including customers, vendors, suppliers, banks, and contacts. Central entity for all business relationships.

**Technical Details:**
- **Table Name:** res_partner
- **Model:** res.partner
- **Module:** Base
- **Estimated Rows:** 500 initial, 3,000 in 5 years
- **Key Relationships:** Central hub connected to all transaction modules

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Name | Char (VARCHAR 255) | Y | Y | - | - | Partner name | - | Y |
| display_name | Display Name | Char (VARCHAR 255) | N | N | Computed | - | Computed display name | - | N |
| ref | Reference | Char (VARCHAR 64) | Y | N | - | Unique per company | Internal reference | - | Y |
| company_id | Company | Many2one | Y | N | Current | - | Associated company | res.company | Y |
| user_id | Salesperson | Many2one | Y | N | - | - | Assigned salesperson | res.users | Y |
| team_id | Sales Team | Many2one | Y | N | - | - | Sales team | crm.team | N |
| supplier_rank | Supplier Rank | Integer | Y | N | 0 | >= 0 | Priority as supplier | - | N |
| customer_rank | Customer Rank | Integer | Y | N | 0 | >= 0 | Priority as customer | - | N |
| is_company | Is Company | Boolean (BOOLEAN) | Y | N | False | - | Check if company | - | Y |
| parent_id | Related Company | Many2one | Y | N | - | Self-reference | Parent company | res.partner | Y |
| type | Address Type | Selection (VARCHAR 32) | Y | N | contact | - | Contact, Delivery, Invoice | - | N |
| street | Street | Char (VARCHAR 128) | Y | N | - | - | Street address | - | N |
| street2 | Street2 | Char (VARCHAR 128) | Y | N | - | - | Additional address | - | N |
| city | City | Char (VARCHAR 64) | Y | N | - | - | City name | - | N |
| state_id | State | Many2one | Y | N | - | - | State/Province | res.country.state | N |
| zip | ZIP | Char (VARCHAR 24) | Y | N | - | - | Postal code | - | N |
| country_id | Country | Many2one | Y | N | - | - | Country | res.country | Y |
| phone | Phone | Char (VARCHAR 64) | Y | N | - | - | Phone number | - | N |
| mobile | Mobile | Char (VARCHAR 64) | Y | N | - | - | Mobile number | - | N |
| email | Email | Char (VARCHAR 256) | Y | N | - | Email format | Email address | - | Y |
| website | Website | Char (VARCHAR 255) | Y | N | - | URL format | Website URL | - | N |
| vat | Tax ID | Char (VARCHAR 64) | Y | N | - | - | VAT/TIN number | - | N |
| category_id | Tags | Many2many | Y | N | - | - | Partner categories | res.partner.category | N |
| credit_limit | Credit Limit | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Maximum credit allowed | - | N |
| credit | Total Receivable | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total amount owed | - | N |
| debit | Total Payable | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total amount to pay | - | N |
| currency_id | Currency | Many2one | Y | N | Company | - | Partner currency | res.currency | N |
| lang | Language | Selection (VARCHAR 16) | Y | N | en_US | - | Preferred language | - | N |
| tz | Timezone | Selection (VARCHAR 64) | Y | N | - | - | Timezone | - | N |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Active/Archived | - | Y |
| employee | Employee | Boolean (BOOLEAN) | Y | N | False | - | Mark as employee | - | N |
| function | Job Position | Char (VARCHAR 128) | Y | N | - | - | Job title | - | N |
| title | Title | Many2one | Y | N | - | - | Contact title | res.partner.title | N |
| comment | Notes | Text (TEXT) | Y | N | - | - | Free text notes | - | N |
| partner_share | Share Partner | Boolean (BOOLEAN) | Y | N | True | - | Share with all users | - | N |
| commercial_partner_id | Commercial Entity | Many2one | Y | N | Computed | - | Commercial company | res.partner | Y |
| create_uid | Created By | Many2one | Y | N | - | - | User who created | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation timestamp | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Last update timestamp | - | N |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_area | Area | Char (VARCHAR 64) | Y | Y | - | - | Geographic area/territory | - | Y |
| x_sd_block | Block | Char (VARCHAR 64) | Y | Y | - | - | Block/Zone within area | - | Y |
| x_sd_sales_officer | Sales Officer | Many2one | Y | Y | - | - | Assigned sales officer | res.users | Y |
| x_sd_incharge_name | In-charge Name | Char (VARCHAR 128) | Y | N | - | - | Area in-charge name | - | N |
| x_sd_contact_person | Contact Person | Char (VARCHAR 128) | Y | Y | - | - | Primary contact person | - | N |
| x_sd_payment_terms | Payment Terms | Many2one | Y | Y | - | - | Payment terms | account.payment.term | N |
| x_sd_customer_type | Customer Type | Selection (VARCHAR 32) | Y | Y | retailer | - | Retailer, Wholesaler, Distributor | - | Y |
| x_sd_credit_limit_alert | Credit Alert Threshold | Float (NUMERIC 5,2) | Y | N | 80 | 0-100 | Credit limit warning % | - | N |
| x_sd_tin | TIN | Char (VARCHAR 32) | Y | N | - | - | Taxpayer Identification Number | - | N |
| x_sd_bin | BIN | Char (VARCHAR 32) | Y | N | - | - | Business Identification Number | - | N |

**Constraints:**
```sql
CONSTRAINT res_partner_pkey PRIMARY KEY (id)
CONSTRAINT res_partner_ref_company_uniq UNIQUE (ref, company_id)
CONSTRAINT res_partner_check_name CHECK (name IS NOT NULL)
```

**Indexes:**
```sql
CREATE INDEX idx_res_partner_name ON res_partner(name);
CREATE INDEX idx_res_partner_company ON res_partner(company_id);
CREATE INDEX idx_res_partner_user ON res_partner(user_id);
CREATE INDEX idx_res_partner_country ON res_partner(country_id);
CREATE INDEX idx_res_partner_active ON res_partner(active) WHERE active = TRUE;
CREATE INDEX idx_res_partner_customer ON res_partner(customer_rank) WHERE customer_rank > 0;
CREATE INDEX idx_res_partner_supplier ON res_partner(supplier_rank) WHERE supplier_rank > 0;
```

---

### 4.2 RES_USERS (res_users)

**Overview:** System users and their authentication credentials. Links to partner for contact information.

**Technical Details:**
- **Table Name:** res_users
- **Model:** res.users
- **Module:** Base
- **Estimated Rows:** 80 initial, 150 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| partner_id | Partner | Many2one | Y | Y | - | Unique | Related partner | res.partner | Y |
| login | Login | Char (VARCHAR 64) | Y | Y | - | Unique | User login name | - | Y |
| password | Password | Char (VARCHAR 255) | Y | N | - | - | Encrypted password | - | N |
| company_id | Default Company | Many2one | Y | Y | - | - | Default company | res.company | Y |
| company_ids | Allowed Companies | Many2many | Y | N | - | - | Accessible companies | res.company | N |
| groups_id | Groups | Many2many | Y | N | - | - | Access groups | res.groups | N |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Can login | - | Y |
| share | Share User | Boolean (BOOLEAN) | Y | N | False | - | External user (portal) | - | N |
| signature | Signature | Html (TEXT) | Y | N | - | - | Email signature | - | N |
| action_id | Home Action | Many2one | Y | N | - | - | Default action | ir.actions | N |
| notification_type | Notification | Selection (VARCHAR 16) | Y | N | email | - | Email or Inbox | - | N |
| odoobot_state | Bot Status | Selection (VARCHAR 32) | Y | N | - | - | Odoo bot onboarding | - | N |
| tz | Timezone | Selection (VARCHAR 64) | Y | N | - | - | User timezone | - | N |
| lang | Language | Selection (VARCHAR 16) | Y | N | en_US | - | User language | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT res_users_pkey PRIMARY KEY (id)
CONSTRAINT res_users_login_key UNIQUE (login)
CONSTRAINT res_users_partner_id_unique UNIQUE (partner_id)
```

---

### 4.3 RES_COMPANY (res_company)

**Overview:** Company/organization entity for multi-company support. Stores company-specific settings and branding.

**Technical Details:**
- **Table Name:** res_company
- **Model:** res.company
- **Module:** Base
- **Estimated Rows:** 1-5 (single company expected)

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Company Name | Char (VARCHAR 255) | Y | Y | - | - | Company name | - | Y |
| partner_id | Partner | Many2one | Y | Y | - | Unique | Related partner | res.partner | Y |
| parent_id | Parent Company | Many2one | Y | N | - | Self-ref | Parent company | res.company | N |
| currency_id | Currency | Many2one | Y | Y | - | - | Default currency | res.currency | Y |
| email | Email | Char (VARCHAR 256) | Y | N | - | Email format | Company email | - | N |
| phone | Phone | Char (VARCHAR 64) | Y | N | - | - | Company phone | - | N |
| mobile | Mobile | Char (VARCHAR 64) | Y | N | - | - | Company mobile | - | N |
| website | Website | Char (VARCHAR 255) | Y | N | - | URL format | Company website | - | N |
| vat | Tax ID | Char (VARCHAR 64) | Y | N | - | - | VAT/TIN number | - | N |
| street | Street | Char (VARCHAR 128) | Y | N | - | - | Street address | - | N |
| street2 | Street2 | Char (VARCHAR 128) | Y | N | - | - | Additional address | - | N |
| city | City | Char (VARCHAR 64) | Y | N | - | - | City | - | N |
| zip | ZIP | Char (VARCHAR 24) | Y | N | - | - | Postal code | - | N |
| country_id | Country | Many2one | Y | N | - | - | Country | res.country | N |
| state_id | State | Many2one | Y | N | - | - | State | res.country.state | N |
| logo | Logo | Binary (BYTEA) | Y | N | - | - | Company logo | - | N |
| logo_web | Logo Web | Binary (BYTEA) | N | N | Computed | - | Web-optimized logo | - | N |
| font | Font | Many2one | Y | N | - | - | Report font | res.font | N |
| external_report_layout_id | Document Layout | Many2one | Y | N | - | - | Report template | ir.ui.view | N |
| report_header | Report Header | Text (TEXT) | Y | N | - | - | Header for reports | - | N |
| report_footer | Report Footer | Text (TEXT) | Y | N | - | - | Footer for reports | - | N |
| company_registry | Company Registry | Char (VARCHAR 64) | Y | N | - | - | Registration number | - | N |
| paperformat_id | Paper Format | Many2one | Y | N | - | - | Default paper format | report.paperformat | N |
| sequence | Sequence | Integer | Y | N | 10 | - | Display sequence | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_tin | TIN | Char (VARCHAR 32) | Y | N | - | - | Taxpayer Identification Number | - | N |
| x_sd_bin | BIN | Char (VARCHAR 32) | Y | N | - | - | Business Identification Number | - | N |
| x_sd_vat_registration_date | VAT Registration Date | Date (DATE) | Y | N | - | - | Date of VAT registration | - | N |
| x_sd_customs_agent | Customs Agent | Char (VARCHAR 128) | Y | N | - | - | Default C&F agent | - | N |
| x_sd_default_bank | Default Bank | Many2one | Y | N | - | - | Primary bank for LCs | res.partner.bank | N |

**Constraints:**
```sql
CONSTRAINT res_company_pkey PRIMARY KEY (id)
CONSTRAINT res_company_name_uniq UNIQUE (name)
CONSTRAINT res_company_partner_id_uniq UNIQUE (partner_id)
```

---

### 4.4 PRODUCT_TEMPLATE (product_template)

**Overview:** Product template defining the generic product information. Product variants inherit from this template.

**Technical Details:**
- **Table Name:** product_template
- **Model:** product.template
- **Module:** Product
- **Estimated Rows:** 200 initial, 500 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Product Name | Char (VARCHAR 255) | Y | Y | - | - | Product name | - | Y |
| default_code | Internal Reference | Char (VARCHAR 64) | Y | N | - | Unique per company | SKU/Internal code | - | Y |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Available for sale | - | Y |
| barcode | Barcode | Char (VARCHAR 64) | Y | N | - | Unique | Product barcode | - | Y |
| company_id | Company | Many2one | Y | N | - | - | Company ownership | res.company | Y |
| categ_id | Product Category | Many2one | Y | Y | - | - | Product category | product.category | Y |
| currency_id | Currency | Many2one | Y | N | Company | - | Product currency | res.currency | N |
| list_price | Sales Price | Monetary (NUMERIC 16,4) | Y | N | 1.0 | >= 0 | Base sales price | - | N |
| standard_price | Cost | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Product cost | - | N |
| type | Product Type | Selection (VARCHAR 32) | Y | Y | consu | - | Storable, Consumable, Service | - | Y |
| uom_id | Unit of Measure | Many2one | Y | Y | Default | - | Default UoM | uom.uom | Y |
| uom_po_id | Purchase UoM | Many2one | Y | Y | UOM | - | Purchase unit | uom.uom | N |
| description | Description | Text (TEXT) | Y | N | - | - | Internal notes | - | N |
| description_sale | Description for Quotations | Text (TEXT) | Y | N | - | - | Sales description | - | N |
| description_purchase | Description for Vendors | Text (TEXT) | Y | N | - | - | Purchase description | - | N |
| sale_ok | Can be Sold | Boolean (BOOLEAN) | Y | N | True | - | Available in sales | - | Y |
| purchase_ok | Can be Purchased | Boolean (BOOLEAN) | Y | N | True | - | Available in purchases | - | Y |
| tracking | Tracking | Selection (VARCHAR 32) | Y | Y | none | - | Lot/Serial tracking | - | Y |
| invoice_policy | Invoicing Policy | Selection (VARCHAR 32) | Y | N | order | - | Order or Delivery based | - | N |
| expense_policy | Re-Invoice Expenses | Selection (VARCHAR 32) | Y | N | no | - | Expense re-invoicing | - | N |
| taxes_id | Customer Taxes | Many2many | Y | N | - | - | Default sales taxes | account.tax | N |
| supplier_taxes_id | Vendor Taxes | Many2many | Y | N | - | - | Default purchase taxes | account.tax | N |
| property_account_income_id | Income Account | Many2one | Y | N | - | - | Sales account | account.account | N |
| property_account_expense_id | Expense Account | Many2one | Y | N | - | - | Cost account | account.account | N |
| property_account_creditor_price_difference | Price Difference Account | Many2one | Y | N | - | - | Purchase price variance | account.account | N |
| valuation | Inventory Valuation | Selection (VARCHAR 32) | Y | N | manual | - | Costing method | - | N |
| cost_method | Costing Method | Selection (VARCHAR 32) | Y | N | standard | - | Standard, FIFO, AVCO | - | N |
| sale_line_warn | Sales Order Line | Selection (VARCHAR 32) | Y | N | no | - | Warning on sales | - | N |
| purchase_line_warn | Purchase Order Line | Selection (VARCHAR 32) | Y | N | no | - | Warning on purchase | - | N |
| sale_delay | Customer Lead Time | Float (NUMERIC 10,2) | Y | N | 0 | >= 0 | Days to deliver | - | N |
| produce_delay | Manufacturing Lead Time | Float (NUMERIC 10,2) | Y | N | 0 | >= 0 | Days to manufacture | - | N |
| weight | Weight | Float (NUMERIC 10,3) | Y | N | 0 | >= 0 | Weight in kg | - | N |
| volume | Volume | Float (NUMERIC 10,6) | Y | N | 0 | >= 0 | Volume in m3 | - | N |
| hs_code | HS Code | Char (VARCHAR 32) | Y | N | - | - | Harmonized System code | - | N |
| responsible_id | Responsible | Many2one | Y | N | - | - | Product manager | res.users | N |
| property_stock_production | Production Location | Many2one | Y | N | - | - | Production virtual location | stock.location | N |
| property_stock_inventory | Inventory Location | Many2one | Y | N | - | - | Inventory virtual location | stock.location | N |
| available_in_pos | Available in POS | Boolean (BOOLEAN) | Y | N | False | - | Show in POS | - | N |
| sequence | Sequence | Integer | Y | N | 1 | - | Display priority | - | N |
| color | Color Index | Integer | Y | N | 0 | - | Kanban color | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_brand_id | Brand | Many2one | Y | N | - | - | Product brand | product.brand | Y |
| x_sd_hs_code_master_id | HS Code Master | Many2one | Y | N | - | - | HS code reference | hs.code.master | Y |
| x_sd_min_stock | Minimum Stock | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Reorder point | - | N |
| x_sd_max_stock | Maximum Stock | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Maximum stock level | - | N |
| x_sd_reorder_qty | Reorder Quantity | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Quantity to reorder | - | N |
| x_sd_expiry_alert_days | Expiry Alert Days | Integer | Y | N | 90 | >= 0 | Days before expiry alert (v2.0: managed by native Odoo 19 `product_expiry` module) | - | N |
| x_sd_landed_cost_percent | Landed Cost % | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | Estimated landed cost % | - | N |
| x_sd_default_warehouse_id | Default Warehouse | Many2one | Y | N | - | - | Preferred warehouse | stock.warehouse | N |
| x_sd_mrp_type | MRP Type | Selection (VARCHAR 32) | Y | N | buy | - | Buy, Make, Both | - | N |
| x_sd_batch_mandatory | Batch Mandatory | Boolean (BOOLEAN) | Y | N | False | - | Require batch on receipt | - | N |

**Constraints:**
```sql
CONSTRAINT product_template_pkey PRIMARY KEY (id)
CONSTRAINT product_template_default_code_company_uniq UNIQUE (default_code, company_id)
CONSTRAINT product_template_barcode_company_uniq UNIQUE (barcode, company_id)
CONSTRAINT product_template_check_list_price CHECK (list_price >= 0)
CONSTRAINT product_template_check_standard_price CHECK (standard_price >= 0)
```

**Indexes:**
```sql
CREATE INDEX idx_product_template_name ON product_template(name);
CREATE INDEX idx_product_template_categ ON product_template(categ_id);
CREATE INDEX idx_product_template_company ON product_template(company_id);
CREATE INDEX idx_product_template_active ON product_template(active) WHERE active = TRUE;
CREATE INDEX idx_product_template_sale_ok ON product_template(sale_ok) WHERE sale_ok = TRUE;
CREATE INDEX idx_product_template_type ON product_template(type);
```

---

### 4.5 PRODUCT_PRODUCT (product_product)

**Overview:** Product variants (concrete products). Links to template and defines specific attribute combinations.

**Technical Details:**
- **Table Name:** product_product
- **Model:** product.product
- **Module:** Product
- **Estimated Rows:** 350 initial, 1,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| product_tmpl_id | Product Template | Many2one | Y | Y | - | - | Product template | product.template | Y |
| default_code | Internal Reference | Char (VARCHAR 64) | Y | N | - | Unique per company | SKU/Variant code | - | Y |
| barcode | Barcode | Char (VARCHAR 64) | Y | N | - | Unique | Variant barcode | - | Y |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Available | - | Y |
| product_template_attribute_value_ids | Attribute Values | Many2many | Y | N | - | - | Variant attributes | product.template.attribute.value | N |
| combination_indices | Combination Indices | Char (VARCHAR 255) | Y | N | - | - | Attribute index | - | N |
| image_variant_1920 | Variant Image | Binary (BYTEA) | Y | N | - | - | Product image | - | N |
| is_product_variant | Is Product Variant | Boolean (BOOLEAN) | N | N | True | - | Always true for variants | - | N |
| volume | Volume | Float (NUMERIC 10,6) | N | N | From template | - | Variant volume | - | N |
| weight | Weight | Float (NUMERIC 10,3) | N | N | From template | - | Variant weight | - | N |
| product_template_variant_value_ids | Product Template Attribute Values | Many2many | Y | N | - | - | Variant values | product.template.attribute.value | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT product_product_pkey PRIMARY KEY (id)
CONSTRAINT product_product_default_code_company_uniq UNIQUE (default_code, company_id)
CONSTRAINT product_product_barcode_company_uniq UNIQUE (barcode, company_id)
CONSTRAINT product_product_combination_unique UNIQUE (product_tmpl_id, combination_indices)
```


---

## 5. SALES MODULE MODELS

### 5.1 SALE_ORDER (sale_order)

**Overview:** Sales orders representing customer purchase commitments. Core document in order-to-cash process.

**Technical Details:**
- **Table Name:** sale_order
- **Model:** sale.order
- **Module:** Sales
- **Estimated Rows:** 10,000 initial, 50,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Order Reference | Char (VARCHAR 255) | Y | Y | Sequence | Unique | Sales order number | - | Y |
| origin | Source Document | Char (VARCHAR 255) | Y | N | - | - | Original reference | - | N |
| client_order_ref | Customer Reference | Char (VARCHAR 255) | Y | N | - | - | Customer's PO number | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Order status | - | Y |
| date_order | Order Date | Datetime (TIMESTAMP) | Y | Y | NOW() | - | Order creation date | - | Y |
| validity_date | Expiration | Date (DATE) | Y | N | - | - | Quotation validity | - | N |
| require_signature | Online Signature | Boolean (BOOLEAN) | Y | N | False | - | Require customer sign | - | N |
| require_payment | Online Payment | Boolean (BOOLEAN) | Y | N | False | - | Require prepayment | - | N |
| user_id | Salesperson | Many2one | Y | N | Current | - | Responsible salesperson | res.users | Y |
| partner_id | Customer | Many2one | Y | Y | - | - | Customer | res.partner | Y |
| partner_invoice_id | Invoice Address | Many2one | Y | Y | Partner | - | Billing address | res.partner | N |
| partner_shipping_id | Delivery Address | Many2one | Y | Y | Partner | - | Shipping address | res.partner | N |
| pricelist_id | Pricelist | Many2one | Y | Y | Partner | - | Price list | product.pricelist | Y |
| currency_id | Currency | Many2one | Y | Y | Pricelist | - | Order currency | res.currency | Y |
| payment_term_id | Payment Terms | Many2one | Y | N | Partner | - | Payment conditions | account.payment.term | Y |
| fiscal_position_id | Fiscal Position | Many2one | Y | N | - | - | Tax treatment | account.fiscal.position | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| team_id | Sales Team | Many2one | Y | N | User | - | Sales team | crm.team | Y |
| campaign_id | Campaign | Many2one | Y | N | - | - | Marketing campaign | utm.campaign | N |
| medium_id | Medium | Many2one | Y | N | - | - | Marketing medium | utm.medium | N |
| source_id | Source | Many2one | Y | N | - | - | Lead source | utm.source | N |
| order_line | Order Lines | One2many | Y | N | - | - | Order line items | sale.order.line | N |
| amount_untaxed | Untaxed Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Subtotal before tax | - | N |
| amount_tax | Taxes | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total tax amount | - | N |
| amount_total | Total | Monetary (NUMERIC 16,4) | N | N | Computed | - | Order total | - | N |
| currency_rate | Currency Rate | Float (NUMERIC 12,6) | N | N | Computed | - | Exchange rate | - | N |
| invoice_count | Invoice Count | Integer | N | N | Computed | - | Number of invoices | - | N |
| invoice_ids | Invoices | Many2many | Y | N | - | - | Related invoices | account.move | N |
| invoice_status | Invoice Status | Selection (VARCHAR 32) | N | N | Computed | - | Invoicing state | - | Y |
| note | Terms and Conditions | Html (TEXT) | Y | N | - | - | Default terms | - | N |
| commitment_note | Commitment Note | Text (TEXT) | Y | N | - | - | Payment commitment | - | N |
| commitment_date | Commitment Date | Date (DATE) | Y | N | - | - | Promise to pay date | - | Y |
| signed_by | Signed By | Char (VARCHAR 255) | Y | N | - | - | Signer name | - | N |
| signed_on | Signed On | Datetime (TIMESTAMP) | Y | N | - | - | Signature timestamp | - | N |
| signature | Signature | Binary (BYTEA) | Y | N | - | - | Digital signature | - | N |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_credit_approved | Credit Approved | Boolean (BOOLEAN) | Y | N | False | - | Credit control approval | - | Y |
| x_sd_credit_approved_by | Approved By | Many2one | Y | N | - | - | Credit approver | res.users | N |
| x_sd_credit_approved_date | Approval Date | Datetime (TIMESTAMP) | Y | N | - | - | When approved | - | N |
| x_sd_delivery_status | Delivery Status | Selection (VARCHAR 32) | Y | N | pending | - | Pending, Ready, Delivered | - | Y |
| x_sd_warehouse_id | Source Warehouse | Many2one | Y | Y | - | - | Fulfilling warehouse | stock.warehouse | Y |
| x_sd_area | Area | Char (VARCHAR 64) | Y | N | From partner | - | Customer area | - | Y |
| x_sd_block | Block | Char (VARCHAR 64) | Y | N | From partner | - | Customer block | - | Y |
| x_sd_sales_officer | Sales Officer | Many2one | Y | N | - | - | Assigned officer | res.users | Y |

**Constraints:**
```sql
CONSTRAINT sale_order_pkey PRIMARY KEY (id)
CONSTRAINT sale_order_name_unique UNIQUE (name)
CONSTRAINT sale_order_check_date_order CHECK (date_order IS NOT NULL)
```

**Indexes:**
```sql
CREATE INDEX idx_sale_order_name ON sale_order(name);
CREATE INDEX idx_sale_order_partner ON sale_order(partner_id);
CREATE INDEX idx_sale_order_state ON sale_order(state);
CREATE INDEX idx_sale_order_date ON sale_order(date_order);
CREATE INDEX idx_sale_order_company ON sale_order(company_id);
CREATE INDEX idx_sale_order_user ON sale_order(user_id);
CREATE INDEX idx_sale_order_team ON sale_order(team_id);
```

---

### 5.2 SALE_ORDER_LINE (sale_order_line)

**Overview:** Individual line items within a sales order.

**Technical Details:**
- **Table Name:** sale_order_line
- **Model:** sale.order.line
- **Module:** Sales
- **Estimated Rows:** 50,000 initial, 300,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| order_id | Order Reference | Many2one | Y | Y | - | On delete cascade | Parent sales order | sale.order | Y |
| name | Description | Text (TEXT) | Y | Y | - | - | Line description | - | N |
| sequence | Sequence | Integer | Y | N | 10 | - | Line number | - | N |
| display_type | Display Type | Selection (VARCHAR 32) | Y | N | - | - | Line section/note | - | N |
| product_id | Product | Many2one | Y | N | - | - | Product sold | product.product | Y |
| product_uom_qty | Quantity | Float (NUMERIC 16,4) | Y | Y | 1.0 | > 0 | Ordered quantity | - | N |
| product_uom | Unit of Measure | Many2one | Y | Y | Product | - | Sales UoM | uom.uom | N |
| price_unit | Unit Price | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Price per unit | - | N |
| price_subtotal | Subtotal | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line subtotal | - | N |
| price_total | Total | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line total with tax | - | N |
| price_tax | Total Tax | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line tax amount | - | N |
| discount | Discount (%) | Float (NUMERIC 5,2) | Y | N | 0 | 0-100 | Line discount % | - | N |
| tax_id | Taxes | Many2many | Y | N | - | - | Applicable taxes | account.tax | N |
| company_id | Company | Many2one | Y | Y | Order | - | Company | res.company | Y |
| currency_id | Currency | Many2one | Y | Y | Order | - | Currency | res.currency | N |
| salesman_id | Salesperson | Many2one | Y | N | Order | - | Responsible | res.users | N |
| state | Status | Selection (VARCHAR 32) | Y | N | Draft | - | Line status | - | N |
| customer_lead | Lead Time | Float (NUMERIC 10,2) | Y | N | 0 | >= 0 | Delivery lead time | - | N |
| qty_delivered | Delivered | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Quantity delivered | - | N |
| qty_invoiced | Invoiced | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Quantity invoiced | - | N |
| qty_to_invoice | To Invoice | Float (NUMERIC 16,4) | N | N | Computed | - | Quantity pending invoice | - | N |
| invoice_lines | Invoice Lines | Many2many | Y | N | - | - | Linked invoice lines | account.move.line | N |
| is_downpayment | Is Down Payment | Boolean (BOOLEAN) | Y | N | False | - | Down payment line | - | Y |

**Constraints:**
```sql
CONSTRAINT sale_order_line_pkey PRIMARY KEY (id)
CONSTRAINT sale_order_line_check_product_uom_qty CHECK (product_uom_qty > 0)
CONSTRAINT sale_order_line_check_price_unit CHECK (price_unit >= 0)
```

---

## 6. PURCHASE MODULE MODELS

### 6.1 PURCHASE_ORDER (purchase_order)

**Overview:** Purchase orders sent to vendors for procurement of goods and services.

**Technical Details:**
- **Table Name:** purchase_order
- **Model:** purchase.order
- **Module:** Purchase
- **Estimated Rows:** 5,000 initial, 25,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Order Reference | Char (VARCHAR 255) | Y | Y | Sequence | Unique | PO number | - | Y |
| priority | Priority | Selection (VARCHAR 16) | Y | N | 0 | - | Urgency level | - | N |
| origin | Source Document | Char (VARCHAR 255) | Y | N | - | - | Reference document | - | N |
| partner_ref | Vendor Reference | Char (VARCHAR 255) | Y | N | - | - | Vendor's quotation | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | PO status | - | Y |
| date_order | Order Deadline | Datetime (TIMESTAMP) | Y | Y | NOW() | - | Order date | - | Y |
| date_approve | Confirmation Date | Datetime (TIMESTAMP) | Y | N | - | - | When approved | - | N |
| partner_id | Vendor | Many2one | Y | Y | - | - | Supplier | res.partner | Y |
| dest_address_id | Dropship Address | Many2one | Y | N | - | - | Ship directly to | res.partner | N |
| currency_id | Currency | Many2one | Y | Y | Company | - | Purchase currency | res.currency | Y |
| payment_term_id | Payment Terms | Many2one | Y | N | Partner | - | Payment conditions | account.payment.term | N |
| fiscal_position_id | Fiscal Position | Many2one | Y | N | - | - | Tax treatment | account.fiscal.position | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| user_id | Purchase Representative | Many2one | Y | N | - | - | Buyer | res.users | Y |
| order_line | Order Lines | One2many | Y | N | - | - | PO line items | purchase.order.line | N |
| amount_untaxed | Untaxed Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Subtotal | - | N |
| amount_tax | Taxes | Monetary (NUMERIC 16,4) | N | N | Computed | - | Tax amount | - | N |
| amount_total | Total | Monetary (NUMERIC 16,4) | N | N | Computed | - | PO total | - | N |
| date_planned | Expected Arrival | Datetime (TIMESTAMP) | Y | N | Computed | - | Delivery date | - | Y |
| picking_count | Receipt Count | Integer | N | N | Computed | - | Number of receipts | - | N |
| invoice_count | Bill Count | Integer | N | N | Computed | - | Number of bills | - | N |
| invoice_status | Billing Status | Selection (VARCHAR 32) | N | N | Computed | - | Invoice state | - | N |
| notes | Terms and Conditions | Text (TEXT) | Y | N | - | - | PO terms | - | N |
| incoterm_id | Incoterm | Many2one | Y | N | - | - | Delivery terms | account.incoterm | Y |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_is_lc_created | LC Created | Boolean (BOOLEAN) | Y | N | False | - | LC linked to PO | - | Y |
| x_sd_lc_id | LC Reference | Many2one | Y | N | - | - | Linked LC | lc.management | Y |
| x_sd_hs_code_ids | HS Codes | Many2many | Y | N | - | - | Product HS codes | hs.code.master | N |

**Constraints:**
```sql
CONSTRAINT purchase_order_pkey PRIMARY KEY (id)
CONSTRAINT purchase_order_name_unique UNIQUE (name)
```

---

### 6.2 PURCHASE_ORDER_LINE (purchase_order_line)

**Overview:** Individual line items within a purchase order.

**Technical Details:**
- **Table Name:** purchase_order_line
- **Model:** purchase.order.line
- **Module:** Purchase
- **Estimated Rows:** 25,000 initial, 150,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| order_id | Purchase Order | Many2one | Y | Y | - | On delete cascade | Parent PO | purchase.order | Y |
| name | Description | Text (TEXT) | Y | Y | - | - | Line description | - | N |
| sequence | Sequence | Integer | Y | N | 10 | - | Line number | - | N |
| product_id | Product | Many2one | Y | N | - | - | Product to buy | product.product | Y |
| product_qty | Quantity | Float (NUMERIC 16,4) | Y | Y | 1.0 | > 0 | Purchase quantity | - | N |
| product_uom | Unit of Measure | Many2one | Y | Y | Product | - | Purchase UoM | uom.uom | N |
| price_unit | Unit Price | Monetary (NUMERIC 16,4) | Y | Y | 0 | >= 0 | Price per unit | - | N |
| price_subtotal | Subtotal | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line subtotal | - | N |
| price_total | Total | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line total | - | N |
| price_tax | Tax Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line tax | - | N |
| taxes_id | Taxes | Many2many | Y | N | - | - | Applicable taxes | account.tax | N |
| company_id | Company | Many2one | Y | Y | Order | - | Company | res.company | Y |
| currency_id | Currency | Many2one | Y | Y | Order | - | Currency | res.currency | N |
| state | Status | Selection (VARCHAR 32) | Y | N | Draft | - | Line status | - | N |
| date_planned | Expected Arrival | Datetime (TIMESTAMP) | Y | Y | - | - | Planned delivery | - | Y |
| qty_received | Received | Float (NUMERIC 16,4) | N | N | Computed | - | Quantity received | - | N |
| qty_invoiced | Billed | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Quantity invoiced | - | N |
| qty_to_invoice | To Bill | Float (NUMERIC 16,4) | N | N | Computed | - | Quantity pending bill | - | N |
| invoice_lines | Vendor Bill Lines | Many2many | Y | N | - | - | Linked bill lines | account.move.line | N |

**Constraints:**
```sql
CONSTRAINT purchase_order_line_pkey PRIMARY KEY (id)
CONSTRAINT purchase_order_line_check_product_qty CHECK (product_qty > 0)
CONSTRAINT purchase_order_line_check_price_unit CHECK (price_unit >= 0)
```

---

## 7. INVENTORY MODULE MODELS

### 7.1 STOCK_WAREHOUSE (stock_warehouse)

**Overview:** Physical warehouse locations where inventory is stored.

**Technical Details:**
- **Table Name:** stock_warehouse
- **Model:** stock.warehouse
- **Module:** Stock
- **Estimated Rows:** 5 initial, 15 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Warehouse | Char (VARCHAR 255) | Y | Y | - | - | Warehouse name | - | Y |
| code | Short Name | Char (VARCHAR 16) | Y | Y | - | Unique per company | Warehouse code | - | Y |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Warehouse active | - | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| partner_id | Address | Many2one | Y | N | Company | - | Warehouse address | res.partner | N |
| view_location_id | View Location | Many2one | Y | Y | - | - | Virtual location | stock.location | Y |
| lot_stock_id | Location Stock | Many2one | Y | Y | - | - | Main stock location | stock.location | Y |
| wh_input_stock_loc_id | Input Location | Many2one | Y | Y | - | - | Receipt location | stock.location | Y |
| wh_qc_stock_loc_id | Quality Control Location | Many2one | Y | N | - | - | QC location | stock.location | N |
| wh_output_stock_loc_id | Output Location | Many2one | Y | Y | - | - | Dispatch location | stock.location | Y |
| wh_pack_stock_loc_id | Packing Location | Many2one | Y | Y | - | - | Packing area | stock.location | N |
| pick_type_id | Pick Type | Many2one | Y | Y | - | - | Pick operation type | stock.picking.type | N |
| pack_type_id | Pack Type | Many2one | Y | N | - | - | Pack operation type | stock.picking.type | N |
| out_type_id | Out Type | Many2one | Y | Y | - | - | Delivery operation type | stock.picking.type | N |
| in_type_id | In Type | Many2one | Y | Y | - | - | Receipt operation type | stock.picking.type | N |
| int_type_id | Internal Type | Many2one | Y | Y | - | - | Internal transfer type | stock.picking.type | N |
| return_type_id | Return Type | Many2one | Y | N | - | - | Return operation type | stock.picking.type | N |
| sequence | Sequence | Integer | Y | N | 10 | - | Display order | - | N |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_is_main | Is Main Warehouse | Boolean (BOOLEAN) | Y | N | False | - | Primary warehouse | - | Y |
| x_sd_warehouse_manager | Warehouse Manager | Many2one | Y | N | - | - | Responsible manager | res.users | N |
| x_sd_capacity_sqft | Capacity (sq ft) | Float (NUMERIC 12,2) | Y | N | 0 | >= 0 | Storage capacity | - | N |

**Constraints:**
```sql
CONSTRAINT stock_warehouse_pkey PRIMARY KEY (id)
CONSTRAINT stock_warehouse_code_company_uniq UNIQUE (code, company_id)
```

---

### 7.2 STOCK_LOCATION (stock_location)

**Overview:** Specific storage locations within warehouses. Hierarchical structure for precise inventory tracking.

**Technical Details:**
- **Table Name:** stock_location
- **Model:** stock.location
- **Module:** Stock
- **Estimated Rows:** 100 initial, 300 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Location Name | Char (VARCHAR 255) | Y | Y | - | - | Location name | - | Y |
| complete_name | Full Location Name | Char (VARCHAR 255) | N | N | Computed | - | Hierarchical name | - | N |
| location_id | Parent Location | Many2one | Y | N | - | Self-ref | Parent location | stock.location | Y |
| usage | Location Type | Selection (VARCHAR 32) | Y | Y | internal | - | Location category | - | Y |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Location active | - | Y |
| company_id | Company | Many2one | Y | N | - | - | Company | res.company | Y |
| scrap_location | Is a Scrap Location | Boolean (BOOLEAN) | Y | N | False | - | Scrap destination | - | Y |
| return_location | Is a Return Location | Boolean (BOOLEAN) | Y | N | False | - | Return destination | - | Y |
| replenish_location | Replenish Location | Boolean (BOOLEAN) | Y | N | False | - | Available for replenishment | - | Y |
| removal_strategy_id | Removal Strategy | Many2one | Y | N | - | - | FIFO/FEFO/LIFO | product.removal | N |
| barcode | Barcode | Char (VARCHAR 64) | Y | N | - | - | Location barcode | - | N |
| comment | Additional Information | Text (TEXT) | Y | N | - | - | Location notes | - | N |
| posz | Location Height | Integer | Y | N | 0 | - | Height position | - | N |
| posx | Location Coordinate X | Integer | Y | N | 0 | - | X coordinate | - | N |
| posy | Location Coordinate Y | Integer | Y | N | 0 | - | Y coordinate | - | N |
| storage_category_id | Storage Category | Many2one | Y | N | - | - | Storage category | stock.storage.category | N |
| cyclic_inventory_frequency | Inventory Frequency | Integer | Y | N | 0 | >= 0 | Days between counts | - | N |
| last_inventory_date | Last Inventory Date | Date (DATE) | Y | N | - | - | Last count date | - | N |
| next_inventory_date | Next Inventory Date | Date (DATE) | Y | N | - | - | Next count date | - | N |

**Constraints:**
```sql
CONSTRAINT stock_location_pkey PRIMARY KEY (id)
CONSTRAINT stock_location_name_company_uniq UNIQUE (name, location_id, company_id)
```

---

### 7.3 STOCK_PICKING (stock_picking)

**Overview:** Stock transfer documents representing physical movement of goods between locations.

**Technical Details:**
- **Table Name:** stock_picking
- **Model:** stock.picking
- **Module:** Stock
- **Estimated Rows:** 50,000 initial, 250,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Transfer Reference | Char (VARCHAR 255) | Y | Y | Sequence | - | Picking number | - | Y |
| origin | Source Document | Char (VARCHAR 255) | Y | N | - | - | Original reference | - | N |
| note | Internal Note | Text (TEXT) | Y | N | - | - | Picking notes | - | N |
| move_type | Shipping Policy | Selection (VARCHAR 32) | Y | Y | direct | - | Partial or All at once | - | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Picking status | - | Y |
| priority | Priority | Selection (VARCHAR 16) | Y | N | 0 | - | Urgency level | - | N |
| scheduled_date | Scheduled Date | Datetime (TIMESTAMP) | Y | Y | NOW() | - | Expected date | - | Y |
| date_deadline | Deadline | Datetime (TIMESTAMP) | Y | N | - | - | Delivery deadline | - | N |
| date | Transfer Date | Datetime (TIMESTAMP) | Y | N | - | - | Actual date | - | Y |
| date_done | Date of Transfer | Datetime (TIMESTAMP) | Y | N | - | - | Completion date | - | N |
| partner_id | Contact | Many2one | Y | N | - | - | Customer/Vendor | res.partner | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| user_id | Responsible | Many2one | Y | N | - | - | Responsible user | res.users | Y |
| picking_type_id | Operation Type | Many2one | Y | Y | - | - | Type of operation | stock.picking.type | Y |
| location_id | Source Location | Many2one | Y | Y | - | - | From location | stock.location | Y |
| location_dest_id | Destination Location | Many2one | Y | Y | - | - | To location | stock.location | Y |
| picking_type_code | Type of Operation | Selection (VARCHAR 32) | N | N | Computed | - | Incoming/Outgoing/Internal | - | Y |
| immediate_transfer | Immediate Transfer | Boolean (BOOLEAN) | Y | N | False | - | Immediate processing | - | N |
| printed | Printed | Boolean (BOOLEAN) | Y | N | False | - | Has been printed | - | N |
| is_locked | Is Locked | Boolean (BOOLEAN) | Y | N | True | - | Locked for editing | - | N |
| is_return | Is Return | Boolean (BOOLEAN) | N | N | Computed | - | Is a return | - | Y |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_approved_for_delivery | Approved for Delivery | Boolean (BOOLEAN) | Y | N | False | - | Credit control approval | - | Y |
| x_sd_approved_by | Approved By | Many2one | Y | N | - | - | Approver | res.users | N |
| x_sd_approved_date | Approval Date | Datetime (TIMESTAMP) | Y | N | - | - | When approved | - | N |
| x_sd_grrn_ref | GRRN Reference | Char (VARCHAR 64) | Y | N | - | - | Goods Return Receipt Note | - | N |
| x_sd_vehicle_no | Vehicle Number | Char (VARCHAR 32) | Y | N | - | - | Delivery vehicle | - | N |
| x_sd_driver_name | Driver Name | Char (VARCHAR 128) | Y | N | - | - | Driver name | - | N |
| x_sd_driver_mobile | Driver Mobile | Char (VARCHAR 32) | Y | N | - | - | Driver contact | - | N |

**Constraints:**
```sql
CONSTRAINT stock_picking_pkey PRIMARY KEY (id)
```

**Indexes:**
```sql
CREATE INDEX idx_stock_picking_name ON stock_picking(name);
CREATE INDEX idx_stock_picking_partner ON stock_picking(partner_id);
CREATE INDEX idx_stock_picking_state ON stock_picking(state);
CREATE INDEX idx_stock_picking_scheduled ON stock_picking(scheduled_date);
CREATE INDEX idx_stock_picking_type ON stock_picking(picking_type_id);
CREATE INDEX idx_stock_picking_company ON stock_picking(company_id);
```

---

### 7.4 STOCK_MOVE (stock_move)

**Overview:** Individual product movements between locations.

**Technical Details:**
- **Table Name:** stock_move
- **Model:** stock.move
- **Module:** Stock
- **Estimated Rows:** 200,000 initial, 1,000,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Description | Char (VARCHAR 255) | Y | Y | - | - | Move description | - | N |
| sequence | Sequence | Integer | Y | N | 10 | - | Line number | - | N |
| priority | Priority | Selection (VARCHAR 16) | Y | N | 0 | - | Urgency level | - | N |
| date | Date | Datetime (TIMESTAMP) | Y | Y | NOW() | - | Move date | - | Y |
| date_deadline | Deadline | Datetime (TIMESTAMP) | Y | N | - | - | Scheduled date | - | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| product_id | Product | Many2one | Y | Y | - | - | Product moved | product.product | Y |
| product_uom_qty | Demand | Float (NUMERIC 16,4) | Y | Y | 0 | >= 0 | Requested quantity | - | N |
| product_uom | Unit of Measure | Many2one | Y | Y | Product | - | Product UoM | uom.uom | Y |
| quantity_done | Quantity Done | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Processed quantity | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Move status | - | Y |
| location_id | Source Location | Many2one | Y | Y | - | - | From location | stock.location | Y |
| location_dest_id | Destination Location | Many2one | Y | Y | - | - | To location | stock.location | Y |
| picking_id | Transfer | Many2one | Y | N | - | - | Parent picking | stock.picking | Y |
| picking_type_id | Operation Type | Many2one | Y | N | - | - | Operation type | stock.picking.type | Y |
| partner_id | Partner | Many2one | Y | N | - | - | Customer/Vendor | res.partner | N |
| sale_line_id | Sale Line | Many2one | Y | N | - | - | Source sale line | sale.order.line | N |
| purchase_line_id | Purchase Line | Many2one | Y | N | - | - | Source PO line | purchase.order.line | N |
| origin | Source | Char (VARCHAR 255) | Y | N | - | - | Origin document | - | N |
| procure_method | Supply Method | Selection (VARCHAR 32) | Y | Y | make_to_stock | - | MTS or MTO | - | Y |
| scrapped | Scrapped | Boolean (BOOLEAN) | Y | N | False | - | Is scrap move | - | Y |

**Constraints:**
```sql
CONSTRAINT stock_move_pkey PRIMARY KEY (id)
CONSTRAINT stock_move_check_product_uom_qty CHECK (product_uom_qty >= 0)
```

**Indexes:**
```sql
CREATE INDEX idx_stock_move_product ON stock_move(product_id);
CREATE INDEX idx_stock_move_picking ON stock_move(picking_id);
CREATE INDEX idx_stock_move_state ON stock_move(state);
CREATE INDEX idx_stock_move_date ON stock_move(date);
CREATE INDEX idx_stock_move_location ON stock_move(location_id, location_dest_id);
CREATE INDEX idx_stock_move_company ON stock_move(company_id);
```

---

### 7.5 STOCK_LOT (stock_lot)

**Overview:** Batch/lot numbers and serial numbers for products requiring traceability.

**Technical Details:**
- **Table Name:** stock_lot
- **Model:** stock.lot
- **Module:** Stock
- **Estimated Rows:** 20,000 initial, 100,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Lot/Serial Number | Char (VARCHAR 255) | Y | Y | - | - | Lot/Serial number | - | Y |
| ref | Internal Reference | Char (VARCHAR 255) | Y | N | - | - | Internal reference | - | N |
| product_id | Product | Many2one | Y | Y | - | - | Product | product.product | Y |
| product_qty | Quantity | Float (NUMERIC 16,4) | N | N | Computed | - | On hand quantity | - | N |
| location_id | Location | Many2one | N | N | Computed | - | Current location | stock.location | N |
| note | Description | Html (TEXT) | Y | N | - | - | Notes | - | N |
| expiration_date | Expiration Date | Date (DATE) | Y | N | - | - | Product expiry date | - | Y |
| use_date | Best Before Date | Date (DATE) | Y | N | - | - | Best before | - | N |
| removal_date | Removal Date | Date (DATE) | Y | N | - | - | When to remove | - | N |
| alert_date | Alert Date | Date (DATE) | Y | N | - | - | Alert date | - | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_mfg_date | Manufacturing Date | Date (DATE) | Y | N | - | - | Production date | - | Y |
| x_sd_supplier_lot | Supplier Lot No | Char (VARCHAR 64) | Y | N | - | - | Vendor's lot number | - | N |
| x_sd_grn_ref | GRN Reference | Char (VARCHAR 64) | Y | N | - | - | Goods Receipt Note | - | Y |
| x_sd_arrival_date | Arrival Date | Date (DATE) | Y | N | - | - | Warehouse receipt date | - | Y |
| x_sd_po_id | Purchase Order | Many2one | Y | N | - | - | Source PO | purchase.order | N |
| x_sd_is_expired | Is Expired | Boolean (BOOLEAN) | N | N | Computed | - | Lot has expired | - | Y |
| x_sd_days_to_expiry | Days to Expiry | Integer | N | N | Computed | - | Days until expiry | - | Y |

**Constraints:**
```sql
CONSTRAINT stock_lot_pkey PRIMARY KEY (id)
CONSTRAINT stock_lot_name_ref_product_id_uniq UNIQUE (name, ref, product_id, company_id)
```

**Indexes:**
```sql
CREATE INDEX idx_stock_lot_name ON stock_lot(name);
CREATE INDEX idx_stock_lot_product ON stock_lot(product_id);
CREATE INDEX idx_stock_lot_expiration ON stock_lot(expiration_date);
CREATE INDEX idx_stock_lot_company ON stock_lot(company_id);
```

---

### 7.6 STOCK_QUANT (stock_quant)

**Overview:** Current inventory quantities by product, location, and lot.

**Technical Details:**
- **Table Name:** stock_quant
- **Model:** stock.quant
- **Module:** Stock
- **Estimated Rows:** 50,000 initial, 200,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| product_id | Product | Many2one | Y | Y | - | - | Product | product.product | Y |
| location_id | Location | Many2one | Y | Y | - | - | Stock location | stock.location | Y |
| lot_id | Lot/Serial | Many2one | Y | N | - | - | Lot/Serial number | stock.lot | Y |
| package_id | Package | Many2one | Y | N | - | - | Physical package | stock.quant.package | N |
| owner_id | Owner | Many2one | Y | N | - | - | Owner of stock | res.partner | N |
| quantity | On Hand Quantity | Float (NUMERIC 16,4) | Y | Y | 0 | - | Actual quantity | - | N |
| reserved_quantity | Reserved Quantity | Float (NUMERIC 16,4) | Y | Y | 0 | >= 0 | Reserved for orders | - | N |
| available_quantity | Available Quantity | Float (NUMERIC 16,4) | N | N | Computed | - | Available for sale | - | N |
| inventory_quantity | Inventory Quantity | Float (NUMERIC 16,4) | Y | N | 0 | - | Counted quantity | - | N |
| inventory_quantity_set | Inventory Quantity Set | Boolean (BOOLEAN) | Y | N | False | - | Count completed | - | N |
| inventory_date | Inventory Date | Datetime (TIMESTAMP) | Y | N | - | - | Last count date | - | N |
| user_id | Counted By | Many2one | Y | N | - | - | Counter | res.users | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| in_date | Incoming Date | Datetime (TIMESTAMP) | Y | N | - | - | Arrival date | - | N |

**Constraints:**
```sql
CONSTRAINT stock_quant_pkey PRIMARY KEY (id)
CONSTRAINT stock_quant_unique_quant UNIQUE (product_id, location_id, lot_id, package_id, owner_id, company_id)
CONSTRAINT stock_quant_check_quantity CHECK (quantity >= 0)
CONSTRAINT stock_quant_check_reserved_quantity CHECK (reserved_quantity >= 0)
```

**Indexes:**
```sql
CREATE INDEX idx_stock_quant_product ON stock_quant(product_id);
CREATE INDEX idx_stock_quant_location ON stock_quant(location_id);
CREATE INDEX idx_stock_quant_lot ON stock_quant(lot_id);
CREATE INDEX idx_stock_quant_company ON stock_quant(company_id);
CREATE INDEX idx_stock_quant_product_location ON stock_quant(product_id, location_id);
```


---

## 8. MANUFACTURING MODULE MODELS

### 8.1 MRP_BOM (mrp_bom)

**Overview:** Bill of Materials defining component requirements for manufactured products.

**Technical Details:**
- **Table Name:** mrp_bom
- **Model:** mrp.bom
- **Module:** Mrp
- **Estimated Rows:** 100 initial, 300 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| code | Reference | Char (VARCHAR 64) | Y | N | - | - | BoM reference | - | N |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | BoM active | - | Y |
| type | BoM Type | Selection (VARCHAR 32) | Y | Y | normal | - | Manufacture or kit | - | Y |
| product_tmpl_id | Product | Many2one | Y | Y | - | - | Finished product | product.template | Y |
| product_id | Product Variant | Many2one | Y | N | - | - | Specific variant | product.product | N |
| bom_line_ids | Components | One2many | Y | N | - | - | BoM lines | mrp.bom.line | N |
| product_qty | Quantity | Float (NUMERIC 16,4) | Y | Y | 1.0 | > 0 | Quantity produced | - | N |
| product_uom_id | Unit of Measure | Many2one | Y | Y | Product | - | Unit of measure | uom.uom | N |
| sequence | Sequence | Integer | Y | N | 1 | - | Display sequence | - | N |
| operation_ids | Operations | One2many | Y | N | - | - | Work centers | mrp.routing.workcenter | N |
| ready_to_produce | Manufacturing Readiness | Selection (VARCHAR 32) | Y | N | all | - | When to start | - | N |
| picking_type_id | Operation Type | Many2one | Y | N | - | - | Manufacturing operation | stock.picking.type | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| consumption | Consumption | Selection (VARCHAR 32) | Y | N | warning | - | Material flexibility | - | N |
| produce_delay | Manufacturing Lead Time | Float (NUMERIC 10,2) | Y | N | 0 | >= 0 | Days to produce | - | N |
| days_to_prepare_mo | Days to Prepare Manufacturing Order | Integer | Y | N | 0 | >= 0 | Component lead time | - | N |
| version | Version | Integer | Y | N | 1 | >= 1 | BoM version | - | N |
| previous_bom_id | Previous BoM | Many2one | Y | N | - | - | Previous version | mrp.bom | N |

**Constraints:**
```sql
CONSTRAINT mrp_bom_pkey PRIMARY KEY (id)
```

**Indexes:**
```sql
CREATE INDEX idx_mrp_bom_product ON mrp_bom(product_tmpl_id);
CREATE INDEX idx_mrp_bom_company ON mrp_bom(company_id);
CREATE INDEX idx_mrp_bom_active ON mrp_bom(active) WHERE active = TRUE;
```

---

### 8.2 MRP_PRODUCTION (mrp_production)

**Overview:** Manufacturing orders representing production runs/work orders.

**Technical Details:**
- **Table Name:** mrp_production
- **Model:** mrp.production
- **Module:** Mrp
- **Estimated Rows:** 2,000 initial, 15,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Manufacturing Order | Char (VARCHAR 255) | Y | Y | Sequence | Unique | MO number | - | Y |
| priority | Priority | Selection (VARCHAR 16) | Y | N | 0 | - | Urgency level | - | N |
| state | State | Selection (VARCHAR 32) | Y | Y | draft | - | MO status | - | Y |
| origin | Source | Char (VARCHAR 255) | Y | N | - | - | Source document | - | N |
| product_id | Product | Many2one | Y | Y | - | - | Product to produce | product.product | Y |
| lot_producing_id | Lot/Serial Number | Many2one | Y | N | - | - | Finished lot | stock.lot | N |
| product_qty | Quantity To Produce | Float (NUMERIC 16,4) | Y | Y | 1.0 | > 0 | Production quantity | - | N |
| product_uom_id | Unit of Measure | Many2one | Y | Y | Product | - | Unit of measure | uom.uom | N |
| qty_produced | Quantity Produced | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Finished quantity | - | N |
| qty_producing | Quantity in Progress | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | WIP quantity | - | N |
| picking_type_id | Operation Type | Many2one | Y | Y | - | - | Manufacturing operation | stock.picking.type | Y |
| location_src_id | Components Location | Many2one | Y | Y | - | - | Raw materials location | stock.location | Y |
| location_dest_id | Finished Products Location | Many2one | Y | Y | - | - | FG storage location | stock.location | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| date_planned_start | Scheduled Date | Datetime (TIMESTAMP) | Y | Y | NOW() | - | Planned start | - | Y |
| date_planned_finished | Scheduled End Date | Datetime (TIMESTAMP) | Y | N | - | - | Planned completion | - | N |
| date_deadline | Deadline | Datetime (TIMESTAMP) | Y | N | - | - | Order deadline | - | N |
| date_start | Start Date | Datetime (TIMESTAMP) | Y | N | - | - | Actual start | - | N |
| date_finished | End Date | Datetime (TIMESTAMP) | Y | N | - | - | Actual completion | - | N |
| bom_id | Bill of Material | Many2one | Y | N | - | - | BoM to use | mrp.bom | Y |
| user_id | Responsible | Many2one | Y | N | - | - | Production supervisor | res.users | N |
| move_raw_ids | Components | One2many | Y | N | - | - | Raw material moves | stock.move | N |
| move_finished_ids | Finished Moves | One2many | Y | N | - | - | FG moves | stock.move | N |
| workorder_ids | Work Orders | One2many | Y | N | - | - | Work orders | mrp.workorder | N |
| is_planned | Is Planned | Boolean (BOOLEAN) | Y | N | False | - | Scheduled | - | N |
| is_locked | Is Locked | Boolean (BOOLEAN) | Y | N | True | - | Locked for editing | - | N |
| reservation_state | Reservation State | Selection (VARCHAR 32) | N | N | Computed | - | Material availability | - | N |
| propagate_cancel | Propagate Cancellation | Boolean (BOOLEAN) | Y | N | True | - | Cancel downstream | - | N |

**Constraints:**
```sql
CONSTRAINT mrp_production_pkey PRIMARY KEY (id)
CONSTRAINT mrp_production_name_unique UNIQUE (name)
CONSTRAINT mrp_production_check_product_qty CHECK (product_qty > 0)
```

**Indexes:**
```sql
CREATE INDEX idx_mrp_production_name ON mrp_production(name);
CREATE INDEX idx_mrp_production_product ON mrp_production(product_id);
CREATE INDEX idx_mrp_production_state ON mrp_production(state);
CREATE INDEX idx_mrp_production_date ON mrp_production(date_planned_start);
CREATE INDEX idx_mrp_production_company ON mrp_production(company_id);
```

---

## 9. ACCOUNTING MODULE MODELS

### 9.1 ACCOUNT_MOVE (account_move)

**Overview:** Journal entries and invoices. Core financial transaction record.

**Technical Details:**
- **Table Name:** account_move
- **Model:** account.move
- **Module:** Account
- **Estimated Rows:** 100,000 initial, 500,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Number | Char (VARCHAR 255) | Y | Y | - | Unique per company | Document number | - | Y |
| ref | Reference | Char (VARCHAR 255) | Y | N | - | - | External reference | - | N |
| date | Date | Date (DATE) | Y | Y | Today | - | Accounting date | - | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Entry status | - | Y |
| move_type | Type | Selection (VARCHAR 32) | Y | Y | entry | - | Journal entry type | - | Y |
| auto_post | Auto-post | Selection (VARCHAR 32) | Y | N | no | - | Auto-post setting | - | N |
| to_check | To Check | Boolean (BOOLEAN) | Y | N | False | - | Review required | - | N |
| journal_id | Journal | Many2one | Y | Y | - | - | Journal | account.journal | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| company_currency_id | Company Currency | Many2one | N | N | Company | - | Company currency | res.currency | N |
| currency_id | Currency | Many2one | Y | Y | Company | - | Transaction currency | res.currency | Y |
| fiscal_position_id | Fiscal Position | Many2one | Y | N | - | - | Tax treatment | account.fiscal.position | N |
| partner_id | Partner | Many2one | Y | N | - | - | Customer/Vendor | res.partner | Y |
| partner_shipping_id | Delivery Address | Many2one | Y | N | - | - | Shipping address | res.partner | N |
| commercial_partner_id | Commercial Entity | Many2one | N | N | Computed | - | Commercial partner | res.partner | N |
| invoice_user_id | Salesperson | Many2one | Y | N | - | - | Salesperson | res.users | N |
| invoice_origin | Source Document | Char (VARCHAR 255) | Y | N | - | - | Origin document | - | N |
| invoice_payment_term_id | Payment Terms | Many2one | Y | N | - | - | Payment terms | account.payment.term | N |
| invoice_date | Invoice Date | Date (DATE) | Y | N | - | - | Invoice issue date | - | Y |
| invoice_date_due | Due Date | Date (DATE) | Y | N | Computed | - | Payment deadline | - | Y |
| narration | Internal Note | Text (TEXT) | Y | N | - | - | Entry notes | - | N |
| reversed_entry_id | Reversal of | Many2one | Y | N | - | - | Original entry | account.move | N |
| line_ids | Journal Items | One2many | Y | N | - | - | Entry lines | account.move.line | N |
| amount_untaxed | Untaxed Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Subtotal | - | N |
| amount_tax | Tax | Monetary (NUMERIC 16,4) | N | N | Computed | - | Tax amount | - | N |
| amount_total | Total | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total amount | - | N |
| amount_residual | Amount Due | Monetary (NUMERIC 16,4) | N | N | Computed | - | Outstanding amount | - | N |
| payment_id | Payment | Many2one | Y | N | - | - | Generated payment | account.payment | N |
| statement_line_id | Statement Line | Many2one | Y | N | - | - | Bank statement line | account.bank.statement.line | N |
| invoice_incoterm_id | Incoterm | Many2one | Y | N | - | - | Delivery terms | account.incoterm | N |
| payment_reference | Payment Reference | Char (VARCHAR 255) | Y | N | - | - | Payment reference | - | N |
| partner_bank_id | Recipient Bank | Many2one | Y | N | - | - | Bank account | res.partner.bank | N |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Entry active | - | Y |

**Custom Fields for Smart Distribution:**

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| x_sd_vat_challan_no | VAT Challan No | Char (VARCHAR 64) | Y | N | - | - | VAT challan number | - | N |
| x_sd_vat_challan_date | VAT Challan Date | Date (DATE) | Y | N | - | - | VAT challan date | - | N |
| x_sd_ait_challan_no | AIT Challan No | Char (VARCHAR 64) | Y | N | - | - | AIT challan number | - | N |
| x_sd_ait_challan_date | AIT Challan Date | Date (DATE) | Y | N | - | - | AIT challan date | - | N |
| x_sd_mushak_ref | Mushak Reference | Char (VARCHAR 64) | Y | N | - | - | VAT return reference | - | N |
| x_sd_lc_id | LC Reference | Many2one | Y | N | - | - | Related LC | lc.management | Y |
| x_sd_landing_cost_id | Landing Cost | Many2one | Y | N | - | - | Landed cost reference | landing.cost | Y |

**Constraints:**
```sql
CONSTRAINT account_move_pkey PRIMARY KEY (id)
CONSTRAINT account_move_name_company_uniq UNIQUE (name, company_id)
```

**Indexes:**
```sql
CREATE INDEX idx_account_move_name ON account_move(name);
CREATE INDEX idx_account_move_partner ON account_move(partner_id);
CREATE INDEX idx_account_move_state ON account_move(state);
CREATE INDEX idx_account_move_date ON account_move(date);
CREATE INDEX idx_account_move_journal ON account_move(journal_id);
CREATE INDEX idx_account_move_company ON account_move(company_id);
CREATE INDEX idx_account_move_type ON account_move(move_type);
CREATE INDEX idx_account_move_invoice_date ON account_move(invoice_date);
```

---

### 9.2 ACCOUNT_MOVE_LINE (account_move_line)

**Overview:** Individual debit/credit lines within journal entries.

**Technical Details:**
- **Table Name:** account_move_line
- **Model:** account.move.line
- **Module:** Account
- **Estimated Rows:** 500,000 initial, 2,500,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| move_id | Journal Entry | Many2one | Y | Y | - | On delete cascade | Parent entry | account.move | Y |
| move_name | Journal Entry Name | Char (VARCHAR 255) | N | N | Computed | - | Entry name | - | N |
| date | Date | Date (DATE) | N | N | Move | - | Entry date | - | Y |
| ref | Reference | Char (VARCHAR 255) | N | N | Move | - | Entry reference | - | N |
| parent_state | Parent State | Selection (VARCHAR 32) | N | N | Move | - | Entry status | - | N |
| journal_id | Journal | Many2one | Y | Y | - | - | Journal | account.journal | Y |
| company_id | Company | Many2one | Y | Y | - | - | Company | res.company | Y |
| company_currency_id | Company Currency | Many2one | N | N | Company | - | Company currency | res.currency | N |
| account_id | Account | Many2one | Y | Y | - | - | General ledger account | account.account | Y |
| sequence | Sequence | Integer | Y | N | 10 | - | Line sequence | - | N |
| name | Label | Char (VARCHAR 255) | Y | Y | - | - | Description | - | N |
| quantity | Quantity | Float (NUMERIC 16,4) | Y | N | 1.0 | - | Quantity | - | N |
| price_unit | Unit Price | Float (NUMERIC 16,4) | Y | N | 0 | - | Price per unit | - | N |
| discount | Discount (%) | Float (NUMERIC 5,2) | Y | N | 0 | - | Discount percentage | - | N |
| debit | Debit | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Debit amount | - | N |
| credit | Credit | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Credit amount | - | N |
| balance | Balance | Monetary (NUMERIC 16,4) | N | N | Computed | - | Debit - Credit | - | N |
| amount_currency | Amount in Currency | Monetary (NUMERIC 16,4) | Y | N | 0 | - | Amount in original currency | - | N |
| currency_id | Currency | Many2one | Y | Y | Company | - | Transaction currency | res.currency | Y |
| partner_id | Partner | Many2one | Y | N | - | - | Partner | res.partner | Y |
| product_uom_id | Unit of Measure | Many2one | Y | N | - | - | Product UoM | uom.uom | N |
| product_id | Product | Many2one | Y | N | - | - | Product | product.product | Y |
| reconciled | Reconciled | Boolean (BOOLEAN) | N | N | Computed | - | Reconciled status | - | Y |
| full_reconcile_id | Matching Number | Many2one | Y | N | - | - | Reconciliation | account.full.reconcile | N |
| matched_debit_ids | Matched Debits | One2many | Y | N | - | - | Debit matches | account.partial.reconcile | N |
| matched_credit_ids | Matched Credits | One2many | Y | N | - | - | Credit matches | account.partial.reconcile | N |
| analytic_account_id | Analytic Account | Many2one | Y | N | - | - | Analytic account | account.analytic.account | N |
| analytic_tag_ids | Analytic Tags | Many2many | Y | N | - | - | Analytic tags | account.analytic.tag | N |
| tax_ids | Taxes | Many2many | Y | N | - | - | Taxes | account.tax | N |
| tax_line_id | Originator Tax | Many2one | Y | N | - | - | Source tax line | account.move.line | N |
| tax_base_amount | Base Amount | Monetary (NUMERIC 16,4) | Y | N | 0 | - | Tax base | - | N |
| tag_ids | Tags | Many2many | Y | N | - | - | JRNL tags | account.account.tag | N |

**Constraints:**
```sql
CONSTRAINT account_move_line_pkey PRIMARY KEY (id)
CONSTRAINT account_move_line_check_credit_debit CHECK (debit * credit = 0)
```

**Indexes:**
```sql
CREATE INDEX idx_account_move_line_move ON account_move_line(move_id);
CREATE INDEX idx_account_move_line_account ON account_move_line(account_id);
CREATE INDEX idx_account_move_line_partner ON account_move_line(partner_id);
CREATE INDEX idx_account_move_line_date ON account_move_line(date);
CREATE INDEX idx_account_move_line_company ON account_move_line(company_id);
CREATE INDEX idx_account_move_line_reconcile ON account_move_line(full_reconcile_id);
```

---

### 9.3 ACCOUNT_PAYMENT (account_payment)

**Overview:** Customer and vendor payments recorded in the system.

**Technical Details:**
- **Table Name:** account_payment
- **Model:** account.payment
- **Module:** Account
- **Estimated Rows:** 30,000 initial, 150,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| move_id | Journal Entry | Many2one | Y | Y | - | - | Accounting entry | account.move | Y |
| is_reconciled | Is Reconciled | Boolean (BOOLEAN) | N | N | Computed | - | Reconciled status | - | Y |
| payment_method_id | Payment Method | Many2one | Y | Y | - | - | How payment was made | account.payment.method | Y |
| payment_method_line_id | Payment Method | Many2one | Y | Y | - | - | Payment method line | account.payment.method.line | Y |
| payment_type | Payment Type | Selection (VARCHAR 32) | Y | Y | - | - | Send or Receive | - | Y |
| partner_type | Partner Type | Selection (VARCHAR 32) | Y | N | - | - | Customer or Vendor | - | N |
| partner_id | Customer/Vendor | Many2one | Y | N | - | - | Partner | res.partner | Y |
| destination_account_id | Destination Account | Many2one | N | N | Computed | - | Posting account | account.account | N |
| amount | Amount | Float (NUMERIC 16,4) | Y | Y | 0 | > 0 | Payment amount | - | N |
| amount_company_currency_signed | Amount in Company Currency | Monetary (NUMERIC 16,4) | N | N | Computed | - | Company currency amount | - | N |
| currency_id | Currency | Many2one | Y | Y | Company | - | Payment currency | res.currency | Y |
| payment_date | Date | Date (DATE) | Y | Y | Today | - | Payment date | - | Y |
| communication | Memo | Char (VARCHAR 255) | Y | N | - | - | Payment reference | - | N |
| is_internal_transfer | Internal Transfer | Boolean (BOOLEAN) | Y | N | False | - | Transfer between journals | - | Y |
| paid_invoice_ids | Paid Invoices | Many2many | Y | N | - | - | Paid invoices | account.move | N |
| reconciled_invoice_ids | Reconciled Invoices | Many2many | N | N | Computed | - | Reconciled invoices | account.move | N |
| reconciled_bill_ids | Reconciled Bills | Many2many | N | N | Computed | - | Reconciled bills | account.move | N |
| journal_id | Journal | Many2one | Y | Y | - | - | Payment journal | account.journal | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| partner_bank_id | Customer Bank Account | Many2one | Y | N | - | - | Bank account | res.partner.bank | N |

**Constraints:**
```sql
CONSTRAINT account_payment_pkey PRIMARY KEY (id)
CONSTRAINT account_payment_check_amount CHECK (amount > 0)
```


---

## 10. CUSTOM MODULE MODELS - LC MANAGEMENT

### 10.1 LC_MANAGEMENT (lc_management)

**Overview:** Letter of Credit master record tracking the complete LC lifecycle from application to closure.

**Technical Details:**
- **Table Name:** lc_management
- **Model:** lc.management
- **Module:** sd_lc_management
- **Estimated Rows:** 500 initial, 3,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | LC Number | Char (VARCHAR 64) | Y | Y | Sequence | Unique | LC reference number | - | Y |
| reference | Internal Reference | Char (VARCHAR 64) | Y | N | - | - | Internal tracking ref | - | N |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| currency_id | Currency | Many2one | Y | Y | - | - | LC currency | res.currency | Y |
| lc_type | LC Type | Selection (VARCHAR 32) | Y | Y | sight | - | Sight, Usance, Deferred | - | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | LC lifecycle status | - | Y |
| partner_id | Supplier | Many2one | Y | Y | - | - | Beneficiary/Supplier | res.partner | Y |
| issuing_bank_id | Issuing Bank | Many2one | Y | Y | - | - | LC issuing bank | res.partner | Y |
| advising_bank_id | Advising Bank | Many2one | Y | N | - | - | Advising/Confirming bank | res.partner | N |
| purchase_order_ids | Purchase Orders | Many2many | Y | N | - | - | Linked POs | purchase.order | N |
| lc_value | LC Value | Monetary (NUMERIC 16,4) | Y | Y | 0 | > 0 | LC amount in foreign currency | - | Y |
| lc_value_bdt | LC Value (BDT) | Monetary (NUMERIC 16,4) | N | N | Computed | - | BDT equivalent | - | N |
| exchange_rate_opening | Exchange Rate (Opening) | Float (NUMERIC 12,6) | Y | Y | 0 | > 0 | BB exchange rate at opening | - | N |
| tolerance_percent | Tolerance (%) | Float (NUMERIC 5,2) | Y | N | 0 | 0-10 | Over/under shipment tolerance | - | N |
| incoterm_id | Incoterm | Many2one | Y | N | - | - | Delivery terms | account.incoterm | N |
| port_of_loading | Port of Loading | Char (VARCHAR 128) | Y | N | - | - | Origin port/airport | - | N |
| port_of_discharge | Port of Discharge | Char (VARCHAR 128) | Y | N | - | - | Destination port | - | N |
| application_date | Application Date | Date (DATE) | Y | N | Today | - | When applied to bank | - | Y |
| opening_date | Opening Date | Date (DATE) | Y | N | - | - | LC issue date | - | Y |
| expiry_date | Expiry Date | Date (DATE) | Y | Y | - | > opening_date | LC validity end | - | Y |
| latest_shipment_date | Latest Shipment Date | Date (DATE) | Y | N | - | <= expiry_date | Last shipping date | - | N |
| presentation_period | Presentation Period (Days) | Integer | Y | N | 21 | > 0 | Documents present days | - | N |
| partial_shipment | Partial Shipment | Selection (VARCHAR 32) | Y | N | allowed | - | Allowed/Prohibited | - | N |
| transhipment | Transhipment | Selection (VARCHAR 32) | Y | N | allowed | - | Allowed/Prohibited | - | N |
| usance_days | Usance Period (Days) | Integer | Y | N | 0 | >= 0 | Payment deferment days | - | N |
| amendment_count | Amendment Count | Integer | N | N | Computed | - | Number of amendments | - | N |
| amendment_ids | Amendments | One2many | Y | N | - | - | LC amendments | lc.amendment | N |
| document_ids | Documents | One2many | Y | N | - | - | LC documents | lc.document | N |
| cost_line_ids | Cost Lines | One2many | Y | N | - | - | LC costs | lc.cost.line | N |
| alert_ids | Alerts | One2many | Y | N | - | - | System alerts | lc.alert | N |
| total_bank_charges | Total Bank Charges | Monetary (NUMERIC 16,4) | N | N | Computed | - | Sum of all bank charges | - | N |
| interest_amount | Interest Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Calculated interest | - | N |
| total_lc_cost | Total LC Cost | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total LC related costs | - | N |
| landed_cost_ids | Landed Costs | One2many | Y | N | - | - | Linked landed costs | landing.cost | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Additional notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT lc_management_pkey PRIMARY KEY (id)
CONSTRAINT lc_management_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT lc_management_check_lc_value CHECK (lc_value > 0)
CONSTRAINT lc_management_check_expiry_after_opening CHECK (expiry_date > opening_date)
CONSTRAINT lc_management_check_tolerance_percent CHECK (tolerance_percent >= 0 AND tolerance_percent <= 10)
```

**Indexes:**
```sql
CREATE INDEX idx_lc_management_name ON lc_management(name);
CREATE INDEX idx_lc_management_partner ON lc_management(partner_id);
CREATE INDEX idx_lc_management_state ON lc_management(state);
CREATE INDEX idx_lc_management_issuing_bank ON lc_management(issuing_bank_id);
CREATE INDEX idx_lc_management_expiry ON lc_management(expiry_date);
CREATE INDEX idx_lc_management_opening ON lc_management(opening_date);
CREATE INDEX idx_lc_management_company ON lc_management(company_id);
CREATE INDEX idx_lc_management_currency ON lc_management(currency_id);
```

---

### 10.2 LC_AMENDMENT (lc_amendment)

**Overview:** LC amendments tracking changes to original LC terms.

**Technical Details:**
- **Table Name:** lc_amendment
- **Model:** lc.amendment
- **Module:** sd_lc_management
- **Estimated Rows:** 100 initial, 600 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Amendment Number | Char (VARCHAR 64) | Y | Y | Sequence | - | Amendment reference | - | Y |
| lc_id | LC Reference | Many2one | Y | Y | - | On delete cascade | Parent LC | lc.management | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| amendment_date | Amendment Date | Date (DATE) | Y | Y | Today | - | When amended | - | Y |
| amendment_type | Amendment Type | Selection (VARCHAR 32) | Y | Y | value | - | Value, Date, Terms | - | Y |
| old_value | Old Value | Char (VARCHAR 255) | Y | N | - | - | Previous value | - | N |
| new_value | New Value | Char (VARCHAR 255) | Y | N | - | - | New value | - | N |
| old_expiry_date | Old Expiry Date | Date (DATE) | Y | N | - | - | Previous expiry | - | N |
| new_expiry_date | New Expiry Date | Date (DATE) | Y | N | - | - | New expiry | - | N |
| old_lc_value | Old LC Value | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Previous amount | - | N |
| new_lc_value | New LC Value | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | New amount | - | N |
| value_difference | Value Difference | Monetary (NUMERIC 16,4) | N | N | Computed | - | Amount changed | - | N |
| amendment_charges | Amendment Charges | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Bank charges | - | N |
| reason | Reason for Amendment | Text (TEXT) | Y | N | - | - | Why amended | - | N |
| approved_by | Approved By | Many2one | Y | N | - | - | Internal approver | res.users | N |
| approved_date | Approved Date | Date (DATE) | Y | N | - | - | When approved | - | N |
| bank_reference | Bank Reference | Char (VARCHAR 64) | Y | N | - | - | Bank's amendment ref | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Amendment status | - | Y |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Additional notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT lc_amendment_pkey PRIMARY KEY (id)
CONSTRAINT lc_amendment_check_dates CHECK (new_expiry_date IS NULL OR old_expiry_date IS NOT NULL)
```

**Indexes:**
```sql
CREATE INDEX idx_lc_amendment_lc ON lc_amendment(lc_id);
CREATE INDEX idx_lc_amendment_date ON lc_amendment(amendment_date);
CREATE INDEX idx_lc_amendment_state ON lc_amendment(state);
```

---

### 10.3 LC_DOCUMENT (lc_document)

**Overview:** Documents received under LC (Commercial Invoice, BL, Packing List, etc.).

**Technical Details:**
- **Table Name:** lc_document
- **Model:** lc.document
- **Module:** sd_lc_management
- **Estimated Rows:** 2,000 initial, 12,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| lc_id | LC Reference | Many2one | Y | Y | - | On delete cascade | Parent LC | lc.management | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| name | Document Number | Char (VARCHAR 128) | Y | Y | - | - | Document reference | - | Y |
| document_type | Document Type | Selection (VARCHAR 32) | Y | Y | - | - | Invoice, BL, PL, etc. | - | Y |
| document_date | Document Date | Date (DATE) | Y | N | - | - | Issue date | - | Y |
| received_date | Received Date | Date (DATE) | Y | N | Today | - | When received | - | Y |
| due_date | Due Date | Date (DATE) | Y | N | - | - | Payment due | - | Y |
| amount | Document Amount | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Document value | - | N |
| currency_id | Currency | Many2one | Y | Y | LC | - | Document currency | res.currency | Y |
| description | Description | Text (TEXT) | Y | N | - | - | Document details | - | N |
| attachment_id | Attachment | Many2one | Y | N | - | - | Scanned document | ir.attachment | N |
| is_original | Is Original | Boolean (BOOLEAN) | Y | N | False | - | Original or copy | - | N |
| discrepancy | Discrepancy | Text (TEXT) | Y | N | - | - | Document discrepancies | - | N |
| accepted | Accepted | Boolean (BOOLEAN) | Y | N | False | - | Documents accepted | - | N |
| accepted_by | Accepted By | Many2one | Y | N | - | - | Acceptor | res.users | N |
| accepted_date | Accepted Date | Date (DATE) | Y | N | - | - | When accepted | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | received | - | Document status | - | Y |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Document Types (Selection):**
- commercial_invoice: Commercial Invoice
- packing_list: Packing List
- bill_of_lading: Bill of Lading/Airway Bill
- certificate_of_origin: Certificate of Origin
- insurance_certificate: Insurance Certificate
- quality_certificate: Quality Certificate
- gsp_certificate: GSP Certificate
- phytosanitary: Phytosanitary Certificate
- fumigation: Fumigation Certificate
- beneficiary_certificate: Beneficiary Certificate
- other: Other Document

**Constraints:**
```sql
CONSTRAINT lc_document_pkey PRIMARY KEY (id)
```

**Indexes:**
```sql
CREATE INDEX idx_lc_document_lc ON lc_document(lc_id);
CREATE INDEX idx_lc_document_type ON lc_document(document_type);
CREATE INDEX idx_lc_document_date ON lc_document(document_date);
CREATE INDEX idx_lc_document_state ON lc_document(state);
```

---

### 10.4 LC_COST_LINE (lc_cost_line)

**Overview:** Individual cost components associated with LC (bank charges, interest, commission).

**Technical Details:**
- **Table Name:** lc_cost_line
- **Model:** lc.cost.line
- **Module:** sd_lc_management
- **Estimated Rows:** 2,000 initial, 12,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| lc_id | LC Reference | Many2one | Y | Y | - | On delete cascade | Parent LC | lc.management | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| cost_type | Cost Type | Selection (VARCHAR 32) | Y | Y | - | - | Type of charge | - | Y |
| description | Description | Char (VARCHAR 255) | Y | N | - | - | Cost description | - | N |
| amount | Amount | Monetary (NUMERIC 16,4) | Y | Y | 0 | >= 0 | Cost amount | - | N |
| currency_id | Currency | Many2one | Y | Y | LC | - | Cost currency | res.currency | Y |
| amount_bdt | Amount (BDT) | Monetary (NUMERIC 16,4) | N | N | Computed | - | BDT equivalent | - | N |
| charge_date | Charge Date | Date (DATE) | Y | N | Today | - | When charged | - | Y |
| bank_reference | Bank Reference | Char (VARCHAR 64) | Y | N | - | - | Bank debit ref | - | N |
| is_posted | Is Posted | Boolean (BOOLEAN) | Y | N | False | - | Posted to GL | - | Y |
| account_move_id | Journal Entry | Many2one | Y | N | - | - | GL posting | account.move | N |
| invoice_id | Vendor Bill | Many2one | Y | N | - | - | Linked bill | account.move | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Cost Types (Selection):**
- opening_commission: Opening Commission
- amendment_fee: Amendment Fee
- postage_courier: Postage/Courier
- swift_charges: SWIFT Charges
- acceptance_commission: Acceptance Commission
- negotiation_commission: Negotiation Commission
- interest: Interest (Usance)
- other: Other Charges

**Constraints:**
```sql
CONSTRAINT lc_cost_line_pkey PRIMARY KEY (id)
CONSTRAINT lc_cost_line_check_amount CHECK (amount >= 0)
```

---

### 10.5 LC_ALERT (lc_alert)

**Overview:** Automated alerts for LC events (expiry, payment due, shipment delays).

**Technical Details:**
- **Table Name:** lc_alert
- **Model:** lc.alert
- **Module:** sd_lc_management
- **Estimated Rows:** 1,000 initial, 6,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| lc_id | LC Reference | Many2one | Y | Y | - | On delete cascade | Parent LC | lc.management | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| alert_type | Alert Type | Selection (VARCHAR 32) | Y | Y | - | - | Type of alert | - | Y |
| alert_date | Alert Date | Date (DATE) | Y | Y | - | - | When to alert | - | Y |
| description | Description | Text (TEXT) | Y | Y | - | - | Alert details | - | N |
| is_sent | Is Sent | Boolean (BOOLEAN) | Y | N | False | - | Email sent | - | Y |
| sent_date | Sent Date | Datetime (TIMESTAMP) | Y | N | - | - | When sent | - | N |
| recipients | Recipients | Char (VARCHAR 512) | Y | N | - | - | Email recipients | - | N |
| acknowledged | Acknowledged | Boolean (BOOLEAN) | Y | N | False | - | Alert acknowledged | - | Y |
| acknowledged_by | Acknowledged By | Many2one | Y | N | - | - | Who acknowledged | res.users | N |
| acknowledged_date | Acknowledged Date | Datetime (TIMESTAMP) | Y | N | - | - | When acknowledged | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | pending | - | Alert status | - | Y |
| priority | Priority | Selection (VARCHAR 16) | Y | N | medium | - | Alert priority | - | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Alert Types (Selection):**
- expiry_90: 90 Days to Expiry
- expiry_60: 60 Days to Expiry
- expiry_30: 30 Days to Expiry
- expiry_7: 7 Days to Expiry
- payment_due_30: Payment Due in 30 Days
- payment_due_7: Payment Due in 7 Days
- shipment_delay: Shipment Delay
- document_missing: Missing Documents
- other: Other Alert

**Constraints:**
```sql
CONSTRAINT lc_alert_pkey PRIMARY KEY (id)
```

**Indexes:**
```sql
CREATE INDEX idx_lc_alert_lc ON lc_alert(lc_id);
CREATE INDEX idx_lc_alert_date ON lc_alert(alert_date);
CREATE INDEX idx_lc_alert_state ON lc_alert(state);
CREATE INDEX idx_lc_alert_type ON lc_alert(alert_type);
```


---

## 11. CUSTOM MODULE MODELS - LANDING COST

### 11.1 HS_CODE_MASTER (hs_code_master)

**Overview:** Harmonized System code master with Bangladesh customs duty rates.

**Technical Details:**
- **Table Name:** hs_code_master
- **Model:** hs.code.master
- **Module:** sd_landing_cost
- **Estimated Rows:** 500 initial, 1,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | HS Code | Char (VARCHAR 16) | Y | Y | - | Unique | HS code number | - | Y |
| description | Description | Char (VARCHAR 255) | Y | Y | - | - | Product description | - | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| active | Active | Boolean (BOOLEAN) | Y | N | True | - | Active record | - | Y |
| cd_rate | Customs Duty (%) | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | Customs duty rate | - | N |
| rd_rate | Regulatory Duty (%) | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | Regulatory duty rate | - | N |
| sd_rate | Supplementary Duty (%) | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | Supplementary duty rate | - | N |
| vat_rate | VAT (%) | Float (NUMERIC 5,2) | Y | N | 15 | >= 0 | VAT rate | - | N |
| ait_rate | AIT (%) | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | Advance income tax rate | - | N |
| atv_rate | ATV (%) | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | Advance trade VAT rate | - | N |
| total_duty_rate | Total Duty Rate (%) | Float (NUMERIC 5,2) | N | N | Computed | - | Sum of all duties | - | N |
| category | Category | Char (VARCHAR 128) | Y | N | - | - | Product category | - | N |
| effective_from | Effective From | Date (DATE) | Y | N | - | - | Rate effective date | - | N |
| effective_to | Effective To | Date (DATE) | Y | N | - | - | Rate expiry date | - | N |
| notes | Notes | Text (TEXT) | Y | N | - | - | Additional notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT hs_code_master_pkey PRIMARY KEY (id)
CONSTRAINT hs_code_master_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT hs_code_master_check_cd_rate CHECK (cd_rate >= 0 AND cd_rate <= 100)
CONSTRAINT hs_code_master_check_rd_rate CHECK (rd_rate >= 0 AND rd_rate <= 100)
CONSTRAINT hs_code_master_check_sd_rate CHECK (sd_rate >= 0 AND sd_rate <= 100)
CONSTRAINT hs_code_master_check_vat_rate CHECK (vat_rate >= 0 AND vat_rate <= 100)
CONSTRAINT hs_code_master_check_ait_rate CHECK (ait_rate >= 0 AND ait_rate <= 100)
CONSTRAINT hs_code_master_check_atv_rate CHECK (atv_rate >= 0 AND atv_rate <= 100)
```

**Indexes:**
```sql
CREATE INDEX idx_hs_code_master_name ON hs_code_master(name);
CREATE INDEX idx_hs_code_master_active ON hs_code_master(active) WHERE active = TRUE;
CREATE INDEX idx_hs_code_master_company ON hs_code_master(company_id);
```

---

### 11.2 LANDING_COST (landing_cost)

**Overview:** Landing cost calculation master for import shipments.

**Technical Details:**
- **Table Name:** landing_cost
- **Model:** landing.cost
- **Module:** sd_landing_cost
- **Estimated Rows:** 300 initial, 1,800 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Reference | Char (VARCHAR 64) | Y | Y | Sequence | Unique | Landing cost number | - | Y |
| lc_id | LC Reference | Many2one | Y | Y | - | - | Related LC | lc.management | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Calculation status | - | Y |
| currency_id | Foreign Currency | Many2one | Y | Y | - | - | Import currency | res.currency | Y |
| exchange_rate | Exchange Rate | Float (NUMERIC 12,6) | Y | Y | 0 | > 0 | BB exchange rate | - | N |
| cif_value_fc | CIF Value (FC) | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | CIF in foreign currency | - | N |
| cif_value_bdt | CIF Value (BDT) | Monetary (NUMERIC 16,4) | N | N | Computed | - | CIF in BDT | - | N |
| freight_amount | Freight | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Freight charges | - | N |
| insurance_amount | Insurance | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Insurance premium | - | N |
| cf_charges | C&F Charges | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Clearing & forwarding | - | N |
| port_charges | Port Charges | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Port handling charges | - | N |
| transport_charges | Transport Charges | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Inland transport | - | N |
| lc_bank_charges | LC Bank Charges | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | LC related charges | - | N |
| other_charges | Other Charges | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Miscellaneous | - | N |
| assessable_value | Assessable Value | Monetary (NUMERIC 16,4) | N | N | Computed | - | Value for duty | - | N |
| cd_amount | Customs Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | CD amount | - | N |
| rd_amount | Regulatory Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | RD amount | - | N |
| sd_amount | Supplementary Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | SD amount | - | N |
| vat_amount | VAT | Monetary (NUMERIC 16,4) | N | N | Computed | - | VAT amount | - | N |
| ait_amount | AIT | Monetary (NUMERIC 16,4) | N | N | Computed | - | AIT amount | - | N |
| atv_amount | ATV | Monetary (NUMERIC 16,4) | N | N | Computed | - | ATV amount | - | N |
| total_duty | Total Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | Sum of duties | - | N |
| total_landed_cost | Total Landed Cost | Monetary (NUMERIC 16,4) | N | N | Computed | - | Final landed cost | - | N |
| calculation_date | Calculation Date | Date (DATE) | Y | Y | Today | - | When calculated | - | Y |
| validated_by | Validated By | Many2one | Y | N | - | - | Validator | res.users | N |
| validated_date | Validated Date | Datetime (TIMESTAMP) | Y | N | - | - | When validated | - | N |
| is_posted | Is Posted | Boolean (BOOLEAN) | Y | N | False | - | Posted to GL | - | Y |
| account_move_id | Journal Entry | Many2one | Y | N | - | - | GL posting | account.move | N |
| landing_cost_line_ids | Product Lines | One2many | Y | N | - | - | Per-product costs | landing.cost.line | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT landing_cost_pkey PRIMARY KEY (id)
CONSTRAINT landing_cost_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT landing_cost_check_exchange_rate CHECK (exchange_rate > 0)
```

**Indexes:**
```sql
CREATE INDEX idx_landing_cost_name ON landing_cost(name);
CREATE INDEX idx_landing_cost_lc ON landing_cost(lc_id);
CREATE INDEX idx_landing_cost_state ON landing_cost(state);
CREATE INDEX idx_landing_cost_date ON landing_cost(calculation_date);
CREATE INDEX idx_landing_cost_company ON landing_cost(company_id);
```

---

### 11.3 LANDING_COST_LINE (landing_cost_line)

**Overview:** Per-product landed cost allocation.

**Technical Details:**
- **Table Name:** landing_cost_line
- **Model:** landing.cost.line
- **Module:** sd_landing_cost
- **Estimated Rows:** 1,500 initial, 9,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| landing_cost_id | Landing Cost | Many2one | Y | Y | - | On delete cascade | Parent LC calc | landing.cost | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| product_id | Product | Many2one | Y | Y | - | - | Product | product.product | Y |
| hs_code_id | HS Code | Many2one | Y | N | - | - | HS classification | hs.code.master | Y |
| purchase_order_line_id | PO Line | Many2one | Y | N | - | - | Source PO line | purchase.order.line | N |
| quantity | Quantity | Float (NUMERIC 16,4) | Y | Y | 0 | > 0 | Product quantity | - | N |
| uom_id | Unit of Measure | Many2one | Y | Y | Product | - | Product UoM | uom.uom | N |
| unit_price_fc | Unit Price (FC) | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Foreign currency price | - | N |
| total_price_fc | Total Price (FC) | Monetary (NUMERIC 16,4) | N | N | Computed | - | FC line total | - | N |
| unit_price_bdt | Unit Price (BDT) | Monetary (NUMERIC 16,4) | N | N | Computed | - | BDT unit price | - | N |
| total_price_bdt | Total Price (BDT) | Monetary (NUMERIC 16,4) | N | N | Computed | - | BDT line total | - | N |
| freight_alloc | Freight Allocated | Monetary (NUMERIC 16,4) | N | N | Computed | - | Freight portion | - | N |
| insurance_alloc | Insurance Allocated | Monetary (NUMERIC 16,4) | N | N | Computed | - | Insurance portion | - | N |
| other_costs_alloc | Other Costs Allocated | Monetary (NUMERIC 16,4) | N | N | Computed | - | Other costs portion | - | N |
| cd_amount | Customs Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | CD for this product | - | N |
| rd_amount | Regulatory Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | RD for this product | - | N |
| sd_amount | Supplementary Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | SD for this product | - | N |
| vat_amount | VAT | Monetary (NUMERIC 16,4) | N | N | Computed | - | VAT for this product | - | N |
| ait_amount | AIT | Monetary (NUMERIC 16,4) | N | N | Computed | - | AIT for this product | - | N |
| atv_amount | ATV | Monetary (NUMERIC 16,4) | N | N | Computed | - | ATV for this product | - | N |
| total_duty | Total Duty | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total duties | - | N |
| unit_landed_cost | Unit Landed Cost | Monetary (NUMERIC 16,4) | N | N | Computed | - | Per unit landed cost | - | N |
| total_landed_cost | Total Landed Cost | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total for this line | - | N |
| allocation_method | Allocation Method | Selection (VARCHAR 32) | Y | N | value | - | By value, qty, or weight | - | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT landing_cost_line_pkey PRIMARY KEY (id)
CONSTRAINT landing_cost_line_check_quantity CHECK (quantity > 0)
```

**Indexes:**
```sql
CREATE INDEX idx_landing_cost_line_landing_cost ON landing_cost_line(landing_cost_id);
CREATE INDEX idx_landing_cost_line_product ON landing_cost_line(product_id);
CREATE INDEX idx_landing_cost_line_hs_code ON landing_cost_line(hs_code_id);
```

---

## 12. OCA MODULE MODELS - CREDIT CONTROL

> **v2.0 Note:** This section previously referenced the custom `sd_credit_control` module. Credit control is now managed by OCA `account_credit_control` + `partner_credit_limit`. The `res.partner.credit_limit` field is the native field provided by OCA `partner_credit_limit`. The table structures below are retained for data migration reference and extended by OCA modules.

### 12.1 CREDIT_APPROVAL (credit_approval)

**Overview:** Credit approval workflow for sales orders requiring credit limit override.

**Technical Details:**
- **Table Name:** credit_approval
- **Model:** credit.approval
- **Module:** OCA account_credit_control (previously sd_credit_control)
- **Estimated Rows:** 1,000 initial, 6,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Approval Reference | Char (VARCHAR 64) | Y | Y | Sequence | Unique | Approval number | - | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| sale_order_id | Sales Order | Many2one | Y | Y | - | On delete cascade | Source order | sale.order | Y |
| partner_id | Customer | Many2one | Y | Y | - | - | Customer | res.partner | Y |
| request_date | Request Date | Datetime (TIMESTAMP) | Y | Y | NOW() | - | When requested | - | Y |
| requested_by | Requested By | Many2one | Y | Y | Current | - | Requestor | res.users | Y |
| credit_limit | Credit Limit | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Customer credit limit | - | N |
| current_receivable | Current Receivable | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Outstanding amount | - | N |
| order_amount | Order Amount | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | This order value | - | N |
| excess_amount | Excess Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Over limit amount | - | N |
| excess_percent | Excess (%) | Float (NUMERIC 5,2) | N | N | Computed | - | Over limit percentage | - | N |
| request_reason | Reason for Approval | Text (TEXT) | Y | Y | - | - | Why credit needed | - | N |
| commitment_note | Commitment Note | Text (TEXT) | Y | N | - | - | Payment promise | - | N |
| commitment_date | Commitment Date | Date (DATE) | Y | N | - | - | When payment promised | - | Y |
| approval_level | Approval Level | Selection (VARCHAR 32) | Y | N | - | - | Required approval level | - | N |
| approved_by | Approved By | Many2one | Y | N | - | - | Approver | res.users | N |
| approved_date | Approved Date | Datetime (TIMESTAMP) | Y | N | - | - | When approved | - | N |
| approval_notes | Approval Notes | Text (TEXT) | Y | N | - | - | Approver comments | - | N |
| state | Status | Selection (VARCHAR 32) | Y | Y | pending | - | Approval status | - | Y |
| rejection_reason | Rejection Reason | Text (TEXT) | Y | N | - | - | Why rejected | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Approval Levels (Selection):**
- manager: Sales Manager (< 10% excess)
- finance: Finance Director (10-25% excess)
- md: Managing Director (> 25% excess)

**States (Selection):**
- pending: Pending Approval
- approved: Approved
- rejected: Rejected
- cancelled: Cancelled

**Constraints:**
```sql
CONSTRAINT credit_approval_pkey PRIMARY KEY (id)
CONSTRAINT credit_approval_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT credit_approval_check_commitment CHECK (state != 'approved' OR commitment_date IS NOT NULL)
```

**Indexes:**
```sql
CREATE INDEX idx_credit_approval_name ON credit_approval(name);
CREATE INDEX idx_credit_approval_sale_order ON credit_approval(sale_order_id);
CREATE INDEX idx_credit_approval_partner ON credit_approval(partner_id);
CREATE INDEX idx_credit_approval_state ON credit_approval(state);
CREATE INDEX idx_credit_approval_date ON credit_approval(request_date);
CREATE INDEX idx_credit_approval_company ON credit_approval(company_id);
```

---

### 12.2 CREDIT_LIMIT_HISTORY (credit_limit_history)

**Overview:** Historical record of credit limit changes for customers. In v2.0, the `res.partner.credit_limit` native field from OCA `partner_credit_limit` is the authoritative credit limit source.

**Technical Details:**
- **Table Name:** credit_limit_history
- **Model:** credit.limit.history
- **Module:** OCA account_credit_control (previously sd_credit_control)
- **Estimated Rows:** 500 initial, 3,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| partner_id | Customer | Many2one | Y | Y | - | - | Customer | res.partner | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| old_limit | Old Credit Limit | Monetary (NUMERIC 16,4) | Y | Y | 0 | >= 0 | Previous limit | - | N |
| new_limit | New Credit Limit | Monetary (NUMERIC 16,4) | Y | Y | 0 | >= 0 | New limit | - | N |
| change_amount | Change Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Amount changed | - | N |
| change_percent | Change (%) | Float (NUMERIC 5,2) | N | N | Computed | - | Percentage change | - | N |
| change_date | Change Date | Date (DATE) | Y | Y | Today | - | When changed | - | Y |
| changed_by | Changed By | Many2one | Y | Y | Current | - | Who changed | res.users | Y |
| change_reason | Reason | Text (TEXT) | Y | N | - | - | Why changed | - | N |
| approved_by | Approved By | Many2one | Y | N | - | - | Approver | res.users | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT credit_limit_history_pkey PRIMARY KEY (id)
```

**Indexes:**
```sql
CREATE INDEX idx_credit_limit_history_partner ON credit_limit_history(partner_id);
CREATE INDEX idx_credit_limit_history_date ON credit_limit_history(change_date);
CREATE INDEX idx_credit_limit_history_company ON credit_limit_history(company_id);
```


---

## 13. CUSTOM MODULE MODELS - BANGLADESH VAT

### 13.1 MUSHAK_SIX_THREE (mushak_six_three)

**Overview:** Mushak 6.3 - Purchase Register for VAT reporting (Input Tax).

**Technical Details:**
- **Table Name:** mushak_six_three
- **Model:** mushak.six.three
- **Module:** sd_bangladesh_vat
- **Estimated Rows:** 10,000 initial, 50,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Reference | Char (VARCHAR 64) | Y | Y | Sequence | Unique | Entry number | - | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Entry status | - | Y |
| period_start | Period Start | Date (DATE) | Y | Y | - | - | Reporting period start | - | Y |
| period_end | Period End | Date (DATE) | Y | Y | - | >= period_start | Reporting period end | - | Y |
| invoice_date | Invoice Date | Date (DATE) | Y | Y | - | - | Supplier invoice date | - | Y |
| invoice_no | Invoice Number | Char (VARCHAR 64) | Y | Y | - | - | Supplier invoice no | - | Y |
| supplier_id | Supplier | Many2one | Y | Y | - | - | Vendor | res.partner | Y |
| supplier_bin | Supplier BIN | Char (VARCHAR 32) | Y | N | - | - | Supplier Business ID | - | N |
| supplier_address | Supplier Address | Char (VARCHAR 255) | Y | N | - | - | Vendor address | - | N |
| product_name | Product Name | Char (VARCHAR 255) | Y | Y | - | - | Product description | - | N |
| product_qty | Quantity | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Purchase quantity | - | N |
| uom | Unit | Char (VARCHAR 32) | Y | N | - | - | Unit of measure | - | N |
| unit_price | Unit Price | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Price per unit | - | N |
| total_value | Total Value | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line total | - | N |
| vat_rate | VAT Rate (%) | Float (NUMERIC 5,2) | Y | N | 0 | >= 0 | VAT percentage | - | N |
| vat_amount | VAT Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Input VAT | - | N |
| sd_amount | SD Amount | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Supplementary duty | - | N |
| at_amount | AT Amount | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Advance tax | - | N |
| total_amount | Total Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total with taxes | - | N |
| challan_no | Challan Number | Char (VARCHAR 64) | Y | N | - | - | VAT challan reference | - | N |
| challan_date | Challan Date | Date (DATE) | Y | N | - | - | VAT challan date | - | N |
| move_id | Journal Entry | Many2one | Y | N | - | - | GL entry | account.move | N |
| invoice_id | Vendor Bill | Many2one | Y | N | - | - | Source invoice | account.move | Y |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT mushak_six_three_pkey PRIMARY KEY (id)
CONSTRAINT mushak_six_three_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT mushak_six_three_check_period CHECK (period_end >= period_start)
```

**Indexes:**
```sql
CREATE INDEX idx_mushak_six_three_name ON mushak_six_three(name);
CREATE INDEX idx_mushak_six_three_supplier ON mushak_six_three(supplier_id);
CREATE INDEX idx_mushak_six_three_period ON mushak_six_three(period_start, period_end);
CREATE INDEX idx_mushak_six_three_state ON mushak_six_three(state);
CREATE INDEX idx_mushak_six_three_invoice ON mushak_six_three(invoice_id);
```

---

### 13.2 MUSHAK_NINE_ONE (mushak_nine_one)

**Overview:** Mushak 9.1 - Sales Register for VAT reporting (Output Tax).

**Technical Details:**
- **Table Name:** mushak_nine_one
- **Model:** mushak.nine.one
- **Module:** sd_bangladesh_vat
- **Estimated Rows:** 20,000 initial, 100,000 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Reference | Char (VARCHAR 64) | Y | Y | Sequence | Unique | Entry number | - | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Entry status | - | Y |
| period_start | Period Start | Date (DATE) | Y | Y | - | - | Reporting period start | - | Y |
| period_end | Period End | Date (DATE) | Y | Y | - | >= period_start | Reporting period end | - | Y |
| invoice_date | Invoice Date | Date (DATE) | Y | Y | - | - | Invoice date | - | Y |
| invoice_no | Invoice Number | Char (VARCHAR 64) | Y | Y | - | - | Invoice number | - | Y |
| customer_id | Customer | Many2one | Y | Y | - | - | Customer | res.partner | Y |
| customer_bin | Customer BIN | Char (VARCHAR 32) | Y | N | - | - | Customer Business ID | - | N |
| customer_address | Customer Address | Char (VARCHAR 255) | Y | N | - | - | Customer address | - | N |
| product_name | Product Name | Char (VARCHAR 255) | Y | Y | - | - | Product description | - | N |
| product_qty | Quantity | Float (NUMERIC 16,4) | Y | N | 0 | >= 0 | Sales quantity | - | N |
| uom | Unit | Char (VARCHAR 32) | Y | N | - | - | Unit of measure | - | N |
| unit_price | Unit Price | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Price per unit | - | N |
| total_value | Total Value | Monetary (NUMERIC 16,4) | N | N | Computed | - | Line total | - | N |
| vat_rate | VAT Rate (%) | Float (NUMERIC 5,2) | Y | N | 15 | >= 0 | VAT percentage | - | N |
| vat_amount | VAT Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Output VAT | - | N |
| sd_amount | SD Amount | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Supplementary duty | - | N |
| total_amount | Total Amount | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total with taxes | - | N |
| move_id | Journal Entry | Many2one | Y | N | - | - | GL entry | account.move | N |
| invoice_id | Customer Invoice | Many2one | Y | N | - | - | Source invoice | account.move | Y |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT mushak_nine_one_pkey PRIMARY KEY (id)
CONSTRAINT mushak_nine_one_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT mushak_nine_one_check_period CHECK (period_end >= period_start)
```

**Indexes:**
```sql
CREATE INDEX idx_mushak_nine_one_name ON mushak_nine_one(name);
CREATE INDEX idx_mushak_nine_one_customer ON mushak_nine_one(customer_id);
CREATE INDEX idx_mushak_nine_one_period ON mushak_nine_one(period_start, period_end);
CREATE INDEX idx_mushak_nine_one_state ON mushak_nine_one(state);
CREATE INDEX idx_mushak_nine_one_invoice ON mushak_nine_one(invoice_id);
```

---

### 13.3 MUSHAK_SIX_TWO_ONE (mushak_six_two_one)

**Overview:** Mushak 6.2.1 - VAT Return Summary Statement.

**Technical Details:**
- **Table Name:** mushak_six_two_one
- **Model:** mushak.six.two.one
- **Module:** sd_bangladesh_vat
- **Estimated Rows:** 100 initial, 600 in 5 years

| Field Name | Label | Type | Stored | Required | Default | Constraints | Help Text | Related Model | Index |
|------------|-------|------|--------|----------|---------|-------------|-----------|---------------|-------|
| id | ID | Integer (SERIAL) | Y | Y | Auto | Primary Key | Unique identifier | - | Y |
| name | Return Reference | Char (VARCHAR 64) | Y | Y | Sequence | Unique | Return number | - | Y |
| company_id | Company | Many2one | Y | Y | Current | - | Company | res.company | Y |
| state | Status | Selection (VARCHAR 32) | Y | Y | draft | - | Return status | - | Y |
| return_period | Return Period | Char (VARCHAR 32) | Y | Y | - | - | Monthly/Quarterly | - | Y |
| period_start | Period Start | Date (DATE) | Y | Y | - | - | Return period start | - | Y |
| period_end | Period End | Date (DATE) | Y | Y | - | >= period_start | Return period end | - | Y |
| filing_date | Filing Date | Date (DATE) | Y | N | - | - | When filed with NBR | - | Y |
| total_supplies_value | Total Supplies Value | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Total sales value | - | N |
| zero_rated_supplies | Zero Rated Supplies | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Zero rated sales | - | N |
| exempt_supplies | Exempt Supplies | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Exempt sales | - | N |
| standard_rated_supplies | Standard Rated Supplies | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | 15% VAT sales | - | N |
| output_vat | Output VAT | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Total output VAT | - | N |
| input_vat | Input VAT | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Total input VAT | - | N |
| net_vat | Net VAT Payable | Monetary (NUMERIC 16,4) | N | N | Computed | - | Output - Input | - | N |
| sd_payable | SD Payable | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Supplementary duty | - | N |
| at_deducted | AT Deducted | Monetary (NUMERIC 16,4) | Y | N | 0 | >= 0 | Advance tax deducted | - | N |
| total_payable | Total Payable | Monetary (NUMERIC 16,4) | N | N | Computed | - | Total dues | - | N |
| mushak_six_three_ids | Purchase Entries | Many2many | Y | N | - | - | Linked purchases | mushak.six.three | N |
| mushak_nine_one_ids | Sales Entries | Many2many | Y | N | - | - | Linked sales | mushak.nine.one | N |
| attachment_id | Filed Return | Many2one | Y | N | - | - | Filed document | ir.attachment | N |
| remarks | Remarks | Text (TEXT) | Y | N | - | - | Notes | - | N |
| create_uid | Created By | Many2one | Y | N | - | - | Creator | res.users | N |
| create_date | Created On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Creation date | - | N |
| write_uid | Last Updated By | Many2one | Y | N | - | - | Last updater | res.users | N |
| write_date | Last Updated On | Datetime (TIMESTAMP) | Y | N | NOW() | - | Update date | - | N |

**Constraints:**
```sql
CONSTRAINT mushak_six_two_one_pkey PRIMARY KEY (id)
CONSTRAINT mushak_six_two_one_name_company_uniq UNIQUE (name, company_id)
CONSTRAINT mushak_six_two_one_check_period CHECK (period_end >= period_start)
```

**Indexes:**
```sql
CREATE INDEX idx_mushak_six_two_one_name ON mushak_six_two_one(name);
CREATE INDEX idx_mushak_six_two_one_period ON mushak_six_two_one(period_start, period_end);
CREATE INDEX idx_mushak_six_two_one_state ON mushak_six_two_one(state);
```


---

## 14. FIELD CONVENTIONS AND NAMING PATTERNS

### 14.1 Standard Field Names

| Convention | Pattern | Example | Purpose |
|------------|---------|---------|---------|
| ID Fields | `id` | id | Primary key (auto-generated) |
| Name Fields | `name` | name, product_name | Display name, often required |
| Code Fields | `*_code` | default_code, hs_code | Short identifier codes |
| Reference Fields | `ref`, `reference` | ref, partner_ref | External/internal references |
| Date Fields | `*_date` | opening_date, expiry_date | Date values |
| Datetime Fields | `*_at` | created_at, approved_at | Timestamp values |
| Amount Fields | `*_amount` | lc_value, vat_amount | Monetary values |
| Quantity Fields | `*_qty`, `quantity` | product_qty, quantity | Numeric quantities |
| Rate Fields | `*_rate` | exchange_rate, cd_rate | Percentage rates |
| Boolean Fields | `is_*`, `has_*`, `*_ok` | is_active, has_tracking, sale_ok | Flags/True-False |
| State Fields | `state` | state | Status/workflow state |
| Type Fields | `*_type` | lc_type, move_type | Classification |
| Relation Fields | `*_id` (single), `*_ids` (multiple) | partner_id, order_ids | Relationships |
| User Fields | `*_uid` | create_uid, write_uid | User references |
| Computed Fields | Same as stored | amount_total (computed) | On-the-fly calculations |

### 14.2 Custom Field Prefix

All custom fields for Smart Distribution use the prefix `x_sd_` to distinguish from standard Odoo fields:

```python
# Custom field examples
x_sd_area = fields.Char(string='Area')
x_sd_credit_approved = fields.Boolean(string='Credit Approved')
x_sd_hs_code_master_id = fields.Many2one('hs.code.master', string='HS Code Master')
```

### 14.3 PostgreSQL Type Mapping

| Odoo Field Type | PostgreSQL Type | Notes |
|-----------------|-----------------|-------|
| fields.Char | VARCHAR(n) | Size specified or 255 default |
| fields.Text | TEXT | Unlimited length |
| fields.Integer | INTEGER | 4-byte integer |
| fields.Float | NUMERIC(p,s) | Precision/scale defined |
| fields.Monetary | NUMERIC(16,4) | Financial precision |
| fields.Boolean | BOOLEAN | True/False |
| fields.Date | DATE | Calendar date |
| fields.Datetime | TIMESTAMP WITHOUT TIME ZONE | UTC storage |
| fields.Binary | BYTEA | Files, images |
| fields.Selection | VARCHAR(n) | Selection value stored |
| fields.Many2one | INTEGER | Foreign key |
| fields.One2many | - | Virtual, no column |
| fields.Many2many | - | Junction table |
| fields.Html | TEXT | Sanitized HTML |
| fields.Json | JSONB | PostgreSQL JSON |

---

## 15. CONSTRAINTS SUMMARY

### 15.1 Unique Constraints

| Table | Constraint Name | Fields |
|-------|-----------------|--------|
| res_partner | res_partner_ref_company_uniq | ref, company_id |
| res_users | res_users_login_key | login |
| res_users | res_users_partner_id_unique | partner_id |
| res_company | res_company_name_uniq | name |
| res_company | res_company_partner_id_uniq | partner_id |
| product_template | product_template_default_code_company_uniq | default_code, company_id |
| product_template | product_template_barcode_company_uniq | barcode, company_id |
| product_product | product_product_default_code_company_uniq | default_code, company_id |
| product_product | product_product_barcode_company_uniq | barcode, company_id |
| product_product | product_product_combination_unique | product_tmpl_id, combination_indices |
| sale_order | sale_order_name_unique | name |
| purchase_order | purchase_order_name_unique | name |
| stock_warehouse | stock_warehouse_code_company_uniq | code, company_id |
| stock_location | stock_location_name_company_uniq | name, location_id, company_id |
| stock_lot | stock_lot_name_ref_product_id_uniq | name, ref, product_id, company_id |
| stock_quant | stock_quant_unique_quant | product_id, location_id, lot_id, package_id, owner_id, company_id |
| mrp_production | mrp_production_name_unique | name |
| account_move | account_move_name_company_uniq | name, company_id |
| lc_management | lc_management_name_company_uniq | name, company_id |
| landing_cost | landing_cost_name_company_uniq | name, company_id |
| credit_approval | credit_approval_name_company_uniq | name, company_id |
| mushak_six_three | mushak_six_three_name_company_uniq | name, company_id |
| mushak_nine_one | mushak_nine_one_name_company_uniq | name, company_id |
| mushak_six_two_one | mushak_six_two_one_name_company_uniq | name, company_id |
| hs_code_master | hs_code_master_name_company_uniq | name, company_id |

### 15.2 Check Constraints

| Table | Constraint | Condition |
|-------|------------|-----------|
| lc_management | lc_management_check_lc_value | lc_value > 0 |
| lc_management | lc_management_check_expiry_after_opening | expiry_date > opening_date |
| lc_management | lc_management_check_tolerance_percent | tolerance_percent >= 0 AND tolerance_percent <= 10 |
| lc_cost_line | lc_cost_line_check_amount | amount >= 0 |
| landing_cost | landing_cost_check_exchange_rate | exchange_rate > 0 |
| landing_cost_line | landing_cost_line_check_quantity | quantity > 0 |
| credit_approval | credit_approval_check_commitment | state != 'approved' OR commitment_date IS NOT NULL |
| mushak_six_three | mushak_six_three_check_period | period_end >= period_start |
| mushak_nine_one | mushak_nine_one_check_period | period_end >= period_start |
| mushak_six_two_one | mushak_six_two_one_check_period | period_end >= period_start |
| hs_code_master | hs_code_master_check_*_rate | *_rate >= 0 AND *_rate <= 100 |
| account_move_line | account_move_line_check_credit_debit | debit * credit = 0 |
| account_payment | account_payment_check_amount | amount > 0 |
| sale_order_line | sale_order_line_check_product_uom_qty | product_uom_qty > 0 |
| purchase_order_line | purchase_order_line_check_product_qty | product_qty > 0 |
| mrp_production | mrp_production_check_product_qty | product_qty > 0 |
| stock_move | stock_move_check_product_uom_qty | product_uom_qty >= 0 |
| stock_quant | stock_quant_check_quantity | quantity >= 0 |
| stock_quant | stock_quant_check_reserved_quantity | reserved_quantity >= 0 |

---

## 16. SELECTION VALUES REFERENCE

### 16.1 LC Management Selections

**lc_type:**
- sight: Sight LC
- usance: Usance LC
- at_sight: At Sight
- deferred: Deferred Payment
- revolving: Revolving LC
- back_to_back: Back-to-Back LC

**state (LC):**
- draft: Draft
- application: Application Prepared
- submitted: Submitted to Bank
- opened: LC Opened
- shipment_notified: Shipment Notified
- documents_submitted: Documents Submitted
- accepted: Accepted/Paid
- closed: Closed
- cancelled: Cancelled

**partial_shipment / transhipment:**
- allowed: Allowed
- prohibited: Prohibited
- conditional: Conditional

**document_type:**
- commercial_invoice: Commercial Invoice
- packing_list: Packing List
- bill_of_lading: Bill of Lading/Airway Bill
- certificate_of_origin: Certificate of Origin
- insurance_certificate: Insurance Certificate
- quality_certificate: Quality Certificate
- gsp_certificate: GSP Certificate
- phytosanitary: Phytosanitary Certificate
- fumigation: Fumigation Certificate
- beneficiary_certificate: Beneficiary Certificate
- other: Other Document

**cost_type:**
- opening_commission: Opening Commission
- amendment_fee: Amendment Fee
- postage_courier: Postage/Courier
- swift_charges: SWIFT Charges
- acceptance_commission: Acceptance Commission
- negotiation_commission: Negotiation Commission
- interest: Interest (Usance)
- other: Other Charges

**alert_type:**
- expiry_90: 90 Days to Expiry
- expiry_60: 60 Days to Expiry
- expiry_30: 30 Days to Expiry
- expiry_7: 7 Days to Expiry
- payment_due_30: Payment Due in 30 Days
- payment_due_7: Payment Due in 7 Days
- shipment_delay: Shipment Delay
- document_missing: Missing Documents
- other: Other Alert

### 16.2 Credit Control Selections

**approval_level:**
- manager: Sales Manager (< 10% excess)
- finance: Finance Director (10-25% excess)
- md: Managing Director (> 25% excess)

**state (Credit Approval):**
- pending: Pending Approval
- approved: Approved
- rejected: Rejected
- cancelled: Cancelled

### 16.3 VAT Module Selections

**state (Mushak forms):**
- draft: Draft
- confirmed: Confirmed
- filed: Filed with NBR
- cancelled: Cancelled

### 16.4 Standard Odoo Selections

**state (Sale Order):**
- draft: Quotation
- sent: Quotation Sent
- sale: Sales Order
- done: Locked
- cancel: Cancelled

**state (Purchase Order):**
- draft: RFQ
- sent: RFQ Sent
- to_approve: To Approve
- purchase: Purchase Order
- done: Locked
- cancel: Cancelled

**state (Stock Picking):**
- draft: Draft
- waiting: Waiting Another Operation
- confirmed: Waiting
- assigned: Ready
- done: Done
- cancel: Cancelled

**state (Account Move):**
- draft: Draft
- posted: Posted
- cancel: Cancelled

---

## 17. SAMPLE DATA

### 17.1 Sample LC Management Record

```json
{
  "name": "LC-2026-0042",
  "reference": "APP/2026/042",
  "lc_type": "usance",
  "state": "opened",
  "partner_id": "Nannys Cyprus Ltd (ID: 152)",
  "issuing_bank_id": "Standard Chartered Bank (ID: 201)",
  "currency_id": "USD",
  "lc_value": 125000.00,
  "lc_value_bdt": 13750000.00,
  "exchange_rate_opening": 110.000000,
  "tolerance_percent": 5.0,
  "incoterm_id": "CIF",
  "port_of_loading": "Limassol, Cyprus",
  "port_of_discharge": "Chittagong, Bangladesh",
  "application_date": "2026-01-15",
  "opening_date": "2026-01-18",
  "expiry_date": "2026-04-18",
  "latest_shipment_date": "2026-03-31",
  "usance_days": 90,
  "partial_shipment": "allowed",
  "transhipment": "allowed",
  "remarks": "Baby diapers import - Q2 stock"
}
```

### 17.2 Sample Landed Cost Calculation

```json
{
  "name": "LC/2026-0042",
  "cif_value_fc": 125000.00,
  "cif_value_bdt": 13750000.00,
  "exchange_rate": 110.00,
  "freight_amount": 0.00,
  "insurance_amount": 0.00,
  "cf_charges": 85000.00,
  "port_charges": 25000.00,
  "transport_charges": 45000.00,
  "lc_bank_charges": 42000.00,
  "assessable_value": 13750000.00,
  "cd_amount": 2750000.00,
  "rd_amount": 687500.00,
  "sd_amount": 0.00,
  "vat_amount": 2461875.00,
  "ait_amount": 275000.00,
  "atv_amount": 0.00,
  "total_duty": 6174375.00,
  "total_landed_cost": 20046250.00,
  "lines": [
    {
      "product_id": "Nannys Baby Diapers S30",
      "hs_code_id": "9619.00.00",
      "quantity": 5000,
      "unit_price_fc": 15.00,
      "total_price_fc": 75000.00,
      "unit_landed_cost": 2405.55,
      "total_landed_cost": 12027750.00
    },
    {
      "product_id": "Nannys Baby Diapers M30",
      "hs_code_id": "9619.00.00",
      "quantity": 3333,
      "unit_price_fc": 15.00,
      "total_price_fc": 49995.00,
      "unit_landed_cost": 2405.55,
      "total_landed_cost": 8018500.00
    }
  ]
}
```

### 17.3 Sample HS Codes with Bangladesh Duty Rates

| HS Code | Description | CD% | RD% | SD% | VAT% | AIT% |
|---------|-------------|-----|-----|-----|------|------|
| 9619.00.00 | Sanitary towels, diapers | 25 | 5 | 0 | 15 | 5 |
| 3307.90.00 | Deodorants, air fresheners | 25 | 0 | 0 | 15 | 5 |
| 3401.19.00 | Soap | 25 | 0 | 0 | 15 | 5 |
| 3304.99.00 | Beauty/make-up preparations | 25 | 0 | 20 | 15 | 5 |
| 2106.90.99 | Food preparations | 25 | 0 | 0 | 15 | 5 |
| 4015.11.00 | Medical gloves | 5 | 0 | 0 | 15 | 5 |
| 2202.10.00 | Waters with sugar | 25 | 0 | 0 | 15 | 5 |
| 1704.90.00 | Sugar confectionery | 25 | 0 | 0 | 15 | 5 |

### 17.4 Sample Credit Approval Record

```json
{
  "name": "CA-2026-0156",
  "sale_order_id": "SO2026/004521",
  "partner_id": "ABC Traders Ltd (ID: 328)",
  "credit_limit": 500000.00,
  "current_receivable": 485000.00,
  "order_amount": 150000.00,
  "excess_amount": 135000.00,
  "excess_percent": 27.0,
  "request_reason": "Regular customer, timely payment history",
  "commitment_note": "Payment by cheque on delivery",
  "commitment_date": "2026-02-15",
  "approval_level": "md",
  "state": "approved"
}
```

---

## 18. APPENDICES

### Appendix A: Entity Relationship Summary

**Core Relationships:**
```
res_company (1) ----< (*) res_users
res_company (1) ----< (*) res_partner
res_partner (1) ----< (*) sale_order
res_partner (1) ----< (*) purchase_order
res_partner (1) ----< (*) lc_management
product_template (1) --< (*) product_product
```

**LC Management Relationships:**
```
lc_management (1) --< (*) lc_amendment
lc_management (1) --< (*) lc_document
lc_management (1) --< (*) lc_cost_line
lc_management (1) --< (*) lc_alert
lc_management (1) --< (*) landing_cost
lc_management (*) -- (*) purchase_order
```

**Landing Cost Relationships:**
```
landing_cost (1) --< (*) landing_cost_line
landing_cost_line (1) --> (1) hs_code_master
landing_cost_line (1) --> (1) product_product
```

**VAT Module Relationships:**
```
mushak_six_two_one (1) -- (*) mushak_six_three
mushak_six_two_one (1) -- (*) mushak_nine_one
mushak_six_three (1) --> (1) account_move
mushak_nine_one (1) --> (1) account_move
```

### Appendix B: Database Size Estimates

| Table | Initial Rows | 5-Year Rows | Row Size | Initial Size | 5-Year Size |
|-------|--------------|-------------|----------|--------------|-------------|
| res_partner | 500 | 3,000 | 2 KB | 1 MB | 6 MB |
| res_users | 80 | 150 | 1 KB | 80 KB | 150 KB |
| product_template | 200 | 500 | 1.5 KB | 300 KB | 750 KB |
| product_product | 350 | 1,000 | 1 KB | 350 KB | 1 MB |
| sale_order | 10,000 | 50,000 | 2 KB | 20 MB | 100 MB |
| sale_order_line | 50,000 | 300,000 | 1 KB | 50 MB | 300 MB |
| purchase_order | 5,000 | 25,000 | 2 KB | 10 MB | 50 MB |
| stock_picking | 50,000 | 250,000 | 1.5 KB | 75 MB | 375 MB |
| stock_move | 200,000 | 1,000,000 | 1 KB | 200 MB | 1 GB |
| stock_lot | 20,000 | 100,000 | 0.5 KB | 10 MB | 50 MB |
| stock_quant | 50,000 | 200,000 | 0.5 KB | 25 MB | 100 MB |
| account_move | 100,000 | 500,000 | 1 KB | 100 MB | 500 MB |
| account_move_line | 500,000 | 2,500,000 | 0.5 KB | 250 MB | 1.25 GB |
| lc_management | 500 | 3,000 | 3 KB | 1.5 MB | 9 MB |
| lc_amendment | 100 | 600 | 1 KB | 100 KB | 600 KB |
| lc_cost_line | 2,000 | 12,000 | 0.5 KB | 1 MB | 6 MB |
| landing_cost | 300 | 1,800 | 2 KB | 600 KB | 3.6 MB |
| landing_cost_line | 1,500 | 9,000 | 1 KB | 1.5 MB | 9 MB |
| hs_code_master | 500 | 1,000 | 0.5 KB | 250 KB | 500 KB |
| credit_approval | 1,000 | 6,000 | 2 KB | 2 MB | 12 MB |
| mushak_six_three | 10,000 | 50,000 | 1 KB | 10 MB | 50 MB |
| mushak_nine_one | 20,000 | 100,000 | 1 KB | 20 MB | 100 MB |
| mushak_six_two_one | 100 | 600 | 2 KB | 200 KB | 1.2 MB |
| **TOTAL** | **~970K** | **~4.8M** | - | **~800 MB** | **~4 GB** |

*Note: Size estimates include indexes and overhead. Actual sizes may vary.*

### Appendix C: Document Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 03, 2026 | Database Architect | Initial release - Complete data dictionary |

### Appendix D: Related Documents

1. DEV-003 Database Design and Naming Standards
2. BRD - Business Requirements Document
3. URD - User Requirements Document
4. FND-001 System Architecture Document

---

**END OF DATA DICTIONARY (DB-002)**

*This document is part of the Smart Distribution ERP Implementation documentation set.*
*For questions or clarifications, contact the Lead Database Architect.*
