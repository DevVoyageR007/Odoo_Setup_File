# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class Mushak63(models.Model):
    """Mushak 6.3 - Sales VAT Challan as per Bangladesh VAT Act 2012."""

    _name = 'sd.mushak.6.3'
    _description = 'Mushak 6.3 - VAT Challan'
    _inherit = ['mail.thread', 'mail.activity.mixin']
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
        tracking=True,
    )

    # Related Invoice
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice',
        required=True,
        domain=[('move_type', '=', 'out_invoice')],
        tracking=True,
    )
    invoice_date = fields.Date(related='invoice_id.invoice_date', string='Invoice Date')
    invoice_number = fields.Char(related='invoice_id.name', string='Invoice Number')

    # Customer Information
    customer_id = fields.Many2one(
        related='invoice_id.partner_id',
        string='Customer',
    )
    customer_name = fields.Char(
        string='Customer Name',
        compute='_compute_customer_info',
        store=True,
    )
    customer_address = fields.Text(
        string='Customer Address',
        compute='_compute_customer_info',
        store=True,
    )
    customer_bin = fields.Char(string='Customer BIN')

    # Seller Information
    company_id = fields.Many2one(
        'res.company',
        default=lambda self: self.env.company,
    )
    seller_name = fields.Char(
        string='Seller Name',
        compute='_compute_seller_info',
        store=True,
    )
    seller_bin = fields.Char(
        string='Seller BIN',
        compute='_compute_seller_info',
        store=True,
    )
    seller_address = fields.Text(
        string='Seller Address',
        compute='_compute_seller_info',
        store=True,
    )

    # Line Items
    line_ids = fields.One2many(
        'sd.mushak.6.3.line',
        'mushak_id',
        string='Items',
    )

    # Amounts
    currency_id = fields.Many2one(
        'res.currency',
        related='company_id.currency_id',
    )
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
        ('printed', 'Printed'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate challan number on creation."""
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.mushak.6.3',
                ) or 'New'
        return super().create(vals_list)

    @api.depends('customer_id')
    def _compute_customer_info(self):
        """Compute customer display information."""
        for rec in self:
            partner = rec.customer_id
            rec.customer_name = partner.name if partner else ''
            rec.customer_address = partner._display_address() if partner else ''

    @api.depends('company_id')
    def _compute_seller_info(self):
        """Compute seller display information from company."""
        for rec in self:
            company = rec.company_id
            rec.seller_name = company.name
            rec.seller_bin = self.env['ir.config_parameter'].sudo().get_param(
                'sd.company.bin', '',
            )
            rec.seller_address = (
                company.partner_id._display_address()
                if company.partner_id else ''
            )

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
        """Validate the Mushak 6.3 challan."""
        for rec in self:
            if not rec.line_ids:
                raise UserError(_("Please add line items before validating."))
            if not rec.challan_document:
                raise UserError(_("Please upload the challan document before validating."))
            rec.state = 'validated'

    def action_print(self):
        """Print Mushak 6.3 challan report."""
        self.state = 'printed'
        return self.env.ref(
            'sd_bangladesh_vat_ait.action_report_mushak_63',
        ).report_action(self)

    def action_cancel(self):
        """Cancel the Mushak 6.3 challan."""
        self.state = 'cancelled'

    def action_reset_to_draft(self):
        """Reset challan to draft."""
        self.state = 'draft'

    @api.model
    def create_from_invoice(self, invoice):
        """Create Mushak 6.3 from a customer invoice.

        :param invoice: account.move record (out_invoice)
        :return: sd.mushak.6.3 record
        """
        if invoice.move_type != 'out_invoice':
            raise UserError(
                _("Mushak 6.3 can only be created for customer invoices."),
            )

        mushak = self.create({
            'invoice_id': invoice.id,
            'challan_date': invoice.invoice_date or fields.Date.today(),
            'customer_bin': invoice.partner_id.vat or '',
        })

        for inv_line in invoice.invoice_line_ids.filtered(
            lambda l: l.display_type == 'product'
        ):
            vat_tax = inv_line.tax_ids.filtered(
                lambda t: 'vat' in (t.name or '').lower()
            )
            sd_tax = inv_line.tax_ids.filtered(
                lambda t: 'sd' in (t.name or '').lower()
            )
            vat_amount = sum(
                inv_line.price_subtotal * t.amount / 100 for t in vat_tax
            )
            sd_amount = sum(
                inv_line.price_subtotal * t.amount / 100 for t in sd_tax
            )

            self.env['sd.mushak.6.3.line'].create({
                'mushak_id': mushak.id,
                'product_id': inv_line.product_id.id,
                'description': inv_line.name,
                'hs_code': getattr(inv_line.product_id, 'hs_code', ''),
                'quantity': inv_line.quantity,
                'uom_id': inv_line.product_uom_id.id,
                'unit_price': inv_line.price_unit,
                'taxable_value': inv_line.price_subtotal,
                'vat_rate': sum(vat_tax.mapped('amount')) or 15.0,
                'vat_amount': vat_amount,
                'sd_rate': sum(sd_tax.mapped('amount')),
                'sd_amount': sd_amount,
            })

        return mushak


class Mushak63Line(models.Model):
    """Mushak 6.3 Line Items."""

    _name = 'sd.mushak.6.3.line'
    _description = 'Mushak 6.3 Line'

    mushak_id = fields.Many2one(
        'sd.mushak.6.3',
        string='Mushak 6.3',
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
        """Compute VAT amount from taxable value and rate."""
        for line in self:
            line.vat_amount = line.taxable_value * (line.vat_rate / 100)

    @api.depends('taxable_value', 'vat_amount', 'sd_amount')
    def _compute_total(self):
        """Compute line total."""
        for line in self:
            line.total = line.taxable_value + line.vat_amount + line.sd_amount