# SALES MODULE CUSTOMIZATIONS - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-006 | Phase 2: Module Technical Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | MOD-006 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 03, 2026 |
| Priority | Critical ⭐⭐⭐⭐⭐ |
| Review Cycle | 3-Phase Review (Technical, Functional, Security) |
| Estimated Implementation Effort | 280 Person-Hours |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models (Complete)](#3-data-models-complete)
4. [Views and User Interface](#4-views-and-user-interface)
5. [Business Logic & Algorithms](#5-business-logic--algorithms)
6. [Reports](#6-reports)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

The Sales Module Customizations for Smart Distribution ERP encompass critical business-specific requirements that extend standard Odoo 19 Sales functionality. These customizations address mandatory credit control workflows, customer data governance, automated return processing, delivery approval mechanisms, and comprehensive multi-dimensional sales reporting with product hierarchy support.

**Current State Challenges:**
- Manual credit limit checking with 2-4 hour approval delays
- Incomplete customer master data causing delivery and collection issues
- Manual price lookup for sales returns (error-prone)
- No systematic delivery approval workflow
- Limited sales reporting without product hierarchy (Category → Brand → SKU)
- Inconsistent commitment tracking leading to customer disputes

**Target State Benefits:**
- Automated credit control with 15-minute approval cycle
- Enforced complete customer master data at entry
- Automatic last-invoice price fetching for returns
- Structured delivery approval with warehouse notifications
- Multi-dimensional sales and profit reporting
- Systematic commitment tracking with automated reminders

### 1.2 Module Objectives

| Objective ID | Objective Description | Target Metric |
|--------------|----------------------|---------------|
| OBJ-SALES-001 | Reduce credit approval time from 2-4 hours to 15 minutes | 90% reduction |
| OBJ-SALES-002 | Achieve 100% complete customer master data | Zero incomplete records |
| OBJ-SALES-003 | Automate sales return pricing with last invoice fetch | 100% automation |
| OBJ-SALES-004 | Implement delivery approval workflow | 100% compliance |
| OBJ-SALES-005 | Enable multi-dimensional sales and profit reporting | 9 filter dimensions |
| OBJ-SALES-006 | Establish product hierarchy (Category → Brand → SKU) | 3-level structure |
| OBJ-SALES-007 | Implement commitment tracking with alerts | 100% tracking |

### 1.3 Success Criteria

The Sales Module Customizations will be considered successfully implemented when:

1. **Functional Success:**
   - Credit control workflow enforces approval before delivery
   - Customer mandatory fields prevent incomplete record creation
   - Sales returns auto-populate prices from last invoice
   - Delivery approval notifications reach warehouse team
   - Sales reports provide drill-down from Category to Brand to SKU
   - Commitment tracking sends automatic due date reminders

2. **Performance Success:**
   - Credit limit calculation: < 2 seconds
   - Sales report generation: < 10 seconds for monthly data
   - Customer save with validation: < 3 seconds
   - Return price auto-fetch: < 1 second

3. **User Adoption Success:**
   - 100% compliance with mandatory field requirements
   - Credit approval workflow adoption: 100%
   - Sales report usage: Daily by management

### 1.4 Dependencies

#### 1.4.1 Internal Dependencies

| Dependency | Module | Description | Criticality |
|------------|--------|-------------|-------------|
| DEP-001 | Sales (Base) | Core sales order, invoice functionality | Critical |
| DEP-002 | Accounting | Invoice posting, credit note generation | Critical |
| DEP-003 | Inventory | Stock moves, delivery orders, lot tracking | Critical |
| DEP-004 | Contacts | Customer master data extension | Critical |
| DEP-005 | Purchase | Vendor data for returns reference | Medium |
| DEP-006 | Landing Cost | Product cost for profit reporting | High |

#### 1.4.2 External Dependencies

| Dependency | Source | Description | Criticality |
|------------|--------|-------------|-------------|
| EXT-001 | Email Server | Notification delivery | High |
| EXT-002 | SMS Gateway | SMS notifications (optional) | Low |

#### 1.4.3 Technical Dependencies

| Dependency | Component | Version | Purpose |
|------------|-----------|---------|---------|
| TECH-001 | Odoo Framework | 19.0 Community | Base platform |
| TECH-002 | Python | 3.11+ | Development language |
| TECH-003 | PostgreSQL | 15+ | Database |
| TECH-004 | OWL Framework | 2.x | Frontend framework |
| TECH-005 | QWeb | 2.0 | Report templates |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 Sales Order Approval Workflow

#### 2.1.1 Workflow State Machine

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SALES ORDER APPROVAL WORKFLOW                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────┐     ┌─────────────────────┐     ┌─────────────────────┐
│  DRAFT  │────▶│  CREDIT CHECK       │────▶│  CREDIT APPROVED    │
└─────────┘     │  (Auto/Queue)       │     └──────────┬──────────┘
                └─────────────────────┘                │
                       │                               │
                       │ (Credit Limit OK)             │
                       │                               │
                       ▼                               ▼
                ┌─────────────────────┐     ┌─────────────────────┐
                │  PENDING CREDIT     │     │  CONFIRMED          │
                │  APPROVAL           │     │  (Stock Reserved)   │
                │  (Credit Control)   │     └──────────┬──────────┘
                └─────────────────────┘                │
                       │                               │
                       │ (Approved)                    │ (Create Delivery)
                       │                               │
                       ▼                               ▼
                ┌─────────────────────┐     ┌─────────────────────┐
                │  REJECTED           │     │  DELIVERY ORDER     │
                │  (With Reason)      │     │  CREATED            │
                └─────────────────────┘     └─────────────────────┘
```

#### 2.1.2 State Transition Rules

| From State | To State | Condition | Auto-Actions |
|------------|----------|-----------|--------------|
| draft | credit_check | User clicks "Confirm" | Calculate exposure |
| credit_check | credit_approved | Exposure ≤ Credit Limit | Reserve stock, notify sales |
| credit_check | pending_credit_approval | Exposure > Credit Limit | Email to Credit Control |
| pending_credit_approval | credit_approved | Credit Control approves | Reserve stock, notify |
| pending_credit_approval | rejected | Credit Control rejects | Notify sales with reason |
| credit_approved | confirmed | Auto transition | Stock reserved |
| confirmed | delivery_created | Delivery order created | Notify warehouse |

#### 2.1.3 Credit Limit Calculation

```python
# Credit Exposure Calculation Formula
EXPOSURE_CALCULATION = {
    "outstanding_amount": "Sum of unpaid customer invoices",
    "pending_so_value": "Sum of confirmed SOs not yet delivered",
    "current_so_value": "Current sales order total amount",
    "total_exposure": "outstanding + pending_so + current_so",
    "available_credit": "credit_limit - total_exposure",
    "credit_utilization_pct": "(total_exposure / credit_limit) × 100"
}

# Approval Decision Matrix
APPROVAL_MATRIX = {
    "auto_approve": "total_exposure <= credit_limit",
    "manual_approval_required": "total_exposure > credit_limit",
    "cod_exception": "payment_terms == 'COD' - skip credit check"
}
```

### 2.2 Customer Mandatory Fields Validation

#### 2.2.1 Required Fields Matrix

| Field | Type | Validation | Business Rule |
|-------|------|------------|---------------|
| name | Char | Required, unique check | Duplicate warning with override |
| area_id | Many2one | Required, dropdown | 8 predefined areas |
| block_id | Many2one | Required, area-dependent | Dynamic based on area |
| sales_officer_id | Many2one | Required, active sales team | Filter: Sales group |
| incharge_id | Many2one | Required | Sales Manager role |
| contact_person | Char | Required | Minimum 3 characters |
| mobile | Char | Required, BD format | Regex: ^(01|\\+8801)[0-9]{9}$ |
| street | Char | Required | Full address |
| credit_limit | Float | Required, ≥ 0 | Default: 0 |
| payment_term_id | Many2one | Required | Default: 30 Days |

#### 2.2.2 Area and Block Structure

```python
AREA_BLOCK_STRUCTURE = {
    "Dhaka Metro": ["Block A", "Block B", "Block C", "Block D", "Block E", "Block F"],
    "Dhaka Outskirts": ["Tongi", "Gazipur", "Narayanganj", "Savar"],
    "Chittagong": ["Chittagong City", "Anwara", "Patiya", "Hathazari"],
    "Sylhet": ["Sylhet City", "Beanibazar", "Golapganj"],
    "Rajshahi": ["Rajshahi City", "Paba", "Godagari"],
    "Khulna": ["Khulna City", "Dumuria", "Paikgacha"],
    "Barisal": ["Barisal City", "Bakerganj", "Banaripara"],
    "Rangpur": ["Rangpur City", "Pirganj", "Badarganj"]
}
```

### 2.3 Sales Return Auto-Pricing

#### 2.3.1 Price Fetching Algorithm

```python
RETURN_PRICE_ALGORITHM = {
    "step_1": "Search last sales invoice for customer + product",
    "step_2": "If found: Get invoice line unit price",
    "step_3": "If multiple lines: Use most recent invoice line",
    "step_4": "If no invoice found: Display warning, allow manual entry",
    "step_5": "Populate return line price (read-only for standard users)",
    "step_6": "Log price source in audit trail"
}

PRICE_CHANGE_PERMISSIONS = {
    "read_only_roles": ["Sales Officer", "Accountant", "Sales User"],
    "edit_allowed_roles": ["Sales Manager", "Accounts Manager"],
    "edit_requirements": ["Mandatory reason field", "Audit trail logging"]
}
```

### 2.4 Delivery Approval and Notification

#### 2.4.1 Delivery Status Workflow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    DELIVERY APPROVAL WORKFLOW                                │
└─────────────────────────────────────────────────────────────────────────────┘

Pending Delivery ──▶ Approved for Delivery ──▶ Picking ──▶ Ready to Ship 
                                                            │
                                                            ▼
Shipped ──▶ Delivered ──▶ Stock Deducted ──▶ Invoice Created

Notifications:
  1. Credit Approved → Warehouse Team (Email + In-app)
  2. Delivery Created → Logistics Team (Email + In-app)
  3. Shipped → Customer (Email/SMS)
  4. Delivered → Sales Team (In-app)
```

### 2.5 Sales and Profit Reporting

#### 2.5.1 Report Filter Dimensions

| Dimension | Type | Drill-Down | Description |
|-----------|------|------------|-------------|
| Product | Many2one | SKU → Brand → Category | Individual products |
| Category | Many2one | Category → Brand → SKU | Product category level |
| Brand | Selection | Brand → SKU | Brand within category |
| SKU | Many2one | SKU only | Individual stock units |
| Salesperson | Many2one | Person → Area | Sales team member |
| Area | Selection | Area → Block | Geographic area |
| Block | Selection | Block → Customer | Sub-area within area |
| Customer | Many2one | Customer → Invoices | Individual customers |
| Date Range | Date | Day/Month/Year | Custom date range |

#### 2.5.2 Report Columns

| Column | Formula | Data Source |
|--------|---------|-------------|
| Quantity Sold | SUM(quantity) | Sales order lines |
| Sales Value (Gross) | SUM(price_unit × quantity) | Invoice lines |
| Discount | SUM(discount_amount) | Invoice line discounts |
| Net Sales Value | Sales Value - Discount | Calculated |
| Cost Value | SUM(product_cost × quantity) | Landed cost / Manufacturing cost |
| Gross Profit | Net Sales Value - Cost Value | Calculated |
| Gross Margin % | (Gross Profit / Net Sales Value) × 100 | Calculated |

### 2.6 Product Hierarchy (Category → Brand → SKU)

#### 2.6.1 Hierarchy Structure

```
Product Category (product.category)
    └── Brand (smart.product.brand - Custom Model)
            └── SKU/Product (product.product)
                    └── Product Variants (if applicable)

Example:
Baby Diaper (Category)
    ├── Nannys Baby Love (Brand)
    │       ├── Baby Diaper NB 5pcs (SKU)
    │       ├── Baby Diaper NB 30pcs (SKU)
    │       ├── Baby Diaper S 30pcs (SKU)
    │       └── Baby Diaper M 30pcs (SKU)
    └── SmartCare (Brand)
            ├── Baby Diaper S 5pcs (SKU)
            ├── Baby Diaper M 5pcs (SKU)
            └── Baby Diaper L 30pcs (SKU)
```

---

## 3. DATA MODELS (COMPLETE)

### 3.1 Customer Extension Model

```python
# -*- coding: utf-8 -*-
from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError
import re


class ResPartner(models.Model):
    """
    Customer Master Extension
    Adds mandatory fields and validation for Smart Distribution customers
    """
    _inherit = 'res.partner'
    
    # ============================================
    # MANDATORY FIELDS FOR CUSTOMERS
    # ============================================
    
    area_id = fields.Many2one(
        'smart.distribution.area',
        string='Area',
        tracking=True,
        help='Geographic area for customer classification'
    )
    
    block_id = fields.Many2one(
        'smart.distribution.block',
        string='Block',
        domain="[('area_id', '=', area_id)]",
        tracking=True,
        help='Sub-area block within the selected area'
    )
    
    sales_officer_id = fields.Many2one(
        'res.users',
        string='Sales Officer',
        domain=[('share', '=', False)],
        tracking=True,
        help='Primary sales officer assigned to this customer'
    )
    
    incharge_id = fields.Many2one(
        'res.users',
        string='In-charge Name',
        domain=[('share', '=', False)],
        tracking=True,
        help='Sales Manager responsible for this customer'
    )
    
    contact_person = fields.Char(
        string='Contact Person',
        tracking=True,
        help='Primary contact person name'
    )
    
    mobile = fields.Char(
        string='Mobile Number',
        tracking=True,
        help='Mobile number in Bangladesh format (01XXXXXXXXX or +8801XXXXXXXXX)'
    )
    
    credit_limit = fields.Monetary(
        string='Credit Limit (BDT)',
        currency_field='currency_id',
        default=0.0,
        tracking=True,
        help='Maximum credit amount allowed for this customer'
    )
    
    customer_type = fields.Selection([
        ('distributor', 'Distributor'),
        ('wholesaler', 'Wholesaler'),
        ('retailer', 'Retailer'),
        ('corporate', 'Corporate'),
        ('ecommerce', 'E-commerce'),
        ('end_consumer', 'End Consumer')
    ], string='Customer Type', default='retailer', tracking=True)
    
    customer_grade = fields.Selection([
        ('a', 'A - Premium'),
        ('b', 'B - Standard'),
        ('c', 'C - Basic')
    ], string='Customer Grade', compute='_compute_customer_grade', store=True)
    
    # ============================================
    # CREDIT EXPOSURE CALCULATION FIELDS
    # ============================================
    
    outstanding_amount = fields.Monetary(
        string='Outstanding Amount',
        currency_field='currency_id',
        compute='_compute_credit_exposure',
        store=True,
        help='Total unpaid invoice amount'
    )
    
    pending_so_value = fields.Monetary(
        string='Pending SO Value',
        currency_field='currency_id',
        compute='_compute_credit_exposure',
        store=True,
        help='Value of confirmed but not delivered sales orders'
    )
    
    total_exposure = fields.Monetary(
        string='Total Exposure',
        currency_field='currency_id',
        compute='_compute_credit_exposure',
        store=True,
        help='Total credit exposure (Outstanding + Pending SO)'
    )
    
    available_credit = fields.Monetary(
        string='Available Credit',
        currency_field='currency_id',
        compute='_compute_credit_exposure',
        store=True,
        help='Remaining credit limit (Credit Limit - Total Exposure)'
    )
    
    credit_utilization_pct = fields.Float(
        string='Credit Utilization %',
        compute='_compute_credit_exposure',
        store=True,
        help='Percentage of credit limit utilized'
    )
    
    # ============================================
    # VALIDATION METHODS
    # ============================================
    
    @api.constrains('mobile')
    def _check_mobile_format(self):
        """Validate Bangladesh mobile number format"""
        pattern = r'^(01[3-9][0-9]{8}|\\+8801[3-9][0-9]{8})$'
        for partner in self:
            if partner.mobile and not re.match(pattern, partner.mobile):
                raise ValidationError(_(
                    'Invalid mobile number format. Please use format: '
                    '01XXXXXXXXX or +8801XXXXXXXXX'
                ))
    
    @api.constrains('credit_limit')
    def _check_credit_limit(self):
        """Validate credit limit is non-negative"""
        for partner in self:
            if partner.credit_limit < 0:
                raise ValidationError(_('Credit Limit cannot be negative.'))
    
    @api.onchange('area_id')
    def _onchange_area_id(self):
        """Clear block when area changes"""
        self.block_id = False
    
    @api.depends('outstanding_amount', 'pending_so_value', 'credit_limit')
    def _compute_credit_exposure(self):
        """Calculate credit exposure metrics"""
        for partner in self:
            partner.total_exposure = partner.outstanding_amount + partner.pending_so_value
            partner.available_credit = partner.credit_limit - partner.total_exposure
            if partner.credit_limit > 0:
                partner.credit_utilization_pct = (partner.total_exposure / partner.credit_limit) * 100
            else:
                partner.credit_utilization_pct = 0.0
    
    @api.depends('customer_type', 'total_invoiced')
    def _compute_customer_grade(self):
        """Auto-calculate customer grade based on annual purchase"""
        for partner in self:
            annual_purchase = partner.total_invoiced
            if annual_purchase >= 5000000:
                partner.customer_grade = 'a'
            elif annual_purchase >= 1000000:
                partner.customer_grade = 'b'
            else:
                partner.customer_grade = 'c'
    
    # ============================================
    # MANDATORY FIELDS VALIDATION ON WRITE
    # ============================================
    
    @api.model_create_multi
    def create(self, vals_list):
        """Override create to validate mandatory fields for customers"""
        for vals in vals_list:
            if vals.get('customer_rank', 0) > 0:
                self._validate_customer_mandatory_fields(vals, 'create')
        return super(ResPartner, self).create(vals_list)
    
    def write(self, vals):
        """Override write to validate mandatory fields for customers"""
        for partner in self:
            if partner.customer_rank > 0 or vals.get('customer_rank', 0) > 0:
                combined_vals = {**partner.read()[0], **vals}
                self._validate_customer_mandatory_fields(combined_vals, 'write')
        return super(ResPartner, self).write(vals)
    
    def _validate_customer_mandatory_fields(self, vals, operation):
        """
        Validate all mandatory fields are present for customer records
        """
        mandatory_fields = {
            'name': _('Customer Name'),
            'area_id': _('Area'),
            'block_id': _('Block'),
            'sales_officer_id': _('Sales Officer'),
            'incharge_id': _('In-charge Name'),
            'contact_person': _('Contact Person'),
            'mobile': _('Mobile Number'),
            'street': _('Address'),
            'credit_limit': _('Credit Limit'),
            'property_payment_term_id': _('Payment Terms')
        }
        
        missing_fields = []
        for field, label in mandatory_fields.items():
            if not vals.get(field):
                missing_fields.append(label)
        
        if missing_fields:
            raise ValidationError(_(
                'The following mandatory fields are required for customers:\n%s'
            ) % '\n'.join(['• ' + f for f in missing_fields]))


class SmartDistributionArea(models.Model):
    """Area Master for Geographic Classification"""
    _name = 'smart.distribution.area'
    _description = 'Distribution Area'
    _order = 'name'
    
    name = fields.Char(string='Area Name', required=True)
    code = fields.Char(string='Area Code', required=True, size=3)
    active = fields.Boolean(default=True)
    block_ids = fields.One2many('smart.distribution.block', 'area_id', string='Blocks')
    
    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Area code must be unique!')
    ]


class SmartDistributionBlock(models.Model):
    """Block Master within Areas"""
    _name = 'smart.distribution.block'
    _description = 'Distribution Block'
    _order = 'name'
    
    name = fields.Char(string='Block Name', required=True)
    area_id = fields.Many2one('smart.distribution.area', string='Area', required=True)
    active = fields.Boolean(default=True)
    
    _sql_constraints = [
        ('name_area_unique', 'unique(name, area_id)', 'Block name must be unique within area!')
    ]
```

### 3.2 Sales Order Extension Model

```python
# -*- coding: utf-8 -*-
from odoo import models, fields, api, _, exceptions
from odoo.exceptions import UserError, ValidationError


class SaleOrder(models.Model):
    """
    Sales Order Extension
    Adds credit control workflow, commitment tracking, and approval states
    """
    _inherit = 'sale.order'
    
    # ============================================
    # WORKFLOW STATE ENHANCEMENTS
    # ============================================
    
    state = fields.Selection(selection_add=[
        ('pending_credit_approval', 'Pending Credit Approval'),
        ('credit_approved', 'Credit Approved'),
        ('credit_rejected', 'Credit Rejected')
    ])
    
    credit_status = fields.Selection([
        ('not_checked', 'Not Checked'),
        ('auto_approved', 'Auto Approved'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], string='Credit Status', default='not_checked', tracking=True)
    
    # ============================================
    # CREDIT EXPOSURE FIELDS
    # ============================================
    
    current_exposure = fields.Monetary(
        string='Current Exposure',
        currency_field='currency_id',
        compute='_compute_credit_info',
        help='Total exposure including this order'
    )
    
    credit_limit = fields.Monetary(
        string='Customer Credit Limit',
        currency_field='currency_id',
        related='partner_id.credit_limit',
        help='Credit limit from customer master'
    )
    
    available_credit_before = fields.Monetary(
        string='Available Credit (Before)',
        currency_field='currency_id',
        compute='_compute_credit_info',
        help='Available credit before this order'
    )
    
    # ============================================
    # COMMITMENT TRACKING FIELDS
    # ============================================
    
    commitment_note = fields.Text(
        string='Commitment Note',
        tracking=True,
        help='Any special commitment made to customer'
    )
    
    commitment_date = fields.Date(
        string='Commitment Due Date',
        tracking=True,
        help='Date by which commitment must be fulfilled'
    )
    
    commitment_state = fields.Selection([
        ('none', 'No Commitment'),
        ('pending', 'Pending'),
        ('fulfilled', 'Fulfilled'),
        ('overdue', 'Overdue'),
        ('revised', 'Revised')
    ], string='Commitment State', default='none', compute='_compute_commitment_state', store=True)
    
    commitment_revision_ids = fields.One2many(
        'sale.order.commitment.revision',
        'sale_order_id',
        string='Commitment Revisions',
        help='History of commitment date changes'
    )
    
    # ============================================
    # DELIVERY APPROVAL FIELDS
    # ============================================
    
    delivery_approved = fields.Boolean(
        string='Delivery Approved',
        default=False,
        tracking=True,
        help='Indicates if delivery has been approved by Credit Control'
    )
    
    delivery_approved_by = fields.Many2one(
        'res.users',
        string='Delivery Approved By',
        tracking=True
    )
    
    delivery_approved_date = fields.Datetime(
        string='Delivery Approved Date',
        tracking=True
    )
    
    credit_rejection_reason = fields.Text(
        string='Credit Rejection Reason',
        tracking=True
    )
    
    # ============================================
    # COMPUTE METHODS
    # ============================================
    
    @api.depends('partner_id', 'amount_total')
    def _compute_credit_info(self):
        """Calculate credit exposure information"""
        for order in self:
            if order.partner_id:
                partner = order.partner_id
                order.available_credit_before = partner.available_credit
                order.current_exposure = partner.total_exposure + order.amount_total
            else:
                order.available_credit_before = 0
                order.current_exposure = 0
    
    @api.depends('commitment_date', 'commitment_state')
    def _compute_commitment_state(self):
        """Compute commitment fulfillment state"""
        today = fields.Date.today()
        for order in self:
            if not order.commitment_date:
                order.commitment_state = 'none'
            elif order.commitment_state == 'fulfilled':
                continue
            elif order.commitment_date < today:
                order.commitment_state = 'overdue'
            else:
                order.commitment_state = 'pending'
    
    # ============================================
    # CREDIT CHECK METHODS
    # ============================================
    
    def action_check_credit(self):
        """
        Perform credit limit check and determine approval path
        """
        self.ensure_one()
        
        # Skip credit check for COD orders
        if self.payment_term_id and self.payment_term_id.name == 'COD':
            self.credit_status = 'auto_approved'
            self.state = 'credit_approved'
            return True
        
        partner = self.partner_id
        
        # Calculate exposure
        exposure = partner.total_exposure + self.amount_total
        
        if exposure <= partner.credit_limit:
            # Auto-approve within limit
            self.credit_status = 'auto_approved'
            self.state = 'credit_approved'
            self.delivery_approved = True
            self.delivery_approved_by = self.env.user.id
            self.delivery_approved_date = fields.Datetime.now()
            
            # Send notification
            self._notify_credit_approved()
            return True
        else:
            # Send to credit control
            self.credit_status = 'pending'
            self.state = 'pending_credit_approval'
            self._notify_credit_control_pending()
            return False
    
    def action_credit_approve(self):
        """Credit Control approves the order"""
        self.ensure_one()
        if not self.env.user.has_group('smart_distribution_sales.group_credit_control'):
            raise UserError(_('Only Credit Control users can approve credit.'))
        
        self.write({
            'credit_status': 'approved',
            'state': 'credit_approved',
            'delivery_approved': True,
            'delivery_approved_by': self.env.user.id,
            'delivery_approved_date': fields.Datetime.now()
        })
        self._notify_credit_approved()
    
    def action_credit_reject(self):
        """Credit Control rejects the order"""
        self.ensure_one()
        if not self.env.user.has_group('smart_distribution_sales.group_credit_control'):
            raise UserError(_('Only Credit Control users can reject credit.'))
        
        # Open wizard to capture rejection reason
        return {
            'type': 'ir.actions.act_window',
            'name': _('Reject Credit'),
            'res_model': 'sale.order.credit.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_sale_order_id': self.id}
        }
    
    def _notify_credit_control_pending(self):
        """Send notification to Credit Control team"""
        # Implementation in mail template
        template = self.env.ref('smart_distribution_sales.mail_template_credit_pending')
        if template:
            template.send_mail(self.id, force_send=True)
    
    def _notify_credit_approved(self):
        """Send approval notification to Sales team"""
        template = self.env.ref('smart_distribution_sales.mail_template_credit_approved')
        if template:
            template.send_mail(self.id, force_send=True)


class SaleOrderCommitmentRevision(models.Model):
    """Commitment Revision History"""
    _name = 'sale.order.commitment.revision'
    _description = 'Sale Order Commitment Revision'
    _order = 'revision_date desc'
    
    sale_order_id = fields.Many2one('sale.order', string='Sales Order', required=True, ondelete='cascade')
    original_date = fields.Date(string='Original Date', required=True)
    revised_date = fields.Date(string='Revised Date', required=True)
    revision_reason = fields.Text(string='Revision Reason', required=True)
    revised_by = fields.Many2one('res.users', string='Revised By', default=lambda self: self.env.user)
    revision_date = fields.Datetime(string='Revision Date', default=fields.Datetime.now)
```

### 3.3 Sales Return Model with Auto-Pricing

```python
# -*- coding: utf-8 -*-
from odoo import models, fields, api, _, exceptions
from odoo.exceptions import UserError, ValidationError


class SaleReturn(models.Model):
    """
    Sales Return Management
    Handles customer returns with automatic price fetching and warehouse approval
    """
    _name = 'sale.return'
    _description = 'Sale Return'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name desc'
    
    # ============================================
    # BASIC INFORMATION
    # ============================================
    
    name = fields.Char(string='Return Reference', required=True, copy=False, 
                       readonly=True, default=lambda self: _('New'))
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_warehouse', 'Pending Warehouse Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('posted', 'Posted')
    ], string='Status', default='draft', tracking=True)
    
    date = fields.Date(string='Return Date', required=True, default=fields.Date.today)
    
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True,
        domain=[('customer_rank', '>', 0)],
        tracking=True
    )
    
    original_order_id = fields.Many2one(
        'sale.order',
        string='Original Sales Order',
        domain="[('partner_id', '=', partner_id), ('state', 'in', ['sale', 'done'])]"
    )
    
    original_invoice_id = fields.Many2one(
        'account.move',
        string='Original Invoice',
        domain="[('partner_id', '=', partner_id), ('move_type', '=', 'out_invoice')]"
    )
    
    # ============================================
    # RETURN LINES
    # ============================================
    
    line_ids = fields.One2many('sale.return.line', 'return_id', string='Return Lines')
    
    # ============================================
    # TOTALS
    # ============================================
    
    currency_id = fields.Many2one('res.currency', related='company_id.currency_id')
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)
    
    amount_total = fields.Monetary(
        string='Total',
        currency_field='currency_id',
        compute='_compute_amount_total',
        store=True
    )
    
    # ============================================
    # APPROVAL FIELDS
    # ============================================
    
    grrn_attachment = fields.Binary(string='GRRN Attachment', required=True)
    grrn_filename = fields.Char(string='GRRN Filename')
    
    warehouse_approved_by = fields.Many2one('res.users', string='Warehouse Approved By')
    warehouse_approved_date = fields.Datetime(string='Warehouse Approved Date')
    
    warehouse_rejection_reason = fields.Text(string='Warehouse Rejection Reason')
    
    posted_by = fields.Many2one('res.users', string='Posted By')
    posted_date = fields.Datetime(string='Posted Date')
    
    credit_note_id = fields.Many2one('account.move', string='Credit Note', readonly=True)
    
    # ============================================
    # COMPUTE METHODS
    # ============================================
    
    @api.depends('line_ids.price_total')
    def _compute_amount_total(self):
        for return_order in self:
            return_order.amount_total = sum(line.price_total for line in return_order.line_ids)
    
    # ============================================
    # SEQUENCE GENERATION
    # ============================================
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('sale.return') or _('New')
        return super(SaleReturn, self).create(vals_list)
    
    # ============================================
    # WORKFLOW METHODS
    # ============================================
    
    def action_submit_for_approval(self):
        """Submit return for warehouse approval"""
        self.ensure_one()
        if not self.grrn_attachment:
            raise UserError(_('GRRN attachment is mandatory before submission.'))
        if not self.line_ids:
            raise UserError(_('Please add at least one return line.'))
        
        self.write({'state': 'pending_warehouse'})
        self._notify_warehouse_pending()
    
    def action_warehouse_approve(self):
        """Warehouse approves the return"""
        self.ensure_one()
        if not self.env.user.has_group('stock.group_stock_manager'):
            raise UserError(_('Only warehouse managers can approve returns.'))
        
        self.write({
            'state': 'approved',
            'warehouse_approved_by': self.env.user.id,
            'warehouse_approved_date': fields.Datetime.now()
        })
        self._notify_accounts_approved()
    
    def action_warehouse_reject(self):
        """Warehouse rejects the return - opens wizard for reason"""
        return {
            'type': 'ir.actions.act_window',
            'name': _('Reject Return'),
            'res_model': 'sale.return.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_return_id': self.id}
        }
    
    def action_post_return(self):
        """Post the return and create credit note"""
        self.ensure_one()
        if not self.env.user.has_group('account.group_account_invoice'):
            raise UserError(_('Only accounting users can post returns.'))
        
        # Create credit note
        credit_note = self._create_credit_note()
        
        # Update stock (move to returns location)
        self._update_stock()
        
        self.write({
            'state': 'posted',
            'posted_by': self.env.user.id,
            'posted_date': fields.Datetime.now(),
            'credit_note_id': credit_note.id
        })
    
    def _create_credit_note(self):
        """Create credit note from return"""
        invoice_lines = []
        for line in self.line_ids:
            invoice_lines.append((0, 0, {
                'product_id': line.product_id.id,
                'quantity': line.quantity,
                'price_unit': line.price_unit,
                'tax_ids': [(6, 0, line.tax_ids.ids)]
            }))
        
        credit_note = self.env['account.move'].create({
            'move_type': 'out_refund',
            'partner_id': self.partner_id.id,
            'invoice_date': self.date,
            'invoice_line_ids': invoice_lines,
            'ref': _('Return: %s') % self.name
        })
        credit_note.action_post()
        return credit_note
    
    def _update_stock(self):
        """Update stock - move to returns location"""
        returns_location = self.env.ref('smart_distribution_sales.stock_location_returns')
        for line in self.line_ids:
            self.env['stock.move'].create({
                'product_id': line.product_id.id,
                'product_uom_qty': line.quantity,
                'product_uom': line.product_uom.id,
                'location_id': self.env.ref('stock.stock_location_customers').id,
                'location_dest_id': returns_location.id,
                'name': _('Return: %s') % self.name,
                'origin': self.name
            })._action_done()


class SaleReturnLine(models.Model):
    """Sales Return Line with Auto-Pricing"""
    _name = 'sale.return.line'
    _description = 'Sale Return Line'
    
    return_id = fields.Many2one('sale.return', string='Return Reference', required=True, ondelete='cascade')
    
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain=[('sale_ok', '=', True)]
    )
    
    quantity = fields.Float(string='Quantity', required=True, default=1.0)
    
    product_uom = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        related='product_id.uom_id',
        readonly=True
    )
    
    price_unit = fields.Float(
        string='Unit Price',
        required=True,
        digits='Product Price',
        help='Auto-fetched from last invoice. Editable only by Sales/Accounts Manager.'
    )
    
    price_subtotal = fields.Float(
        string='Subtotal',
        compute='_compute_price_subtotal',
        store=True
    )
    
    price_total = fields.Float(
        string='Total',
        compute='_compute_price_subtotal',
        store=True
    )
    
    tax_ids = fields.Many2many(
        'account.tax',
        string='Taxes',
        domain=[('type_tax_use', '=', 'sale')]
    )
    
    reason = fields.Text(string='Return Reason')
    
    # Price change audit fields
    price_changed = fields.Boolean(string='Price Manually Changed', default=False)
    original_price = fields.Float(string='Original Price', digits='Product Price')
    price_change_reason = fields.Char(string='Price Change Reason')
    price_changed_by = fields.Many2one('res.users', string='Price Changed By')
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Auto-fetch price from last invoice when product selected"""
        if self.product_id and self.return_id.partner_id:
            last_price = self._get_last_invoice_price()
            self.price_unit = last_price
            self.original_price = last_price
            
            # Set default taxes
            self.tax_ids = self.product_id.taxes_id
    
    def _get_last_invoice_price(self):
        """Fetch price from last invoice for customer + product"""
        domain = [
            ('move_type', '=', 'out_invoice'),
            ('partner_id', '=', self.return_id.partner_id.id),
            ('state', '=', 'posted'),
            ('invoice_line_ids.product_id', '=', self.product_id.id)
        ]
        
        last_invoice = self.env['account.move'].search(
            domain, order='invoice_date desc, id desc', limit=1
        )
        
        if last_invoice:
            invoice_line = last_invoice.invoice_line_ids.filtered(
                lambda l: l.product_id == self.product_id
            )[:1]
            return invoice_line.price_unit if invoice_line else 0.0
        
        # No invoice found - return 0 and will show warning
        return 0.0
    
    @api.onchange('price_unit')
    def _onchange_price_unit(self):
        """Track price changes"""
        if self.original_price and self.price_unit != self.original_price:
            self.price_changed = True
            self.price_changed_by = self.env.user.id
    
    @api.depends('quantity', 'price_unit', 'tax_ids')
    def _compute_price_subtotal(self):
        for line in self:
            price = line.price_unit * line.quantity
            taxes = line.tax_ids.compute_all(
                price, 
                currency=line.return_id.currency_id,
                quantity=1,
                product=line.product_id
            )
            line.price_subtotal = taxes['total_excluded']
            line.price_total = taxes['total_included']
```

### 3.4 Product Hierarchy Models

```python
# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class ProductBrand(models.Model):
    """
    Product Brand Master
    Intermediate level between Category and Product
    """
    _name = 'product.brand'
    _description = 'Product Brand'
    _order = 'sequence, name'
    
    name = fields.Char(string='Brand Name', required=True, index=True)
    code = fields.Char(string='Brand Code', required=True, size=5)
    sequence = fields.Integer(string='Sequence', default=10)
    
    category_id = fields.Many2one(
        'product.category',
        string='Product Category',
        required=True,
        help='Parent category for this brand'
    )
    
    description = fields.Text(string='Description')
    
    product_ids = fields.One2many(
        'product.template',
        'brand_id',
        string='Products'
    )
    
    product_count = fields.Integer(
        string='Product Count',
        compute='_compute_product_count'
    )
    
    active = fields.Boolean(default=True)
    
    image = fields.Binary(string='Brand Logo')
    
    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Brand code must be unique!'),
        ('name_category_unique', 'unique(name, category_id)', 
         'Brand name must be unique within category!')
    ]
    
    @api.depends('product_ids')
    def _compute_product_count(self):
        for brand in self:
            brand.product_count = len(brand.product_ids)


class ProductTemplate(models.Model):
    """Product Template Extension for Brand"""
    _inherit = 'product.template'
    
    brand_id = fields.Many2one(
        'product.brand',
        string='Brand',
        index=True,
        help='Brand classification for reporting'
    )
    
    sku_code = fields.Char(
        string='SKU Code',
        index=True,
        help='Stock Keeping Unit code'
    )
    
    # Enhanced category path for reporting
    category_hierarchy = fields.Char(
        string='Category Hierarchy',
        compute='_compute_category_hierarchy',
        store=True,
        help='Full path: Category > Brand > Product'
    )
    
    @api.depends('categ_id', 'brand_id', 'name')
    def _compute_category_hierarchy(self):
        for product in self:
            parts = []
            if product.categ_id:
                parts.append(product.categ_id.name)
            if product.brand_id:
                parts.append(product.brand_id.name)
            parts.append(product.name)
            product.category_hierarchy = ' > '.join(parts)


class ProductProduct(models.Model):
    """Product Variant Extension"""
    _inherit = 'product.product'
    
    @api.model
    def name_search(self, name='', args=None, operator='ilike', limit=100):
        """Enhanced name search including SKU"""
        args = args or []
        domain = []
        if name:
            domain = ['|', '|', '|',
                ('name', operator, name),
                ('sku_code', operator, name),
                ('brand_id.name', operator, name),
                ('default_code', operator, name)
            ]
        return self._search(domain + args, limit=limit, access_rights_uid=self.env.uid)
```


### 3.5 Delivery Approval Model

```python
# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class StockPicking(models.Model):
    """
    Stock Picking Extension for Delivery Approval
    """
    _inherit = 'stock.picking'
    
    delivery_state = fields.Selection([
        ('pending', 'Pending Delivery'),
        ('approved', 'Approved for Delivery'),
        ('picking', 'Picking'),
        ('ready', 'Ready to Ship'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered')
    ], string='Delivery State', default='pending', tracking=True)
    
    credit_approved = fields.Boolean(
        related='sale_id.delivery_approved',
        string='Credit Approved',
        store=True
    )
    
    def action_approve_delivery(self):
        """Approve delivery - triggers notifications"""
        self.ensure_one()
        if not self.credit_approved:
            raise UserError(_('Cannot approve delivery: Credit not approved for this order.'))
        
        self.write({'delivery_state': 'approved'})
        self._notify_warehouse_team()
        self._notify_logistics_team()
    
    def _notify_warehouse_team(self):
        """Send notification to warehouse team"""
        template = self.env.ref('smart_distribution_sales.mail_template_delivery_warehouse')
        if template:
            template.send_mail(self.id, force_send=True)
    
    def _notify_logistics_team(self):
        """Send notification to logistics team"""
        template = self.env.ref('smart_distribution_sales.mail_template_delivery_logistics')
        if template:
            template.send_mail(self.id, force_send=True)
    
    def button_validate(self):
        """Override to update delivery state"""
        res = super(StockPicking, self).button_validate()
        for picking in self:
            if picking.picking_type_id.code == 'outgoing':
                picking.write({'delivery_state': 'delivered'})
        return res
```

---

## 4. VIEWS AND USER INTERFACE

### 4.1 Customer Form View Extension

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- ============================================
         CUSTOMER FORM VIEW EXTENSION
         Adds mandatory fields for Smart Distribution
         ============================================ -->
    
    <record id="view_partner_form_inherit_smart_sales" model="ir.ui.view">
        <field name="name">res.partner.form.inherit.smart.sales</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_partner_form"/>
        <field name="arch" type="xml">
            
            <!-- Add Customer Type after customer_rank field -->
            <xpath expr="//field[@name='customer_rank']" position="after">
                <field name="customer_type" 
                       attrs="{'invisible': [('customer_rank', '=', 0)]}"/>
                <field name="customer_grade" 
                       attrs="{'invisible': [('customer_rank', '=', 0)]}"/>
            </xpath>
            
            <!-- Add mandatory fields to the main form -->
            <xpath expr="//group[@name='sale']" position="inside">
                <group string="Credit Information" 
                       attrs="{'invisible': [('customer_rank', '=', 0)]}">
                    <field name="credit_limit" 
                           attrs="{'required': [('customer_rank', '>', 0)]}"/>
                    <field name="outstanding_amount"/>
                    <field name="pending_so_value"/>
                    <field name="total_exposure"/>
                    <field name="available_credit"/>
                    <field name="credit_utilization_pct" 
                           widget="progressbar"/>
                </group>
            </xpath>
            
            <!-- Add Territory section -->
            <xpath expr="//page[@name='sales_purchases']" position="inside">
                <group string="Territory &amp; Assignment" 
                       attrs="{'invisible': [('customer_rank', '=', 0)]}">
                    <group>
                        <field name="area_id" 
                               attrs="{'required': [('customer_rank', '>', 0)]}"
                               options="{'no_create': True}"/>
                        <field name="block_id" 
                               attrs="{'required': [('customer_rank', '>', 0)]}"
                               options="{'no_create': True}"/>
                    </group>
                    <group>
                        <field name="sales_officer_id" 
                               attrs="{'required': [('customer_rank', '>', 0)]}"
                               options="{'no_create': True}"/>
                        <field name="incharge_id" 
                               attrs="{'required': [('customer_rank', '>', 0)]}"
                               options="{'no_create': True}"/>
                    </group>
                </group>
            </xpath>
            
            <!-- Make contact_person and mobile required -->
            <xpath expr="//field[@name='mobile']" position="attributes">
                <field name="attrs">{
                    'required': [('customer_rank', '>', 0)]
                }</field>
            </xpath>
            
            <!-- Add custom field for contact person -->
            <xpath expr="//field[@name='function']" position="after">
                <field name="contact_person" 
                       attrs="{'required': [('customer_rank', '>', 0)]}"/>
            </xpath>
            
        </field>
    </record>
    
    <!-- ============================================
         CUSTOMER TREE VIEW EXTENSION
         Adds credit exposure columns
         ============================================ -->
    
    <record id="view_partner_tree_inherit_smart_sales" model="ir.ui.view">
        <field name="name">res.partner.tree.inherit.smart.sales</field>
        <field name="model">res.partner</field>
        <field name="inherit_id" ref="base.view_partner_tree"/>
        <field name="arch" type="xml">
            <field name="email" position="after">
                <field name="area_id" optional="show"/>
                <field name="sales_officer_id" optional="show"/>
                <field name="credit_limit" optional="show"/>
                <field name="total_exposure" optional="show"/>
                <field name="available_credit" optional="show"/>
                <field name="credit_utilization_pct" 
                       widget="progressbar" optional="show"/>
            </field>
        </field>
    </record>
    
    <!-- ============================================
         AREA MASTER FORM VIEW
         ============================================ -->
    
    <record id="view_smart_distribution_area_form" model="ir.ui.view">
        <field name="name">smart.distribution.area.form</field>
        <field name="model">smart.distribution.area</field>
        <field name="arch" type="xml">
            <form string="Distribution Area">
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name" placeholder="Area Name"/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="code"/>
                            <field name="active"/>
                        </group>
                    </group>
                    <notebook>
                        <page string="Blocks">
                            <field name="block_ids">
                                <tree editable="bottom">
                                    <field name="name"/>
                                    <field name="active"/>
                                </tree>
                            </field>
                        </page>
                    </notebook>
                </sheet>
            </form>
        </field>
    </record>
    
    <record id="view_smart_distribution_area_tree" model="ir.ui.view">
        <field name="name">smart.distribution.area.tree</field>
        <field name="model">smart.distribution.area</field>
        <field name="arch" type="xml">
            <tree string="Distribution Areas">
                <field name="code"/>
                <field name="name"/>
                <field name="active"/>
            </tree>
        </field>
    </record>
    
    <!-- ============================================
         AREA MASTER ACTIONS AND MENUS
         ============================================ -->
    
    <record id="action_smart_distribution_area" model="ir.actions.act_window">
        <field name="name">Distribution Areas</field>
        <field name="res_model">smart.distribution.area</field>
        <field name="view_mode">tree,form</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                Create your first distribution area
            </p>
            <p>
                Areas are used to classify customers geographically for 
                territory management and sales reporting.
            </p>
        </field>
    </record>
    
    <menuitem id="menu_smart_distribution_area"
              name="Distribution Areas"
              parent="sale.menu_sales_config"
              action="action_smart_distribution_area"
              sequence="50"/>

</odoo>
```

### 4.2 Sales Order Views with Credit Workflow

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- ============================================
         SALES ORDER FORM VIEW - CREDIT WORKFLOW
         ============================================ -->
    
    <record id="view_order_form_inherit_credit" model="ir.ui.view">
        <field name="name">sale.order.form.inherit.credit</field>
        <field name="model">sale.order</field>
        <field name="inherit_id" ref="sale.view_order_form"/>
        <field name="arch" type="xml">
            
            <!-- Add Credit Status to header -->
            <xpath expr="//header" position="inside">
                <field name="credit_status" invisible="1"/>
                <field name="delivery_approved" invisible="1"/>
                
                <!-- Credit Check Button -->
                <button name="action_check_credit" 
                        string="Check Credit" 
                        type="object"
                        class="btn-primary"
                        attrs="{'invisible': [('state', 'not in', ['draft', 'sent'])]}"/>
                
                <!-- Credit Control Buttons -->
                <button name="action_credit_approve" 
                        string="Approve Credit" 
                        type="object"
                        class="btn-success"
                        groups="smart_distribution_sales.group_credit_control"
                        attrs="{'invisible': [('credit_status', '!=', 'pending')]}">
                </button>
                
                <button name="action_credit_reject" 
                        string="Reject Credit" 
                        type="object"
                        class="btn-danger"
                        groups="smart_distribution_sales.group_credit_control"
                        attrs="{'invisible': [('credit_status', '!=', 'pending')]}">
                </button>
            </xpath>
            
            <!-- Modify Confirm button visibility -->
            <xpath expr="//button[@name='action_confirm'][1]" position="attributes">
                <attribute name="attrs">{
                    'invisible': [('state', 'not in', ['sent'])]
                }</attribute>
                <attribute name="class">oe_highlight</attribute>
            </xpath>
            
            <!-- Add Credit Information Tab -->
            <xpath expr="//page[@name='other_information']" position="after">
                <page string="Credit Control" name="credit_control">
                    <group>
                        <group string="Credit Information">
                            <field name="credit_limit"/>
                            <field name="available_credit_before"/>
                            <field name="current_exposure"/>
                            <field name="credit_status"/>
                        </group>
                        <group string="Delivery Approval">
                            <field name="delivery_approved"/>
                            <field name="delivery_approved_by"/>
                            <field name="delivery_approved_date"/>
                            <field name="credit_rejection_reason" 
                                   attrs="{'invisible': [('credit_status', '!=', 'rejected')]}">
                            </field>
                        </group>
                    </group>
                    <group string="Commitment Tracking">
                        <field name="commitment_note"/>
                        <field name="commitment_date"/>
                        <field name="commitment_state"/>
                    </group>
                    <field name="commitment_revision_ids" 
                           attrs="{'invisible': [('commitment_revision_ids', '=', [])]}">
                        <tree>
                            <field name="original_date"/>
                            <field name="revised_date"/>
                            <field name="revision_reason"/>
                            <field name="revised_by"/>
                            <field name="revision_date"/>
                        </tree>
                    </field>
                </page>
            </xpath>
            
        </field>
    </record>
    
    <!-- ============================================
         SALES ORDER TREE VIEW - CREDIT STATUS
         ============================================ -->
    
    <record id="view_order_tree_inherit_credit" model="ir.ui.view">
        <field name="name">sale.order.tree.inherit.credit</field>
        <field name="model">sale.order</field>
        <field name="inherit_id" ref="sale.view_order_tree"/>
        <field name="arch" type="xml">
            <field name="state" position="after">
                <field name="credit_status" 
                       decoration-success="credit_status in ['auto_approved', 'approved']"
                       decoration-warning="credit_status == 'pending'"
                       decoration-danger="credit_status == 'rejected'"
                       widget="badge"/>
                <field name="commitment_date" optional="show"/>
                <field name="commitment_state" optional="show"/>
            </field>
        </field>
    </record>
    
    <!-- ============================================
         SALES ORDER SEARCH VIEW
         ============================================ -->
    
    <record id="view_sales_order_filter_inherit_credit" model="ir.ui.view">
        <field name="name">sale.order.search.inherit.credit</field>
        <field name="model">sale.order</field>
        <field name="inherit_id" ref="sale.view_sales_order_filter"/>
        <field name="arch" type="xml">
            <filter name="my_orders" position="after">
                <separator/>
                <filter string="Pending Credit Approval" 
                        name="pending_credit"
                        domain="[('credit_status', '=', 'pending')]"/>
                <filter string="Credit Approved" 
                        name="credit_approved"
                        domain="[('credit_status', 'in', ['auto_approved', 'approved'])]"/>
                <filter string="Overdue Commitments" 
                        name="overdue_commitment"
                        domain="[('commitment_state', '=', 'overdue')]"/>
            </filter>
            <group position="inside">
                <filter string="Credit Status" name="group_by_credit" 
                        context="{'group_by': 'credit_status'}"/>
                <filter string="Sales Officer" name="group_by_officer" 
                        context="{'group_by': 'partner_id.sales_officer_id'}"/>
                <filter string="Area" name="group_by_area" 
                        context="{'group_by': 'partner_id.area_id'}"/>
            </group>
        </field>
    </record>
    
    <!-- ============================================
         CREDIT CONTROL DASHBOARD ACTION
         ============================================ -->
    
    <record id="action_credit_control_queue" model="ir.actions.act_window">
        <field name="name">Credit Approval Queue</field>
        <field name="res_model">sale.order</field>
        <field name="view_mode">tree,form</field>
        <field name="domain">[('credit_status', '=', 'pending')]</field>
        <field name="context">{'search_default_pending_credit': 1}</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No pending credit approvals
            </p>
            <p>
                Sales orders exceeding customer credit limits will appear here
                for your review and approval/rejection.
            </p>
        </field>
    </record>
    
    <menuitem id="menu_credit_control_queue"
              name="Credit Approval Queue"
              parent="sale.sale_order_menu"
              action="action_credit_control_queue"
              sequence="20"
              groups="smart_distribution_sales.group_credit_control"/>

</odoo>
```

### 4.3 Sales Return Views

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- ============================================
         SALES RETURN FORM VIEW
         ============================================ -->
    
    <record id="view_sale_return_form" model="ir.ui.view">
        <field name="name">sale.return.form</field>
        <field name="model">sale.return</field>
        <field name="arch" type="xml">
            <form string="Sales Return">
                <header>
                    <field name="state" widget="statusbar" 
                           statusbar_visible="draft,pending_warehouse,approved,posted"/>
                    
                    <button name="action_submit_for_approval" 
                            string="Submit for Approval" 
                            type="object"
                            class="btn-primary"
                            attrs="{'invisible': [('state', '!=', 'draft')]}">
                    </button>
                    
                    <button name="action_warehouse_approve" 
                            string="Approve (Warehouse)" 
                            type="object"
                            class="btn-success"
                            groups="stock.group_stock_manager"
                            attrs="{'invisible': [('state', '!=', 'pending_warehouse')]}">
                    </button>
                    
                    <button name="action_warehouse_reject" 
                            string="Reject (Warehouse)" 
                            type="object"
                            class="btn-danger"
                            groups="stock.group_stock_manager"
                            attrs="{'invisible': [('state', '!=', 'pending_warehouse')]}">
                    </button>
                    
                    <button name="action_post_return" 
                            string="Post Return" 
                            type="object"
                            class="btn-primary"
                            groups="account.group_account_invoice"
                            attrs="{'invisible': [('state', '!=', 'approved')]}">
                    </button>
                </header>
                
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>
                    
                    <group>
                        <group>
                            <field name="partner_id" 
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                            </field>
                            <field name="original_order_id" 
                                   domain="[('partner_id', '=', partner_id)]"
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                            </field>
                            <field name="original_invoice_id" 
                                   domain="[('partner_id', '=', partner_id), ('move_type', '=', 'out_invoice')]"
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                            </field>
                        </group>
                        <group>
                            <field name="date" 
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                            </field>
                            <field name="amount_total"/>
                            <field name="credit_note_id" 
                                   attrs="{'invisible': [('credit_note_id', '=', False)]}"/>
                        </group>
                    </group>
                    
                    <notebook>
                        <page string="Return Lines">
                            <field name="line_ids" 
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                                <tree editable="bottom">
                                    <field name="product_id"/>
                                    <field name="quantity"/>
                                    <field name="product_uom"/>
                                    <field name="price_unit" 
                                           attrs="{'readonly': [('parent.state', '!=', 'draft')]}">
                                    </field>
                                    <field name="tax_ids" widget="many2many_tags"/>
                                    <field name="price_subtotal"/>
                                    <field name="reason"/>
                                </tree>
                            </field>
                        </page>
                        
                        <page string="Warehouse Approval">
                            <group>
                                <group>
                                    <field name="grrn_attachment" 
                                           filename="grrn_filename"
                                           attrs="{'required': [('state', 'in', ['pending_warehouse', 'approved', 'posted'])], 
                                                    'readonly': [('state', '!=', 'draft')]}">
                                    </field>
                                    <field name="grrn_filename" invisible="1"/>
                                </group>
                                <group>
                                    <field name="warehouse_approved_by" readonly="1"/>
                                    <field name="warehouse_approved_date" readonly="1"/>
                                    <field name="warehouse_rejection_reason" 
                                           attrs="{'invisible': [('state', '!=', 'rejected')]}">
                                    </field>
                                </group>
                            </group>
                        </page>
                        
                        <page string="Accounting">
                            <group>
                                <group>
                                    <field name="posted_by" readonly="1"/>
                                    <field name="posted_date" readonly="1"/>
                                </group>
                            </group>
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
    
    <!-- ============================================
         SALES RETURN TREE VIEW
         ============================================ -->
    
    <record id="view_sale_return_tree" model="ir.ui.view">
        <field name="name">sale.return.tree</field>
        <field name="model">sale.return</field>
        <field name="arch" type="xml">
            <tree string="Sales Returns" 
                  decoration-info="state == 'draft'"
                  decoration-warning="state == 'pending_warehouse'"
                  decoration-success="state == 'approved'"
                  decoration-muted="state == 'posted'">
                <field name="name"/>
                <field name="date"/>
                <field name="partner_id"/>
                <field name="original_order_id"/>
                <field name="amount_total"/>
                <field name="state"/>
                <field name="warehouse_approved_by"/>
            </tree>
        </field>
    </record>
    
    <!-- ============================================
         SALES RETURN SEARCH VIEW
         ============================================ -->
    
    <record id="view_sale_return_search" model="ir.ui.view">
        <field name="name">sale.return.search</field>
        <field name="model">sale.return</field>
        <field name="arch" type="xml">
            <search string="Search Sales Returns">
                <field name="name"/>
                <field name="partner_id"/>
                <field name="original_order_id"/>
                
                <filter string="Draft" name="draft" domain="[('state', '=', 'draft')]"/>
                <filter string="Pending Warehouse" name="pending" 
                        domain="[('state', '=', 'pending_warehouse')]"/>
                <filter string="Approved" name="approved" domain="[('state', '=', 'approved')]"/>
                <filter string="Posted" name="posted" domain="[('state', '=', 'posted')]"/>
                
                <group expand="0" string="Group By">
                    <filter string="Customer" name="group_by_partner" 
                            context="{'group_by': 'partner_id'}"/>
                    <filter string="Status" name="group_by_state" 
                            context="{'group_by': 'state'}"/>
                    <filter string="Date" name="group_by_date" 
                            context="{'group_by': 'date:month'}"/>
                </group>
            </search>
        </field>
    </record>
    
    <!-- ============================================
         SALES RETURN ACTIONS AND MENUS
         ============================================ -->
    
    <record id="action_sale_return" model="ir.actions.act_window">
        <field name="name">Sales Returns</field>
        <field name="res_model">sale.return</field>
        <field name="view_mode">tree,form</field>
        <field name="search_view_id" ref="view_sale_return_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                Create a new sales return
            </p>
            <p>
                Process customer returns with automatic price fetching from 
                last invoice and warehouse approval workflow.
            </p>
        </field>
    </record>
    
    <menuitem id="menu_sale_return"
              name="Sales Returns"
              parent="sale.sale_order_menu"
              action="action_sale_return"
              sequence="30"/>

</odoo>
```

### 4.4 Product Hierarchy Views

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- ============================================
         PRODUCT BRAND FORM VIEW
         ============================================ -->
    
    <record id="view_product_brand_form" model="ir.ui.view">
        <field name="name">product.brand.form</field>
        <field name="model">product.brand</field>
        <field name="arch" type="xml">
            <form string="Product Brand">
                <sheet>
                    <div class="oe_button_box" name="button_box">
                        <button name="%(product_template_action_brand)d" 
                                type="action"
                                class="oe_stat_button" 
                                icon="fa-cubes">
                            <field name="product_count" widget="statinfo" 
                                   string="Products"/>
                        </button>
                    </div>
                    
                    <field name="image" widget="image" class="oe_avatar"/>
                    
                    <div class="oe_title">
                        <label for="name" class="oe_edit_only"/>
                        <h1>
                            <field name="name" placeholder="Brand Name"/>
                        </h1>
                        <div class="o_row">
                            <field name="code" placeholder="Brand Code"/>
                        </div>
                    </div>
                    
                    <group>
                        <group>
                            <field name="category_id"/>
                            <field name="sequence"/>
                        </group>
                        <group>
                            <field name="active"/>
                        </group>
                    </group>
                    
                    <field name="description" placeholder="Brand description..."/>
                </sheet>
            </form>
        </field>
    </record>
    
    <!-- ============================================
         PRODUCT BRAND TREE VIEW
         ============================================ -->
    
    <record id="view_product_brand_tree" model="ir.ui.view">
        <field name="name">product.brand.tree</field>
        <field name="model">product.brand</field>
        <field name="arch" type="xml">
            <tree string="Product Brands">
                <field name="sequence" widget="handle"/>
                <field name="code"/>
                <field name="name"/>
                <field name="category_id"/>
                <field name="product_count"/>
            </tree>
        </field>
    </record>
    
    <!-- ============================================
         PRODUCT BRAND SEARCH VIEW
         ============================================ -->
    
    <record id="view_product_brand_search" model="ir.ui.view">
        <field name="name">product.brand.search</field>
        <field name="model">product.brand</field>
        <field name="arch" type="xml">
            <search string="Search Product Brands">
                <field name="name"/>
                <field name="code"/>
                <field name="category_id"/>
                
                <group expand="0" string="Group By">
                    <filter string="Category" name="group_by_category" 
                            context="{'group_by': 'category_id'}"/>
                </group>
            </search>
        </field>
    </record>
    
    <!-- ============================================
         PRODUCT BRAND ACTIONS
         ============================================ -->
    
    <record id="action_product_brand" model="ir.actions.act_window">
        <field name="name">Product Brands</field>
        <field name="res_model">product.brand</field>
        <field name="view_mode">tree,form</field>
        <field name="search_view_id" ref="view_product_brand_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                Create your first product brand
            </p>
            <p>
                Brands are used to organize products within categories for 
                sales reporting and analysis.
            </p>
        </field>
    </record>
    
    <record id="product_template_action_brand" model="ir.actions.act_window">
        <field name="name">Products by Brand</field>
        <field name="res_model">product.template</field>
        <field name="view_mode">kanban,tree,form</field>
        <field name="domain">[('brand_id', 'in', context.get('active_ids', []))]</field>
    </record>
    
    <!-- ============================================
         PRODUCT TEMPLATE FORM - ADD BRAND FIELD
         ============================================ -->
    
    <record id="view_product_template_form_inherit_brand" model="ir.ui.view">
        <field name="name">product.template.form.inherit.brand</field>
        <field name="model">product.template</field>
        <field name="inherit_id" ref="product.product_template_form_view"/>
        <field name="arch" type="xml">
            <field name="categ_id" position="after">
                <field name="brand_id" 
                       options="{'no_create': True}"
                       domain="[('category_id', '=', categ_id)]"/>
                <field name="sku_code"/>
            </field>
        </field>
    </record>
    
    <!-- ============================================
         PRODUCT TEMPLATE TREE - ADD BRAND FIELD
         ============================================ -->
    
    <record id="view_product_template_tree_inherit_brand" model="ir.ui.view">
        <field name="name">product.template.tree.inherit.brand</field>
        <field name="model">product.template</field>
        <field name="inherit_id" ref="product.product_template_tree_view"/>
        <field name="arch" type="xml">
            <field name="categ_id" position="after">
                <field name="brand_id" optional="show"/>
                <field name="sku_code" optional="show"/>
            </field>
        </field>
    </record>
    
    <!-- ============================================
         PRODUCT BRAND MENU
         ============================================ -->
    
    <menuitem id="menu_product_brand"
              name="Product Brands"
              parent="sale.prod_config_main"
              action="action_product_brand"
              sequence="10"/>

</odoo>
```

### 4.5 Delivery Approval Views

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- ============================================
         STOCK PICKING FORM - DELIVERY STATE
         ============================================ -->
    
    <record id="view_picking_form_inherit_delivery" model="ir.ui.view">
        <field name="name">stock.picking.form.inherit.delivery</field>
        <field name="model">stock.picking</field>
        <field name="inherit_id" ref="stock.view_picking_form"/>
        <field name="arch" type="xml">
            
            <!-- Add Delivery State to header -->
            <field name="state" position="after">
                <field name="credit_approved" invisible="1"/>
            </field>
            
            <!-- Add Approve Delivery button for outgoing shipments -->
            <button name="action_assign" position="after">
                <button name="action_approve_delivery" 
                        string="Approve Delivery" 
                        type="object"
                        class="btn-primary"
                        attrs="{'invisible': ['|', 
                            ('picking_type_code', '!=', 'outgoing'),
                            ('delivery_state', '!=', 'pending')]}"
                        groups="stock.group_stock_manager"/>
            </button>
            
            <!-- Add Delivery Information group -->
            <xpath expr="//group[@name='origin_grp']" position="after">
                <group string="Delivery Tracking" 
                       attrs="{'invisible': [('picking_type_code', '!=', 'outgoing')]}">
                    <field name="delivery_state" readonly="1"/>
                    <field name="sale_id" readonly="1"/>
                </group>
            </xpath>
            
            <!-- Add warning if credit not approved -->
            <sheet position="inside">
                <div class="alert alert-danger" role="alert"
                     attrs="{'invisible': ['|', 
                        ('picking_type_code', '!=', 'outgoing'),
                        ('credit_approved', '=', True)]}">
                    <strong>Warning!</strong> Credit not approved for this delivery order.
                </div>
            </sheet>
            
        </field>
    </record>
    
    <!-- ============================================
         STOCK PICKING TREE - DELIVERY STATE
         ============================================ -->
    
    <record id="view_picking_tree_inherit_delivery" model="ir.ui.view">
        <field name="name">stock.picking.tree.inherit.delivery</field>
        <field name="model">stock.picking</field>
        <field name="inherit_id" ref="stock.vpicktree"/>
        <field name="arch" type="xml">
            <field name="state" position="after">
                <field name="delivery_state" optional="show"/>
            </field>
        </field>
    </record>
    
    <!-- ============================================
         DELIVERY APPROVAL DASHBOARD ACTION
         ============================================ -->
    
    <record id="action_delivery_approval_queue" model="ir.actions.act_window">
        <field name="name">Delivery Approval Queue</field>
        <field name="res_model">stock.picking</field>
        <field name="view_mode">tree,form</field>
        <field name="domain">[
            ('picking_type_code', '=', 'outgoing'),
            ('delivery_state', '=', 'pending'),
            ('credit_approved', '=', True)
        ]</field>
        <field name="context">{
            'search_default_picking_type_code': 'outgoing',
            'default_picking_type_id': ref('stock.picking_type_out')
        }</field>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                No pending deliveries to approve
            </p>
            <p>
                Deliveries with approved credit will appear here for 
                warehouse approval and processing.
            </p>
        </field>
    </record>
    
    <menuitem id="menu_delivery_approval_queue"
              name="Delivery Approval Queue"
              parent="stock.menu_stock_warehouse_mgmt"
              action="action_delivery_approval_queue"
              sequence="15"
              groups="stock.group_stock_manager"/>

