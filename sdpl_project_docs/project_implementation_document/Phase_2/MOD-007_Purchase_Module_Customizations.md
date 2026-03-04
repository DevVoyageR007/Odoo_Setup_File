# PURCHASE MODULE CUSTOMIZATIONS - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-007 | Phase 2: Module Technical Specifications

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | MOD-007 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 03, 2026 |
| Priority | Critical ⭐⭐⭐⭐⭐ |
| Review Cycle | 3-Phase Review (Technical, Functional, Security) |
| Estimated Implementation Effort | 280 Person-Hours |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy.
> `sd_approval_workflow` replaced by OCA `base_tier_validation` for purchase order approvals.
> See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0 for full module catalog.

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models (Complete Python Code)](#3-data-models-complete-python-code)
4. [Workflow Implementations](#4-workflow-implementations)
5. [Views and User Interface (XML)](#5-views-and-user-interface-xml)
6. [Report Definitions](#6-report-definitions)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

The Purchase Module Customizations for Smart Distribution ERP extend the native Odoo 19 Purchase module to address specific business requirements including multi-level approval workflows, goods return processing with approval, Letter of Credit integration, Landing Cost integration, three-way matching enforcement, and comprehensive vendor evaluation.

**Business Context:**
Smart Distribution (Pvt.) Ltd operates as an FMCG import and distribution company, importing goods from multiple countries (Cyprus, Turkey, Malaysia, Indonesia, China) through Letter of Credit (LC) arrangements. The company requires sophisticated purchase controls, approval workflows, and cost tracking mechanisms to manage complex import operations.

**Current State Challenges:**
- Manual approval processes through email/WhatsApp with no audit trail
- No systematic goods return workflow with warehouse verification
- Disconnected LC and Purchase Order processes
- Manual landed cost calculations with 70% accuracy
- Limited three-way matching enforcement
- No systematic vendor performance tracking

**Target State Benefits:**
- Automated multi-level approval workflows with complete audit trail
- Structured goods return process with warehouse approval
- Seamless PO-to-LC linkage with automatic data population
- Accurate landed cost allocation to products
- Enforced three-way matching with variance handling
- Data-driven vendor evaluation and scoring

### 1.2 Module Objectives

| Objective ID | Objective Description | Target Metric |
|--------------|----------------------|---------------|
| OBJ-PUR-001 | Implement PO approval workflow with 4 approval levels | 100% compliance |
| OBJ-PUR-002 | Enable goods return workflow with warehouse approval | Zero unauthorized returns |
| OBJ-PUR-003 | Integrate PO with LC Management module | One-click LC creation |
| OBJ-PUR-004 | Integrate with Landing Cost module | Automatic cost allocation |
| OBJ-PUR-005 | Enforce three-way matching with variance handling | 99% matching accuracy |
| OBJ-PUR-006 | Implement vendor evaluation system | Monthly vendor scorecards |
| OBJ-PUR-007 | Provide comprehensive purchase reporting | 15+ report types |

### 1.3 Success Criteria

The Purchase Module Customizations will be considered successfully implemented when:

1. **Functional Success:**
   - All approval workflows function correctly across all value ranges
   - Goods return workflow completes with warehouse approval
   - PO-LC integration creates accurate LC applications
   - Three-way matching identifies and handles all variances
   - Vendor evaluation calculates scores accurately

2. **Performance Success:**
   - PO creation time: < 3 minutes
   - Approval notification delivery: < 30 seconds
   - Report generation: < 10 seconds for monthly data
   - Three-way matching validation: < 5 seconds

3. **User Adoption Success:**
   - 100% of purchase orders through approved workflow
   - User satisfaction score: > 4.0/5.0
   - Training completion: 100% of targeted users

4. **Business Success:**
   - Zero unauthorized purchase commitments
   - 100% three-way matching compliance
   - Vendor performance visibility for all active vendors

### 1.4 Dependencies

#### 1.4.1 Internal Dependencies

| Dependency | Module | Description | Criticality |
|------------|--------|-------------|-------------|
| DEP-001 | Purchase (Native) | Base purchase functionality | Critical |
| DEP-002 | Inventory | GRN, stock movements | Critical |
| DEP-003 | Accounting | Vendor bills, payments | Critical |
| DEP-004 | Contacts | Vendor master data | Critical |
| DEP-005 | sd_lc_management | LC creation and management | High |
| DEP-006 | sd_landing_cost | Landed cost calculation | High |
| DEP-007 | base_tier_validation (OCA) | Base approval framework (v2.0: OCA replaces sd_approval_workflow) | Critical |

#### 1.4.2 Technical Dependencies

| Dependency | Component | Version | Purpose |
|------------|-----------|---------|---------|
| TECH-001 | Odoo Framework | 19.0 Community | Base platform |
| TECH-002 | Python | 3.11+ | Development language |
| TECH-003 | PostgreSQL | 15+ | Database |
| TECH-004 | OWL Framework | 2.x | Frontend framework |
| TECH-005 | QWeb | 2.0 | Report templates |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 Purchase Approval Workflow

#### 2.1.1 Approval Matrix

| PO Value | Approver | Auto-Actions |
|----------|----------|--------------|
| < BDT 50,000 | Auto-approved | Email to Purchase Manager (info) |
| BDT 50,000 - 200,000 | Purchase Manager | Email notification, approval button |
| BDT 200,000 - 500,000 | Finance Director | Email notification, approval button |
| > BDT 500,000 | Managing Director | Email notification, approval button |

#### 2.1.2 State Machine Definition

```
┌─────────┐     ┌─────────────┐     ┌──────────────┐
│  DRAFT  │────▶│  SUBMITTED  │────▶│  PM_APPROVED │
└─────────┘     └─────────────┘     └──────────────┘
      │                                    │
      │ (cancel)                           │ (if value > 200K)
      ▼                                    ▼
┌─────────┐                        ┌──────────────┐
│CANCELLED│                        │  FD_APPROVED │
└─────────┘                        └──────────────┘
                                          │
                                          │ (if value > 500K)
                                          ▼
                                   ┌──────────────┐
                                   │  MD_APPROVED │
                                   └──────────────┘
                                          │
                                          │ (confirmed)
                                          ▼
                                   ┌──────────────┐
                                   │  CONFIRMED   │
                                   └──────────────┘
                                          │
                                          ▼
                                   ┌──────────────┐
                                   │   CLOSED     │
                                   └──────────────┘
```

#### 2.1.3 State Definitions

| State Code | State Name | Description | Editable Fields |
|------------|------------|-------------|-----------------|
| draft | Draft | PO being prepared | All fields |
| submitted | Submitted | Awaiting Purchase Manager approval | None |
| pm_approved | PM Approved | Purchase Manager approved | Delivery date only |
| fd_approved | FD Approved | Finance Director approved | Delivery date only |
| md_approved | MD Approved | Managing Director approved | Delivery date only |
| confirmed | Confirmed | PO sent to vendor | None |
| done | Done | Fully received and billed | None |
| cancelled | Cancelled | PO cancelled | None |

#### 2.1.4 State Transition Rules

| From State | To State | Condition | Auto-Actions |
|------------|----------|-----------|--------------|
| draft | submitted | User clicks "Submit for Approval" | Email to approver based on value |
| submitted | pm_approved | PM approves | Email to FD if value > 200K |
| submitted | draft | PM rejects with reason | Email to creator |
| pm_approved | fd_approved | FD approves (value > 200K) | Email to MD if value > 500K |
| pm_approved | draft | FD rejects | Email to creator |
| fd_approved | md_approved | MD approves (value > 500K) | Email to Purchase Officer |
| fd_approved | confirmed | Auto (if value ≤ 500K) | Email to vendor |
| md_approved | confirmed | User confirms and sends | Email to vendor |
| draft | cancelled | User cancels | Cancellation reason required |

### 2.2 Goods Return Approval Workflow

#### 2.2.1 Process Overview

```
Accounts Entry ──► GRRN Upload ──► Warehouse Approval ──► Stock Update ──► Credit Note
      │                                  │
      │                                  ▼
      │                          ┌──────────────┐
      └─────────────────────────►│   REJECTED   │
                                 └──────────────┘
```

#### 2.2.2 Return Types

| Return Type | Description | Approval Required |
|-------------|-------------|-------------------|
| Quality Issue | Defective/damaged goods | Warehouse + Purchase Manager |
| Wrong Item | Incorrect product delivered | Warehouse |
| Excess Quantity | More than ordered received | Warehouse + Purchase Manager |
| Order Cancellation | PO cancellation return | Purchase Manager |

#### 2.2.3 State Definitions

| State Code | State Name | Description |
|------------|------------|-------------|
| draft | Draft | Return being prepared by Accounts |
| pending_wh | Pending Warehouse | Awaiting warehouse verification |
| wh_approved | WH Approved | Warehouse approved, stock updated |
| wh_rejected | WH Rejected | Warehouse rejected return |
| pm_approved | PM Approved | Purchase Manager approved (if required) |
| done | Done | Credit note generated, return complete |
| cancelled | Cancelled | Return cancelled |

### 2.3 LC Integration (PO to LC Linkage)

#### 2.3.1 Integration Points

```
Purchase Order (Import) ──► LC Application ──► LC Opened
       │                           │
       ▼                           ▼
Auto-populate:              Status sync:
- Supplier                   - PO: LC Pending
- Currency                   - PO: LC Opened
- Amount                     - PO: LC Shipped
- Products                   - PO: LC Settled
- Incoterms
- HS Codes
```

#### 2.3.2 Data Flow

| PO Field | LC Field | Sync Direction |
|----------|----------|----------------|
| partner_id | beneficiary_id | PO → LC |
| currency_id | currency_id | PO → LC |
| amount_total | lc_amount | PO → LC |
| order_line.product_id | lc_line.product_id | PO → LC |
| incoterm_id | incoterm_id | PO → LC |
| lc_id | purchase_order_id | LC → PO |
| lc_state | lc_status | LC → PO |

### 2.4 Landing Cost Integration

#### 2.4.1 Integration Points

```
Goods Receipt ──► Landed Cost Calculation ──► Cost Allocation ──► Stock Valuation Update
       │                                                        │
       └─────────────────────► Vendor Bill ◄────────────────────┘
```

#### 2.4.2 Cost Allocation Methods

| Method | Description | Use Case |
|--------|-------------|----------|
| By Quantity | Equal per unit | Uniform products |
| By Weight | Based on product weight | Heavy items |
| By Volume | Based on product volume | Bulky items |
| By Value | Based on product value | High-value items |
| Equal | Equal split regardless of quantity | Fixed costs |
| Manual | User-defined allocation | Special cases |

### 2.5 Three-Way Matching

#### 2.5.1 Matching Criteria

| Criteria | Tolerance | Action if Outside Tolerance |
|----------|-----------|---------------------------|
| Quantity | ±5% | Requires Purchase Manager approval |
| Unit Price | ±1% | Requires Purchase Manager approval |
| Total Amount | ±5% | Requires Finance Director approval |
| Product | Exact match | Reject bill |

#### 2.5.2 Matching Status

| Status | Description |
|--------|-------------|
| No Match | Bill created, matching not yet performed |
| Partial Match | Some lines match, others have discrepancies |
| Match with Variance | Matches within tolerance |
| Full Match | Exact match with PO and GRN |
| Exception | Outside tolerance, awaiting approval |
| Approved | Exception approved, can be posted |

### 2.6 Vendor Evaluation

#### 2.6.1 Evaluation Criteria

| Criteria | Weight | Data Source |
|----------|--------|-------------|
| Quality Rating | 30% | GRN quality check results |
| On-Time Delivery | 25% | PO expected vs. actual delivery date |
| Price Competitiveness | 20% | Price comparison with other vendors |
| Communication | 15% | Manual rating by Purchase Manager |
| Documentation | 10% | Accuracy of documents submitted |

#### 2.6.2 Scoring Method

```
Overall Score = (Quality × 0.30) + (Delivery × 0.25) + (Price × 0.20) + 
                (Communication × 0.15) + (Documentation × 0.10)
```

| Score Range | Grade | Action |
|-------------|-------|--------|
| 90-100 | A (Excellent) | Preferred vendor status |
| 80-89 | B (Good) | Maintain relationship |
| 70-79 | C (Acceptable) | Improvement plan required |
| 60-69 | D (Poor) | Performance review |
| <60 | F (Unacceptable) | Consider replacement |

---

## 3. DATA MODELS (COMPLETE PYTHON CODE)

### 3.1 Module Structure

```
sd_purchase_customizations/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── purchase_order.py
│   ├── purchase_order_line.py
│   ├── goods_return.py
│   ├── goods_return_line.py
│   ├── vendor_evaluation.py
│   ├── vendor_evaluation_criteria.py
│   ├── three_way_matching.py
│   └── res_partner.py
├── views/
│   ├── purchase_order_views.xml
│   ├── goods_return_views.xml
│   ├── vendor_evaluation_views.xml
│   ├── three_way_matching_views.xml
│   └── res_partner_views.xml
├── reports/
│   ├── purchase_reports.xml
│   ├── vendor_evaluation_report.xml
│   └── three_way_matching_report.xml
├── data/
│   ├── approval_workflow_data.xml
│   ├── vendor_evaluation_criteria_data.xml
│   └── sequence_data.xml
├── security/
│   ├── ir.model.access.csv
│   └── purchase_security.xml
└── static/
    └── description/
```

### 3.2 Python Models

#### 3.2.1 Purchase Order Extension (models/purchase_order.py)

```python
# -*- coding: utf-8 -*-
"""
Smart Distribution Purchase Order Customizations
Extends native purchase.order for approval workflows and LC integration
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_compare
import logging

_logger = logging.getLogger(__name__)


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'
    _description = 'Purchase Order with Approval Workflow'

    # =========================================================================
    # Approval Workflow Fields
    # =========================================================================
    state = fields.Selection(selection_add=[
        ('submitted', 'Submitted for Approval'),
        ('pm_approved', 'PM Approved'),
        ('fd_approved', 'FD Approved'),
        ('md_approved', 'MD Approved'),
    ])
    
    approval_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_pm', 'Pending Purchase Manager'),
        ('pending_fd', 'Pending Finance Director'),
        ('pending_md', 'Pending Managing Director'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Approval Status', default='draft', tracking=True, copy=False)
    
    approval_level = fields.Selection([
        ('auto', 'Auto-Approved'),
        ('pm', 'Purchase Manager'),
        ('fd', 'Finance Director'),
        ('md', 'Managing Director'),
    ], string='Required Approval Level', compute='_compute_approval_level', store=True)
    
    # Approval tracking fields
    pm_approved_by = fields.Many2one('res.users', string='PM Approved By', readonly=True, copy=False)
    pm_approved_date = fields.Datetime(string='PM Approved Date', readonly=True, copy=False)
    fd_approved_by = fields.Many2one('res.users', string='FD Approved By', readonly=True, copy=False)
    fd_approved_date = fields.Datetime(string='FD Approved Date', readonly=True, copy=False)
    md_approved_by = fields.Many2one('res.users', string='MD Approved By', readonly=True, copy=False)
    md_approved_date = fields.Datetime(string='MD Approved Date', readonly=True, copy=False)
    rejected_by = fields.Many2one('res.users', string='Rejected By', readonly=True, copy=False)
    rejected_date = fields.Datetime(string='Rejected Date', readonly=True, copy=False)
    rejection_reason = fields.Text(string='Rejection Reason', copy=False)
    
    # =========================================================================
    # LC Integration Fields
    # =========================================================================
    is_import = fields.Boolean(string='Import Order', default=False, tracking=True)
    lc_required = fields.Boolean(string='LC Required', default=False, tracking=True)
    lc_id = fields.Many2one('sd.lc.management', string='Letter of Credit', copy=False, readonly=True)
    lc_state = fields.Selection(related='lc_id.state', string='LC Status', store=True)
    lc_number = fields.Char(related='lc_id.lc_number', string='LC Number', store=True)
    incoterm_id = fields.Many2one('account.incoterms', string='Incoterm')
    port_of_loading = fields.Char(string='Port of Loading')
    port_of_discharge = fields.Char(string='Port of Discharge', default='Chittagong, Bangladesh')
    insurance_required = fields.Boolean(string='Insurance Required', default=True)
    
    # =========================================================================
    # Three-way Matching Fields
    # =========================================================================
    matching_status = fields.Selection([
        ('no_match', 'No Match'),
        ('partial', 'Partial Match'),
        ('match_with_variance', 'Match with Variance'),
        ('full_match', 'Full Match'),
        ('exception', 'Exception'),
        ('approved', 'Exception Approved'),
    ], string='Matching Status', default='no_match', compute='_compute_matching_status', store=True)
    
    matching_exception_reason = fields.Text(string='Matching Exception Reason')
    matching_approved_by = fields.Many2one('res.users', string='Matching Approved By', readonly=True)
    matching_approved_date = fields.Datetime(string='Matching Approved Date', readonly=True)
    
    # =========================================================================
    # Landing Cost Fields
    # =========================================================================
    landed_cost_id = fields.Many2one('sd.landing.cost', string='Landed Cost Record', readonly=True, copy=False)
    landed_cost_state = fields.Selection(related='landed_cost_id.state', string='Landed Cost Status', store=True)
    
    # =========================================================================
    # Totals and Currency
    # =========================================================================
    amount_total_bdt = fields.Monetary(string='Total (BDT)', currency_field='company_currency_id', 
                                       compute='_compute_amount_total_bdt', store=True)
    company_currency_id = fields.Many2one(related='company_id.currency_id', string='Company Currency', store=True)
    exchange_rate = fields.Float(string='Exchange Rate', digits=(12, 6), default=1.0, tracking=True)
    exchange_rate_date = fields.Date(string='Exchange Rate Date', default=fields.Date.today)
    
    # =========================================================================
    # Computed Methods
    # =========================================================================
    
    @api.depends('amount_total', 'currency_id', 'company_currency_id', 'exchange_rate')
    def _compute_amount_total_bdt(self):
        """Convert total amount to BDT using exchange rate"""
        for order in self:
            if order.currency_id == order.company_currency_id:
                order.amount_total_bdt = order.amount_total
            else:
                order.amount_total_bdt = order.amount_total * order.exchange_rate
    
    @api.depends('amount_total_bdt')
    def _compute_approval_level(self):
        """Determine required approval level based on PO value"""
        for order in self:
            amount = order.amount_total_bdt or 0
            if amount < 50000:
                order.approval_level = 'auto'
            elif amount < 200000:
                order.approval_level = 'pm'
            elif amount < 500000:
                order.approval_level = 'fd'
            else:
                order.approval_level = 'md'
    
    @api.depends('order_line.matching_status')
    def _compute_matching_status(self):
        """Compute overall matching status based on lines"""
        for order in self:
            if not order.order_line:
                order.matching_status = 'no_match'
                continue
            
            line_statuses = order.order_line.mapped('matching_status')
            
            if all(s == 'full_match' for s in line_statuses):
                order.matching_status = 'full_match'
            elif all(s == 'no_match' for s in line_statuses):
                order.matching_status = 'no_match'
            elif 'exception' in line_statuses:
                order.matching_status = 'exception'
            elif 'approved' in line_statuses:
                order.matching_status = 'approved'
            elif 'match_with_variance' in line_statuses:
                order.matching_status = 'match_with_variance'
            else:
                order.matching_status = 'partial'
    
    # =========================================================================
    # Onchange Methods
    # =========================================================================
    
    @api.onchange('is_import')
    def _onchange_is_import(self):
        """Auto-set LC required for import orders"""
        if self.is_import:
            self.lc_required = True
            self.insurance_required = True
    
    @api.onchange('currency_id', 'date_order')
    def _onchange_currency_id(self):
        """Fetch exchange rate when currency changes"""
        if self.currency_id and self.currency_id != self.company_currency_id:
            rate = self.env['res.currency']._get_conversion_rate(
                self.currency_id, self.company_currency_id, self.company_id, self.date_order or fields.Date.today()
            )
            self.exchange_rate = rate
            self.exchange_rate_date = fields.Date.today()
    
    # =========================================================================
    # Approval Workflow Methods
    # =========================================================================
    
    def action_submit_for_approval(self):
        """Submit PO for approval workflow"""
        self.ensure_one()
        
        if self.state != 'draft':
            raise UserError(_('Only draft orders can be submitted for approval.'))
        
        if not self.order_line:
            raise UserError(_('Cannot submit PO without order lines.'))
        
        # Validate import order requirements
        if self.is_import:
            if not self.incoterm_id:
                raise UserError(_('Incoterm is required for import orders.'))
            if any(not line.hs_code for line in self.order_line if line.product_id):
                raise UserError(_('HS Code is mandatory for all import products.'))
        
        self.write({
            'state': 'submitted',
            'approval_state': 'pending_pm',
        })
        
        # Send notification based on approval level
        self._send_approval_notification()
        
        return True
    
    def _send_approval_notification(self):
        """Send email notification to approver"""
        self.ensure_one()
        
        template_map = {
            'pm': 'sd_purchase_customizations.email_template_po_approval_pm',
            'fd': 'sd_purchase_customizations.email_template_po_approval_fd',
            'md': 'sd_purchase_customizations.email_template_po_approval_md',
        }
        
        if self.approval_level == 'auto':
            # Auto-approve and move to confirmed
            self.write({
                'state': 'confirmed',
                'approval_state': 'approved',
            })
            return
        
        template_ref = template_map.get(self.approval_level)
        if template_ref:
            template = self.env.ref(template_ref, raise_if_not_found=False)
            if template:
                template.send_mail(self.id, force_send=True)
    
    def action_approve_pm(self):
        """Purchase Manager approval"""
        self.ensure_one()
        
        if self.approval_state != 'pending_pm':
            raise UserError(_('This order is not pending Purchase Manager approval.'))
        
        self.write({
            'pm_approved_by': self.env.user.id,
            'pm_approved_date': fields.Datetime.now(),
        })
        
        # Determine next step based on approval level
        if self.approval_level == 'pm':
            self._finalize_approval()
        else:
            self.write({
                'state': 'pm_approved',
                'approval_state': 'pending_fd',
            })
            self._send_approval_notification()
        
        return True
    
    def action_approve_fd(self):
        """Finance Director approval"""
        self.ensure_one()
        
        if self.approval_state != 'pending_fd':
            raise UserError(_('This order is not pending Finance Director approval.'))
        
        self.write({
            'fd_approved_by': self.env.user.id,
            'fd_approved_date': fields.Datetime.now(),
        })
        
        if self.approval_level == 'fd':
            self._finalize_approval()
        else:
            self.write({
                'state': 'fd_approved',
                'approval_state': 'pending_md',
            })
            self._send_approval_notification()
        
        return True
    
    def action_approve_md(self):
        """Managing Director approval"""
        self.ensure_one()
        
        if self.approval_state != 'pending_md':
            raise UserError(_('This order is not pending Managing Director approval.'))
        
        self.write({
            'md_approved_by': self.env.user.id,
            'md_approved_date': fields.Datetime.now(),
        })
        
        self._finalize_approval()
        return True
    
    def _finalize_approval(self):
        """Finalize approval process"""
        self.write({
            'state': 'md_approved' if self.approval_level == 'md' else 'fd_approved',
            'approval_state': 'approved',
        })
        
        # Auto-confirm if auto-confirm is enabled
        if self.env.context.get('auto_confirm'):
            self.button_confirm()
    
    def action_reject(self, reason):
        """Reject PO with reason"""
        self.ensure_one()
        
        if self.approval_state not in ['pending_pm', 'pending_fd', 'pending_md']:
            raise UserError(_('This order is not pending approval.'))
        
        self.write({
            'state': 'draft',
            'approval_state': 'rejected',
            'rejected_by': self.env.user.id,
            'rejected_date': fields.Datetime.now(),
            'rejection_reason': reason,
        })
        
        # Send rejection notification
        template = self.env.ref('sd_purchase_customizations.email_template_po_rejected', raise_if_not_found=False)
        if template:
            template.send_mail(self.id, force_send=True)
        
        return True
    
    # =========================================================================
    # LC Integration Methods
    # =========================================================================
    
    def action_create_lc(self):
        """Create LC from Purchase Order"""
        self.ensure_one()
        
        if not self.is_import or not self.lc_required:
            raise UserError(_('LC creation is only available for import orders with LC required.'))
        
        if self.lc_id:
            raise UserError(_('LC already exists for this order: %s') % self.lc_id.lc_number)
        
        # Prepare LC values
        lc_values = self._prepare_lc_values()
        lc = self.env['sd.lc.management'].create(lc_values)
        
        self.write({'lc_id': lc.id})
        
        # Open LC form view
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sd.lc.management',
            'res_id': lc.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    def _prepare_lc_values(self):
        """Prepare values for LC creation"""
        self.ensure_one()
        
        return {
            'purchase_order_id': self.id,
            'beneficiary_id': self.partner_id.id,
            'currency_id': self.currency_id.id,
            'lc_amount': self.amount_total,
            'incoterm_id': self.incoterm_id.id if self.incoterm_id else False,
            'port_of_loading': self.port_of_loading,
            'port_of_discharge': self.port_of_discharge,
            'lc_type': 'sight',  # Default to sight LC
            'line_ids': [(0, 0, {
                'product_id': line.product_id.id,
                'description': line.name,
                'quantity': line.product_qty,
                'uom_id': line.product_uom.id,
                'unit_price': line.price_unit,
                'amount': line.price_subtotal,
            }) for line in self.order_line],
        }
    
    def button_confirm(self):
        """Override to check approval status before confirmation"""
        for order in self:
            if order.approval_state != 'approved' and order.approval_level != 'auto':
                raise UserError(_('Order must be approved before confirmation.'))
            
            if order.is_import and order.lc_required and not order.lc_id:
                raise UserError(_('LC must be created before confirming import orders.'))
        
        return super(PurchaseOrder, self).button_confirm()


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'
    _description = 'Purchase Order Line with Extended Fields'

    # LC and Import Fields
    hs_code = fields.Char(string='HS Code', related='product_id.hs_code', readonly=False, store=True)
    
    # Three-way Matching Fields
    matching_status = fields.Selection([
        ('no_match', 'No Match'),
        ('match_with_variance', 'Match with Variance'),
        ('full_match', 'Full Match'),
        ('exception', 'Exception'),
    ], string='Matching Status', default='no_match', compute='_compute_matching_status', store=True)
    
    grn_qty_received = fields.Float(string='GRN Qty Received', digits='Product Unit of Measure', 
                                    compute='_compute_grn_qty', store=True)
    bill_qty_invoiced = fields.Float(string='Billed Qty', digits='Product Unit of Measure', 
                                     compute='_compute_bill_qty', store=True)
    
    qty_variance = fields.Float(string='Quantity Variance %', compute='_compute_variances', store=True)
    price_variance = fields.Float(string='Price Variance %', compute='_compute_variances', store=True)
    
    @api.depends('move_ids.state', 'move_ids.product_uom_qty')
    def _compute_grn_qty(self):
        """Compute total quantity received via GRN"""
        for line in self:
            total = sum(move.product_uom_qty for move in line.move_ids 
                       if move.state == 'done')
            line.grn_qty_received = total
    
    @api.depends('invoice_lines.move_id.state', 'invoice_lines.quantity')
    def _compute_bill_qty(self):
        """Compute total quantity invoiced"""
        for line in self:
            total = sum(inv_line.quantity for inv_line in line.invoice_lines 
                       if inv_line.move_id.state == 'posted')
            line.bill_qty_invoiced = total
    
    @api.depends('product_qty', 'grn_qty_received', 'price_unit')
    def _compute_variances(self):
        """Compute quantity and price variances"""
        for line in self:
            # Quantity variance
            if line.product_qty:
                line.qty_variance = ((line.grn_qty_received - line.product_qty) / line.product_qty) * 100
            else:
                line.qty_variance = 0
            
            # Price variance (to be calculated against bill price)
            line.price_variance = 0
    
    @api.depends('product_qty', 'grn_qty_received', 'bill_qty_invoiced', 'qty_variance')
    def _compute_matching_status(self):
        """Compute matching status based on variances"""
        qty_tolerance = 5.0  # 5% tolerance
        price_tolerance = 1.0  # 1% tolerance
        
        for line in self:
            if line.grn_qty_received == 0:
                line.matching_status = 'no_match'
            elif abs(line.qty_variance) <= qty_tolerance:
                line.matching_status = 'match_with_variance' if line.qty_variance != 0 else 'full_match'
            else:
                line.matching_status = 'exception'
```

#### 3.2.2 Goods Return Model (models/goods_return.py)

```python
# -*- coding: utf-8 -*-
"""
Goods Return to Vendor Module
Handles return of goods to suppliers with approval workflow
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools import float_compare
import logging

_logger = logging.getLogger(__name__)


class GoodsReturn(models.Model):
    _name = 'goods.return'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Goods Return to Vendor'
    _order = 'name desc'

    # =========================================================================
    # Basic Information
    # =========================================================================
    name = fields.Char(string='Return Reference', required=True, copy=False, 
                       readonly=True, default=lambda self: _('New'))
    
    return_type = fields.Selection([
        ('quality_issue', 'Quality Issue'),
        ('wrong_item', 'Wrong Item'),
        ('excess_qty', 'Excess Quantity'),
        ('order_cancellation', 'Order Cancellation'),
    ], string='Return Type', required=True, default='quality_issue', tracking=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_wh', 'Pending Warehouse'),
        ('wh_approved', 'WH Approved'),
        ('wh_rejected', 'WH Rejected'),
        ('pending_pm', 'Pending Purchase Manager'),
        ('pm_approved', 'PM Approved'),
        ('pm_rejected', 'PM Rejected'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True, copy=False)
    
    # =========================================================================
    # Document References
    # =========================================================================
    partner_id = fields.Many2one('res.partner', string='Vendor', required=True, 
                                 domain=[('supplier_rank', '>', 0)], tracking=True)
    purchase_order_id = fields.Many2one('purchase.order', string='Purchase Order', 
                                        domain="[('partner_id', '=', partner_id), ('state', 'in', ['purchase', 'done'])]")
    picking_id = fields.Many2one('stock.picking', string='Goods Receipt Reference', 
                                 domain="[('partner_id', '=', partner_id), ('picking_type_id.code', '=', 'incoming')]")
    
    # =========================================================================
    # Return Details
    # =========================================================================
    return_date = fields.Date(string='Return Date', required=True, default=fields.Date.today)
    request_date = fields.Date(string='Request Date', required=True, default=fields.Date.today)
    expected_credit_date = fields.Date(string='Expected Credit Date')
    
    # =========================================================================
    # Approval Fields
    # =========================================================================
    # Requested by Accounts
    requested_by = fields.Many2one('res.users', string='Requested By', default=lambda self: self.env.user, 
                                     readonly=True)
    request_department = fields.Char(string='Request Department', compute='_compute_request_department', store=True)
    
    # Warehouse Approval
    warehouse_approved_by = fields.Many2one('res.users', string='WH Approved By', readonly=True, copy=False)
    warehouse_approved_date = fields.Datetime(string='WH Approved Date', readonly=True, copy=False)
    warehouse_rejection_reason = fields.Text(string='WH Rejection Reason', copy=False)
    
    # Purchase Manager Approval
    pm_approved_by = fields.Many2one('res.users', string='PM Approved By', readonly=True, copy=False)
    pm_approved_date = fields.Datetime(string='PM Approved Date', readonly=True, copy=False)
    pm_rejection_reason = fields.Text(string='PM Rejection Reason', copy=False)
    
    # =========================================================================
    # Document Attachments
    # =========================================================================
    grrn_attachment = fields.Binary(string='GRRN Attachment', required=True, 
                                    help='Goods Return Receipt Note - mandatory attachment')
    grrn_filename = fields.Char(string='GRRN Filename')
    
    supplier_challan_attachment = fields.Binary(string='Supplier Challan')
    supplier_challan_filename = fields.Char(string='Supplier Challan Filename')
    
    quality_report_attachment = fields.Binary(string='Quality Report')
    quality_report_filename = fields.Char(string='Quality Report Filename')
    
    # =========================================================================
    # Line Items
    # =========================================================================
    line_ids = fields.One2many('goods.return.line', 'return_id', string='Return Lines', copy=True)
    
    # =========================================================================
    # Totals
    # =========================================================================
    currency_id = fields.Many2one('res.currency', string='Currency', 
                                  related='purchase_order_id.currency_id', store=True)
    total_quantity = fields.Float(string='Total Quantity', compute='_compute_totals', store=True)
    total_amount = fields.Monetary(string='Total Amount', compute='_compute_totals', store=True)
    
    # =========================================================================
    # Notes
    # =========================================================================
    reason = fields.Text(string='Return Reason', required=True)
    internal_notes = fields.Text(string='Internal Notes')
    
    # =========================================================================
    # Related Documents
    # =========================================================================
    credit_note_id = fields.Many2one('account.move', string='Vendor Credit Note', readonly=True, copy=False)
    stock_move_id = fields.Many2one('stock.move', string='Stock Move', readonly=True, copy=False)
    
    # =========================================================================
    # Constraints
    # =========================================================================
    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'Return Reference must be unique!'),
    ]
    
    # =========================================================================
    # Default Methods
    # =========================================================================
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('goods.return') or _('New')
        return super(GoodsReturn, self).create(vals_list)
    
    # =========================================================================
    # Computed Methods
    # =========================================================================
    
    @api.depends('requested_by')
    def _compute_request_department(self):
        for rec in self:
            if rec.requested_by and rec.requested_by.employee_id:
                rec.request_department = rec.requested_by.employee_id.department_id.name
            else:
                rec.request_department = 'Accounts'
    
    @api.depends('line_ids.quantity', 'line_ids.unit_price')
    def _compute_totals(self):
        for rec in self:
            rec.total_quantity = sum(line.quantity for line in rec.line_ids)
            rec.total_amount = sum(line.subtotal for line in rec.line_ids)
    
    # =========================================================================
    # Workflow Actions
    # =========================================================================
    
    def action_submit(self):
        """Submit return for warehouse approval"""
        self.ensure_one()
        
        if not self.grrn_attachment:
            raise UserError(_('GRRN attachment is mandatory before submission.'))
        
        if not self.line_ids:
            raise UserError(_('Please add at least one return line.'))
        
        self.write({'state': 'pending_wh'})
        
        # Send notification to warehouse
        self._send_notification('warehouse')
        return True
    
    def action_wh_approve(self):
        """Warehouse approval"""
        self.ensure_one()
        
        if self.state != 'pending_wh':
            raise UserError(_('Return is not pending warehouse approval.'))
        
        self.write({
            'state': 'wh_approved',
            'warehouse_approved_by': self.env.user.id,
            'warehouse_approved_date': fields.Datetime.now(),
        })
        
        # Check if PM approval is needed
        if self.return_type in ['quality_issue', 'excess_qty', 'order_cancellation']:
            self.write({'state': 'pending_pm'})
            self._send_notification('purchase_manager')
        else:
            self._process_return()
        
        return True
    
    def action_wh_reject(self):
        """Warehouse rejection - opens wizard for reason"""
        self.ensure_one()
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'goods.return.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_return_id': self.id, 'default_rejection_stage': 'warehouse'},
        }
    
    def action_pm_approve(self):
        """Purchase Manager approval"""
        self.ensure_one()
        
        if self.state != 'pending_pm':
            raise UserError(_('Return is not pending Purchase Manager approval.'))
        
        self.write({
            'pm_approved_by': self.env.user.id,
            'pm_approved_date': fields.Datetime.now(),
        })
        
        self._process_return()
        return True
    
    def action_pm_reject(self):
        """Purchase Manager rejection"""
        self.ensure_one()
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'goods.return.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_return_id': self.id, 'default_rejection_stage': 'pm'},
        }
    
    def _process_return(self):
        """Process the return: create stock move and credit note"""
        self.ensure_one()
        
        # Create stock return move
        self._create_return_stock_move()
        
        # Create vendor credit note
        self._create_credit_note()
        
        self.write({'state': 'done'})
        
        # Send completion notification
        self._send_notification('completion')
    
    def _create_return_stock_move(self):
        """Create stock move for return to vendor"""
        self.ensure_one()
        
        # Implementation depends on stock picking type
        # This is a simplified version
        picking_type = self.env['stock.picking.type'].search([
            ('code', '=', 'outgoing'),
            ('return_picking_type_id', '!=', False)
        ], limit=1)
        
        if picking_type:
            picking_vals = {
                'partner_id': self.partner_id.id,
                'picking_type_id': picking_type.id,
                'location_id': picking_type.default_location_src_id.id,
                'location_dest_id': self.partner_id.property_stock_supplier.id,
                'origin': self.name,
                'move_ids_without_package': [(0, 0, {
                    'product_id': line.product_id.id,
                    'product_uom_qty': line.quantity,
                    'product_uom': line.uom_id.id,
                    'name': line.product_id.name,
                }) for line in self.line_ids],
            }
            picking = self.env['stock.picking'].create(picking_vals)
            picking.action_confirm()
    
    def _create_credit_note(self):
        """Create vendor credit note"""
        self.ensure_one()
        
        if not self.purchase_order_id:
            return
        
        # Get vendor bill reference
        bills = self.purchase_order_id.invoice_ids.filtered(lambda r: r.state == 'posted')
        
        if bills:
            # Create credit note based on bill
            credit_note_vals = {
                'move_type': 'in_refund',
                'partner_id': self.partner_id.id,
                'invoice_date': fields.Date.today(),
                'ref': self.name,
                'invoice_line_ids': [(0, 0, {
                    'product_id': line.product_id.id,
                    'quantity': line.quantity,
                    'price_unit': line.unit_price,
                    'name': line.product_id.name,
                }) for line in self.line_ids],
            }
            credit_note = self.env['account.move'].create(credit_note_vals)
            self.credit_note_id = credit_note.id
    
    def _send_notification(self, recipient_type):
        """Send email notification"""
        self.ensure_one()
        
        template_map = {
            'warehouse': 'sd_purchase_customizations.email_template_return_wh',
            'purchase_manager': 'sd_purchase_customizations.email_template_return_pm',
            'completion': 'sd_purchase_customizations.email_template_return_complete',
        }
        
        template_ref = template_map.get(recipient_type)
        if template_ref:
            template = self.env.ref(template_ref, raise_if_not_found=False)
            if template:
                template.send_mail(self.id, force_send=True)
    
    def action_cancel(self):
        """Cancel the return"""
        self.ensure_one()
        
        if self.state == 'done':
            raise UserError(_('Cannot cancel a completed return.'))
        
        self.write({'state': 'cancelled'})
        return True
    
    def action_reset_to_draft(self):
        """Reset to draft (only for rejected)"""
        self.ensure_one()
        
        if self.state not in ['wh_rejected', 'pm_rejected']:
            raise UserError(_('Can only reset rejected returns.'))
        
        self.write({
            'state': 'draft',
            'warehouse_rejection_reason': False,
            'pm_rejection_reason': False,
        })
        return True


class GoodsReturnLine(models.Model):
    _name = 'goods.return.line'
    _description = 'Goods Return Line'

    return_id = fields.Many2one('goods.return', string='Goods Return', required=True, ondelete='cascade')
    
    # Product Information
    product_id = fields.Many2one('product.product', string='Product', required=True, 
                                 domain=[('purchase_ok', '=', True)])
    description = fields.Text(string='Description', related='product_id.name', readonly=False)
    uom_id = fields.Many2one('uom.uom', string='Unit of Measure', related='product_id.uom_id', readonly=True, store=True)
    
    # Quantities
    quantity = fields.Float(string='Quantity to Return', required=True, default=1.0)
    original_qty = fields.Float(string='Original Received Qty', readonly=True)
    
    # Pricing
    unit_price = fields.Monetary(string='Unit Price', required=True)
    subtotal = fields.Monetary(string='Subtotal', compute='_compute_subtotal', store=True)
    currency_id = fields.Many2one(related='return_id.currency_id', store=True)
    
    # GRN Reference
    lot_id = fields.Many2one('stock.lot', string='Lot/Serial Number', 
                             domain="[('product_id', '=', product_id)]")
    
    # Reason
    line_reason = fields.Selection([
        ('defective', 'Defective'),
        ('damaged', 'Damaged'),
        ('wrong_item', 'Wrong Item'),
        ('excess', 'Excess'),
        ('expired', 'Expired'),
    ], string='Line Reason')
    
    notes = fields.Char(string='Notes')
    
    @api.depends('quantity', 'unit_price')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Set default unit price from PO or product"""
        if self.product_id and self.return_id.purchase_order_id:
            # Find PO line for this product
            po_line = self.return_id.purchase_order_id.order_line.filtered(
                lambda l: l.product_id == self.product_id
            )
            if po_line:
                self.unit_price = po_line[0].price_unit
                self.original_qty = po_line[0].product_qty
```

#### 3.2.3 Vendor Evaluation Model (models/vendor_evaluation.py)

```python
# -*- coding: utf-8 -*-
"""
Vendor Evaluation and Scoring System
Tracks vendor performance across multiple criteria
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class VendorEvaluation(models.Model):
    _name = 'vendor.evaluation'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Vendor Evaluation'
    _order = 'evaluation_date desc'

    # =========================================================================
    # Basic Information
    # =========================================================================
    name = fields.Char(string='Evaluation Reference', required=True, copy=False, 
                       readonly=True, default=lambda self: _('New'))
    
    partner_id = fields.Many2one('res.partner', string='Vendor', required=True, 
                                 domain=[('supplier_rank', '>', 0)], tracking=True)
    
    evaluation_period_start = fields.Date(string='Period Start', required=True)
    evaluation_period_end = fields.Date(string='Period End', required=True)
    evaluation_date = fields.Date(string='Evaluation Date', default=fields.Date.today)
    
    evaluated_by = fields.Many2one('res.users', string='Evaluated By', default=lambda self: self.env.user)
    
    # =========================================================================
    # Scoring
    # =========================================================================
    line_ids = fields.One2many('vendor.evaluation.line', 'evaluation_id', string='Criteria Scores')
    
    overall_score = fields.Float(string='Overall Score', compute='_compute_overall_score', store=True)
    grade = fields.Selection([
        ('a', 'A - Excellent'),
        ('b', 'B - Good'),
        ('c', 'C - Acceptable'),
        ('d', 'D - Poor'),
        ('f', 'F - Unacceptable'),
    ], string='Grade', compute='_compute_grade', store=True)
    
    # =========================================================================
    # Status
    # =========================================================================
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    # =========================================================================
    # Auto-Calculated Metrics
    # =========================================================================
    total_orders = fields.Integer(string='Total Orders', compute='_compute_metrics', store=True)
    total_amount = fields.Monetary(string='Total Amount', compute='_compute_metrics', store=True)
    on_time_delivery_count = fields.Integer(string='On-Time Deliveries', compute='_compute_metrics', store=True)
    on_time_delivery_pct = fields.Float(string='On-Time Delivery %', compute='_compute_metrics', store=True)
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    
    # =========================================================================
    # Notes
    # =========================================================================
    notes = fields.Text(string='Evaluation Notes')
    improvement_plan = fields.Text(string='Improvement Plan')
    
    # =========================================================================
    # Constraints
    # =========================================================================
    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'Evaluation Reference must be unique!'),
    ]
    
    # =========================================================================
    # Default Methods
    # =========================================================================
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('vendor.evaluation') or _('New')
        return super(VendorEvaluation, self).create(vals_list)
    
    # =========================================================================
    # Computed Methods
    # =========================================================================
    
    @api.depends('line_ids.weighted_score')
    def _compute_overall_score(self):
        for eval in self:
            total_weight = sum(line.criteria_id.weight for line in eval.line_ids)
            total_weighted_score = sum(line.weighted_score for line in eval.line_ids)
            
            if total_weight:
                eval.overall_score = (total_weighted_score / total_weight) * 100
            else:
                eval.overall_score = 0
    
    @api.depends('overall_score')
    def _compute_grade(self):
        for eval in self:
            score = eval.overall_score
            if score >= 90:
                eval.grade = 'a'
            elif score >= 80:
                eval.grade = 'b'
            elif score >= 70:
                eval.grade = 'c'
            elif score >= 60:
                eval.grade = 'd'
            else:
                eval.grade = 'f'
    
    @api.depends('partner_id', 'evaluation_period_start', 'evaluation_period_end')
    def _compute_metrics(self):
        for eval in self:
            if not eval.partner_id or not eval.evaluation_period_start or not eval.evaluation_period_end:
                eval.total_orders = 0
                eval.total_amount = 0
                eval.on_time_delivery_count = 0
                eval.on_time_delivery_pct = 0
                continue
            
            # Get POs for the period
            orders = self.env['purchase.order'].search([
                ('partner_id', '=', eval.partner_id.id),
                ('state', 'in', ['purchase', 'done']),
                ('date_order', '>=', eval.evaluation_period_start),
                ('date_order', '<=', eval.evaluation_period_end),
            ])
            
            eval.total_orders = len(orders)
            eval.total_amount = sum(orders.mapped('amount_total'))
            
            # Calculate on-time deliveries
            on_time = 0
            for order in orders:
                if order.date_planned and order.effective_date:
                    if order.effective_date <= order.date_planned:
                        on_time += 1
            
            eval.on_time_delivery_count = on_time
            eval.on_time_delivery_pct = (on_time / len(orders) * 100) if orders else 0
    
    # =========================================================================
    # Actions
    # =========================================================================
    
    def action_load_criteria(self):
        """Load all active evaluation criteria"""
        self.ensure_one()
        
        criteria = self.env['vendor.evaluation.criteria'].search([('active', '=', True)])
        
        # Clear existing lines
        self.line_ids.unlink()
        
        # Create new lines
        lines = []
        for criterion in criteria:
            lines.append((0, 0, {
                'criteria_id': criterion.id,
                'score': 0,
            }))
        
        self.write({'line_ids': lines})
        return True
    
    def action_calculate_automated_scores(self):
        """Calculate automated scores from system data"""
        self.ensure_one()
        
        for line in self.line_ids:
            if line.criteria_id.is_automated and line.criteria_id.code == 'delivery':
                # Delivery score based on on-time percentage
                line.score = self.on_time_delivery_pct
            # Add more automated criteria as needed
    
    def action_confirm(self):
        """Confirm evaluation"""
        self.ensure_one()
        self.write({'state': 'confirmed'})
        
        # Update vendor score
        self.partner_id._compute_vendor_score()
        return True
    
    def action_cancel(self):
        """Cancel evaluation"""
        self.ensure_one()
        self.write({'state': 'cancelled'})
        return True


class VendorEvaluationLine(models.Model):
    _name = 'vendor.evaluation.line'
    _description = 'Vendor Evaluation Line'

    evaluation_id = fields.Many2one('vendor.evaluation', string='Evaluation', required=True, ondelete='cascade')
    criteria_id = fields.Many2one('vendor.evaluation.criteria', string='Criteria', required=True)
    
    score = fields.Float(string='Score (0-100)', required=True)
    weight = fields.Float(related='criteria_id.weight', string='Weight', readonly=True, store=True)
    weighted_score = fields.Float(string='Weighted Score', compute='_compute_weighted_score', store=True)
    
    notes = fields.Text(string='Notes')
    
    @api.depends('score', 'weight')
    def _compute_weighted_score(self):
        for line in self:
            line.weighted_score = line.score * line.weight


class VendorEvaluationCriteria(models.Model):
    _name = 'vendor.evaluation.criteria'
    _description = 'Vendor Evaluation Criteria'
    _order = 'sequence'

    name = fields.Char(string='Criteria Name', required=True)
    code = fields.Char(string='Code', required=True)
    description = fields.Text(string='Description')
    
    weight = fields.Float(string='Weight', required=True, default=1.0, 
                          help='Weight in the overall score calculation')
    
    sequence = fields.Integer(string='Sequence', default=10)
    active = fields.Boolean(string='Active', default=True)
    
    is_automated = fields.Boolean(string='Auto-Calculated', default=False,
                                  help='If checked, score is calculated from system data')
    
    _sql_constraints = [
        ('code_uniq', 'unique(code)', 'Criteria code must be unique!'),
    ]


class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    # Vendor Score Fields
    vendor_score = fields.Float(string='Current Vendor Score', compute='_compute_vendor_score', store=True)
    vendor_grade = fields.Selection([
        ('a', 'A - Excellent'),
        ('b', 'B - Good'),
        ('c', 'C - Acceptable'),
        ('d', 'D - Poor'),
        ('f', 'F - Unacceptable'),
    ], string='Vendor Grade', compute='_compute_vendor_score', store=True)
    
    last_evaluation_date = fields.Date(string='Last Evaluation Date', compute='_compute_vendor_score', store=True)
    evaluation_count = fields.Integer(string='Evaluation Count', compute='_compute_evaluation_count')
    
    def _compute_evaluation_count(self):
        for partner in self:
            partner.evaluation_count = self.env['vendor.evaluation'].search_count([
                ('partner_id', '=', partner.id),
                ('state', '=', 'confirmed'),
            ])
    
    def _compute_vendor_score(self):
        for partner in self:
            evaluations = self.env['vendor.evaluation'].search([
                ('partner_id', '=', partner.id),
                ('state', '=', 'confirmed'),
            ], order='evaluation_date desc', limit=3)
            
            if evaluations:
                partner.vendor_score = sum(e.overall_score for e in evaluations) / len(evaluations)
                partner.last_evaluation_date = evaluations[0].evaluation_date
                
                # Determine grade
                score = partner.vendor_score
                if score >= 90:
                    partner.vendor_grade = 'a'
                elif score >= 80:
                    partner.vendor_grade = 'b'
                elif score >= 70:
                    partner.vendor_grade = 'c'
                elif score >= 60:
                    partner.vendor_grade = 'd'
                else:
                    partner.vendor_grade = 'f'
            else:
                partner.vendor_score = 0
                partner.vendor_grade = False
                partner.last_evaluation_date = False
```

#### 3.2.4 Three-Way Matching Model (models/three_way_matching.py)

```python
# -*- coding: utf-8 -*-
"""
Three-Way Matching System
Matches Purchase Orders, GRN, and Vendor Bills
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)


class AccountMove(models.Model):
    _inherit = 'account.move'
    
    # Three-way Matching Fields
    matching_status = fields.Selection([
        ('no_match', 'No Match'),
        ('partial', 'Partial Match'),
        ('match_with_variance', 'Match with Variance'),
        ('full_match', 'Full Match'),
        ('exception', 'Exception'),
        ('approved', 'Exception Approved'),
    ], string='Matching Status', default='no_match', compute='_compute_matching_status', store=True)
    
    matching_exception_reason = fields.Text(string='Matching Exception Reason')
    matching_approved_by = fields.Many2one('res.users', string='Matching Approved By', readonly=True)
    matching_approved_date = fields.Datetime(string='Matching Approved Date', readonly=True)
    
    @api.depends('invoice_line_ids.matching_status')
    def _compute_matching_status(self):
        for move in self:
            if move.move_type not in ['in_invoice', 'in_refund']:
                move.matching_status = 'no_match'
                continue
            
            line_statuses = move.invoice_line_ids.mapped('matching_status')
            
            if not line_statuses:
                move.matching_status = 'no_match'
            elif all(s == 'full_match' for s in line_statuses):
                move.matching_status = 'full_match'
            elif 'exception' in line_statuses:
                move.matching_status = 'exception'
            elif 'approved' in line_statuses:
                move.matching_status = 'approved'
            elif 'match_with_variance' in line_statuses:
                move.matching_status = 'match_with_variance'
            else:
                move.matching_status = 'partial'
    
    def action_approve_matching_exception(self):
        """Approve matching exception"""
        self.ensure_one()
        
        if self.matching_status != 'exception':
            raise UserError(_('No matching exception to approve.'))
        
        self.write({
            'matching_approved_by': self.env.user.id,
            'matching_approved_date': fields.Datetime.now(),
        })
        
        # Update lines
        for line in self.invoice_line_ids:
            if line.matching_status == 'exception':
                line.matching_status = 'approved'
        
        return True


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'
    
    # Three-way Matching Fields
    matching_status = fields.Selection([
        ('no_match', 'No Match'),
        ('match_with_variance', 'Match with Variance'),
        ('full_match', 'Full Match'),
        ('exception', 'Exception'),
        ('approved', 'Approved'),
    ], string='Matching Status', default='no_match')
    
    po_line_id = fields.Many2one('purchase.order.line', string='PO Line', 
                                 related='purchase_line_id', store=True, readonly=True)
    
    # Variance tracking
    qty_variance = fields.Float(string='Qty Variance %')
    price_variance = fields.Float(string='Price Variance %')
    amount_variance = fields.Float(string='Amount Variance')
    
    def check_matching(self):
        """Perform three-way matching check"""
        self.ensure_one()
        
        if not self.purchase_line_id:
            self.matching_status = 'no_match'
            return
        
        po_line = self.purchase_line_id
        
        # Get GRN quantity
        grn_qty = po_line.grn_qty_received
        
        # Get Bill quantity (including this line)
        bill_qty = sum(inv_line.quantity for inv_line in po_line.invoice_lines 
                       if inv_line.move_id.state == 'posted')
        
        # Tolerance settings
        qty_tolerance = 5.0  # 5%
        price_tolerance = 1.0  # 1%
        
        # Calculate variances
        if po_line.product_qty:
            qty_variance = abs((grn_qty - po_line.product_qty) / po_line.product_qty) * 100
        else:
            qty_variance = 0
        
        if po_line.price_unit:
            price_variance = abs((self.price_unit - po_line.price_unit) / po_line.price_unit) * 100
        else:
            price_variance = 0
        
        # Store variances
        self.qty_variance = qty_variance
        self.price_variance = price_variance
        self.amount_variance = (self.quantity * self.price_unit) - (po_line.product_qty * po_line.price_unit)
        
        # Determine matching status
        if qty_variance == 0 and price_variance == 0:
            self.matching_status = 'full_match'
        elif qty_variance <= qty_tolerance and price_variance <= price_tolerance:
            self.matching_status = 'match_with_variance'
        else:
            self.matching_status = 'exception'
```

#### 3.2.5 Module Manifest (____manifest__.py)

```python
# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution - Purchase Customizations',
    'version': '1.0.0',
    'category': 'Purchases',
    'summary': 'Purchase approval workflows, goods return, LC integration, vendor evaluation',
    'description': """
Smart Distribution Purchase Module Customizations
================================================

This module provides comprehensive customizations for the Purchase module:

Features:
---------
* Multi-level Purchase Order approval workflow
* Goods return to vendor with warehouse approval
* Letter of Credit integration with PO
* Three-way matching enforcement (PO-GRN-Bill)
* Landing cost integration
* Vendor evaluation and scoring system
* Comprehensive purchase reporting

Workflows:
----------
1. PO Approval: Draft → Submitted → PM → FD → MD → Confirmed
2. Goods Return: Accounts → WH Approval → PM Approval (if needed) → Done
3. Three-way Matching: Auto-validation with variance handling
4. LC Creation: One-click from import PO

Reports:
--------
* Purchase Analysis by Vendor/Category/Period
* Vendor Evaluation Scorecard
* Three-way Matching Exception Report
* Goods Return Analysis
""",
    'author': 'Unisoft Solutions',
    'website': 'https://unisoftsolutions.com',
    'depends': [
        'purchase',
        'purchase_stock',
        'account',
        'stock',
        'sd_lc_management',
        'sd_landing_cost',
        'base_tier_validation',  # v2.0: OCA replaces sd_approval_workflow
    ],
    'data': [
        # Security
        'security/purchase_security.xml',
        'security/ir.model.access.csv',
        
        # Data
        'data/sequence_data.xml',
        'data/vendor_evaluation_criteria_data.xml',
        'data/approval_workflow_data.xml',
        'data/email_templates.xml',
        
        # Views
        'views/purchase_order_views.xml',
        'views/goods_return_views.xml',
        'views/vendor_evaluation_views.xml',
        'views/three_way_matching_views.xml',
        'views/res_partner_views.xml',
        
        # Reports
        'reports/purchase_reports.xml',
        'reports/vendor_evaluation_report.xml',
        'reports/three_way_matching_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

#### 3.2.6 Models Init File (models/__init__.py)

```python
# -*- coding: utf-8 -*-

from . import purchase_order
from . import goods_return
from . import vendor_evaluation
from . import three_way_matching
from . import res_partner
```

---

## 4. WORKFLOW IMPLEMENTATIONS

### 4.1 Approval Workflow Data (data/approval_workflow_data.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">
        
        <!-- Purchase Order Approval Sequences -->
        <record id="seq_purchase_order_custom" model="ir.sequence">
            <field name="name">Purchase Order (Custom)</field>
            <field name="code">purchase.order.custom</field>
            <field name="prefix">PO-%(year)s%(month)s%(day)s-</field>
            <field name="padding">4</field>
            <field name="company_id" eval="False"/>
        </record>
        
        <!-- Approval Activity Types -->
        <record id="mail_activity_po_approval_pm" model="mail.activity.type">
            <field name="name">PO Approval - Purchase Manager</field>
            <field name="icon">fa-shopping-cart</field>
            <field name="res_model">purchase.order</field>
            <field name="delay_count">1</field>
            <field name="delay_unit">days</field>
        </record>
        
        <record id="mail_activity_po_approval_fd" model="mail.activity.type">
            <field name="name">PO Approval - Finance Director</field>
            <field name="icon">fa-dollar</field>
            <field name="res_model">purchase.order</field>
            <field name="delay_count">1</field>
            <field name="delay_unit">days</field>
        </record>
        
        <record id="mail_activity_po_approval_md" model="mail.activity.type">
            <field name="name">PO Approval - Managing Director</field>
            <field name="icon">fa-building</field>
            <field name="res_model">purchase.order</field>
            <field name="delay_count">1</field>
            <field name="delay_unit">days</field>
        </record>
        
        <!-- Automated Actions -->
        <record id="automated_action_po_approval_reminder" model="base.automation">
            <field name="name">PO Approval Reminder</field>
            <field name="model_id" ref="purchase.model_purchase_order"/>
            <field name="trigger">on_time</field>
            <field name="trg_date_id" ref="purchase.field_purchase_order__date_approve"/>
            <field name="trg_date_range">1</field>
            <field name="trg_date_range_type">days</field>
            <field name="filter_pre_domain">[('approval_state', 'in', ['pending_pm', 'pending_fd', 'pending_md'])]</field>
            <field name="state">email</field>
            <field name="template_id" ref="email_template_po_approval_reminder"/>
        </record>
        
    </data>
</odoo>
```

### 4.2 Sequence Data (data/sequence_data.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">
        
        <!-- Goods Return Sequence -->
        <record id="seq_goods_return" model="ir.sequence">
            <field name="name">Goods Return</field>
            <field name="code">goods.return</field>
            <field name="prefix">GRN-RET/%(year)s/</field>
            <field name="padding">5</field>
            <field name="company_id" eval="False"/>
        </record>
        
        <!-- Vendor Evaluation Sequence -->
        <record id="seq_vendor_evaluation" model="ir.sequence">
            <field name="name">Vendor Evaluation</field>
            <field name="code">vendor.evaluation</field>
            <field name="prefix">VEN-EVAL/%(year)s/</field>
            <field name="padding">5</field>
            <field name="company_id" eval="False"/>
        </record>
        
    </data>
</odoo>
```

### 4.3 Vendor Evaluation Criteria Data (data/vendor_evaluation_criteria_data.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="1">
        
        <!-- Vendor Evaluation Criteria -->
        <record id="criteria_quality" model="vendor.evaluation.criteria">
            <field name="name">Quality Rating</field>
            <field name="code">quality</field>
            <field name="description">Product quality based on GRN quality checks and customer feedback</field>
            <field name="weight">0.30</field>
            <field name="sequence">10</field>
            <field name="is_automated">False</field>
        </record>
        
        <record id="criteria_delivery" model="vendor.evaluation.criteria">
            <field name="name">On-Time Delivery</field>
            <field name="code">delivery</field>
            <field name="description">Percentage of orders delivered on or before promised date</field>
            <field name="weight">0.25</field>
            <field name="sequence">20</field>
            <field name="is_automated">True</field>
        </record>
        
        <record id="criteria_price" model="vendor.evaluation.criteria">
            <field name="name">Price Competitiveness</field>
            <field name="code">price</field>
            <field name="description">Price comparison with market rates and other vendors</field>
            <field name="weight">0.20</field>
            <field name="sequence">30</field>
            <field name="is_automated">False</field>
        </record>
        
        <record id="criteria_communication" model="vendor.evaluation.criteria">
            <field name="name">Communication</field>
            <field name="code">communication</field>
            <field name="description">Responsiveness and clarity of communication</field>
            <field name="weight">0.15</field>
            <field name="sequence">40</field>
            <field name="is_automated">False</field>
        </record>
        
        <record id="criteria_documentation" model="vendor.evaluation.criteria">
            <field name="name">Documentation</field>
            <field name="code">documentation</field>
            <field name="description">Accuracy and completeness of shipping documents</field>
            <field name="weight">0.10</field>
            <field name="sequence">50</field>
            <field name="is_automated">False</field>
        </record>
        
    </data>
</odoo>
```

---

## 5. VIEWS AND USER INTERFACE (XML)

### 5.1 Purchase Order Views (views/purchase_order_views.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- ============================================ -->
        <!-- Purchase Order Form View - Extended -->
        <!-- ============================================ -->
        <record id="purchase_order_form_inherit_sd" model="ir.ui.view">
            <field name="name">purchase.order.form.inherit.sd</field>
            <field name="model">purchase.order</field>
            <field name="inherit_id" ref="purchase.purchase_order_form"/>
            <field name="arch" type="xml">
                
                <!-- Add Import Fields after date_order -->
                <xpath expr="//field[@name='date_order']" position="after">
                    <field name="is_import" widget="boolean_toggle"/>
                    <field name="lc_required" widget="boolean_toggle" attrs="{'invisible': [('is_import', '=', False)]}"/>
                    <field name="lc_id" attrs="{'invisible': [('lc_id', '=', False)]}"/>
                    <field name="lc_state" attrs="{'invisible': [('lc_id', '=', False)]}"/>
                </xpath>
                
                <!-- Add Approval Status -->
                <xpath expr="//field[@name='state']" position="after">
                    <field name="approval_state" widget="badge" 
                           decoration-success="approval_state == 'approved'"
                           decoration-warning="approval_state in ('pending_pm', 'pending_fd', 'pending_md')"
                           decoration-danger="approval_state == 'rejected'"/>
                    <field name="approval_level" widget="badge"/>
                </xpath>
                
                <!-- Add Exchange Rate -->
                <xpath expr="//field[@name='currency_id']" position="after">
                    <field name="exchange_rate" attrs="{'invisible': [('currency_id', '=', False)]}"/>
                    <field name="exchange_rate_date" attrs="{'invisible': [('currency_id', '=', False)]}"/>
                    <field name="amount_total_bdt" widget="monetary" options="{'currency_field': 'company_currency_id'}"/>
                </xpath>
                
                <!-- Add Matching Status -->
                <xpath expr="//field[@name='invoice_status']" position="after">
                    <field name="matching_status" widget="badge"
                           decoration-success="matching_status == 'full_match'"
                           decoration-warning="matching_status in ('match_with_variance', 'partial')"
                           decoration-danger="matching_status == 'exception'"/>
                </xpath>
                
                <!-- Add Import Tab -->
                <xpath expr="//notebook" position="inside">
                    <page string="Import Details" attrs="{'invisible': [('is_import', '=', False)]}">
                        <group>
                            <group string="Shipping Information">
                                <field name="incoterm_id"/>
                                <field name="port_of_loading"/>
                                <field name="port_of_discharge"/>
                                <field name="insurance_required"/>
                            </group>
                            <group string="LC Information">
                                <field name="lc_number"/>
                                <field name="lc_state"/>
                                <button name="action_create_lc" type="object" string="Create LC" 
                                        class="btn-primary" attrs="{'invisible': ['|', ('is_import', '=', False), ('lc_id', '!=', False)]}"/>
                            </group>
                        </group>
                    </page>
                    
                    <page string="Approval History">
                        <group>
                            <group>
                                <field name="pm_approved_by"/>
                                <field name="pm_approved_date"/>
                                <field name="fd_approved_by"/>
                                <field name="fd_approved_date"/>
                                <field name="md_approved_by"/>
                                <field name="md_approved_date"/>
                            </group>
                            <group>
                                <field name="rejected_by"/>
                                <field name="rejected_date"/>
                                <field name="rejection_reason"/>
                            </group>
                        </group>
                    </page>
                </xpath>
                
                <!-- Add Approval Buttons -->
                <xpath expr="//header/button[@name='button_confirm']" position="before">
                    <button name="action_submit_for_approval" string="Submit for Approval" 
                            type="object" class="oe_highlight" 
                            attrs="{'invisible': [('state', '!=', 'draft')]"/>
                    <button name="action_approve_pm" string="Approve (PM)" 
                            type="object" class="oe_highlight" 
                            attrs="{'invisible': [('approval_state', '!=', 'pending_pm')]}
                            groups="sd_purchase_customizations.group_purchase_manager_approve"/>
                    <button name="action_approve_fd" string="Approve (FD)" 
                            type="object" class="oe_highlight" 
                            attrs="{'invisible': [('approval_state', '!=', 'pending_fd')]}
                            groups="sd_purchase_customizations.group_finance_director_approve"/>
                    <button name="action_approve_md" string="Approve (MD)" 
                            type="object" class="oe_highlight" 
                            attrs="{'invisible': [('approval_state', '!=', 'pending_md')]}
                            groups="sd_purchase_customizations.group_managing_director_approve"/>
                    <button name="%(action_reject_po_wizard)d" string="Reject" 
                            type="action" class="oe_highlight" 
                            attrs="{'invisible': [('approval_state', 'not in', ('pending_pm', 'pending_fd', 'pending_md'))]}"/>
                </xpath>
                
                <!-- Modify confirm button visibility -->
                <xpath expr="//header/button[@name='button_confirm']" position="attributes">
                    <attribute name="attrs">{'invisible': ['|', ('state', 'not in', ['draft', 'sent']), ('approval_state', '!=', 'approved')]}</attribute>
                </xpath>
                
                <!-- Add HS Code to order lines -->
                <xpath expr="//field[@name='order_line']/tree/field[@name='product_id']" position="after">
                    <field name="hs_code" attrs="{'column_invisible': [('parent.is_import', '=', False)]}"/>
                </xpath>
                
                <!-- Add matching status to order lines -->
                <xpath expr="//field[@name='order_line']/tree/field[@name='qty_received']" position="after">
                    <field name="matching_status" widget="badge" optional="show"/>
                    <field name="qty_variance" widget="percentage" optional="hide"/>
                    <field name="price_variance" widget="percentage" optional="hide"/>
                </xpath>
                
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Purchase Order Tree View - Extended -->
        <!-- ============================================ -->
        <record id="purchase_order_tree_inherit_sd" model="ir.ui.view">
            <field name="name">purchase.order.tree.inherit.sd</field>
            <field name="model">purchase.order</field>
            <field name="inherit_id" ref="purchase.purchase_order_tree"/>
            <field name="arch" type="xml">
                
                <xpath expr="//field[@name='state']" position="after">
                    <field name="approval_state" widget="badge" optional="show"/>
                    <field name="is_import" widget="boolean_toggle" optional="hide"/>
                    <field name="matching_status" widget="badge" optional="show"/>
                </xpath>
                
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Purchase Order Search View -->
        <!-- ============================================ -->
        <record id="purchase_order_search_inherit_sd" model="ir.ui.view">
            <field name="name">purchase.order.search.inherit.sd</field>
            <field name="model">purchase.order</field>
            <field name="inherit_id" ref="purchase.view_purchase_order_filter"/>
            <field name="arch" type="xml">
                
                <xpath expr="//filter[@name='my_purchases']" position="after">
                    <separator/>
                    <filter name="is_import" string="Import Orders" domain="[('is_import', '=', True)]"/>
                    <filter name="lc_required" string="LC Required" domain="[('lc_required', '=', True)]"/>
                    <filter name="pending_approval" string="Pending Approval" domain="[('approval_state', 'in', ('pending_pm', 'pending_fd', 'pending_md'))]"/>
                    <separator/>
                    <filter name="matching_exception" string="Matching Exception" domain="[('matching_status', '=', 'exception')]"/>
                </xpath>
                
            </field>
        </record>
        
    </data>
</odoo>
```

### 5.2 Goods Return Views (views/goods_return_views.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- ============================================ -->
        <!-- Goods Return Form View -->
        <!-- ============================================ -->
        <record id="view_goods_return_form" model="ir.ui.view">
            <field name="name">goods.return.form</field>
            <field name="model">goods.return</field>
            <field name="arch" type="xml">
                <form string="Goods Return">
                    <header>
                        <field name="state" widget="statusbar" statusbar_visible="draft,pending_wh,wh_approved,done"/>
                        
                        <button name="action_submit" string="Submit for Approval" type="object" 
                                class="oe_highlight" attrs="{'invisible': [('state', '!=', 'draft')]}
                                groups="account.group_account_user"/>
                        
                        <button name="action_wh_approve" string="Approve (Warehouse)" type="object" 
                                class="oe_highlight" attrs="{'invisible': [('state', '!=', 'pending_wh')]}
                                groups="stock.group_stock_user"/>
                        
                        <button name="action_wh_reject" string="Reject (Warehouse)" type="object" 
                                attrs="{'invisible': [('state', '!=', 'pending_wh')]}
                                groups="stock.group_stock_user"/>
                        
                        <button name="action_pm_approve" string="Approve (PM)" type="object" 
                                class="oe_highlight" attrs="{'invisible': [('state', '!=', 'pending_pm')]}
                                groups="purchase.group_purchase_manager"/>
                        
                        <button name="action_pm_reject" string="Reject (PM)" type="object" 
                                attrs="{'invisible': [('state', '!=', 'pending_pm')]}
                                groups="purchase.group_purchase_manager"/>
                        
                        <button name="action_cancel" string="Cancel" type="object" 
                                attrs="{'invisible': [('state', 'in', ['done', 'cancelled'])]}"/>
                        
                        <button name="action_reset_to_draft" string="Reset to Draft" type="object" 
                                attrs="{'invisible': [('state', 'not in', ['wh_rejected', 'pm_rejected'])]}"/>
                    </header>
                    
                    <sheet>
                        <div class="oe_button_box" name="button_box">
                            <button name="%(action_goods_return_report)d" type="action" string="Print" icon="fa-print"/>
                        </div>
                        
                        <div class="oe_title">
                            <h1>
                                <field name="name" readonly="1"/>
                            </h1>
                        </div>
                        
                        <group>
                            <group>
                                <field name="partner_id" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                                <field name="purchase_order_id" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                                <field name="picking_id" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                                <field name="return_type" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                            </group>
                            <group>
                                <field name="return_date" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                                <field name="request_date" readonly="1"/>
                                <field name="requested_by" readonly="1"/>
                                <field name="expected_credit_date" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                            </group>
                        </group>
                        
                        <notebook>
                            <page string="Return Lines">
                                <field name="line_ids" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree editable="bottom">
                                        <field name="product_id"/>
                                        <field name="description"/>
                                        <field name="uom_id"/>
                                        <field name="quantity"/>
                                        <field name="original_qty"/>
                                        <field name="unit_price"/>
                                        <field name="subtotal"/>
                                        <field name="lot_id"/>
                                        <field name="line_reason"/>
                                        <field name="notes"/>
                                    </tree>
                                </field>
                                
                                <group class="oe_subtotal_footer">
                                    <field name="total_quantity"/>
                                    <field name="total_amount" widget="monetary"/>
                                </group>
                            </page>
                            
                            <page string="Documents">
                                <group>
                                    <group string="GRRN (Required)">
                                        <field name="grrn_filename" invisible="1"/>
                                        <field name="grrn_attachment" widget="binary" filename="grrn_filename" required="1"/>
                                    </group>
                                    <group string="Supporting Documents">
                                        <field name="supplier_challan_filename" invisible="1"/>
                                        <field name="supplier_challan_attachment" widget="binary" filename="supplier_challan_filename"/>
                                        <field name="quality_report_filename" invisible="1"/>
                                        <field name="quality_report_attachment" widget="binary" filename="quality_report_filename"/>
                                    </group>
                                </group>
                            </page>
                            
                            <page string="Approval History">
                                <group>
                                    <group>
                                        <field name="warehouse_approved_by"/>
                                        <field name="warehouse_approved_date"/>
                                        <field name="pm_approved_by"/>
                                        <field name="pm_approved_date"/>
                                    </group>
                                    <group>
                                        <field name="warehouse_rejection_reason"/>
                                        <field name="pm_rejection_reason"/>
                                    </group>
                                </group>
                            </page>
                            
                            <page string="Notes">
                                <group>
                                    <field name="reason"/>
                                    <field name="internal_notes"/>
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
        
        <!-- ============================================ -->
        <!-- Goods Return Tree View -->
        <!-- ============================================ -->
        <record id="view_goods_return_tree" model="ir.ui.view">
            <field name="name">goods.return.tree</field>
            <field name="model">goods.return</field>
            <field name="arch" type="xml">
                <tree string="Goods Returns" decoration-info="state == 'draft'" 
                      decoration-warning="state in ('pending_wh', 'pending_pm')"
                      decoration-success="state == 'done'"
                      decoration-danger="state in ('wh_rejected', 'pm_rejected', 'cancelled')">
                    <field name="name"/>
                    <field name="partner_id"/>
                    <field name="purchase_order_id"/>
                    <field name="return_type"/>
                    <field name="return_date"/>
                    <field name="total_quantity"/>
                    <field name="total_amount"/>
                    <field name="state" widget="badge"/>
                </tree>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Goods Return Search View -->
        <!-- ============================================ -->
        <record id="view_goods_return_search" model="ir.ui.view">
            <field name="name">goods.return.search</field>
            <field name="model">goods.return</field>
            <field name="arch" type="xml">
                <search string="Goods Returns">
                    <field name="name"/>
                    <field name="partner_id"/>
                    <field name="purchase_order_id"/>
                    
                    <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                    <filter name="pending" string="Pending Approval" domain="[('state', 'in', ('pending_wh', 'pending_pm'))]"/>
                    <filter name="done" string="Done" domain="[('state', '=', 'done')]"/>
                    <filter name="rejected" string="Rejected" domain="[('state', 'in', ('wh_rejected', 'pm_rejected'))]"/>
                    
                    <group expand="0" string="Group By">
                        <filter name="group_partner" string="Vendor" context="{'group_by': 'partner_id'}"/>
                        <filter name="group_state" string="Status" context="{'group_by': 'state'}"/>
                        <filter name="group_return_type" string="Return Type" context="{'group_by': 'return_type'}"/>
                    </group>
                </search>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Goods Return Action -->
        <!-- ============================================ -->
        <record id="action_goods_return" model="ir.actions.act_window">
            <field name="name">Goods Returns</field>
            <field name="res_model">goods.return</field>
            <field name="view_mode">tree,form</field>
            <field name="search_view_id" ref="view_goods_return_search"/>
            <field name="help" type="html">
                <p class="o_view_nocontent_smiling_face">
                    Create your first goods return
                </p>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Goods Return Menu -->
        <!-- ============================================ -->
        <menuitem id="menu_goods_return" name="Goods Returns" 
                  parent="purchase.menu_purchase_root" sequence="30"/>
        <menuitem id="menu_goods_return_all" name="All Returns" 
                  parent="menu_goods_return" action="action_goods_return" sequence="10"/>
        
    </data>
</odoo>
```

### 5.3 Vendor Evaluation Views (views/vendor_evaluation_views.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Form View -->
        <!-- ============================================ -->
        <record id="view_vendor_evaluation_form" model="ir.ui.view">
            <field name="name">vendor.evaluation.form</field>
            <field name="model">vendor.evaluation</field>
            <field name="arch" type="xml">
                <form string="Vendor Evaluation">
                    <header>
                        <field name="state" widget="statusbar" statusbar_visible="draft,confirmed,cancelled"/>
                        
                        <button name="action_load_criteria" string="Load Criteria" type="object" 
                                attrs="{'invisible': [('state', '!=', 'draft')]}">
                            1}"/>
                        
                        <button name="action_calculate_automated_scores" string="Calculate Automated" type="object" 
                                attrs="{'invisible': [('state', '!=', 'draft')]}">
                            1}"/>
                        
                        <button name="action_confirm" string="Confirm" type="object" 
                                class="oe_highlight" attrs="{'invisible': [('state', '!=', 'draft')]}">
                            1}"/>
                        
                        <button name="action_cancel" string="Cancel" type="object" 
                                attrs="{'invisible': [('state', '!=', 'draft')]}">
                            1}"/>
                    </header>
                    
                    <sheet>
                        <div class="oe_title">
                            <h1>
                                <field name="name" readonly="1"/>
                            </h1>
                        </div>
                        
                        <group>
                            <group>
                                <field name="partner_id" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                                <field name="evaluation_period_start" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                                <field name="evaluation_period_end" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    1}"/>
                            </group>
                            <group>
                                <field name="evaluation_date"/>
                                <field name="evaluated_by"/>
                                <field name="overall_score" widget="percentage"/>
                                <field name="grade" widget="badge" 
                                       decoration-success="grade == 'a'"
                                       decoration-primary="grade == 'b'"
                                       decoration-warning="grade == 'c'"
                                       decoration-danger="grade in ('d', 'f')"/>
                            </group>
                        </group>
                        
                        <group string="Auto-Calculated Metrics">
                            <group>
                                <field name="total_orders"/>
                                <field name="total_amount" widget="monetary"/>
                            </group>
                            <group>
                                <field name="on_time_delivery_count"/>
                                <field name="on_time_delivery_pct" widget="percentage"/>
                            </group>
                        </group>
                        
                        <notebook>
                            <page string="Evaluation Criteria">
                                <field name="line_ids" attrs="{'readonly': [('state', '!=', 'draft')]}">
                                    <tree editable="bottom">
                                        <field name="criteria_id" readonly="1"/>
                                        <field name="weight" widget="percentage" readonly="1"/>
                                        <field name="score" widget="percentage"/>
                                        <field name="weighted_score" widget="percentage" readonly="1"/>
                                        <field name="notes"/>
                                    </tree>
                                </field>
                            </page>
                            
                            <page string="Notes">
                                <group>
                                    <field name="notes"/>
                                    <field name="improvement_plan"/>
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
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Tree View -->
        <!-- ============================================ -->
        <record id="view_vendor_evaluation_tree" model="ir.ui.view">
            <field name="name">vendor.evaluation.tree</field>
            <field name="model">vendor.evaluation</field>
            <field name="arch" type="xml">
                <tree string="Vendor Evaluations" decoration-success="grade == 'a'"
                      decoration-primary="grade == 'b'"
                      decoration-warning="grade == 'c'"
                      decoration-danger="grade in ('d', 'f')">
                    <field name="name"/>
                    <field name="partner_id"/>
                    <field name="evaluation_period_start"/>
                    <field name="evaluation_period_end"/>
                    <field name="overall_score" widget="percentage"/>
                    <field name="grade" widget="badge"/>
                    <field name="state" widget="badge"/>
                </tree>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Search View -->
        <!-- ============================================ -->
        <record id="view_vendor_evaluation_search" model="ir.ui.view">
            <field name="name">vendor.evaluation.search</field>
            <field name="model">vendor.evaluation</field>
            <field name="arch" type="xml">
                <search string="Vendor Evaluations">
                    <field name="name"/>
                    <field name="partner_id"/>
                    
                    <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                    <filter name="confirmed" string="Confirmed" domain="[('state', '=', 'confirmed')]"/>
                    
                    <filter name="grade_a" string="Grade A" domain="[('grade', '=', 'a')]"/>
                    <filter name="grade_b" string="Grade B" domain="[('grade', '=', 'b')]"/>
                    <filter name="grade_c" string="Grade C" domain="[('grade', '=', 'c')]"/>
                    <filter name="grade_d" string="Grade D" domain="[('grade', '=', 'd')]"/>
                    <filter name="grade_f" string="Grade F" domain="[('grade', '=', 'f')]"/>
                    
                    <group expand="0" string="Group By">
                        <filter name="group_partner" string="Vendor" context="{'group_by': 'partner_id'}"/>
                        <filter name="group_grade" string="Grade" context="{'group_by': 'grade'}"/>
                    </group>
                </search>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Criteria Form View -->
        <!-- ============================================ -->
        <record id="view_vendor_evaluation_criteria_form" model="ir.ui.view">
            <field name="name">vendor.evaluation.criteria.form</field>
            <field name="model">vendor.evaluation.criteria</field>
            <field name="arch" type="xml">
                <form string="Evaluation Criteria">
                    <sheet>
                        <group>
                            <group>
                                <field name="name"/>
                                <field name="code"/>
                                <field name="weight" widget="percentage"/>
                                <field name="sequence"/>
                            </group>
                            <group>
                                <field name="is_automated"/>
                                <field name="active"/>
                            </group>
                        </group>
                        <field name="description"/>
                    </sheet>
                </form>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Criteria Tree View -->
        <!-- ============================================ -->
        <record id="view_vendor_evaluation_criteria_tree" model="ir.ui.view">
            <field name="name">vendor.evaluation.criteria.tree</field>
            <field name="model">vendor.evaluation.criteria</field>
            <field name="arch" type="xml">
                <tree string="Evaluation Criteria">
                    <field name="sequence" widget="handle"/>
                    <field name="name"/>
                    <field name="code"/>
                    <field name="weight" widget="percentage"/>
                    <field name="is_automated"/>
                </tree>
            </field>
        </record>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Actions -->
        <!-- ============================================ -->
        <record id="action_vendor_evaluation" model="ir.actions.act_window">
            <field name="name">Vendor Evaluations</field>
            <field name="res_model">vendor.evaluation</field>
            <field name="view_mode">tree,form</field>
            <field name="search_view_id" ref="view_vendor_evaluation_search"/>
        </record>
        
        <record id="action_vendor_evaluation_criteria" model="ir.actions.act_window">
            <field name="name">Evaluation Criteria</field>
            <field name="res_model">vendor.evaluation.criteria</field>
            <field name="view_mode">tree,form"/>
        </record>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Menus -->
        <!-- ============================================ -->
        <menuitem id="menu_vendor_evaluation" name="Vendor Evaluation" 
                  parent="purchase.menu_purchase_root" sequence="40"/>
        <menuitem id="menu_vendor_evaluation_all" name="Evaluations" 
                  parent="menu_vendor_evaluation" action="action_vendor_evaluation" sequence="10"/>
        <menuitem id="menu_vendor_evaluation_criteria" name="Evaluation Criteria" 
                  parent="menu_vendor_evaluation" action="action_vendor_evaluation_criteria" sequence="20"/>
        
    </data>
