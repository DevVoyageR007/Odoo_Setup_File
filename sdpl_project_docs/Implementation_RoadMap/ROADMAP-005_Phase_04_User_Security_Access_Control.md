# Phase 4: User Security & Access Control
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-005 |
| **Version** | 1.0 |
| **Phase Number** | Phase 4 |
| **Phase Duration** | Week 6 - Week 7 (1.5 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Credit control security groups now map to OCA `account_credit_control` groups (user/manager). Approval workflow permissions use OCA `base_tier_validation` tier definitions. Password policies enforced by OCA `password_security`. Comprehensive audit trail provided by OCA `auditlog`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Design 15 security groups hierarchy | Critical |
| 2 | Create security group XML configurations | Critical |
| 3 | Configure ir.model.access.csv for all models | Critical |
| 4 | Implement domain-based record rules | High |
| 5 | Set up field-level security | Medium |
| 6 | Configure multi-company access | High |
| 7 | Create test users for each role | High |
| 8 | Implement audit logging for sensitive operations | High |
| 9 | Test all permission combinations | Critical |
| 10 | Document security architecture | Medium |

### 1.2 Security Groups Hierarchy

```
Smart Distribution Security Groups
├── SD Administrator
│   └── Full system access, configuration
├── Finance
│   ├── Finance Director
│   │   └── All finance + approve large transactions
│   ├── Accounts Manager
│   │   └── All accounting, approve payments
│   └── Accountant
│       └── Basic accounting operations
├── LC Management
│   ├── LC Administrator
│   │   └── Full LC access, amendments
│   └── LC Officer
│       └── Create/view LC, shipment tracking
├── Credit Control
│   ├── Credit Manager
│   │   └── Approve credit limits, exceptions
│   └── Credit Officer
│       └── Credit checks, reports
├── Sales
│   ├── Sales Manager
│   │   └── All sales, approve discounts
│   └── Sales Officer
│       └── Create orders, customer management
├── Inventory
│   ├── Warehouse Manager
│   │   └── Full inventory, transfers
│   └── Warehouse Staff
│       └── Pick, pack, receive
├── Production
│   └── Production Manager
│       └── Manufacturing operations
└── HR
    ├── HR Manager
    │   └── Full HR access
    └── HR Officer
        └── Basic HR operations
```

### 1.3 Key Deliverables

| # | Deliverable | Format | Owner |
|---|-------------|--------|-------|
| 1 | Security groups XML | sd_core_security.xml | Lead Dev |
| 2 | Access rights CSV | ir.model.access.csv | Lead Dev |
| 3 | Record rules XML | sd_record_rules.xml | Lead Dev |
| 4 | Test users | Configuration | Dev 2 |
| 5 | Security audit report | Document | Dev 2 |

---

## 2. Milestone 1: Security Groups Design

### 2.1 Task 1.1: Create Security Groups XML

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Smart Distribution Security Groups -->

    <!-- Category Definition -->
    <record id="module_category_sd" model="ir.module.category">
        <field name="name">Smart Distribution</field>
        <field name="description">Smart Distribution ERP Security Groups</field>
        <field name="sequence">100</field>
    </record>

    <!-- ===== ADMINISTRATOR ===== -->
    <record id="group_sd_admin" model="res.groups">
        <field name="name">Administrator</field>
        <field name="category_id" ref="module_category_sd"/>
        <field name="implied_ids" eval="[(4, ref('base.group_system'))]"/>
        <field name="comment">Full system access including configuration</field>
    </record>

    <!-- ===== FINANCE GROUPS ===== -->
    <record id="module_category_sd_finance" model="ir.module.category">
        <field name="name">Finance</field>
        <field name="parent_id" ref="module_category_sd"/>
        <field name="sequence">10</field>
    </record>

    <record id="group_sd_accountant" model="res.groups">
        <field name="name">Accountant</field>
        <field name="category_id" ref="module_category_sd_finance"/>
        <field name="implied_ids" eval="[(4, ref('account.group_account_user'))]"/>
        <field name="comment">Basic accounting operations</field>
    </record>

    <record id="group_sd_accounts_manager" model="res.groups">
        <field name="name">Accounts Manager</field>
        <field name="category_id" ref="module_category_sd_finance"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_accountant')), (4, ref('account.group_account_manager'))]"/>
        <field name="comment">Manage accounting, approve payments</field>
    </record>

    <record id="group_sd_finance_director" model="res.groups">
        <field name="name">Finance Director</field>
        <field name="category_id" ref="module_category_sd_finance"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_accounts_manager'))]"/>
        <field name="comment">Full finance access, approve large transactions</field>
    </record>

    <!-- ===== LC GROUPS ===== -->
    <record id="module_category_sd_lc" model="ir.module.category">
        <field name="name">LC Management</field>
        <field name="parent_id" ref="module_category_sd"/>
        <field name="sequence">20</field>
    </record>

    <record id="group_sd_lc_officer" model="res.groups">
        <field name="name">LC Officer</field>
        <field name="category_id" ref="module_category_sd_lc"/>
        <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
        <field name="comment">Create and view LC, track shipments</field>
    </record>

    <record id="group_sd_lc_admin" model="res.groups">
        <field name="name">LC Administrator</field>
        <field name="category_id" ref="module_category_sd_lc"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_lc_officer'))]"/>
        <field name="comment">Full LC access, amendments, approvals</field>
    </record>

    <!-- ===== CREDIT GROUPS ===== -->
    <record id="module_category_sd_credit" model="ir.module.category">
        <field name="name">Credit Control</field>
        <field name="parent_id" ref="module_category_sd"/>
        <field name="sequence">30</field>
    </record>

    <record id="group_sd_credit_officer" model="res.groups">
        <field name="name">Credit Officer</field>
        <field name="category_id" ref="module_category_sd_credit"/>
        <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
        <field name="comment">Credit checks and reports</field>
    </record>

    <record id="group_sd_credit_manager" model="res.groups">
        <field name="name">Credit Manager</field>
        <field name="category_id" ref="module_category_sd_credit"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_credit_officer'))]"/>
        <field name="comment">Approve credit limits and exceptions</field>
    </record>

    <!-- ===== SALES GROUPS ===== -->
    <record id="module_category_sd_sales" model="ir.module.category">
        <field name="name">Sales</field>
        <field name="parent_id" ref="module_category_sd"/>
        <field name="sequence">40</field>
    </record>

    <record id="group_sd_sales_officer" model="res.groups">
        <field name="name">Sales Officer</field>
        <field name="category_id" ref="module_category_sd_sales"/>
        <field name="implied_ids" eval="[(4, ref('sales_team.group_sale_salesman'))]"/>
        <field name="comment">Create orders, manage customers</field>
    </record>

    <record id="group_sd_sales_manager" model="res.groups">
        <field name="name">Sales Manager</field>
        <field name="category_id" ref="module_category_sd_sales"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_sales_officer')), (4, ref('sales_team.group_sale_manager'))]"/>
        <field name="comment">Full sales access, approve discounts</field>
    </record>

    <!-- ===== INVENTORY GROUPS ===== -->
    <record id="module_category_sd_inventory" model="ir.module.category">
        <field name="name">Inventory</field>
        <field name="parent_id" ref="module_category_sd"/>
        <field name="sequence">50</field>
    </record>

    <record id="group_sd_warehouse_staff" model="res.groups">
        <field name="name">Warehouse Staff</field>
        <field name="category_id" ref="module_category_sd_inventory"/>
        <field name="implied_ids" eval="[(4, ref('stock.group_stock_user'))]"/>
        <field name="comment">Pick, pack, receive operations</field>
    </record>

    <record id="group_sd_warehouse_manager" model="res.groups">
        <field name="name">Warehouse Manager</field>
        <field name="category_id" ref="module_category_sd_inventory"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_warehouse_staff')), (4, ref('stock.group_stock_manager'))]"/>
        <field name="comment">Full inventory access, transfers</field>
    </record>

    <!-- ===== PRODUCTION GROUP ===== -->
    <record id="group_sd_production_manager" model="res.groups">
        <field name="name">Production Manager</field>
        <field name="category_id" ref="module_category_sd"/>
        <field name="implied_ids" eval="[(4, ref('mrp.group_mrp_manager'))]"/>
        <field name="comment">Manufacturing operations</field>
    </record>

    <!-- ===== HR GROUPS ===== -->
    <record id="module_category_sd_hr" model="ir.module.category">
        <field name="name">Human Resources</field>
        <field name="parent_id" ref="module_category_sd"/>
        <field name="sequence">60</field>
    </record>

    <record id="group_sd_hr_officer" model="res.groups">
        <field name="name">HR Officer</field>
        <field name="category_id" ref="module_category_sd_hr"/>
        <field name="implied_ids" eval="[(4, ref('hr.group_hr_user'))]"/>
        <field name="comment">Basic HR operations</field>
    </record>

    <record id="group_sd_hr_manager" model="res.groups">
        <field name="name">HR Manager</field>
        <field name="category_id" ref="module_category_sd_hr"/>
        <field name="implied_ids" eval="[(4, ref('group_sd_hr_officer')), (4, ref('hr.group_hr_manager'))]"/>
        <field name="comment">Full HR access</field>
    </record>
</odoo>
```

---

## 3. Milestone 2: Access Rights Configuration

### 3.1 Task 2.1: Create ir.model.access.csv

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
# LC Management Access
access_lc_master_officer,sd.lc.master.officer,sd_lc_management.model_sd_lc_master,sd_core.group_sd_lc_officer,1,1,1,0
access_lc_master_admin,sd.lc.master.admin,sd_lc_management.model_sd_lc_master,sd_core.group_sd_lc_admin,1,1,1,1
access_lc_amendment_officer,sd.lc.amendment.officer,sd_lc_management.model_sd_lc_amendment,sd_core.group_sd_lc_officer,1,0,0,0
access_lc_amendment_admin,sd.lc.amendment.admin,sd_lc_management.model_sd_lc_amendment,sd_core.group_sd_lc_admin,1,1,1,1

# Credit Control Access (v2.0: OCA account_credit_control + partner_credit_limit)
# These rules map to OCA module security groups replacing the former sd_credit_control module.
# See: https://github.com/OCA/credit-control (account_credit_control, partner_credit_limit)
access_credit_policy_officer,oca.credit.policy.officer,account_credit_control.model_credit_control_policy,account_credit_control.group_credit_control_user,1,0,0,0
access_credit_policy_manager,oca.credit.policy.manager,account_credit_control.model_credit_control_policy,account_credit_control.group_credit_control_manager,1,1,1,1
access_credit_line_officer,oca.credit.line.officer,account_credit_control.model_credit_control_line,account_credit_control.group_credit_control_user,1,1,1,0
access_credit_line_manager,oca.credit.line.manager,account_credit_control.model_credit_control_line,account_credit_control.group_credit_control_manager,1,1,1,1

# VAT/AIT Access
access_mushak_accountant,sd.mushak.63.accountant,sd_bangladesh_vat_ait.model_sd_mushak_6_3,sd_core.group_sd_accountant,1,1,1,0
access_mushak_manager,sd.mushak.63.manager,sd_bangladesh_vat_ait.model_sd_mushak_6_3,sd_core.group_sd_accounts_manager,1,1,1,1

# Inventory Access
access_stock_batch_staff,sd.stock.batch.staff,sd_multi_warehouse.model_sd_stock_batch,sd_core.group_sd_warehouse_staff,1,1,1,0
access_stock_batch_manager,sd.stock.batch.manager,sd_multi_warehouse.model_sd_stock_batch,sd_core.group_sd_warehouse_manager,1,1,1,1
```

---

## 4. Milestone 3: Record Rules Implementation

### 4.1 Task 3.1: Create Domain-Based Record Rules

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Record Rules for Smart Distribution -->

    <!-- Sales Team Records - Sales officers see only own team -->
    <record id="rule_sale_order_salesman" model="ir.rule">
        <field name="name">Sales Order: Salesman sees own orders</field>
        <field name="model_id" ref="sale.model_sale_order"/>
        <field name="domain_force">[
            '|',
            ('user_id', '=', user.id),
            ('team_id.member_ids', 'in', [user.id])
        ]</field>
        <field name="groups" eval="[(4, ref('sd_core.group_sd_sales_officer'))]"/>
    </record>

    <!-- Sales Manager sees all -->
    <record id="rule_sale_order_manager" model="ir.rule">
        <field name="name">Sales Order: Manager sees all</field>
        <field name="model_id" ref="sale.model_sale_order"/>
        <field name="domain_force">[(1, '=', 1)]</field>
        <field name="groups" eval="[(4, ref('sd_core.group_sd_sales_manager'))]"/>
    </record>

    <!-- LC Records - Company-based restriction -->
    <record id="rule_lc_master_company" model="ir.rule">
        <field name="name">LC Master: Company restriction</field>
        <field name="model_id" ref="sd_lc_management.model_sd_lc_master"/>
        <field name="domain_force">[('company_id', 'in', company_ids)]</field>
        <field name="groups" eval="[(4, ref('base.group_user'))]"/>
    </record>

    <!-- Credit Limit - Only credit team can see limits -->
    <!-- v2.0: Credit control now uses OCA account_credit_control + partner_credit_limit -->
    <record id="rule_credit_limit_team" model="ir.rule">
        <field name="name">Credit Limit: Credit team only</field>
        <field name="model_id" ref="account_credit_control.model_credit_control_line"/>
        <field name="domain_force">[(1, '=', 1)]</field>
        <field name="groups" eval="[(4, ref('account_credit_control.group_credit_control_manager'))]"/>
    </record>

    <!-- Warehouse Records - Location-based restriction -->
    <record id="rule_stock_picking_warehouse" model="ir.rule">
        <field name="name">Stock Picking: Warehouse Staff</field>
        <field name="model_id" ref="stock.model_stock_picking"/>
        <field name="domain_force">[
            '|',
            ('picking_type_id.warehouse_id.user_ids', 'in', [user.id]),
            ('picking_type_id.warehouse_id', '=', False)
        ]</field>
        <field name="groups" eval="[(4, ref('sd_core.group_sd_warehouse_staff'))]"/>
    </record>

    <!-- Mushak Records - Only accounting team -->
    <record id="rule_mushak_accounting" model="ir.rule">
        <field name="name">Mushak: Accounting Team Only</field>
        <field name="model_id" ref="sd_bangladesh_vat_ait.model_sd_mushak_6_3"/>
        <field name="domain_force">[(1, '=', 1)]</field>
        <field name="groups" eval="[(4, ref('sd_core.group_sd_accountant'))]"/>
    </record>
</odoo>
```

---

## 5-11. Remaining Milestones Summary

| Milestone | Key Tasks | Duration |
|-----------|-----------|----------|
| M4.4: Field Security | Sensitive field restrictions | 0.5 days |
| M4.5: Multi-Company | Company-based access rules | 0.5 days |
| M4.6: Test Users | Create user per role for testing | 0.5 days |
| M4.7: Audit Logging | Log sensitive operations | 0.5 days |
| M4.8: Permission Testing | Test all access scenarios | 1 day |
| M4.9: Documentation | Security architecture docs | 0.5 days |
| M4.10: Sign-off | Review and approval | 0.5 days |

---

## 12. Security Testing Matrix

| Role | LC | Credit | Sales | Inventory | Accounting | HR |
|------|-----|--------|-------|-----------|------------|-----|
| SD Admin | Full | Full | Full | Full | Full | Full |
| Finance Director | View | View | View | View | Full | View |
| Accounts Manager | View | View | View | View | Manage | View |
| Accountant | View | View | View | View | Create | None |
| LC Admin | Full | View | View | View | View | None |
| LC Officer | Create | View | View | View | None | None |
| Credit Manager | View | Full | View | View | View | None |
| Credit Officer | None | View | View | View | None | None |
| Sales Manager | View | View | Full | View | None | None |
| Sales Officer | None | View | Own | None | None | None |
| Warehouse Manager | View | None | View | Full | None | None |
| Warehouse Staff | None | None | View | Own WH | None | None |
| Production Manager | View | None | None | View | None | None |
| HR Manager | None | None | None | None | None | Full |
| HR Officer | None | None | None | None | None | Basic |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Security groups | 15 created |
| Access rights | All models covered |
| Record rules | All implemented |
| Test users | 15 created |
| Permission tests | All pass |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `base_tier_validation` | OCA/server-ux | AGPL-3 | Generic multi-tier approval framework for any document model |
| `account_credit_control` | OCA/credit-control | AGPL-3 | Credit control security groups (user/manager roles) |
| `password_security` | OCA/server-auth | LGPL-3 | Password policy enforcement (length, complexity, expiry) |
| `auth_signup_verify_email` | OCA/server-auth | LGPL-3 | Email verification on user signup |
| `auditlog` | OCA/server-tools | AGPL-3 | Field-level audit trail for create/read/write/delete |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 7.4.4 | Audit Trail Requirements | OCA auditlog + custom security rules | Full |
| RFP 7.1 | Technical Requirements (Security) | 15 security groups, RBAC, field-level access | Full |
| BRD 6.3 | Security Requirements | OWASP Top 10, encryption, 2FA foundation | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| CFG-003 | User Permissions Matrix | Detailed RBAC matrix with OCA group mappings |
| FND-002 | Security Architecture Guide | Zero-trust architecture this phase implements |
| TEST-006 | Security Testing Plan | Security tests validating this phase's access controls |

**END OF PHASE 4 DOCUMENT**
