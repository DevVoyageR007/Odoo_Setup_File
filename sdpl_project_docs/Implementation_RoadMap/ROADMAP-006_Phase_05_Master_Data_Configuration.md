# Phase 5: Master Data Configuration
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-006 |
| **Version** | 1.0 |
| **Phase Number** | Phase 5 |
| **Phase Duration** | Week 7 - Week 9 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 2 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Product brand management now uses OCA `product_brand` module (Tier 2A). See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Configure product categories (7 main + sub) | Critical |
| 2 | Set up VAT categories (4 types) | Critical |
| 3 | Configure Units of Measure (20+ UOM) | High |
| 4 | Set up payment terms (15+ terms) | High |
| 5 | Configure warehouses (3 locations) | Critical |
| 6 | Set up stock locations (~40 locations) | High |
| 7 | Configure sequence numbers (25+ sequences) | High |
| 8 | Set up banks and bank accounts | Medium |
| 9 | Configure partner categories | Medium |
| 10 | Verify all master data configurations | Critical |

### 1.2 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | Product categories XML | Odoo XML |
| 2 | UOM configuration XML | Odoo XML |
| 3 | Payment terms XML | Odoo XML |
| 4 | Warehouse configuration | Configuration |
| 5 | Sequence definitions XML | Odoo XML |
| 6 | Master data verification report | Document |

---

## 2. Milestone 1: Product Categories Configuration

### 2.1 Product Category Structure

```
All Products
├── Baby Care (BABY)
│   ├── Baby Diapers (BABY-DIA)
│   ├── Baby Wipes (BABY-WIP)
│   ├── Baby Accessories (BABY-ACC)
│   └── Baby Feeding (BABY-FED)
├── Adult Care (ADULT)
│   ├── Adult Diapers (ADULT-DIA)
│   └── Incontinence Products (ADULT-INC)
├── Household (HOUSE)
│   ├── Cleaning Products (HOUSE-CLN)
│   ├── Detergents (HOUSE-DET)
│   └── Disposables (HOUSE-DIS)
├── Food & Beverage (FOOD)
│   ├── Snacks (FOOD-SNK)
│   ├── Beverages (FOOD-BEV)
│   └── Baby Food (FOOD-BBY)
├── Oral Care (ORAL)
│   ├── Toothpaste (ORAL-PST)
│   ├── Toothbrush (ORAL-BRS)
│   └── Mouthwash (ORAL-MWS)
├── Medical (MED)
│   ├── Medical Supplies (MED-SUP)
│   └── First Aid (MED-AID)
└── Manufactured Products (MFG)
    ├── Finished Goods (MFG-FIN)
    └── Semi-Finished (MFG-SEM)
```

### 2.2 Category XML Configuration

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Root Category -->
    <record id="product_category_all" model="product.category">
        <field name="name">All Products</field>
        <field name="property_valuation">real_time</field>
        <field name="property_cost_method">average</field>
    </record>

    <!-- Baby Care -->
    <record id="product_category_baby" model="product.category">
        <field name="name">Baby Care</field>
        <field name="parent_id" ref="product_category_all"/>
        <field name="property_account_income_categ_id" ref="account.account_4000"/>
        <field name="property_account_expense_categ_id" ref="account.account_5000"/>
        <field name="property_stock_account_input_categ_id" ref="account.account_1200"/>
        <field name="property_stock_account_output_categ_id" ref="account.account_1200"/>
        <field name="property_stock_valuation_account_id" ref="account.account_1200"/>
    </record>

    <!-- Continue for all categories... -->
</odoo>
```

---

## 3. Milestone 2: VAT Categories Setup

### 3.1 VAT Category Configuration

| Category | Code | VAT Rate | Description |
|----------|------|----------|-------------|
| Standard Rated | STD | 15% | Normal VAT applicable goods |
| Zero Rated | ZERO | 0% | Export, exempt from VAT |
| Exempt | EXEMPT | N/A | Not subject to VAT |
| Non-VAT | NONVAT | N/A | Outside VAT scope |

---

## 4. Milestone 3: Units of Measure Configuration

### 4.1 UOM Structure

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- UOM Categories -->
    <record id="uom_categ_unit" model="uom.category">
        <field name="name">Unit</field>
    </record>

    <record id="uom_categ_weight" model="uom.category">
        <field name="name">Weight</field>
    </record>

    <record id="uom_categ_volume" model="uom.category">
        <field name="name">Volume</field>
    </record>

    <record id="uom_categ_pack" model="uom.category">
        <field name="name">Pack</field>
    </record>

    <!-- Unit UOMs -->
    <record id="uom_piece" model="uom.uom">
        <field name="name">Piece</field>
        <field name="category_id" ref="uom_categ_unit"/>
        <field name="uom_type">reference</field>
        <field name="rounding">1</field>
    </record>

    <record id="uom_dozen" model="uom.uom">
        <field name="name">Dozen</field>
        <field name="category_id" ref="uom_categ_unit"/>
        <field name="uom_type">bigger</field>
        <field name="factor_inv">12</field>
    </record>

    <!-- Weight UOMs -->
    <record id="uom_kg" model="uom.uom">
        <field name="name">Kilogram</field>
        <field name="category_id" ref="uom_categ_weight"/>
        <field name="uom_type">reference</field>
    </record>

    <record id="uom_gram" model="uom.uom">
        <field name="name">Gram</field>
        <field name="category_id" ref="uom_categ_weight"/>
        <field name="uom_type">smaller</field>
        <field name="factor">1000</field>
    </record>

    <!-- Pack UOMs -->
    <record id="uom_carton" model="uom.uom">
        <field name="name">Carton</field>
        <field name="category_id" ref="uom_categ_pack"/>
        <field name="uom_type">reference</field>
    </record>

    <record id="uom_case" model="uom.uom">
        <field name="name">Case</field>
        <field name="category_id" ref="uom_categ_pack"/>
        <field name="uom_type">bigger</field>
        <field name="factor_inv">10</field>
    </record>
</odoo>
```