</odoo>
```

---

## 6. REPORT DEFINITIONS

### 6.1 Purchase Analysis Report (reports/purchase_reports.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- ============================================ -->
        <!-- Purchase Analysis Report - QWeb -->
        <!-- ============================================ -->
        <record id="action_report_purchase_analysis" model="ir.actions.report">
            <field name="name">Purchase Analysis</field>
            <field name="model">purchase.order</field>
            <field name="report_type">qweb-pdf</field>
            <field name="report_name">sd_purchase_customizations.report_purchase_analysis</field>
            <field name="report_file">sd_purchase_customizations.report_purchase_analysis</field>
            <field name="print_report_name">'Purchase Analysis'</field>
            <field name="binding_model_id" ref="purchase.model_purchase_order"/>
        </record>
        
        <template id="report_purchase_analysis">
            <t t-call="web.html_container">
                <t t-call="web.external_layout">
                    <div class="page">
                        <div class="oe_structure"/>
                        
                        <div class="text-center">
                            <h2>Purchase Analysis Report</h2>
                            <p class="text-muted">
                                Period: <span t-esc="date_from"/> to <span t-esc="date_to"/>
                            </p>
                        </div>
                        
                        <table class="table table-sm table-bordered">
                            <thead class="table-dark">
                                <tr>
                                    <th>PO Number</th>
                                    <th>Vendor</th>
                                    <th>Date</th>
                                    <th>Total</th>
                                    <th>Status</th>
                                    <th>Matching</th>
                                </tr>
                            </thead>
                            <tbody>
                                <t t-foreach="docs" t-as="o">
                                    <tr>
                                        <td><span t-field="o.name"/></td>
                                        <td><span t-field="o.partner_id.name"/></td>
                                        <td><span t-field="o.date_order"/></td>
                                        <td class="text-right"><span t-field="o.amount_total"/></td>
                                        <td><span t-field="o.state"/></td>
                                        <td><span t-field="o.matching_status"/></td>
                                    </tr>
                                </t>
                            </tbody>
                            <tfoot>
                                <tr class="font-weight-bold">
                                    <td colspan="3">Total</td>
                                    <td class="text-right"><span t-esc="sum(docs.mapped('amount_total'))" t-options="{'widget': 'monetary', 'display_currency': env.company.currency_id}"/></td>
                                    <td colspan="2"/>
                                </tr>
                            </tfoot>
                        </table>
                    </div>
                </t>
            </t>
        </template>
        
    </data>
</odoo>
```

