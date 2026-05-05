# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class Zone(models.Model):
    """Geographic zone for customer grouping."""

    _name = 'sd.zone'
    _description = 'Zone'
    _inherit = ['mail.thread']
    _order = 'name'

    name = fields.Char(
        string='Zone Name',
        required=True,
        tracking=True,
    )
    code = fields.Char(
        string='Zone Code',
        size=10,
        tracking=True,
    )
    color = fields.Integer(
        string='Color Index',
        default=0,
    )
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    block_area_ids = fields.One2many(
        'sd.block.area',
        'zone_id',
        string='Block Areas',
    )
    block_area_count = fields.Integer(
        compute='_compute_block_area_count',
    )
    partner_ids = fields.One2many(
        'res.partner',
        'zone_id',
        string='Contacts',
    )
    partner_count = fields.Integer(
        compute='_compute_partner_count',
    )

    _sql_constraints = [
        ('name_uniq', 'UNIQUE(name, company_id)', 'Zone name must be unique per company!'),
        ('code_uniq', 'UNIQUE(code, company_id)', 'Zone code must be unique per company!'),
    ]

    @api.depends('block_area_ids')
    def _compute_block_area_count(self):
        for rec in self:
            rec.block_area_count = len(rec.block_area_ids)

    @api.depends('partner_ids')
    def _compute_partner_count(self):
        for rec in self:
            rec.partner_count = len(rec.partner_ids)

    def action_view_partners(self):
        self.ensure_one()
        return {
            'name': _('Contacts in %s', self.name),
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'view_mode': 'list,form',
            'domain': [('zone_id', '=', self.id)],
        }

    def action_view_block_areas(self):
        self.ensure_one()
        return {
            'name': _('Block Areas in %s', self.name),
            'type': 'ir.actions.act_window',
            'res_model': 'sd.block.area',
            'view_mode': 'list,form',
            'domain': [('zone_id', '=', self.id)],
        }
