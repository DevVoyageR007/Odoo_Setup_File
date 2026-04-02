# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class CreditPolicy(models.Model):
    """Credit Control Policy defining follow-up levels for overdue invoices."""

    _name = 'sd.credit.policy'
    _description = 'Credit Control Policy'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    name = fields.Char(
        string='Policy Name',
        required=True,
        tracking=True,
    )
    active = fields.Boolean(
        default=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    line_ids = fields.One2many(
        'sd.credit.policy.line',
        'policy_id',
        string='Follow-up Levels',
    )
    partner_ids = fields.One2many(
        'res.partner',
        'credit_policy_id',
        string='Partners',
    )
    partner_count = fields.Integer(
        compute='_compute_partner_count',
    )

    def _compute_partner_count(self):
        """Count partners using this policy."""
        for rec in self:
            rec.partner_count = self.env['res.partner'].search_count([
                ('credit_policy_id', '=', rec.id),
            ])

    def action_view_partners(self):
        """Open partners using this policy."""
        self.ensure_one()
        return {
            'name': _('Partners'),
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'list,form',
            'domain': [('credit_policy_id', '=', self.id)],
        }