</odoo>
```



---

## 5. BUSINESS LOGIC & ALGORITHMS

### 5.1 Credit Limit Calculation Algorithm

```python
# -*- coding: utf-8 -*-
"""
Credit Limit Calculation Algorithm
====================================
This algorithm calculates customer credit exposure in real-time,
considering outstanding invoices, pending orders, and current transactions.
"""

class CreditLimitCalculator:
    """
    Calculates credit exposure and approval recommendations
    """
    
    @staticmethod
    def calculate_outstanding_amount(partner):
        """
        Calculate total unpaid invoice amount for a customer
        
        Args:
            partner: res.partner record
            
        Returns:
            float: Total outstanding amount
        """
        domain = [
            ('partner_id', '=', partner.id),
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ['not_paid', 'partial'])
        ]
        
        invoices = partner.env['account.move'].search(domain)
        return sum(invoice.amount_residual for invoice in invoices)
    
    @staticmethod
    def calculate_pending_so_value(partner):
        """
        Calculate value of confirmed but not delivered sales orders
        
        Args:
            partner: res.partner record
            
        Returns:
            float: Total pending sales order value
        """
        domain = [
            ('partner_id', '=', partner.id),
            ('state', 'in', ['credit_approved', 'sale']),
            ('delivery_status', '!=', 'full')
        ]
        
        orders = partner.env['sale.order'].search(domain)
        return sum(order.amount_total for order in orders)
    
    @staticmethod
    def calculate_total_exposure(partner, current_order_amount=0):
        """
        Calculate total credit exposure including current order
        
        Formula: Outstanding + Pending SOs + Current Order
        
        Args:
            partner: res.partner record
            current_order_amount: float, optional current order value
            
        Returns:
            dict: Exposure breakdown
        """
        outstanding = CreditLimitCalculator.calculate_outstanding_amount(partner)
        pending_so = CreditLimitCalculator.calculate_pending_so_value(partner)
        
        return {
            'outstanding_amount': outstanding,
            'pending_so_value': pending_so,
            'current_order_amount': current_order_amount,
            'total_exposure': outstanding + pending_so + current_order_amount,
            'credit_limit': partner.credit_limit,
            'available_credit': partner.credit_limit - (outstanding + pending_so + current_order_amount),
            'utilization_percentage': (
                ((outstanding + pending_so + current_order_amount) / partner.credit_limit * 100)
                if partner.credit_limit > 0 else 0
            )
        }
    
    @staticmethod
    def get_credit_decision(partner, order_amount, payment_term):
        """
        Determine credit approval recommendation
        
        Args:
            partner: res.partner record
            order_amount: float, order value
            payment_term: account.payment.term record
            
        Returns:
            dict: Decision with action and message
        """
        # COD orders bypass credit check
        if payment_term and payment_term.name == 'COD':
            return {
                'action': 'auto_approve',
                'requires_approval': False,
                'message': _('COD order - Credit check bypassed'),
                'exposure': CreditLimitCalculator.calculate_total_exposure(partner, order_amount)
            }
        
        exposure = CreditLimitCalculator.calculate_total_exposure(partner, order_amount)
        
        if exposure['total_exposure'] <= partner.credit_limit:
            return {
                'action': 'auto_approve',
                'requires_approval': False,
                'message': _('Within credit limit'),
                'exposure': exposure
            }
        else:
            over_limit = exposure['total_exposure'] - partner.credit_limit
            return {
                'action': 'pending_approval',
                'requires_approval': True,
                'message': _('Exceeds credit limit by %s') % over_limit,
                'exposure': exposure
            }


