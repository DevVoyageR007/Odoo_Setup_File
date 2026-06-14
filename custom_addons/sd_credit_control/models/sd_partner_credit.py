# -*- coding: utf-8 -*-
from datetime import datetime, timedelta

from odoo import api, fields, models


class ResPartner(models.Model):
    """Extend partner with credit scoring, aging analysis, and policy assignment."""

    _inherit = 'res.partner'

    credit_policy_id = fields.Many2one(
        'sd.credit.policy',
        string='Credit Policy',
        tracking=True,
        help='Credit control policy assigned to this partner',
    )
    credit_hold = fields.Boolean(
        string='Credit Hold',
        default=False,
        tracking=True,
        help='Block all sales orders for this partner',
    )
    payment_score = fields.Integer(
        string='Payment Score',
        compute='_compute_payment_score',
        store=True,
        help='Score 0-100 based on payment history. Higher is better.',
    )
    risk_category = fields.Selection(
        [
            ('low', 'Low Risk'),
            ('medium', 'Medium Risk'),
            ('high', 'High Risk'),
            ('blocked', 'Blocked'),
        ],
        string='Risk Category',
        compute='_compute_payment_score',
        store=True,
    )
    pending_so_amount = fields.Monetary(
        string='Pending SO Amount',
        compute='_compute_pending_so_amount',
        currency_field='currency_id',
        help='Total amount of confirmed SOs not yet fully invoiced.',
    )
    total_credit_exposure = fields.Monetary(
        string='Total Credit Exposure',
        compute='_compute_pending_so_amount',
        currency_field='currency_id',
        help='Outstanding receivables + pending SO value.',
    )

    # ── Aging Buckets ──────────────────────────────────────────────
    aging_0_30 = fields.Monetary(
        string='0-30 Days',
        compute='_compute_aging',
        currency_field='currency_id',
    )
    aging_31_60 = fields.Monetary(
        string='31-60 Days',
        compute='_compute_aging',
        currency_field='currency_id',
    )
    aging_61_90 = fields.Monetary(
        string='61-90 Days',
        compute='_compute_aging',
        currency_field='currency_id',
    )
    aging_90_plus = fields.Monetary(
        string='90+ Days',
        compute='_compute_aging',
        currency_field='currency_id',
    )
    aging_total_overdue = fields.Monetary(
        string='Total Overdue',
        compute='_compute_aging',
        search='_search_aging_total_overdue',
        currency_field='currency_id',
    )

    @api.depends('sale_order_ids.state', 'sale_order_ids.amount_total',
                 'sale_order_ids.invoice_status')
    def _compute_pending_so_amount(self):
        """Calculate pending SO amount and total credit exposure."""
        for partner in self:
            pending = sum(
                so.amount_total
                for so in partner.sale_order_ids
                if so.state == 'sale' and so.invoice_status != 'invoiced'
            )
            partner.pending_so_amount = pending
            partner.total_credit_exposure = partner.credit + pending

    @api.depends('invoice_ids.payment_state', 'invoice_ids.invoice_date_due')
    def _compute_payment_score(self):
        """Compute payment behavior score (0-100) and risk category."""
        for partner in self:
            paid_invoices = partner.invoice_ids.filtered(
                lambda i: i.move_type == 'out_invoice'
                and i.payment_state == 'paid'
                and i.state == 'posted'
            )
            if not paid_invoices:
                partner.payment_score = 50
                partner.risk_category = 'blocked' if partner.credit_hold else 'medium'
                continue

            total_days_late = 0
            count = 0
            for inv in paid_invoices:
                if inv.invoice_date_due:
                    payment_lines = inv.line_ids.filtered(
                        lambda l: l.account_id.account_type == 'asset_receivable'
                        and l.reconciled
                    )
                    payment_dates = payment_lines.mapped('date')
                    last_payment = max(payment_dates) if payment_dates else False
                    if last_payment:
                        days_late = (last_payment - inv.invoice_date_due).days
                        total_days_late += max(0, days_late)
                        count += 1

            avg_days = total_days_late / count if count else 0

            if avg_days <= 0:
                partner.payment_score = 100
            elif avg_days <= 15:
                partner.payment_score = 80
            elif avg_days <= 30:
                partner.payment_score = 60
            elif avg_days <= 60:
                partner.payment_score = 40
            else:
                partner.payment_score = 20

            if partner.credit_hold:
                partner.risk_category = 'blocked'
            elif partner.payment_score >= 70:
                partner.risk_category = 'low'
            elif partner.payment_score >= 40:
                partner.risk_category = 'medium'
            else:
                partner.risk_category = 'high'

    def _compute_aging(self):
        """Calculate aging buckets for overdue receivables."""
        today = fields.Date.context_today(self)
        for partner in self:
            domain = [
                ('partner_id', '=', partner.id),
                ('parent_state', '=', 'posted'),
                ('account_type', '=', 'asset_receivable'),
                ('reconciled', '=', False),
            ]
            lines = self.env['account.move.line'].search(domain)
            bucket_0_30 = 0.0
            bucket_31_60 = 0.0
            bucket_61_90 = 0.0
            bucket_90_plus = 0.0
            for line in lines:
                due_date = line.date_maturity or line.date
                if due_date and due_date < today:
                    overdue_days = (today - due_date).days
                    amount = line.amount_residual_currency or line.amount_residual
                    if overdue_days <= 30:
                        bucket_0_30 += amount
                    elif overdue_days <= 60:
                        bucket_31_60 += amount
                    elif overdue_days <= 90:
                        bucket_61_90 += amount
                    else:
                        bucket_90_plus += amount
            partner.aging_0_30 = bucket_0_30
            partner.aging_31_60 = bucket_31_60
            partner.aging_61_90 = bucket_61_90
            partner.aging_90_plus = bucket_90_plus
            partner.aging_total_overdue = (
                bucket_0_30 + bucket_31_60 + bucket_61_90 + bucket_90_plus
            )

    def _search_aging_total_overdue(self, operator, value):
        """Search partners with overdue receivable balances."""
        today = fields.Date.context_today(self)
        domain = [
            ('parent_state', '=', 'posted'),
            ('account_type', '=', 'asset_receivable'),
            ('reconciled', '=', False),
            '|',
            ('date_maturity', '!=', False),
            ('date', '!=', False),
        ]
        overdue_lines = self.env['account.move.line'].search(domain)
        partner_ids = set()
        for line in overdue_lines:
            due_date = line.date_maturity or line.date
            if due_date and due_date < today:
                amount = line.amount_residual_currency or line.amount_residual
                if amount > 0:
                    partner_ids.add(line.partner_id.id)
        return [('id', 'in', list(partner_ids))]

    def action_credit_hold(self):
        """Place partner on credit hold."""
        for rec in self:
            rec.credit_hold = True
            rec.message_post(
                body='Partner placed on <b>Credit Hold</b>.',
            )

    def action_release_credit_hold(self):
        """Release partner from credit hold."""
        for rec in self:
            rec.credit_hold = False
            rec.message_post(
                body='Credit Hold <b>released</b>.',
            )

    def action_send_overdue_reminder(self):
        """Send overdue payment reminder email to partner."""
        self.ensure_one()
        if not self.aging_total_overdue:
            return
        template = self.env.ref(
            'sd_credit_control.email_template_overdue_reminder',
            raise_if_not_found=False,
        )
        if template:
            template.send_mail(self.id, force_send=True)
            self.message_post(body='Overdue payment reminder sent via email.')