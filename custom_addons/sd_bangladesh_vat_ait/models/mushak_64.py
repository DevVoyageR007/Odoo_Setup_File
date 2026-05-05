# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class Mushak64(models.Model):
    """Mushak 6.4 - VAT Deduction at Source (VDS) as per Bangladesh VAT Act 2012."""

    _name = 'sd.mushak.6.4'
    _description = 'Mushak 6.4 - VAT Deduction at Source'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'deduction_date desc, id desc'

    name = fields.Char(
        string='Challan Number',
        required=True,
        readonly=True,
        copy=False,
        default='New',
    )
    deduction_date = fields.Date(
        string='Deduction Date',
        required=True,
        default=fields.Date.today,
        tracking=True,
    )

    # Vendor
    vendor_id = fields.Many2one(
        'res.partner',
        string='Vendor',
        required=True,
        domain=[('supplier_rank', '>', 0)],
        tracking=True,
    )
    vendor_tin = fields.Char(string='Vendor TIN')
    vendor_address = fields.Text(
        string='Vendor Address',
        compute='_compute_vendor_info',
        store=True,
    )

    # Source Document
    invoice_id = fields.Many2one(
        'account.move',
        string='Vendor Bill',
        domain=[('move_type', '=', 'in_invoice')],
    )

    # Deduction Details
    transaction_type = fields.Selection([
        ('goods', 'Goods'),
        ('services', 'Services'),
    ], string='Transaction Type', required=True, default='goods', tracking=True)

    company_id = fields.Many2one(
        'res.company',
        default=lambda self: self.env.company,
    )
    currency_id = fields.Many2one(
        'res.currency',
        related='company_id.currency_id',
    )

    # Amounts
    base_amount = fields.Monetary(
        string='Base Amount',
        required=True,
        tracking=True,
    )
    vat_rate = fields.Float(
        string='VDS Rate (%)',
        compute='_compute_vds_rate',
        store=True,
    )
    vat_deducted = fields.Monetary(
        string='VAT Deducted',
        compute='_compute_amounts',
        store=True,
    )
    net_payable = fields.Monetary(
        string='Net Payable',
        compute='_compute_amounts',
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
        ('deducted', 'Deducted'),
        ('deposited', 'Deposited to NBR'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate challan number on creation."""
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.mushak.6.4',
                ) or 'New'
        return super().create(vals_list)

    @api.depends('vendor_id')
    def _compute_vendor_info(self):
        """Compute vendor display information."""
        for rec in self:
            rec.vendor_address = (
                rec.vendor_id._display_address() if rec.vendor_id else ''
            )

    @api.depends('transaction_type', 'vendor_tin', 'vendor_id')
    def _compute_vds_rate(self):
        """Compute VDS rate based on transaction type and vendor TIN status."""
        for rec in self:
            has_tin = bool(rec.vendor_tin or (rec.vendor_id and rec.vendor_id.vat))
            if rec.transaction_type == 'goods':
                rec.vat_rate = 15.0
            else:
                rec.vat_rate = 15.0 if has_tin else 15.0

    @api.depends('base_amount', 'vat_rate')
    def _compute_amounts(self):
        """Compute deducted VAT and net payable amounts."""
        for rec in self:
            rec.vat_deducted = rec.base_amount * (rec.vat_rate / 100)
            rec.net_payable = rec.base_amount - rec.vat_deducted

    def action_deduct(self):
        """Confirm the VAT deduction."""
        for rec in self:
            if rec.base_amount <= 0:
                raise UserError(_("Base amount must be positive."))
            if not rec.challan_document:
                raise UserError(_("Please upload the challan document before confirming deduction."))
            rec.state = 'deducted'

    def action_deposit(self):
        """Mark as deposited to NBR."""
        self.state = 'deposited'

    def action_cancel(self):
        """Cancel the Mushak 6.4."""
        self.state = 'cancelled'

    def action_reset_to_draft(self):
        """Reset to draft."""
        self.state = 'draft'