# MASTER DATA IMPORT TEMPLATES
## Smart Distribution ERP Implementation
### MIG-001 | Phase 1: Pre-UAT Requirements

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MIG-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Data Migration Specialist |
| Date | February 04, 2026 |
| Priority | High |
| Related Documents | FND-006 Data Migration Strategy, DB-002 Data Dictionary |
| Review Cycle | Pre-Migration Review |

> **v2.0 Note:** Field mappings in these templates (e.g., `x_sd_credit_limit_alert`, `x_sd_expiry_alert_days`) remain valid as custom field extensions. In v2.0, credit control logic is handled by OCA `account_credit_control` + `partner_credit_limit` modules, and expiry tracking by native Odoo 19 `product_expiry`. The `credit_limit` field maps to the standard `res.partner` field used by `partner_credit_limit`. See Technology Stack v2.0 for module context.

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Scope and Objectives](#2-scope-and-objectives)
3. [Template Overview](#3-template-overview)
4. [Customer Master Template](#4-customer-master-template)
5. [Vendor Master Template](#5-vendor-master-template)
6. [Product Master Template](#6-product-master-template)
7. [Chart of Accounts Template](#7-chart-of-accounts-template)
8. [Employee Master Template](#8-employee-master-template)
9. [Warehouse and Location Template](#9-warehouse-and-location-template)
10. [Opening Stock Template](#10-opening-stock-template)
11. [Opening Balance Templates](#11-opening-balance-templates)
12. [Data Dictionary Reference](#12-data-dictionary-reference)
13. [Validation Rules Summary](#13-validation-rules-summary)
14. [Template Usage Guidelines](#14-template-usage-guidelines)
15. [Error Handling Procedures](#15-error-handling-procedures)
16. [Sign-off Requirements](#16-sign-off-requirements)
17. [Appendices](#17-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document provides comprehensive Excel/CSV import templates for all master data entities required for the Smart Distribution ERP implementation. These templates serve as the standardized format for data extraction from source systems (Excel files, Tally ERP 9) and loading into Odoo 19 Community Edition.

### 1.2 Template Objectives

| Objective | Description | Success Criteria |
|-----------|-------------|------------------|
| Standardization | Uniform data format across all entities | 100% template compliance |
| Validation | Built-in validation rules | 99% data quality |
| Completeness | All required fields defined | 100% mandatory fields |
| Traceability | Clear field mapping to Odoo | Complete mapping documentation |
| Usability | User-friendly for data stewards | Training completion sign-off |

### 1.3 Template Inventory

| Template ID | Entity | Est. Records | Priority | Data Steward |
|-------------|--------|--------------|----------|--------------|
| TPL-001 | Customers | 200+ | Critical | Sales Manager |
| TPL-002 | Vendors | 100+ | Critical | Purchase Manager |
| TPL-003 | Products | 135+ SKUs | Critical | Warehouse Manager |
| TPL-004 | Chart of Accounts | 200+ | Critical | Accounts Manager |
| TPL-005 | Employees | 60+ | High | HR Manager |
| TPL-006 | Warehouses/Locations | 3 + 15 | Critical | Warehouse Manager |
| TPL-007 | Opening Stock | 135+ lines | Critical | Warehouse Manager |
| TPL-008 | Customer Balances (AR) | 200+ | Critical | Accounts Manager |
| TPL-009 | Vendor Balances (AP) | 100+ | Critical | Accounts Manager |
| TPL-010 | Bank Balances | 5+ | Critical | Accounts Manager |

---

## 2. SCOPE AND OBJECTIVES

### 2.1 In Scope

**Master Data Entities:**
- Customer/Partner master data
- Vendor/Supplier master data
- Product master data (templates and variants)
- Chart of Accounts (Bangladesh standard)
- Employee master data
- Warehouse and location hierarchy
- Unit of Measure (UoM) mapping
- Opening inventory with batch/expiry tracking
- Opening balances (AR, AP, Bank, GL)

### 2.2 Out of Scope

| Item | Reason | Alternative |
|------|--------|-------------|
| Historical transactions | Optional Phase 3 | MIG-002 procedures |
| Archived documents | Not business-critical | Document management |
| System configurations | Technical setup | FND-001 architecture |
| User accounts | Security setup | FND-002 security |

### 2.3 Data Quality Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| Completeness | 99% | Mandatory fields populated |
| Accuracy | 95% | Matches source system |
| Consistency | 99% | No conflicting data |
| Uniqueness | 100% | Zero duplicate records |
| Format Compliance | 100% | Template validation pass |

---

## 3. TEMPLATE OVERVIEW

### 3.1 File Format Specifications

| Parameter | Specification | Notes |
|-----------|---------------|-------|
| File Format | Excel (.xlsx) or CSV | Excel preferred for validation |
| Encoding | UTF-8 | Required for Bengali characters |
| Delimiter (CSV) | Comma (,) | Escape commas in text |
| Quote Character | Double quote (") | For text with delimiters |
| Header Row | Row 1 | Exact field names required |
| Data Start Row | Row 2 | First data row |
| Date Format | DD-MM-YYYY | Bangladesh standard |
| Decimal Separator | Period (.) | No thousands separator |
| Currency Format | Numeric only | No symbols (BDT, $) |
| Boolean Format | TRUE/FALSE | Or Yes/No |

### 3.2 File Naming Convention

```
[ENTITY]_[SOURCE]_[YYYYMMDD]_[VERSION].xlsx

Examples:
- CUSTOMERS_EXCEL_20260815_v1.xlsx
- VENDORS_TALLY_20260815_v1.xlsx
- PRODUCTS_MASTER_20260815_v1.xlsx
- OPENING_STOCK_20260820_v1.xlsx
```

### 3.3 Field Indicator Legend

| Indicator | Meaning | Action |
|-----------|---------|--------|
| **M** | Mandatory | Must be populated |
| **O** | Optional | Can be empty |
| **C** | Conditional | Required based on conditions |
| **R** | Reference | Must match existing record |
| **U** | Unique | Must be unique across dataset |
| **D** | Default | System default if empty |

### 3.4 Validation Color Coding (Excel)

| Color | Meaning |
|-------|---------|
| Red | Mandatory field |
| Yellow | Conditional field |
| Green | Optional field |
| Blue | Reference/Lookup field |
| Gray | System-generated (do not fill) |

---

## 4. CUSTOMER MASTER TEMPLATE

### 4.1 Template: TPL-001_Customer_Master.xlsx

**Purpose:** Import customer/partner records into Odoo res.partner model

**Estimated Records:** 200+

**Data Steward:** Sales Manager

### 4.2 Field Definitions

| # | Field Name | Label | Type | Req | Unique | Max Length | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|------------|--------------|
| 1 | customer_code | Customer Code | Text | M | U | 20 | Alphanumeric | ref | CUST-001 |
| 2 | customer_name | Customer Name | Text | M | - | 100 | Not empty | name | ABC Trading Ltd |
| 3 | customer_type | Customer Type | Selection | M | - | 20 | Valid selection | x_sd_customer_type | Retailer |
| 4 | is_company | Is Company | Boolean | M | - | 5 | TRUE/FALSE | is_company | TRUE |
| 5 | parent_company | Parent Company | Text | C | - | 100 | Existing customer | parent_id | - |
| 6 | contact_person | Contact Person | Text | M | - | 100 | Not empty | x_sd_contact_person | Mr. Rahman |
| 7 | street | Street Address | Text | M | - | 128 | Not empty | street | 123 Main Road |
| 8 | street2 | Street Line 2 | Text | O | - | 128 | - | street2 | Building A |
| 9 | city | City | Text | M | - | 64 | Not empty | city | Dhaka |
| 10 | zip_code | ZIP/Postal Code | Text | O | - | 10 | Numeric | zip | 1205 |
| 11 | country | Country | Text | M | - | 50 | Valid country | country_id | Bangladesh |
| 12 | state_division | State/Division | Text | O | - | 50 | Valid state | state_id | Dhaka Division |
| 13 | phone | Phone Number | Text | M | - | 20 | BD format | phone | +880-2-12345678 |
| 14 | mobile | Mobile Number | Text | M | - | 20 | 01XXXXXXXXX | mobile | 01712345678 |
| 15 | email | Email Address | Text | O | - | 100 | Valid email | email | customer@example.com |
| 16 | website | Website | Text | O | - | 200 | Valid URL | website | www.example.com |
| 17 | tin_number | TIN Number | Text | C | - | 12 | 12 digits | x_sd_tin | 123456789012 |
| 18 | bin_number | BIN Number | Text | C | - | 17 | 13 or 17 digits | x_sd_bin | 12345678901234567 |
| 19 | vat_registration | VAT Registration | Text | O | - | 20 | Alphanumeric | vat | VAT-123456 |
| 20 | credit_limit | Credit Limit (BDT) | Decimal | M | - | 16,2 | >= 0 | credit_limit | 500000.00 |
| 21 | credit_alert_percent | Credit Alert % | Decimal | D | - | 5,2 | 0-100 | x_sd_credit_limit_alert | 80.00 |
| 22 | payment_terms | Payment Terms | Text | M | - | 50 | Valid terms | property_payment_term_id | 30 Days |
| 23 | pricelist | Price List | Text | O | - | 50 | Valid pricelist | property_product_pricelist | Standard |
| 24 | salesperson | Salesperson | Text | O | - | 100 | Existing user | user_id | admin |
| 25 | sales_team | Sales Team | Text | O | - | 50 | Existing team | team_id | Bangladesh Sales |
| 26 | area | Area/Territory | Text | M | - | 64 | Not empty | x_sd_area | Dhaka North |
| 27 | block | Block/Zone | Text | M | - | 64 | Not empty | x_sd_block | Gulshan |
| 28 | sales_officer | Sales Officer | Text | M | - | 100 | Existing user | x_sd_sales_officer | SO001 |
| 29 | incharge_name | In-charge Name | Text | O | - | 100 | - | x_sd_incharge_name | Mr. Karim |
| 30 | currency | Currency | Text | D | - | 3 | Valid currency | currency_id | BDT |
| 31 | language | Language | Text | D | - | 10 | Valid language | lang | en_US |
| 32 | notes | Notes | Text | O | - | 500 | - | comment | Special instructions |
| 33 | active | Active | Boolean | D | - | 5 | TRUE/FALSE | active | TRUE |

### 4.3 Selection Values

**customer_type:**
| Value | Display Name |
|-------|--------------|
| retailer | Retailer |
| wholesaler | Wholesaler |
| distributor | Distributor |
| corporate | Corporate |
| ecommerce | E-Commerce |

**payment_terms:**
| Value | Display Name |
|-------|--------------|
| Immediate | Immediate Payment |
| 15 Days | 15 Days |
| 30 Days | 30 Days |
| 45 Days | 45 Days |
| 60 Days | 60 Days |

### 4.4 Conditional Rules

| Field | Condition | Rule |
|-------|-----------|------|
| tin_number | is_company = TRUE | Required for companies |
| bin_number | credit_limit > 500000 | Required for high-value customers |
| parent_company | is_company = FALSE | Required for contacts |

### 4.5 Sample Data

```csv
customer_code,customer_name,customer_type,is_company,parent_company,contact_person,street,street2,city,zip_code,country,state_division,phone,mobile,email,website,tin_number,bin_number,vat_registration,credit_limit,credit_alert_percent,payment_terms,pricelist,salesperson,sales_team,area,block,sales_officer,incharge_name,currency,language,notes,active
CUST-001,ABC Trading Ltd,wholesaler,TRUE,,Mr. Rahman,123 Main Road,Building A,Dhaka,1205,Bangladesh,Dhaka Division,+880-2-12345678,01712345678,abc@example.com,www.abctrading.com,123456789012,12345678901234567,VAT-123456,500000.00,80.00,30 Days,Standard,admin,Bangladesh Sales,Dhaka North,Gulshan,SO001,Mr. Karim,BDT,en_US,Priority customer,TRUE
CUST-002,XYZ Retail Store,retailer,TRUE,,Mrs. Akter,456 Market Street,,Chittagong,4000,Bangladesh,Chittagong Division,+880-31-654321,01812345678,xyz@example.com,,234567890123,,VAT-234567,200000.00,80.00,15 Days,Standard,admin,Bangladesh Sales,Chittagong,Agrabad,SO002,,BDT,en_US,,TRUE
```

### 4.6 Odoo Field Mapping

| Template Field | Odoo Model | Odoo Field | Field Type | Notes |
|----------------|------------|------------|------------|-------|
| customer_code | res.partner | ref | Char | Unique reference |
| customer_name | res.partner | name | Char | Display name |
| customer_type | res.partner | x_sd_customer_type | Selection | Custom field |
| is_company | res.partner | is_company | Boolean | Company flag |
| credit_limit | res.partner | credit_limit | Monetary | In BDT |
| payment_terms | res.partner | property_payment_term_id | Many2one | Lookup |
| country | res.partner | country_id | Many2one | Lookup by name |
| state_division | res.partner | state_id | Many2one | Lookup by name |

---

## 5. VENDOR MASTER TEMPLATE

### 5.1 Template: TPL-002_Vendor_Master.xlsx

**Purpose:** Import vendor/supplier records into Odoo res.partner model

**Estimated Records:** 100+

**Data Steward:** Purchase Manager

### 5.2 Field Definitions

| # | Field Name | Label | Type | Req | Unique | Max Length | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|------------|--------------|
| 1 | vendor_code | Vendor Code | Text | M | U | 20 | Alphanumeric | ref | VEND-001 |
| 2 | vendor_name | Vendor Name | Text | M | - | 100 | Not empty | name | Global Imports Ltd |
| 3 | vendor_type | Vendor Type | Selection | M | - | 20 | Valid selection | x_sd_vendor_type | import |
| 4 | is_company | Is Company | Boolean | M | - | 5 | TRUE/FALSE | is_company | TRUE |
| 5 | contact_person | Contact Person | Text | M | - | 100 | Not empty | x_sd_contact_person | Mr. Lee |
| 6 | street | Street Address | Text | M | - | 128 | Not empty | street | 88 Industrial Zone |
| 7 | street2 | Street Line 2 | Text | O | - | 128 | - | street2 | Unit 5 |
| 8 | city | City | Text | M | - | 64 | Not empty | city | Shanghai |
| 9 | zip_code | ZIP/Postal Code | Text | O | - | 20 | - | zip | 200000 |
| 10 | country | Country | Text | M | - | 50 | Valid country | country_id | China |
| 11 | state | State/Province | Text | O | - | 50 | Valid state | state_id | Shanghai |
| 12 | phone | Phone Number | Text | M | - | 30 | Valid format | phone | +86-21-12345678 |
| 13 | mobile | Mobile Number | Text | O | - | 30 | Valid format | mobile | +86-13912345678 |
| 14 | email | Email Address | Text | M | - | 100 | Valid email | email | vendor@example.com |
| 15 | website | Website | Text | O | - | 200 | Valid URL | website | www.globalimports.com |
| 16 | tin_number | TIN Number | Text | C | - | 32 | Country format | x_sd_tin | 91310000MA1K3J9X4W |
| 17 | bin_number | BIN Number | Text | C | - | 17 | BD vendors only | x_sd_bin | - |
| 18 | vat_registration | VAT Registration | Text | O | - | 32 | Alphanumeric | vat | CN-VAT-123456 |
| 19 | currency | Currency | Text | M | - | 3 | Valid currency | currency_id | USD |
| 20 | payment_terms | Payment Terms | Text | M | - | 50 | Valid terms | property_supplier_payment_term_id | 30 Days |
| 21 | bank_name | Bank Name | Text | M | - | 100 | Not empty | x_sd_bank_name | Bank of China |
| 22 | bank_account_number | Bank Account No | Text | M | - | 50 | Alphanumeric | x_sd_bank_account | 6212261234567890 |
| 23 | swift_code | SWIFT/BIC Code | Text | C | - | 11 | Valid SWIFT | x_sd_swift_code | BKCHCNBJ |
| 24 | bank_address | Bank Address | Text | O | - | 200 | - | x_sd_bank_address | Shanghai Branch |
| 25 | import_license | Import License | Text | C | - | 50 | Import vendors | x_sd_import_license | IMP-2026-001 |
| 26 | default_incoterm | Default Incoterm | Text | C | - | 10 | Valid incoterm | x_sd_default_incoterm | CIF |
| 27 | lead_time_days | Lead Time (Days) | Integer | O | - | 4 | >= 0 | x_sd_lead_time | 45 |
| 28 | minimum_order | Minimum Order (USD) | Decimal | O | - | 16,2 | >= 0 | x_sd_min_order | 5000.00 |
| 29 | quality_rating | Quality Rating | Selection | O | - | 10 | 1-5 stars | x_sd_quality_rating | 4 |
| 30 | notes | Notes | Text | O | - | 500 | - | comment | Preferred supplier |
| 31 | active | Active | Boolean | D | - | 5 | TRUE/FALSE | active | TRUE |

### 5.3 Selection Values

**vendor_type:**
| Value | Display Name |
|-------|--------------|
| local | Local Vendor |
| import | Import Vendor |
| service | Service Provider |

**default_incoterm:**
| Value | Display Name |
|-------|--------------|
| FOB | Free on Board |
| CIF | Cost, Insurance & Freight |
| CNF | Cost & Freight |
| EXW | Ex Works |
| DDP | Delivered Duty Paid |

### 5.4 Conditional Rules

| Field | Condition | Rule |
|-------|-----------|------|
| swift_code | vendor_type = import | Required for international |
| import_license | vendor_type = import | Required for imports |
| bin_number | country = Bangladesh | Required for local vendors |

### 5.5 Sample Data

```csv
vendor_code,vendor_name,vendor_type,is_company,contact_person,street,street2,city,zip_code,country,state,phone,mobile,email,website,tin_number,bin_number,vat_registration,currency,payment_terms,bank_name,bank_account_number,swift_code,bank_address,import_license,default_incoterm,lead_time_days,minimum_order,quality_rating,notes,active
VEND-001,Global Imports Ltd,import,TRUE,Mr. Lee,88 Industrial Zone,Unit 5,Shanghai,200000,China,Shanghai,+86-21-12345678,+86-13912345678,sales@globalimports.com,www.globalimports.com,91310000MA1K3J9X4W,,CN-VAT-123456,USD,30 Days,Bank of China,6212261234567890,BKCHCNBJ,Shanghai Branch,IMP-2026-001,CIF,45,5000.00,4,Preferred supplier for raw materials,TRUE
VEND-002,BD Packaging Co,local,TRUE,Mr. Hasan,45 Industrial Area,,Gazipur,1700,Bangladesh,Dhaka Division,+880-2-9876543,01612345678,sales@bdpackaging.com,www.bdpackaging.com,345678901234,34567890123456789,VAT-BD-345,BDT,15 Days,Dutch Bangla Bank,1234567890123,DBBLBDDH,Dhaka Main Branch,,,7,10000.00,5,Local packaging supplier,TRUE
```

---

## 6. PRODUCT MASTER TEMPLATE

### 6.1 Template: TPL-003_Product_Master.xlsx

**Purpose:** Import product templates and variants into Odoo product.template model

**Estimated Records:** 135+ SKUs with ~400 variants

**Data Steward:** Warehouse Manager

### 6.2 Field Definitions

| # | Field Name | Label | Type | Req | Unique | Max Length | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|------------|--------------|
| 1 | sku_code | SKU Code | Text | M | U | 30 | Alphanumeric | default_code | SKU-WW-001 |
| 2 | product_name | Product Name | Text | M | - | 150 | Not empty | name | SmartCare Wet Wipes 80pcs |
| 3 | product_type | Product Type | Selection | M | - | 15 | Valid type | type | storable |
| 4 | category | Product Category | Text | M | - | 100 | Existing category | categ_id | Baby Care / Wet Wipes |
| 5 | brand | Brand | Text | O | - | 50 | - | x_sd_brand_id | SmartCare |
| 6 | barcode | Barcode/EAN | Text | O | U | 20 | Valid barcode | barcode | 8801234567890 |
| 7 | hs_code | HS Code | Text | M | - | 12 | Valid HS code | hs_code | 3307900000 |
| 8 | uom | Unit of Measure | Text | M | - | 20 | Existing UoM | uom_id | Pieces |
| 9 | purchase_uom | Purchase UoM | Text | O | - | 20 | Existing UoM | uom_po_id | Carton |
| 10 | uom_conversion | UoM Conversion | Decimal | C | - | 10,4 | > 0 | x_sd_uom_conversion | 24.0000 |
| 11 | sale_price | Sale Price (BDT) | Decimal | M | - | 16,4 | >= 0 | list_price | 150.0000 |
| 12 | cost_price | Cost Price (BDT) | Decimal | M | - | 16,4 | >= 0 | standard_price | 95.0000 |
| 13 | sale_ok | Can be Sold | Boolean | D | - | 5 | TRUE/FALSE | sale_ok | TRUE |
| 14 | purchase_ok | Can be Purchased | Boolean | D | - | 5 | TRUE/FALSE | purchase_ok | TRUE |
| 15 | tracking | Tracking | Selection | M | - | 10 | Valid tracking | tracking | lot |
| 16 | expiry_tracking | Expiry Tracking | Boolean | M | - | 5 | TRUE/FALSE | use_expiration_date | TRUE |
| 17 | expiry_alert_days | Expiry Alert Days | Integer | C | - | 4 | > 0 | x_sd_expiry_alert_days | 90 |
| 18 | weight_kg | Weight (kg) | Decimal | O | - | 10,4 | >= 0 | weight | 0.5000 |
| 19 | volume_m3 | Volume (m3) | Decimal | O | - | 10,6 | >= 0 | volume | 0.001500 |
| 20 | min_stock | Minimum Stock | Decimal | O | - | 16,4 | >= 0 | x_sd_min_stock | 100.0000 |
| 21 | max_stock | Maximum Stock | Decimal | O | - | 16,4 | >= 0 | x_sd_max_stock | 1000.0000 |
| 22 | reorder_qty | Reorder Quantity | Decimal | O | - | 16,4 | >= 0 | x_sd_reorder_qty | 500.0000 |
| 23 | landed_cost_percent | Landed Cost % | Decimal | O | - | 5,2 | 0-100 | x_sd_landed_cost_percent | 35.00 |
| 24 | mrp_type | MRP Type | Selection | O | - | 10 | Valid type | x_sd_mrp_type | buy |
| 25 | batch_mandatory | Batch Mandatory | Boolean | D | - | 5 | TRUE/FALSE | x_sd_batch_mandatory | TRUE |
| 26 | default_vendor | Default Vendor | Text | O | - | 50 | Existing vendor | seller_ids | VEND-001 |
| 27 | vendor_lead_time | Vendor Lead Time | Integer | O | - | 4 | >= 0 | - | 45 |
| 28 | income_account | Income Account | Text | O | - | 20 | Existing account | property_account_income_id | 4100 |
| 29 | expense_account | Expense Account | Text | O | - | 20 | Existing account | property_account_expense_id | 5100 |
| 30 | vat_category | VAT Category | Selection | M | - | 15 | Valid category | x_sd_vat_category | standard |
| 31 | description | Description | Text | O | - | 500 | - | description | Product description |
| 32 | sales_description | Sales Description | Text | O | - | 500 | - | description_sale | For quotations |
| 33 | active | Active | Boolean | D | - | 5 | TRUE/FALSE | active | TRUE |

### 6.3 Selection Values

**product_type:**
| Value | Display Name |
|-------|--------------|
| storable | Storable Product |
| consu | Consumable |
| service | Service |

**tracking:**
| Value | Display Name |
|-------|--------------|
| none | No Tracking |
| lot | By Lots |
| serial | By Serial Number |

**mrp_type:**
| Value | Display Name |
|-------|--------------|
| buy | Buy |
| make | Make |
| both | Both |

**vat_category:**
| Value | Display Name |
|-------|--------------|
| standard | Standard (15% VAT) |
| zero_rated | Zero Rated (0%) |
| exempt | Exempt |

### 6.4 Conditional Rules

| Field | Condition | Rule |
|-------|-----------|------|
| uom_conversion | purchase_uom != uom | Required when different |
| expiry_alert_days | expiry_tracking = TRUE | Required for expiry products |
| default_vendor | purchase_ok = TRUE | Recommended for purchased items |

### 6.5 Sample Data

```csv
sku_code,product_name,product_type,category,brand,barcode,hs_code,uom,purchase_uom,uom_conversion,sale_price,cost_price,sale_ok,purchase_ok,tracking,expiry_tracking,expiry_alert_days,weight_kg,volume_m3,min_stock,max_stock,reorder_qty,landed_cost_percent,mrp_type,batch_mandatory,default_vendor,vendor_lead_time,income_account,expense_account,vat_category,description,sales_description,active
SKU-WW-080,SmartCare Wet Wipes 80pcs,storable,Baby Care / Wet Wipes,SmartCare,8801234567890,3307900000,Pieces,Carton,24.0000,150.0000,95.0000,TRUE,TRUE,lot,TRUE,90,0.3500,0.001200,100.0000,1000.0000,500.0000,35.00,buy,TRUE,VEND-001,45,4100,5100,standard,Premium wet wipes for babies,SmartCare Wet Wipes - 80 pieces pack,TRUE
SKU-WW-160,SmartCare Wet Wipes 160pcs,storable,Baby Care / Wet Wipes,SmartCare,8801234567891,3307900000,Pieces,Carton,12.0000,280.0000,180.0000,TRUE,TRUE,lot,TRUE,90,0.6500,0.002200,50.0000,500.0000,250.0000,35.00,buy,TRUE,VEND-001,45,4100,5100,standard,Premium wet wipes for babies - large pack,SmartCare Wet Wipes - 160 pieces pack,TRUE
SKU-TS-001,SmartCare Tissue Box 150pcs,storable,Tissue Products / Box,SmartCare,8801234567892,4818100000,Pieces,Carton,48.0000,85.0000,55.0000,TRUE,TRUE,lot,FALSE,0,0.2500,0.000800,200.0000,2000.0000,1000.0000,30.00,buy,TRUE,VEND-001,45,4100,5100,standard,Facial tissue box,SmartCare Tissue Box - 150 sheets,TRUE
```

### 6.6 Product Variant Template

For products with variants (size, color, etc.), use additional template:

**TPL-003A_Product_Variants.xlsx**

| # | Field Name | Label | Type | Req | Validation | Odoo Field |
|---|------------|-------|------|-----|------------|------------|
| 1 | parent_sku | Parent SKU | Text | M | Existing product | product_tmpl_id |
| 2 | variant_sku | Variant SKU | Text | M | Unique | default_code |
| 3 | variant_barcode | Variant Barcode | Text | O | Unique | barcode |
| 4 | attribute_1_name | Attribute 1 Name | Text | M | e.g., Size | attribute_id |
| 5 | attribute_1_value | Attribute 1 Value | Text | M | e.g., Large | value_ids |
| 6 | attribute_2_name | Attribute 2 Name | Text | O | e.g., Color | attribute_id |
| 7 | attribute_2_value | Attribute 2 Value | Text | O | e.g., Blue | value_ids |
| 8 | variant_price_extra | Price Extra | Decimal | O | +/- amount | price_extra |
| 9 | variant_cost_extra | Cost Extra | Decimal | O | +/- amount | standard_price |
| 10 | active | Active | Boolean | D | TRUE/FALSE | active |

---

## 7. CHART OF ACCOUNTS TEMPLATE

### 7.1 Template: TPL-004_Chart_of_Accounts.xlsx

**Purpose:** Import Chart of Accounts into Odoo account.account model

**Estimated Records:** 200+

**Data Steward:** Accounts Manager

### 7.2 Field Definitions

| # | Field Name | Label | Type | Req | Unique | Max Length | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|------------|--------------|
| 1 | account_code | Account Code | Text | M | U | 20 | Alphanumeric | code | 1100 |
| 2 | account_name | Account Name | Text | M | - | 100 | Not empty | name | Cash in Hand |
| 3 | account_type | Account Type | Selection | M | - | 50 | Valid type | account_type | asset_cash |
| 4 | parent_code | Parent Account Code | Text | O | - | 20 | Existing code | - | 1000 |
| 5 | reconcile | Reconcilable | Boolean | O | - | 5 | TRUE/FALSE | reconcile | FALSE |
| 6 | deprecated | Deprecated | Boolean | D | - | 5 | TRUE/FALSE | deprecated | FALSE |
| 7 | currency | Currency | Text | O | - | 3 | Valid currency | currency_id | - |
| 8 | allowed_journal_ids | Allowed Journals | Text | O | - | 200 | Journal codes | allowed_journal_ids | CASH,BANK |
| 9 | vat_category | VAT Category | Selection | O | - | 20 | Valid category | x_sd_vat_category | - |
| 10 | ait_category | AIT Category | Selection | O | - | 20 | Valid category | x_sd_ait_category | - |
| 11 | notes | Notes | Text | O | - | 500 | - | note | Account description |
| 12 | active | Active | Boolean | D | - | 5 | TRUE/FALSE | - | TRUE |

### 7.3 Account Types (Odoo 19)

| Value | Display Name | Nature |
|-------|--------------|--------|
| asset_receivable | Receivable | Asset |
| asset_cash | Bank and Cash | Asset |
| asset_current | Current Assets | Asset |
| asset_non_current | Non-current Assets | Asset |
| asset_prepayments | Prepayments | Asset |
| asset_fixed | Fixed Assets | Asset |
| liability_payable | Payable | Liability |
| liability_credit_card | Credit Card | Liability |
| liability_current | Current Liabilities | Liability |
| liability_non_current | Non-current Liabilities | Liability |
| equity | Equity | Equity |
| equity_unaffected | Current Year Earnings | Equity |
| income | Income | Income |
| income_other | Other Income | Income |
| expense | Expenses | Expense |
| expense_depreciation | Depreciation | Expense |
| expense_direct_cost | Cost of Revenue | Expense |
| off_balance | Off-Balance Sheet | - |

### 7.4 Bangladesh Standard COA Structure

| Code Range | Account Category | Example |
|------------|------------------|---------|
| 1000-1999 | Assets | Cash, Bank, AR, Inventory |
| 2000-2999 | Liabilities | AP, Loans, VAT Payable |
| 3000-3999 | Equity | Capital, Retained Earnings |
| 4000-4999 | Income | Sales Revenue, Other Income |
| 5000-5999 | Cost of Goods Sold | Direct Costs, Purchases |
| 6000-6999 | Operating Expenses | Salaries, Rent, Utilities |
| 7000-7999 | Other Expenses | Interest, Depreciation |

### 7.5 Sample Data

```csv
account_code,account_name,account_type,parent_code,reconcile,deprecated,currency,allowed_journal_ids,vat_category,ait_category,notes,active
1000,Assets,asset_current,,,FALSE,,,,,Parent account for all assets,TRUE
1100,Current Assets,asset_current,1000,,FALSE,,,,,Current assets group,TRUE
1101,Cash in Hand,asset_cash,1100,,FALSE,,CASH,,,Petty cash and cash on hand,TRUE
1102,Cash at Bank - DBBL,asset_cash,1100,TRUE,FALSE,,BANK,,,Dutch Bangla Bank Main Account,TRUE
1103,Cash at Bank - BRAC,asset_cash,1100,TRUE,FALSE,,BANK,,,BRAC Bank Account,TRUE
1200,Accounts Receivable,asset_receivable,1100,TRUE,FALSE,,,,,Trade receivables,TRUE
1201,AR - Local Customers,asset_receivable,1200,TRUE,FALSE,BDT,,,,Local customer receivables,TRUE
1202,AR - Export Customers,asset_receivable,1200,TRUE,FALSE,USD,,,,Export customer receivables,TRUE
1300,Inventory,asset_current,1100,,FALSE,,,,,Stock and inventory,TRUE
1301,Inventory - Raw Materials,asset_current,1300,,FALSE,,,,,Raw material stock,TRUE
1302,Inventory - Finished Goods,asset_current,1300,,FALSE,,,,,Finished goods stock,TRUE
1400,Prepaid Expenses,asset_prepayments,1100,,FALSE,,,,,Prepaid expenses,TRUE
1500,Fixed Assets,asset_fixed,1000,,FALSE,,,,,Fixed assets group,TRUE
2000,Liabilities,liability_current,,,FALSE,,,,,Parent account for liabilities,TRUE
2100,Current Liabilities,liability_current,2000,,FALSE,,,,,Current liabilities group,TRUE
2101,Accounts Payable,liability_payable,2100,TRUE,FALSE,,,,,Trade payables,TRUE
2102,AP - Local Vendors,liability_payable,2101,TRUE,FALSE,BDT,,,,Local vendor payables,TRUE
2103,AP - Import Vendors,liability_payable,2101,TRUE,FALSE,USD,,,,Import vendor payables,TRUE
2200,VAT Payable,liability_current,2100,,FALSE,,,output,,VAT Output Tax Payable,TRUE
2201,VAT Receivable,asset_current,1100,,FALSE,,,input,,VAT Input Tax Receivable,TRUE
2300,AIT Payable,liability_current,2100,,FALSE,,,,ait_deducted,Advance Income Tax Payable,TRUE
3000,Equity,equity,,,FALSE,,,,,Equity and capital,TRUE
3100,Share Capital,equity,3000,,FALSE,,,,,Paid-up capital,TRUE
3200,Retained Earnings,equity_unaffected,3000,,FALSE,,,,,Accumulated profits,TRUE
4000,Income,income,,,FALSE,,,,,Revenue accounts,TRUE
4100,Sales Revenue,income,4000,,FALSE,,,,,Product sales,TRUE
4200,Other Income,income_other,4000,,FALSE,,,,,Miscellaneous income,TRUE
5000,Cost of Sales,expense_direct_cost,,,FALSE,,,,,Direct costs,TRUE
5100,Cost of Goods Sold,expense_direct_cost,5000,,FALSE,,,,,COGS,TRUE
5200,Import Duties,expense_direct_cost,5000,,FALSE,,,,,Customs duties,TRUE
5300,Freight Charges,expense_direct_cost,5000,,FALSE,,,,,Shipping costs,TRUE
6000,Operating Expenses,expense,,,FALSE,,,,,Operating costs,TRUE
6100,Salaries and Wages,expense,6000,,FALSE,,,,,Employee compensation,TRUE
6200,Rent Expense,expense,6000,,FALSE,,,,,Office rent,TRUE
6300,Utilities,expense,6000,,FALSE,,,,,Electricity and water,TRUE
```

---

## 8. EMPLOYEE MASTER TEMPLATE

### 8.1 Template: TPL-005_Employee_Master.xlsx

**Purpose:** Import employee records into Odoo hr.employee model

**Estimated Records:** 60+

**Data Steward:** HR Manager

### 8.2 Field Definitions

| # | Field Name | Label | Type | Req | Unique | Max Length | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|------------|--------------|
| 1 | employee_id | Employee ID | Text | M | U | 20 | Alphanumeric | identification_id | EMP-001 |
| 2 | employee_name | Full Name | Text | M | - | 100 | Not empty | name | Md. Abdullah |
| 3 | first_name | First Name | Text | O | - | 50 | - | x_sd_first_name | Md. |
| 4 | last_name | Last Name | Text | O | - | 50 | - | x_sd_last_name | Abdullah |
| 5 | gender | Gender | Selection | M | - | 10 | Valid gender | gender | male |
| 6 | date_of_birth | Date of Birth | Date | M | - | 10 | DD-MM-YYYY | birthday | 15-05-1990 |
| 7 | national_id | National ID (NID) | Text | M | U | 17 | 10/13/17 digits | x_sd_nid | 19901234567890123 |
| 8 | tin_number | TIN Number | Text | C | - | 12 | 12 digits | x_sd_tin | 123456789012 |
| 9 | passport_number | Passport Number | Text | O | - | 20 | Alphanumeric | passport_id | AB1234567 |
| 10 | marital_status | Marital Status | Selection | O | - | 15 | Valid status | marital | married |
| 11 | emergency_contact | Emergency Contact | Text | M | - | 100 | Not empty | emergency_contact | Mrs. Fatima |
| 12 | emergency_phone | Emergency Phone | Text | M | - | 20 | Valid phone | emergency_phone | 01812345678 |
| 13 | street | Street Address | Text | M | - | 128 | Not empty | address_home_id.street | 123 Residential Area |
| 14 | city | City | Text | M | - | 64 | Not empty | address_home_id.city | Dhaka |
| 15 | work_email | Work Email | Text | M | U | 100 | Valid email | work_email | abdullah@smartdist.com |
| 16 | work_phone | Work Phone | Text | O | - | 20 | Valid phone | work_phone | +880-2-12345678 |
| 17 | mobile_phone | Mobile Phone | Text | M | - | 20 | 01XXXXXXXXX | mobile_phone | 01712345678 |
| 18 | department | Department | Text | M | - | 50 | Existing dept | department_id | Sales |
| 19 | job_position | Job Position | Text | M | - | 50 | Existing job | job_id | Sales Executive |
| 20 | manager | Manager | Text | O | - | 50 | Existing employee | parent_id | EMP-010 |
| 21 | hire_date | Hire Date | Date | M | - | 10 | DD-MM-YYYY | x_sd_hire_date | 01-01-2024 |
| 22 | employment_type | Employment Type | Selection | M | - | 20 | Valid type | x_sd_employment_type | permanent |
| 23 | bank_name | Bank Name | Text | M | - | 100 | Not empty | bank_account_id.bank_id | Dutch Bangla Bank |
| 24 | bank_account_number | Bank Account No | Text | M | - | 30 | Alphanumeric | bank_account_id.acc_number | 1234567890123 |
| 25 | bank_branch | Bank Branch | Text | O | - | 100 | - | x_sd_bank_branch | Gulshan Branch |
| 26 | basic_salary | Basic Salary (BDT) | Decimal | M | - | 16,2 | > 0 | x_sd_basic_salary | 25000.00 |
| 27 | pf_applicable | PF Applicable | Boolean | M | - | 5 | TRUE/FALSE | x_sd_pf_applicable | TRUE |
| 28 | pf_contribution_rate | PF Rate (%) | Decimal | C | - | 5,2 | 0-100 | x_sd_pf_rate | 8.00 |
| 29 | tax_slab | Tax Slab | Selection | O | - | 20 | Valid slab | x_sd_tax_slab | slab_2 |
| 30 | notes | Notes | Text | O | - | 500 | - | notes | Additional info |
| 31 | active | Active | Boolean | D | - | 5 | TRUE/FALSE | active | TRUE |

### 8.3 Selection Values

**gender:**
| Value | Display Name |
|-------|--------------|
| male | Male |
| female | Female |
| other | Other |

**marital_status:**
| Value | Display Name |
|-------|--------------|
| single | Single |
| married | Married |
| widowed | Widowed |
| divorced | Divorced |

**employment_type:**
| Value | Display Name |
|-------|--------------|
| permanent | Permanent |
| contractual | Contractual |
| probation | Probation |
| intern | Intern |

### 8.4 Sample Data

```csv
employee_id,employee_name,first_name,last_name,gender,date_of_birth,national_id,tin_number,passport_number,marital_status,emergency_contact,emergency_phone,street,city,work_email,work_phone,mobile_phone,department,job_position,manager,hire_date,employment_type,bank_name,bank_account_number,bank_branch,basic_salary,pf_applicable,pf_contribution_rate,tax_slab,notes,active
EMP-001,Md. Abdullah,Md.,Abdullah,male,15-05-1990,19901234567890123,123456789012,,married,Mrs. Fatima,01812345678,123 Residential Area,Dhaka,abdullah@smartdist.com,+880-2-12345678,01712345678,Sales,Sales Executive,EMP-010,01-01-2024,permanent,Dutch Bangla Bank,1234567890123,Gulshan Branch,25000.00,TRUE,8.00,slab_2,,TRUE
EMP-002,Fatima Begum,Fatima,Begum,female,20-08-1992,19921234567890124,234567890123,,single,Mr. Karim,01912345678,456 Green Road,Dhaka,fatima@smartdist.com,,01812345679,Finance,Accounts Officer,EMP-015,15-06-2023,permanent,BRAC Bank,2345678901234,Mirpur Branch,22000.00,TRUE,8.00,slab_1,,TRUE
```

---

## 9. WAREHOUSE AND LOCATION TEMPLATE

### 9.1 Template: TPL-006_Warehouse_Location.xlsx

**Purpose:** Import warehouses and locations into Odoo stock.warehouse and stock.location models

**Estimated Records:** 3 warehouses + 15 locations

**Data Steward:** Warehouse Manager

### 9.2 Warehouse Fields

| # | Field Name | Label | Type | Req | Unique | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|--------------|
| 1 | warehouse_code | Warehouse Code | Text | M | U | 5 chars | code | WH01 |
| 2 | warehouse_name | Warehouse Name | Text | M | U | Not empty | name | Main Warehouse |
| 3 | street | Street Address | Text | M | - | Not empty | partner_id.street | 123 Industrial Area |
| 4 | city | City | Text | M | - | Not empty | partner_id.city | Dhaka |
| 5 | country | Country | Text | M | - | Valid country | partner_id.country_id | Bangladesh |
| 6 | reception_steps | Reception Steps | Selection | M | - | Valid option | reception_steps | one_step |
| 7 | delivery_steps | Delivery Steps | Selection | M | - | Valid option | delivery_steps | ship_only |
| 8 | manager | Warehouse Manager | Text | O | - | Existing user | x_sd_manager | admin |
| 9 | active | Active | Boolean | D | - | TRUE/FALSE | active | TRUE |

### 9.3 Location Fields

| # | Field Name | Label | Type | Req | Unique | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|--------------|
| 1 | location_code | Location Code | Text | M | U | Alphanumeric | barcode | WH01-A01-01 |
| 2 | location_name | Location Name | Text | M | - | Not empty | name | Shelf A01-01 |
| 3 | parent_location | Parent Location | Text | M | - | Existing location | location_id | WH01/Stock |
| 4 | location_type | Location Type | Selection | M | - | Valid type | usage | internal |
| 5 | warehouse | Warehouse | Text | M | - | Existing warehouse | warehouse_id | WH01 |
| 6 | removal_strategy | Removal Strategy | Selection | O | - | Valid strategy | removal_strategy_id | fefo |
| 7 | storage_category | Storage Category | Text | O | - | - | x_sd_storage_category | Ambient |
| 8 | active | Active | Boolean | D | - | TRUE/FALSE | active | TRUE |

### 9.4 Selection Values

**reception_steps:**
| Value | Display Name |
|-------|--------------|
| one_step | Receive goods directly |
| two_steps | Receive then Quality Control |
| three_steps | Receive, QC, then Stock |

**delivery_steps:**
| Value | Display Name |
|-------|--------------|
| ship_only | Deliver directly |
| pick_ship | Pick then Ship |
| pick_pack_ship | Pick, Pack, then Ship |

**location_type (usage):**
| Value | Display Name |
|-------|--------------|
| internal | Internal Location |
| customer | Customer Location |
| supplier | Supplier Location |
| inventory | Inventory Loss |
| production | Production |
| transit | Transit Location |

**removal_strategy:**
| Value | Display Name |
|-------|--------------|
| fifo | FIFO (First In First Out) |
| lifo | LIFO (Last In First Out) |
| fefo | FEFO (First Expired First Out) |

### 9.5 Sample Data - Warehouses

```csv
warehouse_code,warehouse_name,street,city,country,reception_steps,delivery_steps,manager,active
WH01,Main Warehouse Dhaka,123 Industrial Area,Dhaka,Bangladesh,two_steps,pick_ship,admin,TRUE
WH02,Chittagong Warehouse,456 Port Road,Chittagong,Bangladesh,one_step,ship_only,admin,TRUE
WH03,Factory Warehouse,789 Factory Zone,Gazipur,Bangladesh,three_steps,pick_pack_ship,admin,TRUE
```

### 9.6 Sample Data - Locations

```csv
location_code,location_name,parent_location,location_type,warehouse,removal_strategy,storage_category,active
WH01-RECV,Receiving Area,WH01/Stock,internal,WH01,fifo,Ambient,TRUE
WH01-QC,Quality Control,WH01/Stock,internal,WH01,fifo,Ambient,TRUE
WH01-A01,Shelf A Row 1,WH01/Stock,internal,WH01,fefo,Ambient,TRUE
WH01-A01-01,Shelf A01-01,WH01-A01,internal,WH01,fefo,Ambient,TRUE
WH01-A01-02,Shelf A01-02,WH01-A01,internal,WH01,fefo,Ambient,TRUE
WH01-B01,Shelf B Row 1,WH01/Stock,internal,WH01,fefo,Cold Storage,TRUE
WH01-SHIP,Shipping Area,WH01/Stock,internal,WH01,fifo,Ambient,TRUE
WH01-PACK,Packing Area,WH01/Stock,internal,WH01,fifo,Ambient,TRUE
WH02-MAIN,Main Stock Area,WH02/Stock,internal,WH02,fefo,Ambient,TRUE
WH03-RAW,Raw Materials,WH03/Stock,internal,WH03,fefo,Ambient,TRUE
WH03-FG,Finished Goods,WH03/Stock,internal,WH03,fefo,Ambient,TRUE
```

---

## 10. OPENING STOCK TEMPLATE

### 10.1 Template: TPL-007_Opening_Stock.xlsx

**Purpose:** Import opening inventory quantities into Odoo stock.quant model

**Estimated Records:** 135+ lines

**Data Steward:** Warehouse Manager

### 10.2 Field Definitions

| # | Field Name | Label | Type | Req | Unique | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|--------|------------|------------|--------------|
| 1 | product_code | Product Code (SKU) | Text | M | - | Existing product | product_id | SKU-WW-080 |
| 2 | location_code | Location Code | Text | M | - | Existing location | location_id | WH01-A01-01 |
| 3 | lot_number | Lot/Batch Number | Text | C | U | Required if tracked | lot_id | LOT-2026-001 |
| 4 | expiry_date | Expiry Date | Date | C | - | DD-MM-YYYY | lot_id.expiration_date | 15-12-2026 |
| 5 | quantity | Quantity | Decimal | M | - | > 0 | quantity | 500.0000 |
| 6 | unit_cost | Unit Cost (BDT) | Decimal | M | - | >= 0 | x_sd_unit_cost | 95.0000 |
| 7 | total_value | Total Value (BDT) | Decimal | O | - | Calculated | - | 47500.0000 |
| 8 | owner | Owner | Text | O | - | Existing partner | owner_id | - |
| 9 | package | Package | Text | O | - | Existing package | package_id | - |
| 10 | notes | Notes | Text | O | - | - | x_sd_notes | Opening stock |

### 10.3 Conditional Rules

| Field | Condition | Rule |
|-------|-----------|------|
| lot_number | Product tracking = lot/serial | Required |
| expiry_date | Product has expiry tracking | Required |

### 10.4 Sample Data

```csv
product_code,location_code,lot_number,expiry_date,quantity,unit_cost,total_value,owner,package,notes
SKU-WW-080,WH01-A01-01,LOT-2026-001,15-12-2026,500.0000,95.0000,47500.0000,,,Opening stock Q1 2026
SKU-WW-080,WH01-A01-01,LOT-2026-002,30-01-2027,300.0000,95.0000,28500.0000,,,Opening stock Q1 2026
SKU-WW-160,WH01-A01-02,LOT-2026-003,28-02-2027,200.0000,180.0000,36000.0000,,,Opening stock Q1 2026
SKU-TS-001,WH01-B01,LOT-2026-004,,1000.0000,55.0000,55000.0000,,,Opening stock - no expiry
SKU-WW-080,WH02-MAIN,LOT-2026-005,15-03-2027,150.0000,95.0000,14250.0000,,,Chittagong warehouse stock
```

---

## 11. OPENING BALANCE TEMPLATES

### 11.1 Customer Balance Template (TPL-008_Customer_Balances.xlsx)

**Purpose:** Import customer opening AR balances

| # | Field Name | Label | Type | Req | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|------------|------------|--------------|
| 1 | customer_code | Customer Code | Text | M | Existing customer | partner_id | CUST-001 |
| 2 | invoice_number | Invoice Number | Text | M | Unique | ref | INV-2026-001 |
| 3 | invoice_date | Invoice Date | Date | M | DD-MM-YYYY | invoice_date | 15-01-2026 |
| 4 | due_date | Due Date | Date | M | DD-MM-YYYY | invoice_date_due | 15-02-2026 |
| 5 | currency | Currency | Text | D | Valid currency | currency_id | BDT |
| 6 | outstanding_amount | Outstanding Amount | Decimal | M | > 0 | amount_residual | 50000.00 |
| 7 | original_amount | Original Amount | Decimal | O | > 0 | amount_total | 75000.00 |
| 8 | aging_bucket | Aging Bucket | Selection | O | Valid bucket | - | 31-60 |
| 9 | notes | Notes | Text | O | - | narration | Opening balance |

**Sample Data:**
```csv
customer_code,invoice_number,invoice_date,due_date,currency,outstanding_amount,original_amount,aging_bucket,notes
CUST-001,INV-2026-001,15-01-2026,15-02-2026,BDT,50000.00,75000.00,current,Opening balance
CUST-001,INV-2025-150,01-12-2025,31-12-2025,BDT,25000.00,25000.00,31-60,Overdue balance
CUST-002,INV-2026-002,10-01-2026,25-01-2026,BDT,35000.00,35000.00,current,Opening balance
```

### 11.2 Vendor Balance Template (TPL-009_Vendor_Balances.xlsx)

**Purpose:** Import vendor opening AP balances

| # | Field Name | Label | Type | Req | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|------------|------------|--------------|
| 1 | vendor_code | Vendor Code | Text | M | Existing vendor | partner_id | VEND-001 |
| 2 | bill_number | Bill Number | Text | M | Unique | ref | BILL-2026-001 |
| 3 | bill_date | Bill Date | Date | M | DD-MM-YYYY | invoice_date | 10-01-2026 |
| 4 | due_date | Due Date | Date | M | DD-MM-YYYY | invoice_date_due | 10-02-2026 |
| 5 | currency | Currency | Text | M | Valid currency | currency_id | USD |
| 6 | outstanding_amount | Outstanding Amount | Decimal | M | > 0 | amount_residual | 5000.00 |
| 7 | original_amount | Original Amount | Decimal | O | > 0 | amount_total | 10000.00 |
| 8 | exchange_rate | Exchange Rate | Decimal | C | > 0 | - | 110.50 |
| 9 | lc_reference | LC Reference | Text | O | - | x_sd_lc_ref | LC-2026-001 |
| 10 | notes | Notes | Text | O | - | narration | Opening balance |

**Sample Data:**
```csv
vendor_code,bill_number,bill_date,due_date,currency,outstanding_amount,original_amount,exchange_rate,lc_reference,notes
VEND-001,BILL-2026-001,10-01-2026,10-02-2026,USD,5000.00,10000.00,110.50,LC-2026-001,Opening balance
VEND-002,BILL-2026-002,15-01-2026,30-01-2026,BDT,150000.00,150000.00,,Local vendor,Opening balance
```

### 11.3 Bank Balance Template (TPL-010_Bank_Balances.xlsx)

**Purpose:** Import bank opening balances

| # | Field Name | Label | Type | Req | Validation | Odoo Field | Sample Value |
|---|------------|-------|------|-----|------------|------------|--------------|
| 1 | bank_account_code | Bank Account Code | Text | M | Existing account | journal_id | BANK-DBBL |
| 2 | bank_name | Bank Name | Text | M | Not empty | - | Dutch Bangla Bank |
| 3 | account_number | Account Number | Text | M | Not empty | bank_acc_number | 1234567890 |
| 4 | currency | Currency | Text | M | Valid currency | currency_id | BDT |
| 5 | opening_balance | Opening Balance | Decimal | M | - | - | 2500000.00 |
| 6 | balance_date | Balance Date | Date | M | DD-MM-YYYY | date | 01-01-2026 |
| 7 | statement_number | Statement Number | Text | O | - | - | STMT-2026-01 |
| 8 | notes | Notes | Text | O | - | narration | Opening balance |

**Sample Data:**
```csv
bank_account_code,bank_name,account_number,currency,opening_balance,balance_date,statement_number,notes
BANK-DBBL,Dutch Bangla Bank,1234567890,BDT,2500000.00,01-01-2026,STMT-2026-01,Opening balance
BANK-BRAC,BRAC Bank,2345678901,BDT,1500000.00,01-01-2026,STMT-2026-01,Opening balance
BANK-USD,Citibank N.A.,3456789012,USD,50000.00,01-01-2026,STMT-2026-01,USD account opening
```

---

## 12. DATA DICTIONARY REFERENCE

### 12.1 Bangladesh-Specific Fields

| Field | Format | Validation | Example |
|-------|--------|------------|---------|
| TIN Number | 12 digits | ^[0-9]{12}$ | 123456789012 |
| BIN Number | 13 or 17 digits | ^[0-9]{13}(\|[0-9]{17})$ | 1234567890123 |
| NID Number | 10, 13, or 17 digits | ^[0-9]{10}(\|[0-9]{13}\|[0-9]{17})$ | 19901234567890123 |
| HS Code | 8-10 digits | ^[0-9]{8,10}$ | 3307900000 |
| VAT Registration | Alphanumeric | ^VAT-[A-Z0-9]{6,10}$ | VAT-123456 |
| Phone (BD) | +880-X-XXXXXXXX | ^\+880-[0-9]{1,2}-[0-9]{7,8}$ | +880-2-12345678 |
| Mobile (BD) | 01XXXXXXXXX | ^01[3-9][0-9]{8}$ | 01712345678 |

### 12.2 Currency Codes

| Code | Currency | Symbol |
|------|----------|--------|
| BDT | Bangladeshi Taka | ৳ |
| USD | US Dollar | $ |
| EUR | Euro | € |
| GBP | British Pound | £ |
| CNY | Chinese Yuan | ¥ |
| INR | Indian Rupee | ₹ |

### 12.3 Date Formats

| Format | Example | Usage |
|--------|---------|-------|
| DD-MM-YYYY | 15-01-2026 | Standard for templates |
| YYYY-MM-DD | 2026-01-15 | ISO format (API) |
| DD/MM/YYYY | 15/01/2026 | Alternative |

---

## 13. VALIDATION RULES SUMMARY

### 13.1 Field-Level Validation

| Rule Type | Description | Example |
|-----------|-------------|---------|
| Required | Field must not be empty | customer_name |
| Unique | Value must be unique | customer_code |
| Format | Must match pattern | email, phone |
| Range | Value within limits | credit_limit >= 0 |
| Reference | Must exist in system | payment_terms |
| Selection | Must be valid option | customer_type |
| Conditional | Required based on condition | TIN if is_company |

### 13.2 Record-Level Validation

| Rule | Description | Action |
|------|-------------|--------|
| Duplicate Check | No duplicate records | Reject duplicate |
| Referential Integrity | Foreign keys exist | Reject invalid |
| Business Rules | Logical consistency | Flag for review |
| Completeness | All required fields | Reject incomplete |

### 13.3 Cross-Template Validation

| Rule | Templates | Description |
|------|-----------|-------------|
| Product exists | Opening Stock | Product must be in Product Master |
| Customer exists | Customer Balances | Customer must be in Customer Master |
| Vendor exists | Vendor Balances | Vendor must be in Vendor Master |
| Location exists | Opening Stock | Location must be in Warehouse template |
| Account exists | All financial | Account must be in COA |

---

## 14. TEMPLATE USAGE GUIDELINES

### 14.1 Data Preparation Steps

```
Step 1: Download template from shared location
Step 2: Read field definitions and validation rules
Step 3: Extract data from source system
Step 4: Map source fields to template fields
Step 5: Apply data transformations
Step 6: Validate data using built-in Excel validation
Step 7: Fix errors and re-validate
Step 8: Submit to Migration Lead for review
Step 9: Receive approval or correction list
Step 10: Final submission for import
```

### 14.2 Data Entry Best Practices

| Practice | Description |
|----------|-------------|
| Use Copy-Paste | From source system to template |
| Validate Early | Run validation after each section |
| Document Exceptions | Note any data quality issues |
| Maintain Versions | Keep version history |
| Backup Originals | Never modify source files |

### 14.3 Common Errors to Avoid

| Error | Prevention |
|-------|------------|
| Leading/trailing spaces | Use TRIM function |
| Inconsistent case | Standardize capitalization |
| Invalid characters | Remove special characters |
| Wrong date format | Use DATE function |
| Missing mandatory fields | Use conditional formatting |
| Duplicate entries | Use COUNTIF validation |

---

## 15. ERROR HANDLING PROCEDURES

### 15.1 Error Categories

| Category | Severity | Action |
|----------|----------|--------|
| Critical | High | Cannot proceed, must fix |
| Warning | Medium | Review and confirm |
| Info | Low | Note for audit |

### 15.2 Error Resolution Process

```
Step 1: Identify error from validation report
Step 2: Locate affected record in template
Step 3: Determine root cause
Step 4: Apply correction
Step 5: Re-validate affected record
Step 6: Document correction in change log
Step 7: Submit for re-review if critical
```

### 15.3 Escalation Matrix

| Issue Type | First Contact | Escalation | Final Authority |
|------------|---------------|------------|-----------------|
| Data Quality | Data Steward | Migration Lead | Business Owner |
| Technical | Migration Lead | Technical Lead | Project Manager |
| Business Rule | Data Steward | Business Owner | Steering Committee |

---

## 16. SIGN-OFF REQUIREMENTS

### 16.1 Data Steward Sign-off

Each template requires sign-off from the designated Data Steward:

| Template | Data Steward | Sign-off Required |
|----------|--------------|-------------------|
| Customer Master | Sales Manager | Data completeness and accuracy |
| Vendor Master | Purchase Manager | Data completeness and accuracy |
| Product Master | Warehouse Manager | Data completeness and accuracy |
| Chart of Accounts | Accounts Manager | Account structure accuracy |
| Employee Master | HR Manager | Employee data accuracy |
| Opening Stock | Warehouse Manager | Stock quantities verified |
| Customer Balances | Accounts Manager | AR aging reconciled |
| Vendor Balances | Accounts Manager | AP aging reconciled |
| Bank Balances | Accounts Manager | Bank statements matched |

### 16.2 Sign-off Form

```
MASTER DATA IMPORT SIGN-OFF FORM

Template: ____________________
Data Steward: ____________________
Date: ____________________

Record Count: ____________________
Validation Pass Rate: ____%

I hereby confirm that:
[ ] All data has been extracted from authorized sources
[ ] Data has been validated against business rules
[ ] Errors have been corrected or documented
[ ] Data is complete and accurate to the best of my knowledge
[ ] This data is approved for import into production

Signature: ____________________
Date: ____________________
```

---

## 17. APPENDICES

### 17.1 Appendix A: Template Download Links

All templates are available in the shared project folder:

```
\\server\Smart_Distribution_ERP\Migration\Templates\
├── TPL-001_Customer_Master.xlsx
├── TPL-002_Vendor_Master.xlsx
├── TPL-003_Product_Master.xlsx
├── TPL-003A_Product_Variants.xlsx
├── TPL-004_Chart_of_Accounts.xlsx
├── TPL-005_Employee_Master.xlsx
├── TPL-006_Warehouse_Location.xlsx
├── TPL-007_Opening_Stock.xlsx
├── TPL-008_Customer_Balances.xlsx
├── TPL-009_Vendor_Balances.xlsx
├── TPL-010_Bank_Balances.xlsx
└── TPL-000_Template_Instructions.xlsx
```

### 17.2 Appendix B: Odoo Field Reference

Complete Odoo field mappings are documented in:
- DB-002 Data Dictionary
- Odoo 19 Developer Documentation

### 17.3 Appendix C: Data Quality Report Template

```
DATA QUALITY ASSESSMENT REPORT

Template: ____________________
Assessment Date: ____________________
Assessor: ____________________

SUMMARY:
- Total Records: ____
- Valid Records: ____
- Error Records: ____
- Pass Rate: ____%

ERROR BREAKDOWN:
| Error Type | Count | % | Sample |
|------------|-------|---|--------|
| Missing Required | | | |
| Invalid Format | | | |
| Duplicate | | | |
| Invalid Reference | | | |

RECOMMENDATIONS:
1. ____________________
2. ____________________
3. ____________________

SIGN-OFF:
Prepared by: ____________________
Reviewed by: ____________________
Date: ____________________
```

### 17.4 Appendix D: Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Migration Lead | Initial release |

---

**END OF DOCUMENT**

---

**Document Approval**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Migration Lead | | | |
| Technical Lead | | | |
| Project Manager | | | |
| Client Representative | | | |