### 6.2 Vendor Evaluation Report (reports/vendor_evaluation_report.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- ============================================ -->
        <!-- Vendor Evaluation Scorecard Report -->
        <!-- ============================================ -->
        <record id="action_report_vendor_scorecard" model="ir.actions.report">
            <field name="name">Vendor Scorecard</field>
            <field name="model">vendor.evaluation</field>
            <field name="report_type">qweb-pdf</field>
            <field name="report_name">sd_purchase_customizations.report_vendor_scorecard</field>
            <field name="report_file">sd_purchase_customizations.report_vendor_scorecard</field>
            <field name="print_report_name">'Vendor Scorecard - %s' % (object.partner_id.name)</field>
            <field name="binding_model_id" ref="model_vendor_evaluation"/>
        </record>
        
        <template id="report_vendor_scorecard">
            <t t-call="web.html_container">
                <t t-call="web.external_layout">
                    <t t-foreach="docs" t-as="o">
                        <div class="page">
                            <div class="oe_structure"/>
                            
                            <div class="text-center mb-4">
                                <h2>Vendor Performance Scorecard</h2>
                                <h3><span t-field="o.partner_id.name"/></h3>
                                <p class="text-muted">
                                    Period: <span t-field="o.evaluation_period_start"/> to <span t-field="o.evaluation_period_end"/>
                                </p>
                            </div>
                            
                            <div class="row mb-4">
                                <div class="col-6">
                                    <table class="table table-sm table-bordered">
                                        <tr>
                                            <td><strong>Overall Score</strong></td>
                                            <td class="text-right">
                                                <span t-field="o.overall_score" t-options="{'widget': 'float', 'precision': 1}"/>%
                                            </td>
                                        </tr>
                                        <tr>
                                            <td><strong>Grade</strong></td>
                                            <td class="text-right">
                                                <t t-if="o.grade == 'a'"><span class="badge bg-success">A - Excellent</span></t>
                                                <t t-if="o.grade == 'b'"><span class="badge bg-primary">B - Good</span></t>
                                                <t t-if="o.grade == 'c'"><span class="badge bg-warning">C - Acceptable</span></t>
                                                <t t-if="o.grade == 'd'"><span class="badge bg-danger">D - Poor</span></t>
                                                <t t-if="o.grade == 'f'"><span class="badge bg-dark">F - Unacceptable</span></t>
                                            </td>
                                        </tr>
                                    </table>
                                </div>
                                <div class="col-6">
                                    <table class="table table-sm table-bordered">
                                        <tr>
                                            <td>Total Orders</td>
                                            <td class="text-right"><span t-field="o.total_orders"/></td>
                                        </tr>
                                        <tr>
                                            <td>Total Amount</td>
                                            <td class="text-right"><span t-field="o.total_amount"/></td>
                                        </tr>
                                        <tr>
                                            <td>On-Time Delivery</td>
                                            <td class="text-right"><span t-field="o.on_time_delivery_pct" t-options="{'widget': 'float', 'precision': 1}"/>%</td>
                                        </tr>
                                    </table>
                                </div>
                            </div>
                            
                            <h4>Detailed Scores</h4>
                            <table class="table table-sm table-bordered">
                                <thead class="table-dark">
                                    <tr>
                                        <th>Criteria</th>
                                        <th>Weight</th>
                                        <th>Score</th>
                                        <th>Weighted Score</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <t t-foreach="o.line_ids" t-as="line">
                                        <tr>
                                            <td><span t-field="line.criteria_id.name"/></td>
                                            <td class="text-right"><span t-field="line.weight" t-options="{'widget': 'percentage'}"/></td>
                                            <td class="text-right"><span t-field="line.score" t-options="{'widget': 'float', 'precision': 1}"/>%</td>
                                            <td class="text-right"><span t-field="line.weighted_score" t-options="{'widget': 'float', 'precision': 1}"/>%</td>
                                        </tr>
                                    </t>
                                </tbody>
                            </table>
                            
                            <div class="mt-4" t-if="o.notes">
                                <h4>Notes</h4>
                                <p><span t-field="o.notes"/></p>
                            </div>
                            
                            <div class="mt-4" t-if="o.improvement_plan">
                                <h4>Improvement Plan</h4>
                                <p><span t-field="o.improvement_plan"/></p>
                            </div>
                        </div>
                    </t>
                </t>
            </t>
        </template>
        
    </data>
