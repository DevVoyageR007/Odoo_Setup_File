# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LcBankCharge(models.Model):
    """Bank charges associated with a Letter of Credit."""

    _name = 'sd.lc.bank.charge'
    _description = 'LC Bank Charge'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Charge Reference',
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
    charge_date = fields.Date(
        string='Charge Date',
        default=fields.Date.context_today,
        required=True,
    )
    charge_type = fields.Selection(
        [
            ('opening', 'LC Opening Fee'),
            ('amendment', 'Amendment Fee'),
            ('advising', 'Advising Fee'),
            ('confirmation', 'Confirmation Fee'),
            ('negotiation', 'Negotiation Fee'),
            ('payment', 'Payment Fee'),
            ('telex', 'Telex/SWIFT Fee'),
            ('courier', 'Courier Fee'),
            ('stamp', 'Stamp Duty'),
            ('other', 'Other'),
        ],
        string='Charge Type',
        required=True,
    )
    description = fields.Char(
        string='Description',
    )

    # ── Financial ──────────────────────────────────────────────────
    amount = fields.Monetary(
        string='Amount',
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
    )

    # ── Accounting Integration ─────────────────────────────────────
    account_move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        readonly=True,
    )
    expense_account_id = fields.Many2one(
        'account.account',
        string='Expense Account',
        domain=[('account_type', '=', 'expense')],
    )

    # ── State ──────────────────────────────────────────────────────
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('invoiced', 'Invoiced'),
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
        """Convert charge amount to company currency."""
        for rec in self:
            rec.amount_company = rec.amount * rec.exchange_rate

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-assign sequence number."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.lc.bank.charge'
                ) or _('New')
        return super().create(vals_list)

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_confirm(self):
        """Confirm the bank charge."""
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('Only draft charges can be confirmed.'))
            rec.state = 'confirmed'

    def action_set_to_draft(self):
        """Reset charge to draft."""
        for rec in self:
            if rec.state == 'invoiced':
                raise UserError(_('Cannot reset invoiced charges.'))
            rec.state = 'draft'