# Odoo Model Integration
class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    def get_credit_exposure(self, current_order_amount=0):
        """Public method to get credit exposure"""
        return CreditLimitCalculator.calculate_total_exposure(
            self, current_order_amount
        )
    
    def check_credit_limit(self, order_amount, payment_term):
        """Public method to check credit recommendation"""
        return CreditLimitCalculator.get_credit_decision(
            self, order_amount, payment_term
        )
```

### 5.2 Sales Return Auto-Pricing Algorithm

```python
# -*- coding: utf-8 -*-
"""
Sales Return Auto-Pricing Algorithm
=====================================
Automatically fetches the last invoice price for customer/product combination
"""

class ReturnPriceCalculator:
    """
    Calculates return pricing based on historical invoice data
    """
    
    @staticmethod
    def get_last_invoice_price(partner_id, product_id, env):
        """
        Retrieve the unit price from the most recent invoice
        
        Algorithm:
        1. Search for posted invoices for the customer
        2. Filter invoices containing the product
        3. Sort by invoice date (descending)
        4. Return the price from the most recent matching line
        
        Args:
            partner_id: int, customer ID
            product_id: int, product ID
            env: Odoo environment
            
        Returns:
            dict: Price information
        """
        AccountMove = env['account.move']
        
        # Search domain for invoices
        domain = [
            ('move_type', '=', 'out_invoice'),
            ('partner_id', '=', partner_id),
            ('state', '=', 'posted'),
            ('invoice_line_ids.product_id', '=', product_id)
        ]
        
        # Get most recent invoice
        last_invoice = AccountMove.search(
            domain, 
            order='invoice_date desc, id desc', 
            limit=1
        )
        
        if not last_invoice:
            return {
                'found': False,
                'price_unit': 0.0,
                'invoice_id': None,
                'invoice_date': None,
                'message': _('No previous invoice found for this customer and product')
            }
        
        # Find the specific line with this product
        invoice_line = last_invoice.invoice_line_ids.filtered(
            lambda l: l.product_id.id == product_id
        )[:1]
        
        if not invoice_line:
            return {
                'found': False,
                'price_unit': 0.0,
                'invoice_id': None,
                'invoice_date': None,
                'message': _('Product not found in last invoice')
            }
        
        return {
            'found': True,
            'price_unit': invoice_line.price_unit,
            'invoice_id': last_invoice.id,
            'invoice_date': last_invoice.invoice_date,
            'invoice_number': last_invoice.name,
            'message': _('Price fetched from invoice %s dated %s') % (
                last_invoice.name, last_invoice.invoice_date
            )
        }
    
    @staticmethod
    def get_price_history(partner_id, product_id, env, limit=5):
        """
        Get price history for customer/product
        
        Args:
            partner_id: int, customer ID
            product_id: int, product ID
            env: Odoo environment
            limit: int, number of records to return
            
        Returns:
            list: Historical price records
        """
        domain = [
            ('move_type', '=', 'out_invoice'),
            ('partner_id', '=', partner_id),
            ('state', '=', 'posted'),
            ('invoice_line_ids.product_id', '=', product_id)
        ]
        
        invoices = env['account.move'].search(
            domain, 
            order='invoice_date desc', 
            limit=limit
        )
        
        history = []
        for invoice in invoices:
            line = invoice.invoice_line_ids.filtered(
                lambda l: l.product_id.id == product_id
            )[:1]
            if line:
                history.append({
                    'invoice_id': invoice.id,
                    'invoice_number': invoice.name,
                    'invoice_date': invoice.invoice_date,
                    'price_unit': line.price_unit,
                    'quantity': line.quantity
                })
        
        return history