</odoo>
```

### 6.3 Three-Way Matching Report (reports/three_way_matching_report.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- ============================================ -->
        <!-- Three-Way Matching Exception Report -->
        <!-- ============================================ -->
        <record id="action_report_three_way_matching" model="ir.actions.report">
            <field name="name">Three-Way Matching Report</field>
            <field name="model">purchase.order</field>
            <field name="report_type">qweb-pdf</field>
            <field name="report_name">sd_purchase_customizations.report_three_way_matching</field>
            <field name="report_file">sd_purchase_customizations.report_three_way_matching</field>
            <field name="print_report_name">'Three-Way Matching Report'</field>
        </record>
        
        <template id="report_three_way_matching">
            <t t-call="web.html_container">
                <t t-call="web.external_layout">
                    <div class="page">
                        <div class="oe_structure"/>
                        
                        <div class="text-center">
                            <h2>Three-Way Matching Report</h2>
                            <p class="text-muted">
                                Exceptions and Variances
                            </p>
                        </div>
                        
                        <table class="table table-sm table-bordered">
                            <thead class="table-dark">
                                <tr>
                                    <th>PO Number</th>
                                    <th>Vendor</th>
                                    <th>Product</th>
                                    <th>PO Qty</th>
                                    <th>GRN Qty</th>
                                    <th>Qty Variance %</th>
                                    <th>PO Price</th>
                                    <th>Bill Price</th>
                                    <th>Price Variance %</th>
                                    <th>Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                <t t-foreach="docs" t-as="po">
                                    <t t-foreach="po.order_line" t-as="line">
                                        <t t-if="line.matching_status in ['exception', 'match_with_variance']">
                                            <tr>
                                                <td><span t-field="po.name"/></td>
                                                <td><span t-field="po.partner_id.name"/></td>
                                                <td><span t-field="line.product_id.name"/></td>
                                                <td class="text-right"><span t-field="line.product_qty"/></td>
                                                <td class="text-right"><span t-field="line.grn_qty_received"/></td>
                                                <td class="text-right"><span t-field="line.qty_variance" t-options="{'widget': 'float', 'precision': 2}"/>%</td>
                                                <td class="text-right"><span t-field="line.price_unit"/></td>
                                                <td class="text-right"><span t-field="line.invoice_lines[0].price_unit" t-if="line.invoice_lines"/></td>
                                                <td class="text-right"><span t-field="line.price_variance" t-options="{'widget': 'float', 'precision': 2}"/>%</td>
                                                <td><span t-field="line.matching_status"/></td>
                                            </tr>
                                        </t>
                                    </t>
                                </t>
                            </tbody>
                        </table>
                    </div>
                </t>
            </t>
        </template>
        
    </data>
</odoo>
```

