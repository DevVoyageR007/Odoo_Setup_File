# -*- coding: utf-8 -*-
from odoo import fields, models, api


class ResPartner(models.Model):
    """Add block to contacts."""

    _inherit = 'res.partner'

    block_area_id = fields.Many2one(
        'sd.block.area',
        string='Block',
        tracking=True,
    )
    customer_type = fields.Char(
        string='Customer Type',
        tracking=True,
    )
    block_incharge_ids = fields.Many2many(
        'res.users',
        compute='_compute_block_incharge_ids',
    )
    block_salesperson_ids = fields.Many2many(
        'res.users',
        compute='_compute_block_salesperson_ids',
    )
    incharge = fields.Many2one(
        'res.users',
        string='Incharge',
    )
    division = fields.Char(
        string='Division',
    )

    @api.depends('block_area_id', 'block_area_id.block_incharge')
    def _compute_block_incharge_ids(self):
        for partner in self:
            partner.block_incharge_ids = partner.block_area_id.block_incharge

    @api.depends('block_area_id', 'block_area_id.block_sales_person')
    def _compute_block_salesperson_ids(self):
        for partner in self:
            partner.block_salesperson_ids = partner.block_area_id.block_sales_person

    @api.onchange('block_area_id')
    def _onchange_block_area_id(self):
        if not self.block_area_id or self.incharge not in self.block_area_id.block_incharge or self.user_id not in self.block_area_id.block_sales_person:
            self.incharge = False
            self.user_id = False