# Integration with Sale Return Line
class SaleReturnLine(models.Model):
    _inherit = 'sale.return.line'
    
    def action_fetch_price_history(self):
        """Open price history view"""
        self.ensure_one()
        
        history = ReturnPriceCalculator.get_price_history(
            self.return_id.partner_id.id,
            self.product_id.id,
            self.env
        )
        
        # Return action to display history
        return {
            'type': 'ir.actions.act_window',
            'name': _('Price History'),
            'res_model': 'account.move',
            'view_mode': 'tree',
            'domain': [('id', 'in', [h['invoice_id'] for h in history])],
            'target': 'new'
        }
```

### 5.3 Commitment Tracking Scheduler

```python
# -*- coding: utf-8 -*-
"""
Commitment Tracking Automated Scheduler
========================================
Sends automated reminders for overdue and due commitments
"""

from odoo import models, api, fields
from datetime import datetime, timedelta


class CommitmentScheduler(models.Model):
    """
    Scheduled actions for commitment tracking
    """
    _name = 'commitment.scheduler'
    _description = 'Commitment Tracking Scheduler'
    
    @api.model
    def _send_commitment_reminders(self):
        """
        Scheduled action: Send daily commitment reminders
        Runs every day at 9:00 AM
        """
        today = fields.Date.today()
        
        # 1. Send reminders for commitments due today
        due_today = self.env['sale.order'].search([
            ('commitment_date', '=', today),
            ('commitment_state', '=', 'pending'),
            ('state', 'not in', ['cancel'])
        ])
        
        for order in due_today:
            order._send_commitment_due_notification()
        
        # 2. Escalate overdue commitments (> 24 hours)
        yesterday = today - timedelta(days=1)
        overdue = self.env['sale.order'].search([
            ('commitment_date', '<', today),
            ('commitment_state', '=', 'overdue'),
            ('state', 'not in', ['cancel', 'done'])
        ])
        
        for order in overdue:
            order._send_commitment_overdue_escalation()
        
        # 3. Send warnings for commitments due tomorrow
        tomorrow = today + timedelta(days=1)
        due_tomorrow = self.env['sale.order'].search([
            ('commitment_date', '=', tomorrow),
            ('commitment_state', '=', 'pending'),
            ('state', 'not in', ['cancel'])
        ])
        
        for order in due_tomorrow:
            order._send_commitment_warning_notification()
        
        return True