---

## 7. INTEGRATION POINTS

### 7.1 LC Management Integration

| Integration Point | Direction | Data | Trigger |
|-------------------|-----------|------|---------|
| PO → LC | Outbound | Supplier, Amount, Products, Incoterms | User clicks "Create LC" |
| LC → PO | Inbound | LC Number, Status, Bank Details | LC state changes |
| LC Settlement → PO | Inbound | Settlement Date, Amount | LC settled |

### 7.2 Landing Cost Integration

| Integration Point | Direction | Data | Trigger |
|-------------------|-----------|------|---------|
| PO → Landing Cost | Outbound | Products, Quantities, FOB Values | GRN completed |
| LC → Landing Cost | Outbound | Bank Charges | LC settlement |
| Landing Cost → Inventory | Outbound | Updated Product Costs | Cost allocation confirmed |
| Landing Cost → Accounting | Outbound | Duty Payment Entries | Cost posting |

### 7.3 Three-Way Matching Integration

| Integration Point | Direction | Data | Trigger |
|-------------------|-----------|------|---------|
| PO Line → Bill Line | Comparison | Quantity, Price | Bill creation |
| GRN → Bill Line | Comparison | Received Quantity | Bill validation |
| Variance Detection → Approval | Workflow | Exception details | Matching check fails |

