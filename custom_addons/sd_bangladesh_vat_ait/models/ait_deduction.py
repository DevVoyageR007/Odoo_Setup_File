# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class AitDeduction(models.Model):
    """AIT (Advance Income Tax) Deduction at Source for Bangladesh compliance."""

    _name = 'sd.ait.deduction'
    _description = 'AIT Deduction'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'deduction_date desc, id desc'

    name = fields.Char(
        string='Reference',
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
    vendor_tin = fields.Char(
        string='Vendor TIN',
        tracking=True,
    )
    has_tin = fields.Boolean(
        string='Has TIN',
        compute='_compute_has_tin',
        store=True,
    )

    # Source Document
    invoice_id = fields.Many2one(
        'account.move',
        string='Vendor Bill',
        domain=[('move_type', '=', 'in_invoice')],
    )
    transaction_type = fields.Selection([
        ('goods', 'Goods'),
        ('services', 'Services'),
    ], string='Transaction Type', required=True, default='goods', tracking=True)

    # Company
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
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        compute='_compute_ait_rate',
        store=True,
        tracking=True,
    )
    ait_amount = fields.Monetary(
        string='AIT Amount',
        compute='_compute_ait_amount',
        store=True,
    )
    net_payable = fields.Monetary(
        string='Net Payable',
        compute='_compute_ait_amount',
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
        ('paid', 'Paid to NBR'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-generate reference on creation."""
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.ait.deduction',
                ) or 'New'
        return super().create(vals_list)

    @api.depends('vendor_id', 'vendor_tin')
    def _compute_has_tin(self):
        """Determine if vendor has a valid TIN."""
        for rec in self:
            rec.has_tin = bool(rec.vendor_tin or (rec.vendor_id and rec.vendor_id.vat))

    @api.depends('transaction_type', 'has_tin')
    def _compute_ait_rate(self):
        """Compute AIT rate based on transaction type and TIN status.

        Rates as per Bangladesh Income Tax Act:
        - Goods with TIN: 5%
        - Goods without TIN: 7.5%
        - Services with TIN: 7.5%
        - Services without TIN: 10%
        """
        ICP = self.env['ir.config_parameter'].sudo()
        for rec in self:
            if rec.transaction_type == 'goods':
                if rec.has_tin:
                    rec.ait_rate = float(ICP.get_param('sd_ait.goods_with_tin', '0.05')) * 100
                else:
                    rec.ait_rate = float(ICP.get_param('sd_ait.goods_without_tin', '0.075')) * 100
            else:
                if rec.has_tin:
                    rec.ait_rate = float(ICP.get_param('sd_ait.services_with_tin', '0.075')) * 100
                else:
                    rec.ait_rate = float(ICP.get_param('sd_ait.services_without_tin', '0.10')) * 100

    @api.depends('base_amount', 'ait_rate')
    def _compute_ait_amount(self):
        """Compute AIT deduction amount and net payable."""
        for rec in self:
            rec.ait_amount = rec.base_amount * (rec.ait_rate / 100)
            rec.net_payable = rec.base_amount - rec.ait_amount

    def action_deduct(self):
        """Confirm the AIT deduction."""
        for rec in self:
            if rec.base_amount <= 0:
                raise UserError(_("Base amount must be positive."))
            if not rec.challan_document:
                raise UserError(_("Please upload the challan document before confirming deduction."))
            rec.state = 'deducted'

    def action_pay_to_nbr(self):
        """Mark AIT as paid to NBR."""
        self.state = 'paid'

    def action_cancel(self):
        """Cancel the AIT deduction."""
        self.state = 'cancelled'

    def action_reset_to_draft(self):
        """Reset to draft."""
        self.state = 'draft'