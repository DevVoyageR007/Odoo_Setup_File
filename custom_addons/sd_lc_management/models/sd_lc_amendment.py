# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LcAmendment(models.Model):
    """Tracks amendments to an existing Letter of Credit."""

    _name = 'sd.lc.amendment'
    _description = 'LC Amendment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Amendment Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    lc_master_id = fields.Many2one(
        'sd.lc.master',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        tracking=True,
    )
    amendment_date = fields.Date(
        string='Amendment Date',
        default=fields.Date.context_today,
        required=True,
    )
    bank_ref = fields.Char(
        string='Bank Reference',
        help='Bank reference number for this amendment',
    )
    bank_confirmation_date = fields.Date(
        string='Bank Confirmation Date',
    )

    # ── Amendment Details ──────────────────────────────────────────
    amendment_type = fields.Selection(
        [
            ('amount', 'Amount Change'),
            ('expiry', 'Expiry Date Extension'),
            ('shipment', 'Shipment Date Extension'),
            ('beneficiary', 'Beneficiary Change'),
            ('terms', 'Terms & Conditions'),
            ('other', 'Other'),
        ],
        string='Amendment Type',
        required=True,
    )
    description = fields.Text(
        string='Description',
        required=True,
    )

    # ── Financial Changes ──────────────────────────────────────────
    original_amount = fields.Monetary(
        string='Original Amount',
        currency_field='currency_id',
        readonly=True,
    )
    new_amount = fields.Monetary(
        string='New Amount',
        currency_field='currency_id',
    )
    amount_difference = fields.Monetary(
        string='Amount Difference',
        currency_field='currency_id',
        compute='_compute_amount_difference',
    )

    # ── Date Changes ───────────────────────────────────────────────
    original_expiry_date = fields.Date(
        string='Original Expiry Date',
        readonly=True,
    )
    new_expiry_date = fields.Date(
        string='New Expiry Date',
    )
    original_shipment_date = fields.Date(
        string='Original Shipment Date',
        readonly=True,
    )
    new_shipment_date = fields.Date(
        string='New Shipment Date',
    )

    # ── Charges ────────────────────────────────────────────────────
    amendment_charges = fields.Monetary(
        string='Amendment Charges',
        currency_field='currency_id',
        default=0.0,
    )

    # ── State ──────────────────────────────────────────────────────
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted to Bank'),
            ('confirmed', 'Bank Confirmed'),
            ('rejected', 'Rejected'),
        ],
        string='Status',
        default='draft',
        tracking=True,
    )

    currency_id = fields.Many2one(
        related='lc_master_id.currency_id',
    )
    company_id = fields.Many2one(
        related='lc_master_id.company_id',
    )
    notes = fields.Html(
        string='Notes',
    )

    # ══════════════════════════════════════════════════════════════
    # Compute Methods
    # ══════════════════════════════════════════════════════════════

    @api.depends('original_amount', 'new_amount')
    def _compute_amount_difference(self):
        """Calculate the difference between original and new amount."""
        for rec in self:
            rec.amount_difference = (rec.new_amount or 0.0) - (
                rec.original_amount or 0.0
            )

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-assign sequence and capture original LC values."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.lc.amendment'
                ) or _('New')
        records = super().create(vals_list)
        for rec in records:
            rec._capture_original_values()
        return records

    def _capture_original_values(self):
        """Store original LC values before amendment is applied."""
        lc = self.lc_master_id
        self.original_amount = lc.lc_amount
        self.original_expiry_date = lc.expiry_date
        self.original_shipment_date = lc.latest_shipment_date

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_submit(self):
        """Submit amendment to bank."""
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('Only draft amendments can be submitted.'))
            rec.state = 'submitted'

    def action_confirm(self):
        """Confirm amendment from bank and apply changes to LC."""
        for rec in self:
            if rec.state != 'submitted':
                raise UserError(
                    _('Only submitted amendments can be confirmed.')
                )
            rec._apply_amendment_to_lc()
            rec.state = 'confirmed'

    def action_reject(self):
        """Reject the amendment."""
        for rec in self:
            if rec.state not in ('draft', 'submitted'):
                raise UserError(
                    _('Cannot reject amendment in current state.')
                )
            rec.state = 'rejected'

    def _apply_amendment_to_lc(self):
        """Apply amendment changes back to the LC master record."""
        lc = self.lc_master_id
        vals = {}
        if self.new_amount and self.amendment_type == 'amount':
            vals['lc_amount'] = self.new_amount
        if self.new_expiry_date and self.amendment_type == 'expiry':
            vals['expiry_date'] = self.new_expiry_date
        if self.new_shipment_date and self.amendment_type == 'shipment':
            vals['latest_shipment_date'] = self.new_shipment_date
        if vals:
            lc.write(vals)