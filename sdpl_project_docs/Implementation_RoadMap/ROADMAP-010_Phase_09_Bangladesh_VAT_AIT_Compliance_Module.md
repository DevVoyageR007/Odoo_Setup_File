# Phase 9: Bangladesh VAT/AIT Compliance Module (sd_bangladesh_vat_ait)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-010 |
| **Version** | 1.0 |
| **Phase Number** | Phase 9 |
| **Phase Duration** | Week 16 - Week 18 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. `sd_bangladesh_vat` (now `sd_bangladesh_vat_ait`) remains a Tier 3 custom module (RFP 6.6.7) — no OCA equivalent exists for Bangladesh-specific Mushak forms and NBR compliance. VAT/AIT reports enhanced by OCA `report_xlsx` for Excel export. Financial tax analysis via OCA `account_financial_report`. Accounting dashboard by marketplace `om_account_accountant`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Implement VAT Act 2012 compliance | Critical |
| 2 | Create Mushak 6.3 (Sales VAT Challan) | Critical |
| 3 | Create Mushak 6.4 (VAT Deduction at Source) | Critical |
| 4 | Create Mushak 6.5 (VAT Credit Note) | High |
| 5 | Implement AIT calculation engine | Critical |
| 6 | Create tax reports for NBR submission | High |
| 7 | Integrate with Accounting module | Critical |
| 8 | Create automated challan numbering | High |
| 9 | Develop VAT/AIT reconciliation | Medium |
| 10 | Achieve 90%+ test coverage | High |

### 1.2 Bangladesh Tax Framework

| Tax Type | Rate | Applicable |
|----------|------|------------|
| VAT (Output) | 15% | Sales |
| VAT (Input) | 15% | Purchases |
| VAT Zero-Rated | 0% | Exports |
| AIT Goods (TIN) | 5% | Purchase from TIN holder |
| AIT Goods (No TIN) | 7.5% | Purchase from non-TIN |
| AIT Services (TIN) | 7.5% | Services from TIN holder |
| AIT Services (No TIN) | 10% | Services from non-TIN |

---

## 2. Milestone 1: Tax Configuration Model

### 2.1 Tax Configuration

```python
# models/tax_config.py
from odoo import api, fields, models


class SdTaxConfiguration(models.Model):
    """Bangladesh Tax Configuration"""
    _name = 'sd.tax.config'
    _description = 'Bangladesh Tax Configuration'

    name = fields.Char(string='Configuration Name', required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    # VAT Configuration
    vat_standard_rate = fields.Float(string='Standard VAT Rate', default=15.0)
    vat_zero_rate = fields.Float(string='Zero Rate', default=0.0)

    # AIT Rates - Goods
    ait_goods_with_tin = fields.Float(string='AIT Goods (TIN)', default=5.0)
    ait_goods_without_tin = fields.Float(string='AIT Goods (No TIN)', default=7.5)

    # AIT Rates - Services
    ait_services_with_tin = fields.Float(string='AIT Services (TIN)', default=7.5)
    ait_services_without_tin = fields.Float(string='AIT Services (No TIN)', default=10.0)

    # Accounts
    output_vat_account_id = fields.Many2one('account.account', string='Output VAT Account')
    input_vat_account_id = fields.Many2one('account.account', string='Input VAT Account')
    ait_payable_account_id = fields.Many2one('account.account', string='AIT Payable Account')
    ait_receivable_account_id = fields.Many2one('account.account', string='AIT Receivable Account')

    # Sequences
    mushak_63_sequence_id = fields.Many2one('ir.sequence', string='Mushak 6.3 Sequence')
    mushak_64_sequence_id = fields.Many2one('ir.sequence', string='Mushak 6.4 Sequence')
    mushak_65_sequence_id = fields.Many2one('ir.sequence', string='Mushak 6.5 Sequence')
```

---

## 3. Milestone 2: Mushak 6.3 Implementation

### 3.1 Mushak 6.3 Model (Sales VAT Challan)