# Extend Sale Order with notification methods
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def _send_commitment_due_notification(self):
        """Send notification that commitment is due today"""
        template = self.env.ref(
            'smart_distribution_sales.mail_template_commitment_due',
            raise_if_not_found=False
        )
        if template:
            template.send_mail(self.id, force_send=True)
    
    def _send_commitment_overdue_escalation(self):
        """Escalate overdue commitment to Sales Manager"""
        template = self.env.ref(
            'smart_distribution_sales.mail_template_commitment_overdue',
            raise_if_not_found=False
        )
        if template:
            template.send_mail(self.id, force_send=True)
    
    def _send_commitment_warning_notification(self):
        """Send warning that commitment is due tomorrow"""
        template = self.env.ref(
            'smart_distribution_sales.mail_template_commitment_warning',
            raise_if_not_found=False
        )
        if template:
            template.send_mail(self.id, force_send=True)


# Scheduled Action XML (in data file)
SCHEDULED_ACTION_XML = '''
<record id="ir_cron_commitment_reminders" model="ir.cron">
    <field name="name">Send Commitment Reminders</field>
    <field name="model_id" ref="model_commitment_scheduler"/>
    <field name="state">code</field>
    <field name="code">model._send_commitment_reminders()</field>
    <field name="interval_number">1</field>
    <field name="interval_type">days</field>
    <field name="numbercall">-1</field>
    <field name="nextcall" eval="(DateTime.now().replace(hour=9, minute=0, second=0)).strftime('%Y-%m-%d %H:%M:%S')"/>
    <field name="doall">False</field>
</record>
'''
```

---

## 6. REPORTS

### 6.1 Sales and Profit Report (QWeb)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- ============================================
         SALES AND PROFIT REPORT - QWEB TEMPLATE
         ============================================ -->
    
    <template id="report_sales_profit">
        <t t-call="web.html_container">
            <t t-call="web.external_layout">
                <div class="page">
                    <!-- Report Header -->
                    <div class="oe_structure"/>
                    <h2 class="text-center">Sales and Profit Report</h2>
                    <h4 class="text-center text-muted">
                        <span t-esc="data['date_from']"/> to <span t-esc="data['date_to']"/>
                    </h4>
                    
                    <!-- Filter Information -->
                    <div class="row mt16 mb16">
                        <div class="col-6">
                            <strong>Filters:</strong>
                            <ul>
                                <li t-if="data.get('category_id')">
                                    Category: <span t-esc="data['category_name']"/>
                                </li>
                                <li t-if="data.get('brand_id')">
                                    Brand: <span t-esc="data['brand_name']"/>
                                </li>
                                <li t-if="data.get('product_id')">
                                    Product: <span t-esc="data['product_name']"/>
                                </li>
                                <li t-if="data.get('salesperson_id')">
                                    Salesperson: <span t-esc="data['salesperson_name']"/>
                                </li>
                                <li t-if="data.get('area_id')">
                                    Area: <span t-esc="data['area_name']"/>
                                </li>
                                <li t-if="data.get('customer_id')">
                                    Customer: <span t-esc="data['customer_name']"/>
                                </li>
                            </ul>
                        </div>
                        <div class="col-6 text-right">
                            <p>Report Date: <span t-esc="context_timestamp(datetime.datetime.now()).strftime('%Y-%m-%d %H:%M')"/></p>
                            <p>Generated By: <span t-esc="env.user.name"/></p>
                        </div>
                    </div>
                    
                    <!-- Summary Cards -->
                    <div class="row mt32 mb32">
                        <div class="col-3">
                            <div class="card bg-light">
                                <div class="card-body text-center">
                                    <h5>Total Sales</h5>
                                    <h3 t-esc="data['totals']['net_sales']" 
                                        t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </div>
                            </div>
                        </div>
                        <div class="col-3">
                            <div class="card bg-light">
                                <div class="card-body text-center">
                                    <h5>Total Cost</h5>
                                    <h3 t-esc="data['totals']['cost_value']" 
                                        t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </div>
                            </div>
                        </div>
                        <div class="col-3">
                            <div class="card bg-success text-white">
                                <div class="card-body text-center">
                                    <h5>Gross Profit</h5>
                                    <h3 t-esc="data['totals']['gross_profit']" 
                                        t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </div>
                            </div>
                        </div>
                        <div class="col-3">
                            <div class="card bg-info text-white">
                                <div class="card-body text-center">
                                    <h5>Margin %</h5>
                                    <h3 t-esc="data['totals']['margin_percent']" t-options="{'widget': 'float', 'precision': 2}"/>%
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <!-- Detail Table -->
                    <table class="table table-bordered table-striped">
                        <thead class="thead-light">
                            <tr>
                                <th t-if="data['group_by'] == 'product'">Product</th>
                                <th t-if="data['group_by'] in ['category', 'all']">Category</th>
                                <th t-if="data['group_by'] in ['brand', 'all']">Brand</th>
                                <th t-if="data['group_by'] == 'salesperson'">Salesperson</th>
                                <th t-if="data['group_by'] == 'area'">Area</th>
                                <th t-if="data['group_by'] == 'customer'">Customer</th>
                                <th class="text-right">Quantity</th>
                                <th class="text-right">Gross Sales</th>
                                <th class="text-right">Discount</th>
                                <th class="text-right">Net Sales</th>
                                <th class="text-right">Cost Value</th>
                                <th class="text-right">Gross Profit</th>
                                <th class="text-right">Margin %</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr t-foreach="data['lines']" t-as="line">
                                <td t-if="data['group_by'] == 'product'">
                                    <span t-esc="line['product_name']"/>
                                    <br/>
                                    <small class="text-muted" t-esc="line['sku_code']"/>
                                </td>
                                <td t-if="data['group_by'] in ['category', 'all']" 
                                    t-esc="line.get('category_name', '')"/>
                                <td t-if="data['group_by'] in ['brand', 'all']" 
                                    t-esc="line.get('brand_name', '')"/>
                                <td t-if="data['group_by'] == 'salesperson'" 
                                    t-esc="line.get('salesperson_name', '')"/>
                                <td t-if="data['group_by'] == 'area'" 
                                    t-esc="line.get('area_name', '')"/>
                                <td t-if="data['group_by'] == 'customer'" 
                                    t-esc="line.get('customer_name', '')"/>
                                <td class="text-right" t-esc="line['quantity']"/>
                                <td class="text-right" 
                                    t-esc="line['gross_sales']"
                                    t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                <td class="text-right" 
                                    t-esc="line['discount']"
                                    t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                <td class="text-right" 
                                    t-esc="line['net_sales']"
                                    t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                <td class="text-right" 
                                    t-esc="line['cost_value']"
                                    t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                <td class="text-right" 
                                    t-esc="line['gross_profit']"
                                    t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                <td class="text-right" 
                                    t-esc="line['margin_percent']"
                                    t-options="{'widget': 'float', 'precision': 2}"/>%
                            </tr>
                        </tbody>
                        <tfoot class="thead-dark">
                            <tr>
                                <td t-att-colspan="data['group_by'] == 'all' and 5 or 1">
                                    <strong>TOTAL</strong>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['quantity']"/>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['gross_sales']"
                                            t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['discount']"
                                            t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['net_sales']"
                                            t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['cost_value']"
                                            t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['gross_profit']"
                                            t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/>
                                </td>
                                <td class="text-right">
                                    <strong t-esc="data['totals']['margin_percent']"
                                            t-options="{'widget': 'float', 'precision': 2}"/>%
                                </td>
                            </tr>
                        </tfoot>
                    </table>
                    
                    <div class="oe_structure"/>
                </div>
            </t>
        </t>
    </template>
    
    <!-- Report Action -->
    <record id="action_report_sales_profit" model="ir.actions.report">
        <field name="name">Sales and Profit Report</field>
        <field name="model">sales.profit.report.wizard</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">smart_distribution_sales.report_sales_profit</field>
        <field name="report_file">smart_distribution_sales.report_sales_profit</field>
        <field name="print_report_name">'Sales_Profit_Report_%s' % object.date_from</field>
        <field name="binding_type">report</field>
    </record>

</odoo>
```

