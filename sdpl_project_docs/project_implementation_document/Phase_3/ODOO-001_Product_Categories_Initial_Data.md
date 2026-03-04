# ODOO-001: Product Categories Initial Data

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-001 |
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
2. [Product Category Hierarchy](#2-product-category-hierarchy)
3. [Product Categories XML Configuration](#3-product-categories-xml-configuration)
4. [VAT Categories Configuration](#4-vat-categories-configuration)
5. [Category-Account Mappings](#5-category-account-mappings)
6. [Product Attributes Configuration](#6-product-attributes-configuration)
7. [Implementation Guidelines](#7-implementation-guidelines)
8. [Appendices](#8-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete product category configuration for Smart Distribution's Odoo 19 ERP implementation. It establishes:

- Hierarchical product category structure (7 main categories with sub-categories)
- VAT classification categories (Standard, Zero-Rated, Exempt, Non-VAT)
- Category-to-account mappings for inventory valuation
- Product attributes and variants configuration

### 1.2 Category Structure Overview

| Main Category | Sub-Categories | Products Est. |
|---------------|----------------|---------------|
| Baby Care | 3 | ~150 |
| Adult Care | 3 | ~80 |
| Household | 4 | ~100 |
| Food & Beverage | 4 | ~120 |
| Oral Care | 3 | ~60 |
| Medical | 3 | ~70 |
| Manufactured Products | 4 | ~50 |
| **Total** | **24** | **~630** |

### 1.3 VAT Categories

| VAT Category | Rate | Description |
|--------------|------|-------------|
| Standard Rated | 15% | Most FMCG products |
| Zero-Rated | 0% | Export items |
| Exempt | N/A | Essential items (if applicable) |
| Non-VAT | N/A | Non-taxable items |

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| CFG-002 | Bangladesh Chart of Accounts XML |
| ODOO-004 | Tax Configuration (VAT/AIT Rates) |
| MOD-004 | Bangladesh VAT/AIT Compliance |
| MIG-001 | Master Data Import Templates |

---

## 2. Product Category Hierarchy

### 2.1 Visual Hierarchy

```
All Products (Root)
│
├── Baby Care
│   ├── Baby Diapers
│   │   ├── Newborn (NB)
│   │   ├── Small (S)
│   │   ├── Medium (M)
│   │   ├── Large (L)
│   │   └── Extra Large (XL)
│   ├── Baby Wipes
│   │   ├── Regular Wipes
│   │   └── Sensitive Wipes
│   └── Baby Accessories
│       ├── Baby Bottles
│       ├── Baby Powder
│       └── Baby Lotion
│
├── Adult Care
│   ├── Adult Diapers
│   │   ├── Medium
│   │   ├── Large
│   │   └── Extra Large
│   ├── Incontinence Products
│   └── Personal Care
│
├── Household
│   ├── Cleaning Products
│   │   ├── Surface Cleaners
│   │   ├── Floor Cleaners
│   │   └── Bathroom Cleaners
│   ├── Laundry Products
│   │   ├── Detergent Powder
│   │   ├── Liquid Detergent
│   │   └── Fabric Softener
│   ├── Kitchen Products
│   └── Air Fresheners
│
├── Food & Beverage
│   ├── Beverages
│   │   ├── Juices
│   │   ├── Energy Drinks
│   │   └── Soft Drinks
│   ├── Snacks
│   ├── Dairy Products
│   └── Confectionery
│
├── Oral Care
│   ├── Toothpaste
│   ├── Toothbrush
│   └── Mouthwash
│
├── Medical
│   ├── First Aid
│   ├── OTC Medicines
│   └── Health Supplements
│
└── Manufactured Products
    ├── SD Brand Diapers
    ├── SD Brand Wipes
    ├── SD Brand Tissue
    └── Private Label Products
```

### 2.2 Category Code Convention

| Category Level | Code Format | Example |
|----------------|-------------|---------|
| Main Category | CAT-XX | CAT-01 (Baby Care) |
| Sub-Category L1 | CAT-XX-YY | CAT-01-01 (Baby Diapers) |
| Sub-Category L2 | CAT-XX-YY-ZZ | CAT-01-01-01 (Newborn) |

---

## 3. Product Categories XML Configuration

### 3.1 Main Categories XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - PRODUCT CATEGORIES       -->
        <!-- Document: ODOO-001                            -->
        <!-- Product Categories Initial Data               -->
        <!-- ============================================== -->

        <!-- ========== ROOT CATEGORY ========== -->

        <record id="sd_product_category_all" model="product.category">
            <field name="name">All Products</field>
            <field name="parent_id" eval="False"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4000"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5000"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1200"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- ========== MAIN CATEGORY: BABY CARE ========== -->

        <record id="sd_product_category_baby_care" model="product.category">
            <field name="name">Baby Care</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4001"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5001"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1201"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- Baby Diapers -->
        <record id="sd_product_category_baby_diapers" model="product.category">
            <field name="name">Baby Diapers</field>
            <field name="parent_id" ref="sd_product_category_baby_care"/>
        </record>

        <record id="sd_product_category_baby_diapers_nb" model="product.category">
            <field name="name">Newborn (NB)</field>
            <field name="parent_id" ref="sd_product_category_baby_diapers"/>
        </record>

        <record id="sd_product_category_baby_diapers_s" model="product.category">
            <field name="name">Small (S)</field>
            <field name="parent_id" ref="sd_product_category_baby_diapers"/>
        </record>

        <record id="sd_product_category_baby_diapers_m" model="product.category">
            <field name="name">Medium (M)</field>
            <field name="parent_id" ref="sd_product_category_baby_diapers"/>
        </record>

        <record id="sd_product_category_baby_diapers_l" model="product.category">
            <field name="name">Large (L)</field>
            <field name="parent_id" ref="sd_product_category_baby_diapers"/>
        </record>

        <record id="sd_product_category_baby_diapers_xl" model="product.category">
            <field name="name">Extra Large (XL)</field>
            <field name="parent_id" ref="sd_product_category_baby_diapers"/>
        </record>

        <!-- Baby Wipes -->
        <record id="sd_product_category_baby_wipes" model="product.category">
            <field name="name">Baby Wipes</field>
            <field name="parent_id" ref="sd_product_category_baby_care"/>
        </record>

        <record id="sd_product_category_baby_wipes_regular" model="product.category">
            <field name="name">Regular Wipes</field>
            <field name="parent_id" ref="sd_product_category_baby_wipes"/>
        </record>

        <record id="sd_product_category_baby_wipes_sensitive" model="product.category">
            <field name="name">Sensitive Wipes</field>
            <field name="parent_id" ref="sd_product_category_baby_wipes"/>
        </record>

        <!-- Baby Accessories -->
        <record id="sd_product_category_baby_accessories" model="product.category">
            <field name="name">Baby Accessories</field>
            <field name="parent_id" ref="sd_product_category_baby_care"/>
        </record>

        <!-- ========== MAIN CATEGORY: ADULT CARE ========== -->

        <record id="sd_product_category_adult_care" model="product.category">
            <field name="name">Adult Care</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4002"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5002"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1202"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- Adult Diapers -->
        <record id="sd_product_category_adult_diapers" model="product.category">
            <field name="name">Adult Diapers</field>
            <field name="parent_id" ref="sd_product_category_adult_care"/>
        </record>

        <record id="sd_product_category_adult_diapers_m" model="product.category">
            <field name="name">Medium</field>
            <field name="parent_id" ref="sd_product_category_adult_diapers"/>
        </record>

        <record id="sd_product_category_adult_diapers_l" model="product.category">
            <field name="name">Large</field>
            <field name="parent_id" ref="sd_product_category_adult_diapers"/>
        </record>

        <record id="sd_product_category_adult_diapers_xl" model="product.category">
            <field name="name">Extra Large</field>
            <field name="parent_id" ref="sd_product_category_adult_diapers"/>
        </record>

        <!-- Incontinence Products -->
        <record id="sd_product_category_incontinence" model="product.category">
            <field name="name">Incontinence Products</field>
            <field name="parent_id" ref="sd_product_category_adult_care"/>
        </record>

        <!-- Personal Care -->
        <record id="sd_product_category_personal_care" model="product.category">
            <field name="name">Personal Care</field>
            <field name="parent_id" ref="sd_product_category_adult_care"/>
        </record>

        <!-- ========== MAIN CATEGORY: HOUSEHOLD ========== -->

        <record id="sd_product_category_household" model="product.category">
            <field name="name">Household</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4003"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5003"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1203"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- Cleaning Products -->
        <record id="sd_product_category_cleaning" model="product.category">
            <field name="name">Cleaning Products</field>
            <field name="parent_id" ref="sd_product_category_household"/>
        </record>

        <record id="sd_product_category_cleaning_surface" model="product.category">
            <field name="name">Surface Cleaners</field>
            <field name="parent_id" ref="sd_product_category_cleaning"/>
        </record>

        <record id="sd_product_category_cleaning_floor" model="product.category">
            <field name="name">Floor Cleaners</field>
            <field name="parent_id" ref="sd_product_category_cleaning"/>
        </record>

        <record id="sd_product_category_cleaning_bathroom" model="product.category">
            <field name="name">Bathroom Cleaners</field>
            <field name="parent_id" ref="sd_product_category_cleaning"/>
        </record>

        <!-- Laundry Products -->
        <record id="sd_product_category_laundry" model="product.category">
            <field name="name">Laundry Products</field>
            <field name="parent_id" ref="sd_product_category_household"/>
        </record>

        <record id="sd_product_category_laundry_powder" model="product.category">
            <field name="name">Detergent Powder</field>
            <field name="parent_id" ref="sd_product_category_laundry"/>
        </record>

        <record id="sd_product_category_laundry_liquid" model="product.category">
            <field name="name">Liquid Detergent</field>
            <field name="parent_id" ref="sd_product_category_laundry"/>
        </record>

        <record id="sd_product_category_laundry_softener" model="product.category">
            <field name="name">Fabric Softener</field>
            <field name="parent_id" ref="sd_product_category_laundry"/>
        </record>

        <!-- Kitchen Products -->
        <record id="sd_product_category_kitchen" model="product.category">
            <field name="name">Kitchen Products</field>
            <field name="parent_id" ref="sd_product_category_household"/>
        </record>

        <!-- Air Fresheners -->
        <record id="sd_product_category_air_fresheners" model="product.category">
            <field name="name">Air Fresheners</field>
            <field name="parent_id" ref="sd_product_category_household"/>
        </record>

        <!-- ========== MAIN CATEGORY: FOOD & BEVERAGE ========== -->

        <record id="sd_product_category_food_beverage" model="product.category">
            <field name="name">Food &amp; Beverage</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4004"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5004"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1204"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- Beverages -->
        <record id="sd_product_category_beverages" model="product.category">
            <field name="name">Beverages</field>
            <field name="parent_id" ref="sd_product_category_food_beverage"/>
        </record>

        <record id="sd_product_category_beverages_juice" model="product.category">
            <field name="name">Juices</field>
            <field name="parent_id" ref="sd_product_category_beverages"/>
        </record>

        <record id="sd_product_category_beverages_energy" model="product.category">
            <field name="name">Energy Drinks</field>
            <field name="parent_id" ref="sd_product_category_beverages"/>
        </record>

        <record id="sd_product_category_beverages_soft" model="product.category">
            <field name="name">Soft Drinks</field>
            <field name="parent_id" ref="sd_product_category_beverages"/>
        </record>

        <!-- Snacks -->
        <record id="sd_product_category_snacks" model="product.category">
            <field name="name">Snacks</field>
            <field name="parent_id" ref="sd_product_category_food_beverage"/>
        </record>

        <!-- Dairy Products -->
        <record id="sd_product_category_dairy" model="product.category">
            <field name="name">Dairy Products</field>
            <field name="parent_id" ref="sd_product_category_food_beverage"/>
        </record>

        <!-- Confectionery -->
        <record id="sd_product_category_confectionery" model="product.category">
            <field name="name">Confectionery</field>
            <field name="parent_id" ref="sd_product_category_food_beverage"/>
        </record>

        <!-- ========== MAIN CATEGORY: ORAL CARE ========== -->

        <record id="sd_product_category_oral_care" model="product.category">
            <field name="name">Oral Care</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4005"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5005"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1200"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- Toothpaste -->
        <record id="sd_product_category_toothpaste" model="product.category">
            <field name="name">Toothpaste</field>
            <field name="parent_id" ref="sd_product_category_oral_care"/>
        </record>

        <!-- Toothbrush -->
        <record id="sd_product_category_toothbrush" model="product.category">
            <field name="name">Toothbrush</field>
            <field name="parent_id" ref="sd_product_category_oral_care"/>
        </record>

        <!-- Mouthwash -->
        <record id="sd_product_category_mouthwash" model="product.category">
            <field name="name">Mouthwash</field>
            <field name="parent_id" ref="sd_product_category_oral_care"/>
        </record>

        <!-- ========== MAIN CATEGORY: MEDICAL ========== -->

        <record id="sd_product_category_medical" model="product.category">
            <field name="name">Medical</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4006"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5006"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1200"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- First Aid -->
        <record id="sd_product_category_first_aid" model="product.category">
            <field name="name">First Aid</field>
            <field name="parent_id" ref="sd_product_category_medical"/>
        </record>

        <!-- OTC Medicines -->
        <record id="sd_product_category_otc" model="product.category">
            <field name="name">OTC Medicines</field>
            <field name="parent_id" ref="sd_product_category_medical"/>
        </record>

        <!-- Health Supplements -->
        <record id="sd_product_category_supplements" model="product.category">
            <field name="name">Health Supplements</field>
            <field name="parent_id" ref="sd_product_category_medical"/>
        </record>

        <!-- ========== MAIN CATEGORY: MANUFACTURED PRODUCTS ========== -->

        <record id="sd_product_category_manufactured" model="product.category">
            <field name="name">Manufactured Products</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4010"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5010"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1200"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- SD Brand Diapers -->
        <record id="sd_product_category_sd_diapers" model="product.category">
            <field name="name">SD Brand Diapers</field>
            <field name="parent_id" ref="sd_product_category_manufactured"/>
        </record>

        <!-- SD Brand Wipes -->
        <record id="sd_product_category_sd_wipes" model="product.category">
            <field name="name">SD Brand Wipes</field>
            <field name="parent_id" ref="sd_product_category_manufactured"/>
        </record>

        <!-- SD Brand Tissue -->
        <record id="sd_product_category_sd_tissue" model="product.category">
            <field name="name">SD Brand Tissue</field>
            <field name="parent_id" ref="sd_product_category_manufactured"/>
        </record>

        <!-- Private Label Products -->
        <record id="sd_product_category_private_label" model="product.category">
            <field name="name">Private Label Products</field>
            <field name="parent_id" ref="sd_product_category_manufactured"/>
        </record>

        <!-- ========== RAW MATERIALS CATEGORY ========== -->

        <record id="sd_product_category_raw_materials" model="product.category">
            <field name="name">Raw Materials</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4900"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5120"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1210"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

        <!-- ========== PACKAGING MATERIALS CATEGORY ========== -->

        <record id="sd_product_category_packaging" model="product.category">
            <field name="name">Packaging Materials</field>
            <field name="parent_id" ref="sd_product_category_all"/>
            <field name="property_cost_method">average</field>
            <field name="property_valuation">real_time</field>
            <field name="property_account_income_categ_id" ref="sd_coa.sd_account_4900"/>
            <field name="property_account_expense_categ_id" ref="sd_coa.sd_account_5130"/>
            <field name="property_stock_valuation_account_id" ref="sd_coa.sd_account_1212"/>
            <field name="property_stock_account_input_categ_id" ref="sd_coa.sd_account_1220"/>
            <field name="property_stock_account_output_categ_id" ref="sd_coa.sd_account_1220"/>
        </record>

    </data>
</odoo>
```

---

## 4. VAT Categories Configuration

### 4.1 VAT Category Overview

| Category | VAT Rate | Applicable To |
|----------|----------|---------------|
| Standard Rated | 15% | Most products |
| Zero-Rated | 0% | Exports |
| Exempt | N/A | Essential goods |
| Non-VAT | N/A | Non-taxable |

### 4.2 VAT Categories XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - VAT CATEGORIES           -->
        <!-- Bangladesh VAT Classification                 -->
        <!-- ============================================== -->

        <!-- VAT Category Field on Product Category -->
        <!-- Note: This requires a custom field x_sd_vat_category -->

        <!-- Standard Rated (15%) -->
        <record id="sd_vat_category_standard" model="sd.vat.category">
            <field name="name">Standard Rated</field>
            <field name="code">STD</field>
            <field name="rate">15.0</field>
            <field name="description">Standard VAT rate for most FMCG products</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Zero-Rated (0%) -->
        <record id="sd_vat_category_zero" model="sd.vat.category">
            <field name="name">Zero-Rated</field>
            <field name="code">ZERO</field>
            <field name="rate">0.0</field>
            <field name="description">Zero VAT for export items</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Exempt -->
        <record id="sd_vat_category_exempt" model="sd.vat.category">
            <field name="name">Exempt</field>
            <field name="code">EXEMPT</field>
            <field name="rate">0.0</field>
            <field name="description">VAT exempt essential items</field>
            <field name="active" eval="True"/>
        </record>

        <!-- Non-VAT -->
        <record id="sd_vat_category_non_vat" model="sd.vat.category">
            <field name="name">Non-VAT</field>
            <field name="code">NONVAT</field>
            <field name="rate">0.0</field>
            <field name="description">Items outside VAT scope</field>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

### 4.3 Product Category VAT Mapping

| Product Category | Default VAT Category |
|------------------|---------------------|
| Baby Care | Standard Rated |
| Adult Care | Standard Rated |
| Household | Standard Rated |
| Food & Beverage | Standard Rated |
| Oral Care | Standard Rated |
| Medical | Standard Rated |
| Manufactured Products | Standard Rated |
| Raw Materials | Standard Rated |
| Packaging Materials | Standard Rated |

---

## 5. Category-Account Mappings

### 5.1 Account Mapping Summary

| Category | Income Account | Expense Account | Stock Valuation |
|----------|----------------|-----------------|-----------------|
| All Products | 4000 | 5000 | 1200 |
| Baby Care | 4001 | 5001 | 1201 |
| Adult Care | 4002 | 5002 | 1202 |
| Household | 4003 | 5003 | 1203 |
| Food & Beverage | 4004 | 5004 | 1204 |
| Oral Care | 4005 | 5005 | 1200 |
| Medical | 4006 | 5006 | 1200 |
| Manufactured | 4010 | 5010 | 1200 |
| Raw Materials | 4900 | 5120 | 1210 |
| Packaging | 4900 | 5130 | 1212 |

### 5.2 Stock Account Configuration

| Account Type | Account Code | Account Name |
|--------------|--------------|--------------|
| Stock Input | 1220 | Inventory - In Transit |
| Stock Output | 1220 | Inventory - In Transit |
| Stock Valuation | 1200-1212 | Inventory accounts |
| Price Difference | 1230 | Inventory Valuation Adjustment |

---

## 6. Product Attributes Configuration

### 6.1 Product Attributes XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - PRODUCT ATTRIBUTES       -->
        <!-- For Product Variants Configuration            -->
        <!-- ============================================== -->

        <!-- ========== SIZE ATTRIBUTE ========== -->

        <record id="sd_product_attribute_size" model="product.attribute">
            <field name="name">Size</field>
            <field name="display_type">radio</field>
            <field name="create_variant">always</field>
        </record>

        <!-- Diaper Sizes -->
        <record id="sd_product_attribute_value_nb" model="product.attribute.value">
            <field name="name">Newborn (NB)</field>
            <field name="attribute_id" ref="sd_product_attribute_size"/>
            <field name="sequence">1</field>
        </record>

        <record id="sd_product_attribute_value_s" model="product.attribute.value">
            <field name="name">Small (S)</field>
            <field name="attribute_id" ref="sd_product_attribute_size"/>
            <field name="sequence">2</field>
        </record>

        <record id="sd_product_attribute_value_m" model="product.attribute.value">
            <field name="name">Medium (M)</field>
            <field name="attribute_id" ref="sd_product_attribute_size"/>
            <field name="sequence">3</field>
        </record>

        <record id="sd_product_attribute_value_l" model="product.attribute.value">
            <field name="name">Large (L)</field>
            <field name="attribute_id" ref="sd_product_attribute_size"/>
            <field name="sequence">4</field>
        </record>

        <record id="sd_product_attribute_value_xl" model="product.attribute.value">
            <field name="name">Extra Large (XL)</field>
            <field name="attribute_id" ref="sd_product_attribute_size"/>
            <field name="sequence">5</field>
        </record>

        <record id="sd_product_attribute_value_xxl" model="product.attribute.value">
            <field name="name">XXL</field>
            <field name="attribute_id" ref="sd_product_attribute_size"/>
            <field name="sequence">6</field>
        </record>

        <!-- ========== PACK SIZE ATTRIBUTE ========== -->

        <record id="sd_product_attribute_pack" model="product.attribute">
            <field name="name">Pack Size</field>
            <field name="display_type">radio</field>
            <field name="create_variant">always</field>
        </record>

        <record id="sd_product_attribute_value_pack_10" model="product.attribute.value">
            <field name="name">10 pcs</field>
            <field name="attribute_id" ref="sd_product_attribute_pack"/>
            <field name="sequence">1</field>
        </record>

        <record id="sd_product_attribute_value_pack_20" model="product.attribute.value">
            <field name="name">20 pcs</field>
            <field name="attribute_id" ref="sd_product_attribute_pack"/>
            <field name="sequence">2</field>
        </record>

        <record id="sd_product_attribute_value_pack_30" model="product.attribute.value">
            <field name="name">30 pcs</field>
            <field name="attribute_id" ref="sd_product_attribute_pack"/>
            <field name="sequence">3</field>
        </record>

        <record id="sd_product_attribute_value_pack_40" model="product.attribute.value">
            <field name="name">40 pcs</field>
            <field name="attribute_id" ref="sd_product_attribute_pack"/>
            <field name="sequence">4</field>
        </record>

        <record id="sd_product_attribute_value_pack_50" model="product.attribute.value">
            <field name="name">50 pcs</field>
            <field name="attribute_id" ref="sd_product_attribute_pack"/>
            <field name="sequence">5</field>
        </record>

        <record id="sd_product_attribute_value_pack_100" model="product.attribute.value">
            <field name="name">100 pcs</field>
            <field name="attribute_id" ref="sd_product_attribute_pack"/>
            <field name="sequence">6</field>
        </record>

        <!-- ========== FLAVOR ATTRIBUTE ========== -->

        <record id="sd_product_attribute_flavor" model="product.attribute">
            <field name="name">Flavor</field>
            <field name="display_type">radio</field>
            <field name="create_variant">always</field>
        </record>

        <record id="sd_product_attribute_value_original" model="product.attribute.value">
            <field name="name">Original</field>
            <field name="attribute_id" ref="sd_product_attribute_flavor"/>
            <field name="sequence">1</field>
        </record>

        <record id="sd_product_attribute_value_mint" model="product.attribute.value">
            <field name="name">Mint</field>
            <field name="attribute_id" ref="sd_product_attribute_flavor"/>
            <field name="sequence">2</field>
        </record>

        <record id="sd_product_attribute_value_lemon" model="product.attribute.value">
            <field name="name">Lemon</field>
            <field name="attribute_id" ref="sd_product_attribute_flavor"/>
            <field name="sequence">3</field>
        </record>

        <record id="sd_product_attribute_value_lavender" model="product.attribute.value">
            <field name="name">Lavender</field>
            <field name="attribute_id" ref="sd_product_attribute_flavor"/>
            <field name="sequence">4</field>
        </record>

        <!-- ========== SCENT ATTRIBUTE ========== -->

        <record id="sd_product_attribute_scent" model="product.attribute">
            <field name="name">Scent</field>
            <field name="display_type">radio</field>
            <field name="create_variant">dynamic</field>
        </record>

        <record id="sd_product_attribute_value_unscented" model="product.attribute.value">
            <field name="name">Unscented</field>
            <field name="attribute_id" ref="sd_product_attribute_scent"/>
            <field name="sequence">1</field>
        </record>

        <record id="sd_product_attribute_value_fresh" model="product.attribute.value">
            <field name="name">Fresh</field>
            <field name="attribute_id" ref="sd_product_attribute_scent"/>
            <field name="sequence">2</field>
        </record>

        <record id="sd_product_attribute_value_floral" model="product.attribute.value">
            <field name="name">Floral</field>
            <field name="attribute_id" ref="sd_product_attribute_scent"/>
            <field name="sequence">3</field>
        </record>

        <!-- ========== BRAND ATTRIBUTE ========== -->

        <record id="sd_product_attribute_brand" model="product.attribute">
            <field name="name">Brand</field>
            <field name="display_type">select</field>
            <field name="create_variant">no_variant</field>
        </record>

        <record id="sd_product_attribute_value_sd_brand" model="product.attribute.value">
            <field name="name">Smart Distribution</field>
            <field name="attribute_id" ref="sd_product_attribute_brand"/>
            <field name="sequence">1</field>
        </record>

        <record id="sd_product_attribute_value_imported" model="product.attribute.value">
            <field name="name">Imported</field>
            <field name="attribute_id" ref="sd_product_attribute_brand"/>
            <field name="sequence">2</field>
        </record>

    </data>
</odoo>
```

---

## 7. Implementation Guidelines

### 7.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_product_categories/
   ├── __manifest__.py
   ├── __init__.py
   ├── models/
   │   ├── __init__.py
   │   └── vat_category.py
   ├── data/
   │   ├── product_categories.xml
   │   ├── vat_categories.xml
   │   └── product_attributes.xml
   └── security/
       └── ir.model.access.csv
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Product Categories',
       'version': '19.0.1.0.0',
       'category': 'Inventory/Inventory',
       'summary': 'Product Categories for Smart Distribution',
       'depends': ['product', 'stock_account', 'sd_coa'],
       'data': [
           'security/ir.model.access.csv',
           'data/vat_categories.xml',
           'data/product_categories.xml',
           'data/product_attributes.xml',
       ],
       'installable': True,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_product_categories -d smart_distribution
   ```

### 7.2 Verification Checklist

| Check | Expected Result |
|-------|-----------------|
| Category Count | ~50 categories |
| Hierarchy Depth | Max 4 levels |
| Account Mappings | All categories linked |
| VAT Categories | 4 categories |
| Attributes | 5 attributes |

### 7.3 Product Creation Guidelines

1. **Select Appropriate Category**
   - Use most specific sub-category
   - Verify account mappings

2. **Set VAT Category**
   - Default: Standard Rated (15%)
   - Change only if applicable

3. **Configure Variants**
   - Use Size for diapers
   - Use Pack Size for bulk items
   - Use Flavor/Scent as needed

---

## 8. Appendices

### Appendix A: Category ID Reference

| Category | XML ID |
|----------|--------|
| All Products | sd_product_category_all |
| Baby Care | sd_product_category_baby_care |
| Baby Diapers | sd_product_category_baby_diapers |
| Adult Care | sd_product_category_adult_care |
| Household | sd_product_category_household |
| Food & Beverage | sd_product_category_food_beverage |
| Oral Care | sd_product_category_oral_care |
| Medical | sd_product_category_medical |
| Manufactured | sd_product_category_manufactured |
| Raw Materials | sd_product_category_raw_materials |
| Packaging | sd_product_category_packaging |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| CFG-002 | Chart of Accounts |
| ODOO-004 | Tax Configuration |
| MIG-001 | Master Data Import Templates |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-001: Product Categories Initial Data*
