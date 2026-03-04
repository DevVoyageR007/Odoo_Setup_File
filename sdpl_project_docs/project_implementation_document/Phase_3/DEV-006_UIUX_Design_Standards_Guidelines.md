# DEV-006: UI/UX Design Standards and Guidelines

**Smart Distribution UniERP Ver 19.00 Implementation**  
**Document Version:** 1.0  
**Last Updated:** 2026-02-03  
**Status:** Draft  
**Author:** UI/UX Design Team  
**Reviewers:** Technical Lead, Frontend Developer, Project Manager

---

## Document Control

| Version | Date | Author | Description |
|---------|------|--------|-------------|
| 1.0 | 2026-02-03 | UI/UX Team | Initial document creation |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [UI Design Principles](#2-ui-design-principles)
3. [Odoo UI Standards](#3-odoo-ui-standards)
4. [Color Scheme and Typography](#4-color-scheme-and-typography)
5. [Iconography](#5-iconography)
6. [Form Design Guidelines](#6-form-design-guidelines)
7. [Navigation and Workflows](#7-navigation-and-workflows)
8. [Responsive Design](#8-responsive-design)
9. [Accessibility](#9-accessibility)
10. [UX Best Practices](#10-ux-best-practices)
11. [Component Library](#11-component-library)
12. [Appendix](#12-appendix)

---

## 1. Executive Summary

### 1.1 Purpose

This document establishes comprehensive UI/UX design standards and guidelines for the Smart Distribution ERP implementation on Odoo 19 Community Edition. It serves as the authoritative reference for all interface design decisions, ensuring consistency, usability, and professional appearance across all modules and custom developments.

### 1.2 Scope

This document applies to:
- All custom module developments (LC Management, Landing Cost Calculator, Credit Control, VAT Compliance)
- Modifications to standard Odoo modules
- Dashboard and reporting interfaces
- Mobile-responsive adaptations
- Third-party integrations requiring UI customization

### 1.3 Target Audience

| Role | Usage |
|------|-------|
| Frontend Developers | Implementation reference for OWL components and QWeb templates |
| Backend Developers | Model field organization and view architecture |
| UI/UX Designers | Design system foundation and pattern library |
| QA Engineers | Visual testing and consistency verification |
| Project Managers | Scope definition and acceptance criteria |

### 1.4 Design Philosophy

**"Clarity Over Complexity"**

The Smart Distribution ERP interface prioritizes:
- **Operational Efficiency:** Minimize clicks for frequent tasks
- **Contextual Intelligence:** Display relevant information based on user role and current workflow state
- **Bangladesh Business Context:** Support for Bengali language, local number formats, and regional conventions
- **FMCG Industry Focus:** Optimized for high-volume transaction processing and inventory management

---

## 2. UI Design Principles

### 2.1 Consistency

All interfaces must maintain visual and behavioral consistency across:
- **Visual Elements:** Colors, typography, spacing, and component styling
- **Interaction Patterns:** Button behaviors, form submissions, and navigation flows
- **Terminology:** Standardized labels and messaging throughout the system

**Implementation Requirement:**
```xml
<!-- Use standardized CSS classes -->
<field name="state" widget="statusbar" 
       options="{'clickable': '1'}"
       class="o_statusbar_smart_dist"/>
```

### 2.2 Simplicity

- **Progressive Disclosure:** Show essential information first; advanced options in collapsed sections
- **Single Responsibility:** Each screen focuses on one primary task
- **Sensible Defaults:** Pre-populate fields based on context and user preferences

### 2.3 Visual Hierarchy

Establish clear hierarchy using:
1. **Size:** Primary actions larger than secondary
2. **Color:** High-contrast colors for critical elements
3. **Position:** Important elements in the top-left (F-pattern reading)
4. **Whitespace:** Group related elements; separate distinct sections

### 2.4 Responsiveness

All interfaces must adapt gracefully from:
- **Desktop:** Full-featured workstation experience (1920×1080 and above)
- **Tablet:** Touch-optimized for warehouse operations (1024×768 and above)
- **Mobile:** Essential functions for field sales (375×667 and above)

---

## 3. Odoo UI Standards

### 3.1 Form Views

#### 3.1.1 Standard Form Layout

```xml
<record id="view_lc_management_form" model="ir.ui.view">
    <field name="name">lc.management.form</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <form string="Letter of Credit">
            <!-- Header: Status bar and primary actions -->
            <header>
                <field name="state" widget="statusbar" 
                       statusbar_visible="draft,confirmed,amended,shipped,completed,cancelled"/>
                <button name="action_confirm" string="Confirm" type="object" 
                        class="btn-primary" states="draft"/>
                <button name="action_amend" string="Amend" type="object" 
                        class="btn-secondary" states="confirmed"/>
            </header>
            
            <!-- Sheet: Main content container -->
            <sheet>
                <!-- Smart buttons row -->
                <div class="oe_button_box" name="button_box">
                    <button name="action_view_shipments" type="object" 
                            class="oe_stat_button" icon="fa-truck">
                        <field name="shipment_count" widget="statinfo"/>
                    </button>
                </div>
                
                <!-- Title and subtitle -->
                <div class="oe_title">
                    <label for="name" class="oe_edit_only"/>
                    <h1>
                        <field name="name" placeholder="e.g., LC-2026-001"/>
                    </h1>
                    <h2>
                        <field name="partner_id" placeholder="Select Vendor"/>
                    </h2>
                </div>
                
                <!-- Main content groups -->
                <group>
                    <group string="LC Information">
                        <field name="lc_type"/>
                        <field name="issue_date"/>
                        <field name="expiry_date"/>
                        <field name="issuing_bank_id"/>
                    </group>
                    <group string="Financial Details">
                        <field name="currency_id"/>
                        <field name="amount"/>
                        <field name="margin_percentage"/>
                        <field name="margin_amount"/>
                    </group>
                </group>
                
                <!-- Notebook for related information -->
                <notebook>
                    <page string="Product Lines">
                        <field name="line_ids">
                            <tree editable="bottom">
                                <field name="product_id"/>
                                <field name="quantity"/>
                                <field name="unit_price"/>
                                <field name="subtotal" sum="Total"/>
                            </tree>
                        </field>
                    </page>
                    <page string="Documents">
                        <field name="document_ids">
                            <tree>
                                <field name="document_type"/>
                                <field name="document_number"/>
                                <field name="received_date"/>
                                <field name="status"/>
                            </tree>
                        </field>
                    </page>
                </notebook>
            </sheet>
            
            <!-- Chatter for communication -->
            <div class="oe_chatter">
                <field name="message_follower_ids"/>
                <field name="activity_ids"/>
                <field name="message_ids"/>
            </div>
        </form>
    </field>
</record>
```

#### 3.1.2 Form Layout Rules

| Element | Specification |
|---------|--------------|
| **Group Width** | Maximum 2 columns per group; use `colspan="2"` for full-width fields |
| **Field Order** | Most important fields first; group logically by business process |
| **Required Fields** | Mark with `required="1"`; display red asterisk automatically |
| **Read-only Fields** | Use `readonly="1"` for computed values; gray background styling |
| **Field Labels** | Always provide `string` attribute for clarity |

### 3.2 List Views

```xml
<record id="view_lc_management_tree" model="ir.ui.view">
    <field name="name">lc.management.tree</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <tree string="Letters of Credit" 
              decoration-muted="state == 'cancelled'"
              decoration-success="state == 'completed'"
              decoration-warning="state == 'amended'">
            <field name="name"/>
            <field name="partner_id"/>
            <field name="issue_date"/>
            <field name="expiry_date"/>
            <field name="currency_id" invisible="1"/>
            <field name="amount" sum="Total Amount"/>
            <field name="state" widget="badge" 
                   decoration-success="state == 'completed'"
                   decoration-info="state == 'confirmed'"
                   decoration-warning="state == 'amended'"
                   decoration-danger="state == 'cancelled'"/>
            <field name="days_to_expiry" widget="integer" 
                   optional="show" class="text-danger"/>
        </tree>
    </field>
</record>
```

#### 3.2.1 List View Standards

- **Column Order:** Identifier → Date → Partner → Amount → Status
- **Aggregations:** Use `sum`, `avg` attributes for numeric columns
- **Decorations:** Apply state-based row coloring sparingly
- **Optional Fields:** Mark non-essential columns as `optional="show"` or `optional="hide"`

### 3.3 Kanban Views

```xml
<record id="view_lc_management_kanban" model="ir.ui.view">
    <field name="name">lc.management.kanban</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <kanban class="o_kanban_mobile o_kanban_lc_management">
            <field name="name"/>
            <field name="partner_id"/>
            <field name="amount"/>
            <field name="currency_id"/>
            <field name="state"/>
            <field name="color"/>
            <templates>
                <t t-name="kanban-box">
                    <div t-attf-class="oe_kanban_global_click o_kanban_card_LC">
                        <div class="o_kanban_card_header">
                            <strong class="o_kanban_record_title">
                                <field name="name"/>
                            </strong>
                            <span class="float-end">
                                <field name="state" widget="label_selection" 
                                       options="{'classes': {'draft': 'default', 'confirmed': 'info', 'completed': 'success', 'cancelled': 'danger'}}"/>
                            </span>
                        </div>
                        <div class="o_kanban_card_content">
                            <div class="o_kanban_primary">
                                <field name="partner_id"/>
                            </div>
                            <div class="o_kanban_secondary text-muted">
                                <field name="amount" widget="monetary"/>
                            </div>
                        </div>
                        <div class="o_kanban_card_footer">
                            <span class="oe_kanban_list_many2many">
                                <field name="tag_ids" widget="many2many_tags" options="{'color_field': 'color'}"/>
                            </span>
                        </div>
                    </div>
                </t>
            </templates>
        </kanban>
    </field>
</record>
```

### 3.4 Dashboard Layouts

```xml
<record id="view_lc_dashboard" model="ir.ui.view">
    <field name="name">lc.management.dashboard</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <dashboard>
            <view type="graph" ref="view_lc_amount_by_month"/>
            <group>
                <group>
                    <view type="stat_button" ref="stat_lc_pending"/>
                    <view type="stat_button" ref="stat_lc_expiring"/>
                </group>
                <group>
                    <view type="pivot" ref="view_lc_pivot_analysis"/>
                </group>
            </group>
        </dashboard>
    </field>
</record>
```

---

## 4. Color Scheme and Typography

### 4.1 Primary Color Palette

#### Brand Colors

| Color Name | Hex Code | RGB | Usage |
|------------|----------|-----|-------|
| **Smart Distribution Blue** | `#1a5276` | rgb(26, 82, 118) | Primary brand color, headers, active states |
| **Smart Blue Light** | `#2980b9` | rgb(41, 128, 185) | Hover states, secondary buttons |
| **Smart Blue Dark** | `#154360` | rgb(21, 67, 96) | Pressed states, emphasis |

#### Neutral Colors

| Color Name | Hex Code | RGB | Usage |
|------------|----------|-----|-------|
| **White** | `#ffffff` | rgb(255, 255, 255) | Backgrounds, text on dark |
| **Gray 50** | `#f8f9fa` | rgb(248, 249, 250) | Light backgrounds, hover |
| **Gray 100** | `#f1f3f4` | rgb(241, 243, 244) | Alternate row backgrounds |
| **Gray 200** | `#e8eaed` | rgb(232, 234, 237) | Borders, dividers |
| **Gray 400** | `#bdc1c6` | rgb(189, 193, 198) | Disabled states, placeholders |
| **Gray 600** | `#80868b` | rgb(128, 134, 139) | Secondary text |
| **Gray 800** | `#3c4043` | rgb(60, 64, 67) | Primary text |
| **Black** | `#202124` | rgb(32, 33, 36) | Headings, emphasis |

### 4.2 Status Colors

| Status | Background | Text | Border | Usage |
|--------|------------|------|--------|-------|
| **Success** | `#d4edda` | `#155724` | `#c3e6cb` | Completed, approved, active |
| **Warning** | `#fff3cd` | `#856404` | `#ffeeba` | Pending, attention needed |
| **Danger** | `#f8d7da` | `#721c24` | `#f5c6cb` | Error, cancelled, expired |
| **Info** | `#d1ecf1` | `#0c5460` | `#bee5eb` | Informational, in progress |
| **Neutral** | `#e2e3e5` | `#383d41` | `#d6d8db` | Draft, default state |

### 4.3 LC-Specific State Colors

| LC State | Color Code | Badge Style | Icon |
|----------|------------|-------------|------|
| **Draft** | `#6c757d` | `btn-secondary` | fa-pencil |
| **Confirmed** | `#17a2b8` | `btn-info` | fa-check-circle |
| **Amended** | `#ffc107` | `btn-warning` | fa-edit |
| **Shipped** | `#6f42c1` | `btn-light` (purple text) | fa-ship |
| **Completed** | `#28a745` | `btn-success` | fa-check-double |
| **Cancelled** | `#dc3545` | `btn-danger` | fa-times-circle |

### 4.4 Typography

#### Font Stack

```scss
// Primary font stack
$font-family-base: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, 
                   "Helvetica Neue", Arial, "Noto Sans", "Liberation Sans", 
                   sans-serif, "Apple Color Emoji", "Segoe UI Emoji";

// Monospace for numbers and codes
$font-family-monospace: SFMono-Regular, Menlo, Monaco, Consolas, 
                        "Liberation Mono", "Courier New", monospace;
```

#### Type Scale

| Element | Size | Weight | Line Height | Letter Spacing |
|---------|------|--------|-------------|----------------|
| **H1** | 2rem (32px) | 600 | 1.2 | -0.5px |
| **H2** | 1.75rem (28px) | 600 | 1.3 | -0.5px |
| **H3** | 1.5rem (24px) | 500 | 1.4 | 0 |
| **H4** | 1.25rem (20px) | 500 | 1.4 | 0 |
| **Body Large** | 1.125rem (18px) | 400 | 1.6 | 0 |
| **Body** | 1rem (16px) | 400 | 1.5 | 0 |
| **Body Small** | 0.875rem (14px) | 400 | 1.5 | 0 |
| **Caption** | 0.75rem (12px) | 400 | 1.4 | 0.25px |
| **Button** | 0.875rem (14px) | 500 | 1 | 0.5px |
| **Badge** | 0.75rem (12px) | 600 | 1 | 0.25px |

### 4.5 SCSS Variables

```scss
// File: static/src/scss/smart_distribution_variables.scss

// Brand Colors
$o-brand-primary: #1a5276;
$o-brand-secondary: #2980b9;
$o-brand-optional: #5dade2;

// Status Colors
$o-status-success: #28a745;
$o-status-warning: #ffc107;
$o-status-danger: #dc3545;
$o-status-info: #17a2b8;

// LC State Colors
$lc-state-draft: #6c757d;
$lc-state-confirmed: #17a2b8;
$lc-state-amended: #ffc107;
$lc-state-shipped: #6f42c1;
$lc-state-completed: #28a745;
$lc-state-cancelled: #dc3545;

// Typography
$o-font-size-base: 1rem;
$o-line-height-base: 1.5;

// Spacing
$o-spacer: 1rem;
$o-spacer-xs: $o-spacer * 0.25;  // 4px
$o-spacer-sm: $o-spacer * 0.5;   // 8px
$o-spacer-md: $o-spacer;         // 16px
$o-spacer-lg: $o-spacer * 1.5;   // 24px
$o-spacer-xl: $o-spacer * 3;     // 48px

// Border Radius
$o-border-radius: 0.25rem;
$o-border-radius-lg: 0.5rem;
$o-border-radius-sm: 0.125rem;
```

---

## 5. Iconography

### 5.1 Icon Standards

#### Font Awesome Icons (Primary)

| Category | Icon | Unicode | Usage |
|----------|------|---------|-------|
| **Actions** | fa-save | \f0c7 | Save record |
| | fa-trash | \f1f8 | Delete |
| | fa-edit | \f044 | Edit |
| | fa-copy | \f0c5 | Duplicate |
| | fa-print | \f02f | Print report |
| **Navigation** | fa-home | \f015 | Dashboard/Home |
| | fa-arrow-left | \f060 | Back |
| | fa-arrow-right | \f061 | Forward |
| | fa-bars | \f0c9 | Menu toggle |
| **Status** | fa-check | \f00c | Success/Complete |
| | fa-times | \f00d | Error/Cancel |
| | fa-exclamation | \f12a | Warning |
| | fa-info-circle | \f05a | Information |
| **Business** | fa-file-invoice | \f571 | LC/Invoice |
| | fa-ship | \f21a | Shipment |
| | fa-warehouse | \f494 | Inventory |
| | fa-money-bill | \f0d6 | Payment |
| | fa-calculator | \f1ec | Landing Cost |

#### Odoo UI Icons (Secondary)

```xml
<!-- Odoo built-in icons for specific widgets -->
<field name="state" widget="statusbar"/>
<field name="priority" widget="priority"/>
<field name="star" widget="boolean_favorite"/>
<field name="activity_ids" widget="list_activity"/>
```

### 5.2 Icon Usage Guidelines

```xml
<!-- Stat buttons -->
<button name="action_view_shipments" type="object" 
        class="oe_stat_button" icon="fa-truck">
    <field name="shipment_count" widget="statinfo"/>
</button>

<!-- Action buttons -->
<button name="action_calculate_landing_cost" string="Calculate" 
        type="object" class="btn-primary" icon="fa-calculator"/>

<!-- Menu items -->
<menuitem id="menu_lc_management" name="LC Management" 
          parent="menu_procurement_root" 
          action="action_lc_management"
          web_icon="sd_lc_management,static/description/icon.png"/>
```

### 5.3 Custom Icon Integration

```scss
// Custom icon font or SVG icons
.o_icon_lc {
    background-image: url('/sd_lc_management/static/src/img/lc_icon.svg');
    width: 24px;
    height: 24px;
    display: inline-block;
    background-size: contain;
}
```

---

## 6. Form Design Guidelines

### 6.1 Field Grouping

#### Logical Group Organization

```xml
<group string="LC Information">
    <group>
        <field name="lc_number"/>
        <field name="lc_type"/>
        <field name="issue_date"/>
    </group>
    <group>
        <field name="issuing_bank_id"/>
        <field name="advising_bank_id"/>
        <field name="expiry_date"/>
    </group>
</group>
```

#### Grouping Rules

| Rule | Implementation |
|------|----------------|
| **Maximum Groups** | 2 columns at the top level; 2 sub-groups per group |
| **Field Count** | 3-5 fields per sub-group for optimal scanning |
| **Logical Flow** | Group by business process or data relationship |
| **Visual Separation** | Use `string` attribute for group titles |

### 6.2 Tabs (Notebook Pages)

```xml
<notebook>
    <page string="General Information" name="general">
        <!-- Primary LC details -->
    </page>
    <page string="Product Lines" name="products">
        <field name="line_ids">
            <tree editable="bottom">
                <!-- Editable grid for line items -->
            </tree>
        </field>
    </page>
    <page string="Documents" name="documents">
        <!-- Document checklist and uploads -->
    </page>
    <page string="Landing Cost" name="landing_cost">
        <!-- Landing cost calculation details -->
    </page>
    <page string="Notes" name="notes">
        <field name="internal_notes"/>
        <field name="terms_conditions"/>
    </page>
</notebook>
```

#### Tab Ordering Priority

1. **Primary Information** (always first)
2. **Line Items/Details** (most frequent access)
3. **Related Records** (documents, shipments)
4. **Calculations/Analysis** (reports, costs)
5. **Audit/History** (logs, communications)

### 6.3 Required Field Indicators

```xml
<!-- Required fields - automatically show red asterisk -->
<field name="lc_number" required="1"/>
<field name="partner_id" required="1"/>
<field name="amount" required="1"/>

<!-- Conditionally required -->
<field name="amendment_reason" 
       required="state == 'amended'"
       attrs="{'invisible': [('state', '!=', 'amended')]}"/>
```

### 6.4 LC Management Form Layout Example

```xml
<record id="view_lc_management_form_detailed" model="ir.ui.view">
    <field name="name">lc.management.form.detailed</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <form string="Letter of Credit" class="o_lc_management_form">
            <header>
                <button name="action_submit_for_approval" string="Submit for Approval" 
                        type="object" class="btn-primary" states="draft"/>
                <button name="action_confirm" string="Confirm" 
                        type="object" class="btn-primary" states="pending_approval"/>
                <button name="action_amend" string="Amend" 
                        type="object" class="btn-secondary" states="confirmed"/>
                <button name="action_mark_shipped" string="Mark as Shipped" 
                        type="object" class="btn-secondary" states="confirmed,amended"/>
                <button name="action_complete" string="Complete" 
                        type="object" class="btn-success" states="shipped"/>
                <button name="action_cancel" string="Cancel" 
                        type="object" class="btn-danger" states="draft,confirmed,amended"/>
                <button name="action_draft" string="Set to Draft" 
                        type="object" class="btn-secondary" states="cancelled"/>
                
                <field name="state" widget="statusbar" 
                       statusbar_visible="draft,pending_approval,confirmed,amended,shipped,completed"/>
            </header>
            
            <sheet>
                <div class="oe_button_box" name="button_box">
                    <button name="action_view_shipments" type="object" 
                            class="oe_stat_button" icon="fa-ship">
                        <field name="shipment_count" widget="statinfo" string="Shipments"/>
                    </button>
                    <button name="action_view_invoices" type="object" 
                            class="oe_stat_button" icon="fa-file-invoice">
                        <field name="invoice_count" widget="statinfo" string="Invoices"/>
                    </button>
                    <button name="action_view_landing_cost" type="object" 
                            class="oe_stat_button" icon="fa-calculator">
                        <field name="landing_cost_calculated" widget="boolean_button" 
                               options="{'terminology': 'calculated'}"/>
                    </button>
                </div>
                
                <div class="oe_title">
                    <h1>
                        <field name="name" placeholder="Auto-generated" readonly="1"/>
                    </h1>
                    <h2>
                        <field name="partner_id" placeholder="Select Supplier" 
                               options="{'no_create': True}"/>
                    </h2>
                </div>
                
                <group>
                    <group string="LC Details">
                        <field name="lc_type" required="1"/>
                        <field name="lc_category"/>
                        <field name="reference_number"/>
                        <field name="proforma_invoice_id"/>
                    </group>
                    <group string="Dates">
                        <field name="issue_date" required="1"/>
                        <field name="expiry_date" required="1"/>
                        <field name="latest_shipment_date"/>
                        <field name="negotiation_date"/>
                    </group>
                </group>
                
                <group>
                    <group string="Banking Information">
                        <field name="issuing_bank_id" required="1" 
                               options="{'no_create': True}"/>
                        <field name="advising_bank_id" options="{'no_create': True}"/>
                        <field name="beneficiary_bank_id" options="{'no_create': True}"/>
                    </group>
                    <group string="Financial Terms">
                        <field name="currency_id" required="1" options="{'no_create': True}"/>
                        <field name="amount" required="1" widget="monetary"/>
                        <field name="tolerance_percentage"/>
                        <field name="incoterm_id" options="{'no_create': True}"/>
                    </group>
                </group>
                
                <notebook>
                    <page string="Products" name="products">
                        <field name="line_ids" widget="section_and_note_one2many">
                            <tree string="LC Lines" editable="bottom">
                                <field name="sequence" widget="handle"/>
                                <field name="product_id" required="1"/>
                                <field name="product_description"/>
                                <field name="quantity" required="1"/>
                                <field name="uom_id" required="1" options="{'no_create': True}"/>
                                <field name="unit_price" required="1"/>
                                <field name="subtotal" widget="monetary"/>
                            </tree>
                        </field>
                        <group class="oe_subtotal_footer">
                            <field name="amount_untaxed" widget="monetary"/>
                            <field name="amount_tax" widget="monetary"/>
                            <div class="oe_subtotal_separator"/>
                            <field name="amount_total" widget="monetary" class="oe_subtotal_footer_separator"/>
                        </group>
                    </page>
                    <page string="Documentary Requirements" name="documents">
                        <field name="document_requirement_ids">
                            <tree editable="bottom">
                                <field name="document_type_id"/>
                                <field name="required"/>
                                <field name="original_count"/>
                                <field name="copy_count"/>
                                <field name="received"/>
                                <field name="received_date"/>
                            </tree>
                        </field>
                    </page>
                    <page string="Landing Cost Calculation" name="landing_cost">
                        <group>
                            <group string="Cost Components">
                                <field name="cif_value" widget="monetary"/>
                                <field name="insurance_cost" widget="monetary"/>
                                <field name="freight_cost" widget="monetary"/>
                                <field name="customs_duty" widget="monetary"/>
                                <field name="vat_amount" widget="monetary"/>
                                <field name="ait_amount" widget="monetary"/>
                                <field name="other_charges" widget="monetary"/>
                            </group>
                            <group string="Totals">
                                <field name="total_landing_cost" widget="monetary"/>
                                <field name="landing_cost_percentage" widget="percentage"/>
                                <field name="per_unit_landing_cost" widget="monetary"/>
                            </group>
                        </group>
                    </page>
                    <page string="Terms &amp; Conditions" name="terms">
                        <field name="partial_shipment_allowed"/>
                        <field name="transhipment_allowed"/>
                        <field name="special_instructions"/>
                    </page>
                </notebook>
            </sheet>
            
            <div class="oe_chatter">
                <field name="message_follower_ids"/>
                <field name="activity_ids"/>
                <field name="message_ids"/>
            </div>
        </form>
    </field>
</record>
```

---

## 7. Navigation and Workflows

### 7.1 Menu Structure

```xml
<!-- Root Menu Structure -->
<menuitem id="menu_smart_distribution_root" 
          name="Smart Distribution" 
          sequence="10"/>

<!-- Procurement Module -->
<menuitem id="menu_procurement_root" 
          name="Procurement" 
          parent="menu_smart_distribution_root" 
          sequence="20"/>

<menuitem id="menu_lc_management" 
          name="LC Management" 
          parent="menu_procurement_root" 
          sequence="10"
          action="action_lc_management"/>

<menuitem id="menu_landing_cost" 
          name="Landing Cost" 
          parent="menu_procurement_root" 
          sequence="20"
          action="action_landing_cost_calculator"/>

<!-- Reporting Menu -->
<menuitem id="menu_procurement_reports" 
          name="Reports" 
          parent="menu_procurement_root" 
          sequence="100"/>

<menuitem id="menu_lc_reports" 
          name="LC Reports" 
          parent="menu_procurement_reports" 
          sequence="10"
          action="action_lc_report_wizard"/>
```

### 7.2 Breadcrumb Standards

Breadcrumbs follow the pattern: **Home > Module > Sub-menu > Record Name**

```xml
<!-- Ensure proper name_get for breadcrumbs -->
<record id="view_lc_management_form" model="ir.ui.view">
    <field name="name">lc.management.form</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <form string="Letter of Credit">
            <!-- Breadcrumb uses name field automatically -->
            <!-- Custom: Override name_get for complex breadcrumbs -->
        </form>
    </field>
</record>
```

```python
# models/lc_management.py
class LcManagement(models.Model):
    _name = 'lc.management'
    _description = 'Letter of Credit Management'
    
    name = fields.Char(string='LC Number', required=True, index=True)
    partner_id = fields.Many2one('res.partner', string='Supplier')
    
    def name_get(self):
        """Custom name for breadcrumbs and references."""
        result = []
        for record in self:
            name = f"{record.name} - {record.partner_id.name[:20]}"
            result.append((record.id, name))
        return result
```

### 7.3 Action Buttons

#### Button Hierarchy

```xml
<!-- Primary Actions -->
<button name="action_confirm" string="Confirm" type="object" 
        class="btn-primary" states="draft"/>

<!-- Secondary Actions -->
<button name="action_amend" string="Amend" type="object" 
        class="btn-secondary" states="confirmed"/>

<!-- Danger Actions -->
<button name="action_cancel" string="Cancel" type="object" 
        class="btn-danger" states="draft,confirmed"/>

<!-- Link-style Actions -->
<button name="action_preview" string="Preview Document" type="object" 
        class="btn-link"/>
```

#### Button States Matrix

| State | Primary Action | Secondary Actions |
|-------|----------------|-------------------|
| Draft | Submit/Confirm | Cancel |
| Confirmed | - | Amend, Mark Shipped, Cancel |
| Amended | - | Mark Shipped, Cancel |
| Shipped | Complete | Cancel |
| Completed | - | - |
| Cancelled | Reset to Draft | - |

### 7.4 Landing Cost Calculator Interface

```xml
<record id="view_landing_cost_wizard_form" model="ir.ui.view">
    <field name="name">landing.cost.wizard.form</field>
    <field name="model">landing.cost.wizard</field>
    <field name="arch" type="xml">
        <form string="Landing Cost Calculator" class="o_landing_cost_calculator">
            <sheet>
                <div class="oe_title">
                    <h1>Landing Cost Calculator</h1>
                    <p class="text-muted">Calculate total landed cost including all Bangladesh customs duties and taxes</p>
                </div>
                
                <group string="Import Value">
                    <group>
                        <field name="cif_value" widget="monetary"/>
                        <field name="currency_id"/>
                        <field name="exchange_rate"/>
                        <field name="cif_value_bdt" widget="monetary" readonly="1"/>
                    </group>
                    <group>
                        <field name="insurance_percentage"/>
                        <field name="insurance_value_bdt" widget="monetary"/>
                        <field name="freight_value_bdt" widget="monetary"/>
                    </group>
                </group>
                
                <group string="Customs Duties &amp; Taxes">
                    <group>
                        <field name="hs_code_id" options="{'no_create': True}"/>
                        <field name="customs_duty_rate" widget="percentage"/>
                        <field name="customs_duty_amount" widget="monetary" readonly="1"/>
                    </group>
                    <group>
                        <field name="regulatory_duty_rate" widget="percentage"/>
                        <field name="regulatory_duty_amount" widget="monetary" readonly="1"/>
                        <field name="supplementary_duty_rate" widget="percentage"/>
                        <field name="supplementary_duty_amount" widget="monetary" readonly="1"/>
                    </group>
                </group>
                
                <group string="VAT &amp; AIT">
                    <group>
                        <field name="vat_rate" widget="percentage"/>
                        <field name="vat_amount" widget="monetary" readonly="1"/>
                    </group>
                    <group>
                        <field name="ait_rate" widget="percentage"/>
                        <field name="ait_amount" widget="monetary" readonly="1"/>
                        <field name="advance_income_tax_rate" widget="percentage"/>
                        <field name="advance_income_tax_amount" widget="monetary" readonly="1"/>
                    </group>
                </group>
                
                <group string="Additional Charges">
                    <group>
                        <field name="port_handling_charges" widget="monetary"/>
                        <field name="documentation_charges" widget="monetary"/>
                        <field name="unloading_charges" widget="monetary"/>
                    </group>
                    <group>
                        <field name="transport_charges" widget="monetary"/>
                        <field name="inspection_charges" widget="monetary"/>
                        <field name="other_charges" widget="monetary"/>
                    </group>
                </group>
                
                <div class="oe_subtotal_footer separator">
                    <group class="oe_subtotal_footer">
                        <field name="total_assessable_value" widget="monetary"/>
                        <field name="total_duties_taxes" widget="monetary"/>
                        <field name="total_additional_charges" widget="monetary"/>
                        <div class="oe_subtotal_separator oe_inline">
                            <label for="total_landed_cost"/>
                        </div>
                        <field name="total_landed_cost" widget="monetary" 
                               class="oe_subtotal_footer_separator"/>
                        <field name="landing_cost_percentage" widget="percentage"/>
                    </group>
                </div>
                
                <group string="Per Unit Cost">
                    <group>
                        <field name="total_quantity"/>
                        <field name="unit_of_measure"/>
                    </group>
                    <group>
                        <field name="per_unit_landed_cost" widget="monetary" readonly="1"/>
                        <field name="per_unit_suggested_price" widget="monetary" readonly="1"/>
                    </group>
                </group>
            </sheet>
            <footer>
                <button name="action_save_calculation" string="Save Calculation" 
                        type="object" class="btn-primary"/>
                <button name="action_export_pdf" string="Export PDF" 
                        type="object" class="btn-secondary"/>
                <button string="Close" class="btn-secondary" special="cancel"/>
            </footer>
        </form>
    </field>
</record>
```

---

## 8. Responsive Design

### 8.1 Mobile-First Approach

All designs must function effectively on mobile devices (375px width minimum) and scale up to desktop resolutions.

### 8.2 Breakpoints

```scss
// File: static/src/scss/smart_distribution_responsive.scss

// Mobile first - base styles
$form-view-mobile-padding: 8px;
$field-mobile-margin: 8px 0;

// Tablet (768px and up)
@media (min-width: 768px) {
    .o_form_view {
        .o_group {
            .o_group_col_6 {
                width: 50%;
            }
        }
    }
}

// Desktop (1024px and up)
@media (min-width: 1024px) {
    .o_form_view {
        .o_group {
            .o_group_col_6 {
                width: 50%;
            }
        }
    }
}

// Large Desktop (1440px and up)
@media (min-width: 1440px) {
    .o_form_view .o_form_sheet {
        max-width: 1140px;
    }
}
```

### 8.3 Mobile Adaptations

#### Form View Mobile Layout

```xml
<!-- Mobile-optimized form view -->
<record id="view_lc_management_form_mobile" model="ir.ui.view">
    <field name="name">lc.management.form.mobile</field>
    <field name="model">lc.management</field>
    <field name="mode">primary</field>
    <field name="priority">20</field>
    <field name="arch" type="xml">
        <form string="LC" class="o_lc_mobile_form">
            <header>
                <field name="state" widget="statusbar" 
                       mobile="true"
                       statusbar_visible="draft,confirmed,completed"/>
            </header>
            <sheet>
                <div class="oe_title">
                    <h2><field name="name"/></h2>
                    <field name="partner_id"/>
                </div>
                <!-- Simplified single-column layout for mobile -->
                <group>
                    <field name="lc_type"/>
                    <field name="issue_date"/>
                    <field name="expiry_date"/>
                    <field name="amount" widget="monetary"/>
                </group>
                <!-- Collapsible sections -->
                <group string="More Details" collapsed="true">
                    <field name="issuing_bank_id"/>
                    <field name="currency_id"/>
                </group>
            </sheet>
        </form>
    </field>
</record>
```

#### Mobile-Responsive SCSS

```scss
// Mobile-specific overrides
@media (max-width: 767px) {
    .o_lc_management_form {
        .o_group {
            // Stack all groups vertically on mobile
            .o_group_col_6 {
                width: 100% !important;
                float: none;
            }
        }
        
        // Make buttons full-width and touch-friendly
        .btn {
            width: 100%;
            margin-bottom: 8px;
            min-height: 44px; // iOS touch target minimum
        }
        
        // Adjust stat buttons for touch
        .oe_stat_button {
            min-width: 80px;
            min-height: 60px;
            
            .o_stat_value {
                font-size: 1.1rem;
            }
        }
        
        // Compact title area
        .oe_title {
            h1 {
                font-size: 1.25rem;
            }
            h2 {
                font-size: 1rem;
            }
        }
    }
    
    // Landing Cost Calculator mobile adjustments
    .o_landing_cost_calculator {
        .oe_subtotal_footer {
            .o_field_widget {
                font-size: 1rem;
            }
        }
    }
}
```

### 8.4 Touch-Friendly Targets

| Element | Minimum Size | Padding |
|---------|--------------|---------|
| Buttons | 44×44px | 12px 24px |
| Form Fields | 44px height | 8px 12px |
| Table Rows | 48px height | - |
| Checkboxes | 24×24px | - |
| Dropdown Items | 44px height | 12px 16px |

---

## 9. Accessibility

### 9.1 WCAG 2.1 AA Compliance

All interfaces must meet WCAG 2.1 Level AA standards for accessibility.

### 9.2 Color Contrast

| Context | Minimum Ratio | Example |
|---------|---------------|---------|
| Normal Text | 4.5:1 | `#202124` on `#ffffff` |
| Large Text (18px+) | 3:1 | `#1a5276` on `#ffffff` |
| UI Components | 3:1 | Border vs background |

### 9.3 Keyboard Navigation

```xml
<!-- Ensure logical tab order -->
<field name="field1" tabindex="1"/>
<field name="field2" tabindex="2"/>

<!-- Skip links for screen readers -->
<div class="sr-only">
    <a href="#main-content">Skip to main content</a>
</div>
```

#### Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Save | Ctrl + S |
| Create New | Ctrl + N |
| Edit | Ctrl + E |
| Discard | Ctrl + D |
| Search | Ctrl + K |
| Navigate Next Record | Alt + N |
| Navigate Previous Record | Alt + P |

### 9.4 Screen Reader Support

```xml
<!-- ARIA labels for complex elements -->
<button name="action_calculate" 
        type="object" 
        class="btn-primary"
        aria-label="Calculate landing cost for this LC">
    <i class="fa fa-calculator" aria-hidden="true"></i>
    Calculate
</button>

<!-- Descriptive field labels -->
<field name="amount" 
       string="LC Amount (USD)"
       help="Total value of the Letter of Credit in foreign currency"/>
```

### 9.5 Focus Indicators

```scss
// Visible focus indicators
*:focus {
    outline: 2px solid $o-brand-primary;
    outline-offset: 2px;
}

// High contrast mode support
@media (prefers-contrast: high) {
    .o_form_view .o_field_widget {
        border: 2px solid currentColor;
    }
}

// Reduced motion support
@media (prefers-reduced-motion: reduce) {
    * {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}
```

---

## 10. UX Best Practices

### 10.1 Feedback Messages

#### Toast Notifications

```javascript
// OWL Component for notifications
/** @odoo-module **/
import { NotificationService } from "@web/core/notifications/notification_service";

class LcManagementController extends Component {
    setup() {
        this.notification = useService("notification");
    }
    
    async actionConfirm() {
        try {
            await this.orm.call("lc.management", "action_confirm", [this.resId]);
            this.notification.add("LC confirmed successfully", {
                type: "success",
                title: "Success",
                sticky: false,
            });
        } catch (error) {
            this.notification.add(error.message, {
                type: "danger",
                title: "Error",
                sticky: true,
            });
        }
    }
}
```

#### Message Types

| Type | Usage | Duration | Icon |
|------|-------|----------|------|
| **Success** | Action completed | 3 seconds | fa-check-circle |
| **Error** | Action failed | Sticky (user dismiss) | fa-times-circle |
| **Warning** | Attention needed | 5 seconds | fa-exclamation-triangle |
| **Info** | General information | 4 seconds | fa-info-circle |

### 10.2 Loading States

```xml
<!-- Button with loading state -->
<button name="action_calculate_landing_cost" 
        string="Calculate" 
        type="object"
        class="btn-primary"
        options="{'loading': 'Calculating...'}"/>
```

```scss
// Loading spinner styles
.o_spinner {
    display: inline-block;
    width: 20px;
    height: 20px;
    border: 2px solid $o-brand-primary;
    border-top-color: transparent;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

// Skeleton loading for lists
.o_skeleton {
    background: linear-gradient(
        90deg,
        $gray-200 25%,
        $gray-100 50%,
        $gray-200 75%
    );
    background-size: 200% 100%;
    animation: shimmer 1.5s infinite;
}

@keyframes shimmer {
    0% { background-position: 200% 0; }
    100% { background-position: -200% 0; }
}
```

### 10.3 Error Handling

#### Form Validation

```xml
<!-- Client-side validation -->
<field name="expiry_date" 
       options="{'datepicker': {'minDate': 'today'}}"/>

<field name="amount" 
       options="{'min': 1}"/>
```

```python
# Server-side validation
class LcManagement(models.Model):
    _name = 'lc.management'
    
    @api.constrains('expiry_date', 'issue_date')
    def _check_dates(self):
        for record in self:
            if record.expiry_date <= record.issue_date:
                raise ValidationError(_(
                    "Expiry date must be after issue date."
                ))
    
    @api.constrains('amount')
    def _check_amount(self):
        for record in self:
            if record.amount <= 0:
                raise ValidationError(_(
                    "LC amount must be greater than zero."
                ))
```

#### Error Display Patterns

```xml
<!-- Inline field error -->
<field name="email" widget="email" 
       placeholder="Enter valid email address"/>

<!-- Form-level errors in header -->
<header>
    <div class="alert alert-danger" role="alert" 
         attrs="{'invisible': [('error_message', '=', False)]}">
        <field name="error_message" readonly="1"/>
    </div>
</header>
```

### 10.4 Empty States

```xml
<!-- Empty state for list views -->
<tree string="LC Lines">
    <field name="product_id"/>
    <field name="quantity"/>
    <field name="unit_price"/>
    
    <!-- Empty state template -->
    <empty>
        <div class="o_view_nocontent_smiling_face">
            <p class="o_view_nocontent_empty_folder">
                Add products to this LC
            </p>
            <p>
                Start by adding the products you want to import.
                <br/>
                You can add multiple lines with different products.
            </p>
        </div>
    </empty>
</tree>
```

---

## 11. Component Library

### 11.1 Button Components

```xml
<!-- Primary Button -->
<button name="action_confirm" string="Confirm" type="object" 
        class="btn-primary"/>

<!-- Secondary Button -->
<button name="action_save_draft" string="Save as Draft" type="object" 
        class="btn-secondary"/>

<!-- Success Button -->
<button name="action_complete" string="Complete" type="object" 
        class="btn-success"/>

<!-- Danger Button -->
<button name="action_cancel" string="Cancel" type="object" 
        class="btn-danger"/>

<!-- Link Button -->
<button name="action_view_details" string="View Details" type="object" 
        class="btn-link"/>

<!-- Stat Button -->
<button name="action_view_shipments" type="object" 
        class="oe_stat_button" icon="fa-truck">
    <field name="shipment_count" widget="statinfo"/>
</button>
```

### 11.2 Field Widgets

```xml
<!-- Monetary Field -->
<field name="amount" widget="monetary"/>

<!-- Date Field -->
<field name="issue_date" widget="date"/>

<!-- DateTime Field -->
<field name="created_at" widget="datetime"/>

<!-- Selection Field with Color -->
<field name="state" widget="badge" 
       decoration-success="state == 'completed'"
       decoration-info="state == 'confirmed'"
       decoration-warning="state == 'amended'"/>

<!-- Many2one with Avatar -->
<field name="user_id" widget="many2one_avatar_user"/>

<!-- Percentage -->
<field name="margin_percentage" widget="percentage"/>

<!-- Progress Bar -->
<field name="completion_percentage" widget="progressbar"/>

<!-- HTML Field -->
<field name="terms_conditions" widget="html"/>

<!-- Image Field -->
<field name="document_image" widget="image"/>
```

### 11.3 Dashboard Components

```xml
<!-- KPI Card -->
<div class="o_kpi_card">
    <div class="o_kpi_icon">
        <i class="fa fa-file-invoice"/>
    </div>
    <div class="o_kpi_content">
        <span class="o_kpi_value">
            <field name="total_lc_count"/>
        </span>
        <span class="o_kpi_label">Total LCs</span>
    </div>
</div>

<!-- Chart Widget -->
<field name="lc_by_month_chart" widget="graph" 
       options="{'type': 'bar', 'stacked': false}"/>

<!-- Pivot Table -->
<field name="landing_cost_analysis" widget="pivot"/>
```

### 11.4 Dashboard Design Pattern

```xml
<record id="view_lc_dashboard_kanban" model="ir.ui.view">
    <field name="name">lc.management.dashboard</field>
    <field name="model">lc.management</field>
    <field name="arch" type="xml">
        <kanban class="o_dashboard_kanban o_lc_dashboard">
            <templates>
                <t t-name="kanban-box">
                    <div class="container o_dashboards">
                        <div class="row">
                            <!-- KPI Cards Row -->
                            <div class="col-12">
                                <div class="row o_kpi_row">
                                    <div class="col-sm-6 col-lg-3 o_kpi_card">
                                        <div class="card">
                                            <div class="card-body">
                                                <h5 class="card-title text-muted">Active LCs</h5>
                                                <h2 class="card-text text-primary">
                                                    <field name="active_lc_count"/>
                                                </h2>
                                                <small class="text-success">
                                                    <i class="fa fa-arrow-up"/> 12% from last month
                                                </small>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="col-sm-6 col-lg-3 o_kpi_card">
                                        <div class="card">
                                            <div class="card-body">
                                                <h5 class="card-title text-muted">Pending Approval</h5>
                                                <h2 class="card-text text-warning">
                                                    <field name="pending_approval_count"/>
                                                </h2>
                                                <small class="text-muted">Requires attention</small>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="col-sm-6 col-lg-3 o_kpi_card">
                                        <div class="card">
                                            <div class="card-body">
                                                <h5 class="card-title text-muted">Expiring Soon</h5>
                                                <h2 class="card-text text-danger">
                                                    <field name="expiring_soon_count"/>
                                                </h2>
                                                <small class="text-danger">Within 30 days</small>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="col-sm-6 col-lg-3 o_kpi_card">
                                        <div class="card">
                                            <div class="card-body">
                                                <h5 class="card-title text-muted">Total Value (BDT)</h5>
                                                <h2 class="card-text text-info">
                                                    <field name="total_lc_value" widget="monetary"/>
                                                </h2>
                                                <small class="text-success">YTD 2026</small>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                            
                            <!-- Charts Row -->
                            <div class="col-lg-8">
                                <div class="card">
                                    <div class="card-header">
                                        <h5>LC Value by Month</h5>
                                    </div>
                                    <div class="card-body">
                                        <field name="lc_by_month_graph" widget="graph"/>
                                    </div>
                                </div>
                            </div>
                            <div class="col-lg-4">
                                <div class="card">
                                    <div class="card-header">
                                        <h5>LC Status Distribution</h5>
                                    </div>
                                    <div class="card-body">
                                        <field name="lc_status_pie" widget="pie_chart"/>
                                    </div>
                                </div>
                            </div>
                            
                            <!-- Recent Activity -->
                            <div class="col-12">
                                <div class="card">
                                    <div class="card-header">
                                        <h5>Recent LC Activity</h5>
                                    </div>
                                    <div class="card-body">
                                        <field name="recent_lc_ids" widget="list">
                                            <tree>
                                                <field name="name"/>
                                                <field name="partner_id"/>
                                                <field name="amount"/>
                                                <field name="state" widget="badge"/>
                                            </tree>
                                        </field>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </t>
            </templates>
        </kanban>
    </field>
</record>
```

---

## 12. Appendix

### 12.1 Color Palette Reference

#### Complete Color Swatches

```
Primary Colors:
┌─────────────────┬─────────┬──────────────────┐
│ Smart Blue      │ #1a5276 │ ████████████████ │
│ Smart Blue Lt   │ #2980b9 │ ████████████████ │
│ Smart Blue Dk   │ #154360 │ ████████████████ │
└─────────────────┴─────────┴──────────────────┘

Status Colors:
┌─────────────────┬─────────┬──────────────────┐
│ Success         │ #28a745 │ ████████████████ │
│ Warning         │ #ffc107 │ ████████████████ │
│ Danger          │ #dc3545 │ ████████████████ │
│ Info            │ #17a2b8 │ ████████████████ │
│ Neutral         │ #6c757d │ ████████████████ │
└─────────────────┴─────────┴──────────────────┘

LC State Colors:
┌─────────────────┬─────────┬──────────────────┐
│ Draft           │ #6c757d │ ████████████████ │
│ Confirmed       │ #17a2b8 │ ████████████████ │
│ Amended         │ #ffc107 │ ████████████████ │
│ Shipped         │ #6f42c1 │ ████████████████ │
│ Completed       │ #28a745 │ ████████████████ │
│ Cancelled       │ #dc3545 │ ████████████████ │
└─────────────────┴─────────┴──────────────────┘

Neutral Palette:
┌─────────────────┬─────────┬──────────────────┐
│ White           │ #ffffff │ ████████████████ │
│ Gray 50         │ #f8f9fa │ ████████████████ │
│ Gray 100        │ #f1f3f4 │ ████████████████ │
│ Gray 200        │ #e8eaed │ ████████████████ │
│ Gray 400        │ #bdc1c6 │ ████████████████ │
│ Gray 600        │ #80868b │ ████████████████ │
│ Gray 800        │ #3c4043 │ ████████████████ │
│ Black           │ #202124 │ ████████████████ │
└─────────────────┴─────────┴──────────────────┘
```

### 12.2 Typography Scale Reference

```
H1: 32px / 2rem    - Page titles, module headers
H2: 28px / 1.75rem - Section headers, form titles
H3: 24px / 1.5rem  - Subsection headers
H4: 20px / 1.25rem - Card titles, group headers

Body Large: 18px / 1.125rem - Important body text
Body: 16px / 1rem           - Standard text
Body Small: 14px / 0.875rem - Secondary text
Caption: 12px / 0.75rem     - Labels, metadata
```

### 12.3 Spacing Reference

| Token | Value | Usage |
|-------|-------|-------|
| `$spacer-xs` | 4px | Tight spacing, icon gaps |
| `$spacer-sm` | 8px | Input padding, small gaps |
| `$spacer-md` | 16px | Default padding, margins |
| `$spacer-lg` | 24px | Section spacing |
| `$spacer-xl` | 48px | Major section breaks |

### 12.4 File Structure

```
sd_base_uiux/
├── __init__.py
├── __manifest__.py
├── static/
│   ├── src/
│   │   ├── scss/
│   │   │   ├── smart_distribution_variables.scss
│   │   │   ├── smart_distribution_common.scss
│   │   │   ├── smart_distribution_form.scss
│   │   │   ├── smart_distribution_list.scss
│   │   │   ├── smart_dashboard.scss
│   │   │   ├── smart_distribution_responsive.scss
│   │   │   └── smart_distribution_accessibility.scss
│   │   ├── xml/
│   │   │   └── lc_templates.xml
│   │   └── js/
│   │       └── widgets/
│   │           ├── landing_cost_widget.js
│   │           └── lc_status_widget.js
│   └── description/
│       └── icon.png
├── views/
│   ├── assets.xml
│   └── base_ui_views.xml
└── data/
    └── ui_configuration_data.xml
```

### 12.5 Quick Reference: SCSS Variables

```scss
// Copy this block to start a new custom module stylesheet

// Import base variables
@import 'smart_distribution_variables';

// Module-specific variables
$lc-primary: $o-brand-primary;
$lc-success: $o-status-success;
$lc-warning: $o-status-warning;
$lc-danger: $o-status-danger;

// Module-specific spacing
$lc-card-padding: $o-spacer-lg;
$lc-field-margin: $o-spacer-md;

// Module-specific components
.o_lc_custom_component {
    // Your custom styles here
}
```

---

## Document Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Technical Lead | | | |
| Frontend Developer | | | |
| Project Manager | | | |
| Client Representative | | | |

---

**End of Document**