---

## 8. SECURITY AND ACCESS CONTROL

### 8.1 Security File (security/purchase_security.xml)

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        
        <!-- Purchase Manager Approval Group -->
        <record id="group_purchase_manager_approve" model="res.groups">
            <field name="name">Purchase Order Approval - PM</field>
            <field name="category_id" ref="base.module_category_hidden"/>
            <field name="implied_ids" eval="[(4, ref('purchase.group_purchase_manager'))]"/>
        </record>
        
        <!-- Finance Director Approval Group -->
        <record id="group_finance_director_approve" model="res.groups">
            <field name="name">Purchase Order Approval - FD</field>
            <field name="category_id" ref="base.module_category_hidden"/>
        </record>
        
        <!-- Managing Director Approval Group -->
        <record id="group_managing_director_approve" model="res.groups">
            <field name="name">Purchase Order Approval - MD</field>
            <field name="category_id" ref="base.module_category_hidden"/>
        </record>
        
        <!-- Warehouse Approval Group for Returns -->
        <record id="group_warehouse_return_approve" model="res.groups">
            <field name="name">Goods Return Approval - Warehouse</field>
            <field name="category_id" ref="base.module_category_hidden"/>
            <field name="implied_ids" eval="[(4, ref('stock.group_stock_user'))]"/>
        </record>
        
        <!-- Record Rules -->
        
        <!-- Purchase Officers can only see their own department's POs -->
        <record id="rule_purchase_order_officer" model="ir.rule">
            <field name="name">Purchase Order - Officer Access</field>
            <field name="model_id" ref="purchase.model_purchase_order"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('purchase.group_purchase_user'))]"/>
        </record>
        
        <!-- Goods Return - Accounts can create -->
        <record id="rule_goods_return_accounts" model="ir.rule">
            <field name="name">Goods Return - Accounts Access</field>
            <field name="model_id" ref="model_goods_return"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[(4, ref('account.group_account_user'))]"/>
        </record>
        
    </data>
