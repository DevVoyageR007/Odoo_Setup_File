# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class Mushak65(models.Model):
    """Mushak 6.5 - VAT Credit Note as per Bangladesh VAT Act 2012."""

    _name = 'sd.mushak.6.5'
    _description = 'Mushak 6.5 - VAT Credit Note'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'credit_note_date desc, id desc'

    name = fields.Char(
        string='Credit Note Number',
        required=True,
        readonly=True,
        copy=False,
        default='New',
    )
    credit_note_date = fields.Date(
        string='Credit Note Date',
        required=True,
        default=fields.Date.today,
        tracking=True,
    )

    # Related Credit Note Invoice
    credit_note_invoice_id = fields.Many2one(
        'account.move',
        string='Credit Note',
        domain=[('move_type', '=', 'out_refund')],
        tracking=True,
    )

    # Related Original Mushak 6.3
    mushak_63_id = fields.Many2one(
        'sd.mushak.6.3',
        string='Original Mushak 6.3',
        tracking=True,
    )

    # Customer
    customer_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True,
        tracking=True,
    )
    customer_bin = fields.Char(string='Customer BIN')

    company_id = fields.Many2one(
        'res.company',
        default=lambda self: self.env.company,
    )
    currency_id = fields.Many2one(
        'res.currency',
        related='company_id.currency_id',
    )

    # Reason
    reason = fields.Selection([
        ('return', 'Goods Return'),
        ('discount', 'Discount/Rebate'),
        ('correction', 'Invoice Correction'),
        ('cancellation', 'Order Cancellation'),
        ('other', 'Other'),
    ], string='Reason', required=True, default='return', tracking=True)
    reason_detail = fields.Text(string='Reason Details')

    # Line Items
    line_ids = fields.One2many(
        'sd.mushak.6.5.line',
        'mushak_id',
        string='Items',
    )

    # Amounts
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

    # Challan Document
    challan_document = fields.Binary(
        string='Challan Document',
        attachment=True,
    )
    challan_document_name = fields.Char('Challan Document Filename')

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('validated', 'Validated'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate credit note number on creation."""
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.mushak.6.5',
                ) or 'New'
        return super().create(vals_list)

    @api.depends(
        'line_ids.taxable_value',
        'line_ids.vat_amount',
        'line_ids.sd_amount',
    )
    def _compute_totals(self):
        """Compute totals from line items."""
        for rec in self:
            rec.total_taxable_value = sum(rec.line_ids.mapped('taxable_value'))
            rec.total_vat = sum(rec.line_ids.mapped('vat_amount'))
            rec.total_sd = sum(rec.line_ids.mapped('sd_amount'))
            rec.total_amount = rec.total_taxable_value + rec.total_vat + rec.total_sd

    def action_validate(self):
        """Validate the Mushak 6.5 credit note."""
        for rec in self:
            if not rec.line_ids:
                raise UserError(_("Please add line items before validating."))
            if not rec.challan_document:
                raise UserError(_("Please upload the challan document before validating."))
            rec.state = 'validated'

    def action_cancel(self):
        """Cancel the Mushak 6.5."""
        self.state = 'cancelled'

    def action_reset_to_draft(self):
        """Reset to draft."""
        self.state = 'draft'

    def action_print(self):
        """Print Mushak 6.5 credit note report."""
        return self.env.ref(
            'sd_bangladesh_vat_ait.action_report_mushak_64',
        ).report_action(self)


class Mushak65Line(models.Model):
    """Mushak 6.5 Line Items."""

    _name = 'sd.mushak.6.5.line'
    _description = 'Mushak 6.5 Line'

    mushak_id = fields.Many2one(
        'sd.mushak.6.5',
        string='Mushak 6.5',
        required=True,
        ondelete='cascade',
    )
    product_id = fields.Many2one('product.product', string='Product')
    description = fields.Char(string='Description', required=True)
    hs_code = fields.Char(string='HS Code')
    quantity = fields.Float(string='Quantity', required=True)
    uom_id = fields.Many2one('uom.uom', string='UOM')
    unit_price = fields.Float(string='Unit Price')

    currency_id = fields.Many2one(related='mushak_id.currency_id')
    taxable_value = fields.Monetary(string='Taxable Value', required=True)
    vat_rate = fields.Float(string='VAT Rate (%)', default=15.0)
    vat_amount = fields.Monetary(
        string='VAT Amount',
        compute='_compute_vat',
        store=True,
    )
    sd_rate = fields.Float(string='SD Rate (%)')
    sd_amount = fields.Monetary(string='SD Amount')
    total = fields.Monetary(
        string='Total',
        compute='_compute_total',
        store=True,
    )

    @api.depends('taxable_value', 'vat_rate')
    def _compute_vat(self):
        """Compute VAT amount."""
        for line in self:
            line.vat_amount = line.taxable_value * (line.vat_rate / 100)

    @api.depends('taxable_value', 'vat_amount', 'sd_amount')
    def _compute_total(self):
        """Compute line total."""
        for line in self:
            line.total = line.taxable_value + line.vat_amount + line.sd_amount