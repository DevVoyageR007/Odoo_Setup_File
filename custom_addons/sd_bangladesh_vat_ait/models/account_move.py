# -*- coding: utf-8 -*-
from odoo import api, fields, models


class AccountMove(models.Model):
    """Extend account.move with Mushak challan generation capability."""

    _inherit = 'account.move'

    mushak_63_id = fields.Many2one(
        'sd.mushak.6.3',
        string='Mushak 6.3',
        copy=False,
        help='Linked Mushak 6.3 challan for this invoice.',
    )
    ait_deduction_ids = fields.One2many(
        'sd.ait.deduction',
        'invoice_id',
        string='AIT Deductions',
    )
    ait_total_deducted = fields.Monetary(
        string='Total AIT Deducted',
        compute='_compute_ait_total',
        currency_field='currency_id',
    )

    def _compute_ait_total(self):
        """Compute total AIT deducted from linked deductions."""
        for rec in self:
            deducted = rec.ait_deduction_ids.filtered(
                lambda d: d.state in ('deducted', 'paid')
            )
            rec.ait_total_deducted = sum(deducted.mapped('ait_amount'))

    def action_create_mushak_63(self):
        """Create Mushak 6.3 challan from this invoice."""
        self.ensure_one()
        if self.mushak_63_id:
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'sd.mushak.6.3',
                'res_id': self.mushak_63_id.id,
                'view_mode': 'form',
                'target': 'current',
            }
        mushak = self.env['sd.mushak.6.3'].create_from_invoice(self)
        self.mushak_63_id = mushak.id
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sd.mushak.6.3',
            'res_id': mushak.id,
            'view_mode': 'form',
            'target': 'current',
        }