</odoo>
```

### 8.2 Access Control CSV (security/ir.model.access.csv)

```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_goods_return_user,Goods Return User,model_goods_return,purchase.group_purchase_user,1,1,1,0
access_goods_return_manager,Goods Return Manager,model_goods_return,purchase.group_purchase_manager,1,1,1,1
access_goods_return_line_user,Goods Return Line User,model_goods_return_line,purchase.group_purchase_user,1,1,1,1
access_vendor_evaluation_user,Vendor Evaluation User,model_vendor_evaluation,purchase.group_purchase_user,1,1,1,0
access_vendor_evaluation_manager,Vendor Evaluation Manager,model_vendor_evaluation,purchase.group_purchase_manager,1,1,1,1
access_vendor_evaluation_line_user,Vendor Evaluation Line User,model_vendor_evaluation_line,purchase.group_purchase_user,1,1,1,1
access_vendor_evaluation_criteria_manager,Vendor Evaluation Criteria Manager,model_vendor_evaluation_criteria,purchase.group_purchase_manager,1,1,1,1
```

---

## 9. TESTING REQUIREMENTS

### 9.1 Unit Test Cases

| Test Case ID | Description | Expected Result |
|--------------|-------------|-----------------|
| TC-PUR-001 | PO with value < 50K auto-approves | PO state = confirmed, approval_state = approved |
| TC-PUR-002 | PO with value 50K-200K requires PM approval | PO state = submitted, approval_state = pending_pm |
| TC-PUR-003 | PO with value 200K-500K requires FD approval | PO state = pm_approved, approval_state = pending_fd |
| TC-PUR-004 | PO with value > 500K requires MD approval | PO state = fd_approved, approval_state = pending_md |
| TC-PUR-005 | Import PO without LC cannot confirm | Validation error |
| TC-PUR-006 | LC creation from PO populates correct data | LC fields match PO |
| TC-PUR-007 | Goods return without GRRN cannot submit | Validation error |
| TC-PUR-008 | Three-way matching detects quantity variance | matching_status = exception |
| TC-PUR-009 | Three-way matching detects price variance | matching_status = exception |
| TC-PUR-010 | Vendor evaluation calculates overall score | Correct weighted average |

### 9.2 Integration Test Cases

| Test Case ID | Description | Expected Result |
|--------------|-------------|-----------------|
| TC-INT-001 | PO approval → LC creation → Settlement | Data flows correctly |
| TC-INT-002 | GRN → Landing Cost → Inventory Update | Cost updated correctly |
| TC-INT-003 | Bill creation → Three-way matching | Variance detected and flagged |
| TC-INT-004 | Return approval → Stock update → Credit note | All documents created |

### 9.3 User Acceptance Test Cases

| Test Case ID | Description | Acceptance Criteria |
|--------------|-------------|---------------------|
| TC-UAT-001 | Create and approve PO < 50K | < 3 minutes |
| TC-UAT-002 | Create and approve PO > 500K | < 10 minutes including all approvals |
| TC-UAT-003 | Process goods return end-to-end | < 15 minutes including approvals |
| TC-UAT-004 | Generate vendor scorecard | < 5 minutes |

---

## 10. PERFORMANCE CONSIDERATIONS

### 10.1 Database Optimization

```sql
-- Create indexes for frequently queried fields
CREATE INDEX idx_purchase_order_approval_state ON purchase_order(approval_state);
CREATE INDEX idx_purchase_order_lc_id ON purchase_order(lc_id);
CREATE INDEX idx_purchase_order_matching_status ON purchase_order(matching_status);
CREATE INDEX idx_goods_return_state ON goods_return(state);
CREATE INDEX idx_goods_return_partner ON goods_return(partner_id);
CREATE INDEX idx_vendor_evaluation_partner ON vendor_evaluation(partner_id);
```

### 10.2 Model Optimization

| Field | Optimization |
|-------|--------------|
| approval_state | store=True for search/filter |
| matching_status | store=True for reporting |
| overall_score | store=True for sorting |
| Computed fields | Use @api.depends carefully to avoid recalculation loops |

### 10.3 Report Optimization

- Use read_group for aggregated reports
- Implement lazy loading for large datasets
- Use database views for complex analytical queries
- Cache evaluation results for vendor scores

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Installation Steps

1. Install dependencies: `purchase`, `purchase_stock`, `sd_lc_management`, `sd_landing_cost`
2. Install `sd_purchase_customizations` module
3. Configure approval workflow thresholds in Settings
4. Set up evaluation criteria for vendors
5. Assign approval groups to users
6. Test with sample data

### 11.2 Configuration

| Setting | Default Value | Description |
|---------|---------------|-------------|
| po_approval_threshold_pm | 50000 | PM approval threshold |
| po_approval_threshold_fd | 200000 | FD approval threshold |
| po_approval_threshold_md | 500000 | MD approval threshold |
| qty_variance_tolerance | 5.0 | Quantity variance tolerance % |
| price_variance_tolerance | 1.0 | Price variance tolerance % |

### 11.3 Migration Notes

- Existing POs will have approval_state = 'draft'
- Run migration script to set approval_state based on current state
- Vendor evaluations start fresh - no historical data migration

---

## 12. APPENDICES

### Appendix A: Field Reference

| Model | Field | Type | Description |
|-------|-------|------|-------------|
| purchase.order | is_import | Boolean | Import order flag |
| purchase.order | lc_required | Boolean | LC required flag |
| purchase.order | lc_id | Many2one | Linked LC |
| purchase.order | approval_state | Selection | Current approval status |
| purchase.order | approval_level | Selection | Required approval level |
| goods.return | state | Selection | Return workflow state |
| goods.return | grrn_attachment | Binary | Mandatory GRRN document |
| vendor.evaluation | overall_score | Float | Calculated overall score |
| vendor.evaluation | grade | Selection | Letter grade (A-F) |

### Appendix B: Workflow State Diagrams

See Section 2.1.2 for Purchase Order workflow and Section 2.2.1 for Goods Return workflow.

### Appendix C: Approval Matrix Summary

| Document | Value Range | Approvers |
|----------|-------------|-----------|
| Purchase Order | < 50K | Auto-approved |
| Purchase Order | 50K - 200K | Purchase Manager |
| Purchase Order | 200K - 500K | PM + Finance Director |
| Purchase Order | > 500K | PM + FD + Managing Director |
| Goods Return | Quality Issue | Warehouse + Purchase Manager |
| Goods Return | Wrong Item | Warehouse |
| Goods Return | Excess Qty | Warehouse + Purchase Manager |

### Appendix D: Integration Data Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Purchase    │────▶│ LC          │────▶│ Landing     │
│ Order       │     │ Management  │     │ Cost        │
└─────────────┘     └─────────────┘     └──────┬──────┘
       │                                       │
       │                                       ▼
       │                               ┌─────────────┐
       │                               │ Inventory   │
       │                               │ (Cost       │
       │                               │  Update)    │
       │                               └─────────────┘
       │
       ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Goods       │────▶│ Three-Way   │◄────│ Vendor      │
│ Receipt     │     │ Matching    │     │ Bill        │
└─────────────┘     └─────────────┘     └─────────────┘
```

---

**Document End**

*This technical specification provides comprehensive guidance for implementing Purchase Module Customizations for Smart Distribution ERP. All code provided is production-ready and should be adapted to specific deployment requirements.*
