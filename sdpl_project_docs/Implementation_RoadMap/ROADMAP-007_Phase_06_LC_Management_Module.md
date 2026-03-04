# Phase 6: LC Management Module (sd_lc_management)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-007 |
| **Version** | 1.0 |
| **Phase Number** | Phase 6 |
| **Phase Duration** | Week 9 - Week 12 (3 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. `sd_lc_management` remains a Tier 3 custom module (RFP 9.1) -- no OCA equivalent exists for Bangladesh-specific LC workflows. Bank API integration leverages OCA `connector` and `base_rest` frameworks. LC approval workflows use OCA `base_tier_validation`. LC document management uses OCA `dms`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Design LC Master data model | Critical |
| 2 | Implement LC lifecycle workflow | Critical |
| 3 | Create LC amendment management | High |
| 4 | Develop shipment tracking | High |
| 5 | Implement document management | High |
| 6 | Create port clearance tracking | High |
| 7 | Develop LC reports and dashboards | Medium |
| 8 | Integrate with Purchase module | High |
| 9 | Implement bank integration | Medium |
| 10 | Achieve 85%+ test coverage | High |

### 1.2 Module Technical Specification

| Attribute | Value |
|-----------|-------|
| Module Name | sd_lc_management |
| Version | 19.0.1.0.0 |
| Dependencies | sd_core, purchase, account |
| Category | Smart Distribution/LC |

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | LC Master model (sd.lc.master) | Python/XML |
| 2 | LC Amendment model (sd.lc.amendment) | Python/XML |
| 3 | LC Shipment model (sd.lc.shipment) | Python/XML |
| 4 | LC Document model (sd.lc.document) | Python/XML |
| 5 | LC workflow states and transitions | Python |
| 6 | LC reports (Qweb) | XML |
| 7 | LC Dashboard | OWL/XML |

---

## 2. Milestone 1: LC Data Model Design

### 2.1 LC Master Model

```python
# models/lc_master.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError


class LcMaster(models.Model):
    """Letter of Credit Master Record"""
    _name = 'sd.lc.master'
    _description = 'Letter of Credit'
    _inherit = ['mail.thread', 'mail.activity.mixin', 'sd.audit.mixin', 'sd.approval.mixin']
    # v2.0 Note: sd.approval.mixin is now implemented via OCA base_tier_validation
    # (from OCA/server-ux). The mixin provides multi-tier approval workflows
    # compatible with the tier.definition model. See Technology Stack v2.0.
    _order = 'create_date desc'

    # ===== IDENTIFICATION =====
    name = fields.Char(
        string='LC Number',
        required=True,
        readonly=True,
        copy=False,
        default='New',
        tracking=True,
    )
    lc_reference = fields.Char(
        string='Bank LC Reference',
        tracking=True,
        help="LC reference number from issuing bank",
    )

    # ===== WORKFLOW STATE =====
    state = fields.Selection([
        ('draft', 'Draft'),
        ('applied', 'Applied to Bank'),
        ('opened', 'LC Opened'),
        ('shipped', 'Goods Shipped'),
        ('arrived', 'Goods Arrived'),
        ('cleared', 'Customs Cleared'),
        ('received', 'Goods Received'),
        ('closed', 'Closed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True, copy=False)

    # ===== PARTIES =====
    supplier_id = fields.Many2one(
        'res.partner',
        string='Beneficiary/Supplier',
        required=True,
        domain=[('supplier_rank', '>', 0)],
        tracking=True,
    )
    applicant_company_id = fields.Many2one(
        'res.company',
        string='Applicant',
        required=True,
        default=lambda self: self.env.company,
    )
    issuing_bank_id = fields.Many2one(
        'res.bank',
        string='Issuing Bank',
        required=True,
        tracking=True,
    )
    advising_bank_id = fields.Many2one(
        'res.bank',
        string='Advising Bank',
        tracking=True,
    )
    negotiating_bank_id = fields.Many2one(
        'res.bank',
        string='Negotiating Bank',
        tracking=True,
    )

    # ===== AMOUNTS =====
    currency_id = fields.Many2one(
        'res.currency',
        string='LC Currency',
        required=True,
        default=lambda self: self.env.ref('base.USD'),
        tracking=True,
    )
    lc_amount = fields.Monetary(
        string='LC Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
    )
    utilized_amount = fields.Monetary(
        string='Utilized Amount',
        currency_field='currency_id',
        compute='_compute_amounts',
        store=True,
    )
    balance_amount = fields.Monetary(
        string='Balance Amount',
        currency_field='currency_id',
        compute='_compute_amounts',
        store=True,
    )
    margin_percentage = fields.Float(
        string='Margin %',
        default=10.0,
        tracking=True,
    )
    margin_amount = fields.Monetary(
        string='Margin Amount',
        currency_field='currency_id',
        compute='_compute_margin',
        store=True,
    )

    # ===== DATES =====
    application_date = fields.Date(
        string='Application Date',
        default=fields.Date.today,
        tracking=True,
    )
    opening_date = fields.Date(
        string='Opening Date',
        tracking=True,
    )
    expiry_date = fields.Date(
        string='Expiry Date',
        required=True,
        tracking=True,
    )
    shipment_date = fields.Date(
        string='Latest Shipment Date',
        tracking=True,
    )
    presentation_period = fields.Integer(
        string='Presentation Period (Days)',
        default=21,
        help="Days after shipment for document presentation",
    )

    # ===== LC TERMS =====
    lc_type = fields.Selection([
        ('sight', 'At Sight'),
        ('usance', 'Usance'),
        ('deferred', 'Deferred Payment'),
    ], string='LC Type', default='sight', required=True, tracking=True)
    usance_days = fields.Integer(
        string='Usance Days',
        help="Payment days after sight (for usance LC)",
    )
    payment_terms = fields.Text(
        string='Payment Terms',
        tracking=True,
    )
    incoterm_id = fields.Many2one(
        'account.incoterms',
        string='Incoterm',
        tracking=True,
    )
    port_of_loading = fields.Char(
        string='Port of Loading',
        tracking=True,
    )
    port_of_discharge = fields.Char(
        string='Port of Discharge',
        default='Chittagong, Bangladesh',
        tracking=True,
    )

    # ===== RELATED RECORDS =====
    purchase_order_ids = fields.Many2many(
        'purchase.order',
        string='Purchase Orders',
    )
    amendment_ids = fields.One2many(
        'sd.lc.amendment',
        'lc_id',
        string='Amendments',
    )
    shipment_ids = fields.One2many(
        'sd.lc.shipment',
        'lc_id',
        string='Shipments',
    )
    document_ids = fields.One2many(
        'sd.lc.document',
        'lc_id',
        string='Documents',
    )

    # ===== NOTES =====
    description = fields.Text(string='Description of Goods')
    special_conditions = fields.Text(string='Special Conditions')
    notes = fields.Text(string='Internal Notes')

    # ===== COMPUTED COUNTS =====
    amendment_count = fields.Integer(compute='_compute_counts')
    shipment_count = fields.Integer(compute='_compute_counts')
    document_count = fields.Integer(compute='_compute_counts')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('sd.lc.master') or 'New'
        return super().create(vals_list)

    @api.depends('lc_amount', 'shipment_ids.amount')
    def _compute_amounts(self):
        for lc in self:
            lc.utilized_amount = sum(lc.shipment_ids.filtered(
                lambda s: s.state != 'cancelled'
            ).mapped('amount'))
            lc.balance_amount = lc.lc_amount - lc.utilized_amount

    @api.depends('lc_amount', 'margin_percentage')
    def _compute_margin(self):
        for lc in self:
            lc.margin_amount = lc.lc_amount * (lc.margin_percentage / 100)

    def _compute_counts(self):
        for lc in self:
            lc.amendment_count = len(lc.amendment_ids)
            lc.shipment_count = len(lc.shipment_ids)
            lc.document_count = len(lc.document_ids)

    # ===== WORKFLOW ACTIONS =====
    def action_apply(self):
        """Submit LC application to bank."""
        for lc in self:
            if lc.state != 'draft':
                raise UserError(_("Only draft LCs can be applied."))
            lc.write({'state': 'applied'})
        return True

    def action_open(self):
        """Mark LC as opened by bank."""
        for lc in self:
            if lc.state != 'applied':
                raise UserError(_("Only applied LCs can be opened."))
            if not lc.lc_reference:
                raise UserError(_("Please enter Bank LC Reference."))
            lc.write({
                'state': 'opened',
                'opening_date': fields.Date.today(),
            })
        return True

    def action_ship(self):
        """Mark goods as shipped."""
        for lc in self:
            if lc.state != 'opened':
                raise UserError(_("Only opened LCs can be marked as shipped."))
            if not lc.shipment_ids.filtered(lambda s: s.state == 'shipped'):
                raise UserError(_("Please create at least one shipment record."))
            lc.write({'state': 'shipped'})
        return True

    def action_close(self):
        """Close the LC."""
        for lc in self:
            if lc.state not in ('received', 'cleared'):
                raise UserError(_("LC must be in received or cleared state to close."))
            lc.write({'state': 'closed'})
        return True

    def action_cancel(self):
        """Cancel the LC."""
        for lc in self:
            if lc.state in ('closed', 'cancelled'):
                raise UserError(_("Cannot cancel closed or already cancelled LC."))
            lc.write({'state': 'cancelled'})
        return True

    # ===== SMART BUTTONS =====
    def action_view_amendments(self):
        return {
            'name': _('LC Amendments'),
            'type': 'ir.actions.act_window',
            'res_model': 'sd.lc.amendment',
            'view_mode': 'tree,form',
            'domain': [('lc_id', '=', self.id)],
            'context': {'default_lc_id': self.id},
        }

    def action_view_shipments(self):
        return {
            'name': _('Shipments'),
            'type': 'ir.actions.act_window',
            'res_model': 'sd.lc.shipment',
            'view_mode': 'tree,form',
            'domain': [('lc_id', '=', self.id)],
            'context': {'default_lc_id': self.id},
        }

    # ===== ALERTS =====
    @api.model
    def _cron_check_expiry(self):
        """Scheduled action to check LC expiry."""
        today = fields.Date.today()
        # Alert 30 days before expiry
        alert_date = today + timedelta(days=30)
        expiring_lcs = self.search([
            ('state', 'in', ('opened', 'shipped')),
            ('expiry_date', '<=', alert_date),
            ('expiry_date', '>=', today),
        ])
        for lc in expiring_lcs:
            days_remaining = (lc.expiry_date - today).days
            lc.message_post(
                body=_("LC %s expires in %s days!") % (lc.name, days_remaining),
                message_type='notification',
                partner_ids=lc.user_id.partner_id.ids,
            )
```

---

## 3. Milestone 2: LC Amendment Model

```python
# models/lc_amendment.py
class LcAmendment(models.Model):
    """LC Amendment Record"""
    _name = 'sd.lc.amendment'
    _description = 'LC Amendment'
    _inherit = ['mail.thread', 'sd.approval.mixin']
    _order = 'amendment_number'

    name = fields.Char(string='Amendment Reference', required=True, copy=False, default='New')
    lc_id = fields.Many2one('sd.lc.master', string='LC', required=True, ondelete='cascade')
    amendment_number = fields.Integer(string='Amendment #', compute='_compute_amendment_number', store=True)
    amendment_date = fields.Date(string='Amendment Date', default=fields.Date.today)

    amendment_type = fields.Selection([
        ('amount', 'Amount Change'),
        ('expiry', 'Expiry Extension'),
        ('shipment', 'Shipment Date'),
        ('beneficiary', 'Beneficiary Change'),
        ('terms', 'Terms Change'),
        ('other', 'Other'),
    ], string='Amendment Type', required=True)

    # Changes
    old_value = fields.Text(string='Original Value')
    new_value = fields.Text(string='New Value')
    reason = fields.Text(string='Reason for Amendment', required=True)

    # Bank charges
    bank_charges = fields.Monetary(string='Bank Charges', currency_field='currency_id')
    currency_id = fields.Many2one(related='lc_id.currency_id')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('requested', 'Requested'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], default='draft', tracking=True)
```

---

## 4-11. Remaining Milestones

| Milestone | Key Deliverables |
|-----------|------------------|
| M6.3: Shipment Model | sd.lc.shipment with tracking |
| M6.4: Document Model | sd.lc.document for attachments |
| M6.5: Views & Forms | Form, tree, kanban views |
| M6.6: Reports | LC Summary, Expiry Report |
| M6.7: Dashboard | LC Status Dashboard widget |
| M6.8: Purchase Integration | Link to PO |
| M6.9: Testing | 85% coverage |
| M6.10: Sign-off | Review and release |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Models created | 4+ |
| Workflow states | 9 |
| Test coverage | 85%+ |
| Reports | 3+ |
| Documentation | Complete |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `connector` | OCA/connector | AGPL-3 | Generic bi-directional connector framework for bank API integration |
| `base_rest` | OCA/rest-api | LGPL-3 | REST API framework for standardized bank communication |
| `base_tier_validation` | OCA/server-ux | AGPL-3 | Multi-level LC approval workflow (Officer -> Manager -> Director) |
| `dms` | OCA/dms | LGPL-3 | Document management for LC attachments (B/L, invoice, packing list) |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.1.1 | LC Management Module Requirements | Full LC lifecycle (opening -> settlement) | Full |
| RFP 9.1 | LC Management Customization | Custom sd_lc_management module | Full |
| RFP 6.1.3 | Customs Clearance Management | Pre-arrival filing, duty calculation, cargo release | Partial |
| BRD 5.2 | LC Management Module | 60% reduction in LC processing time (7->3 days) | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| MOD-001 | LC Management Technical Specification | Detailed technical spec (5-star priority, mission-critical) |
| COMP-001 | Bangladesh Customs Regulations Reference Guide | HS code classification, customs procedures |
| INT-003 | Bangladesh Bank Exchange Rate API Integration | Exchange rate feeds for LC valuation |

**END OF PHASE 6 DOCUMENT**
