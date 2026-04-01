# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LcPayment(models.Model):
    """Payments made against a Letter of Credit."""

    _name = 'sd.lc.payment'
    _description = 'LC Payment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Payment Reference',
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
    payment_date = fields.Date(
        string='Payment Date',
        default=fields.Date.context_today,
        required=True,
        tracking=True,
    )
    payment_type = fields.Selection(
        [
            ('margin', 'Margin Deposit'),
            ('settlement', 'LC Settlement'),
            ('retirement', 'Document Retirement'),
            ('interest', 'Interest Payment'),
            ('charges', 'Bank Charges'),
            ('other', 'Other'),
        ],
        string='Payment Type',
        required=True,
    )
    description = fields.Char(
        string='Description',
    )

    # ── Financial Details ──────────────────────────────────────────
    amount = fields.Monetary(
        string='Amount (LC Currency)',
        currency_field='currency_id',
        required=True,
    )
    amount_company = fields.Monetary(
        string='Amount (Company Currency)',
        currency_field='company_currency_id',
        compute='_compute_amount_company',
        store=True,
    )
    exchange_rate = fields.Float(
        string='Exchange Rate',
        digits=(12, 6),
        default=1.0,
        help='Exchange rate used for this payment',
    )
    exchange_rate_booked = fields.Float(
        string='Booked Exchange Rate',
        digits=(12, 6),
        help='Originally booked exchange rate at LC opening',
    )
    forex_gain_loss = fields.Monetary(
        string='Forex Gain/Loss',
        currency_field='company_currency_id',
        compute='_compute_forex_gain_loss',
        store=True,
        help='Positive = gain, Negative = loss',
    )

    # ── Bank Details ───────────────────────────────────────────────
    bank_reference = fields.Char(
        string='Bank Reference',
    )
    value_date = fields.Date(
        string='Value Date',
    )

    # ── Accounting Integration ─────────────────────────────────────
    account_move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        readonly=True,
    )
    journal_id = fields.Many2one(
        'account.journal',
        string='Payment Journal',
        domain=[('type', 'in', ('bank', 'cash'))],
    )

    # ── State ──────────────────────────────────────────────────────
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('done', 'Done'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        tracking=True,
    )

    currency_id = fields.Many2one(
        related='lc_master_id.currency_id',
    )
    company_currency_id = fields.Many2one(
        string='Company Currency',
        related='lc_master_id.company_id.currency_id',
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

    @api.depends('amount', 'exchange_rate')
    def _compute_amount_company(self):
        """Convert payment amount to company currency."""
        for rec in self:
            rec.amount_company = rec.amount * rec.exchange_rate

    @api.depends(
        'amount', 'exchange_rate', 'exchange_rate_booked'
    )
    def _compute_forex_gain_loss(self):
        """Calculate forex gain/loss between booked and actual rate."""
        for rec in self:
            if rec.exchange_rate_booked and rec.exchange_rate:
                booked_amount = rec.amount * rec.exchange_rate_booked
                actual_amount = rec.amount * rec.exchange_rate
                rec.forex_gain_loss = booked_amount - actual_amount
            else:
                rec.forex_gain_loss = 0.0

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-assign sequence number."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.lc.payment'
                ) or _('New')
        return super().create(vals_list)

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_confirm(self):
        """Confirm the payment."""
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('Only draft payments can be confirmed.'))
            if not rec.exchange_rate or rec.exchange_rate <= 0:
                raise UserError(_('Please set a valid exchange rate.'))
            rec.state = 'confirmed'

    def action_done(self):
        """Mark payment as completed."""
        for rec in self:
            if rec.state != 'confirmed':
                raise UserError(_('Only confirmed payments can be completed.'))
            rec.state = 'done'

    def action_cancel(self):
        """Cancel the payment."""
        for rec in self:
            if rec.state == 'done':
                raise UserError(_('Cannot cancel completed payments.'))
            rec.state = 'cancelled'

    def action_set_to_draft(self):
        """Reset payment to draft."""
        for rec in self:
            if rec.state == 'done':
                raise UserError(_('Cannot reset completed payments.'))
            rec.state = 'draft'