### 6.2 Sales Profit Report Wizard (Python)

```python
# -*- coding: utf-8 -*-
"""
Sales and Profit Report Wizard
Generates dynamic sales and profit reports with multi-dimensional filtering
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError
from datetime import datetime, timedelta


class SalesProfitReportWizard(models.TransientModel):
    """
    Wizard for generating Sales and Profit Reports
    """
    _name = 'sales.profit.report.wizard'
    _description = 'Sales and Profit Report Wizard'
    
    # ============================================
    # FILTER FIELDS
    # ============================================
    
    date_from = fields.Date(
        string='Start Date',
        required=True,
        default=lambda self: fields.Date.today().replace(day=1)
    )
    
    date_to = fields.Date(
        string='End Date',
        required=True,
        default=lambda self: fields.Date.today()
    )
    
    group_by = fields.Selection([
        ('product', 'Product'),
        ('category', 'Category'),
        ('brand', 'Brand'),
        ('salesperson', 'Salesperson'),
        ('area', 'Area'),
        ('customer', 'Customer'),
        ('all', 'All Dimensions')
    ], string='Group By', default='product', required=True)
    
    # Optional filters
    category_id = fields.Many2one('product.category', string='Category')
    brand_id = fields.Many2one('product.brand', string='Brand')
    product_id = fields.Many2one('product.product', string='Product')
    salesperson_id = fields.Many2one('res.users', string='Salesperson')
    area_id = fields.Many2one('smart.distribution.area', string='Area')
    customer_id = fields.Many2one('res.partner', string='Customer', domain=[('customer_rank', '>', 0)])
    
    # ============================================
    # REPORT GENERATION
    # ============================================
    
    def action_generate_report(self):
        """Generate the sales and profit report"""
        self.ensure_one()
        
        # Validate dates
        if self.date_from > self.date_to:
            raise UserError(_('Start date must be before end date.'))
        
        # Build report data
        report_data = self._prepare_report_data()
        
        # Generate report action
        return self.env.ref('smart_distribution_sales.action_report_sales_profit').report_action(
            self, data={'data': report_data}
        )
    
    def _prepare_report_data(self):
        """Prepare data for the report"""
        # Get invoice lines
        domain = [
            ('move_id.move_type', '=', 'out_invoice'),
            ('move_id.state', '=', 'posted'),
            ('move_id.invoice_date', '>=', self.date_from),
            ('move_id.invoice_date', '<=', self.date_to)
        ]
        
        # Apply filters
        if self.category_id:
            domain.append(('product_id.categ_id', '=', self.category_id.id))
        if self.brand_id:
            domain.append(('product_id.product_tmpl_id.brand_id', '=', self.brand_id.id))
        if self.product_id:
            domain.append(('product_id', '=', self.product_id.id))
        if self.salesperson_id:
            domain.append(('move_id.invoice_user_id', '=', self.salesperson_id.id))
        if self.area_id:
            domain.append(('move_id.partner_id.area_id', '=', self.area_id.id))
        if self.customer_id:
            domain.append(('move_id.partner_id', '=', self.customer_id.id))
        
        invoice_lines = self.env['account.move.line'].search(domain)
        
        # Group data
        grouped_data = {}
        
        for line in invoice_lines:
            # Determine group key
            key = self._get_group_key(line)
            
            if key not in grouped_data:
                grouped_data[key] = {
                    'key': key,
                    'product_name': line.product_id.name,
                    'sku_code': line.product_id.product_tmpl_id.sku_code,
                    'category_name': line.product_id.categ_id.name,
                    'brand_name': line.product_id.product_tmpl_id.brand_id.name,
                    'salesperson_name': line.move_id.invoice_user_id.name,
                    'area_name': line.move_id.partner_id.area_id.name,
                    'customer_name': line.move_id.partner_id.name,
                    'quantity': 0.0,
                    'gross_sales': 0.0,
                    'discount': 0.0,
                    'net_sales': 0.0,
                    'cost_value': 0.0,
                    'gross_profit': 0.0,
                }
            
            # Aggregate values
            qty = line.quantity
            gross = line.price_unit * qty
            discount = (line.price_unit - line.price_unit * (1 - (line.discount or 0.0) / 100)) * qty
            net = line.price_subtotal
            
            # Get cost from landed cost or product cost
            cost = self._get_product_cost(line.product_id, line.move_id.invoice_date) * qty
            
            grouped_data[key]['quantity'] += qty
            grouped_data[key]['gross_sales'] += gross
            grouped_data[key]['discount'] += discount
            grouped_data[key]['net_sales'] += net
            grouped_data[key]['cost_value'] += cost
        
        # Calculate profit and margin
        lines = []
        totals = {
            'quantity': 0.0,
            'gross_sales': 0.0,
            'discount': 0.0,
            'net_sales': 0.0,
            'cost_value': 0.0,
            'gross_profit': 0.0,
            'margin_percent': 0.0
        }
        
        for data in grouped_data.values():
            data['gross_profit'] = data['net_sales'] - data['cost_value']
            data['margin_percent'] = (
                (data['gross_profit'] / data['net_sales'] * 100) 
                if data['net_sales'] else 0.0
            )
            lines.append(data)
            
            # Accumulate totals
            totals['quantity'] += data['quantity']
            totals['gross_sales'] += data['gross_sales']
            totals['discount'] += data['discount']
            totals['net_sales'] += data['net_sales']
            totals['cost_value'] += data['cost_value']
        
        # Calculate total margin
        totals['gross_profit'] = totals['net_sales'] - totals['cost_value']
        totals['margin_percent'] = (
            (totals['gross_profit'] / totals['net_sales'] * 100) 
            if totals['net_sales'] else 0.0
        )
        
        # Sort lines
        lines.sort(key=lambda x: x['net_sales'], reverse=True)
        
        return {
            'date_from': self.date_from,
            'date_to': self.date_to,
            'group_by': self.group_by,
            'category_id': self.category_id.id if self.category_id else None,
            'category_name': self.category_id.name if self.category_id else None,
            'brand_id': self.brand_id.id if self.brand_id else None,
            'brand_name': self.brand_id.name if self.brand_id else None,
            'product_id': self.product_id.id if self.product_id else None,
            'product_name': self.product_id.name if self.product_id else None,
            'salesperson_id': self.salesperson_id.id if self.salesperson_id else None,
            'salesperson_name': self.salesperson_id.name if self.salesperson_id else None,
            'area_id': self.area_id.id if self.area_id else None,
            'area_name': self.area_id.name if self.area_id else None,
            'customer_id': self.customer_id.id if self.customer_id else None,
            'customer_name': self.customer_id.name if self.customer_id else None,
            'lines': lines,
            'totals': totals
        }
    
    def _get_group_key(self, line):
        """Generate grouping key based on group_by selection"""
        if self.group_by == 'product':
            return line.product_id.id
        elif self.group_by == 'category':
            return line.product_id.categ_id.id
        elif self.group_by == 'brand':
            return line.product_id.product_tmpl_id.brand_id.id or 'No Brand'
        elif self.group_by == 'salesperson':
            return line.move_id.invoice_user_id.id
        elif self.group_by == 'area':
            return line.move_id.partner_id.area_id.id or 'No Area'
        elif self.group_by == 'customer':
            return line.move_id.partner_id.id
        else:  # all
            return (
                line.product_id.categ_id.id,
                line.product_id.product_tmpl_id.brand_id.id,
                line.product_id.id
            )
    
    def _get_product_cost(self, product, date):
        """Get product cost for given date"""
        # Priority 1: Landed cost from purchase history
        # Priority 2: Standard cost from product
        # Priority 3: Average cost from stock valuation
        
        if product.standard_price:
            return product.standard_price
        
        return 0.0


# Wizard View XML
WIZARD_VIEW_XML = '''
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <record id="view_sales_profit_report_wizard" model="ir.ui.view">
        <field name="name">sales.profit.report.wizard.form</field>
        <field name="model">sales.profit.report.wizard</field>
        <field name="arch" type="xml">
            <form string="Sales and Profit Report">
                <group>
                    <group>
                        <field name="date_from"/>
                        <field name="date_to"/>
                        <field name="group_by"/>
                    </group>
                    <group string="Filters (Optional)">
                        <field name="category_id"/>
                        <field name="brand_id"/>
                        <field name="product_id"/>
                        <field name="salesperson_id"/>
                        <field name="area_id"/>
                        <field name="customer_id"/>
                    </group>
                </group>
                <footer>
                    <button name="action_generate_report" 
                            string="Generate Report" 
                            type="object"
                            class="btn-primary"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>
    
    <record id="action_sales_profit_report_wizard" model="ir.actions.act_window">
        <field name="name">Sales and Profit Report</field>
        <field name="res_model">sales.profit.report.wizard</field>
        <field name="view_mode">form</field>
        <field name="target">new</field>
    </record>
    
    <menuitem id="menu_sales_profit_report"
              name="Sales and Profit Report"
              parent="sale.menu_sale_report"
              action="action_sales_profit_report_wizard"
              sequence="10"/>
</odoo>
'''
```

