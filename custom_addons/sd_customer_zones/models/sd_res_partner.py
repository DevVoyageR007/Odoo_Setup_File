# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ResPartner(models.Model):
    """Add zone and block area to contacts."""

    _inherit = 'res.partner'

    zone_id = fields.Many2one(
        'sd.zone',
        string='Zone',
        tracking=True,
    )
    block_area_id = fields.Many2one(
        'sd.block.area',
        string='Block Area',
        domain="[('zone_id', '=', zone_id)]",
        tracking=True,
    )

    @api.onchange('zone_id')
    def _onchange_zone_id(self):
        """Clear block area when zone changes."""
        if self.block_area_id and self.block_area_id.zone_id != self.zone_id:
            self.block_area_id = False
