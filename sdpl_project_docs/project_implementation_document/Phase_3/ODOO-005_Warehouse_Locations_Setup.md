# ODOO-005: Warehouse Locations Setup

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ODOO-005 |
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
2. [Warehouse Structure Overview](#2-warehouse-structure-overview)
3. [Warehouse Definitions XML](#3-warehouse-definitions-xml)
4. [Stock Location Hierarchy](#4-stock-location-hierarchy)
5. [Route Configuration](#5-route-configuration)
6. [Operation Types Configuration](#6-operation-types-configuration)
7. [Implementation Guidelines](#7-implementation-guidelines)
8. [Appendices](#8-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides the complete warehouse and stock location configuration for Smart Distribution's Odoo 19 ERP implementation. It establishes:

- 3 physical warehouse definitions
- Hierarchical location structure with zones
- Stock movement routes
- Operation types for receipts, deliveries, and internal transfers

### 1.2 Warehouse Overview

| Code | Warehouse Name | Location | Type |
|------|----------------|----------|------|
| WH-DM | Dhaka Main Warehouse | Dhaka | Primary |
| WH-DS | Dhaka Secondary Warehouse | Dhaka | Buffer/Overflow |
| WH-CG | Chittagong Warehouse | Chittagong | Regional |

### 1.3 Key Features

- **FEFO (First Expiry, First Out)** for perishable goods
- **Multi-zone storage** with dedicated areas
- **Quarantine locations** for quality holds
- **Inter-warehouse transfers** for stock balancing
- **Raw material** and **finished goods** segregation

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| MOD-008 | Inventory Module Customizations |
| CFG-002 | Bangladesh Chart of Accounts XML |
| FND-001 | System Architecture Document |

---

## 2. Warehouse Structure Overview

### 2.1 Visual Hierarchy

```
Smart Distribution Locations
│
├── WH-DM: Dhaka Main Warehouse
│   ├── Stock
│   │   ├── Zone A - Baby Care
│   │   ├── Zone B - Adult Care
│   │   ├── Zone C - Household
│   │   ├── Zone D - Food & Beverage
│   │   └── Zone E - General
│   ├── Input (Receiving)
│   ├── Output (Shipping)
│   ├── Quality Control
│   ├── Quarantine
│   ├── Raw Materials
│   ├── WIP (Work in Progress)
│   ├── Production Output
│   └── Returns
│
├── WH-DS: Dhaka Secondary Warehouse
│   ├── Stock
│   ├── Input
│   └── Output
│
├── WH-CG: Chittagong Warehouse
│   ├── Stock
│   │   ├── Zone A - Import Holding
│   │   └── Zone B - General Stock
│   ├── Input
│   ├── Output
│   └── Quarantine
│
├── Transit Locations
│   ├── Inter-Warehouse Transit
│   └── In-Transit (Delivery)
│
├── Partner Locations
│   ├── Customers
│   └── Vendors
│
└── Virtual Locations
    ├── Inventory Loss
    ├── Procurement
    ├── Production
    └── Scrap
```

### 2.2 Location Types

| Type | Purpose | Examples |
|------|---------|----------|
| Internal | Physical storage | Stock zones, Quarantine |
| View | Grouping (non-storage) | Warehouse parent |
| Customer | Sales destination | Customer locations |
| Supplier | Purchase source | Vendor locations |
| Transit | Between warehouses | Inter-warehouse |
| Production | Manufacturing | WIP, Production |
| Inventory Loss | Adjustments | Scrap, Loss |

---

## 3. Warehouse Definitions XML

### 3.1 Main Warehouses Configuration

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - WAREHOUSE DEFINITIONS    -->
        <!-- Document: ODOO-005                            -->
        <!-- Warehouse Locations Setup                     -->
        <!-- ============================================== -->

        <!-- ========== DHAKA MAIN WAREHOUSE ========== -->

        <record id="sd_warehouse_dhaka_main" model="stock.warehouse">
            <field name="name">Dhaka Main Warehouse</field>
            <field name="code">WH-DM</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="partner_id" ref="base.main_partner"/>
            <field name="reception_steps">two_steps</field>
            <field name="delivery_steps">pick_pack_ship</field>
            <field name="manufacture_steps">pbm_sam</field>
            <field name="buy_to_resupply" eval="True"/>
            <field name="manufacture_to_resupply" eval="True"/>
        </record>

        <!-- ========== DHAKA SECONDARY WAREHOUSE ========== -->

        <record id="sd_warehouse_dhaka_secondary" model="stock.warehouse">
            <field name="name">Dhaka Secondary Warehouse</field>
            <field name="code">WH-DS</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="partner_id" ref="base.main_partner"/>
            <field name="reception_steps">one_step</field>
            <field name="delivery_steps">ship_only</field>
            <field name="buy_to_resupply" eval="False"/>
            <field name="manufacture_to_resupply" eval="False"/>
        </record>

        <!-- ========== CHITTAGONG WAREHOUSE ========== -->

        <record id="sd_warehouse_chittagong" model="stock.warehouse">
            <field name="name">Chittagong Warehouse</field>
            <field name="code">WH-CG</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="partner_id" ref="base.main_partner"/>
            <field name="reception_steps">two_steps</field>
            <field name="delivery_steps">pick_ship</field>
            <field name="buy_to_resupply" eval="True"/>
            <field name="manufacture_to_resupply" eval="False"/>
        </record>

    </data>
</odoo>
```

### 3.2 Warehouse Configuration Summary

| Warehouse | Code | Reception | Delivery | Manufacturing |
|-----------|------|-----------|----------|---------------|
| Dhaka Main | WH-DM | 2-step (QC) | Pick-Pack-Ship | With BOM |
| Dhaka Secondary | WH-DS | 1-step | Ship Only | N/A |
| Chittagong | WH-CG | 2-step (QC) | Pick-Ship | N/A |

---

## 4. Stock Location Hierarchy

### 4.1 Dhaka Main Warehouse Locations

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- DHAKA MAIN WAREHOUSE - STOCK LOCATIONS        -->
        <!-- ============================================== -->

        <!-- Parent View Location (Auto-created with warehouse) -->
        <!-- Reference: stock.stock_location_14 or similar -->

        <!-- ========== STOCK ZONES ========== -->

        <record id="sd_location_dm_stock" model="stock.location">
            <field name="name">Stock</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone A - Baby Care -->
        <record id="sd_location_dm_zone_a" model="stock.location">
            <field name="name">Zone A - Baby Care</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_location_dm_zone_a_shelf_1" model="stock.location">
            <field name="name">Shelf A1</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_zone_a"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_location_dm_zone_a_shelf_2" model="stock.location">
            <field name="name">Shelf A2</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_zone_a"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_location_dm_zone_a_shelf_3" model="stock.location">
            <field name="name">Shelf A3</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_zone_a"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone B - Adult Care -->
        <record id="sd_location_dm_zone_b" model="stock.location">
            <field name="name">Zone B - Adult Care</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_location_dm_zone_b_shelf_1" model="stock.location">
            <field name="name">Shelf B1</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_zone_b"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <record id="sd_location_dm_zone_b_shelf_2" model="stock.location">
            <field name="name">Shelf B2</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_zone_b"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone C - Household -->
        <record id="sd_location_dm_zone_c" model="stock.location">
            <field name="name">Zone C - Household</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone D - Food & Beverage (Temperature Controlled) -->
        <record id="sd_location_dm_zone_d" model="stock.location">
            <field name="name">Zone D - Food &amp; Beverage</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone E - General -->
        <record id="sd_location_dm_zone_e" model="stock.location">
            <field name="name">Zone E - General</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== INPUT/RECEIVING LOCATION ========== -->

        <record id="sd_location_dm_input" model="stock.location">
            <field name="name">Input</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== OUTPUT/SHIPPING LOCATION ========== -->

        <record id="sd_location_dm_output" model="stock.location">
            <field name="name">Output</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Packing Area -->
        <record id="sd_location_dm_packing" model="stock.location">
            <field name="name">Packing Area</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_dm_output"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== QUALITY CONTROL LOCATION ========== -->

        <record id="sd_location_dm_qc" model="stock.location">
            <field name="name">Quality Control</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== QUARANTINE LOCATION ========== -->

        <record id="sd_location_dm_quarantine" model="stock.location">
            <field name="name">Quarantine</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
            <field name="scrap_location" eval="False"/>
        </record>

        <!-- ========== RAW MATERIALS LOCATION ========== -->

        <record id="sd_location_dm_raw_materials" model="stock.location">
            <field name="name">Raw Materials</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== WORK IN PROGRESS (WIP) ========== -->

        <record id="sd_location_dm_wip" model="stock.location">
            <field name="name">Work in Progress</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== PRODUCTION OUTPUT ========== -->

        <record id="sd_location_dm_production" model="stock.location">
            <field name="name">Production Output</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== RETURNS LOCATION ========== -->

        <record id="sd_location_dm_returns" model="stock.location">
            <field name="name">Returns</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_main_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 4.2 Dhaka Secondary Warehouse Locations

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- DHAKA SECONDARY WAREHOUSE - STOCK LOCATIONS   -->
        <!-- ============================================== -->

        <!-- Stock -->
        <record id="sd_location_ds_stock" model="stock.location">
            <field name="name">Stock</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_secondary_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Overflow Storage -->
        <record id="sd_location_ds_overflow" model="stock.location">
            <field name="name">Overflow Storage</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_ds_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Bulk Storage -->
        <record id="sd_location_ds_bulk" model="stock.location">
            <field name="name">Bulk Storage</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_ds_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Input -->
        <record id="sd_location_ds_input" model="stock.location">
            <field name="name">Input</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_secondary_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Output -->
        <record id="sd_location_ds_output" model="stock.location">
            <field name="name">Output</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_dhaka_secondary_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 4.3 Chittagong Warehouse Locations

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- CHITTAGONG WAREHOUSE - STOCK LOCATIONS        -->
        <!-- ============================================== -->

        <!-- Stock -->
        <record id="sd_location_cg_stock" model="stock.location">
            <field name="name">Stock</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_chittagong_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone A - Import Holding -->
        <record id="sd_location_cg_zone_a" model="stock.location">
            <field name="name">Zone A - Import Holding</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_cg_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Zone B - General Stock -->
        <record id="sd_location_cg_zone_b" model="stock.location">
            <field name="name">Zone B - General Stock</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_location_cg_stock"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Input -->
        <record id="sd_location_cg_input" model="stock.location">
            <field name="name">Input</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_chittagong_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Output -->
        <record id="sd_location_cg_output" model="stock.location">
            <field name="name">Output</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_chittagong_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Quality Control -->
        <record id="sd_location_cg_qc" model="stock.location">
            <field name="name">Quality Control</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_chittagong_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Quarantine -->
        <record id="sd_location_cg_quarantine" model="stock.location">
            <field name="name">Quarantine</field>
            <field name="usage">internal</field>
            <field name="location_id" ref="sd_warehouse_chittagong_view"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

### 4.4 Transit and Virtual Locations

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- TRANSIT AND VIRTUAL LOCATIONS                 -->
        <!-- ============================================== -->

        <!-- ========== INTER-WAREHOUSE TRANSIT ========== -->

        <record id="sd_location_transit_inter_wh" model="stock.location">
            <field name="name">Inter-Warehouse Transit</field>
            <field name="usage">transit</field>
            <field name="location_id" ref="stock.stock_location_locations"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Transit: Dhaka Main to Dhaka Secondary -->
        <record id="sd_location_transit_dm_ds" model="stock.location">
            <field name="name">Transit DM → DS</field>
            <field name="usage">transit</field>
            <field name="location_id" ref="sd_location_transit_inter_wh"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Transit: Dhaka Main to Chittagong -->
        <record id="sd_location_transit_dm_cg" model="stock.location">
            <field name="name">Transit DM → CG</field>
            <field name="usage">transit</field>
            <field name="location_id" ref="sd_location_transit_inter_wh"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Transit: Chittagong to Dhaka Main -->
        <record id="sd_location_transit_cg_dm" model="stock.location">
            <field name="name">Transit CG → DM</field>
            <field name="usage">transit</field>
            <field name="location_id" ref="sd_location_transit_inter_wh"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== VIRTUAL LOCATIONS ========== -->

        <!-- Scrap Location -->
        <record id="sd_location_scrap" model="stock.location">
            <field name="name">Scrap</field>
            <field name="usage">inventory</field>
            <field name="location_id" ref="stock.stock_location_locations_virtual"/>
            <field name="scrap_location" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Inventory Adjustment -->
        <record id="sd_location_adjustment" model="stock.location">
            <field name="name">Inventory Adjustment</field>
            <field name="usage">inventory</field>
            <field name="location_id" ref="stock.stock_location_locations_virtual"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Expired Products -->
        <record id="sd_location_expired" model="stock.location">
            <field name="name">Expired Products</field>
            <field name="usage">inventory</field>
            <field name="location_id" ref="stock.stock_location_locations_virtual"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 5. Route Configuration

### 5.1 Inter-Warehouse Transfer Routes

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - STOCK ROUTES             -->
        <!-- ============================================== -->

        <!-- ========== DHAKA MAIN → DHAKA SECONDARY ========== -->

        <record id="sd_route_dm_to_ds" model="stock.route">
            <field name="name">Transfer: Dhaka Main → Dhaka Secondary</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">10</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_rule_dm_to_ds" model="stock.rule">
            <field name="name">DM → DS Transfer</field>
            <field name="route_id" ref="sd_route_dm_to_ds"/>
            <field name="action">pull</field>
            <field name="picking_type_id" ref="sd_picking_type_dm_internal"/>
            <field name="location_src_id" ref="sd_location_dm_stock"/>
            <field name="location_dest_id" ref="sd_location_transit_dm_ds"/>
            <field name="procure_method">make_to_stock</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== DHAKA MAIN → CHITTAGONG ========== -->

        <record id="sd_route_dm_to_cg" model="stock.route">
            <field name="name">Transfer: Dhaka Main → Chittagong</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">20</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_rule_dm_to_cg" model="stock.rule">
            <field name="name">DM → CG Transfer</field>
            <field name="route_id" ref="sd_route_dm_to_cg"/>
            <field name="action">pull</field>
            <field name="picking_type_id" ref="sd_picking_type_dm_internal"/>
            <field name="location_src_id" ref="sd_location_dm_stock"/>
            <field name="location_dest_id" ref="sd_location_transit_dm_cg"/>
            <field name="procure_method">make_to_stock</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CHITTAGONG → DHAKA MAIN ========== -->

        <record id="sd_route_cg_to_dm" model="stock.route">
            <field name="name">Transfer: Chittagong → Dhaka Main</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">30</field>
            <field name="active" eval="True"/>
        </record>

        <record id="sd_rule_cg_to_dm" model="stock.rule">
            <field name="name">CG → DM Transfer</field>
            <field name="route_id" ref="sd_route_cg_to_dm"/>
            <field name="action">pull</field>
            <field name="picking_type_id" ref="sd_picking_type_cg_internal"/>
            <field name="location_src_id" ref="sd_location_cg_stock"/>
            <field name="location_dest_id" ref="sd_location_transit_cg_dm"/>
            <field name="procure_method">make_to_stock</field>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== DROP SHIPPING ROUTE ========== -->

        <record id="sd_route_dropship" model="stock.route">
            <field name="name">Drop Shipping</field>
            <field name="company_id" ref="base.main_company"/>
            <field name="sequence">100</field>
            <field name="sale_selectable" eval="True"/>
            <field name="active" eval="True"/>
        </record>

    </data>
</odoo>
```

---

## 6. Operation Types Configuration

### 6.1 Picking Types XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - OPERATION TYPES          -->
        <!-- ============================================== -->

        <!-- ========== DHAKA MAIN WAREHOUSE ========== -->

        <!-- Receipts -->
        <record id="sd_picking_type_dm_in" model="stock.picking.type">
            <field name="name">Receipts</field>
            <field name="code">incoming</field>
            <field name="sequence_code">WH-DM/IN</field>
            <field name="warehouse_id" ref="sd_warehouse_dhaka_main"/>
            <field name="default_location_src_id" ref="stock.stock_location_suppliers"/>
            <field name="default_location_dest_id" ref="sd_location_dm_input"/>
            <field name="show_operations" eval="True"/>
            <field name="show_reserved" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Internal Transfer to Stock -->
        <record id="sd_picking_type_dm_internal" model="stock.picking.type">
            <field name="name">Internal Transfers</field>
            <field name="code">internal</field>
            <field name="sequence_code">WH-DM/INT</field>
            <field name="warehouse_id" ref="sd_warehouse_dhaka_main"/>
            <field name="default_location_src_id" ref="sd_location_dm_input"/>
            <field name="default_location_dest_id" ref="sd_location_dm_stock"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Pick -->
        <record id="sd_picking_type_dm_pick" model="stock.picking.type">
            <field name="name">Pick</field>
            <field name="code">internal</field>
            <field name="sequence_code">WH-DM/PICK</field>
            <field name="warehouse_id" ref="sd_warehouse_dhaka_main"/>
            <field name="default_location_src_id" ref="sd_location_dm_stock"/>
            <field name="default_location_dest_id" ref="sd_location_dm_packing"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Pack -->
        <record id="sd_picking_type_dm_pack" model="stock.picking.type">
            <field name="name">Pack</field>
            <field name="code">internal</field>
            <field name="sequence_code">WH-DM/PACK</field>
            <field name="warehouse_id" ref="sd_warehouse_dhaka_main"/>
            <field name="default_location_src_id" ref="sd_location_dm_packing"/>
            <field name="default_location_dest_id" ref="sd_location_dm_output"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Delivery Orders -->
        <record id="sd_picking_type_dm_out" model="stock.picking.type">
            <field name="name">Delivery Orders</field>
            <field name="code">outgoing</field>
            <field name="sequence_code">WH-DM/OUT</field>
            <field name="warehouse_id" ref="sd_warehouse_dhaka_main"/>
            <field name="default_location_src_id" ref="sd_location_dm_output"/>
            <field name="default_location_dest_id" ref="stock.stock_location_customers"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Returns -->
        <record id="sd_picking_type_dm_return" model="stock.picking.type">
            <field name="name">Returns</field>
            <field name="code">incoming</field>
            <field name="sequence_code">WH-DM/RET</field>
            <field name="warehouse_id" ref="sd_warehouse_dhaka_main"/>
            <field name="default_location_src_id" ref="stock.stock_location_customers"/>
            <field name="default_location_dest_id" ref="sd_location_dm_returns"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- ========== CHITTAGONG WAREHOUSE ========== -->

        <!-- Receipts -->
        <record id="sd_picking_type_cg_in" model="stock.picking.type">
            <field name="name">Receipts</field>
            <field name="code">incoming</field>
            <field name="sequence_code">WH-CG/IN</field>
            <field name="warehouse_id" ref="sd_warehouse_chittagong"/>
            <field name="default_location_src_id" ref="stock.stock_location_suppliers"/>
            <field name="default_location_dest_id" ref="sd_location_cg_input"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Internal Transfers -->
        <record id="sd_picking_type_cg_internal" model="stock.picking.type">
            <field name="name">Internal Transfers</field>
            <field name="code">internal</field>
            <field name="sequence_code">WH-CG/INT</field>
            <field name="warehouse_id" ref="sd_warehouse_chittagong"/>
            <field name="default_location_src_id" ref="sd_location_cg_input"/>
            <field name="default_location_dest_id" ref="sd_location_cg_stock"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

        <!-- Delivery Orders -->
        <record id="sd_picking_type_cg_out" model="stock.picking.type">
            <field name="name">Delivery Orders</field>
            <field name="code">outgoing</field>
            <field name="sequence_code">WH-CG/OUT</field>
            <field name="warehouse_id" ref="sd_warehouse_chittagong"/>
            <field name="default_location_src_id" ref="sd_location_cg_stock"/>
            <field name="default_location_dest_id" ref="stock.stock_location_customers"/>
            <field name="show_operations" eval="True"/>
            <field name="company_id" ref="base.main_company"/>
        </record>

    </data>
</odoo>
```

---

## 7. Implementation Guidelines

### 7.1 Installation Steps

1. **Create Module Structure**
   ```
   smart_distribution_addons/sd_warehouse/
   ├── __manifest__.py
   ├── __init__.py
   └── data/
       ├── warehouse_definitions.xml
       ├── locations_dhaka_main.xml
       ├── locations_dhaka_secondary.xml
       ├── locations_chittagong.xml
       ├── locations_virtual.xml
       ├── routes.xml
       └── picking_types.xml
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Warehouse Setup',
       'version': '19.0.1.0.0',
       'category': 'Inventory/Inventory',
       'summary': 'Warehouse and Location Configuration',
       'depends': ['stock', 'mrp'],
       'data': [
           'data/warehouse_definitions.xml',
           'data/locations_dhaka_main.xml',
           'data/locations_dhaka_secondary.xml',
           'data/locations_chittagong.xml',
           'data/locations_virtual.xml',
           'data/routes.xml',
           'data/picking_types.xml',
       ],
       'installable': True,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_warehouse -d smart_distribution
   ```

### 7.2 Verification Checklist

| Check | Expected Result |
|-------|-----------------|
| Warehouses | 3 warehouses created |
| Locations | ~40 locations |
| Routes | 4 routes |
| Operation Types | ~12 picking types |

---

## 8. Appendices

### Appendix A: Location Quick Reference

| Location | Warehouse | Type | Usage |
|----------|-----------|------|-------|
| Zone A | WH-DM | Internal | Baby Care |
| Zone B | WH-DM | Internal | Adult Care |
| Quarantine | WH-DM | Internal | Quality holds |
| Transit DM→CG | Virtual | Transit | Inter-warehouse |
| Scrap | Virtual | Inventory | Disposed goods |

### Appendix B: Related Documents

| Document ID | Document Name |
|-------------|---------------|
| MOD-008 | Inventory Module |
| CFG-002 | Chart of Accounts |
| ODOO-006 | Sequence Numbers |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - ODOO-005: Warehouse Locations Setup*