---

## 5. Milestone 4: Payment Terms Configuration

### 5.1 Payment Terms

| Term | Code | Days | Type |
|------|------|------|------|
| Immediate Payment | IMMED | 0 | Immediate |
| Net 15 | NET15 | 15 | Single |
| Net 30 | NET30 | 30 | Single |
| Net 45 | NET45 | 45 | Single |
| Net 60 | NET60 | 60 | Single |
| 50% Advance + 50% Net 30 | ADV50 | - | Split |
| LC at Sight | LC-SIGHT | 0 | LC |
| LC 90 Days | LC-90 | 90 | LC |

---

## 6. Milestone 5: Warehouse Configuration

### 6.1 Warehouse Structure

| Code | Name | Location | Type |
|------|------|----------|------|
| WH-DM | Dhaka Main Warehouse | Dhaka | Primary |
| WH-DS | Dhaka Secondary | Dhaka | Buffer |
| WH-CG | Chittagong Warehouse | Chittagong | Regional |

### 6.2 Location Hierarchy

```
WH-DM (Dhaka Main)
├── Stock
│   ├── Zone A (Baby Care)
│   ├── Zone B (Adult Care)
│   ├── Zone C (Household)
│   └── Zone D (Food & Medical)
├── Input (Receiving)
├── Output (Shipping)
├── Quarantine
├── Quality Control
├── Raw Materials
└── Production
    ├── Work in Progress
    └── Finished Goods
```

---

## 7. Milestone 6: Sequence Number Configuration

### 7.1 Sequence Definitions

| Sequence | Code | Prefix | Format |
|----------|------|--------|--------|
| Sales Order | SO | SO- | SO-YYYYMM-NNNNN |
| Purchase Order | PO | PO- | PO-YYYYMM-NNNNN |
| Customer Invoice | INV | INV- | INV-YYYYMM-NNNNN |
| Vendor Bill | BILL | BILL- | BILL-YYYYMM-NNNNN |
| Delivery Order | DO | DO- | DO-YYYYMM-NNNNN |
| Goods Receipt | GRN | GRN- | GRN-YYYYMM-NNNNN |
| Letter of Credit | LC | LC- | LC-YYYYMM-NNNN |
| Landing Cost | LCOST | LCOST- | LCOST-YYYYMM-NNNN |
| Credit Approval | CA | CA- | CA-YYYYMM-NNNNN |
| Manufacturing Order | MO | MO- | MO-YYYYMM-NNNNN |
| Mushak 6.3 | M63 | M63- | M63-YYYYMM-NNNNNN |

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <record id="seq_lc_master" model="ir.sequence">
        <field name="name">Letter of Credit Sequence</field>
        <field name="code">sd.lc.master</field>
        <field name="prefix">LC-%(y)s%(month)s-</field>
        <field name="padding">4</field>
        <field name="use_date_range">True</field>
    </record>

    <record id="seq_landing_cost" model="ir.sequence">
        <field name="name">Landing Cost Sequence</field>
        <field name="code">sd.landing.cost</field>
        <field name="prefix">LCOST-%(y)s%(month)s-</field>
        <field name="padding">4</field>
        <field name="use_date_range">True</field>
    </record>

    <record id="seq_mushak_63" model="ir.sequence">
        <field name="name">Mushak 6.3 Sequence</field>
        <field name="code">sd.mushak.6.3</field>
        <field name="prefix">M63-%(y)s%(month)s-</field>
        <field name="padding">6</field>
        <field name="use_date_range">True</field>
    </record>
</odoo>
```

---

## 8-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M5.7: Bank Configuration | Banks, accounts |
| M5.8: Partner Categories | Customer/vendor types |
| M5.9: Testing | Verify all configurations |
| M5.10: Sign-off | Documentation, approval |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Product categories | 25+ |
| UOM configured | 20+ |
| Payment terms | 15+ |
| Warehouses | 3 |
| Locations | 40+ |
| Sequences | 25+ |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `product_brand` | OCA/brand | AGPL-3 | Product brand management with logo, partner relationships |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.2.3 | Product Master Data | Product categories, brands, UOM, variants | Full |
| RFP 6.4.2 | Customer Master Data | Customer categories, payment terms, credit limits | Full |
| BRD 5.4 | Inventory & Warehouse (Master Data) | Product hierarchy, warehouse locations, stock routes | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| ODOO-001 | Product Categories Initial Data | Product category hierarchy with VAT classification |
| ODOO-002 | Unit of Measures Configuration | UOM configuration with conversion factors |
| ODOO-003 | Payment Terms Configuration | Customer/vendor payment terms |
| ODOO-005 | Warehouse Locations Setup | 3-warehouse hierarchy and stock locations |
| ODOO-006 | Sequence Number Configuration | Document sequence numbering |
| MIG-001 | Master Data Import Templates | Data import templates for products, customers, vendors |

**END OF PHASE 5 DOCUMENT**