```python
# models/mushak_63.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class Mushak63(models.Model):
    """Mushak 6.3 - VAT Challan"""
    _name = 'sd.mushak.6.3'
    _description = 'Mushak 6.3 - VAT Challan'
    _inherit = ['mail.thread']
    _order = 'challan_date desc, id desc'

    name = fields.Char(
        string='Challan Number',
        required=True,
        readonly=True,
        copy=False,
        default='New',
    )
    challan_date = fields.Date(
        string='Challan Date',
        required=True,
        default=fields.Date.today,
    )

    # Related Invoice
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice',
        required=True,
        domain=[('move_type', '=', 'out_invoice')],
    )
    invoice_date = fields.Date(related='invoice_id.invoice_date')
    invoice_number = fields.Char(related='invoice_id.name')

    # Customer Information
    customer_id = fields.Many2one(related='invoice_id.partner_id', string='Customer')
    customer_name = fields.Char(string='Customer Name', compute='_compute_customer_info', store=True)
    customer_address = fields.Text(string='Customer Address', compute='_compute_customer_info', store=True)
    customer_bin = fields.Char(string='Customer BIN')

    # Seller Information
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)
    seller_name = fields.Char(string='Seller Name', compute='_compute_seller_info', store=True)
    seller_bin = fields.Char(string='Seller BIN', compute='_compute_seller_info', store=True)
    seller_address = fields.Text(string='Seller Address', compute='_compute_seller_info', store=True)

    # Line Items
    line_ids = fields.One2many('sd.mushak.6.3.line', 'mushak_id', string='Items')

    # Amounts
    currency_id = fields.Many2one('res.currency', related='company_id.currency_id')
    total_taxable_value = fields.Monetary(
        string='Total Taxable Value',
        compute='_compute_totals',
        store=True,
    )
    total_vat = fields.Monetary(
        string='Total VAT',
        compute='_compute_totals',
        store=True,
    )
    total_sd = fields.Monetary(
        string='Total SD',
        compute='_compute_totals',
        store=True,
    )
    total_amount = fields.Monetary(
        string='Total Amount',
        compute='_compute_totals',
        store=True,
    )

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('validated', 'Validated'),
        ('printed', 'Printed'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('sd.mushak.6.3') or 'New'
        return super().create(vals_list)

    @api.depends('customer_id')
    def _compute_customer_info(self):
        for record in self:
            partner = record.customer_id
            record.customer_name = partner.name if partner else ''
            record.customer_address = partner._display_address() if partner else ''

    @api.depends('company_id')
    def _compute_seller_info(self):
        for record in self:
            company = record.company_id
            record.seller_name = company.name
            record.seller_bin = self.env['ir.config_parameter'].sudo().get_param('sd.company.bin', '')
            record.seller_address = company.partner_id._display_address() if company.partner_id else ''

    @api.depends('line_ids.taxable_value', 'line_ids.vat_amount', 'line_ids.sd_amount')
    def _compute_totals(self):
        for record in self:
            record.total_taxable_value = sum(record.line_ids.mapped('taxable_value'))
            record.total_vat = sum(record.line_ids.mapped('vat_amount'))
            record.total_sd = sum(record.line_ids.mapped('sd_amount'))
            record.total_amount = record.total_taxable_value + record.total_vat + record.total_sd

    def action_validate(self):
        """Validate the Mushak 6.3."""
        for record in self:
            if not record.line_ids:
                raise UserError(_("Please add line items."))
            record.write({'state': 'validated'})
        return True

    def action_print(self):
        """Print Mushak 6.3 challan."""
        self.write({'state': 'printed'})
        return self.env.ref('sd_bangladesh_vat_ait.action_report_mushak_63').report_action(self)

    @api.model
    def create_from_invoice(self, invoice):
        """Create Mushak 6.3 from invoice."""
        if invoice.move_type != 'out_invoice':
            raise UserError(_("Mushak 6.3 can only be created for customer invoices."))

        mushak = self.create({
            'invoice_id': invoice.id,
            'challan_date': invoice.invoice_date or fields.Date.today(),
            'customer_bin': invoice.partner_id.vat or '',
        })

        # Create lines from invoice lines
        for inv_line in invoice.invoice_line_ids.filtered(lambda l: l.display_type == 'product'):
            vat_amount = sum(inv_line.tax_ids.filtered(
                lambda t: 'VAT' in t.name.upper()
            ).mapped(lambda t: inv_line.price_subtotal * t.amount / 100))

            sd_amount = sum(inv_line.tax_ids.filtered(
                lambda t: 'SD' in t.name.upper()
            ).mapped(lambda t: inv_line.price_subtotal * t.amount / 100))

            self.env['sd.mushak.6.3.line'].create({
                'mushak_id': mushak.id,
                'product_id': inv_line.product_id.id,
                'description': inv_line.name,
                'hs_code': inv_line.product_id.hs_code or '',
                'quantity': inv_line.quantity,
                'uom_id': inv_line.product_uom_id.id,
                'unit_price': inv_line.price_unit,
                'taxable_value': inv_line.price_subtotal,
                'vat_rate': 15.0,  # Standard rate
                'vat_amount': vat_amount,
                'sd_rate': 0.0,
                'sd_amount': sd_amount,
            })

        return mushak


class Mushak63Line(models.Model):
    """Mushak 6.3 Line Items"""
    _name = 'sd.mushak.6.3.line'
    _description = 'Mushak 6.3 Line'

    mushak_id = fields.Many2one('sd.mushak.6.3', string='Mushak 6.3', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product')
    description = fields.Char(string='Description', required=True)
    hs_code = fields.Char(string='HS Code')
    quantity = fields.Float(string='Quantity', required=True)
    uom_id = fields.Many2one('uom.uom', string='UOM')
    unit_price = fields.Float(string='Unit Price')

    currency_id = fields.Many2one(related='mushak_id.currency_id')
    taxable_value = fields.Monetary(string='Taxable Value', required=True)
    vat_rate = fields.Float(string='VAT Rate %', default=15.0)
    vat_amount = fields.Monetary(string='VAT Amount', compute='_compute_vat', store=True)
    sd_rate = fields.Float(string='SD Rate %')
    sd_amount = fields.Monetary(string='SD Amount')
    total = fields.Monetary(string='Total', compute='_compute_total', store=True)

    @api.depends('taxable_value', 'vat_rate')
    def _compute_vat(self):
        for line in self:
            line.vat_amount = line.taxable_value * (line.vat_rate / 100)

    @api.depends('taxable_value', 'vat_amount', 'sd_amount')
    def _compute_total(self):
        for line in self:
            line.total = line.taxable_value + line.vat_amount + line.sd_amount
```

