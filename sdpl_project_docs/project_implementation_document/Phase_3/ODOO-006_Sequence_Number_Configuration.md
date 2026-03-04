# ODOO-006: Sequence Number Configuration

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-006 |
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
2. [Sequence Numbering Convention](#2-sequence-numbering-convention)
3. [Sequence Definitions XML](#3-sequence-definitions-xml)
4. [Module-Specific Sequences](#4-module-specific-sequences)
5. [Fiscal Year Reset Configuration](#5-fiscal-year-reset-configuration)
6. [Implementation Guidelines](#6-implementation-guidelines)
7. [Appendices](#7-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete sequence number configuration for Smart Distribution's Odoo 19 ERP implementation. It establishes:

- Standardized numbering format across all documents
- Prefix conventions for document identification
- Fiscal year-based sequence resets
- Module-specific sequence configurations

### 1.2 Sequence Format Standard

**Format: `PREFIX-YYYYMM-NNNNN`**

| Component | Description | Example |
|-----------|-------------|---------|
| PREFIX | Document type identifier | SO, PO, INV |
| YYYY | Year (4 digits) | 2025 |
| MM | Month (2 digits) | 07 |
| NNNNN | Sequential number (5 digits) | 00001 |

**Example:** `SO-202507-00001` (First Sales Order of July 2025)

### 1.3 Sequence Categories

| Category | Documents | Prefix Pattern |
|----------|-----------|----------------|
| Sales | Sales Order, Quotation | SO-, QU- |
| Purchase | Purchase Order, RFQ | PO-, RFQ- |
| Accounting | Invoice, Bill, Payment | INV-, BILL-, PAY- |
| Inventory | Delivery, Receipt, Transfer | DO-, GRN-, INT- |
| LC Management | LC, Landing Cost | LC-, LCOST- |
| Credit | Credit Approval | CA- |
| Manufacturing | Production Order | MO- |
| VAT Compliance | Mushak Forms | M63-, M64- |

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| CFG-001 | Odoo Configuration Templates |
| MOD-004 | Bangladesh VAT/AIT Compliance |
| FND-001 | System Architecture Document |

---

## 2. Sequence Numbering Convention

### 2.1 Complete Sequence List

| Sequence | Prefix | Padding | Monthly Reset | Example |
|----------|--------|---------|---------------|---------|
| Sales Order | SO- | 5 | Yes | SO-202507-00001 |
| Quotation | QU- | 5 | Yes | QU-202507-00001 |
| Purchase Order | PO- | 5 | Yes | PO-202507-00001 |
| Request for Quotation | RFQ- | 5 | Yes | RFQ-202507-00001 |
| Customer Invoice | INV- | 5 | Yes | INV-202507-00001 |
| Vendor Bill | BILL- | 5 | Yes | BILL-202507-00001 |
| Credit Note | CN- | 5 | Yes | CN-202507-00001 |
| Debit Note | DN- | 5 | Yes | DN-202507-00001 |
| Customer Payment | CPAY- | 5 | Yes | CPAY-202507-00001 |
| Vendor Payment | VPAY- | 5 | Yes | VPAY-202507-00001 |
| Delivery Order | DO- | 5 | Yes | DO-202507-00001 |
| Goods Receipt Note | GRN- | 5 | Yes | GRN-202507-00001 |
| Internal Transfer | INT- | 5 | Yes | INT-202507-00001 |
| Inventory Adjustment | ADJ- | 5 | Yes | ADJ-202507-00001 |
| Letter of Credit | LC- | 4 | No | LC-2025-0001 |
| Landing Cost | LCOST- | 4 | Yes | LCOST-202507-0001 |
| Credit Approval | CA- | 5 | Yes | CA-202507-00001 |
| Manufacturing Order | MO- | 5 | Yes | MO-202507-00001 |
| Mushak 6.3 | M63- | 6 | Yes | M63-202507-000001 |
| Mushak 6.4 | M64- | 6 | Yes | M64-202507-000001 |
| Journal Entry | JE- | 5 | Yes | JE-202507-00001 |

### 2.2 Warehouse-Specific Sequences

| Warehouse | DO Prefix | GRN Prefix | INT Prefix |
|-----------|-----------|------------|------------|
| Dhaka Main | DM/DO- | DM/GRN- | DM/INT- |
| Dhaka Secondary | DS/DO- | DS/GRN- | DS/INT- |
| Chittagong | CG/DO- | CG/GRN- | CG/INT- |

---

## 3. Sequence Definitions XML

### 3.1 Sales Sequences

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - SEQUENCE CONFIGURATION   -->
        <!-- Document: ODOO-006                            -->
        <!-- Sequence Number Configuration                 -->
        <!-- ============================================== -->

        <!-- ========== SALES ORDER SEQUENCE ========== -->

        <record id="sd_sequence_sale_order" model="ir.sequence">
            <field name="name">Sales Order</field>
            <field name="code">sale.order</field>
            <field name="prefix">SO-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Monthly Date Range for Sales Order -->
        <record id="sd_sequence_sale_order_range_202507" model="ir.sequence.date_range">
            <field name="sequence_id" ref="sd_sequence_sale_order"/>
            <field name="date_from">2025-07-01</field>
            <field name="date_to">2025-07-31</field>
            <field name="number_next">1</field>
        </record>

        <!-- ========== QUOTATION SEQUENCE ========== -->

        <record id="sd_sequence_quotation" model="ir.sequence">
            <field name="name">Quotation</field>
            <field name="code">sale.quotation</field>
            <field name="prefix">QU-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 3.2 Purchase Sequences

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- PURCHASE SEQUENCES                            -->
        <!-- ============================================== -->

        <!-- ========== PURCHASE ORDER SEQUENCE ========== -->

        <record id="sd_sequence_purchase_order" model="ir.sequence">
            <field name="name">Purchase Order</field>
            <field name="code">purchase.order</field>
            <field name="prefix">PO-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== RFQ SEQUENCE ========== -->

        <record id="sd_sequence_rfq" model="ir.sequence">
            <field name="name">Request for Quotation</field>
            <field name="code">purchase.rfq</field>
            <field name="prefix">RFQ-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 3.3 Accounting Sequences

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- ACCOUNTING SEQUENCES                          -->
        <!-- ============================================== -->

        <!-- ========== CUSTOMER INVOICE SEQUENCE ========== -->

        <record id="sd_sequence_customer_invoice" model="ir.sequence">
            <field name="name">Customer Invoice</field>
            <field name="code">account.move.out_invoice</field>
            <field name="prefix">INV-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== VENDOR BILL SEQUENCE ========== -->

        <record id="sd_sequence_vendor_bill" model="ir.sequence">
            <field name="name">Vendor Bill</field>
            <field name="code">account.move.in_invoice</field>
            <field name="prefix">BILL-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CREDIT NOTE SEQUENCE ========== -->

        <record id="sd_sequence_credit_note" model="ir.sequence">
            <field name="name">Credit Note</field>
            <field name="code">account.move.out_refund</field>
            <field name="prefix">CN-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== DEBIT NOTE SEQUENCE ========== -->

        <record id="sd_sequence_debit_note" model="ir.sequence">
            <field name="name">Debit Note</field>
            <field name="code">account.move.in_refund</field>
            <field name="prefix">DN-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CUSTOMER PAYMENT SEQUENCE ========== -->

        <record id="sd_sequence_customer_payment" model="ir.sequence">
            <field name="name">Customer Payment</field>
            <field name="code">account.payment.customer</field>
            <field name="prefix">CPAY-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== VENDOR PAYMENT SEQUENCE ========== -->

        <record id="sd_sequence_vendor_payment" model="ir.sequence">
            <field name="name">Vendor Payment</field>
            <field name="code">account.payment.supplier</field>
            <field name="prefix">VPAY-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== JOURNAL ENTRY SEQUENCE ========== -->

        <record id="sd_sequence_journal_entry" model="ir.sequence">
            <field name="name">Journal Entry</field>
            <field name="code">account.move.entry</field>
            <field name="prefix">JE-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 3.4 Inventory Sequences

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- INVENTORY SEQUENCES                           -->
        <!-- ============================================== -->

        <!-- ========== DHAKA MAIN WAREHOUSE ========== -->

        <!-- Delivery Order - Dhaka Main -->
        <record id="sd_sequence_do_dm" model="ir.sequence">
            <field name="name">Delivery Order - Dhaka Main</field>
            <field name="code">stock.picking.dm.out</field>
            <field name="prefix">DM/DO-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Goods Receipt Note - Dhaka Main -->
        <record id="sd_sequence_grn_dm" model="ir.sequence">
            <field name="name">Goods Receipt Note - Dhaka Main</field>
            <field name="code">stock.picking.dm.in</field>
            <field name="prefix">DM/GRN-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Internal Transfer - Dhaka Main -->
        <record id="sd_sequence_int_dm" model="ir.sequence">
            <field name="name">Internal Transfer - Dhaka Main</field>
            <field name="code">stock.picking.dm.int</field>
            <field name="prefix">DM/INT-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== DHAKA SECONDARY WAREHOUSE ========== -->

        <!-- Delivery Order - Dhaka Secondary -->
        <record id="sd_sequence_do_ds" model="ir.sequence">
            <field name="name">Delivery Order - Dhaka Secondary</field>
            <field name="code">stock.picking.ds.out</field>
            <field name="prefix">DS/DO-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Goods Receipt Note - Dhaka Secondary -->
        <record id="sd_sequence_grn_ds" model="ir.sequence">
            <field name="name">Goods Receipt Note - Dhaka Secondary</field>
            <field name="code">stock.picking.ds.in</field>
            <field name="prefix">DS/GRN-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CHITTAGONG WAREHOUSE ========== -->

        <!-- Delivery Order - Chittagong -->
        <record id="sd_sequence_do_cg" model="ir.sequence">
            <field name="name">Delivery Order - Chittagong</field>
            <field name="code">stock.picking.cg.out</field>
            <field name="prefix">CG/DO-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Goods Receipt Note - Chittagong -->
        <record id="sd_sequence_grn_cg" model="ir.sequence">
            <field name="name">Goods Receipt Note - Chittagong</field>
            <field name="code">stock.picking.cg.in</field>
            <field name="prefix">CG/GRN-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== INVENTORY ADJUSTMENT SEQUENCE ========== -->

        <record id="sd_sequence_inventory_adj" model="ir.sequence">
            <field name="name">Inventory Adjustment</field>
            <field name="code">stock.inventory.adjustment</field>
            <field name="prefix">ADJ-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 3.5 Custom Module Sequences

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- CUSTOM MODULE SEQUENCES                       -->
        <!-- LC Management, Credit Control, VAT            -->
        <!-- ============================================== -->

        <!-- ========== LETTER OF CREDIT SEQUENCE ========== -->

        <record id="sd_sequence_lc" model="ir.sequence">
            <field name="name">Letter of Credit</field>
            <field name="code">sd.lc.management</field>
            <field name="prefix">LC-%(year)s-</field>
            <field name="padding">4</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="False"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== LANDING COST SEQUENCE ========== -->

        <record id="sd_sequence_landing_cost" model="ir.sequence">
            <field name="name">Landing Cost</field>
            <field name="code">sd.landing.cost</field>
            <field name="prefix">LCOST-%(year)s%(month)s-</field>
            <field name="padding">4</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CREDIT APPROVAL SEQUENCE ========== -->
        <!-- 
            v2.0 Note: This sequence is retained for data migration reference only.
            In v2.0, credit approvals use OCA base_tier_validation which manages
            its own approval sequences via the tier.review model.
            See primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md v2.0
        -->

        <record id="sd_sequence_credit_approval" model="ir.sequence">
            <field name="name">Credit Approval</field>
            <field name="code">sd.credit.approval</field>
            <field name="prefix">CA-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== MANUFACTURING ORDER SEQUENCE ========== -->

        <record id="sd_sequence_mrp_production" model="ir.sequence">
            <field name="name">Manufacturing Order</field>
            <field name="code">mrp.production</field>
            <field name="prefix">MO-%(year)s%(month)s-</field>
            <field name="padding">5</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== MUSHAK 6.3 SEQUENCE ========== -->

        <record id="sd_sequence_mushak_63" model="ir.sequence">
            <field name="name">Mushak 6.3</field>
            <field name="code">sd.mushak.6.3</field>
            <field name="prefix">M63-%(year)s%(month)s-</field>
            <field name="padding">6</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== MUSHAK 6.4 SEQUENCE ========== -->

        <record id="sd_sequence_mushak_64" model="ir.sequence">
            <field name="name">Mushak 6.4</field>
            <field name="code">sd.mushak.6.4</field>
            <field name="prefix">M64-%(year)s%(month)s-</field>
            <field name="padding">6</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== MUSHAK 6.5 SEQUENCE ========== -->

        <record id="sd_sequence_mushak_65" model="ir.sequence">
            <field name="name">Mushak 6.5</field>
            <field name="code">sd.mushak.6.5</field>
            <field name="prefix">M65-%(year)s%(month)s-</field>
            <field name="padding">6</field>
            <field name="number_increment">1</field>
            <field name="number_next">1</field>
            <field name="use_date_range" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 4. Module-Specific Sequences

### 4.1 Linking Sequences to Journals

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- JOURNAL SEQUENCE ASSIGNMENTS                  -->
        <!-- ============================================== -->

        <!-- Sales Journal -->
        <record id="sd_journal_sale" model="account.journal">
            <field name="name">Customer Invoices</field>
            <field name="code">INV</field>
            <field name="type">sale</field>
            <field name="sequence_id" ref="sd_sequence_customer_invoice"/>
            <field name="refund_sequence_id" ref="sd_sequence_credit_note"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Purchase Journal -->
        <record id="sd_journal_purchase" model="account.journal">
            <field name="name">Vendor Bills</field>
            <field name="code">BILL</field>
            <field name="type">purchase</field>
            <field name="sequence_id" ref="sd_sequence_vendor_bill"/>
            <field name="refund_sequence_id" ref="sd_sequence_debit_note"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 4.2 Linking Sequences to Picking Types

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- PICKING TYPE SEQUENCE ASSIGNMENTS             -->
        <!-- ============================================== -->

        <!-- Dhaka Main - Delivery Orders -->
        <record id="sd_picking_type_dm_out" model="stock.picking.type">
            <field name="sequence_id" ref="sd_sequence_do_dm"/>
        </record>

        <!-- Dhaka Main - Receipts -->
        <record id="sd_picking_type_dm_in" model="stock.picking.type">
            <field name="sequence_id" ref="sd_sequence_grn_dm"/>
        </record>

        <!-- Dhaka Main - Internal -->
        <record id="sd_picking_type_dm_internal" model="stock.picking.type">
            <field name="sequence_id" ref="sd_sequence_int_dm"/>
        </record>

        <!-- Chittagong - Delivery Orders -->
        <record id="sd_picking_type_cg_out" model="stock.picking.type">
            <field name="sequence_id" ref="sd_sequence_do_cg"/>
        </record>

        <!-- Chittagong - Receipts -->
        <record id="sd_picking_type_cg_in" model="stock.picking.type">
            <field name="sequence_id" ref="sd_sequence_grn_cg"/>
        </record>

    </data>
</odoo>
```

---

## 5. Fiscal Year Reset Configuration

### 5.1 Fiscal Year Overview

| Fiscal Year | Start Date | End Date | Sequence Reset |
|-------------|------------|----------|----------------|
| FY 2024-25 | July 1, 2024 | June 30, 2025 | Monthly |
| FY 2025-26 | July 1, 2025 | June 30, 2026 | Monthly |

### 5.2 Date Range Configuration

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- FISCAL YEAR DATE RANGES                       -->
        <!-- Monthly Reset for FY 2025-26                  -->
        <!-- ============================================== -->

        <!-- July 2025 -->
        <record id="sd_date_range_202507" model="ir.sequence.date_range">
            <field name="sequence_id" ref="sd_sequence_sale_order"/>
            <field name="date_from">2025-07-01</field>
            <field name="date_to">2025-07-31</field>
            <field name="number_next">1</field>
        </record>

        <!-- August 2025 -->
        <record id="sd_date_range_202508" model="ir.sequence.date_range">
            <field name="sequence_id" ref="sd_sequence_sale_order"/>
            <field name="date_from">2025-08-01</field>
            <field name="date_to">2025-08-31</field>
            <field name="number_next">1</field>
        </record>

        <!-- September 2025 -->
        <record id="sd_date_range_202509" model="ir.sequence.date_range">
            <field name="sequence_id" ref="sd_sequence_sale_order"/>
            <field name="date_from">2025-09-01</field>
            <field name="date_to">2025-09-30</field>
            <field name="number_next">1</field>
        </record>

        <!-- Continue for all months... -->

    </data>
</odoo>
```

### 5.3 Automatic Date Range Creation

```python
# Python code to auto-create date ranges
from datetime import datetime
from dateutil.relativedelta import relativedelta

def create_monthly_date_ranges(sequence_id, start_date, months=12):
    """
    Create monthly date ranges for a sequence.

    Args:
        sequence_id: The ir.sequence record ID
        start_date: Start date (e.g., datetime(2025, 7, 1))
        months: Number of months to create
    """
    DateRange = self.env['ir.sequence.date_range']

    for i in range(months):
        month_start = start_date + relativedelta(months=i)
        month_end = month_start + relativedelta(months=1, days=-1)

        DateRange.create({
            'sequence_id': sequence_id,
            'date_from': month_start.strftime('%Y-%m-%d'),
            'date_to': month_end.strftime('%Y-%m-%d'),
            'number_next': 1,
        })
```

---

## 6. Implementation Guidelines

### 6.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_sequences/
   ├── __manifest__.py
   ├── __init__.py
   ├── models/
   │   ├── __init__.py
   │   └── sequence_helper.py
   └── data/
       ├── sequences_sales.xml
       ├── sequences_purchase.xml
       ├── sequences_accounting.xml
       ├── sequences_inventory.xml
       ├── sequences_custom.xml
       └── sequence_assignments.xml
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Sequences',
       'version': '19.0.1.0.0',
       'category': 'Technical',
       'summary': 'Sequence Number Configuration',
       'depends': ['base', 'sale', 'purchase', 'account', 'stock', 'mrp'],
       'data': [
           'data/sequences_sales.xml',
           'data/sequences_purchase.xml',
           'data/sequences_accounting.xml',
           'data/sequences_inventory.xml',
           'data/sequences_custom.xml',
           'data/sequence_assignments.xml',
       ],
       'installable': True,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_sequences -d smart_distribution
   ```

### 6.2 Verification Checklist

| Check | Expected Result |
|-------|-----------------|
| Sequence Count | ~25 sequences |
| Prefix Format | PREFIX-YYYYMM- |
| Date Ranges | Monthly for FY |
| Padding | 4-6 digits |

### 6.3 Testing Scenarios

| Test | Action | Expected |
|------|--------|----------|
| New SO | Create Sales Order | SO-202507-00001 |
| Second SO | Create another | SO-202507-00002 |
| New Month | Create in August | SO-202508-00001 |
| New Invoice | Create Invoice | INV-202507-00001 |

---

## 7. Appendices

### Appendix A: Sequence Quick Reference

| Document | Prefix | Code |
|----------|--------|------|
| Sales Order | SO- | sale.order |
| Purchase Order | PO- | purchase.order |
| Invoice | INV- | account.move.out_invoice |
| Bill | BILL- | account.move.in_invoice |
| Delivery | DO- | stock.picking.out |
| Receipt | GRN- | stock.picking.in |
| LC | LC- | sd.lc.management |
| Mushak 6.3 | M63- | sd.mushak.6.3 |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| CFG-001 | Odoo Configuration |
| MOD-004 | VAT/AIT Compliance |
| ODOO-005 | Warehouse Setup |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-006: Sequence Number Configuration*
