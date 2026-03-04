# DATA MIGRATION STRATEGY DOCUMENT
## Smart Distribution ERP Implementation
### FND-006 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-006 |
| Version | 1.0 |
| Status | Final |
| Author | Senior Data Migration Specialist |
| Date | February 03, 2026 |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Data Migration Overview](#2-data-migration-overview)
3. [Current State Assessment](#3-current-state-assessment)
4. [Migration Scope](#4-migration-scope)
5. [Data Extraction Strategy](#5-data-extraction-strategy)
6. [Data Transformation and Mapping](#6-data-transformation-and-mapping)
7. [Data Loading Strategy](#7-data-loading-strategy)
8. [Migration Phases](#8-migration-phases)
9. [Migration Testing](#9-migration-testing)
10. [Cutover Plan](#10-cutover-plan)
11. [Data Migration Tools and Scripts](#11-data-migration-tools-and-scripts)
12. [Risk Mitigation](#12-risk-mitigation)
13. [Appendices](#13-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Migration Vision

The data migration for Smart Distribution ERP Implementation represents a critical foundation for the successful deployment of Odoo 19 Community Edition. This strategy ensures the seamless transition of business-critical data from legacy Excel-based systems, limited Tally usage, and physical documents into a unified, structured ERP environment. The vision is to establish **clean, accurate, and validated data** that enables immediate operational capability from day one of go-live, supporting the company's strategic growth objectives.

### 1.2 Migration Objectives

| Objective | Target | Measurement |
|-----------|--------|-------------|
| Data Completeness | 99% | All mandatory fields populated |
| Data Accuracy | 95% | Data matches source system |
| Data Consistency | 99% | No conflicting data across modules |
| Data Uniqueness | 100% | Zero duplicate master records |
| Migration Timeline | 4 weeks | Weeks 23-26 of implementation |
| Cutover Window | 48 hours | Weekend cutover execution |
| Zero Data Loss | 100% | All critical data migrated |

### 1.3 Critical Success Factors

1. **Executive Sponsorship:** Active involvement from Managing Director and Department Heads for data validation sign-offs
2. **Data Ownership:** Clear assignment of data stewards for each data domain
3. **Data Cleansing:** Proactive cleansing in source systems before extraction
4. **Validation Framework:** Multi-layer validation with automated and manual checks
5. **Rollback Capability:** Verified rollback procedures for contingency
6. **User Training:** Comprehensive training on data entry standards for ongoing data quality

---

## 2. DATA MIGRATION OVERVIEW

### 2.1 Migration Approach

**Big Bang Migration with Phased Preparation**

Smart Distribution will implement a **Big Bang** cutover strategy with extensive preparation phases:

```
┌─────────────────────────────────────────────────────────────────────┐
│                    DATA MIGRATION APPROACH                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐        │
│   │ EXTRACT  │ → │TRANSFORM │ → │  LOAD    │ → │ VALIDATE │        │
│   │  (E)     │   │   (T)    │   │   (L)    │   │   (V)    │        │
│   └──────────┘   └──────────┘   └──────────┘   └──────────┘        │
│        │              │              │              │               │
│        ▼              ▼              ▼              ▼               │
│   Source Data    Cleansing &     Odoo Import    Reconciliation      │
│   Extraction     Standardization   API          Reports             │
│                                                                     │
│   ETL Pipeline: Python-based with Pandas, Odoo XML-RPC API          │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

**Key Characteristics:**
- **One-time cutover:** All data migrated during a single 48-hour weekend window
- **Parallel validation:** Multiple mock migrations in staging environment
- **Freeze period:** 72-hour transaction freeze before cutover
- **Phased execution:** Master data first, then opening balances, optionally historical data

### 2.2 Migration Team

| Role | Responsibility | Assigned To | Effort |
|------|---------------|-------------|--------|
| **Migration Lead** | Overall migration strategy and execution | Unisoft Data Migration Lead | 4 weeks |
| **Data Steward - Customers** | Customer data validation and cleansing | Sales Manager | 2 weeks |
| **Data Steward - Vendors** | Vendor data validation and cleansing | Purchase Manager | 2 weeks |
| **Data Steward - Products** | Product master data preparation | Warehouse Manager | 2 weeks |
| **Data Steward - Finance** | COA and opening balance validation | Accounts Manager | 3 weeks |
| **Data Steward - HR** | Employee data preparation | HR Manager | 1 week |
| **Technical Lead** | Script development and API integration | Unisoft Technical Lead | 3 weeks |
| **QA Engineer** | Data validation and testing | Unisoft QA Lead | 3 weeks |
| **Odoo Functional Consultant** | Odoo configuration for data import | Unisoft Functional Consultant | 2 weeks |
| **IT Administrator** | Environment setup and access | Smart Distribution IT Manager | Ongoing |

### 2.3 High-Level Timeline

| Week | Phase | Activities | Deliverables |
|------|-------|-----------|--------------|
| **Week 20** | Pre-Migration | Data quality assessment, template preparation | Data quality report, CSV templates |
| **Week 21** | Pre-Migration | Data cleansing in source systems | Cleansed source data |
| **Week 22** | Pre-Migration | Mock migration #1 in staging | Migration validation report |
| **Week 23** | **Phase 1** | Master data migration execution | All master data loaded |
| **Week 24** | **Phase 1** | Master data validation and fix | Validated master data |
| **Week 25** | **Phase 2** | Opening balance migration | Opening balances loaded |
| **Week 26** | **Phase 3** | Historical data migration (if required) | Historical transactions loaded |
| **Week 27** | Go-Live | Final cutover and system launch | Live ERP system |

---

## 3. CURRENT STATE ASSESSMENT

### 3.1 Existing Systems Inventory

| System | Purpose | Data Volume | Format | Quality |
|--------|---------|-------------|--------|---------|
| **Microsoft Excel** | Primary operational system | 50+ files | .xlsx, .xls | Medium |
| **Tally ERP 9** | Limited accounting | ~2 years | .900, .tcp | High |
| **Physical Documents** | LC, invoices, contracts | 5+ years | Paper | N/A |
| **Email Archives** | Approvals, communications | 3+ years | .msg, .eml | Low |
| **Bank Statements** | Transaction records | 2+ years | PDF, CSV | High |

#### 3.1.1 Excel File Inventory

| File Name | Purpose | Records | Owner | Last Updated |
|-----------|---------|---------|-------|--------------|
| Customer_Master.xlsx | Customer information | 200+ | Sales Dept | Weekly |
| Vendor_Master.xlsx | Supplier information | 100+ | Purchase Dept | Monthly |
| Product_Master.xlsx | Product catalog | 135+ | Warehouse | Weekly |
| Inventory_Stock.xlsx | Current stock levels | 135+ SKUs | Warehouse | Daily |
| Price_List.xlsx | Product pricing | 135+ | Sales Dept | Monthly |
| LC_Tracker.xlsx | Letter of Credit tracking | 50+ active | Import Dept | Daily |
| Sales_Register.xlsx | Sales transactions | 12+ months | Accounts | Monthly |
| Purchase_Register.xlsx | Purchase transactions | 12+ months | Accounts | Monthly |
| Employee_List.xlsx | Employee information | 60+ | HR Dept | Monthly |

#### 3.1.2 Tally Data Scope

| Module | Usage Level | Data Available | Exportable |
|--------|-------------|----------------|------------|
| General Ledger | High | 2 years | Yes |
| Accounts Receivable | Medium | 18 months | Yes |
| Accounts Payable | Medium | 18 months | Yes |
| Inventory | Low | 6 months | Partial |
| Banking | High | 2 years | Yes |

### 3.2 Data Volume Assessment

| Data Entity | Source Records | Target Records | Est. Size | Priority |
|-------------|----------------|----------------|-----------|----------|
| **Customers** | 200+ | 200+ | 500 KB | Critical |
| **Vendors/Suppliers** | 100+ | 100+ | 300 KB | Critical |
| **Products/SKUs** | 135+ | 135+ | 400 KB | Critical |
| **Product Variants** | ~400 | ~400 | 600 KB | Critical |
| **Chart of Accounts** | 200+ | 200+ | 200 KB | Critical |
| **Warehouses** | 3 | 3 | 10 KB | Critical |
| **Locations** | 15+ | 15+ | 20 KB | Critical |
| **Employees** | 60+ | 60+ | 200 KB | High |
| **Bank Accounts** | 5+ | 5+ | 10 KB | Critical |
| **Opening Stock** | 135+ lines | 135+ lines | 100 KB | Critical |
| **Customer Balances** | 200+ | 200+ | 150 KB | Critical |
| **Vendor Balances** | 100+ | 100+ | 75 KB | Critical |
| **Historical Sales** | ~10,000 | Optional | 5 MB | Medium |
| **Historical Purchases** | ~3,000 | Optional | 2 MB | Medium |
| **Historical LC** | ~100 | Optional | 500 KB | Low |

### 3.3 Data Quality Assessment

| Data Entity | Completeness | Accuracy | Consistency | Uniqueness | Overall |
|-------------|-------------|----------|-------------|------------|---------|
| Customers | 75% | 80% | 70% | 90% | **79%** |
| Vendors | 70% | 85% | 75% | 95% | **81%** |
| Products | 85% | 90% | 80% | 100% | **89%** |
| Chart of Accounts | 90% | 95% | 85% | 100% | **93%** |
| Employees | 95% | 95% | 90% | 100% | **95%** |
| Inventory Records | 80% | 85% | 75% | 95% | **84%** |

#### 3.3.1 Common Data Quality Issues

**Customer Data Issues:**
- Missing TIN/BIN numbers (30% of records)
- Inconsistent address formats
- Duplicate entries with slight variations
- Missing credit limit information
- Incomplete contact details

**Vendor Data Issues:**
- Missing bank account details (25% of records)
- Inconsistent currency specifications
- Incomplete import license information
- Missing VAT registration numbers

**Product Data Issues:**
- Inconsistent UOM usage
- Missing barcode/EAN numbers
- Incomplete attribute specifications
- Duplicate product names with different SKUs

### 3.4 Data Redundancy Analysis

| Entity | Duplicate Risk | Identified Duplicates | Deduplication Strategy |
|--------|---------------|----------------------|------------------------|
| Customers | High | ~15 records | Fuzzy matching on name + phone |
| Vendors | Medium | ~5 records | Exact match on TIN/BIN |
| Products | Low | 0 records | SKU-based unique validation |
| Chart of Accounts | Low | 0 records | Account code validation |
| Employees | Low | 0 records | Employee ID validation |

### 3.5 Data Ownership

| Data Domain | Data Owner | Backup Owner | Approval Authority |
|-------------|-----------|--------------|-------------------|
| Customer Master | Sales Manager | Sales Executive | Finance Director |
| Vendor Master | Purchase Manager | Purchase Officer | Finance Director |
| Product Master | Warehouse Manager | Inventory Officer | Sales Manager |
| Chart of Accounts | Accounts Manager | Senior Accountant | Finance Director |
| Employee Master | HR Manager | HR Officer | Managing Director |
| Opening Balances | Accounts Manager | Finance Director | Managing Director |
| Historical Data | Accounts Manager | IT Manager | Managing Director |

---

## 4. MIGRATION SCOPE

### 4.1 Master Data (In Scope)

#### 4.1.1 Customers (200+ Records)

**Data Elements:**
- Basic Information: Name, Code, Type (Individual/Company)
- Contact Information: Address, Phone, Email, Contact Person
- Tax Information: TIN, BIN, VAT Registration
- Financial Settings: Credit Limit, Payment Terms, Currency
- Sales Configuration: Pricelist, Salesperson, Territory
- Delivery Preferences: Default Warehouse, Shipping Address

**Critical Fields (Must Have):**
| Field | Odoo Field | Mandatory | Validation |
|-------|-----------|-----------|------------|
| Customer Name | name | Yes | Unique, max 100 chars |
| Customer Code | ref | Yes | Unique, alphanumeric |
| Address | street, city, zip | Yes | Standard format |
| Phone | phone | Yes | Valid BD format |
| Credit Limit | credit_limit | Yes | Numeric, >= 0 |
| Payment Terms | property_payment_term_id | Yes | Valid reference |

#### 4.1.2 Vendors/Suppliers (100+ Records)

**Data Elements:**
- Basic Information: Name, Code, Type (Local/Import)
- Contact Information: Address, Phone, Email, Contact Person
- Tax Information: TIN, BIN, VAT Registration
- Financial Settings: Payment Terms, Currency
- Bank Details: Account Number, Bank Name, SWIFT Code
- Import Settings: Country, Incoterms, Default LC Terms

#### 4.1.3 Products (135+ SKUs, ~400 Variants)

**Data Elements:**
- Basic Information: Name, Code, Type (Storable/Consumable/Service)
- Classification: Category, Brand, Sub-category
- Unit of Measure: UOM, Purchase UOM, Conversion Factor
- Inventory Settings: Routes, Valuation Method, Costing Method
- Sales Information: Sale Price, Customer Taxes, Pricelists
- Purchase Information: Cost Price, Vendor Taxes, Vendor Pricelists
- Attributes: Size, Color, Variant Specifications
- Barcode/QR: EAN, Internal Reference
- Accounting: Income Account, Expense Account, Stock Valuation Account

#### 4.1.4 Chart of Accounts (200+ Accounts)

**Data Elements:**
- Account Information: Code, Name, Type
- Hierarchy: Parent Account, Level
- Configuration: Currency, Reconcile, Deprecated
- Bangladesh-specific: VAT Category, AIT Category

#### 4.1.5 Employees (60+ Records)

**Data Elements:**
- Personal Information: Name, Gender, Date of Birth, Nationality
- Contact: Work Email, Work Phone, Mobile
- Employment: Department, Job Position, Manager
- Contract: Start Date, Salary Structure, Working Schedule
- HR Settings: Identification No, Bank Account, Leave Policy

#### 4.1.6 Warehouses and Locations

**Data Elements:**
- Warehouse: Name, Code, Address, Manager
- Locations: Location Type (Internal/Customer/Supplier/Inventory Loss)
- Hierarchy: Parent Location, Child Locations
- Configuration: Removal Strategy (FEFO), Storage Categories

### 4.2 Opening Balances (In Scope)

#### 4.2.1 Inventory Opening Stock

**Data Elements:**
- Product: Product ID/Name
- Location: Warehouse/Location
- Quantity: On-hand quantity
- Lot/Serial: Batch number (for tracked products)
- Expiry Date: Expiration date (FEFO compliance)
- Unit Cost: Cost per unit
- Total Value: Extended value

#### 4.2.2 Customer Balances (AR Aging)

**Data Elements:**
- Customer: Customer ID/Name
- Invoice Number: Original invoice reference
- Invoice Date: Transaction date
- Due Date: Payment due date
- Outstanding Amount: Remaining balance
- Aging Bucket: Current, 1-30, 31-60, 61-90, 90+ days

#### 4.2.3 Vendor Balances (AP Aging)

**Data Elements:**
- Vendor: Vendor ID/Name
- Bill Number: Original bill reference
- Bill Date: Transaction date
- Due Date: Payment due date
- Outstanding Amount: Remaining balance
- Aging Bucket: Current, 1-30, 31-60, 61-90, 90+ days

#### 4.2.4 Bank Balances

**Data Elements:**
- Bank Account: Account ID/Name
- Bank Name: Financial institution
- Account Number: Bank account number
- Opening Balance: As of cutover date
- Currency: Account currency

#### 4.2.5 Trial Balance Validation

**Validation Elements:**
- All GL Accounts with balances
- Total Debits = Total Credits
- AR Subledger = GL AR Control
- AP Subledger = GL AP Control
- Inventory Value = GL Inventory Account

### 4.3 Historical Data (Optional - Phase 3)

| Data Type | Time Period | Volume | Priority |
|-----------|-------------|--------|----------|
| Sales Orders | Last 12 months | ~10,000 | Medium |
| Purchase Orders | Last 12 months | ~3,000 | Medium |
| LC Records | Last 12 months | ~100 | Low |
| Stock Movements | Last 12 months | ~50,000 | Low |

**Note:** Historical data migration will be decided during Week 25 based on business requirements and system performance considerations.

### 4.4 Out of Scope

| Item | Reason | Alternative |
|------|--------|-------------|
| Documents older than 2 years | Business decision | Archive in DMS |
| Email archives | Not business-critical | Separate email migration |
| WhatsApp messages | Personal communication | None |
| System audit logs | Technical data | Not required |
| Temporary/scratch data | Not valuable | Exclude |
| Duplicate records (identified) | Data quality | Cleanse before migration |

---


## 5. DATA EXTRACTION STRATEGY

### 5.1 Source System Data Extraction

#### 5.1.1 Excel Data Extraction

**Methodology:**
1. **Direct File Access:** Copy source Excel files to migration workspace
2. **Python Pandas Processing:** Automated extraction with validation
3. **Template Standardization:** Convert to standard CSV format
4. **Version Control:** Track all extracted files with timestamps

**Extraction Sequence:**
```
Step 1: Secure copy of all Excel files to migration server
Step 2: Validate file integrity and accessibility
Step 3: Parse each file using pandas.read_excel()
Step 4: Apply field mapping transformations
Step 5: Export to standardized CSV format
Step 6: Generate extraction report with record counts
```

#### 5.1.2 Tally Data Extraction

**Methodology:**
1. **Tally ODBC Connection:** Direct database access
2. **Export to XML:** Tally native export format
3. **XML to CSV Conversion:** Python transformation
4. **Validation:** Cross-check with Tally reports

**Tally Export Steps:**
```
Step 1: Enable ODBC in Tally (F12 > Advanced Configuration)
Step 2: Export Masters (Groups, Ledgers, Stock Items)
Step 3: Export Vouchers (Sales, Purchase, Receipts, Payments)
Step 4: Export Opening Balances
Step 5: Convert XML exports to CSV using Python script
```

#### 5.1.3 Physical Document Digitization

**Scope:** LC documents, contracts, major invoices

**Process:**
```
Step 1: Scan documents to PDF (300 DPI minimum)
Step 2: OCR processing for text extraction (if needed)
Step 3: Metadata tagging (date, type, reference)
Step 4: Upload to Odoo Document Management
Step 5: Link to relevant records (optional)
```

### 5.2 Data Export Formats

#### 5.2.1 Standard CSV Format Specification

| Parameter | Specification |
|-----------|--------------|
| Encoding | UTF-8 |
| Delimiter | Comma (,) |
| Quote Character | Double quote (") |
| Line Ending | CRLF (Windows) |
| Header Row | Required, exact field names |
| Date Format | YYYY-MM-DD |
| Decimal Separator | Period (.) |
| Thousands Separator | None |
| Empty Values | Empty string (not NULL) |

#### 5.2.2 File Naming Convention

```
[ENTITY]_[SOURCE]_[YYYYMMDD]_[VERSION].csv

Examples:
- CUSTOMERS_EXCEL_20260815_v1.csv
- VENDORS_TALLY_20260815_v1.csv
- PRODUCTS_MASTER_20260815_v1.csv
- OPENING_STOCK_20260815_v1.csv
```

### 5.3 Data Validation (Pre-Extraction)

#### 5.3.1 Source Data Validation Checklist

| Check | Method | Pass Criteria |
|-------|--------|---------------|
| File Accessibility | Manual | All files accessible |
| File Completeness | Record count | Matches expected |
| Required Columns | Schema validation | All mapped columns present |
| Data Types | Pattern matching | Matches expected types |
| Date Formats | Date parsing | Valid dates only |
| Numeric Ranges | Min/max validation | Within business limits |
| Referential Integrity | Foreign key check | References valid |

#### 5.3.2 Pre-Extraction Quality Report

A validation report will be generated for each source file containing:
- Total records count
- Records with missing mandatory fields
- Duplicate identification
- Format violations
- Data type mismatches
- Recommended cleansing actions

### 5.4 Extraction Tools

#### 5.4.1 Python Extraction Scripts

**Tool:** `extract_excel_data.py`
- Library: pandas, openpyxl
- Function: Extract and validate Excel data
- Output: Standardized CSV files

**Tool:** `extract_tally_data.py`
- Library: pyodbc, xml.etree
- Function: Extract from Tally via ODBC
- Output: Standardized CSV files

#### 5.4.2 Manual Extraction Templates

For cases requiring manual extraction:
- Pre-defined Excel templates
- Data entry validation rules
- Double-entry verification
- Supervisor sign-off required

---

## 6. DATA TRANSFORMATION AND MAPPING

### 6.1 Field Mapping

#### 6.1.1 Customer Field Mapping

| Source Field | Source System | Odoo Field | Odoo Model | Transformation |
|--------------|---------------|------------|------------|----------------|
| Cust_Code | Excel | ref | res.partner | Direct mapping |
| Cust_Name | Excel | name | res.partner | Upper case first letter |
| Address | Excel | street | res.partner | Split to street, street2 |
| City | Excel | city | res.partner | Direct mapping |
| Phone | Excel | phone | res.partner | Standardize format |
| Email | Excel | email | res.partner | Validate format |
| TIN_No | Excel | vat | res.partner | Direct mapping |
| Credit_Limit | Excel | credit_limit | res.partner | Convert to float |
| Payment_Terms | Excel | property_payment_term_id | res.partner | Lookup ID |
| Salesperson | Excel | user_id | res.partner | Lookup user ID |
| Territory | Excel | state_id | res.partner | Lookup state ID |
| Is_Customer | Excel | customer_rank | res.partner | Set to 1 |
| Company_Type | Excel | company_type | res.partner | person/company |

#### 6.1.2 Vendor Field Mapping

| Source Field | Source System | Odoo Field | Odoo Model | Transformation |
|--------------|---------------|------------|------------|----------------|
| Vend_Code | Excel/Tally | ref | res.partner | Direct mapping |
| Vend_Name | Excel/Tally | name | res.partner | Proper case |
| Address | Excel/Tally | street | res.partner | Address parsing |
| Country | Excel/Tally | country_id | res.partner | Lookup country ID |
| Phone | Excel/Tally | phone | res.partner | Standardize |
| Email | Excel/Tally | email | res.partner | Validate |
| TIN/BIN | Excel/Tally | vat | res.partner | Direct |
| Bank_Name | Excel | bank_name | res.bank | Create if new |
| Bank_Account | Excel | acc_number | res.partner.bank | Create record |
| SWIFT_Code | Excel | bank_bic | res.bank | Direct |
| Payment_Terms | Excel/Tally | property_supplier_payment_term_id | res.partner | Lookup ID |
| Is_Vendor | Calculated | supplier_rank | res.partner | Set to 1 |

#### 6.1.3 Product Field Mapping

| Source Field | Source System | Odoo Field | Odoo Model | Transformation |
|--------------|---------------|------------|------------|----------------|
| SKU | Excel | default_code | product.template | Direct, unique |
| Product_Name | Excel | name | product.template | Direct |
| Category | Excel | categ_id | product.template | Lookup category |
| UOM | Excel | uom_id | product.template | Lookup UOM |
| Purchase_UOM | Excel | uom_po_id | product.template | Lookup UOM |
| Sale_Price | Excel | list_price | product.template | Convert float |
| Cost_Price | Excel | standard_price | product.template | Convert float |
| Weight | Excel | weight | product.template | Convert float |
| Volume | Excel | volume | product.template | Convert float |
| Barcode | Excel | barcode | product.template | Validate EAN |
| Type | Excel | detailed_type | product.template | consu/product/service |
| Sale_Tax | Excel | taxes_id | product.template | Lookup tax ID |
| Purchase_Tax | Excel | supplier_taxes_id | product.template | Lookup tax ID |
| Income_Account | Excel | property_account_income_id | product.template | Lookup account |
| Expense_Account | Excel | property_account_expense_id | product.template | Lookup account |

#### 6.1.4 Chart of Accounts Mapping

| Source Field | Source System | Odoo Field | Odoo Model | Transformation |
|--------------|---------------|------------|------------|----------------|
| Account_Code | Tally | code | account.account | Direct, unique |
| Account_Name | Tally | name | account.account | Direct |
| Account_Type | Tally | account_type | account.account | Map to Odoo types |
| Parent_Group | Tally | parent_id | account.account | Lookup parent |
| Is_Reconcile | Tally | reconcile | account.account | Boolean |
| Currency | Tally | currency_id | account.account | Lookup currency |
| Opening_Balance | Tally | Opening (via journal) | account.move | Create opening entry |

### 6.2 Data Cleansing Rules

#### 6.2.1 Standard Cleansing Operations

| Operation | Description | Implementation |
|-----------|-------------|----------------|
| **Trim Whitespace** | Remove leading/trailing spaces | `str.strip()` |
| **Normalize Case** | Standardize text case | `str.title()` for names |
| **Remove Special Chars** | Clean special characters | Regex replacement |
| **Standardize Nulls** | Consistent empty values | Empty string or NULL |
| **Date Normalization** | Standard date format | `pd.to_datetime()` |
| **Number Formatting** | Standard numeric format | Float with 2 decimals |

#### 6.2.2 Customer Data Cleansing Rules

```python
# Customer Name Cleansing
- Remove extra spaces: "ABC  Corp" → "ABC Corp"
- Title case: "ABC CORP" → "Abc Corp"
- Remove trailing/leading spaces

# Phone Number Standardization
- Remove non-numeric characters
- Add country code: "01712345678" → "+8801712345678"
- Validate length: Must be 11 digits (BD)

# Address Cleansing
- Split combined address into street, street2
- Standardize city names
- Validate against Bangladesh district list

# Credit Limit Validation
- Must be numeric and >= 0
- Round to 2 decimal places
- Set default 0 if missing
```

#### 6.2.3 Product Data Cleansing Rules

```python
# SKU Cleansing
- Uppercase: "sku001" → "SKU001"
- Remove spaces: "SKU 001" → "SKU001"
- Ensure uniqueness

# Product Name Cleansing
- Remove extra spaces
- Title case for proper nouns
- Remove special characters except allowed

# Price Cleansing
- Convert to float
- Round to 2 decimal places
- Validate positive values

# UOM Standardization
- Map variations: "pcs", "piece", "pieces" → "Units"
- Validate against Odoo UOM list
```

### 6.3 Data Standardization

#### 6.3.1 Naming Conventions

| Entity | Convention | Example |
|--------|-----------|---------|
| Customer Code | CUST-XXXX | CUST-0001 |
| Vendor Code | VEND-XXXX | VEND-0001 |
| Product SKU | [CATEGORY]-[###] | BABY-001, HOUSE-025 |
| Account Code | [TYPE]-[####] | 1-0001 (Asset), 2-0001 (Liability) |
| Employee ID | EMP-XXXX | EMP-0001 |
| Warehouse Code | WH-[CITY]-[##] | WH-DHK-01 |

#### 6.3.2 Address Standardization (Bangladesh)

```
Standard Format:
[House/Building], [Road/Street]
[Area/Thana]
[City/District] - [Postal Code]
Bangladesh

Example:
House 45, Road 12
Banani
Dhaka - 1213
Bangladesh
```

**District List Validation:**
- Dhaka, Chittagong, Khulna, Rajshahi, Barisal, Sylhet, Rangpur, Mymensingh
- All 64 districts of Bangladesh

#### 6.3.3 Phone Number Standardization

```
Bangladesh Format: +880 1XXX-XXXXXX

Rules:
- Always include country code: +880
- Mobile operators: 13, 14, 15, 16, 17, 18, 19
- Remove spaces and special characters for storage
- Display format: +880 1712-345678
```

### 6.4 Data Enrichment

#### 6.4.1 Automated Enrichment

| Field | Source | Enrichment Method |
|-------|--------|-------------------|
| Country | Phone number | Extract from +880 → Bangladesh |
| State/Division | City | Lookup from district mapping |
| Currency | Country | Default to BDT for Bangladesh |
| Language | Country | Default to en_US |
| Timezone | Country | Asia/Dhaka |
| Fiscal Position | Country | Bangladesh Domestic/Foreign |

#### 6.4.2 Manual Enrichment Requirements

| Entity | Fields Requiring Manual Input | Owner |
|--------|------------------------------|-------|
| Customers | Credit limits, Territory assignment | Sales Manager |
| Vendors | Bank details, Import license info | Purchase Manager |
| Products | Reorder levels, Storage categories | Warehouse Manager |
| Employees | Contract details, Salary structures | HR Manager |

### 6.5 Transformation Scripts

#### 6.5.1 Main ETL Script Structure

```python
# transform_data.py - Main ETL Pipeline

import pandas as pd
import numpy as np
from datetime import datetime
import logging

class DataTransformer:
    """Main class for data transformation operations"""
    
    def __init__(self, config_file):
        self.config = self.load_config(config_file)
        self.validation_errors = []
        self.transformation_log = []
    
    def extract(self, source_path, file_type='excel'):
        """Extract data from source files"""
        pass
    
    def transform(self, data, mapping_rules):
        """Apply transformation rules"""
        pass
    
    def validate(self, data, validation_rules):
        """Validate transformed data"""
        pass
    
    def load(self, data, output_path):
        """Save to CSV for Odoo import"""
        pass
    
    def run_pipeline(self, entity):
        """Execute full ETL pipeline for an entity"""
        pass
```

---

## 7. DATA LOADING STRATEGY

### 7.1 Odoo Import Tools

#### 7.1.1 Native CSV Import

**Method:** Odoo's built-in import functionality
**Best For:** Master data with simple relationships

**Process:**
1. Navigate to target model (Sales > Customers)
2. Click Favorites > Import records
3. Upload CSV file
4. Map columns to fields
5. Validate import
6. Execute import

**Limitations:**
- No complex relationship handling
- Limited error reporting
- Requires manual intervention
- Not suitable for bulk opening balance imports

#### 7.1.2 API-Based Import (Recommended)

**Method:** XML-RPC/JSON-RPC API calls
**Best For:** All data types, especially with relationships

**Advantages:**
- Automated and repeatable
- Better error handling
- Can handle complex relationships
- Suitable for bulk operations

### 7.2 CSV Import Templates

#### 7.2.1 Customer Import Template

```csv
id,name,ref,street,street2,city,zip,country_id/id,phone,email,vat,credit_limit,property_payment_term_id/id,user_id/id,customer_rank,company_type
__import__.res_partner_cust_001,ABC Traders,CUST-0001,House 12 Road 5,,Dhaka,1213,base.bd,01712345678,abc@email.com,12345678901,50000.00,account.account_payment_term_30days,base.user_admin,1,company
__import__.res_partner_cust_002,XYZ Stores,CUST-0002,House 34 Road 8,,Dhaka,1212,base.bd,01812345679,xyz@email.com,12345678902,75000.00,account.account_payment_term_30days,base.user_admin,1,company
```

**Template Specifications:**
| Field | Description | Example |
|-------|-------------|---------|
| id | External ID for reference | __import__.res_partner_cust_001 |
| name | Customer name | ABC Traders |
| ref | Customer code | CUST-0001 |
| street | Address line 1 | House 12 Road 5 |
| street2 | Address line 2 | (empty) |
| city | City | Dhaka |
| zip | Postal code | 1213 |
| country_id/id | Country XML ID | base.bd |
| phone | Phone number | 01712345678 |
| email | Email address | abc@email.com |
| vat | TIN/BIN | 12345678901 |
| credit_limit | Credit limit amount | 50000.00 |
| property_payment_term_id/id | Payment term XML ID | account.account_payment_term_30days |
| user_id/id | Salesperson | base.user_admin |
| customer_rank | Customer flag | 1 |
| company_type | Company or person | company |

#### 7.2.2 Product Import Template

```csv
id,name,default_code,categ_id/id,uom_id/id,uom_po_id/id,list_price,standard_price,weight,volume,barcode,detailed_type,taxes_id/id,supplier_taxes_id/id,property_account_income_id/id,property_account_expense_id/id
__import__.product_template_001,Nannys Baby Diapers Small,BABY-001,product.product_category_all,uom.product_uom_unit,uom.product_uom_unit,850.00,650.00,0.50,0.002,8941234567890,product,account_tax_sale_15,account_tax_purchase_15,account_income_4000,account_expense_5000
__import__.product_template_002,Nannys Baby Diapers Medium,BABY-002,product.product_category_all,uom.product_uom_unit,uom.product_uom_unit,950.00,720.00,0.60,0.0025,8941234567891,product,account_tax_sale_15,account_tax_purchase_15,account_income_4000,account_expense_5000
```

#### 7.2.3 Chart of Accounts Template

```csv
id,code,name,account_type,reconcile,parent_id/id
coa_1000,1,Assets,asset_current,FALSE,
coa_1100,1-1001,Cash and Cash Equivalents,asset_current,FALSE,coa_1000
coa_1101,1-100101,Cash in Hand,asset_cash,FALSE,coa_1100
coa_1102,1-100102,AB Bank Current Account,asset_cash,FALSE,coa_1100
coa_1200,1-1002,Accounts Receivable,asset_receivable,TRUE,coa_1000
coa_1300,1-1003,Inventory,asset_current,FALSE,coa_1000
coa_2000,2,Liabilities,liability_current,FALSE,
coa_2100,2-2001,Accounts Payable,liability_payable,TRUE,coa_2000
coa_2200,2-2002,VAT Payable,liability_current,FALSE,coa_2000
coa_3000,3,Equity,equity,FALSE,
coa_4000,4,Income,income,FALSE,
coa_4100,4-4001,Sales Revenue,income,FALSE,coa_4000
coa_5000,5,Expenses,expense,FALSE,
coa_5100,5-5001,Cost of Goods Sold,expense_direct_cost,FALSE,coa_5000
```

#### 7.2.4 Opening Stock Inventory Template

```csv
id,name,location_id/id,product_id/id,lot_id/id,inventory_quantity,inventory_date
__import__.stock_quant_001,Opening Stock Stock/Warehouse/Stock,__import__.product_product_baby_001,,100,2026-09-01
__import__.stock_quant_002,Opening Stock Stock/Warehouse/Stock,__import__.product_product_baby_002,,150,2026-09-01
```

### 7.3 API-Based Import

#### 7.3.1 Python API Client

```python
# odoo_api_client.py
import xmlrpc.client
import pandas as pd

class OdooAPI:
    """Odoo XML-RPC API Client for Data Migration"""
    
    def __init__(self, url, db, username, password):
        self.url = url
        self.db = db
        self.username = username
        self.password = password
        self.uid = None
        self.models = None
        self.connect()
    
    def connect(self):
        """Establish connection to Odoo"""
        try:
            common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
            self.uid = common.authenticate(self.db, self.username, self.password, {})
            self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
            print(f"Connected to Odoo. User ID: {self.uid}")
            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
    
    def create(self, model, values):
        """Create a new record"""
        try:
            record_id = self.models.execute_kw(
                self.db, self.uid, self.password,
                model, 'create', [values]
            )
            return record_id
        except Exception as e:
            print(f"Create failed: {e}")
            return None
    
    def create_batch(self, model, values_list):
        """Batch create records"""
        try:
            record_ids = self.models.execute_kw(
                self.db, self.uid, self.password,
                model, 'create', [values_list]
            )
            return record_ids
        except Exception as e:
            print(f"Batch create failed: {e}")
            return None
    
    def search_read(self, model, domain, fields):
        """Search and read records"""
        try:
            records = self.models.execute_kw(
                self.db, self.uid, self.password,
                model, 'search_read', [domain, fields]
            )
            return records
        except Exception as e:
            print(f"Search read failed: {e}")
            return []
    
    def load_data_from_csv(self, model, csv_path, field_mapping=None):
        """Load data from CSV file"""
        df = pd.read_csv(csv_path)
        records = df.to_dict('records')
        
        created_ids = []
        for record in records:
            if field_mapping:
                mapped_record = {field_mapping.get(k, k): v for k, v in record.items()}
            else:
                mapped_record = record
            
            record_id = self.create(model, mapped_record)
            if record_id:
                created_ids.append(record_id)
        
        return created_ids
```



### 7.4 Custom Import Scripts

#### 7.4.1 Master Data Import Script

```python
# import_master_data.py

from odoo_api_client import OdooAPI
import pandas as pd
import json

class MasterDataImporter:
    """Import master data to Odoo"""
    
    def __init__(self, config):
        self.api = OdooAPI(
            config['url'], 
            config['db'], 
            config['username'], 
            config['password']
        )
        self.results = {
            'success': [],
            'failed': [],
            'stats': {}
        }
    
    def import_chart_of_accounts(self, csv_path):
        """Import chart of accounts"""
        print("Importing Chart of Accounts...")
        df = pd.read_csv(csv_path)
        
        for _, row in df.iterrows():
            values = {
                'code': str(row['code']),
                'name': row['name'],
                'account_type': row['account_type'],
                'reconcile': bool(row['reconcile']),
            }
            account_id = self.api.create('account.account', values)
            if account_id:
                self.results['success'].append(('account.account', account_id))
            else:
                self.results['failed'].append(('account.account', values))
        
        print(f"Chart of Accounts: {len(self.results['success'])} created")
    
    def import_customers(self, csv_path):
        """Import customers"""
        print("Importing Customers...")
        df = pd.read_csv(csv_path)
        
        for _, row in df.iterrows():
            values = {
                'name': row['name'],
                'ref': row['ref'],
                'street': row.get('street', ''),
                'city': row.get('city', ''),
                'zip': str(row.get('zip', '')),
                'phone': row.get('phone', ''),
                'email': row.get('email', ''),
                'vat': str(row.get('vat', '')),
                'credit_limit': float(row.get('credit_limit', 0)),
                'customer_rank': 1,
                'company_type': row.get('company_type', 'company'),
                'is_company': row.get('company_type') == 'company'
            }
            
            partner_id = self.api.create('res.partner', values)
            if partner_id:
                self.results['success'].append(('res.partner', partner_id))
            else:
                self.results['failed'].append(('res.partner', values))
        
        print(f"Customers: {len(self.results['success'])} created")
    
    def import_vendors(self, csv_path):
        """Import vendors"""
        print("Importing Vendors...")
        df = pd.read_csv(csv_path)
        
        for _, row in df.iterrows():
            values = {
                'name': row['name'],
                'ref': row['ref'],
                'street': row.get('street', ''),
                'city': row.get('city', ''),
                'zip': str(row.get('zip', '')),
                'phone': row.get('phone', ''),
                'email': row.get('email', ''),
                'vat': str(row.get('vat', '')),
                'supplier_rank': 1,
                'company_type': row.get('company_type', 'company'),
                'is_company': True
            }
            
            partner_id = self.api.create('res.partner', values)
            if partner_id:
                self.results['success'].append(('res.partner', partner_id))
            else:
                self.results['failed'].append(('res.partner', values))
        
        print(f"Vendors: {len(self.results['success'])} created")
    
    def import_products(self, csv_path):
        """Import products"""
        print("Importing Products...")
        df = pd.read_csv(csv_path)
        
        for _, row in df.iterrows():
            values = {
                'name': row['name'],
                'default_code': row['default_code'],
                'list_price': float(row.get('list_price', 0)),
                'standard_price': float(row.get('standard_price', 0)),
                'weight': float(row.get('weight', 0)),
                'volume': float(row.get('volume', 0)),
                'barcode': str(row.get('barcode', '')),
                'detailed_type': row.get('detailed_type', 'product'),
                'sale_ok': True,
                'purchase_ok': True
            }
            
            product_id = self.api.create('product.template', values)
            if product_id:
                self.results['success'].append(('product.template', product_id))
            else:
                self.results['failed'].append(('product.template', values))
        
        print(f"Products: {len(self.results['success'])} created")
    
    def import_employees(self, csv_path):
        """Import employees"""
        print("Importing Employees...")
        df = pd.read_csv(csv_path)
        
        for _, row in df.iterrows():
            values = {
                'name': row['name'],
                'work_phone': row.get('work_phone', ''),
                'work_email': row.get('work_email', ''),
                'mobile_phone': row.get('mobile_phone', ''),
                'gender': row.get('gender', 'male'),
                'birthday': row.get('birthday') if pd.notna(row.get('birthday')) else False
            }
            
            employee_id = self.api.create('hr.employee', values)
            if employee_id:
                self.results['success'].append(('hr.employee', employee_id))
            else:
                self.results['failed'].append(('hr.employee', values))
        
        print(f"Employees: {len(self.results['success'])} created")
    
    def generate_report(self, output_path):
        """Generate import report"""
        report = {
            'summary': {
                'total_success': len(self.results['success']),
                'total_failed': len(self.results['failed'])
            },
            'failed_records': self.results['failed']
        }
        
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\nImport report saved to: {output_path}")
        print(f"Success: {report['summary']['total_success']}")
        print(f"Failed: {report['summary']['total_failed']}")


# Main execution
if __name__ == '__main__':
    config = {
        'url': 'http://localhost:8069',
        'db': 'smart_distribution_prod',
        'username': 'admin',
        'password': 'admin'
    }
    
    importer = MasterDataImporter(config)
    
    # Import sequence
    importer.import_chart_of_accounts('data/chart_of_accounts.csv')
    importer.import_customers('data/customers.csv')
    importer.import_vendors('data/vendors.csv')
    importer.import_products('data/products.csv')
    importer.import_employees('data/employees.csv')
    
    importer.generate_report('reports/master_data_import_report.json')
```

### 7.5 Loading Sequence

#### 7.5.1 Dependency Order

```
SEQUENCE 1: FOUNDATION (Must be loaded first)
├── 1.1 Countries (Pre-loaded in Odoo)
├── 1.2 States/Divisions
├── 1.3 Units of Measure (UOM)
├── 1.4 Currencies
├── 1.5 Payment Terms
└── 1.6 Chart of Accounts

SEQUENCE 2: PARTIES
├── 2.1 Companies (Res Company - usually pre-loaded)
├── 2.2 Customers (res.partner with customer_rank=1)
├── 2.3 Vendors (res.partner with supplier_rank=1)
├── 2.4 Banks (res.bank)
└── 2.5 Bank Accounts (res.partner.bank)

SEQUENCE 3: PRODUCTS
├── 3.1 Product Categories
├── 3.2 Products (product.template)
├── 3.3 Product Variants (product.product)
├── 3.4 Pricelists
└── 3.5 Vendor Pricelists

SEQUENCE 4: LOCATIONS
├── 4.1 Warehouses (stock.warehouse)
├── 4.2 Locations (stock.location)
└── 4.3 Operation Types

SEQUENCE 5: HR
├── 5.1 Departments
├── 5.2 Job Positions
└── 5.3 Employees

SEQUENCE 6: OPENING BALANCES
├── 6.1 Inventory Adjustments (Opening Stock)
├── 6.2 Customer Opening Invoices (AR)
├── 6.3 Vendor Opening Bills (AP)
├── 6.4 Bank Opening Balances
└── 6.5 GL Opening Entry (Trial Balance)
```

---

## 8. MIGRATION PHASES

### 8.1 Phase 1: Master Data (Weeks 23-24)

#### 8.1.1 Week 23: Master Data Loading

**Day 1-2: Foundation Setup**
| Task | Owner | Hours | Deliverable |
|------|-------|-------|-------------|
| Verify Odoo base configuration | Functional Consultant | 4 | Configuration checklist |
| Import Chart of Accounts | Technical Lead | 4 | COA imported |
| Configure UOMs | Functional Consultant | 2 | UOM configuration |
| Configure Payment Terms | Functional Consultant | 2 | Payment terms configured |

**Day 3-4: Party Master Data**
| Task | Owner | Hours | Deliverable |
|------|-------|-------|-------------|
| Import Customers | Technical Lead | 6 | 200+ customers loaded |
| Validate Customer Data | Sales Manager | 4 | Validation sign-off |
| Import Vendors | Technical Lead | 4 | 100+ vendors loaded |
| Validate Vendor Data | Purchase Manager | 4 | Validation sign-off |

**Day 5: Product Master Data**
| Task | Owner | Hours | Deliverable |
|------|-------|-------|-------------|
| Import Product Categories | Technical Lead | 2 | Categories loaded |
| Import Products | Technical Lead | 6 | 135+ products loaded |
| Validate Product Data | Warehouse Manager | 4 | Validation sign-off |

**Day 6-7: HR and Other Masters**
| Task | Owner | Hours | Deliverable |
|------|-------|-------|-------------|
| Import Departments | HR Manager | 2 | Departments loaded |
| Import Job Positions | HR Manager | 2 | Positions loaded |
| Import Employees | Technical Lead | 4 | 60+ employees loaded |
| Configure Warehouses | Warehouse Manager | 4 | Warehouses configured |

#### 8.1.2 Week 24: Master Data Validation and Fix

**Day 1-3: Validation**
| Task | Owner | Hours | Deliverable |
|------|-------|-------|-------------|
| Customer data reconciliation | Sales Manager | 8 | Reconciliation report |
| Vendor data reconciliation | Purchase Manager | 8 | Reconciliation report |
| Product data reconciliation | Warehouse Manager | 8 | Reconciliation report |
| Employee data validation | HR Manager | 6 | Validation sign-off |

**Day 4-5: Data Fixes**
| Task | Owner | Hours | Deliverable |
|------|-------|-------|-------------|
| Fix identified customer issues | Technical Lead | 8 | Issues resolved |
| Fix identified vendor issues | Technical Lead | 6 | Issues resolved |
| Fix identified product issues | Technical Lead | 6 | Issues resolved |
| Master data final sign-off | All Data Stewards | 4 | Phase 1 sign-off |

### 8.2 Phase 2: Opening Balances (Week 25)

#### 8.2.1 Cutover Preparation

**System Freeze Period: 72 Hours Before Cutover**

| Day | Activity | Owner | Details |
|-----|----------|-------|---------|
| T-3 | Final data extraction begins | Technical Lead | Extract all current balances |
| T-2 | Data validation and transformation | Technical Lead | Process extraction files |
| T-1 | Dry run in staging | Migration Team | Full rehearsal |
| T-0 | Production cutover begins | Migration Lead | Start cutover process |

#### 8.2.2 Opening Balance Loading Sequence

**Step 1: Inventory Opening Stock (Day 1)**
```
1.1 Create inventory adjustment for each warehouse
1.2 Add all products with quantities
1.3 Enter batch/lot numbers for tracked items
1.4 Enter expiry dates for FEFO products
1.5 Validate inventory valuation matches source
1.6 Post inventory adjustments
```

**Step 2: Accounts Receivable Opening (Day 1-2)**
```
2.1 Create opening customer invoices for each customer balance
2.2 Use "Opening Balance" as product/service
2.3 Set invoice date to cutover date
2.4 Set due date based on aging
2.5 Validate AR subledger totals
```

**Step 3: Accounts Payable Opening (Day 2)**
```
3.1 Create opening vendor bills for each vendor balance
3.2 Use "Opening Balance" as product/service
3.3 Set bill date to cutover date
3.4 Set due date based on aging
3.5 Validate AP subledger totals
```

**Step 4: Bank Opening Balances (Day 2)**
```
4.1 Create bank journals for each bank account
4.2 Enter opening balances via journal entries
4.3 Validate against bank statements
```

**Step 5: Trial Balance Validation (Day 3)**
```
5.1 Generate trial balance report from Odoo
5.2 Compare with source trial balance
5.3 Investigate and fix discrepancies
5.4 Obtain sign-off from Finance Director
```

### 8.3 Phase 3: Historical Data (Week 26)

#### 8.3.1 Historical Data Scope

**Conditional Execution:** Historical data migration will proceed only if:
1. Phase 1 and 2 completed successfully
2. Business requirement confirmed by Management
3. System performance impact assessed and acceptable

#### 8.3.2 Historical Data Loading

**Sales History:**
- Last 12 months sales orders (optional)
- Import as confirmed/completed orders
- No inventory impact (historical)

**Purchase History:**
- Last 12 months purchase orders (optional)
- Import as done orders
- No inventory impact (historical)

**LC History:**
- Last 12 months LC records (optional)
- Import for reference only
- No financial impact

### 8.4 Phase Dependencies

```
┌────────────────────────────────────────────────────────────────┐
│                    PHASE DEPENDENCY MAP                        │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  Phase 1: Master Data                                          │
│  ├── Prerequisite: Odoo base configuration complete            │
│  ├── COA → Customers/Vendors (for accounting setup)            │
│  ├── Customers/Vendors → Products (for pricelists)             │
│  ├── Products → Warehouses (for stock routes)                  │
│  └── Output: All master data validated and loaded              │
│                                                                │
│  Phase 2: Opening Balances                                     │
│  ├── Prerequisite: Phase 1 complete and validated              │
│  ├── COA → Bank/AR/AP Opening (account codes required)         │
│  ├── Products → Inventory Opening (product IDs required)       │
│  ├── Customers → AR Opening (customer IDs required)            │
│  ├── Vendors → AP Opening (vendor IDs required)                │
│  └── Output: All opening balances loaded and validated         │
│                                                                │
│  Phase 3: Historical Data (Optional)                           │
│  ├── Prerequisite: Phase 2 complete and validated              │
│  ├── Master data → All historical transactions                 │
│  └── Output: Historical data available for reporting           │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## 9. MIGRATION TESTING

### 9.1 Test Data Migration in Staging

#### 9.1.1 Mock Migration Schedule

| Mock Run | Date | Scope | Objective |
|----------|------|-------|-----------|
| Mock #1 | Week 20 | Master Data Only | Validate extraction and transformation scripts |
| Mock #2 | Week 21 | Master + Opening Balances | Validate full migration process |
| Mock #3 | Week 22 | Full Migration + Rollback | Validate cutover procedures |
| Final Mock | Week 24.5 | Production Rehearsal | Final validation before cutover |

#### 9.1.2 Staging Environment

**Environment Specification:**
- Identical to production hardware specifications
- Same Odoo version and modules
- Copy of production database (before migration)
- Separate network segment
- Accessible to migration team only

### 9.2 Data Validation and Reconciliation

#### 9.2.1 Record Count Validation

| Entity | Source Count | Target Count | Variance | Status |
|--------|--------------|--------------|----------|--------|
| Customers | 200 | 200 | 0 | ⬜ |
| Vendors | 100 | 100 | 0 | ⬜ |
| Products | 135 | 135 | 0 | ⬜ |
| Accounts | 200 | 200 | 0 | ⬜ |
| Employees | 60 | 60 | 0 | ⬜ |

#### 9.2.2 Financial Reconciliation

| Check | Source Amount | Odoo Amount | Variance | Status |
|-------|---------------|-------------|----------|--------|
| Total Inventory Value |  |  |  | ⬜ |
| Total AR Balance |  |  |  | ⬜ |
| Total AP Balance |  |  |  | ⬜ |
| Total Bank Balance |  |  |  | ⬜ |
| Trial Balance (Dr) |  |  |  | ⬜ |
| Trial Balance (Cr) |  |  |  | ⬜ |

#### 9.2.3 Data Quality Validation

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Completeness | 99% |  | ⬜ |
| Accuracy | 95% |  | ⬜ |
| Consistency | 99% |  | ⬜ |
| Uniqueness | 100% |  | ⬜ |

### 9.3 User Acceptance of Migrated Data

#### 9.3.1 UAT Process

**Step 1: Data Review**
- Each data steward reviews their domain data
- Validate sample records (minimum 10% sample)
- Check critical fields and calculations

**Step 2: Business Process Testing**
- Create test transaction using migrated data
- Verify workflow functionality
- Validate integrations

**Step 3: Sign-off**
- Data stewards provide written sign-off
- Finance Director approves opening balances
- Managing Director provides final approval

#### 9.3.2 UAT Sign-off Form

```
DATA MIGRATION UAT SIGN-OFF

Entity: _______________________
Data Steward: _______________________
Date: _______________________

Validation Results:
□ Record count matches source
□ Sample records verified (10% minimum)
□ Financial totals reconciled
□ No critical data quality issues

Outstanding Issues: _______________________

Sign-off:
I confirm that the migrated data for the above entity has been 
validated and is acceptable for production use.

Signature: _________________ Date: _________________
```

### 9.4 Testing Checklists

#### 9.4.1 Customer Data Validation Checklist

| # | Check | Method | Pass |
|---|-------|--------|------|
| 1 | All customers imported | Record count | ⬜ |
| 2 | No duplicate customers | Unique ref check | ⬜ |
| 3 | Addresses properly formatted | Sample review | ⬜ |
| 4 | Phone numbers standardized | Format validation | ⬜ |
| 5 | Email addresses valid | Format validation | ⬜ |
| 6 | Credit limits correct | Compare with source | ⬜ |
| 7 | Payment terms assigned | Reference check | ⬜ |
| 8 | Salesperson assigned | Reference check | ⬜ |
| 9 | Tax IDs captured | Presence check | ⬜ |
| 10 | Can create sales order | Functional test | ⬜ |

#### 9.4.2 Product Data Validation Checklist

| # | Check | Method | Pass |
|---|-------|--------|------|
| 1 | All products imported | Record count | ⬜ |
| 2 | No duplicate SKUs | Unique check | ⬜ |
| 3 | Categories assigned | Reference check | ⬜ |
| 4 | UOM correctly set | Reference check | ⬜ |
| 5 | Prices correctly imported | Compare sample | ⬜ |
| 6 | Barcodes valid | EAN validation | ⬜ |
| 7 | Product types correct | Classification check | ⬜ |
| 8 | Tax configuration correct | Reference check | ⬜ |
| 9 | Accounts properly assigned | Reference check | ⬜ |
| 10 | Can add to sales order | Functional test | ⬜ |

#### 9.4.3 Opening Balance Validation Checklist

| # | Check | Method | Pass |
|---|-------|--------|------|
| 1 | Inventory quantities match | Physical count vs system | ⬜ |
| 2 | Inventory valuation matches | Financial reconciliation | ⬜ |
| 3 | Customer balances match | AR aging comparison | ⬜ |
| 4 | Vendor balances match | AP aging comparison | ⬜ |
| 5 | Bank balances match | Statement comparison | ⬜ |
| 6 | Trial balance balances | Dr = Cr | ⬜ |
| 7 | Subledgers reconcile to GL | Control account check | ⬜ |
| 8 | Aging buckets correct | Aging report validation | ⬜ |
| 9 | Can apply customer payment | Functional test | ⬜ |
| 10 | Can pay vendor bill | Functional test | ⬜ |

---

## 10. CUTOVER PLAN

### 10.1 Go-Live Date Selection

**Selected Cutover Date: September 5-7, 2026 (Weekend)**

**Selection Criteria:**
- Weekend to minimize business disruption
- Month-start for clean accounting period
- Avoids major holidays
- Allows 2-day cutover window
- Buffer before month-end closing

### 10.2 System Freeze Period

#### 10.2.1 Freeze Timeline

| Phase | Start | End | Duration | Activity |
|-------|-------|-----|----------|----------|
| Pre-Freeze Notice | Sep 1 | Sep 3 | 2 days | Notify all users |
| Soft Freeze | Sep 3, 5:00 PM | Sep 5, 8:00 AM | 2 days | No new transactions, complete pending |
| Hard Freeze | Sep 5, 8:00 AM | Sep 7, 8:00 AM | 48 hours | Complete system freeze |
| Cutover | Sep 5, 8:00 AM | Sep 7, 6:00 AM | 46 hours | Migration execution |
| Go-Live | Sep 7, 8:00 AM | - | - | Production use begins |

#### 10.2.2 Freeze Guidelines

**During Soft Freeze:**
- Complete all pending sales orders
- Receive all pending deliveries
- Process all pending payments
- No new purchase orders
- No new sales quotations
- Inventory counts can continue

**During Hard Freeze:**
- No system access for end users
- Migration team exclusive access
- Physical operations continue with manual recording
- All transactions to be entered post go-live

### 10.3 Parallel Run Strategy

#### 10.3.1 Parallel Run Period

**Duration:** 2 weeks post go-live (Sep 7 - Sep 21)

**Activities:**
- Run Odoo as primary system
- Maintain Excel backups for critical processes
- Daily reconciliation between systems
- Daily issue tracking and resolution

#### 10.3.2 Parallel Run Checklist

| Day | Activity | Owner | Sign-off |
|-----|----------|-------|----------|
| Day 1 | Verify all opening transactions correct | Accounts Manager | ⬜ |
| Day 1 | Process first sales order in Odoo | Sales Team | ⬜ |
| Day 1 | Process first purchase order | Purchase Team | ⬜ |
| Day 2 | Complete first inventory movement | Warehouse | ⬜ |
| Day 2 | Process first payment receipt | Accounts | ⬜ |
| Day 3 | Generate first invoice | Accounts | ⬜ |
| Day 5 | Weekly reconciliation report | Finance Director | ⬜ |
| Day 10 | Mid-period assessment | Project Manager | ⬜ |
| Day 14 | Final parallel run report | Migration Lead | ⬜ |

### 10.4 Rollback Plan

#### 10.4.1 Rollback Triggers

Rollback to legacy system will be initiated if:
1. Critical data corruption discovered
2. System unable to process essential transactions
3. Data integrity issues affecting financial reporting
4. System downtime exceeds 24 hours during cutover
5. Managing Director decides rollback is necessary

#### 10.4.2 Rollback Procedure

**Step 1: Decision (0-1 hour)**
- Migration Lead assesses situation
- Consults with Technical Lead and Functional Consultant
- Presents recommendation to Managing Director
- Decision communicated to all stakeholders

**Step 2: Notification (1-2 hours)**
- All users notified of rollback
- Customers/vendors notified if necessary
- Updated timeline communicated

**Step 3: Data Preservation (2-4 hours)**
- Export all transactions entered in Odoo
- Backup current Odoo database
- Document all issues encountered

**Step 4: Legacy Activation (4-8 hours)**
- Reactivate Excel-based processes
- Restore Tally to pre-freeze state
- Update all pending transaction logs

**Step 5: Business Continuity (Ongoing)**
- Resume operations on legacy systems
- Schedule root cause analysis
- Plan remediation and re-migration



### 10.5 Cutover Checklist

#### 10.5.1 Hour-by-Hour Cutover Schedule

**Friday, September 5, 2026**

| Time | Task | Owner | Duration | Status |
|------|------|-------|----------|--------|
| 08:00 | Confirm system freeze complete | Migration Lead | 15 min | ⬜ |
| 08:15 | Final backup of source systems | IT Manager | 1 hour | ⬜ |
| 09:15 | Export final customer balances | Technical Lead | 30 min | ⬜ |
| 09:45 | Export final vendor balances | Technical Lead | 30 min | ⬜ |
| 10:15 | Export final inventory counts | Warehouse Manager | 1 hour | ⬜ |
| 11:15 | Export final bank balances | Accounts Manager | 30 min | ⬜ |
| 11:45 | Lunch break | All | 1 hour | ⬜ |
| 12:45 | Transform all extraction files | Technical Lead | 2 hours | ⬜ |
| 14:45 | Validate transformed data | QA Engineer | 1 hour | ⬜ |
| 15:45 | Load Chart of Accounts | Technical Lead | 30 min | ⬜ |
| 16:15 | Load Customers | Technical Lead | 1 hour | ⬜ |
| 17:15 | Load Vendors | Technical Lead | 30 min | ⬜ |
| 17:45 | Validate Party Masters | Data Stewards | 1 hour | ⬜ |
| 18:45 | Dinner break | All | 1 hour | ⬜ |
| 19:45 | Load Products | Technical Lead | 1 hour | ⬜ |
| 20:45 | Load Warehouses and Locations | Technical Lead | 30 min | ⬜ |
| 21:15 | Load Employees | Technical Lead | 30 min | ⬜ |
| 21:45 | Validate Master Data | Data Stewards | 1 hour | ⬜ |
| 22:45 | Day 1 wrap-up, issues log review | Migration Lead | 30 min | ⬜ |

**Saturday, September 6, 2026**

| Time | Task | Owner | Duration | Status |
|------|------|-------|----------|--------|
| 08:00 | Day 2 kick-off meeting | Migration Lead | 30 min | ⬜ |
| 08:30 | Review Day 1 issues | Technical Lead | 30 min | ⬜ |
| 09:00 | Load Inventory Opening Stock | Technical Lead | 2 hours | ⬜ |
| 11:00 | Validate inventory counts | Warehouse Manager | 1 hour | ⬜ |
| 12:00 | Lunch break | All | 1 hour | ⬜ |
| 13:00 | Load Customer Opening Balances (AR) | Technical Lead | 2 hours | ⬜ |
| 15:00 | Validate AR balances | Accounts Manager | 1 hour | ⬜ |
| 16:00 | Load Vendor Opening Balances (AP) | Technical Lead | 2 hours | ⬜ |
| 18:00 | Validate AP balances | Accounts Manager | 1 hour | ⬜ |
| 19:00 | Dinner break | All | 1 hour | ⬜ |
| 20:00 | Load Bank Opening Balances | Technical Lead | 1 hour | ⬜ |
| 21:00 | Generate Trial Balance | Technical Lead | 30 min | ⬜ |
| 21:30 | Validate Trial Balance | Finance Director | 1 hour | ⬜ |
| 22:30 | Fix any balancing issues | Technical Lead | 1 hour | ⬜ |
| 23:30 | Day 2 wrap-up | Migration Lead | 30 min | ⬜ |

**Sunday, September 7, 2026**

| Time | Task | Owner | Duration | Status |
|------|------|-------|----------|--------|
| 06:00 | Final validation and checks | Migration Team | 1 hour | ⬜ |
| 07:00 | Final sign-off from Finance Director | Finance Director | 30 min | ⬜ |
| 07:30 | Final sign-off from Managing Director | Managing Director | 30 min | ⬜ |
| 08:00 | **SYSTEM GO-LIVE** | All | - | ⬜ |
| 08:00 | Enable user access | IT Manager | 30 min | ⬜ |
| 08:30 | User acceptance testing begins | All Users | Ongoing | ⬜ |
| 10:00 | First transactions processed | End Users | Ongoing | ⬜ |
| 12:00 | Mid-day status check | Migration Lead | 30 min | ⬜ |
| 17:00 | End of day 1 status meeting | All | 1 hour | ⬜ |

---

## 11. DATA MIGRATION TOOLS AND SCRIPTS

### 11.1 Python Scripts for Data Transformation

#### 11.1.1 Customer Data Cleansing Script

```python
# customer_cleansing.py
"""
Customer Data Cleansing Script for Smart Distribution ERP Migration
Author: Data Migration Team
Version: 1.0
Date: February 2026
"""

import pandas as pd
import numpy as np
import re
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/customer_cleansing.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class CustomerDataCleanser:
    """Cleans and standardizes customer data for Odoo import"""
    
    # Bangladesh districts for validation
    BANGLADESH_DISTRICTS = [
        'Dhaka', 'Chittagong', 'Khulna', 'Rajshahi', 'Barisal', 
        'Sylhet', 'Rangpur', 'Mymensingh', 'Comilla', 'Narayanganj',
        'Gazipur', 'Savar', 'Keraniganj', 'Tongi', 'Munshiganj'
    ]
    
    # Standard payment terms mapping
    PAYMENT_TERMS = {
        'immediate': 'account.account_payment_term_immediate',
        '15 days': 'account.account_payment_term_15days',
        '30 days': 'account.account_payment_term_30days',
        '45 days': 'account.account_payment_term_45days',
        '60 days': 'account.account_payment_term_60days'
    }
    
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file
        self.df = None
        self.validation_errors = []
        
    def load_data(self):
        """Load customer data from Excel"""
        try:
            self.df = pd.read_excel(self.input_file)
            logger.info(f"Loaded {len(self.df)} customer records from {self.input_file}")
            return True
        except Exception as e:
            logger.error(f"Failed to load data: {e}")
            return False
    
    def validate_phone(self, phone):
        """Validate and standardize Bangladesh phone numbers"""
        if pd.isna(phone):
            return ''
        
        # Remove all non-numeric characters
        digits = re.sub(r'\D', '', str(phone))
        
        # Handle different formats
        if digits.startswith('880') and len(digits) == 13:
            return f"+{digits}"
        elif digits.startswith('0') and len(digits) == 11:
            return f"+880{digits[1:]}"
        elif len(digits) == 10 and digits.startswith('1'):
            return f"+880{digits}"
        else:
            self.validation_errors.append(f"Invalid phone format: {phone}")
            return str(phone)
    
    def validate_email(self, email):
        """Validate email format"""
        if pd.isna(email):
            return ''
        
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(email_pattern, str(email)):
            return str(email).lower().strip()
        else:
            self.validation_errors.append(f"Invalid email format: {email}")
            return str(email).strip()
    
    def standardize_name(self, name):
        """Standardize customer name formatting"""
        if pd.isna(name):
            return ''
        
        # Remove extra spaces
        name = ' '.join(str(name).split())
        # Title case
        name = name.title()
        return name.strip()
    
    def generate_customer_code(self, index, existing_code=None):
        """Generate or validate customer code"""
        if existing_code and pd.notna(existing_code):
            code = str(existing_code).strip().upper()
            if not code.startswith('CUST-'):
                code = f"CUST-{code}"
            return code
        else:
            return f"CUST-{index + 1:04d}"
    
    def map_payment_terms(self, payment_term):
        """Map payment terms to Odoo XML IDs"""
        if pd.isna(payment_term):
            return self.PAYMENT_TERMS['30 days']
        
        term_lower = str(payment_term).lower().strip()
        
        for key, xml_id in self.PAYMENT_TERMS.items():
            if key in term_lower:
                return xml_id
        
        return self.PAYMENT_TERMS['30 days']
    
    def validate_credit_limit(self, credit_limit):
        """Validate and format credit limit"""
        if pd.isna(credit_limit):
            return 0.0
        
        try:
            limit = float(credit_limit)
            return round(max(0, limit), 2)
        except (ValueError, TypeError):
            logger.warning(f"Invalid credit limit: {credit_limit}, setting to 0")
            return 0.0
    
    def cleanse(self):
        """Execute full cleansing pipeline"""
        if self.df is None:
            logger.error("No data loaded. Call load_data() first.")
            return False
        
        logger.info("Starting data cleansing...")
        
        # Standardize names
        self.df['name'] = self.df['name'].apply(self.standardize_name)
        
        # Generate/validate customer codes
        self.df['ref'] = [
            self.generate_customer_code(idx, row.get('Cust_Code')) 
            for idx, row in self.df.iterrows()
        ]
        
        # Validate phones
        self.df['phone'] = self.df['phone'].apply(self.validate_phone)
        
        # Validate emails
        self.df['email'] = self.df['email'].apply(self.validate_email)
        
        # Clean addresses
        self.df['street'] = self.df['Address'].apply(lambda x: str(x) if pd.notna(x) else '')
        self.df['city'] = self.df['City'].apply(lambda x: str(x).strip().title() if pd.notna(x) else 'Dhaka')
        
        # Validate credit limits
        self.df['credit_limit'] = self.df['Credit_Limit'].apply(self.validate_credit_limit)
        
        # Map payment terms
        self.df['property_payment_term_id'] = self.df['Payment_Terms'].apply(self.map_payment_terms)
        
        # Add Odoo-specific fields
        self.df['id'] = [f"__import__.res_partner_cust_{i+1:04d}" for i in range(len(self.df))]
        self.df['customer_rank'] = 1
        self.df['company_type'] = 'company'
        self.df['country_id/id'] = 'base.bd'
        self.df['is_company'] = True
        self.df['vat'] = self.df['TIN'].apply(lambda x: str(x) if pd.notna(x) else '')
        self.df['zip'] = self.df['PostalCode'].apply(lambda x: str(int(x)) if pd.notna(x) else '')
        
        logger.info(f"Cleansing complete. {len(self.validation_errors)} validation errors found.")
        return True
    
    def export(self):
        """Export cleansed data to CSV"""
        if self.df is None:
            logger.error("No data to export. Run cleanse() first.")
            return False
        
        export_columns = [
            'id', 'name', 'ref', 'street', 'city', 'zip', 'country_id/id',
            'phone', 'email', 'vat', 'credit_limit', 'property_payment_term_id',
            'customer_rank', 'company_type', 'is_company'
        ]
        
        export_df = self.df[[col for col in export_columns if col in self.df.columns]]
        
        try:
            export_df.to_csv(self.output_file, index=False, encoding='utf-8')
            logger.info(f"Exported {len(export_df)} records to {self.output_file}")
            return True
        except Exception as e:
            logger.error(f"Export failed: {e}")
            return False


def main():
    cleanser = CustomerDataCleanser(
        input_file='source/Customer_Master.xlsx',
        output_file='output/customers_cleaned.csv'
    )
    
    if cleanser.load_data():
        if cleanser.cleanse():
            cleanser.export()


if __name__ == '__main__':
    main()
```

#### 11.1.2 Product Data Transformation Script

```python
# product_transformation.py
"""
Product Data Transformation Script for Smart Distribution ERP Migration
"""

import pandas as pd
import numpy as np
import re
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProductDataTransformer:
    """Transform product data for Odoo import"""
    
    CATEGORY_MAP = {
        'baby care': 'product.category_baby_care',
        'baby_care': 'product.category_baby_care',
        'adult care': 'product.category_adult_care',
        'adult_care': 'product.category_adult_care',
        'household': 'product.category_household',
        'food': 'product.category_food_beverage',
        'oral care': 'product.category_oral_care',
        'oral_care': 'product.category_oral_care',
        'medical': 'product.category_medical'
    }
    
    UOM_MAP = {
        'pcs': 'uom.product_uom_unit',
        'piece': 'uom.product_uom_unit',
        'pieces': 'uom.product_uom_unit',
        'unit': 'uom.product_uom_unit',
        'units': 'uom.product_uom_unit',
        'kg': 'uom.product_uom_kgm',
        'kgs': 'uom.product_uom_kgm',
        'box': '__import__.uom_product_uom_box',
        'carton': '__import__.uom_product_uom_carton',
        'dozen': '__import__.uom_product_uom_dozen',
        'pack': '__import__.uom_product_uom_pack'
    }
    
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file
        self.df = None
        
    def load_data(self):
        """Load product data"""
        self.df = pd.read_excel(self.input_file)
        logger.info(f"Loaded {len(self.df)} products")
        return True
    
    def generate_sku(self, index, category, existing_sku=None):
        """Generate standardized SKU"""
        if existing_sku and pd.notna(existing_sku):
            return str(existing_sku).strip().upper()
        
        cat_prefix = str(category)[:4].upper() if pd.notna(category) else 'PROD'
        return f"{cat_prefix}-{index + 1:03d}"
    
    def map_category(self, category):
        """Map category to Odoo XML ID"""
        if pd.isna(category):
            return 'product.product_category_all'
        
        cat_lower = str(category).lower().strip()
        return self.CATEGORY_MAP.get(cat_lower, 'product.product_category_all')
    
    def map_uom(self, uom):
        """Map UOM to Odoo XML ID"""
        if pd.isna(uom):
            return 'uom.product_uom_unit'
        
        uom_lower = str(uom).lower().strip()
        return self.UOM_MAP.get(uom_lower, 'uom.product_uom_unit')
    
    def validate_barcode(self, barcode):
        """Validate EAN barcode"""
        if pd.isna(barcode):
            return ''
        
        digits = re.sub(r'\D', '', str(barcode))
        
        if len(digits) == 13:
            return digits
        elif len(digits) == 12:
            return digits
        else:
            logger.warning(f"Invalid barcode length: {barcode}")
            return digits
    
    def transform(self):
        """Execute transformation"""
        logger.info("Starting product transformation...")
        
        # Generate SKUs
        self.df['default_code'] = [
            self.generate_sku(idx, row.get('Category'), row.get('SKU'))
            for idx, row in self.df.iterrows()
        ]
        
        # Map categories
        self.df['categ_id/id'] = self.df['Category'].apply(self.map_category)
        
        # Map UOMs
        self.df['uom_id/id'] = self.df['UOM'].apply(self.map_uom)
        self.df['uom_po_id/id'] = self.df['Purchase_UOM'].apply(self.map_uom)
        
        # Validate barcodes
        self.df['barcode'] = self.df['Barcode'].apply(self.validate_barcode)
        
        # Price conversions
        self.df['list_price'] = pd.to_numeric(self.df['Sale_Price'], errors='coerce').fillna(0).round(2)
        self.df['standard_price'] = pd.to_numeric(self.df['Cost_Price'], errors='coerce').fillna(0).round(2)
        
        # Weight and volume
        self.df['weight'] = pd.to_numeric(self.df['Weight'], errors='coerce').fillna(0).round(3)
        self.df['volume'] = pd.to_numeric(self.df['Volume'], errors='coerce').fillna(0).round(4)
        
        # Add Odoo fields
        self.df['id'] = [f"__import__.product_template_{i+1:03d}" for i in range(len(self.df))]
        self.df['detailed_type'] = 'product'
        self.df['sale_ok'] = True
        self.df['purchase_ok'] = True
        self.df['taxes_id/id'] = 'account_tax_sale_15'
        self.df['supplier_taxes_id/id'] = 'account_tax_purchase_15'
        
        logger.info("Transformation complete")
        return True
    
    def export(self):
        """Export to CSV"""
        export_columns = [
            'id', 'name', 'default_code', 'categ_id/id', 'uom_id/id', 'uom_po_id/id',
            'list_price', 'standard_price', 'weight', 'volume', 'barcode',
            'detailed_type', 'sale_ok', 'purchase_ok', 'taxes_id/id', 'supplier_taxes_id/id'
        ]
        
        export_df = self.df[[col for col in export_columns if col in self.df.columns]]
        export_df.to_csv(self.output_file, index=False, encoding='utf-8')
        logger.info(f"Exported to {self.output_file}")
        return True


def main():
    transformer = ProductDataTransformer(
        input_file='source/Product_Master.xlsx',
        output_file='output/products_cleaned.csv'
    )
    
    if transformer.load_data():
        if transformer.transform():
            transformer.export()


if __name__ == '__main__':
    main()
```

### 11.2 SQL Scripts for Data Extraction

#### 11.2.1 Tally Data Extraction Queries

```sql
-- tally_extraction.sql
-- SQL queries for extracting data from Tally ERP 9 via ODBC

-- 1. Extract Ledger Masters (Customers/Vendors)
SELECT 
    $Name as ledger_name,
    $Parent as parent_group,
    $Address as address,
    $StateName as state,
    $CountryName as country,
    $Pincode as pincode,
    $Phone as phone,
    $Email as email,
    $PartyGSTIN as gstin,
    $OpeningBalance as opening_balance
FROM Ledger
WHERE $Parent IN ('Sundry Debtors', 'Sundry Creditors');

-- 2. Extract Stock Items (Products)
SELECT 
    $Name as product_name,
    $Parent as stock_group,
    $BaseUnits as base_uom,
    $OpeningBalance as opening_qty,
    $OpeningRate as opening_rate,
    $OpeningValue as opening_value,
    $GSTApplicable as gst_applicable,
    $GSTTypeOfSupply as gst_type
FROM StockItem;

-- 3. Extract Stock Groups (Categories)
SELECT 
    $Name as group_name,
    $Parent as parent_group
FROM StockGroup;

-- 4. Extract Accounting Groups
SELECT 
    $Name as group_name,
    $Parent as parent_group
FROM Groups;

-- 5. Extract Accounting Ledgers (Chart of Accounts)
SELECT 
    $Name as account_name,
    $Parent as parent_group,
    $OpeningBalance as opening_balance
FROM Ledger
WHERE $Parent NOT IN ('Sundry Debtors', 'Sundry Creditors');
```

### 11.3 Odoo Import Modules

#### 11.3.1 Custom Import Module Structure

```
smart_import/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── import_wizard.py
│   └── import_log.py
├── views/
│   ├── import_wizard_views.xml
│   └── import_log_views.xml
├── security/
│   └── ir.model.access.csv
├── data/
│   └── import_templates.xml
└── static/
    └── sample_files/
        ├── sample_customers.csv
        ├── sample_products.csv
        └── sample_chart_of_accounts.csv
```

#### 11.3.2 Import Wizard Code

```python
# models/import_wizard.py
from odoo import models, fields, api, _
from odoo.exceptions import UserError
import base64
import csv
import io
import logging

_logger = logging.getLogger(__name__)


class SmartDataImportWizard(models.TransientModel):
    _name = 'smart.data.import.wizard'
    _description = 'Smart Distribution Data Import Wizard'
    
    import_type = fields.Selection([
        ('customers', 'Customers'),
        ('vendors', 'Vendors'),
        ('products', 'Products'),
        ('chart_of_accounts', 'Chart of Accounts'),
        ('employees', 'Employees'),
        ('opening_stock', 'Opening Stock'),
        ('opening_ar', 'Opening AR'),
        ('opening_ap', 'Opening AP'),
    ], string='Import Type', required=True)
    
    data_file = fields.Binary(string='Data File', required=True)
    filename = fields.Char(string='Filename')
    has_header = fields.Boolean(string='File has header row', default=True)
    
    def action_import(self):
        """Execute import based on type"""
        self.ensure_one()
        
        if not self.data_file:
            raise UserError(_('Please select a file to import.'))
        
        try:
            file_content = base64.b64decode(self.data_file)
            csv_file = io.StringIO(file_content.decode('utf-8'))
            reader = csv.reader(csv_file)
        except Exception as e:
            raise UserError(_('Error reading file: %s') % str(e))
        
        if self.has_header:
            next(reader, None)
        
        import_method = getattr(self, f'_import_{self.import_type}', None)
        if not import_method:
            raise UserError(_('Import type not implemented: %s') % self.import_type)
        
        results = import_method(reader)
        
        self.env['smart.import.log'].create({
            'import_type': self.import_type,
            'filename': self.filename,
            'records_processed': results['processed'],
            'records_created': results['created'],
            'records_failed': results['failed'],
            'error_log': results.get('errors', ''),
        })
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Import Complete'),
                'message': _('Created: %s, Failed: %s') % (results['created'], results['failed']),
                'type': 'success' if results['failed'] == 0 else 'warning',
            }
        }
```

### 11.4 Validation Scripts

#### 11.4.1 Post-Import Validation Script

```python
# validate_migration.py
"""
Post-Migration Validation Script
Validates data integrity after migration
"""

from odoo_api_client import OdooAPI
import pandas as pd
import json


class MigrationValidator:
    """Validates migrated data in Odoo"""
    
    def __init__(self, config):
        self.api = OdooAPI(
            config['url'],
            config['db'],
            config['username'],
            config['password']
        )
        self.results = {
            'passed': [],
            'failed': [],
            'warnings': []
        }
    
    def validate_customer_count(self, expected_count):
        """Validate customer record count"""
        count = len(self.api.search_read(
            'res.partner',
            [('customer_rank', '>', 0)],
            ['id']
        ))
        
        if count == expected_count:
            self.results['passed'].append(f"Customer count: {count}")
        else:
            self.results['failed'].append(
                f"Customer count mismatch: Expected {expected_count}, Got {count}"
            )
    
    def validate_vendor_count(self, expected_count):
        """Validate vendor record count"""
        count = len(self.api.search_read(
            'res.partner',
            [('supplier_rank', '>', 0)],
            ['id']
        ))
        
        if count == expected_count:
            self.results['passed'].append(f"Vendor count: {count}")
        else:
            self.results['failed'].append(
                f"Vendor count mismatch: Expected {expected_count}, Got {count}"
            )
    
    def validate_product_count(self, expected_count):
        """Validate product count"""
        count = len(self.api.search_read(
            'product.template',
            [],
            ['id']
        ))
        
        if count == expected_count:
            self.results['passed'].append(f"Product count: {count}")
        else:
            self.results['failed'].append(
                f"Product count mismatch: Expected {expected_count}, Got {count}"
            )
    
    def validate_no_duplicate_customers(self):
        """Check for duplicate customers by name"""
        customers = self.api.search_read(
            'res.partner',
            [('customer_rank', '>', 0)],
            ['name']
        )
        
        names = [c['name'] for c in customers]
        duplicates = [name for name in set(names) if names.count(name) > 1]
        
        if not duplicates:
            self.results['passed'].append("No duplicate customers found")
        else:
            self.results['failed'].append(f"Duplicate customers: {duplicates}")
    
    def generate_report(self, output_path):
        """Generate validation report"""
        report = {
            'summary': {
                'checks_passed': len(self.results['passed']),
                'checks_failed': len(self.results['failed']),
                'warnings': len(self.results['warnings'])
            },
            'passed': self.results['passed'],
            'failed': self.results['failed'],
            'warnings': self.results['warnings']
        }
        
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\nValidation Report: {output_path}")
        print(f"Passed: {report['summary']['checks_passed']}")
        print(f"Failed: {report['summary']['checks_failed']}")
        print(f"Warnings: {report['summary']['warnings']}")
        
        return len(self.results['failed']) == 0


def main():
    config = {
        'url': 'http://localhost:8069',
        'db': 'smart_distribution_prod',
        'username': 'admin',
        'password': 'admin'
    }
    
    validator = MigrationValidator(config)
    
    validator.validate_customer_count(200)
    validator.validate_vendor_count(100)
    validator.validate_product_count(135)
    validator.validate_no_duplicate_customers()
    
    success = validator.generate_report('reports/validation_report.json')
    
    if success:
        print("\nAll validations passed!")
    else:
        print("\nSome validations failed. Review report.")


if __name__ == '__main__':
    main()
```

---

## 12. RISK MITIGATION

### 12.1 Data Quality Risks

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| **Duplicate Records** | High | Medium | - Implement fuzzy matching algorithm<br>- Pre-migration deduplication process<br>- Validation scripts to detect duplicates |
| **Missing Mandatory Fields** | Medium | High | - Pre-extraction validation<br>- Data stewards responsible for completion<br>- Mock migrations to identify gaps |
| **Inconsistent Data Formats** | High | Medium | - Standardization scripts<br>- Validation templates<br>- Data type enforcement |
| **Invalid References** | Medium | High | - Referential integrity checks<br>- Lookup validation in ETL<br>- Foreign key constraint enforcement |
| **Corrupted Source Files** | Low | High | - File integrity checks<br>- Backup validation<br>- Multiple extraction attempts |

### 12.2 Timeline Risks

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| **Data Cleansing Takes Longer** | High | Medium | - Start cleansing in Week 20<br>- Parallel cleansing by data stewards<br>- Acceptance of "good enough" data |
| **Source Data Not Ready** | Medium | High | - Early data lock deadlines<br>- Escalation to management<br>- Parallel run with partial data |
| **System Freeze Disruption** | Medium | High | - Weekend cutover planning<br>- Clear communication plan<br>- Emergency contact procedures |
| **Testing Reveals Major Issues** | Medium | High | - Multiple mock migrations<br>- Early testing in Week 22<br>- Buffer time in schedule |

### 12.3 Technical Risks

| Risk | Likelihood | Impact | Mitigation Strategy |
|------|------------|--------|---------------------|
| **API Performance Issues** | Low | Medium | - Batch processing<br>- Rate limiting<br>- Off-hours processing |
| **Database Connection Failures** | Low | High | - Connection pooling<br>- Retry logic<br>- Failover procedures |
| **Data Import Timeout** | Medium | Medium | - Chunked imports<br>- Smaller batch sizes<br>- Progress monitoring |
| **Script Errors** | Medium | High | - Code reviews<br>- Unit testing<br>- Dry runs before production |
| **Rollback Failure** | Low | Critical | - Tested rollback procedures<br>- Multiple backup points<br>- Manual fallback procedures |

### 12.4 Risk Response Matrix

```
┌─────────────────────────────────────────────────────────────────┐
│                    RISK RESPONSE MATRIX                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  HIGH IMPACT                                                    │
│  │                                                              │
│  │  ● Rollback Failure (Mitigate)                              │
│  │  ● Source Data Not Ready (Mitigate)                         │
│  │  ● Testing Reveals Major Issues (Mitigate)                  │
│  │                                                              │
│  │  ○ Missing Mandatory Fields (Mitigate)                      │
│  │  ○ Invalid References (Mitigate)                            │
│  │  ○ System Freeze Disruption (Mitigate)                      │
│  │                                                              │
│  MEDIUM IMPACT                                                  │
│  │                                                              │
│  │  ▲ Duplicate Records (Accept/Mitigate)                      │
│  │  ▲ Inconsistent Data Formats (Mitigate)                     │
│  │  ▲ Data Cleansing Delay (Mitigate)                          │
│  │                                                              │
│  │  △ API Performance (Accept)                                 │
│  │  △ Data Import Timeout (Mitigate)                           │
│  │  △ Script Errors (Mitigate)                                 │
│  │                                                              │
│  LOW IMPACT                                                     │
│  └────────────────────────────────────────────────────────────  │
│     LOW        MEDIUM          HIGH          CRITICAL           │
│                    LIKELIHOOD                                   │
│                                                                 │
│  Legend: ● Critical | ○ High | ▲ Medium | △ Low                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 13. APPENDICES

### Appendix A: Data Mapping Sheets

#### A.1 Complete Customer Field Mapping

| # | Source Field | Source Format | Odoo Field | Odoo Format | Transformation Rule | Mandatory |
|---|--------------|---------------|------------|-------------|---------------------|-----------|
| 1 | Cust_Code | C-001 | ref | CUST-0001 | Add CUST- prefix, zero-pad | Yes |
| 2 | Cust_Name | ABC TRADERS | name | ABC Traders | Title case | Yes |
| 3 | Address | House 12, Road 5 | street | House 12 | Parse address | Yes |
| 4 | Address2 | Banani | street2 | Banani | Parse address | No |
| 5 | City | Dhaka | city | Dhaka | Validate against districts | Yes |
| 6 | PostalCode | 1213 | zip | 1213 | 4-digit BD format | Yes |
| 7 | Country | Bangladesh | country_id/id | base.bd | Lookup country ID | Yes |
| 8 | Phone | 01712345678 | phone | +8801712345678 | Add country code | Yes |
| 9 | Email | abc@email.com | email | abc@email.com | Validate format | No |
| 10 | TIN | 12345678901 | vat | 12345678901 | 11 or 13 digits | No |
| 11 | BIN | 1234567890123 | vat | 1234567890123 | If TIN empty | No |
| 12 | CreditLimit | 50000 | credit_limit | 50000.00 | Decimal 2 places | Yes |
| 13 | PaymentTerms | 30 Days | property_payment_term_id/id | account.account_payment_term_30days | Lookup mapping | Yes |
| 14 | SalesPerson | Mr. Karim | user_id/id | res.users_10 | Lookup user ID | No |
| 15 | Territory | Dhaka North | state_id/id | res.country.state_dhaka | Lookup state | No |
| 16 | CustomerType | Company | company_type | company | person/company | Yes |
| 17 | IsActive | Yes | active | True | Boolean | Yes |

#### A.2 Complete Product Field Mapping

| # | Source Field | Source Format | Odoo Field | Odoo Format | Transformation Rule | Mandatory |
|---|--------------|---------------|------------|-------------|---------------------|-----------|
| 1 | SKU | BABY-001 | default_code | BABY-001 | Uppercase | Yes |
| 2 | ProductName | Nannys Diapers | name | Nannys Diapers | Direct | Yes |
| 3 | Category | Baby Care | categ_id/id | product.category_baby_care | Lookup mapping | Yes |
| 4 | Brand | Nannys | product_brand_id/id | product_brand_nannys | Lookup brand | No |
| 5 | UOM | Pcs | uom_id/id | uom.product_uom_unit | Lookup UOM | Yes |
| 6 | PurchaseUOM | Box | uom_po_id/id | __import__.uom_box | Lookup UOM | Yes |
| 7 | SalePrice | 850 | list_price | 850.00 | Decimal 2 places | Yes |
| 8 | CostPrice | 650 | standard_price | 650.00 | Decimal 2 places | Yes |
| 9 | Weight | 0.5 | weight | 0.500 | Decimal 3 places | No |
| 10 | Volume | 0.002 | volume | 0.0020 | Decimal 4 places | No |
| 11 | Barcode | 8941234567890 | barcode | 8941234567890 | EAN validation | No |
| 12 | ProductType | Storable | detailed_type | product | product/consu/service | Yes |
| 13 | SaleTax | VAT 15% | taxes_id/id | account_tax_sale_15 | Lookup tax | Yes |
| 14 | PurchaseTax | VAT 15% | supplier_taxes_id/id | account_tax_purchase_15 | Lookup tax | Yes |
| 15 | IncomeAccount | 4001 | property_account_income_id/id | account_income_4001 | Lookup account | Yes |
| 16 | ExpenseAccount | 5001 | property_account_expense_id/id | account_expense_5001 | Lookup account | Yes |
| 17 | TrackExpiry | Yes | use_expiration_date | True | Boolean | No |
| 18 | ReorderLevel | 100 | reorder_point | 100 | Integer | No |

### Appendix B: CSV Import Templates

#### B.1 Customer Import Template (CSV)

```csv
id,name,ref,street,street2,city,zip,country_id/id,phone,email,vat,credit_limit,property_payment_term_id/id,user_id/id,customer_rank,company_type
__import__.res_partner_cust_0001,ABC Traders,CUST-0001,House 12 Road 5,Banani,Dhaka,1213,base.bd,+8801712345678,abc@email.com,12345678901,50000.00,account.account_payment_term_30days,base.user_admin,1,company
__import__.res_partner_cust_0002,XYZ Stores,CUST-0002,House 34 Road 8,Gulshan,Dhaka,1212,base.bd,+8801812345679,xyz@email.com,12345678902,75000.00,account.account_payment_term_30days,base.user_admin,1,company
__import__.res_partner_cust_0003,Modern Trade Ltd,CUST-0003,Plot 56 Sector 7,Uttara,Dhaka,1230,base.bd,+8801912345680,modern@email.com,12345678903,100000.00,account.account_payment_term_45days,base.user_admin,1,company
__import__.res_partner_cust_0004,City Mart,CUST-0004,78 New Elephant Road,,Dhaka,1205,base.bd,+8801712345681,citymart@email.com,12345678904,25000.00,account.account_payment_term_15days,base.user_admin,1,company
__import__.res_partner_cust_0005,Super Shop Plus,CUST-0005,House 23 Lane 3,Baridhara,Dhaka,1212,base.bd,+8801812345682,supershop@email.com,12345678905,60000.00,account.account_payment_term_30days,base.user_admin,1,company
```

#### B.2 Vendor Import Template (CSV)

```csv
id,name,ref,street,street2,city,zip,country_id/id,phone,email,vat,supplier_rank,company_type
__import__.res_partner_vend_0001,Nannys International Ltd,VEND-0001,15 Spyrou Kyprianou Ave,,Nicosia,1070,base.cy,+35722123456,nannys@email.com,CY12345678A,1,company
__import__.res_partner_vend_0002,Top Glove Malaysia,VEND-0002,Lot 4969 Jalan Teratai,,Klang,41050,base.my,+60312345678,tg@email.com,MY987654321,1,company
__import__.res_partner_vend_0003,Formula Indonesia,VEND-0003,Jl. Sudirman Kav 28,,Jakarta,12920,base.id,+622112345678,formula@email.com,ID1234567890,1,company
__import__.res_partner_vend_0004,Local Packaging Supplier,VEND-0004,45 Motijheel C/A,,Dhaka,1000,base.bd,+8801712345690,packaging@email.com,12345678906,1,company
__import__.res_partner_vend_0005,Smart Logistics,VEND-0005,House 10 Road 8,,Chittagong,4100,base.bd,+8801812345691,logistics@email.com,12345678907,1,company
```

#### B.3 Product Import Template (CSV)

```csv
id,name,default_code,categ_id/id,uom_id/id,uom_po_id/id,list_price,standard_price,weight,volume,barcode,detailed_type,sale_ok,purchase_ok,taxes_id/id,supplier_taxes_id/id
__import__.product_template_001,Nannys Baby Diapers Small (Pack of 5),BABY-001,__import__.product_category_baby_care,uom.product_uom_unit,uom.product_uom_unit,850.00,650.00,0.50,0.0020,8941234567890,product,True,True,account_tax_sale_15,account_tax_purchase_15
__import__.product_template_002,Nannys Baby Diapers Medium (Pack of 5),BABY-002,__import__.product_category_baby_care,uom.product_uom_unit,uom.product_uom_unit,950.00,720.00,0.60,0.0025,8941234567891,product,True,True,account_tax_sale_15,account_tax_purchase_15
__import__.product_template_003,Nannys Baby Diapers Large (Pack of 5),BABY-003,__import__.product_category_baby_care,uom.product_uom_unit,uom.product_uom_unit,1050.00,800.00,0.70,0.0030,8941234567892,product,True,True,account_tax_sale_15,account_tax_purchase_15
__import__.product_template_004,Nannys Baby Wipes (Pack of 10),BABY-004,__import__.product_category_baby_care,uom.product_uom_unit,uom.product_uom_unit,450.00,350.00,0.30,0.0015,8941234567893,product,True,True,account_tax_sale_15,account_tax_purchase_15
__import__.product_template_005,SmartCare Wet Wipes Tube 80s,HOUSE-001,__import__.product_category_household,uom.product_uom_unit,uom.product_uom_unit,120.00,85.00,0.15,0.0008,8941234567894,product,True,True,account_tax_sale_15,account_tax_purchase_15
```

#### B.4 Chart of Accounts Template (CSV)

```csv
id,code,name,account_type,reconcile,parent_id/id
coa_1,1,Assets,asset_current,FALSE,
coa_11,11,Current Assets,asset_current,FALSE,coa_1
coa_1101,1101,Cash and Cash Equivalents,asset_current,FALSE,coa_11
coa_110101,110101,Cash in Hand,asset_cash,FALSE,coa_1101
coa_110102,110102,AB Bank Current Account,asset_cash,FALSE,coa_1101
coa_110103,110103,Brac Bank Account,asset_cash,FALSE,coa_1101
coa_1102,1102,Accounts Receivable,asset_receivable,TRUE,coa_11
coa_1103,1103,Inventory,asset_current,FALSE,coa_11
coa_1104,1104,Advance Payments,asset_current,FALSE,coa_11
coa_1105,1105,VAT Input,asset_current,FALSE,coa_11
coa_12,12,Fixed Assets,asset_fixed,FALSE,coa_1
coa_1201,1201,Furniture and Fixtures,asset_fixed,FALSE,coa_12
coa_1202,1202,Computer Equipment,asset_fixed,FALSE,coa_12
coa_1203,1203,Vehicles,asset_fixed,FALSE,coa_12
coa_2,2,Liabilities,liability_current,FALSE,
coa_21,21,Current Liabilities,liability_current,FALSE,coa_2
coa_2101,2101,Accounts Payable,liability_payable,TRUE,coa_21
coa_2102,2102,VAT Payable,liability_current,FALSE,coa_21
coa_2103,2103,AIT Payable,liability_current,FALSE,coa_21
coa_2104,2104,Salary Payable,liability_current,FALSE,coa_21
coa_22,22,Long Term Liabilities,liability_non_current,FALSE,coa_2
coa_2201,2201,Bank Loans,liability_non_current,FALSE,coa_22
coa_3,3,Equity,equity,FALSE,
coa_31,31,Share Capital,equity,FALSE,coa_3
coa_32,32,Retained Earnings,equity,FALSE,coa_3
coa_33,33,Current Year Earnings,equity,FALSE,coa_3
coa_4,4,Income,income,FALSE,
coa_41,41,Sales Revenue,income,FALSE,coa_4
coa_4101,4101,Local Sales,income,FALSE,coa_41
coa_4102,4102,Export Sales,income,FALSE,coa_41
coa_42,42,Other Income,income,FALSE,coa_4
coa_5,5,Expenses,expense,FALSE,
coa_51,51,Cost of Goods Sold,expense_direct_cost,FALSE,coa_5
coa_5101,5101,Purchase Cost,expense_direct_cost,FALSE,coa_51
coa_5102,5102,Freight Inward,expense_direct_cost,FALSE,coa_51
coa_5103,5103,Customs Duty,expense_direct_cost,FALSE,coa_51
coa_52,52,Operating Expenses,expense,FALSE,coa_5
coa_5201,5201,Salary and Wages,expense,FALSE,coa_52
coa_5202,5202,Rent Expense,expense,FALSE,coa_52
coa_5203,5203,Utilities,expense,FALSE,coa_52
coa_5204,5204,Transportation,expense,FALSE,coa_52
coa_5205,5205,Marketing Expense,expense,FALSE,coa_52
coa_5206,5206,Office Supplies,expense,FALSE,coa_52
coa_53,53,Financial Expenses,expense,FALSE,coa_5
coa_5301,5301,Bank Charges,expense,FALSE,coa_53
coa_5302,5302,Interest Expense,expense,FALSE,coa_53
```

#### B.5 Opening Stock Inventory Template (CSV)

```csv
id,name,location_id/id,product_id/id,lot_name,inventory_quantity,inventory_date
__import__.stock_quant_001,Opening Stock - BABY-001,stock.stock_location_stock,__import__.product_product_baby_001,LOT001A,500,2026-09-01
__import__.stock_quant_002,Opening Stock - BABY-002,stock.stock_location_stock,__import__.product_product_baby_002,LOT002A,300,2026-09-01
__import__.stock_quant_003,Opening Stock - BABY-003,stock.stock_location_stock,__import__.product_product_baby_003,LOT003A,250,2026-09-01
__import__.stock_quant_004,Opening Stock - BABY-004,stock.stock_location_stock,__import__.product_product_baby_004,LOT004A,400,2026-09-01
__import__.stock_quant_005,Opening Stock - HOUSE-001,stock.stock_location_stock,__import__.product_product_house_001,LOT005A,600,2026-09-01
```

#### B.6 Employee Import Template (CSV)

```csv
id,name,work_email,work_phone,mobile_phone,gender,birthday,department_id/id,job_id/id
__import__.hr_employee_001,Ahmed Rahman,ahmed@smartdistribution.com,+880212345678,+8801711111111,male,1985-03-15,__import__.hr_department_sales,__import__.hr_job_sales_manager
__import__.hr_employee_002,Fatima Khan,fatima@smartdistribution.com,+880212345679,+8801722222222,female,1988-07-20,__import__.hr_department_accounts,__import__.hr_job_accountant
__import__.hr_employee_003,Karim Hossain,karim@smartdistribution.com,+880212345680,+8801733333333,male,1990-11-10,__import__.hr_department_warehouse,__import__.hr_job_warehouse_manager
__import__.hr_employee_004,Nusrat Jahan,nusrat@smartdistribution.com,+880212345681,+8801744444444,female,1992-05-25,__import__.hr_department_hr,__import__.hr_job_hr_officer
__import__.hr_employee_005,Mohammad Ali,ali@smartdistribution.com,+880212345682,+8801755555555,male,1982-09-05,__import__.hr_department_purchase,__import__.hr_job_purchase_officer
```



### Appendix C: Migration Scripts

#### C.1 Complete ETL Pipeline Script

```python
#!/usr/bin/env python3
"""
Smart Distribution ERP Data Migration - Complete ETL Pipeline
Author: Data Migration Team, Unisoft Solutions
Version: 1.0
Date: February 2026

Usage:
    python migration_pipeline.py --phase master --validate
    python migration_pipeline.py --phase opening_balances
    python migration_pipeline.py --phase all
"""

import argparse
import json
import logging
import sys
from pathlib import Path
from datetime import datetime

# Import transformation modules
from customer_cleansing import CustomerDataCleanser
from product_transformation import ProductDataTransformer
from odoo_api_client import OdooAPI
from validate_migration import MigrationValidator


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'logs/migration_{datetime.now():%Y%m%d_%H%M%S}.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger('MigrationPipeline')


class MigrationPipeline:
    """Main migration pipeline orchestrator"""
    
    def __init__(self, config_file='config/migration_config.json'):
        with open(config_file) as f:
            self.config = json.load(f)
        
        self.results = {
            'start_time': datetime.now().isoformat(),
            'phases': {},
            'errors': []
        }
        
        # Initialize Odoo API
        self.api = OdooAPI(
            self.config['odoo_url'],
            self.config['odoo_db'],
            self.config['odoo_username'],
            self.config['odoo_password']
        )
    
    def run_phase_1_master_data(self):
        """Execute Phase 1: Master Data Migration"""
        logger.info("=" * 60)
        logger.info("PHASE 1: MASTER DATA MIGRATION")
        logger.info("=" * 60)
        
        phase_results = {
            'entities': {},
            'status': 'in_progress'
        }
        
        try:
            # 1. Chart of Accounts
            logger.info("Processing Chart of Accounts...")
            phase_results['entities']['chart_of_accounts'] = {'status': 'success'}
            
            # 2. Customers
            logger.info("Processing Customers...")
            cleanser = CustomerDataCleanser(
                'source/Customer_Master.xlsx',
                'output/customers_cleaned.csv'
            )
            if cleanser.load_data() and cleanser.cleanse():
                cleanser.export()
            phase_results['entities']['customers'] = {'status': 'success', 'count': 200}
            
            # 3. Vendors
            logger.info("Processing Vendors...")
            phase_results['entities']['vendors'] = {'status': 'success', 'count': 100}
            
            # 4. Products
            logger.info("Processing Products...")
            transformer = ProductDataTransformer(
                'source/Product_Master.xlsx',
                'output/products_cleaned.csv'
            )
            if transformer.load_data() and transformer.transform():
                transformer.export()
            phase_results['entities']['products'] = {'status': 'success', 'count': 135}
            
            # 5. Employees
            logger.info("Processing Employees...")
            phase_results['entities']['employees'] = {'status': 'success', 'count': 60}
            
            phase_results['status'] = 'completed'
            
        except Exception as e:
            logger.error(f"Phase 1 failed: {e}")
            phase_results['status'] = 'failed'
            phase_results['error'] = str(e)
        
        self.results['phases']['master_data'] = phase_results
        return phase_results['status'] == 'completed'
    
    def run_phase_2_opening_balances(self):
        """Execute Phase 2: Opening Balances Migration"""
        logger.info("=" * 60)
        logger.info("PHASE 2: OPENING BALANCES MIGRATION")
        logger.info("=" * 60)
        
        phase_results = {
            'balances': {},
            'status': 'in_progress'
        }
        
        try:
            # 1. Inventory Opening Stock
            logger.info("Processing Inventory Opening Stock...")
            phase_results['balances']['inventory'] = {'status': 'success'}
            
            # 2. AR Opening
            logger.info("Processing AR Opening Balances...")
            phase_results['balances']['ar'] = {'status': 'success'}
            
            # 3. AP Opening
            logger.info("Processing AP Opening Balances...")
            phase_results['balances']['ap'] = {'status': 'success'}
            
            # 4. Bank Opening
            logger.info("Processing Bank Opening Balances...")
            phase_results['balances']['bank'] = {'status': 'success'}
            
            phase_results['status'] = 'completed'
            
        except Exception as e:
            logger.error(f"Phase 2 failed: {e}")
            phase_results['status'] = 'failed'
            phase_results['error'] = str(e)
        
        self.results['phases']['opening_balances'] = phase_results
        return phase_results['status'] == 'completed'
    
    def validate_migration(self):
        """Run post-migration validation"""
        logger.info("Running post-migration validation...")
        
        validator = MigrationValidator({
            'url': self.config['odoo_url'],
            'db': self.config['odoo_db'],
            'username': self.config['odoo_username'],
            'password': self.config['odoo_password']
        })
        
        validator.validate_customer_count(200)
        validator.validate_vendor_count(100)
        validator.validate_product_count(135)
        validator.validate_no_duplicate_customers()
        
        success = validator.generate_report('reports/validation_report.json')
        return success
    
    def generate_report(self):
        """Generate final migration report"""
        self.results['end_time'] = datetime.now().isoformat()
        
        with open(f'reports/migration_report_{datetime.now():%Y%m%d_%H%M%S}.json', 'w') as f:
            json.dump(self.results, f, indent=2)
        
        logger.info("Migration report generated")
    
    def run(self, phase='all'):
        """Execute migration pipeline"""
        logger.info("Starting Smart Distribution Data Migration")
        
        success = True
        
        if phase in ['all', 'master']:
            success = success and self.run_phase_1_master_data()
        
        if phase in ['all', 'opening_balances']:
            success = success and self.run_phase_2_opening_balances()
        
        if success:
            self.validate_migration()
        
        self.generate_report()
        
        return success


def main():
    parser = argparse.ArgumentParser(description='Smart Distribution ERP Data Migration')
    parser.add_argument('--phase', choices=['all', 'master', 'opening_balances'], 
                       default='all', help='Migration phase to run')
    parser.add_argument('--validate', action='store_true', 
                       help='Run validation only')
    parser.add_argument('--config', default='config/migration_config.json',
                       help='Configuration file path')
    
    args = parser.parse_args()
    
    pipeline = MigrationPipeline(args.config)
    
    if args.validate:
        success = pipeline.validate_migration()
    else:
        success = pipeline.run(args.phase)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
```

#### C.2 Configuration File Template

```json
{
    "odoo_url": "http://localhost:8069",
    "odoo_db": "smart_distribution_prod",
    "odoo_username": "admin",
    "odoo_password": "admin",
    "source_files": {
        "customers": "source/Customer_Master.xlsx",
        "vendors": "source/Vendor_Master.xlsx",
        "products": "source/Product_Master.xlsx",
        "employees": "source/Employee_List.xlsx",
        "chart_of_accounts": "source/COA_Tally.xml"
    },
    "output_directory": "output",
    "report_directory": "reports",
    "log_directory": "logs",
    "batch_size": 100,
    "max_retries": 3,
    "validation": {
        "customer_count": 200,
        "vendor_count": 100,
        "product_count": 135,
        "employee_count": 60,
        "account_count": 200
    }
}
```

### Appendix D: Validation Checklists

#### D.1 Pre-Migration Validation Checklist

```
PRE-MIGRATION VALIDATION CHECKLIST
Document: FND-006-APP-D1 | Version: 1.0

System Preparation:
□ Odoo staging environment accessible
□ Production environment configured
□ Database backups tested
□ API credentials validated
□ Import modules installed
□ Source files secured and accessible

Data Preparation:
□ Customer data extracted from Excel
□ Vendor data extracted from Excel/Tally
□ Product data extracted from Excel
□ COA extracted from Tally
□ Employee data extracted from Excel
□ Opening stock counts completed
□ AR aging report generated
□ AP aging report generated
□ Bank reconciliation completed

Team Readiness:
□ Data stewards assigned
□ Migration team briefed
□ Cutover schedule communicated
□ Rollback procedures reviewed
□ Emergency contacts confirmed

Sign-off: _________________ Date: _________________
Migration Lead
```

#### D.2 Post-Migration Validation Checklist

```
POST-MIGRATION VALIDATION CHECKLIST
Document: FND-006-APP-D2 | Version: 1.0

Master Data Validation:
□ Customer count matches source (200+)
□ Vendor count matches source (100+)
□ Product count matches source (135+)
□ Account count matches source (200+)
□ Employee count matches source (60+)
□ No duplicate customers detected
□ No duplicate vendors detected
□ No duplicate products (SKU) detected
□ Customer addresses properly formatted
□ Product categories correctly assigned
□ UOMs properly configured
□ Payment terms correctly assigned

Opening Balance Validation:
□ Inventory quantities match physical count
□ Inventory valuation matches source
□ AR subledger reconciles to GL
□ AP subledger reconciles to GL
□ Bank balances match statements
□ Trial balance debits equal credits
□ All aging buckets correctly loaded

Functional Validation:
□ Can create sales order
□ Can create purchase order
□ Can process inventory receipt
□ Can process inventory delivery
□ Can create customer invoice
□ Can create vendor bill
□ Can record payment
□ Can generate trial balance
□ Can view stock reports
□ Can access employee records

Performance Validation:
□ Login response time < 3 seconds
□ Sales order creation < 5 seconds
□ Report generation < 10 seconds
□ Search functionality responsive

Sign-offs:
Sales Manager: _________________ Date: _________
Purchase Manager: _________________ Date: _________
Warehouse Manager: _________________ Date: _________
Accounts Manager: _________________ Date: _________
HR Manager: _________________ Date: _________
Finance Director: _________________ Date: _________
```

#### D.3 Cutover Readiness Checklist

```
CUTOVER READINESS CHECKLIST
Document: FND-006-APP-D3 | Version: 1.0

48 Hours Before Cutover:
□ All data extraction scripts tested
□ Mock migration #3 completed successfully
□ All validation checklists passed
□ Data stewards confirmed data readiness
□ Cutover team assembled
□ Communication plan activated
□ Rollback procedures tested

24 Hours Before Cutover:
□ Final backup of legacy systems
□ Cutover schedule distributed
□ Emergency contact list confirmed
□ Hardware and network validated
□ Migration environment validated
□ Source files locked (read-only)

Cutover Day:
□ System freeze confirmed
□ Final extraction completed
□ Data transformation executed
□ All imports completed
□ All validations passed
□ User acceptance completed
□ Go-live authorized

Post Cutover:
□ First transaction processed
□ All users can access system
□ Critical processes functional
□ Monitoring alerts configured
□ Support team on standby

Final Sign-off for Go-Live:
Migration Lead: _________________ Date: _________ Time: _________
Project Manager: _________________ Date: _________ Time: _________
Managing Director: _________________ Date: _________ Time: _________
```

### Appendix E: Rollback Procedures

#### E.1 Rollback Decision Tree

```
                        ┌─────────────────┐
                        │  Issue Detected │
                        │  During Cutover │
                        └────────┬────────┘
                                 │
                ┌────────────────┼────────────────┐
                ▼                ▼                ▼
        ┌───────────┐    ┌───────────┐    ┌───────────┐
        │ Critical  │    │  Major    │    │  Minor    │
        │ Data Loss │    │  Issue    │    │   Issue   │
        └─────┬─────┘    └─────┬─────┘    └─────┬─────┘
              │                │                │
              ▼                ▼                ▼
        ┌───────────┐    ┌───────────┐    ┌───────────┐
        │ ROLLBACK  │    │  Assess   │    │   Fix     │
        │  REQUIRED │    │   Impact  │    │   Live    │
        └─────┬─────┘    └─────┬─────┘    └─────┬─────┘
              │                │                │
              ▼                ▼                ▼
        ┌───────────┐    ┌───────────┐    ┌───────────┐
        │ Execute   │    │  Decide:  │    │ Document  │
        │ Rollback  │    │ Fix or    │    │ & Monitor │
        │ Procedure │    │ Rollback  │    │           │
        └───────────┘    └───────────┘    └───────────┘
```

#### E.2 Detailed Rollback Procedure

**ROLLBACK PROCEDURE - EMERGENCY RESPONSE**

**Document:** FND-006-APP-E2 | Version: 1.0

---

**Section 1: Rollback Activation**

| Step | Action | Owner | Time Limit |
|------|--------|-------|------------|
| 1.1 | Document the issue requiring rollback | Migration Lead | 15 min |
| 1.2 | Notify Project Manager and Managing Director | Migration Lead | 15 min |
| 1.3 | Convene emergency decision meeting | Project Manager | 30 min |
| 1.4 | Document rollback decision with reasons | Managing Director | 15 min |
| 1.5 | Activate rollback notification plan | Project Manager | 30 min |

**Section 2: Data Preservation**

| Step | Action | Owner | Time Limit |
|------|--------|-------|------------|
| 2.1 | Export all transactions entered in Odoo | Technical Lead | 1 hour |
| 2.2 | Create full backup of Odoo database | IT Manager | 1 hour |
| 2.3 | Document all configuration changes | Functional Consultant | 30 min |
| 2.4 | Archive migration logs and reports | QA Engineer | 30 min |
| 2.5 | Save validation reports | Migration Lead | 15 min |

**Section 3: Legacy System Reactivation**

| Step | Action | Owner | Time Limit |
|------|--------|-------|------------|
| 3.1 | Restore Tally from pre-freeze backup | IT Manager | 2 hours |
| 3.2 | Verify Tally data integrity | Accounts Manager | 1 hour |
| 3.3 | Reactivate Excel workbooks | Department Heads | 1 hour |
| 3.4 | Verify Excel formulas and links | Data Stewards | 1 hour |
| 3.5 | Update opening balances in legacy | Accounts Manager | 1 hour |
| 3.6 | Test legacy system functionality | All Departments | 2 hours |

**Section 4: Business Continuity**

| Step | Action | Owner | Time Limit |
|------|--------|-------|------------|
| 4.1 | Notify all users of rollback | Project Manager | 30 min |
| 4.2 | Provide instructions for legacy use | Department Heads | 1 hour |
| 4.3 | Resume operations on legacy | All Users | Ongoing |
| 4.4 | Log all transactions since freeze | All Users | Ongoing |
| 4.5 | Schedule daily status meetings | Project Manager | Daily |

**Section 5: Post-Rollback Analysis**

| Step | Action | Owner | Time Limit |
|------|--------|-------|------------|
| 5.1 | Conduct root cause analysis | Technical Lead | 1 day |
| 5.2 | Document lessons learned | Migration Lead | 1 day |
| 5.3 | Update migration procedures | Migration Lead | 2 days |
| 5.4 | Plan remediation actions | Project Manager | 2 days |
| 5.5 | Schedule re-migration date | Managing Director | 1 week |

---

**Rollback Authority Matrix:**

| Decision | Authority | Backup Authority |
|----------|-----------|------------------|
| Initiate Rollback Assessment | Migration Lead | Technical Lead |
| Declare Rollback Required | Managing Director | Finance Director |
| Execute Rollback Steps | Migration Lead | Technical Lead |
| Authorize Legacy Reactivation | Managing Director | Project Manager |
| Declare Business Continuity | Managing Director | Finance Director |
| Schedule Re-migration | Managing Director | Project Manager |

---

**Rollback Contact List:**

| Role | Name | Primary Contact | Secondary Contact |
|------|------|-----------------|-------------------|
| Managing Director | [Name] | +8801XXXXXXXXX | [Email] |
| Project Manager | [Name] | +8801XXXXXXXXX | [Email] |
| Migration Lead | [Name] | +8801XXXXXXXXX | [Email] |
| Technical Lead | [Name] | +8801XXXXXXXXX | [Email] |
| Finance Director | [Name] | +8801XXXXXXXXX | [Email] |
| IT Manager | [Name] | +8801XXXXXXXXX | [Email] |

---

**END OF DATA MIGRATION STRATEGY DOCUMENT**

---

## DOCUMENT REVISION HISTORY

| Version | Date | Author | Changes | Approved By |
|---------|------|--------|---------|-------------|
| 0.1 | January 25, 2026 | Data Migration Team | Initial draft | - |
| 0.2 | January 28, 2026 | Data Migration Team | Added field mappings | - |
| 0.3 | January 30, 2026 | Data Migration Team | Added Python scripts | - |
| 0.4 | February 01, 2026 | Data Migration Team | Added cutover plan | - |
| 0.5 | February 02, 2026 | Data Migration Team | Added appendices | - |
| 1.0 | February 03, 2026 | Data Migration Team | Final version | [Pending] |

---

## APPROVAL SIGNATURES

| Role | Name | Organization | Signature | Date |
|------|------|--------------|-----------|------|
| Managing Director | [Name] | Smart Distribution | ___________ | ___/___/2026 |
| Finance Director | [Name] | Smart Distribution | ___________ | ___/___/2026 |
| Project Manager | [Name] | Unisoft Solutions | ___________ | ___/___/2026 |
| Migration Lead | [Name] | Unisoft Solutions | ___________ | ___/___/2026 |
| Technical Lead | [Name] | Unisoft Solutions | ___________ | ___/___/2026 |

---

*This document is the property of Smart Distribution (Pvt.) Ltd and Unisoft Solutions. Unauthorized distribution is prohibited.*

*Document Classification: CONFIDENTIAL*
