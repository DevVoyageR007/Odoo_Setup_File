# -*- coding: utf-8 -*-
from odoo import fields, models


class ResPartner(models.Model):
    """Add block to contacts."""

    _inherit = 'res.partner'

    block_area_id = fields.Many2one(
        'sd.block.area',
        string='Block',
        tracking=True,
    )
