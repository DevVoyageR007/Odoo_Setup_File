# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class BlockArea(models.Model):
    """Block for customer grouping."""

    _name = 'sd.block.area'
    _description = 'Block'
    _inherit = ['mail.thread']
    _order = 'name'

    name = fields.Char(
        string='Block Name',
        required=True,
        tracking=True,
    )
    code = fields.Char(
        string='Block Code',
        size=10,
        tracking=True,
    )
    block_sales_person = fields.Many2many(
        'res.users',
        relation='sd_block_area_sales_person_rel',
        column1='block_area_id',
        column2='user_id',
        string='Block Sale Person',
        domain=[('share', '=', False)],
        tracking=True,
    )

    block_incharge = fields.Many2many(
        'res.users',
        relation='sd_block_area_incharge_rel',
        column1='block_area_id',
        column2='user_id',
        string='Block Incharge',
        domain=[('share', '=', False)],
        tracking=True,
    )
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    partner_ids = fields.One2many(
        'res.partner',
        'block_area_id',
        string='Contacts',
    )
    partner_count = fields.Integer(
        compute='_compute_partner_count',
    )

    _sql_constraints = [
        ('name_uniq', 'UNIQUE(name, company_id)', 'Block name must be unique per company!'),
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