### 6.3 Additional Sales Reports

```python
# -*- coding: utf-8 -*-
"""
Additional Sales Reports Configuration
"""

# Report definitions for the system
SALES_REPORTS = {
    'sales_order_status': {
        'name': 'Sales Order Status Report',
        'model': 'sale.order',
        'filters': ['date_range', 'state', 'salesperson', 'area', 'customer'],
        'columns': ['order_no', 'date', 'customer', 'state', 'amount', 'commitment_date', 'delivery_status']
    },
    'pending_delivery': {
        'name': 'Pending Delivery Report',
        'model': 'sale.order',
        'filters': ['date_range', 'area', 'salesperson'],
        'columns': ['order_no', 'date', 'customer', 'credit_status', 'delivery_state', 'pending_amount']
    },
    'sales_team_performance': {
        'name': 'Sales Team Performance Report',
        'model': 'sale.order',
        'filters': ['date_range', 'salesperson', 'area'],
        'columns': ['salesperson', 'orders_count', 'total_sales', 'target', 'achievement_pct']
    },
    'top_products': {
        'name': 'Top Products Report',
        'model': 'account.move.line',
        'filters': ['date_range', 'category', 'brand', 'limit'],
        'columns': ['rank', 'product', 'category', 'quantity', 'revenue', 'profit']
    },
    'customer_wise_sales': {
        'name': 'Customer-wise Sales History',
        'model': 'account.move',
        'filters': ['date_range', 'customer', 'customer_type', 'area'],
        'columns': ['customer', 'area', 'invoice_count', 'total_sales', 'outstanding']
    }
}


class SalesReportManager(models.Model):
    """Central manager for sales reports"""
    _name = 'sales.report.manager'
    _description = 'Sales Report Manager'
    
    @api.model
    def get_available_reports(self):
        """Return list of available reports"""
        return [
            {'id': key, 'name': value['name']}
            for key, value in SALES_REPORTS.items()
        ]
```

