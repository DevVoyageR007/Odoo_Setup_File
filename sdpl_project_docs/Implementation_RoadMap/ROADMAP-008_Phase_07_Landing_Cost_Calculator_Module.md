# Phase 7: Landing Cost Calculator Module (sd_landing_cost)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-008 |
| **Version** | 1.0 |
| **Phase Number** | Phase 7 |
| **Phase Duration** | Week 12 - Week 14 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. `sd_landing_cost` remains a Tier 3 custom module (RFP 9.2) -- no OCA equivalent exists for Bangladesh customs duty cascading calculations. Cost reports enhanced by OCA `report_xlsx` for Excel export. Financial cost analysis via OCA `account_financial_report`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Design Landing Cost data model | Critical |
| 2 | Implement cost allocation algorithms | Critical |
| 3 | Create duty/tax calculation engine | Critical |
| 4 | Develop multi-currency support | High |
| 5 | Implement product cost update | High |
| 6 | Create C&F agent integration | Medium |
| 7 | Develop landing cost reports | Medium |
| 8 | Link to LC Management | High |
| 9 | Link to Inventory valuation | High |
| 10 | Achieve 85%+ test coverage | High |

### 1.2 Landing Cost Components

| Component | Type | Calculation |
|-----------|------|-------------|
| FOB Value | Base | From Invoice |
| Freight | Fixed/Per Unit | From shipping |
| Insurance | Percentage | % of CIF |
| Customs Duty (CD) | Percentage | % based on HS Code |
| Regulatory Duty (RD) | Percentage | % additional |
| Supplementary Duty (SD) | Percentage | % on luxury items |
| Advance Tax (AT) | Percentage | 5% standard |
| Advance Income Tax (AIT) | Percentage | 5% standard |
| VAT | Percentage | 15% standard |
| C&F Charges | Fixed | Agent fees |
| Port Charges | Fixed | Port handling |
| Other Costs | Variable | Miscellaneous |

---

## 2. Milestone 1: Landing Cost Model Design

### 2.1 Landing Cost Master Model