---

## 4. Milestone 3: AIT Calculation Engine

### 4.1 AIT Deduction Model

```python
# models/ait_deduction.py
class AitDeduction(models.Model):
    """AIT Deduction at Source"""
    _name = 'sd.ait.deduction'
    _description = 'AIT Deduction'
    _inherit = ['mail.thread']

    name = fields.Char(string='Reference', readonly=True, copy=False, default='New')
    deduction_date = fields.Date(string='Deduction Date', required=True, default=fields.Date.today)

    # Vendor
    vendor_id = fields.Many2one('res.partner', string='Vendor', required=True)
    vendor_tin = fields.Char(string='Vendor TIN')
    has_tin = fields.Boolean(string='Has TIN', compute='_compute_has_tin', store=True)

    # Source Document
    invoice_id = fields.Many2one('account.move', string='Vendor Bill', domain=[('move_type', '=', 'in_invoice')])
    transaction_type = fields.Selection([
        ('goods', 'Goods'),
        ('services', 'Services'),
    ], string='Transaction Type', required=True, default='goods')

    # Amounts
    currency_id = fields.Many2one('res.currency', related='company_id.currency_id')
    base_amount = fields.Monetary(string='Base Amount', required=True)
    ait_rate = fields.Float(string='AIT Rate %', compute='_compute_ait_rate', store=True)
    ait_amount = fields.Monetary(string='AIT Amount', compute='_compute_ait_amount', store=True)
    net_payable = fields.Monetary(string='Net Payable', compute='_compute_ait_amount', store=True)

    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('deducted', 'Deducted'),
        ('paid', 'Paid to NBR'),
    ], default='draft', tracking=True)

    @api.depends('vendor_id', 'vendor_tin')
    def _compute_has_tin(self):
        for record in self:
            record.has_tin = bool(record.vendor_tin or record.vendor_id.vat)

    @api.depends('transaction_type', 'has_tin')
    def _compute_ait_rate(self):
        for record in self:
            ICP = self.env['ir.config_parameter'].sudo()
            if record.transaction_type == 'goods':
                if record.has_tin:
                    record.ait_rate = float(ICP.get_param('sd_ait.goods_with_tin', '5.0'))
                else:
                    record.ait_rate = float(ICP.get_param('sd_ait.goods_without_tin', '7.5'))
            else:
                if record.has_tin:
                    record.ait_rate = float(ICP.get_param('sd_ait.services_with_tin', '7.5'))
                else:
                    record.ait_rate = float(ICP.get_param('sd_ait.services_without_tin', '10.0'))

    @api.depends('base_amount', 'ait_rate')
    def _compute_ait_amount(self):
        for record in self:
            record.ait_amount = record.base_amount * (record.ait_rate / 100)
            record.net_payable = record.base_amount - record.ait_amount
```

---

## 5-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M9.4: Mushak 6.4 | VDS implementation |
| M9.5: Mushak 6.5 | VAT credit note |
| M9.6: Tax Reports | NBR submission reports |
| M9.7: Account Integration | Journal entries |
| M9.8: Print Templates | QWeb reports |
| M9.9: Testing | 90% coverage |
| M9.10: Sign-off | Review and release |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Mushak forms | 3 (6.3, 6.4, 6.5) |
| AIT rates | 4 configurations |
| Tax reports | 5+ |
| Test coverage | 90%+ |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `report_xlsx` | OCA/reporting-engine | AGPL-3 | Excel export for VAT returns, Mushak forms, AIT reports |
| `account_financial_report` | OCA/account-financial-reporting | AGPL-3 | Tax-related financial reports (aged balances, partner ledger) |
| `om_account_accountant` | Odoo Mates (Tier 2B) | LGPL-3 | Accounting dashboard with tax overview |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 6.6.7 | VAT, AIT & Tax Management (Bangladesh) | 15% VAT automation, Mushak 6.3/9.1/6.2.1 forms | Full |
| RFP 9.4 | AIT/VAT Challan Attachment | Automated challan generation and attachment | Full |
| BRD 5.6 | Accounting & Finance (Tax Section) | NBR compliance, 7-year audit trail | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| MOD-004 | Bangladesh VAT/AIT Compliance Technical Specification | Detailed spec (5-star priority) |
| COMP-002 | VAT Act Compliance Checklist | VAT Act compliance rules and Mushak form guidance |
| ODOO-004 | Tax Configuration VAT AIT Rates | Tax rate configuration with account mappings |

**END OF PHASE 9 DOCUMENT**
