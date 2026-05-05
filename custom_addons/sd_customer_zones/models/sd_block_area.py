# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class BlockArea(models.Model):
    """Block area within a zone for customer grouping."""

    _name = 'sd.block.area'
    _description = 'Block Area'
    _inherit = ['mail.thread']
    _order = 'zone_id, name'

    name = fields.Char(
        string='Block Area Name',
        required=True,
        tracking=True,
    )
    code = fields.Char(
        string='Block Code',
        size=10,
        tracking=True,
    )
    zone_id = fields.Many2one(
        'sd.zone',
        string='Zone',
        required=True,
        ondelete='restrict',
        tracking=True,
    )
    active = fields.Boolean(default=True)
    partner_ids = fields.One2many(
        'res.partner',
        'block_area_id',
        string='Contacts',
    )
    partner_count = fields.Integer(
        compute='_compute_partner_count',
    )

    _sql_constraints = [
        ('name_zone_uniq', 'UNIQUE(name, zone_id)', 'Block area name must be unique per zone!'),
    ]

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
            'domain': [('block_area_id', '=', self.id)],
        }
