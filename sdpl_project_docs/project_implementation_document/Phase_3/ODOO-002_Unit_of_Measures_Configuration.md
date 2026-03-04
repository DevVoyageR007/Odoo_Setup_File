# ODOO-002: Unit of Measures Configuration

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-002 |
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
2. [UOM Categories Configuration](#2-uom-categories-configuration)
3. [Unit of Measures XML Configuration](#3-unit-of-measures-xml-configuration)
4. [UOM Conversion Factors](#4-uom-conversion-factors)
5. [Product-UOM Mappings](#5-product-uom-mappings)
6. [Implementation Guidelines](#6-implementation-guidelines)
7. [Appendices](#7-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete Unit of Measures (UOM) configuration for Smart Distribution's Odoo 19 ERP implementation. It establishes:

- UOM categories for different measurement types
- Individual UOM definitions with conversion factors
- Product-to-UOM default mappings
- Purchase and sales UOM configurations

### 1.2 UOM Categories Overview

| Category | Base Unit | Secondary Units |
|----------|-----------|-----------------|
| Unit | Piece (pcs) | Dozen, Carton, Pallet |
| Weight | Kilogram (kg) | Gram, Metric Ton |
| Volume | Liter (L) | Milliliter, Gallon |
| Length | Meter (m) | Centimeter, Foot |
| Pack | Pack | Case, Box, Bundle |

### 1.3 Key Principles

1. **Reference Unit**: Each category has a reference unit with factor = 1.0
2. **Conversion**: All other units convert to/from reference unit
3. **Rounding**: Precision configured per UOM (2-4 decimal places)
4. **Purchase vs Sales**: Different UOMs for buying and selling

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| ODOO-001 | Product Categories Initial Data |
| MIG-001 | Master Data Import Templates |
| MOD-008 | Inventory Module Customizations |

---

## 2. UOM Categories Configuration

### 2.1 UOM Categories XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UOM CATEGORIES           -->
        <!-- Document: ODOO-002                            -->
        <!-- Unit of Measures Configuration                -->
        <!-- ============================================== -->

        <!--
            Note: Some categories exist in Odoo by default.
            We define custom categories as needed.
        -->

        <!-- ========== UNIT CATEGORY ========== -->
        <!-- Uses default: uom.product_uom_categ_unit -->

        <!-- ========== WEIGHT CATEGORY ========== -->
        <!-- Uses default: uom.product_uom_categ_kgm -->

        <!-- ========== VOLUME CATEGORY ========== -->
        <!-- Uses default: uom.product_uom_categ_vol -->

        <!-- ========== LENGTH CATEGORY ========== -->
        <record id="sd_uom_categ_length" model="uom.category">
            <field name="name">Length / Distance</field>
        </record>

        <!-- ========== PACK CATEGORY (Custom) ========== -->
        <record id="sd_uom_categ_pack" model="uom.category">
            <field name="name">Pack / Case</field>
        </record>

        <!-- ========== TIME CATEGORY ========== -->
        <record id="sd_uom_categ_time" model="uom.category">
            <field name="name">Working Time</field>
        </record>

    </data>
</odoo>
```

### 2.2 Category Summary Table

| Category | XML ID | Reference Unit |
|----------|--------|----------------|
| Unit | uom.product_uom_categ_unit | Piece (pcs) |
| Weight | uom.product_uom_categ_kgm | Kilogram (kg) |
| Volume | uom.product_uom_categ_vol | Liter (L) |
| Length | sd_uom_categ_length | Meter (m) |
| Pack | sd_uom_categ_pack | Pack |
| Time | sd_uom_categ_time | Hour |

---

## 3. Unit of Measures XML Configuration

### 3.1 Unit Category UOMs

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UNIT OF MEASURES         -->
        <!-- Unit Category (Piece-based)                   -->
        <!-- ============================================== -->

        <!-- ========== PIECE (Reference Unit) ========== -->
        <!-- Default exists: uom.product_uom_unit -->

        <!-- ========== DOZEN ========== -->
        <record id="sd_uom_dozen" model="uom.uom">
            <field name="name">Dozen</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">12</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== CARTON (24 pcs) ========== -->
        <record id="sd_uom_carton_24" model="uom.uom">
            <field name="name">Carton (24 pcs)</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">24</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== CARTON (48 pcs) ========== -->
        <record id="sd_uom_carton_48" model="uom.uom">
            <field name="name">Carton (48 pcs)</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">48</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== CARTON (96 pcs) ========== -->
        <record id="sd_uom_carton_96" model="uom.uom">
            <field name="name">Carton (96 pcs)</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">96</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== CASE (12 pcs) ========== -->
        <record id="sd_uom_case_12" model="uom.uom">
            <field name="name">Case (12 pcs)</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">12</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== CASE (6 pcs) ========== -->
        <record id="sd_uom_case_6" model="uom.uom">
            <field name="name">Case (6 pcs)</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">6</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== PALLET ========== -->
        <record id="sd_uom_pallet" model="uom.uom">
            <field name="name">Pallet</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">480</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== HALF PALLET ========== -->
        <record id="sd_uom_half_pallet" model="uom.uom">
            <field name="name">Half Pallet</field>
            <field name="category_id" ref="uom.product_uom_categ_unit"/>
            <field name="factor_inv">240</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

    </data>
</odoo>
```

### 3.2 Weight Category UOMs

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UNIT OF MEASURES         -->
        <!-- Weight Category                               -->
        <!-- ============================================== -->

        <!-- ========== KILOGRAM (Reference) ========== -->
        <!-- Default exists: uom.product_uom_kgm -->

        <!-- ========== GRAM ========== -->
        <record id="sd_uom_gram" model="uom.uom">
            <field name="name">Gram</field>
            <field name="category_id" ref="uom.product_uom_categ_kgm"/>
            <field name="factor">1000</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">0.01</field>
        </record>

        <!-- ========== MILLIGRAM ========== -->
        <record id="sd_uom_milligram" model="uom.uom">
            <field name="name">Milligram</field>
            <field name="category_id" ref="uom.product_uom_categ_kgm"/>
            <field name="factor">1000000</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== METRIC TON ========== -->
        <record id="sd_uom_ton" model="uom.uom">
            <field name="name">Metric Ton</field>
            <field name="category_id" ref="uom.product_uom_categ_kgm"/>
            <field name="factor_inv">1000</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">0.001</field>
        </record>

        <!-- ========== POUND ========== -->
        <record id="sd_uom_pound" model="uom.uom">
            <field name="name">Pound (lb)</field>
            <field name="category_id" ref="uom.product_uom_categ_kgm"/>
            <field name="factor">2.20462</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">0.01</field>
        </record>

        <!-- ========== 25 KG BAG ========== -->
        <record id="sd_uom_bag_25kg" model="uom.uom">
            <field name="name">Bag (25 kg)</field>
            <field name="category_id" ref="uom.product_uom_categ_kgm"/>
            <field name="factor_inv">25</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== 50 KG BAG ========== -->
        <record id="sd_uom_bag_50kg" model="uom.uom">
            <field name="name">Bag (50 kg)</field>
            <field name="category_id" ref="uom.product_uom_categ_kgm"/>
            <field name="factor_inv">50</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

    </data>
</odoo>
```

### 3.3 Volume Category UOMs

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UNIT OF MEASURES         -->
        <!-- Volume Category                               -->
        <!-- ============================================== -->

        <!-- ========== LITER (Reference) ========== -->
        <!-- Default exists: uom.product_uom_litre -->

        <!-- ========== MILLILITER ========== -->
        <record id="sd_uom_ml" model="uom.uom">
            <field name="name">Milliliter (ml)</field>
            <field name="category_id" ref="uom.product_uom_categ_vol"/>
            <field name="factor">1000</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== GALLON (US) ========== -->
        <record id="sd_uom_gallon" model="uom.uom">
            <field name="name">Gallon (US)</field>
            <field name="category_id" ref="uom.product_uom_categ_vol"/>
            <field name="factor_inv">3.78541</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">0.01</field>
        </record>

        <!-- ========== CUBIC METER ========== -->
        <record id="sd_uom_cubic_meter" model="uom.uom">
            <field name="name">Cubic Meter (m³)</field>
            <field name="category_id" ref="uom.product_uom_categ_vol"/>
            <field name="factor_inv">1000</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">0.001</field>
        </record>

        <!-- ========== 20L DRUM ========== -->
        <record id="sd_uom_drum_20l" model="uom.uom">
            <field name="name">Drum (20L)</field>
            <field name="category_id" ref="uom.product_uom_categ_vol"/>
            <field name="factor_inv">20</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== 200L BARREL ========== -->
        <record id="sd_uom_barrel" model="uom.uom">
            <field name="name">Barrel (200L)</field>
            <field name="category_id" ref="uom.product_uom_categ_vol"/>
            <field name="factor_inv">200</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

    </data>
</odoo>
```

### 3.4 Length Category UOMs

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UNIT OF MEASURES         -->
        <!-- Length Category                               -->
        <!-- ============================================== -->

        <!-- ========== METER (Reference) ========== -->
        <record id="sd_uom_meter" model="uom.uom">
            <field name="name">Meter (m)</field>
            <field name="category_id" ref="sd_uom_categ_length"/>
            <field name="factor">1</field>
            <field name="uom_type">reference</field>
            <field name="rounding">0.01</field>
        </record>

        <!-- ========== CENTIMETER ========== -->
        <record id="sd_uom_cm" model="uom.uom">
            <field name="name">Centimeter (cm)</field>
            <field name="category_id" ref="sd_uom_categ_length"/>
            <field name="factor">100</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">0.1</field>
        </record>

        <!-- ========== MILLIMETER ========== -->
        <record id="sd_uom_mm" model="uom.uom">
            <field name="name">Millimeter (mm)</field>
            <field name="category_id" ref="sd_uom_categ_length"/>
            <field name="factor">1000</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== FOOT ========== -->
        <record id="sd_uom_foot" model="uom.uom">
            <field name="name">Foot (ft)</field>
            <field name="category_id" ref="sd_uom_categ_length"/>
            <field name="factor">3.28084</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">0.01</field>
        </record>

        <!-- ========== INCH ========== -->
        <record id="sd_uom_inch" model="uom.uom">
            <field name="name">Inch (in)</field>
            <field name="category_id" ref="sd_uom_categ_length"/>
            <field name="factor">39.3701</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">0.1</field>
        </record>

    </data>
</odoo>
```

### 3.5 Pack Category UOMs

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UNIT OF MEASURES         -->
        <!-- Pack Category (Custom)                        -->
        <!-- ============================================== -->

        <!-- ========== PACK (Reference) ========== -->
        <record id="sd_uom_pack" model="uom.uom">
            <field name="name">Pack</field>
            <field name="category_id" ref="sd_uom_categ_pack"/>
            <field name="factor">1</field>
            <field name="uom_type">reference</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== INNER PACK ========== -->
        <record id="sd_uom_inner_pack" model="uom.uom">
            <field name="name">Inner Pack</field>
            <field name="category_id" ref="sd_uom_categ_pack"/>
            <field name="factor">1</field>
            <field name="uom_type">reference</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== OUTER CASE ========== -->
        <record id="sd_uom_outer_case" model="uom.uom">
            <field name="name">Outer Case</field>
            <field name="category_id" ref="sd_uom_categ_pack"/>
            <field name="factor_inv">6</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== MASTER CARTON ========== -->
        <record id="sd_uom_master_carton" model="uom.uom">
            <field name="name">Master Carton</field>
            <field name="category_id" ref="sd_uom_categ_pack"/>
            <field name="factor_inv">12</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== BUNDLE ========== -->
        <record id="sd_uom_bundle" model="uom.uom">
            <field name="name">Bundle</field>
            <field name="category_id" ref="sd_uom_categ_pack"/>
            <field name="factor_inv">10</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== SHRINK WRAP ========== -->
        <record id="sd_uom_shrink" model="uom.uom">
            <field name="name">Shrink Wrap</field>
            <field name="category_id" ref="sd_uom_categ_pack"/>
            <field name="factor_inv">4</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">1</field>
        </record>

    </data>
</odoo>
```

### 3.6 Time Category UOMs

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - UNIT OF MEASURES         -->
        <!-- Time Category                                 -->
        <!-- ============================================== -->

        <!-- ========== HOUR (Reference) ========== -->
        <record id="sd_uom_hour" model="uom.uom">
            <field name="name">Hour</field>
            <field name="category_id" ref="sd_uom_categ_time"/>
            <field name="factor">1</field>
            <field name="uom_type">reference</field>
            <field name="rounding">0.01</field>
        </record>

        <!-- ========== MINUTE ========== -->
        <record id="sd_uom_minute" model="uom.uom">
            <field name="name">Minute</field>
            <field name="category_id" ref="sd_uom_categ_time"/>
            <field name="factor">60</field>
            <field name="uom_type">smaller</field>
            <field name="rounding">1</field>
        </record>

        <!-- ========== DAY ========== -->
        <record id="sd_uom_day" model="uom.uom">
            <field name="name">Day</field>
            <field name="category_id" ref="sd_uom_categ_time"/>
            <field name="factor_inv">8</field>
            <field name="uom_type">bigger</field>
            <field name="rounding">0.5</field>
        </record>

    </data>
</odoo>
```

---

## 4. UOM Conversion Factors

### 4.1 Unit Category Conversions

| UOM | Factor | Type | Equivalent |
|-----|--------|------|------------|
| Piece (pcs) | 1 | Reference | 1 pcs |
| Dozen | 12 | Bigger | 12 pcs |
| Case (6 pcs) | 6 | Bigger | 6 pcs |
| Case (12 pcs) | 12 | Bigger | 12 pcs |
| Carton (24 pcs) | 24 | Bigger | 24 pcs |
| Carton (48 pcs) | 48 | Bigger | 48 pcs |
| Carton (96 pcs) | 96 | Bigger | 96 pcs |
| Half Pallet | 240 | Bigger | 240 pcs |
| Pallet | 480 | Bigger | 480 pcs |

### 4.2 Weight Category Conversions

| UOM | Factor | Type | Equivalent |
|-----|--------|------|------------|
| Kilogram (kg) | 1 | Reference | 1 kg |
| Gram | 0.001 | Smaller | 0.001 kg |
| Milligram | 0.000001 | Smaller | 0.000001 kg |
| Metric Ton | 1000 | Bigger | 1000 kg |
| Pound (lb) | 0.453592 | Smaller | 0.453592 kg |
| Bag (25 kg) | 25 | Bigger | 25 kg |
| Bag (50 kg) | 50 | Bigger | 50 kg |

### 4.3 Volume Category Conversions

| UOM | Factor | Type | Equivalent |
|-----|--------|------|------------|
| Liter (L) | 1 | Reference | 1 L |
| Milliliter (ml) | 0.001 | Smaller | 0.001 L |
| Gallon (US) | 3.78541 | Bigger | 3.78541 L |
| Cubic Meter (m³) | 1000 | Bigger | 1000 L |
| Drum (20L) | 20 | Bigger | 20 L |
| Barrel (200L) | 200 | Bigger | 200 L |

### 4.4 Length Category Conversions

| UOM | Factor | Type | Equivalent |
|-----|--------|------|------------|
| Meter (m) | 1 | Reference | 1 m |
| Centimeter (cm) | 0.01 | Smaller | 0.01 m |
| Millimeter (mm) | 0.001 | Smaller | 0.001 m |
| Foot (ft) | 0.3048 | Smaller | 0.3048 m |
| Inch (in) | 0.0254 | Smaller | 0.0254 m |

---

## 5. Product-UOM Mappings

### 5.1 Recommended UOM by Product Category

| Product Category | Sales UOM | Purchase UOM | Stock UOM |
|------------------|-----------|--------------|-----------|
| Baby Diapers | Pack | Carton (48) | Pack |
| Baby Wipes | Pack | Carton (24) | Pack |
| Adult Diapers | Pack | Carton (24) | Pack |
| Toothpaste | Piece | Case (12) | Piece |
| Toothbrush | Piece | Case (12) | Piece |
| Cleaning Products | Piece | Case (6) | Piece |
| Laundry Products | Piece | Case (12) | Piece |
| Beverages | Piece | Case (24) | Piece |
| Snacks | Pack | Carton (48) | Pack |
| Raw Materials | Kilogram | Bag (25 kg) | Kilogram |

### 5.2 UOM Selection Guidelines

1. **Sales UOM**: Use smallest sellable unit (Pack, Piece)
2. **Purchase UOM**: Use supplier's delivery unit (Carton, Case)
3. **Stock UOM**: Use smallest trackable unit (same as Sales UOM)

### 5.3 Example Product UOM Configuration

```
Product: Baby Diaper NB 10 pcs
├── Sales UOM: Pack (1 pack = 10 pcs)
├── Purchase UOM: Carton (48 pcs = 4.8 packs)
└── Stock UOM: Pack

Calculation:
- Customer orders 5 packs → 5 packs delivered
- Supplier ships 10 cartons → 48 packs received
```

---

## 6. Implementation Guidelines

### 6.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_uom/
   ├── __manifest__.py
   ├── __init__.py
   └── data/
       ├── uom_categories.xml
       ├── uom_unit.xml
       ├── uom_weight.xml
       ├── uom_volume.xml
       ├── uom_length.xml
       ├── uom_pack.xml
       └── uom_time.xml
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Unit of Measures',
       'version': '19.0.1.0.0',
       'category': 'Inventory/Inventory',
       'summary': 'UOM Configuration for Smart Distribution',
       'depends': ['uom', 'product'],
       'data': [
           'data/uom_categories.xml',
           'data/uom_unit.xml',
           'data/uom_weight.xml',
           'data/uom_volume.xml',
           'data/uom_length.xml',
           'data/uom_pack.xml',
           'data/uom_time.xml',
       ],
       'installable': True,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_uom -d smart_distribution
   ```

### 6.2 Verification Checklist

| Check | Expected Result |
|-------|-----------------|
| UOM Categories | 6 categories |
| UOM Count | ~35 UOMs |
| Conversions | All factors correct |
| Reference Units | One per category |

### 6.3 Common Issues and Solutions

| Issue | Solution |
|-------|----------|
| Conversion Error | Verify factor direction (smaller/bigger) |
| Rounding Issues | Adjust rounding precision |
| Wrong Category | Ensure UOM is in correct category |

---

## 7. Appendices

### Appendix A: UOM Quick Reference

| XML ID | Name | Category | Factor |
|--------|------|----------|--------|
| uom.product_uom_unit | Piece | Unit | 1 |
| sd_uom_dozen | Dozen | Unit | 12 |
| sd_uom_carton_24 | Carton (24) | Unit | 24 |
| sd_uom_carton_48 | Carton (48) | Unit | 48 |
| uom.product_uom_kgm | Kilogram | Weight | 1 |
| sd_uom_gram | Gram | Weight | 0.001 |
| sd_uom_ton | Metric Ton | Weight | 1000 |
| uom.product_uom_litre | Liter | Volume | 1 |
| sd_uom_ml | Milliliter | Volume | 0.001 |
| sd_uom_meter | Meter | Length | 1 |
| sd_uom_pack | Pack | Pack | 1 |
| sd_uom_hour | Hour | Time | 1 |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| ODOO-001 | Product Categories |
| MIG-001 | Master Data Import Templates |
| MOD-008 | Inventory Module Customizations |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-002: Unit of Measures Configuration*
