# HISTORICAL DATA MIGRATION PROCEDURES
## Smart Distribution ERP Implementation
### MIG-002 | Phase 1: Pre-UAT Requirements

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MIG-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Data Migration Specialist |
| Date | February 04, 2026 |
| Priority | High |
| Related Documents | MIG-001 Master Data Templates, MIG-003 Validation Rules, FND-006 Migration Strategy |
| Review Cycle | Pre-Migration Review |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Historical Data Scope](#2-historical-data-scope)
3. [Source System Inventory](#3-source-system-inventory)
4. [Data Extraction Procedures](#4-data-extraction-procedures)
5. [Data Transformation Procedures](#5-data-transformation-procedures)
6. [Data Loading Procedures](#6-data-loading-procedures)
7. [ETL Pipeline Architecture](#7-etl-pipeline-architecture)
8. [Opening Balance Migration](#8-opening-balance-migration)
9. [Historical Transaction Migration](#9-historical-transaction-migration)
10. [Error Handling and Retry Logic](#10-error-handling-and-retry-logic)
11. [Rollback Procedures](#11-rollback-procedures)
12. [Migration Scripts Reference](#12-migration-scripts-reference)
13. [Testing Procedures](#13-testing-procedures)
14. [Sign-off Requirements](#14-sign-off-requirements)
15. [Appendices](#15-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document defines the detailed procedures for migrating historical data from legacy systems (Excel files, Tally ERP 9) to Odoo 19 Community Edition. It covers opening balances and optional historical transactions for the Smart Distribution ERP implementation.

### 1.2 Migration Objectives

| Objective | Description | Success Criteria |
|-----------|-------------|------------------|
| Opening Balances | Migrate AR, AP, Bank, Inventory | 100% balance match |
| Historical Data | Optional 12-month transaction history | 95% data accuracy |
| Data Integrity | Maintain audit trail | Complete traceability |
| Timeline | Complete within 4-week window | Week 23-26 completion |
| Zero Data Loss | No critical data lost | 100% critical data migrated |

### 1.3 Migration Phases

| Phase | Week | Scope | Priority |
|-------|------|-------|----------|
| Phase 1 | Week 23 | Master Data | Critical |
| Phase 2 | Week 25 | Opening Balances | Critical |
| Phase 3 | Week 26 | Historical Transactions | Optional |

---

## 2. HISTORICAL DATA SCOPE

### 2.1 Data Categories

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    HISTORICAL DATA SCOPE                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   CRITICAL (Must Migrate)                                                │
│   ├── Opening Inventory (as of cutover date)                            │
│   ├── Customer Balances (AR Aging)                                      │
│   ├── Vendor Balances (AP Aging)                                        │
│   ├── Bank Balances (as of cutover date)                                │
│   └── General Ledger Opening Balances                                   │
│                                                                          │
│   HIGH PRIORITY (Recommended)                                            │
│   ├── Open LC Records (in-progress)                                     │
│   ├── Open Purchase Orders                                              │
│   └── Open Sales Orders                                                 │
│                                                                          │
│   OPTIONAL (Phase 3 - Business Decision)                                │
│   ├── Historical Sales Transactions (12 months)                         │
│   ├── Historical Purchase Transactions (12 months)                      │
│   ├── Historical Payment Records (12 months)                            │
│   └── Historical Stock Movements (12 months)                            │
│                                                                          │
│   OUT OF SCOPE                                                           │
│   ├── Documents older than 2 years                                      │
│   ├── Email archives                                                    │
│   └── System logs                                                       │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Data Volume Estimates

| Data Type | Time Period | Est. Records | Est. Size | Priority |
|-----------|-------------|--------------|-----------|----------|
| Opening Inventory | As of cutover | 135+ lines | 100 KB | Critical |
| Customer Balances (AR) | Open invoices | 200+ | 150 KB | Critical |
| Vendor Balances (AP) | Open bills | 100+ | 100 KB | Critical |
| Bank Balances | As of cutover | 5+ accounts | 10 KB | Critical |
| GL Opening Balances | As of FY start | 200+ accounts | 50 KB | Critical |
| Open LCs | In-progress | 10-20 | 50 KB | High |
| Open POs | Pending delivery | 20-30 | 30 KB | High |
| Open SOs | Pending delivery | 30-50 | 40 KB | High |
| Historical Sales | 12 months | ~10,000 | 5 MB | Optional |
| Historical Purchases | 12 months | ~3,000 | 2 MB | Optional |
| Historical Payments | 12 months | ~5,000 | 2 MB | Optional |
| Historical Stock Moves | 12 months | ~50,000 | 20 MB | Optional |

### 2.3 Cutover Date Definition

| Parameter | Value | Notes |
|-----------|-------|-------|
| Financial Year End | June 30, 2026 | Bangladesh FY |
| Cutover Date | July 1, 2026 (or nearest weekend) | Go-live date |
| Opening Balance Date | July 1, 2026 | Day 1 of new system |
| Historical Cutoff | July 1, 2025 | 12 months lookback |
| Transaction Freeze | 72 hours before cutover | No new transactions |

---

## 3. SOURCE SYSTEM INVENTORY

### 3.1 Microsoft Excel Files

| File Name | Purpose | Records | Location | Owner |
|-----------|---------|---------|----------|-------|
| Customer_Master.xlsx | Customer information | 200+ | \\server\data\ | Sales |
| Vendor_Master.xlsx | Supplier information | 100+ | \\server\data\ | Purchase |
| Product_Master.xlsx | Product catalog | 135+ | \\server\data\ | Warehouse |
| Inventory_Stock.xlsx | Current stock levels | 135+ | \\server\data\ | Warehouse |
| Sales_Register_FY26.xlsx | Sales transactions | ~5,000 | \\server\accounts\ | Accounts |
| Purchase_Register_FY26.xlsx | Purchase transactions | ~1,500 | \\server\accounts\ | Accounts |
| LC_Tracker.xlsx | Letter of Credit tracking | 50+ | \\server\import\ | Import |
| AR_Aging.xlsx | Customer outstanding | 200+ | \\server\accounts\ | Accounts |
| AP_Aging.xlsx | Vendor outstanding | 100+ | \\server\accounts\ | Accounts |

### 3.2 Tally ERP 9 Data

| Module | Data Available | Time Period | Export Format | Quality |
|--------|----------------|-------------|---------------|---------|
| General Ledger | Chart of Accounts, GL Entries | 2 years | XML/CSV | High |
| Accounts Receivable | Customer Ledgers, Invoices | 18 months | XML/CSV | High |
| Accounts Payable | Vendor Ledgers, Bills | 18 months | XML/CSV | High |
| Inventory | Stock Items, Movements | 6 months | XML/CSV | Medium |
| Banking | Bank Ledgers, Reconciliation | 2 years | XML/CSV | High |

### 3.3 Tally Export Configuration

```
Tally ERP 9 Export Settings:
─────────────────────────────
Gateway of Tally > Export > Masters
├── Groups: All
├── Ledgers: All
├── Stock Items: All
├── Stock Groups: All
├── Units: All
└── Cost Centres: All

Gateway of Tally > Export > Vouchers
├── Sales: 01-07-2025 to 30-06-2026
├── Purchases: 01-07-2025 to 30-06-2026
├── Receipts: 01-07-2025 to 30-06-2026
├── Payments: 01-07-2025 to 30-06-2026
├── Journals: 01-07-2025 to 30-06-2026
└── Contra: 01-07-2025 to 30-06-2026

Export Format: XML
Character Encoding: Unicode (UTF-8)
```

---

## 4. DATA EXTRACTION PROCEDURES

### 4.1 Excel Data Extraction

#### 4.1.1 Pre-Extraction Checklist

```
[ ] 1. Verify file location and accessibility
[ ] 2. Check file version (latest)
[ ] 3. Backup original files
[ ] 4. Note file last modified date
[ ] 5. Identify sheet names and structure
[ ] 6. Document any password protection
[ ] 7. Check for macros or formulas
[ ] 8. Verify encoding (UTF-8 for Bengali)
```

#### 4.1.2 Excel Extraction Script

```python
# extract_excel.py

import pandas as pd
import os
from datetime import datetime
from typing import Dict, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ExcelExtractor:
    """Extract data from Excel files for migration."""

    def __init__(self, source_dir: str, output_dir: str):
        self.source_dir = source_dir
        self.output_dir = output_dir
        self.extraction_log = []

    def extract_customers(self, file_path: str) -> pd.DataFrame:
        """Extract customer master data."""
        logger.info(f"Extracting customers from {file_path}")

        # Read Excel file
        df = pd.read_excel(
            file_path,
            sheet_name='Customers',
            dtype=str,  # Read all as string to preserve formats
            na_values=['', 'NA', 'N/A', 'NULL']
        )

        # Standardize column names
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

        # Log extraction
        self.extraction_log.append({
            'entity': 'customers',
            'source_file': file_path,
            'records': len(df),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted {len(df)} customer records")
        return df

    def extract_ar_aging(self, file_path: str) -> pd.DataFrame:
        """Extract AR aging report."""
        logger.info(f"Extracting AR aging from {file_path}")

        df = pd.read_excel(
            file_path,
            sheet_name='AR_Aging',
            dtype={
                'customer_code': str,
                'invoice_number': str,
                'invoice_date': str,
                'due_date': str,
                'original_amount': float,
                'outstanding_amount': float
            }
        )

        # Convert date columns
        df['invoice_date'] = pd.to_datetime(df['invoice_date'], format='%d-%m-%Y')
        df['due_date'] = pd.to_datetime(df['due_date'], format='%d-%m-%Y')

        # Calculate aging buckets
        today = datetime.now().date()
        df['days_overdue'] = (pd.to_datetime(today) - df['due_date']).dt.days
        df['aging_bucket'] = df['days_overdue'].apply(self._get_aging_bucket)

        self.extraction_log.append({
            'entity': 'ar_aging',
            'source_file': file_path,
            'records': len(df),
            'total_outstanding': df['outstanding_amount'].sum(),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted {len(df)} AR records, total: {df['outstanding_amount'].sum():,.2f}")
        return df

    def extract_inventory(self, file_path: str) -> pd.DataFrame:
        """Extract opening inventory."""
        logger.info(f"Extracting inventory from {file_path}")

        df = pd.read_excel(
            file_path,
            sheet_name='Stock',
            dtype={
                'product_code': str,
                'location_code': str,
                'lot_number': str,
                'quantity': float,
                'unit_cost': float
            }
        )

        # Parse expiry dates
        if 'expiry_date' in df.columns:
            df['expiry_date'] = pd.to_datetime(df['expiry_date'], format='%d-%m-%Y', errors='coerce')

        # Calculate total value
        df['total_value'] = df['quantity'] * df['unit_cost']

        self.extraction_log.append({
            'entity': 'inventory',
            'source_file': file_path,
            'records': len(df),
            'total_quantity': df['quantity'].sum(),
            'total_value': df['total_value'].sum(),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted {len(df)} inventory lines, value: {df['total_value'].sum():,.2f}")
        return df

    def _get_aging_bucket(self, days: int) -> str:
        """Determine aging bucket based on days overdue."""
        if days <= 0:
            return 'current'
        elif days <= 30:
            return '1-30'
        elif days <= 60:
            return '31-60'
        elif days <= 90:
            return '61-90'
        else:
            return '90+'

    def save_extraction_log(self):
        """Save extraction log to file."""
        log_df = pd.DataFrame(self.extraction_log)
        log_path = os.path.join(self.output_dir, f'extraction_log_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv')
        log_df.to_csv(log_path, index=False)
        logger.info(f"Extraction log saved to {log_path}")


# Usage example
if __name__ == "__main__":
    extractor = ExcelExtractor(
        source_dir=r"\\server\data",
        output_dir=r"C:\migration\extracted"
    )

    # Extract all entities
    customers = extractor.extract_customers(r"\\server\data\Customer_Master.xlsx")
    ar_aging = extractor.extract_ar_aging(r"\\server\accounts\AR_Aging.xlsx")
    inventory = extractor.extract_inventory(r"\\server\data\Inventory_Stock.xlsx")

    # Save to CSV for processing
    customers.to_csv(r"C:\migration\extracted\customers.csv", index=False)
    ar_aging.to_csv(r"C:\migration\extracted\ar_aging.csv", index=False)
    inventory.to_csv(r"C:\migration\extracted\inventory.csv", index=False)

    # Save log
    extractor.save_extraction_log()
```

### 4.2 Tally Data Extraction

#### 4.2.1 Tally ODBC Export Procedure

```
Step 1: Enable ODBC in Tally
──────────────────────────────
1. Open Tally ERP 9
2. Press F12 (Configuration)
3. Go to Advanced Configuration
4. Set "Enable ODBC" to Yes
5. Set Port to 9000 (default)
6. Restart Tally

Step 2: Configure ODBC Connection
──────────────────────────────────
1. Open ODBC Data Sources (64-bit)
2. Add System DSN
3. Select "Tally ODBC" driver
4. Configure:
   - Data Source Name: TallyODBC
   - Server: localhost
   - Port: 9000
   - Company: Smart Distribution

Step 3: Test Connection
───────────────────────
Execute test query:
SELECT $Name, $Parent FROM Ledger WHERE $Parent = "Sundry Debtors"
```

#### 4.2.2 Tally Extraction Script

```python
# extract_tally.py

import pyodbc
import pandas as pd
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TallyExtractor:
    """Extract data from Tally ERP 9 via ODBC."""

    def __init__(self, dsn: str = 'TallyODBC'):
        self.dsn = dsn
        self.conn = None
        self.extraction_log = []

    def connect(self):
        """Establish ODBC connection to Tally."""
        try:
            self.conn = pyodbc.connect(f'DSN={self.dsn}')
            logger.info("Connected to Tally via ODBC")
        except Exception as e:
            logger.error(f"Failed to connect to Tally: {e}")
            raise

    def disconnect(self):
        """Close ODBC connection."""
        if self.conn:
            self.conn.close()
            logger.info("Disconnected from Tally")

    def extract_ledgers(self, parent_group: str = None) -> pd.DataFrame:
        """Extract ledger masters from Tally."""
        logger.info(f"Extracting ledgers (parent: {parent_group})")

        query = """
        SELECT
            $Name as ledger_name,
            $Parent as parent_group,
            $OpeningBalance as opening_balance,
            $ClosingBalance as closing_balance,
            $Address as address,
            $Email as email,
            $Phone as phone,
            $PANITNo as tin_number
        FROM Ledger
        """

        if parent_group:
            query += f" WHERE $Parent = '{parent_group}'"

        df = pd.read_sql(query, self.conn)

        self.extraction_log.append({
            'entity': 'ledgers',
            'parent': parent_group,
            'records': len(df),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted {len(df)} ledgers")
        return df

    def extract_vouchers(self, voucher_type: str, from_date: str, to_date: str) -> pd.DataFrame:
        """Extract vouchers from Tally."""
        logger.info(f"Extracting {voucher_type} vouchers from {from_date} to {to_date}")

        query = f"""
        SELECT
            $VoucherNumber as voucher_number,
            $Date as voucher_date,
            $VoucherTypeName as voucher_type,
            $PartyLedgerName as party_name,
            $Amount as amount,
            $Narration as narration
        FROM Voucher
        WHERE $VoucherTypeName = '{voucher_type}'
        AND $Date >= '{from_date}'
        AND $Date <= '{to_date}'
        """

        df = pd.read_sql(query, self.conn)

        # Convert date format
        df['voucher_date'] = pd.to_datetime(df['voucher_date'], format='%d-%b-%Y')

        self.extraction_log.append({
            'entity': f'vouchers_{voucher_type.lower()}',
            'from_date': from_date,
            'to_date': to_date,
            'records': len(df),
            'total_amount': df['amount'].sum() if 'amount' in df.columns else 0,
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted {len(df)} {voucher_type} vouchers")
        return df

    def extract_stock_items(self) -> pd.DataFrame:
        """Extract stock item masters."""
        logger.info("Extracting stock items")

        query = """
        SELECT
            $Name as item_name,
            $Parent as stock_group,
            $BaseUnits as uom,
            $OpeningBalance as opening_qty,
            $OpeningRate as opening_rate,
            $OpeningValue as opening_value,
            $ClosingBalance as closing_qty,
            $ClosingRate as closing_rate,
            $ClosingValue as closing_value
        FROM StockItem
        """

        df = pd.read_sql(query, self.conn)

        self.extraction_log.append({
            'entity': 'stock_items',
            'records': len(df),
            'total_opening_value': df['opening_value'].sum() if 'opening_value' in df.columns else 0,
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted {len(df)} stock items")
        return df

    def extract_trial_balance(self, as_of_date: str) -> pd.DataFrame:
        """Extract trial balance as of date."""
        logger.info(f"Extracting trial balance as of {as_of_date}")

        query = f"""
        SELECT
            $Name as account_name,
            $Parent as account_group,
            $ClosingBalance as balance
        FROM Ledger
        WHERE $ClosingBalance != 0
        """

        df = pd.read_sql(query, self.conn)

        # Classify debit/credit
        df['debit'] = df['balance'].apply(lambda x: x if x > 0 else 0)
        df['credit'] = df['balance'].apply(lambda x: abs(x) if x < 0 else 0)

        self.extraction_log.append({
            'entity': 'trial_balance',
            'as_of_date': as_of_date,
            'records': len(df),
            'total_debit': df['debit'].sum(),
            'total_credit': df['credit'].sum(),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Extracted trial balance: Debit={df['debit'].sum():,.2f}, Credit={df['credit'].sum():,.2f}")
        return df


# Usage example
if __name__ == "__main__":
    extractor = TallyExtractor('TallyODBC')

    try:
        extractor.connect()

        # Extract masters
        customers = extractor.extract_ledgers('Sundry Debtors')
        vendors = extractor.extract_ledgers('Sundry Creditors')
        stock_items = extractor.extract_stock_items()

        # Extract vouchers for last fiscal year
        sales = extractor.extract_vouchers('Sales', '01-Jul-2025', '30-Jun-2026')
        purchases = extractor.extract_vouchers('Purchase', '01-Jul-2025', '30-Jun-2026')
        receipts = extractor.extract_vouchers('Receipt', '01-Jul-2025', '30-Jun-2026')
        payments = extractor.extract_vouchers('Payment', '01-Jul-2025', '30-Jun-2026')

        # Extract trial balance
        trial_balance = extractor.extract_trial_balance('30-Jun-2026')

        # Save to CSV
        customers.to_csv(r"C:\migration\tally\customers.csv", index=False)
        vendors.to_csv(r"C:\migration\tally\vendors.csv", index=False)
        stock_items.to_csv(r"C:\migration\tally\stock_items.csv", index=False)
        sales.to_csv(r"C:\migration\tally\sales.csv", index=False)
        purchases.to_csv(r"C:\migration\tally\purchases.csv", index=False)
        trial_balance.to_csv(r"C:\migration\tally\trial_balance.csv", index=False)

    finally:
        extractor.disconnect()
```

---

## 5. DATA TRANSFORMATION PROCEDURES

### 5.1 Transformation Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    DATA TRANSFORMATION PIPELINE                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   RAW DATA              CLEANSING              MAPPING              LOAD │
│   ─────────             ────────               ───────              ──── │
│                                                                          │
│   Excel/Tally     →     Standardize     →     Odoo Fields     →    API  │
│   Formats               Formats               Mapping              Load  │
│                                                                          │
│   ┌─────────┐         ┌─────────────┐       ┌───────────┐       ┌─────┐ │
│   │ Extract │    →    │ - Trim      │   →   │ - Field   │   →   │JSON │ │
│   │ CSV/XML │         │ - Normalize │       │   mapping │       │ RPC │ │
│   │ Files   │         │ - Validate  │       │ - FK      │       │ API │ │
│   │         │         │ - Dedupe    │       │   lookup  │       │     │ │
│   └─────────┘         └─────────────┘       └───────────┘       └─────┘ │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Data Cleansing Rules

#### 5.2.1 Text Field Cleansing

| Rule | Description | Implementation |
|------|-------------|----------------|
| Trim | Remove leading/trailing spaces | `value.strip()` |
| Normalize Case | Standardize capitalization | `value.title()` for names |
| Remove Special | Remove invalid characters | `re.sub(r'[^\w\s\-]', '', value)` |
| Empty to Null | Convert empty strings | `None if value == '' else value` |
| Unicode | Handle Bengali characters | `value.encode('utf-8')` |

#### 5.2.2 Numeric Field Cleansing

| Rule | Description | Implementation |
|------|-------------|----------------|
| Remove Commas | Remove thousand separators | `value.replace(',', '')` |
| Decimal Format | Standardize decimal | `round(float(value), 4)` |
| Currency Symbol | Remove BDT/$ symbols | `re.sub(r'[^\d.]', '', value)` |
| Negative Format | Handle (123) format | `value.replace('(', '-').replace(')', '')` |

#### 5.2.3 Date Field Cleansing

| Source Format | Target Format | Implementation |
|---------------|---------------|----------------|
| DD-MM-YYYY | YYYY-MM-DD | `datetime.strptime(v, '%d-%m-%Y').strftime('%Y-%m-%d')` |
| DD/MM/YYYY | YYYY-MM-DD | `datetime.strptime(v, '%d/%m/%Y').strftime('%Y-%m-%d')` |
| DD-MMM-YYYY | YYYY-MM-DD | `datetime.strptime(v, '%d-%b-%Y').strftime('%Y-%m-%d')` |
| Excel Serial | YYYY-MM-DD | `datetime(1899,12,30) + timedelta(days=int(v))` |

### 5.3 Field Mapping Procedures

#### 5.3.1 Customer Field Mapping

| Source Field (Excel/Tally) | Target Field (Odoo) | Transformation |
|----------------------------|---------------------|----------------|
| Customer Code | ref | Prefix 'CUST-' if not present |
| Customer Name | name | Title case |
| Contact Person | x_sd_contact_person | As-is |
| Address | street | First line |
| Address Line 2 | street2 | Second line |
| City | city | Title case |
| Phone | phone | Format as +880-X-XXXXXXXX |
| Mobile | mobile | Format as 01XXXXXXXXX |
| Email | email | Lowercase |
| TIN | x_sd_tin | Remove dashes, validate 12 digits |
| BIN | x_sd_bin | Remove dashes, validate 13/17 digits |
| Credit Limit | credit_limit | Convert to float |
| Payment Terms | property_payment_term_id | Lookup ID by name |
| Area | x_sd_area | As-is |
| Block | x_sd_block | As-is |

#### 5.3.2 Opening Balance Mapping

| Source Field | Target Field | Transformation |
|--------------|--------------|----------------|
| Customer Code | partner_id | Lookup customer ID |
| Invoice Number | ref | Prefix 'OPEN-' for opening |
| Invoice Date | invoice_date | Convert to YYYY-MM-DD |
| Due Date | invoice_date_due | Convert to YYYY-MM-DD |
| Outstanding Amount | amount_total | As-is (positive for AR) |
| Currency | currency_id | Lookup currency ID |

### 5.4 Transformation Script

```python
# transform_data.py

import pandas as pd
import re
from datetime import datetime
from typing import Dict, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataTransformer:
    """Transform extracted data for Odoo import."""

    def __init__(self, mapping_config: Dict):
        self.mapping = mapping_config
        self.transform_log = []

    def transform_customers(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform customer data for Odoo."""
        logger.info("Transforming customer data")

        result = pd.DataFrame()

        # Direct mappings
        result['ref'] = df['customer_code'].apply(
            lambda x: f"CUST-{x}" if not str(x).startswith('CUST-') else x
        )
        result['name'] = df['customer_name'].str.strip().str.title()
        result['is_company'] = df['is_company'].apply(
            lambda x: True if str(x).upper() in ['TRUE', 'YES', '1'] else False
        )

        # Contact fields
        result['x_sd_contact_person'] = df['contact_person'].str.strip()
        result['street'] = df['street'].str.strip()
        result['street2'] = df.get('street2', '').fillna('').str.strip()
        result['city'] = df['city'].str.strip().str.title()
        result['zip'] = df.get('zip_code', '').fillna('').str.strip()

        # Phone normalization
        result['phone'] = df['phone'].apply(self._normalize_phone)
        result['mobile'] = df['mobile'].apply(self._normalize_mobile)
        result['email'] = df['email'].str.lower().str.strip()

        # Bangladesh-specific fields
        result['x_sd_tin'] = df['tin_number'].apply(self._normalize_tin)
        result['x_sd_bin'] = df['bin_number'].apply(self._normalize_bin)

        # Financial fields
        result['credit_limit'] = df['credit_limit'].apply(
            lambda x: float(str(x).replace(',', '')) if pd.notna(x) else 0
        )

        # Territory fields
        result['x_sd_area'] = df['area'].str.strip()
        result['x_sd_block'] = df['block'].str.strip()

        # Customer type
        result['x_sd_customer_type'] = df['customer_type'].str.lower().str.strip()

        # Reference fields (to be looked up during load)
        result['_payment_terms_name'] = df['payment_terms'].str.strip()
        result['_country_name'] = df.get('country', 'Bangladesh').fillna('Bangladesh')
        result['_state_name'] = df.get('state_division', '').fillna('')

        # Defaults
        result['customer_rank'] = 1
        result['active'] = True
        result['lang'] = 'en_US'

        self.transform_log.append({
            'entity': 'customers',
            'input_records': len(df),
            'output_records': len(result),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Transformed {len(result)} customer records")
        return result

    def transform_ar_opening(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform AR opening balances."""
        logger.info("Transforming AR opening balances")

        result = pd.DataFrame()

        result['_partner_ref'] = df['customer_code']
        result['ref'] = df['invoice_number'].apply(
            lambda x: f"OPEN-{x}" if not str(x).startswith('OPEN-') else x
        )
        result['invoice_date'] = df['invoice_date'].apply(self._format_date)
        result['invoice_date_due'] = df['due_date'].apply(self._format_date)
        result['amount_total'] = df['outstanding_amount'].apply(
            lambda x: float(str(x).replace(',', '')) if pd.notna(x) else 0
        )
        result['_currency_name'] = df.get('currency', 'BDT').fillna('BDT')
        result['move_type'] = 'out_invoice'
        result['narration'] = 'Opening balance migration'

        self.transform_log.append({
            'entity': 'ar_opening',
            'input_records': len(df),
            'output_records': len(result),
            'total_amount': result['amount_total'].sum(),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Transformed {len(result)} AR opening records, total: {result['amount_total'].sum():,.2f}")
        return result

    def transform_opening_stock(self, df: pd.DataFrame) -> pd.DataFrame:
        """Transform opening inventory."""
        logger.info("Transforming opening inventory")

        result = pd.DataFrame()

        result['_product_code'] = df['product_code'].str.strip()
        result['_location_code'] = df['location_code'].str.strip()
        result['lot_name'] = df['lot_number'].str.strip()
        result['expiration_date'] = df['expiry_date'].apply(
            lambda x: self._format_date(x) if pd.notna(x) else None
        )
        result['quantity'] = df['quantity'].apply(
            lambda x: float(str(x).replace(',', '')) if pd.notna(x) else 0
        )
        result['_unit_cost'] = df['unit_cost'].apply(
            lambda x: float(str(x).replace(',', '')) if pd.notna(x) else 0
        )

        self.transform_log.append({
            'entity': 'opening_stock',
            'input_records': len(df),
            'output_records': len(result),
            'total_quantity': result['quantity'].sum(),
            'total_value': (result['quantity'] * result['_unit_cost']).sum(),
            'timestamp': datetime.now().isoformat()
        })

        logger.info(f"Transformed {len(result)} stock lines")
        return result

    def _normalize_phone(self, phone: str) -> str:
        """Normalize Bangladesh phone number."""
        if pd.isna(phone) or not phone:
            return ''
        phone = re.sub(r'[^\d+]', '', str(phone))
        if phone.startswith('880'):
            phone = '+' + phone
        elif phone.startswith('0'):
            phone = '+880' + phone[1:]
        return phone

    def _normalize_mobile(self, mobile: str) -> str:
        """Normalize Bangladesh mobile number."""
        if pd.isna(mobile) or not mobile:
            return ''
        mobile = re.sub(r'[^\d]', '', str(mobile))
        if mobile.startswith('880'):
            mobile = '0' + mobile[3:]
        elif not mobile.startswith('0'):
            mobile = '0' + mobile
        return mobile[:11]  # Max 11 digits

    def _normalize_tin(self, tin: str) -> str:
        """Normalize TIN to 12 digits."""
        if pd.isna(tin) or not tin:
            return ''
        tin = re.sub(r'[^\d]', '', str(tin))
        return tin if len(tin) == 12 else ''

    def _normalize_bin(self, bin_num: str) -> str:
        """Normalize BIN to 13 or 17 digits."""
        if pd.isna(bin_num) or not bin_num:
            return ''
        bin_num = re.sub(r'[^\d]', '', str(bin_num))
        return bin_num if len(bin_num) in [13, 17] else ''

    def _format_date(self, date_val) -> str:
        """Format date to YYYY-MM-DD."""
        if pd.isna(date_val):
            return None
        if isinstance(date_val, datetime):
            return date_val.strftime('%Y-%m-%d')
        if isinstance(date_val, str):
            for fmt in ['%d-%m-%Y', '%d/%m/%Y', '%d-%b-%Y', '%Y-%m-%d']:
                try:
                    return datetime.strptime(date_val, fmt).strftime('%Y-%m-%d')
                except ValueError:
                    continue
        return None
```

---

## 6. DATA LOADING PROCEDURES

### 6.1 Loading Overview

Data is loaded into Odoo using the XML-RPC API (recommended) or direct PostgreSQL insert (performance).

### 6.2 Odoo XML-RPC API Loading

```python
# load_odoo.py

import xmlrpc.client
import logging
from typing import Dict, List, Optional
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OdooLoader:
    """Load data into Odoo via XML-RPC API."""

    def __init__(self, url: str, db: str, username: str, password: str):
        self.url = url
        self.db = db
        self.username = username
        self.password = password
        self.uid = None
        self.models = None
        self.load_log = []

        # Caches for lookups
        self._country_cache = {}
        self._state_cache = {}
        self._currency_cache = {}
        self._partner_cache = {}
        self._product_cache = {}
        self._location_cache = {}
        self._payment_terms_cache = {}

    def connect(self):
        """Authenticate and establish connection."""
        common = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/common')
        self.uid = common.authenticate(self.db, self.username, self.password, {})

        if not self.uid:
            raise Exception("Authentication failed")

        self.models = xmlrpc.client.ServerProxy(f'{self.url}/xmlrpc/2/object')
        logger.info(f"Connected to Odoo as UID {self.uid}")

        # Pre-load caches
        self._load_caches()

    def _load_caches(self):
        """Pre-load lookup caches for performance."""
        logger.info("Loading lookup caches...")

        # Countries
        countries = self.models.execute_kw(
            self.db, self.uid, self.password,
            'res.country', 'search_read',
            [[]], {'fields': ['id', 'name', 'code']}
        )
        self._country_cache = {c['name']: c['id'] for c in countries}
        self._country_cache.update({c['code']: c['id'] for c in countries})

        # Currencies
        currencies = self.models.execute_kw(
            self.db, self.uid, self.password,
            'res.currency', 'search_read',
            [[]], {'fields': ['id', 'name']}
        )
        self._currency_cache = {c['name']: c['id'] for c in currencies}

        # Payment terms
        terms = self.models.execute_kw(
            self.db, self.uid, self.password,
            'account.payment.term', 'search_read',
            [[]], {'fields': ['id', 'name']}
        )
        self._payment_terms_cache = {t['name']: t['id'] for t in terms}

        logger.info(f"Loaded caches: {len(self._country_cache)} countries, {len(self._currency_cache)} currencies")

    def load_customers(self, data: List[Dict], batch_size: int = 50) -> Dict:
        """Load customer records."""
        logger.info(f"Loading {len(data)} customers")

        success = 0
        failed = 0
        errors = []

        for i in range(0, len(data), batch_size):
            batch = data[i:i+batch_size]

            for record in batch:
                try:
                    # Resolve lookups
                    vals = {
                        'ref': record['ref'],
                        'name': record['name'],
                        'is_company': record.get('is_company', True),
                        'customer_rank': 1,
                        'street': record.get('street'),
                        'street2': record.get('street2'),
                        'city': record.get('city'),
                        'zip': record.get('zip'),
                        'phone': record.get('phone'),
                        'mobile': record.get('mobile'),
                        'email': record.get('email'),
                        'credit_limit': record.get('credit_limit', 0),
                        'x_sd_tin': record.get('x_sd_tin'),
                        'x_sd_bin': record.get('x_sd_bin'),
                        'x_sd_area': record.get('x_sd_area'),
                        'x_sd_block': record.get('x_sd_block'),
                        'x_sd_customer_type': record.get('x_sd_customer_type'),
                        'x_sd_contact_person': record.get('x_sd_contact_person'),
                        'active': True,
                    }

                    # Lookup country
                    country_name = record.get('_country_name', 'Bangladesh')
                    if country_name in self._country_cache:
                        vals['country_id'] = self._country_cache[country_name]

                    # Lookup payment terms
                    terms_name = record.get('_payment_terms_name')
                    if terms_name and terms_name in self._payment_terms_cache:
                        vals['property_payment_term_id'] = self._payment_terms_cache[terms_name]

                    # Create record
                    partner_id = self.models.execute_kw(
                        self.db, self.uid, self.password,
                        'res.partner', 'create',
                        [vals]
                    )

                    # Cache the new partner
                    self._partner_cache[record['ref']] = partner_id
                    success += 1

                except Exception as e:
                    failed += 1
                    errors.append({
                        'ref': record.get('ref'),
                        'error': str(e)
                    })
                    logger.error(f"Failed to load customer {record.get('ref')}: {e}")

            logger.info(f"Processed batch {i//batch_size + 1}: {success} success, {failed} failed")

        result = {
            'entity': 'customers',
            'total': len(data),
            'success': success,
            'failed': failed,
            'errors': errors,
            'timestamp': datetime.now().isoformat()
        }

        self.load_log.append(result)
        logger.info(f"Customer loading complete: {success} success, {failed} failed")
        return result

    def load_ar_opening(self, data: List[Dict]) -> Dict:
        """Load AR opening balances as open invoices."""
        logger.info(f"Loading {len(data)} AR opening records")

        success = 0
        failed = 0
        errors = []

        for record in data:
            try:
                # Lookup partner
                partner_ref = record.get('_partner_ref')
                partner_id = self._get_partner_id(partner_ref)

                if not partner_id:
                    raise Exception(f"Partner not found: {partner_ref}")

                # Lookup currency
                currency_name = record.get('_currency_name', 'BDT')
                currency_id = self._currency_cache.get(currency_name)

                # Create invoice
                invoice_vals = {
                    'move_type': 'out_invoice',
                    'partner_id': partner_id,
                    'ref': record['ref'],
                    'invoice_date': record['invoice_date'],
                    'invoice_date_due': record['invoice_date_due'],
                    'currency_id': currency_id,
                    'narration': record.get('narration', 'Opening balance'),
                    'invoice_line_ids': [(0, 0, {
                        'name': 'Opening Balance',
                        'quantity': 1,
                        'price_unit': record['amount_total'],
                    })]
                }

                invoice_id = self.models.execute_kw(
                    self.db, self.uid, self.password,
                    'account.move', 'create',
                    [invoice_vals]
                )

                # Post the invoice
                self.models.execute_kw(
                    self.db, self.uid, self.password,
                    'account.move', 'action_post',
                    [[invoice_id]]
                )

                success += 1

            except Exception as e:
                failed += 1
                errors.append({
                    'ref': record.get('ref'),
                    'error': str(e)
                })
                logger.error(f"Failed to load AR opening {record.get('ref')}: {e}")

        result = {
            'entity': 'ar_opening',
            'total': len(data),
            'success': success,
            'failed': failed,
            'errors': errors,
            'timestamp': datetime.now().isoformat()
        }

        self.load_log.append(result)
        logger.info(f"AR opening loading complete: {success} success, {failed} failed")
        return result

    def load_opening_stock(self, data: List[Dict]) -> Dict:
        """Load opening inventory via inventory adjustment."""
        logger.info(f"Loading {len(data)} opening stock lines")

        # Create inventory adjustment
        inventory_vals = {
            'name': f'Opening Stock Migration {datetime.now().strftime("%Y-%m-%d")}',
        }

        inventory_id = self.models.execute_kw(
            self.db, self.uid, self.password,
            'stock.inventory', 'create',
            [inventory_vals]
        )

        success = 0
        failed = 0
        errors = []

        for record in data:
            try:
                # Lookup product
                product_code = record.get('_product_code')
                product_id = self._get_product_id(product_code)

                if not product_id:
                    raise Exception(f"Product not found: {product_code}")

                # Lookup location
                location_code = record.get('_location_code')
                location_id = self._get_location_id(location_code)

                if not location_id:
                    raise Exception(f"Location not found: {location_code}")

                # Create or get lot
                lot_id = None
                if record.get('lot_name'):
                    lot_id = self._get_or_create_lot(
                        record['lot_name'],
                        product_id,
                        record.get('expiration_date')
                    )

                # Create inventory line
                line_vals = {
                    'inventory_id': inventory_id,
                    'product_id': product_id,
                    'location_id': location_id,
                    'product_qty': record['quantity'],
                    'prod_lot_id': lot_id,
                }

                self.models.execute_kw(
                    self.db, self.uid, self.password,
                    'stock.inventory.line', 'create',
                    [line_vals]
                )

                success += 1

            except Exception as e:
                failed += 1
                errors.append({
                    'product': record.get('_product_code'),
                    'error': str(e)
                })
                logger.error(f"Failed to load stock line {record.get('_product_code')}: {e}")

        # Validate and apply inventory
        if success > 0:
            self.models.execute_kw(
                self.db, self.uid, self.password,
                'stock.inventory', 'action_validate',
                [[inventory_id]]
            )
            logger.info(f"Inventory adjustment {inventory_id} validated")

        result = {
            'entity': 'opening_stock',
            'inventory_id': inventory_id,
            'total': len(data),
            'success': success,
            'failed': failed,
            'errors': errors,
            'timestamp': datetime.now().isoformat()
        }

        self.load_log.append(result)
        logger.info(f"Opening stock loading complete: {success} success, {failed} failed")
        return result

    def _get_partner_id(self, ref: str) -> Optional[int]:
        """Get partner ID by reference."""
        if ref in self._partner_cache:
            return self._partner_cache[ref]

        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'res.partner', 'search',
            [[['ref', '=', ref]]]
        )
        if result:
            self._partner_cache[ref] = result[0]
            return result[0]
        return None

    def _get_product_id(self, code: str) -> Optional[int]:
        """Get product ID by SKU code."""
        if code in self._product_cache:
            return self._product_cache[code]

        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'product.product', 'search',
            [[['default_code', '=', code]]]
        )
        if result:
            self._product_cache[code] = result[0]
            return result[0]
        return None

    def _get_location_id(self, code: str) -> Optional[int]:
        """Get location ID by barcode."""
        if code in self._location_cache:
            return self._location_cache[code]

        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'stock.location', 'search',
            [[['barcode', '=', code]]]
        )
        if result:
            self._location_cache[code] = result[0]
            return result[0]
        return None

    def _get_or_create_lot(self, lot_name: str, product_id: int, expiry_date: str = None) -> int:
        """Get or create stock lot."""
        # Search for existing lot
        result = self.models.execute_kw(
            self.db, self.uid, self.password,
            'stock.lot', 'search',
            [[['name', '=', lot_name], ['product_id', '=', product_id]]]
        )

        if result:
            return result[0]

        # Create new lot
        lot_vals = {
            'name': lot_name,
            'product_id': product_id,
        }
        if expiry_date:
            lot_vals['expiration_date'] = expiry_date

        return self.models.execute_kw(
            self.db, self.uid, self.password,
            'stock.lot', 'create',
            [lot_vals]
        )
```

---

## 7. ETL PIPELINE ARCHITECTURE

### 7.1 Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    ETL PIPELINE ARCHITECTURE                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌───────┐ │
│   │ SOURCE  │ →  │ EXTRACT │ →  │TRANSFORM│ →  │  LOAD   │ →  │VALIDATE│ │
│   │  DATA   │    │  LAYER  │    │  LAYER  │    │  LAYER  │    │ LAYER │ │
│   └─────────┘    └─────────┘    └─────────┘    └─────────┘    └───────┘ │
│                                                                          │
│   Excel          Python         Python         Odoo          SQL        │
│   Tally          Pandas         Pandas         XML-RPC       Queries    │
│   CSV            ExcelReader    Transformers   API           Reports    │
│                                                                          │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │                    ORCHESTRATION LAYER                           │   │
│   │                                                                   │   │
│   │   ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │   │
│   │   │  Config  │  │  Logger  │  │  Monitor │  │  Retry   │        │   │
│   │   │  Manager │  │  Service │  │  Service │  │  Handler │        │   │
│   │   └──────────┘  └──────────┘  └──────────┘  └──────────┘        │   │
│   │                                                                   │   │
│   └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 7.2 Pipeline Configuration

```yaml
# etl_config.yaml

pipeline:
  name: smart_distribution_migration
  version: 1.0
  environment: production

source:
  excel:
    base_path: "\\\\server\\data"
    encoding: utf-8
  tally:
    dsn: TallyODBC
    company: "Smart Distribution"

target:
  odoo:
    url: "http://localhost:8069"
    database: smart_distribution_prod
    username: admin
    # password in environment variable: ODOO_PASSWORD

entities:
  - name: customers
    source_type: excel
    source_file: Customer_Master.xlsx
    template: TPL-001
    priority: 1
    batch_size: 50

  - name: vendors
    source_type: excel
    source_file: Vendor_Master.xlsx
    template: TPL-002
    priority: 1
    batch_size: 50

  - name: products
    source_type: excel
    source_file: Product_Master.xlsx
    template: TPL-003
    priority: 1
    batch_size: 100

  - name: opening_stock
    source_type: excel
    source_file: Inventory_Stock.xlsx
    template: TPL-007
    priority: 2
    batch_size: 100

  - name: ar_opening
    source_type: excel
    source_file: AR_Aging.xlsx
    template: TPL-008
    priority: 2
    batch_size: 50

  - name: ap_opening
    source_type: excel
    source_file: AP_Aging.xlsx
    template: TPL-009
    priority: 2
    batch_size: 50

retry:
  max_attempts: 3
  delay_seconds: 5
  exponential_backoff: true

logging:
  level: INFO
  file: migration.log
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
```

### 7.3 Pipeline Execution Script

```python
# run_migration.py

import yaml
import logging
from datetime import datetime
from extract_excel import ExcelExtractor
from extract_tally import TallyExtractor
from transform_data import DataTransformer
from load_odoo import OdooLoader
from validate_migration import MigrationValidator

def run_migration(config_file: str):
    """Execute complete migration pipeline."""

    # Load configuration
    with open(config_file, 'r') as f:
        config = yaml.safe_load(f)

    # Setup logging
    logging.basicConfig(
        level=getattr(logging, config['logging']['level']),
        filename=config['logging']['file'],
        format=config['logging']['format']
    )
    logger = logging.getLogger('migration')

    logger.info(f"Starting migration: {config['pipeline']['name']}")
    start_time = datetime.now()

    try:
        # Initialize components
        excel_extractor = ExcelExtractor(
            source_dir=config['source']['excel']['base_path'],
            output_dir='./extracted'
        )

        transformer = DataTransformer(config)

        loader = OdooLoader(
            url=config['target']['odoo']['url'],
            db=config['target']['odoo']['database'],
            username=config['target']['odoo']['username'],
            password=os.environ.get('ODOO_PASSWORD')
        )
        loader.connect()

        validator = MigrationValidator(loader.models, loader.db, loader.uid, loader.password)

        # Process each entity by priority
        entities = sorted(config['entities'], key=lambda x: x['priority'])

        for entity_config in entities:
            entity_name = entity_config['name']
            logger.info(f"Processing entity: {entity_name}")

            # Extract
            if entity_config['source_type'] == 'excel':
                source_file = f"{config['source']['excel']['base_path']}\\{entity_config['source_file']}"
                raw_data = excel_extractor.extract_generic(source_file, entity_name)
            else:
                # Tally extraction
                pass

            # Transform
            transform_method = getattr(transformer, f'transform_{entity_name}', None)
            if transform_method:
                transformed_data = transform_method(raw_data)
            else:
                logger.warning(f"No transform method for {entity_name}, using raw data")
                transformed_data = raw_data

            # Load
            load_method = getattr(loader, f'load_{entity_name}', None)
            if load_method:
                result = load_method(
                    transformed_data.to_dict('records'),
                    batch_size=entity_config.get('batch_size', 50)
                )
                logger.info(f"{entity_name}: {result['success']} loaded, {result['failed']} failed")
            else:
                logger.error(f"No load method for {entity_name}")

        # Run validation
        logger.info("Running post-load validation...")
        validation_result = validator.run_full_validation()

        # Generate report
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        report = {
            'pipeline': config['pipeline']['name'],
            'start_time': start_time.isoformat(),
            'end_time': end_time.isoformat(),
            'duration_seconds': duration,
            'entities_processed': len(entities),
            'validation_result': validation_result,
            'status': 'SUCCESS' if validation_result['passed'] else 'COMPLETED_WITH_ERRORS'
        }

        logger.info(f"Migration completed in {duration:.2f} seconds")
        return report

    except Exception as e:
        logger.error(f"Migration failed: {e}")
        raise


if __name__ == "__main__":
    import sys
    config_file = sys.argv[1] if len(sys.argv) > 1 else 'etl_config.yaml'
    result = run_migration(config_file)
    print(f"Migration status: {result['status']}")
```

---

## 8. OPENING BALANCE MIGRATION

### 8.1 Opening Balance Checklist

```
OPENING BALANCE MIGRATION CHECKLIST
====================================

Pre-Migration (Week 24):
[ ] 1. Confirm cutover date (Opening balance date)
[ ] 2. Freeze transactions in source systems
[ ] 3. Run final reconciliation in source systems
[ ] 4. Export trial balance from Tally
[ ] 5. Export AR aging from source
[ ] 6. Export AP aging from source
[ ] 7. Complete physical stock count
[ ] 8. Reconcile bank statements
[ ] 9. Obtain sign-off from Finance Director

Migration Execution (Week 25):
[ ] 1. Import GL opening balances
[ ] 2. Import AR opening (customer invoices)
[ ] 3. Import AP opening (vendor bills)
[ ] 4. Import bank opening balances
[ ] 5. Import opening inventory
[ ] 6. Run trial balance validation
[ ] 7. Run subledger reconciliation
[ ] 8. Generate variance report

Post-Migration (Week 26):
[ ] 1. Review all variances
[ ] 2. Make correcting entries if needed
[ ] 3. Obtain final sign-off
[ ] 4. Archive source data
```

### 8.2 GL Opening Balance Procedure

```
GL OPENING BALANCE PROCEDURE
============================

Step 1: Extract Trial Balance from Tally
────────────────────────────────────────
1. In Tally, go to Gateway of Tally > Display > Trial Balance
2. Set date to cutover date (e.g., 30-Jun-2026)
3. Export to Excel/CSV

Step 2: Map Accounts to Odoo Chart of Accounts
──────────────────────────────────────────────
1. Open Tally trial balance export
2. Map each Tally account to Odoo account code
3. Handle accounts with no direct mapping:
   - Create new account in Odoo if needed
   - Or map to closest equivalent
4. Document all mappings

Step 3: Prepare Opening Balance Journal Entry
─────────────────────────────────────────────
1. Create journal entry dated Opening Balance Date
2. For each account:
   - Debit balance → Debit entry
   - Credit balance → Credit entry
3. Use "Opening Balance" journal type
4. Reference: "OPEN-YYYY" (e.g., OPEN-2026)

Step 4: Import via Odoo
───────────────────────
1. Go to Accounting > Journal Entries
2. Create new entry:
   - Journal: Opening Balance
   - Date: Cutover date
   - Reference: OPEN-2026
3. Add all lines from prepared data
4. Validate entry (must balance)
5. Post entry

Step 5: Validate
────────────────
1. Generate trial balance in Odoo
2. Compare with source trial balance
3. Investigate any variances
4. Document and resolve
```

### 8.3 AR Opening Balance Procedure

```
AR OPENING BALANCE PROCEDURE
============================

Step 1: Extract AR Aging
────────────────────────
1. Export AR aging report from source
2. Fields needed:
   - Customer code
   - Invoice number
   - Invoice date
   - Due date
   - Outstanding amount
   - Currency

Step 2: Validate Customer Exists
────────────────────────────────
1. Match customer codes to migrated customers
2. Create missing customers if any
3. Document any unmatched

Step 3: Create Opening Invoices
───────────────────────────────
For each outstanding invoice:
1. Create customer invoice in Odoo
2. Set:
   - Invoice Date: Original invoice date
   - Due Date: Original due date
   - Reference: OPEN-{original_invoice_number}
   - Line: "Opening Balance" for full amount
3. Post invoice

Step 4: Reconcile
─────────────────
1. Compare total AR in Odoo vs source
2. Reconcile AR subledger to AR control account
3. Document any variances
```

---

## 9. HISTORICAL TRANSACTION MIGRATION

### 9.1 Decision Matrix

| Factor | Migrate | Don't Migrate |
|--------|---------|---------------|
| Historical reporting needed | Yes | No |
| Audit requirements | Yes | No |
| System performance impact | Low | High |
| Business continuity | Required | Not required |
| Time available | Sufficient | Limited |
| Data quality | High | Low |

### 9.2 Historical Transaction Scope

| Transaction Type | Recommended | Optional | Not Recommended |
|------------------|-------------|----------|-----------------|
| Sales Orders (Open) | Yes | - | - |
| Sales Orders (Closed) | - | Yes | - |
| Purchase Orders (Open) | Yes | - | - |
| Purchase Orders (Closed) | - | Yes | - |
| LC Records (Open) | Yes | - | - |
| LC Records (Closed) | - | - | Yes |
| Stock Movements | - | - | Yes |
| Journal Entries | - | Yes | - |

### 9.3 Historical Sales Migration

```python
# migrate_historical_sales.py

def migrate_sales_orders(sales_data: List[Dict], loader: OdooLoader) -> Dict:
    """Migrate historical sales orders."""

    success = 0
    failed = 0
    errors = []

    for order in sales_data:
        try:
            # Lookup customer
            partner_id = loader._get_partner_id(order['customer_code'])

            if not partner_id:
                raise Exception(f"Customer not found: {order['customer_code']}")

            # Create sales order
            order_vals = {
                'name': f"HIST-{order['order_number']}",
                'partner_id': partner_id,
                'date_order': order['order_date'],
                'state': 'sale',  # Historical orders are confirmed
                'order_line': []
            }

            # Add order lines
            for line in order.get('lines', []):
                product_id = loader._get_product_id(line['product_code'])
                if product_id:
                    order_vals['order_line'].append((0, 0, {
                        'product_id': product_id,
                        'product_uom_qty': line['quantity'],
                        'price_unit': line['unit_price'],
                    }))

            # Create order
            sale_id = loader.models.execute_kw(
                loader.db, loader.uid, loader.password,
                'sale.order', 'create',
                [order_vals]
            )

            success += 1

        except Exception as e:
            failed += 1
            errors.append({
                'order': order.get('order_number'),
                'error': str(e)
            })

    return {
        'total': len(sales_data),
        'success': success,
        'failed': failed,
        'errors': errors
    }
```

---

## 10. ERROR HANDLING AND RETRY LOGIC

### 10.1 Error Categories

| Category | Examples | Retry | Action |
|----------|----------|-------|--------|
| Connection | Network timeout, API unavailable | Yes | Retry with backoff |
| Validation | Invalid data, Missing FK | No | Log and skip |
| Duplicate | Unique constraint violation | No | Skip or update |
| Permission | Access denied | No | Alert admin |
| System | Out of memory, Disk full | No | Stop and alert |

### 10.2 Retry Configuration

```python
# retry_handler.py

import time
from functools import wraps
import logging

logger = logging.getLogger(__name__)

class RetryHandler:
    """Handle retry logic with exponential backoff."""

    def __init__(self, max_attempts: int = 3, base_delay: float = 1.0, max_delay: float = 60.0):
        self.max_attempts = max_attempts
        self.base_delay = base_delay
        self.max_delay = max_delay

    def retry(self, func):
        """Decorator for retry logic."""
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(self.max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    delay = min(self.base_delay * (2 ** attempt), self.max_delay)

                    logger.warning(
                        f"Attempt {attempt + 1}/{self.max_attempts} failed: {e}. "
                        f"Retrying in {delay:.1f}s..."
                    )

                    if attempt < self.max_attempts - 1:
                        time.sleep(delay)

            logger.error(f"All {self.max_attempts} attempts failed")
            raise last_exception

        return wrapper


# Usage
retry_handler = RetryHandler(max_attempts=3, base_delay=2.0)

@retry_handler.retry
def load_with_retry(loader, data):
    """Load data with retry logic."""
    return loader.load_customers(data)
```

---

## 11. ROLLBACK PROCEDURES

### 11.1 Rollback Decision Tree

```
ROLLBACK DECISION TREE
======================

Start
  │
  ├── Critical data loss detected?
  │     ├── Yes → IMMEDIATE ROLLBACK
  │     └── No ↓
  │
  ├── Data integrity compromised?
  │     ├── Yes → ASSESS IMPACT
  │     │         ├── >50% affected → ROLLBACK
  │     │         └── <50% affected → PARTIAL FIX
  │     └── No ↓
  │
  ├── Business operations blocked?
  │     ├── Yes → ROLLBACK TO LAST CHECKPOINT
  │     └── No ↓
  │
  ├── Can fix forward?
  │     ├── Yes → APPLY CORRECTIONS
  │     └── No → ROLLBACK
  │
  └── End
```

### 11.2 Rollback Procedure

```
ROLLBACK PROCEDURE
==================

Phase 1: Assessment (15 minutes)
────────────────────────────────
1. Identify scope of issue
2. Determine affected entities
3. Calculate impact on business
4. Make go/no-go decision

Phase 2: Communication (10 minutes)
───────────────────────────────────
1. Notify project manager
2. Notify business stakeholders
3. Update status board
4. Document decision

Phase 3: Execution (Variable)
─────────────────────────────
Option A: Full Database Rollback
1. Stop all Odoo services
2. Restore database from backup:
   pg_restore -d smart_distribution_prod backup_YYYYMMDD.dump
3. Verify data integrity
4. Restart services

Option B: Partial Entity Rollback
1. Identify affected records
2. Delete migrated records:
   DELETE FROM res_partner WHERE create_date > 'YYYY-MM-DD'
3. Re-migrate from clean source
4. Validate

Option C: Corrective Journal Entry
1. Identify discrepancies
2. Create reversing entries
3. Create correct entries
4. Validate balances

Phase 4: Verification (30 minutes)
──────────────────────────────────
1. Run validation suite
2. Compare with source data
3. Verify business processes
4. Obtain sign-off

Phase 5: Documentation (15 minutes)
───────────────────────────────────
1. Document root cause
2. Document actions taken
3. Update migration log
4. Plan remediation
```

### 11.3 Backup Schedule During Migration

| Event | Backup Type | Retention |
|-------|-------------|-----------|
| Before migration start | Full database | 7 days |
| After master data load | Full database | 7 days |
| After opening balances | Full database | 7 days |
| After validation | Full database | 30 days |
| Before cutover | Full database | 90 days |
| After go-live | Full database | 1 year |

---

## 12. MIGRATION SCRIPTS REFERENCE

### 12.1 Script Inventory

| Script | Purpose | Input | Output |
|--------|---------|-------|--------|
| extract_excel.py | Extract Excel data | .xlsx files | CSV files |
| extract_tally.py | Extract Tally data | ODBC | CSV files |
| transform_data.py | Transform data | CSV files | Transformed CSV |
| load_odoo.py | Load to Odoo | Transformed CSV | Load report |
| validate_migration.py | Validate data | Odoo DB | Validation report |
| run_migration.py | Orchestrate pipeline | Config YAML | Migration report |
| rollback.py | Rollback procedures | - | Rollback report |

### 12.2 Script Dependencies

```
requirements.txt
================
pandas>=2.0.0
openpyxl>=3.1.0
pyodbc>=4.0.0
xmlrpc>=3.0.0
pyyaml>=6.0
fuzzywuzzy>=0.18.0
python-Levenshtein>=0.20.0
psycopg2>=2.9.0
```

---

## 13. TESTING PROCEDURES

### 13.1 Test Phases

| Phase | Environment | Data | Purpose |
|-------|-------------|------|---------|
| Unit Testing | Development | Sample data | Test individual scripts |
| Integration Testing | Staging | 10% data | Test full pipeline |
| Mock Migration | Staging | 100% data | Dress rehearsal |
| Performance Testing | Staging | 100% data | Load testing |
| UAT | UAT | 100% data | Business validation |

### 13.2 Test Cases

| Test ID | Description | Expected Result | Priority |
|---------|-------------|-----------------|----------|
| TC-001 | Load 200 customers | All loaded, no duplicates | High |
| TC-002 | Load customer with TIN | TIN validated, stored | High |
| TC-003 | Load AR opening | AR total matches source | Critical |
| TC-004 | Load opening stock | Stock value matches | Critical |
| TC-005 | Trial balance check | Debits = Credits | Critical |
| TC-006 | AR reconciliation | AR = AR Control | Critical |
| TC-007 | Retry on network error | Successful after retry | Medium |
| TC-008 | Rollback procedure | Data restored correctly | High |

---

## 14. SIGN-OFF REQUIREMENTS

### 14.1 Migration Sign-off Matrix

| Phase | Sign-off Required | Authority | Criteria |
|-------|-------------------|-----------|----------|
| Pre-Migration | Source data ready | Data Stewards | Data cleansed |
| Master Data | Master data loaded | Migration Lead | 100% count match |
| Opening Balances | Balances loaded | Finance Director | Trial balance OK |
| Historical Data | Historical loaded | Business Owner | Quality > 95% |
| Final Validation | Ready for go-live | Project Manager | All checks passed |

### 14.2 Sign-off Form

```
HISTORICAL DATA MIGRATION SIGN-OFF
==================================

Migration Phase: ____________________
Date: ____________________
Environment: ____________________

DATA SUMMARY
------------
Entity              Records     Status
─────────────────────────────────────
Master Data         ________    [PASS/FAIL]
Opening Balances    ________    [PASS/FAIL]
Historical Data     ________    [PASS/FAIL]

VALIDATION SUMMARY
------------------
Trial Balance:      [BALANCED/UNBALANCED]
AR Reconciliation:  [PASSED/FAILED]
AP Reconciliation:  [PASSED/FAILED]
Stock Reconciliation: [PASSED/FAILED]

APPROVALS
---------
Data Steward: _________________________ Date: _________
Migration Lead: _______________________ Date: _________
Finance Director: _____________________ Date: _________
Project Manager: ______________________ Date: _________
```

---

## 15. APPENDICES

### 15.1 Appendix A: Field Mapping Reference

Complete field mappings for all entities available in MIG-001.

### 15.2 Appendix B: Validation Rules Reference

Complete validation rules available in MIG-003.

### 15.3 Appendix C: Error Code Reference

| Code | Description | Resolution |
|------|-------------|------------|
| E001 | Connection failed | Check network, retry |
| E002 | Authentication failed | Verify credentials |
| E003 | Record not found | Check reference data |
| E004 | Duplicate key | Skip or update existing |
| E005 | Validation failed | Fix source data |
| E006 | Timeout | Increase timeout, retry |

### 15.4 Appendix D: Glossary

| Term | Definition |
|------|------------|
| ETL | Extract, Transform, Load |
| ODBC | Open Database Connectivity |
| XML-RPC | Remote Procedure Call using XML |
| FK | Foreign Key |
| AR | Accounts Receivable |
| AP | Accounts Payable |
| GL | General Ledger |
| Trial Balance | List of all GL account balances |

### 15.5 Appendix E: Change Log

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
| Finance Director | | | |
| Project Manager | | | |
