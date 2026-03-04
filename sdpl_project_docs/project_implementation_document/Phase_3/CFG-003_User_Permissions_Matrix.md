# CFG-003: User Permissions Matrix

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | CFG-003 |
| **Version** | 1.0 |
| **Status** | Draft |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Custom `sd_credit_control` replaced by OCA `account_credit_control` + `partner_credit_limit`; `sd_approval_workflow` replaced by OCA `base_tier_validation`; `sd_expiry_alert` replaced by native Odoo 19 `product_expiry`. Credit control security groups now map to OCA `account_credit_control` groups.
| **Author** | Smart Distribution ERP Implementation Team |
| **Created Date** | 2025-02-05 |
| **Last Updated** | 2025-02-05 |
| **Classification** | Internal Use |
| **Priority** | Medium (Required Before Go-Live) |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Security Groups Hierarchy](#2-security-groups-hierarchy)
3. [Security Groups XML Configuration](#3-security-groups-xml-configuration)
4. [Permissions Matrix by Module](#4-permissions-matrix-by-module)
5. [Model Access Rights (ir.model.access.csv)](#5-model-access-rights)
6. [Record Rules Configuration](#6-record-rules-configuration)
7. [Field-Level Security](#7-field-level-security)
8. [Menu Access Control](#8-menu-access-control)
9. [Implementation Guidelines](#9-implementation-guidelines)
10. [Appendices](#10-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines the complete Role-Based Access Control (RBAC) configuration for Smart Distribution's Odoo 19 ERP implementation. It establishes:

- 15 custom security groups with hierarchical inheritance
- Model-level access rights (CRUD operations)
- Record-level security rules (domain-based filtering)
- Field-level access restrictions
- Menu visibility controls

### 1.2 Security Principles

| Principle | Implementation |
|-----------|----------------|
| Least Privilege | Users receive minimum permissions needed |
| Separation of Duties | Critical functions require multiple approvers |
| Defense in Depth | Multi-layer security (group, record, field) |
| Audit Trail | All security changes logged |

### 1.3 User Role Categories

| Category | Roles | Purpose |
|----------|-------|---------|
| Administration | SD Administrator | Full system access |
| Finance | Finance Director, Accounts Manager, Accountant | Financial operations |
| LC Management | LC Administrator, LC Officer | Letter of Credit operations |
| Credit Control | Credit Manager, Credit Officer | Credit limit management |
| Sales | Sales Manager, Sales Officer | Sales operations |
| Inventory | Warehouse Manager, Warehouse Staff | Stock management |
| Production | Production Manager | Manufacturing operations |
| HR | HR Manager, HR Officer | Human resources |

### 1.4 References

| Document ID | Document Name |
|-------------|---------------|
| FND-002 | Security Architecture Guide |
| CFG-001 | Odoo Configuration Templates |
| DB-002 | Data Dictionary |

---

## 2. Security Groups Hierarchy

### 2.1 Visual Hierarchy

```
base.group_user (Internal User)
│
├── SD Administrator (Full Access)
│
├── Finance Category
│   └── Finance Director
│       └── Accounts Manager
│           └── Accountant
│
├── LC Category
│   └── LC Administrator
│       └── LC Officer
│
├── Credit Category
│   └── Credit Manager
│       └── Credit Officer
│
├── Sales Category
│   └── Sales Manager
│       └── Sales Officer
│
├── Inventory Category
│   └── Warehouse Manager
│       └── Warehouse Staff
│
├── Production Category
│   └── Production Manager
│
└── HR Category
    └── HR Manager
        └── HR Officer
```

### 2.2 Inheritance Matrix

| Role | Inherits From | Additional Access |
|------|---------------|-------------------|
| SD Administrator | base.group_system | All modules, settings |
| Finance Director | Accounts Manager | Financial reports, closing |
| Accounts Manager | Accountant | Journal entries, reconciliation |
| Accountant | account.group_account_user | Invoice processing |
| LC Administrator | LC Officer | LC approval, settings |
| LC Officer | Base User | LC creation, tracking |
| Credit Manager | Credit Officer | Credit limit approval |
| Credit Officer | Base User | Credit checking |
| Sales Manager | Sales Officer | Pricing, discounts |
| Sales Officer | sales_team.group_sale_salesman | Order creation |
| Warehouse Manager | Warehouse Staff | Stock adjustments |
| Warehouse Staff | stock.group_stock_user | Pick/pack/ship |
| Production Manager | mrp.group_mrp_manager | BOM, MO management |
| HR Manager | HR Officer | Payroll, contracts |
| HR Officer | Base User | Employee records |

---

## 3. Security Groups XML Configuration

### 3.1 Module Category Definition

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - SECURITY CATEGORIES      -->
        <!-- Document: CFG-003                             -->
        <!-- User Permissions Matrix Configuration         -->
        <!-- ============================================== -->

        <!-- Module Categories for Grouping -->
        <record id="module_category_sd_admin" model="ir.module.category">
            <field name="name">Smart Distribution - Administration</field>
            <field name="description">System administration and configuration</field>
            <field name="sequence">1</field>
        </record>

        <record id="module_category_sd_finance" model="ir.module.category">
            <field name="name">Smart Distribution - Finance</field>
            <field name="description">Financial management and accounting</field>
            <field name="sequence">2</field>
        </record>

        <record id="module_category_sd_lc" model="ir.module.category">
            <field name="name">Smart Distribution - LC Management</field>
            <field name="description">Letter of Credit operations</field>
            <field name="sequence">3</field>
        </record>

        <!-- v2.0: Credit Control now provided by OCA account_credit_control module -->
        <record id="module_category_sd_credit" model="ir.module.category">
            <field name="name">OCA Credit Control (account_credit_control)</field>
            <field name="description">Customer credit management via OCA account_credit_control + partner_credit_limit</field>
            <field name="sequence">4</field>
        </record>

        <record id="module_category_sd_sales" model="ir.module.category">
            <field name="name">Smart Distribution - Sales</field>
            <field name="description">Sales operations and CRM</field>
            <field name="sequence">5</field>
        </record>

        <record id="module_category_sd_inventory" model="ir.module.category">
            <field name="name">Smart Distribution - Inventory</field>
            <field name="description">Warehouse and stock management</field>
            <field name="sequence">6</field>
        </record>

        <record id="module_category_sd_production" model="ir.module.category">
            <field name="name">Smart Distribution - Production</field>
            <field name="description">Manufacturing operations</field>
            <field name="sequence">7</field>
        </record>

        <record id="module_category_sd_hr" model="ir.module.category">
            <field name="name">Smart Distribution - HR</field>
            <field name="description">Human resources management</field>
            <field name="sequence">8</field>
        </record>

    </data>
</odoo>
```

### 3.2 Security Groups Definition

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - SECURITY GROUPS          -->
        <!-- 15 Custom Roles with Inheritance              -->
        <!-- ============================================== -->

        <!-- ========== ADMINISTRATION GROUP ========== -->

        <record id="group_sd_administrator" model="res.groups">
            <field name="name">SD Administrator</field>
            <field name="category_id" ref="module_category_sd_admin"/>
            <field name="implied_ids" eval="[(4, ref('base.group_system'))]"/>
            <field name="comment">
                Full system access. Can configure all modules,
                manage users, and access all data.
            </field>
        </record>

        <!-- ========== FINANCE GROUPS ========== -->

        <record id="group_sd_accountant" model="res.groups">
            <field name="name">Accountant</field>
            <field name="category_id" ref="module_category_sd_finance"/>
            <field name="implied_ids" eval="[(4, ref('account.group_account_user'))]"/>
            <field name="comment">
                Basic accounting access. Can create invoices,
                record payments, and view financial data.
            </field>
        </record>

        <record id="group_sd_accounts_manager" model="res.groups">
            <field name="name">Accounts Manager</field>
            <field name="category_id" ref="module_category_sd_finance"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_accountant'))]"/>
            <field name="comment">
                Full accounting access. Can create journal entries,
                reconcile accounts, and manage accounting configuration.
            </field>
        </record>

        <record id="group_sd_finance_director" model="res.groups">
            <field name="name">Finance Director</field>
            <field name="category_id" ref="module_category_sd_finance"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_accounts_manager'))]"/>
            <field name="comment">
                Executive financial access. Can close periods,
                approve large transactions, and access all financial reports.
            </field>
        </record>

        <!-- ========== LC MANAGEMENT GROUPS ========== -->

        <record id="group_sd_lc_officer" model="res.groups">
            <field name="name">LC Officer</field>
            <field name="category_id" ref="module_category_sd_lc"/>
            <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
            <field name="comment">
                LC processing access. Can create LC applications,
                track documents, and manage LC lifecycle.
            </field>
        </record>

        <record id="group_sd_lc_administrator" model="res.groups">
            <field name="name">LC Administrator</field>
            <field name="category_id" ref="module_category_sd_lc"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_lc_officer'))]"/>
            <field name="comment">
                Full LC management access. Can approve LCs,
                configure LC settings, and manage bank relationships.
            </field>
        </record>

        <!-- ========== CREDIT CONTROL GROUPS (v2.0: mapped to OCA account_credit_control) ========== -->

        <!-- v2.0: Maps to OCA account_credit_control group_account_credit_control_user -->
        <record id="group_sd_credit_officer" model="res.groups">
            <field name="name">Credit Officer</field>
            <field name="category_id" ref="module_category_sd_credit"/>
            <field name="implied_ids" eval="[(4, ref('base.group_user')), (4, ref('account_credit_control.group_account_credit_control_user'))]"/>
            <field name="comment">
                Credit checking access via OCA account_credit_control.
                Can review customer credit status, request credit limit changes,
                and monitor receivables.
            </field>
        </record>

        <!-- v2.0: Maps to OCA account_credit_control group_account_credit_control_manager -->
        <record id="group_sd_credit_manager" model="res.groups">
            <field name="name">Credit Manager</field>
            <field name="category_id" ref="module_category_sd_credit"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_credit_officer')), (4, ref('account_credit_control.group_account_credit_control_manager'))]"/>
            <field name="comment">
                Full credit management access via OCA account_credit_control.
                Can approve credit limits, release blocked orders,
                and configure credit policies.
            </field>
        </record>

        <!-- ========== SALES GROUPS ========== -->

        <record id="group_sd_sales_officer" model="res.groups">
            <field name="name">Sales Officer</field>
            <field name="category_id" ref="module_category_sd_sales"/>
            <field name="implied_ids" eval="[(4, ref('sales_team.group_sale_salesman'))]"/>
            <field name="comment">
                Basic sales access. Can create quotations,
                confirm orders, and manage own customers.
            </field>
        </record>

        <record id="group_sd_sales_manager" model="res.groups">
            <field name="name">Sales Manager</field>
            <field name="category_id" ref="module_category_sd_sales"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_sales_officer')), (4, ref('sales_team.group_sale_manager'))]"/>
            <field name="comment">
                Full sales management access. Can approve discounts,
                modify pricing, and access all sales data.
            </field>
        </record>

        <!-- ========== INVENTORY GROUPS ========== -->

        <record id="group_sd_warehouse_staff" model="res.groups">
            <field name="name">Warehouse Staff</field>
            <field name="category_id" ref="module_category_sd_inventory"/>
            <field name="implied_ids" eval="[(4, ref('stock.group_stock_user'))]"/>
            <field name="comment">
                Basic warehouse access. Can process deliveries,
                receipts, and internal transfers.
            </field>
        </record>

        <record id="group_sd_warehouse_manager" model="res.groups">
            <field name="name">Warehouse Manager</field>
            <field name="category_id" ref="module_category_sd_inventory"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_warehouse_staff')), (4, ref('stock.group_stock_manager'))]"/>
            <field name="comment">
                Full warehouse management access. Can perform
                inventory adjustments, configure locations, and manage routes.
            </field>
        </record>

        <!-- ========== PRODUCTION GROUP ========== -->

        <record id="group_sd_production_manager" model="res.groups">
            <field name="name">Production Manager</field>
            <field name="category_id" ref="module_category_sd_production"/>
            <field name="implied_ids" eval="[(4, ref('mrp.group_mrp_manager'))]"/>
            <field name="comment">
                Full production access. Can manage BOMs,
                work orders, and manufacturing operations.
            </field>
        </record>

        <!-- ========== HR GROUPS ========== -->

        <record id="group_sd_hr_officer" model="res.groups">
            <field name="name">HR Officer</field>
            <field name="category_id" ref="module_category_sd_hr"/>
            <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
            <field name="comment">
                Basic HR access. Can manage employee records,
                attendance, and leave requests.
            </field>
        </record>

        <record id="group_sd_hr_manager" model="res.groups">
            <field name="name">HR Manager</field>
            <field name="category_id" ref="module_category_sd_hr"/>
            <field name="implied_ids" eval="[(4, ref('group_sd_hr_officer'))]"/>
            <field name="comment">
                Full HR management access. Can manage payroll,
                contracts, and HR configuration.
            </field>
        </record>

    </data>
</odoo>
```

---

## 4. Permissions Matrix by Module

### 4.1 Accounting Module

| Operation | Accountant | Accounts Mgr | Finance Dir | Admin |
|-----------|:----------:|:------------:|:-----------:|:-----:|
| View Invoices | ✓ | ✓ | ✓ | ✓ |
| Create Invoices | ✓ | ✓ | ✓ | ✓ |
| Validate Invoices | ✓ | ✓ | ✓ | ✓ |
| Cancel Invoices | - | ✓ | ✓ | ✓ |
| View Journal Entries | ✓ | ✓ | ✓ | ✓ |
| Create Journal Entries | - | ✓ | ✓ | ✓ |
| Post Journal Entries | - | ✓ | ✓ | ✓ |
| Reconcile Accounts | - | ✓ | ✓ | ✓ |
| Close Fiscal Period | - | - | ✓ | ✓ |
| Lock/Unlock Dates | - | - | ✓ | ✓ |
| Financial Reports | ✓ | ✓ | ✓ | ✓ |
| Account Configuration | - | - | ✓ | ✓ |

### 4.2 Sales Module

| Operation | Sales Officer | Sales Mgr | Credit Mgr | Admin |
|-----------|:-------------:|:---------:|:----------:|:-----:|
| View Quotations | ✓ | ✓ | ✓ | ✓ |
| Create Quotations | ✓ | ✓ | - | ✓ |
| Confirm Orders | ✓ | ✓ | - | ✓ |
| Apply Discounts (≤5%) | ✓ | ✓ | - | ✓ |
| Apply Discounts (>5%) | - | ✓ | - | ✓ |
| Override Credit Block | - | - | ✓ | ✓ |
| Cancel Orders | - | ✓ | - | ✓ |
| View All Customers | - | ✓ | ✓ | ✓ |
| Modify Pricelists | - | ✓ | - | ✓ |
| Sales Reports | ✓ | ✓ | ✓ | ✓ |

### 4.3 Inventory Module

| Operation | WH Staff | WH Manager | Production Mgr | Admin |
|-----------|:--------:|:----------:|:--------------:|:-----:|
| View Stock | ✓ | ✓ | ✓ | ✓ |
| Process Receipts | ✓ | ✓ | - | ✓ |
| Process Deliveries | ✓ | ✓ | - | ✓ |
| Internal Transfers | ✓ | ✓ | ✓ | ✓ |
| Inventory Adjustments | - | ✓ | - | ✓ |
| Scrap Products | - | ✓ | ✓ | ✓ |
| Configure Locations | - | ✓ | - | ✓ |
| Configure Routes | - | ✓ | - | ✓ |
| Valuation Reports | - | ✓ | ✓ | ✓ |

### 4.4 LC Management Module

| Operation | LC Officer | LC Admin | Finance Dir | Admin |
|-----------|:----------:|:--------:|:-----------:|:-----:|
| View LCs | ✓ | ✓ | ✓ | ✓ |
| Create LC Applications | ✓ | ✓ | - | ✓ |
| Submit for Approval | ✓ | ✓ | - | ✓ |
| Approve LC (≤$50K) | - | ✓ | ✓ | ✓ |
| Approve LC (>$50K) | - | - | ✓ | ✓ |
| Amend LC | - | ✓ | - | ✓ |
| Record Document Receipt | ✓ | ✓ | - | ✓ |
| Record Payment | - | ✓ | ✓ | ✓ |
| Close LC | - | ✓ | ✓ | ✓ |
| LC Reports | ✓ | ✓ | ✓ | ✓ |

### 4.5 Credit Control Module

| Operation | Credit Officer | Credit Mgr | Sales Mgr | Admin |
|-----------|:--------------:|:----------:|:---------:|:-----:|
| View Credit Status | ✓ | ✓ | ✓ | ✓ |
| Request Credit Increase | ✓ | ✓ | ✓ | ✓ |
| Approve (≤500K BDT) | - | ✓ | - | ✓ |
| Approve (>500K BDT) | - | - | - | ✓ |
| Release Blocked Orders | - | ✓ | - | ✓ |
| Set Payment Terms | - | ✓ | - | ✓ |
| Configure Credit Rules | - | - | - | ✓ |
| Aging Reports | ✓ | ✓ | ✓ | ✓ |

### 4.6 HR Module

| Operation | HR Officer | HR Manager | Admin |
|-----------|:----------:|:----------:|:-----:|
| View Employees | ✓ | ✓ | ✓ |
| Create Employees | ✓ | ✓ | ✓ |
| View Salary Info | - | ✓ | ✓ |
| Manage Contracts | - | ✓ | ✓ |
| Process Payroll | - | ✓ | ✓ |
| Manage Attendance | ✓ | ✓ | ✓ |
| Approve Leave | ✓ | ✓ | ✓ |
| HR Configuration | - | ✓ | ✓ |

---

## 5. Model Access Rights

### 5.1 ir.model.access.csv

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
# ============================================
# SMART DISTRIBUTION - MODEL ACCESS RIGHTS
# Document: CFG-003
# ============================================

# ========== ACCOUNT MODULE ==========
access_account_move_accountant,account.move accountant,account.model_account_move,group_sd_accountant,1,1,1,0
access_account_move_acc_manager,account.move accounts manager,account.model_account_move,group_sd_accounts_manager,1,1,1,1
access_account_move_line_accountant,account.move.line accountant,account.model_account_move_line,group_sd_accountant,1,1,1,0
access_account_move_line_acc_manager,account.move.line accounts manager,account.model_account_move_line,group_sd_accounts_manager,1,1,1,1
access_account_payment_accountant,account.payment accountant,account.model_account_payment,group_sd_accountant,1,1,1,0
access_account_payment_acc_manager,account.payment accounts manager,account.model_account_payment,group_sd_accounts_manager,1,1,1,1
access_account_journal_accountant,account.journal accountant,account.model_account_journal,group_sd_accountant,1,0,0,0
access_account_journal_fin_director,account.journal finance director,account.model_account_journal,group_sd_finance_director,1,1,1,1

# ========== SALE MODULE ==========
access_sale_order_sales_officer,sale.order sales officer,sale.model_sale_order,group_sd_sales_officer,1,1,1,0
access_sale_order_sales_manager,sale.order sales manager,sale.model_sale_order,group_sd_sales_manager,1,1,1,1
access_sale_order_line_sales_officer,sale.order.line sales officer,sale.model_sale_order_line,group_sd_sales_officer,1,1,1,0
access_sale_order_line_sales_manager,sale.order.line sales manager,sale.model_sale_order_line,group_sd_sales_manager,1,1,1,1
access_product_pricelist_sales_officer,product.pricelist sales officer,product.model_product_pricelist,group_sd_sales_officer,1,0,0,0
access_product_pricelist_sales_manager,product.pricelist sales manager,product.model_product_pricelist,group_sd_sales_manager,1,1,1,1

# ========== PURCHASE MODULE ==========
access_purchase_order_accountant,purchase.order accountant,purchase.model_purchase_order,group_sd_accountant,1,0,0,0
access_purchase_order_acc_manager,purchase.order accounts manager,purchase.model_purchase_order,group_sd_accounts_manager,1,1,1,0
access_purchase_order_lc_officer,purchase.order lc officer,purchase.model_purchase_order,group_sd_lc_officer,1,1,1,0
access_purchase_order_lc_admin,purchase.order lc admin,purchase.model_purchase_order,group_sd_lc_administrator,1,1,1,1

# ========== STOCK MODULE ==========
access_stock_picking_wh_staff,stock.picking warehouse staff,stock.model_stock_picking,group_sd_warehouse_staff,1,1,1,0
access_stock_picking_wh_manager,stock.picking warehouse manager,stock.model_stock_picking,group_sd_warehouse_manager,1,1,1,1
access_stock_move_wh_staff,stock.move warehouse staff,stock.model_stock_move,group_sd_warehouse_staff,1,1,1,0
access_stock_move_wh_manager,stock.move warehouse manager,stock.model_stock_move,group_sd_warehouse_manager,1,1,1,1
access_stock_quant_wh_staff,stock.quant warehouse staff,stock.model_stock_quant,group_sd_warehouse_staff,1,0,0,0
access_stock_quant_wh_manager,stock.quant warehouse manager,stock.model_stock_quant,group_sd_warehouse_manager,1,1,1,1
access_stock_inventory_wh_manager,stock.inventory warehouse manager,stock.model_stock_inventory_adjustment_name,group_sd_warehouse_manager,1,1,1,1
access_stock_location_wh_staff,stock.location warehouse staff,stock.model_stock_location,group_sd_warehouse_staff,1,0,0,0
access_stock_location_wh_manager,stock.location warehouse manager,stock.model_stock_location,group_sd_warehouse_manager,1,1,1,1

# ========== LC MANAGEMENT (CUSTOM) ==========
access_lc_management_lc_officer,sd.lc.management lc officer,model_sd_lc_management,group_sd_lc_officer,1,1,1,0
access_lc_management_lc_admin,sd.lc.management lc admin,model_sd_lc_management,group_sd_lc_administrator,1,1,1,1
access_lc_document_lc_officer,sd.lc.document lc officer,model_sd_lc_document,group_sd_lc_officer,1,1,1,0
access_lc_document_lc_admin,sd.lc.document lc admin,model_sd_lc_document,group_sd_lc_administrator,1,1,1,1
access_lc_cost_lc_officer,sd.lc.cost lc officer,model_sd_lc_cost,group_sd_lc_officer,1,1,1,0
access_lc_cost_lc_admin,sd.lc.cost lc admin,model_sd_lc_cost,group_sd_lc_administrator,1,1,1,1

# ========== CREDIT CONTROL (v2.0: OCA account_credit_control + partner_credit_limit) ==========
# Note: Model access for credit.control.line and credit.control.run is provided by OCA account_credit_control.
# The following entries map SD groups to OCA credit control models.
access_credit_control_line_credit_officer,credit.control.line credit officer,account_credit_control.model_credit_control_line,group_sd_credit_officer,1,1,1,0
access_credit_control_line_credit_manager,credit.control.line credit manager,account_credit_control.model_credit_control_line,group_sd_credit_manager,1,1,1,1
access_credit_control_run_credit_officer,credit.control.run credit officer,account_credit_control.model_credit_control_run,group_sd_credit_officer,1,0,0,0
access_credit_control_run_credit_manager,credit.control.run credit manager,account_credit_control.model_credit_control_run,group_sd_credit_manager,1,1,1,1

# ========== MRP MODULE ==========
access_mrp_production_production_mgr,mrp.production production manager,mrp.model_mrp_production,group_sd_production_manager,1,1,1,1
access_mrp_bom_production_mgr,mrp.bom production manager,mrp.model_mrp_bom,group_sd_production_manager,1,1,1,1
access_mrp_workorder_production_mgr,mrp.workorder production manager,mrp.model_mrp_workorder,group_sd_production_manager,1,1,1,1

# ========== HR MODULE ==========
access_hr_employee_hr_officer,hr.employee hr officer,hr.model_hr_employee,group_sd_hr_officer,1,1,1,0
access_hr_employee_hr_manager,hr.employee hr manager,hr.model_hr_employee,group_sd_hr_manager,1,1,1,1
access_hr_contract_hr_manager,hr.contract hr manager,hr.model_hr_contract,group_sd_hr_manager,1,1,1,1
access_hr_payslip_hr_manager,hr.payslip hr manager,hr_payroll.model_hr_payslip,group_sd_hr_manager,1,1,1,1

# ========== PARTNER ACCESS ==========
access_res_partner_sales_officer,res.partner sales officer,base.model_res_partner,group_sd_sales_officer,1,1,1,0
access_res_partner_sales_manager,res.partner sales manager,base.model_res_partner,group_sd_sales_manager,1,1,1,1
# v2.0: Credit groups now also inherit OCA account_credit_control permissions
access_res_partner_credit_officer,res.partner credit officer,base.model_res_partner,group_sd_credit_officer,1,1,0,0
access_res_partner_credit_manager,res.partner credit manager,base.model_res_partner,group_sd_credit_manager,1,1,1,0

# ========== PRODUCT ACCESS ==========
access_product_template_sales_officer,product.template sales officer,product.model_product_template,group_sd_sales_officer,1,0,0,0
access_product_template_wh_manager,product.template warehouse manager,product.model_product_template,group_sd_warehouse_manager,1,1,1,0
access_product_product_sales_officer,product.product sales officer,product.model_product_product,group_sd_sales_officer,1,0,0,0
access_product_product_wh_manager,product.product warehouse manager,product.model_product_product,group_sd_warehouse_manager,1,1,1,0

# ========== ADMINISTRATOR - FULL ACCESS ==========
access_all_models_admin,all.models administrator,base.model_ir_model,group_sd_administrator,1,1,1,1
```

---

## 6. Record Rules Configuration

### 6.1 Record Rules XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - RECORD RULES             -->
        <!-- Domain-based Data Filtering                   -->
        <!-- ============================================== -->

        <!-- ========== SALES ORDER RULES ========== -->

        <!-- Sales Officers see only their own orders -->
        <record id="rule_sale_order_sales_officer" model="ir.rule">
            <field name="name">Sales Order: Sales Officer - Own Orders</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">[('user_id', '=', user.id)]</field>
            <field name="groups" eval="[(4, ref('group_sd_sales_officer'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- Sales Managers see all orders in their team -->
        <record id="rule_sale_order_sales_manager" model="ir.rule">
            <field name="name">Sales Order: Sales Manager - Team Orders</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="domain_force">['|', ('user_id', '=', user.id), ('team_id.user_id', '=', user.id)]</field>
            <field name="groups" eval="[(4, ref('group_sd_sales_manager'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="True"/>
        </record>

        <!-- ========== PARTNER (CUSTOMER) RULES ========== -->

        <!-- Sales Officers see only their assigned customers -->
        <record id="rule_partner_sales_officer" model="ir.rule">
            <field name="name">Partner: Sales Officer - Assigned Customers</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="domain_force">[('user_id', '=', user.id)]</field>
            <field name="groups" eval="[(4, ref('group_sd_sales_officer'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- Sales Managers see all customers -->
        <record id="rule_partner_sales_manager" model="ir.rule">
            <field name="name">Partner: Sales Manager - All Customers</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_sd_sales_manager'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- ========== STOCK PICKING RULES ========== -->

        <!-- Warehouse Staff - Own Warehouse Only -->
        <record id="rule_stock_picking_wh_staff" model="ir.rule">
            <field name="name">Stock Picking: Warehouse Staff - Own Warehouse</field>
            <field name="model_id" ref="stock.model_stock_picking"/>
            <field name="domain_force">[('picking_type_id.warehouse_id.x_sd_warehouse_users', 'in', user.id)]</field>
            <field name="groups" eval="[(4, ref('group_sd_warehouse_staff'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- Warehouse Managers - All Warehouses -->
        <record id="rule_stock_picking_wh_manager" model="ir.rule">
            <field name="name">Stock Picking: Warehouse Manager - All Warehouses</field>
            <field name="model_id" ref="stock.model_stock_picking"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_sd_warehouse_manager'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="True"/>
        </record>

        <!-- ========== LC MANAGEMENT RULES ========== -->

        <!-- LC Officers see only their own LCs -->
        <record id="rule_lc_management_lc_officer" model="ir.rule">
            <field name="name">LC: LC Officer - Own LCs</field>
            <field name="model_id" ref="model_sd_lc_management"/>
            <field name="domain_force">[('create_uid', '=', user.id)]</field>
            <field name="groups" eval="[(4, ref('group_sd_lc_officer'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- LC Administrators see all LCs -->
        <record id="rule_lc_management_lc_admin" model="ir.rule">
            <field name="name">LC: LC Administrator - All LCs</field>
            <field name="model_id" ref="model_sd_lc_management"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_sd_lc_administrator'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="True"/>
        </record>

        <!-- ========== CREDIT CONTROL RULES (v2.0: OCA account_credit_control) ========== -->

        <!-- Credit Officers can view credit control lines, create runs -->
        <record id="rule_credit_control_line_credit_officer" model="ir.rule">
            <field name="name">Credit Control Line: Credit Officer - View All</field>
            <field name="model_id" ref="account_credit_control.model_credit_control_line"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_sd_credit_officer'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="False"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- Credit Managers full access to OCA credit control -->
        <record id="rule_credit_control_line_credit_manager" model="ir.rule">
            <field name="name">Credit Control Line: Credit Manager - Full Access</field>
            <field name="model_id" ref="account_credit_control.model_credit_control_line"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_sd_credit_manager'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="True"/>
        </record>

        <!-- ========== ACCOUNT MOVE RULES ========== -->

        <!-- Accountants can only view/create, not delete posted entries -->
        <record id="rule_account_move_accountant" model="ir.rule">
            <field name="name">Journal Entry: Accountant - No Delete Posted</field>
            <field name="model_id" ref="account.model_account_move"/>
            <field name="domain_force">['|', ('state', '!=', 'posted'), ('state', '=', 'draft')]</field>
            <field name="groups" eval="[(4, ref('group_sd_accountant'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="True"/>
        </record>

        <!-- ========== HR EMPLOYEE RULES ========== -->

        <!-- HR Officers see basic employee info -->
        <record id="rule_hr_employee_hr_officer" model="ir.rule">
            <field name="name">Employee: HR Officer - Basic Info</field>
            <field name="model_id" ref="hr.model_hr_employee"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('group_sd_hr_officer'))]"/>
            <field name="perm_read" eval="True"/>
            <field name="perm_write" eval="True"/>
            <field name="perm_create" eval="True"/>
            <field name="perm_unlink" eval="False"/>
        </record>

        <!-- ========== MULTI-COMPANY RULE ========== -->

        <!-- All users see only their company data -->
        <record id="rule_multi_company_global" model="ir.rule">
            <field name="name">Multi-Company: Company Filter</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="domain_force">['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]</field>
            <field name="groups" eval="[(4, ref('base.group_user'))]"/>
            <field name="global" eval="True"/>
        </record>

    </data>
</odoo>
```

---

## 7. Field-Level Security

### 7.1 Sensitive Field Restrictions

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - FIELD LEVEL SECURITY     -->
        <!-- Restricting Sensitive Field Access            -->
        <!-- ============================================== -->

        <!-- ========== PARTNER SENSITIVE FIELDS ========== -->

        <!-- Credit Limit - Only Credit Manager can modify -->
        <!-- v2.0: credit_limit is the native field from OCA partner_credit_limit module -->
        <record id="field_partner_credit_limit" model="ir.model.fields">
            <field name="name">credit_limit</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_credit_manager'), ref('group_sd_administrator'), ref('account_credit_control.group_account_credit_control_manager')])]"/>
        </record>

        <!-- TIN Number - Finance only -->
        <record id="field_partner_x_sd_tin" model="ir.model.fields">
            <field name="name">x_sd_tin</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_accountant'), ref('group_sd_accounts_manager'), ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- BIN Number - Finance only -->
        <record id="field_partner_x_sd_bin" model="ir.model.fields">
            <field name="name">x_sd_bin</field>
            <field name="model_id" ref="base.model_res_partner"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_accountant'), ref('group_sd_accounts_manager'), ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== SALE ORDER SENSITIVE FIELDS ========== -->

        <!-- Margin - Only Managers -->
        <record id="field_sale_order_margin" model="ir.model.fields">
            <field name="name">margin</field>
            <field name="model_id" ref="sale.model_sale_order"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_sales_manager'), ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== EMPLOYEE SENSITIVE FIELDS ========== -->

        <!-- Salary - HR Manager only -->
        <record id="field_employee_salary" model="ir.model.fields">
            <field name="name">wage</field>
            <field name="model_id" ref="hr.model_hr_employee"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_hr_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Bank Account - HR Manager only -->
        <record id="field_employee_bank_account" model="ir.model.fields">
            <field name="name">bank_account_id</field>
            <field name="model_id" ref="hr.model_hr_employee"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_hr_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== PRODUCT COST FIELDS ========== -->

        <!-- Standard Price - Finance/Warehouse Managers -->
        <record id="field_product_standard_price" model="ir.model.fields">
            <field name="name">standard_price</field>
            <field name="model_id" ref="product.model_product_template"/>
            <field name="groups" eval="[(6, 0, [ref('group_sd_accounts_manager'), ref('group_sd_warehouse_manager'), ref('group_sd_administrator')])]"/>
        </record>

    </data>
</odoo>
```

### 7.2 Field Security Summary

| Field | Model | Allowed Groups |
|-------|-------|----------------|
| credit_limit | res.partner | Credit Manager, OCA Credit Control Manager, Admin |
| x_sd_tin | res.partner | Finance Groups, Admin |
| x_sd_bin | res.partner | Finance Groups, Admin |
| margin | sale.order | Sales Manager, Finance Dir, Admin |
| wage | hr.employee | HR Manager, Admin |
| bank_account_id | hr.employee | HR Manager, Admin |
| standard_price | product.template | Accounts Mgr, WH Mgr, Admin |

---

## 8. Menu Access Control

### 8.1 Menu Visibility XML

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <data noupdate="0">

        <!-- ============================================== -->
        <!-- SMART DISTRIBUTION - MENU ACCESS CONTROL      -->
        <!-- Controlling Menu Visibility by Role           -->
        <!-- ============================================== -->

        <!-- ========== ACCOUNTING MENUS ========== -->

        <!-- Accounting Dashboard - Finance Groups -->
        <record id="menu_accounting_dashboard" model="ir.ui.menu">
            <field name="name">Accounting</field>
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_accountant'), ref('group_sd_accounts_manager'), ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Journal Entries - Accounts Manager and above -->
        <record id="account.menu_finance_entries" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_accounts_manager'), ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Accounting Configuration - Finance Director and Admin -->
        <record id="account.menu_finance_configuration" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== SALES MENUS ========== -->

        <!-- Sales Dashboard - Sales Groups -->
        <record id="sale.sale_menu_root" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_sales_officer'), ref('group_sd_sales_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Pricelists - Sales Manager only -->
        <record id="product.menu_pricelist_main" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_sales_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== INVENTORY MENUS ========== -->

        <!-- Inventory Dashboard - Warehouse Groups -->
        <record id="stock.menu_stock_root" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_warehouse_staff'), ref('group_sd_warehouse_manager'), ref('group_sd_production_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Inventory Adjustments - Warehouse Manager only -->
        <record id="stock.menu_stock_inventory_action" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_warehouse_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Stock Valuation - Warehouse Manager, Finance -->
        <record id="stock_account.menu_valuation" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_warehouse_manager'), ref('group_sd_accounts_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== LC MANAGEMENT MENUS ========== -->

        <!-- LC Main Menu - LC Groups -->
        <record id="menu_sd_lc_root" model="ir.ui.menu">
            <field name="name">LC Management</field>
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_lc_officer'), ref('group_sd_lc_administrator'), ref('group_sd_finance_director'), ref('group_sd_administrator')])]"/>
            <field name="sequence">25</field>
        </record>

        <!-- LC Configuration - LC Admin only -->
        <record id="menu_sd_lc_config" model="ir.ui.menu">
            <field name="name">Configuration</field>
            <field name="parent_id" ref="menu_sd_lc_root"/>
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_lc_administrator'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== CREDIT CONTROL MENUS (v2.0: OCA account_credit_control) ========== -->

        <!-- Credit Control Main Menu - now links to OCA account_credit_control views -->
        <record id="menu_sd_credit_root" model="ir.ui.menu">
            <field name="name">Credit Control</field>
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_credit_officer'), ref('group_sd_credit_manager'), ref('group_sd_sales_manager'), ref('group_sd_administrator'), ref('account_credit_control.group_account_credit_control_user')])]"/>
            <field name="sequence">26</field>
        </record>

        <!-- ========== HR MENUS ========== -->

        <!-- HR Main Menu -->
        <record id="hr.menu_hr_root" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_hr_officer'), ref('group_sd_hr_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- Payroll - HR Manager only -->
        <record id="hr_payroll.menu_hr_payroll_root" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_hr_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== MANUFACTURING MENUS ========== -->

        <!-- MRP Main Menu -->
        <record id="mrp.menu_mrp_root" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_production_manager'), ref('group_sd_administrator')])]"/>
        </record>

        <!-- ========== SETTINGS MENU ========== -->

        <!-- Settings - Admin only -->
        <record id="base.menu_administration" model="ir.ui.menu">
            <field name="groups_id" eval="[(6, 0, [ref('group_sd_administrator')])]"/>
        </record>

    </data>
</odoo>
```

---

## 9. Implementation Guidelines

### 9.1 Installation Steps

1. **Create Security Module**
   ```
   smart_distribution_addons/sd_security/
   ├── __manifest__.py
   ├── __init__.py
   ├── security/
   │   ├── security_categories.xml
   │   ├── security_groups.xml
   │   ├── ir.model.access.csv
   │   ├── record_rules.xml
   │   └── field_security.xml
   └── views/
       └── menu_access.xml
   ```

2. **Module Manifest**
   ```python
   # __manifest__.py
   {
       'name': 'Smart Distribution - Security',
       'version': '19.0.1.0.0',
       'category': 'Security',
       'summary': 'RBAC Security Configuration for Smart Distribution',
       'depends': [
           'base', 'account', 'sale', 'purchase',
           'stock', 'mrp', 'hr', 'hr_payroll'
       ],
       'data': [
           'security/security_categories.xml',
           'security/security_groups.xml',
           'security/ir.model.access.csv',
           'security/record_rules.xml',
           'security/field_security.xml',
           'views/menu_access.xml',
       ],
       'installable': True,
       'application': False,
       'auto_install': False,
       'license': 'LGPL-3',
   }
   ```

3. **Install Module**
   ```bash
   ./odoo-bin -c /etc/odoo/odoo.conf -u sd_security -d smart_distribution
   ```

### 9.2 User Assignment Process

1. **Create User Account**
   - Settings > Users & Companies > Users
   - Fill basic information

2. **Assign Security Groups**
   - In User form, go to "Access Rights" tab
   - Select appropriate Smart Distribution groups

3. **Verify Access**
   - Login as the new user
   - Confirm menu visibility
   - Test CRUD operations

### 9.3 Testing Checklist

| Test | User Role | Expected Result |
|------|-----------|-----------------|
| Create Sale Order | Sales Officer | Success |
| Delete Sale Order | Sales Officer | Denied |
| View All Customers | Sales Officer | Only assigned |
| View All Customers | Sales Manager | All visible |
| Create Journal Entry | Accountant | Denied |
| Create Journal Entry | Accounts Mgr | Success |
| Approve LC >$50K | LC Admin | Denied |
| Approve LC >$50K | Finance Dir | Success |
| Modify Credit Limit | Credit Officer | Denied |
| Modify Credit Limit | Credit Manager | Success |
| Access Payroll | HR Officer | Denied |
| Access Payroll | HR Manager | Success |
| Access Settings | All except Admin | Denied |

### 9.4 Audit Requirements

| Action | Logged | Retention |
|--------|--------|-----------|
| User Creation | Yes | 7 years |
| Group Assignment | Yes | 7 years |
| Permission Change | Yes | 7 years |
| Failed Login | Yes | 1 year |
| Data Access | Configurable | 1 year |

---

## 10. Appendices

### Appendix A: Quick Reference - Group IDs

| Group Name | XML ID |
|------------|--------|
| SD Administrator | sd_security.group_sd_administrator |
| Finance Director | sd_security.group_sd_finance_director |
| Accounts Manager | sd_security.group_sd_accounts_manager |
| Accountant | sd_security.group_sd_accountant |
| LC Administrator | sd_security.group_sd_lc_administrator |
| LC Officer | sd_security.group_sd_lc_officer |
| Credit Manager | sd_security.group_sd_credit_manager (v2.0: implies account_credit_control.group_account_credit_control_manager) |
| Credit Officer | sd_security.group_sd_credit_officer (v2.0: implies account_credit_control.group_account_credit_control_user) |
| Sales Manager | sd_security.group_sd_sales_manager |
| Sales Officer | sd_security.group_sd_sales_officer |
| Warehouse Manager | sd_security.group_sd_warehouse_manager |
| Warehouse Staff | sd_security.group_sd_warehouse_staff |
| Production Manager | sd_security.group_sd_production_manager |
| HR Manager | sd_security.group_sd_hr_manager |
| HR Officer | sd_security.group_sd_hr_officer |

### Appendix B: Default User Assignments

| Department | Position | Suggested Group |
|------------|----------|-----------------|
| IT | System Admin | SD Administrator |
| Finance | CFO | Finance Director |
| Finance | Finance Manager | Accounts Manager |
| Finance | Accountant | Accountant |
| Import | Import Manager | LC Administrator |
| Import | Import Executive | LC Officer |
| Credit | Credit Manager | Credit Manager |
| Credit | Credit Analyst | Credit Officer |
| Sales | Sales Director | Sales Manager |
| Sales | Sales Executive | Sales Officer |
| Warehouse | Warehouse Manager | Warehouse Manager |
| Warehouse | Warehouse Staff | Warehouse Staff |
| Production | Production Manager | Production Manager |
| HR | HR Manager | HR Manager |
| HR | HR Executive | HR Officer |

### Appendix C: Related Documents

| Document ID | Document Name | Relationship |
|-------------|---------------|--------------|
| FND-002 | Security Architecture Guide | Security requirements |
| CFG-001 | Odoo Configuration Templates | System setup |
| CFG-002 | Chart of Accounts | Account access |
| DB-002 | Data Dictionary | Model definitions |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-02-05 | SD ERP Team | Initial document creation |

---

*End of Document - CFG-003: User Permissions Matrix*