```python
# models/landing_cost.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class LandingCost(models.Model):
    """Landing Cost Calculator"""
    _name = 'sd.landing.cost'
    _description = 'Landing Cost Sheet'
    _inherit = ['mail.thread', 'mail.activity.mixin', 'sd.audit.mixin']
    _order = 'create_date desc'

    name = fields.Char(string='Reference', required=True, readonly=True, copy=False, default='New')

    # Link to LC
    lc_id = fields.Many2one('sd.lc.master', string='Letter of Credit', tracking=True)
    shipment_id = fields.Many2one('sd.lc.shipment', string='Shipment', tracking=True)

    # Supplier/Invoice
    supplier_id = fields.Many2one('res.partner', string='Supplier', required=True)
    supplier_invoice_ref = fields.Char(string='Supplier Invoice Ref')
    supplier_invoice_date = fields.Date(string='Invoice Date')

    # Currency
    invoice_currency_id = fields.Many2one('res.currency', string='Invoice Currency', required=True)
    company_currency_id = fields.Many2one('res.currency', related='company_id.currency_id')
    exchange_rate = fields.Float(string='Exchange Rate', digits=(12, 6), default=1.0)
    rate_date = fields.Date(string='Rate Date')

    # Values in Invoice Currency
    fob_value = fields.Monetary(string='FOB Value', currency_field='invoice_currency_id', required=True)
    freight_value = fields.Monetary(string='Freight', currency_field='invoice_currency_id')
    insurance_value = fields.Monetary(string='Insurance', currency_field='invoice_currency_id')
    cif_value = fields.Monetary(string='CIF Value', currency_field='invoice_currency_id', compute='_compute_cif', store=True)

    # Duty/Tax in Company Currency (BDT)
    customs_duty = fields.Monetary(string='Customs Duty (CD)', currency_field='company_currency_id')
    regulatory_duty = fields.Monetary(string='Regulatory Duty (RD)', currency_field='company_currency_id')
    supplementary_duty = fields.Monetary(string='Supplementary Duty (SD)', currency_field='company_currency_id')
    advance_tax = fields.Monetary(string='Advance Tax (AT)', currency_field='company_currency_id')
    advance_income_tax = fields.Monetary(string='AIT', currency_field='company_currency_id')
    import_vat = fields.Monetary(string='Import VAT', currency_field='company_currency_id')

    # Other Charges in BDT
    cnf_charges = fields.Monetary(string='C&F Charges', currency_field='company_currency_id')
    port_charges = fields.Monetary(string='Port Charges', currency_field='company_currency_id')
    transport_charges = fields.Monetary(string='Transport', currency_field='company_currency_id')
    other_charges = fields.Monetary(string='Other Charges', currency_field='company_currency_id')

    # Totals
    total_duties = fields.Monetary(string='Total Duties', currency_field='company_currency_id', compute='_compute_totals', store=True)
    total_charges = fields.Monetary(string='Total Charges', currency_field='company_currency_id', compute='_compute_totals', store=True)
    total_landing_cost = fields.Monetary(string='Total Landing Cost', currency_field='company_currency_id', compute='_compute_totals', store=True)

    # Cost Lines
    line_ids = fields.One2many('sd.landing.cost.line', 'landing_cost_id', string='Cost Lines')

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('calculated', 'Calculated'),
        ('approved', 'Approved'),
        ('applied', 'Applied to Stock'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    @api.depends('fob_value', 'freight_value', 'insurance_value')
    def _compute_cif(self):
        for record in self:
            record.cif_value = record.fob_value + record.freight_value + record.insurance_value

    @api.depends('customs_duty', 'regulatory_duty', 'supplementary_duty',
                 'advance_tax', 'advance_income_tax', 'import_vat',
                 'cnf_charges', 'port_charges', 'transport_charges', 'other_charges',
                 'cif_value', 'exchange_rate')
    def _compute_totals(self):
        for record in self:
            record.total_duties = (
                record.customs_duty + record.regulatory_duty +
                record.supplementary_duty + record.advance_tax +
                record.advance_income_tax + record.import_vat
            )
            record.total_charges = (
                record.cnf_charges + record.port_charges +
                record.transport_charges + record.other_charges
            )
            cif_bdt = record.cif_value * record.exchange_rate
            record.total_landing_cost = cif_bdt + record.total_duties + record.total_charges

    def action_calculate(self):
        """Calculate landing cost per product."""
        for record in self:
            if not record.line_ids:
                raise UserError(_("Please add product lines first."))
            record._calculate_allocation()
            record.write({'state': 'calculated'})
        return True

    def _calculate_allocation(self):
        """Allocate landing costs to products."""
        self.ensure_one()
        total_value = sum(self.line_ids.mapped('product_value'))
        if not total_value:
            raise UserError(_("Total product value cannot be zero."))

        for line in self.line_ids:
            # Allocation ratio based on product value
            ratio = line.product_value / total_value

            # Allocate duties and charges
            line.allocated_duty = self.total_duties * ratio
            line.allocated_charges = self.total_charges * ratio
            line.total_allocated = line.allocated_duty + line.allocated_charges

            # Calculate per unit cost
            if line.quantity:
                line.unit_landing_cost = line.total_allocated / line.quantity
                line.total_unit_cost = line.product_unit_cost + line.unit_landing_cost

    def action_approve(self):
        """Approve landing cost calculation."""
        for record in self:
            if record.state != 'calculated':
                raise UserError(_("Only calculated sheets can be approved."))
            record.write({'state': 'approved'})
        return True

    def action_apply_to_stock(self):
        """Apply landing costs to product costs."""
        for record in self:
            if record.state != 'approved':
                raise UserError(_("Only approved sheets can be applied."))
            record._apply_product_costs()
            record.write({'state': 'applied'})
        return True

    def _apply_product_costs(self):
        """Update product standard prices with landing costs."""
        self.ensure_one()
        for line in self.line_ids:
            if line.product_id and line.total_unit_cost:
                # Update product standard price
                line.product_id.standard_price = line.total_unit_cost
                # Log cost change
                line.product_id.message_post(
                    body=_("Standard price updated to %s via Landing Cost %s") % (
                        line.total_unit_cost, self.name
                    )
                )


class LandingCostLine(models.Model):
    """Landing Cost Line Items"""
    _name = 'sd.landing.cost.line'
    _description = 'Landing Cost Line'

    landing_cost_id = fields.Many2one('sd.landing.cost', string='Landing Cost', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product', required=True)
    hs_code = fields.Char(related='product_id.hs_code', string='HS Code')
    description = fields.Char(string='Description')
    quantity = fields.Float(string='Quantity', required=True)
    uom_id = fields.Many2one('uom.uom', string='UOM')

    # Invoice values
    product_unit_cost = fields.Float(string='Unit Cost (Invoice)', digits=(12, 4))
    product_value = fields.Monetary(string='Total Value', currency_field='invoice_currency_id', compute='_compute_value', store=True)
    invoice_currency_id = fields.Many2one(related='landing_cost_id.invoice_currency_id')
    company_currency_id = fields.Many2one(related='landing_cost_id.company_currency_id')

    # Allocated costs
    allocated_duty = fields.Monetary(string='Allocated Duty', currency_field='company_currency_id')
    allocated_charges = fields.Monetary(string='Allocated Charges', currency_field='company_currency_id')
    total_allocated = fields.Monetary(string='Total Allocated', currency_field='company_currency_id')

    # Final costs
    unit_landing_cost = fields.Float(string='Unit Landing Cost', digits=(12, 4))
    total_unit_cost = fields.Float(string='Total Unit Cost', digits=(12, 4))

    @api.depends('quantity', 'product_unit_cost')
    def _compute_value(self):
        for line in self:
            line.product_value = line.quantity * line.product_unit_cost
```

---

## 3-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M7.2: Duty Calculator | HS Code-based duty calculation |
| M7.3: Multi-Currency | Exchange rate handling |
| M7.4: Views & Forms | UI development |
| M7.5: Reports | Cost breakdown reports |
| M7.6: LC Integration | Link to LC/Shipment |
| M7.7: Inventory Link | Stock valuation update |
| M7.8: Wizards | Import from invoice |
| M7.9: Testing | 85% coverage |
| M7.10: Sign-off | Review and release |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Cost components | 12+ |
| Allocation methods | 3+ |
| Test coverage | 85%+ |
| LC Integration | Complete |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `report_xlsx` | OCA/reporting-engine | AGPL-3 | Excel XLSX export for cost breakdown reports |
| `report_xlsx_helper` | OCA/reporting-engine | AGPL-3 | Helper utilities for XLSX report generation |
| `account_financial_report` | OCA/account-financial-reporting | AGPL-3 | Cost accounting and financial analysis reports |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.1.2 | Landing Cost Management Module | CIF->Assessable Value->Landed Cost calculation | Full |
| RFP 9.2 | Landing Cost Management Customization | Custom sd_landing_cost module (320 hours) | Full |
| RFP 6.6.9 | Cost Accounting | Product cost update, cost allocation journal entries | Full |
| BRD 5.3 | Landing Cost Calculator Module | 95%+ accuracy in landed cost calculations | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| MOD-002 | Landing Cost Calculator Technical Specification | Detailed spec (320 hours, 5-star priority) |
| COMP-001 | Bangladesh Customs Regulations Reference Guide | Duty rates, HS codes, customs procedures |

**END OF PHASE 7 DOCUMENT**
