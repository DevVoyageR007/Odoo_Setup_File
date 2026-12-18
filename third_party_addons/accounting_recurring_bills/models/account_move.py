from odoo import models, fields, api, _
import logging

_logger = logging.getLogger(__name__)


class AccountMove(models.Model):
    _inherit = 'account.move'

    is_recurring_bill = fields.Boolean(string='Recurring Bill', default=False)
    last_amount = fields.Monetary(string='Last Amount', compute='_compute_last_amount', store=True)
    variation_amount = fields.Monetary(string='Variation Amount', compute='_compute_variation_amount', store=False)
    is_duplicate_bill = fields.Boolean(string="Duplicate Bill", compute="_compute_is_duplicate_bill", store=False)

    @api.depends('partner_id', 'amount_total', 'invoice_date', 'move_type')
    def _compute_is_duplicate_bill(self):
        for record in self:
            is_duplicate = False
            if record.move_type == 'in_invoice':  # Vendor Bill
                duplicate = self.search([
                    ('id', '!=', record.id),
                    ('partner_id', '=', record.partner_id.id),
                    ('amount_total', '=', record.amount_total),
                    ('invoice_date', '=', record.invoice_date),
                    ('move_type', '=', 'in_invoice'),
                    ('state', '!=', 'cancel')
                ], limit=1)
                is_duplicate = bool(duplicate)
            record.is_duplicate_bill = is_duplicate


    @api.depends('partner_id', 'amount_total')
    def _compute_last_amount(self):
        for rec in self:
            rec.last_amount = 0.0
            if rec.partner_id and rec.id and isinstance(rec.id, int):
                last = self.env['account.move'].search([
                    ('partner_id', '=', rec.partner_id.id),
                    ('move_type', '=', 'in_invoice'),
                    ('id', '!=', rec.id)
                ], order='invoice_date desc', limit=1)
                rec.last_amount = last.amount_total if last else 0.0


    @api.depends('amount_total', 'last_amount')
    def _compute_variation_amount(self):
        for rec in self:
            rec.variation_amount = 0.0
            if rec.last_amount or rec.amount_total:
                rec.variation_amount = rec.amount_total - (rec.last_amount or 0.0)

            # Only check recurring if record is saved and partner exists
            if rec.partner_id and rec.id and isinstance(rec.id, int):
                rec.is_recurring_bill = bool(self.env['account.move'].search([
                    ('partner_id', '=', rec.partner_id.id),
                    ('move_type', '=', 'in_invoice'),
                    ('id', '!=', rec.id)
                ], limit=1))
            else:
                rec.is_recurring_bill = False


    def action_confirm_post(self):
        # Simple confirm flow used by UI button
        for rec in self:
            rec.message_post(body=_("Recurring bill detected from %s.") % rec.partner_id.name)
            if rec.variation_amount and abs(rec.variation_amount) > 0:
                rec.message_post(body=_("%s variation from last month.") % (rec.variation_amount,))
            rec.action_post()
