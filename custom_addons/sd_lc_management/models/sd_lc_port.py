# -*- coding: utf-8 -*-
from odoo import fields, models


class LcPort(models.Model):
    """Master data for shipping ports used in LC shipments."""

    _name = 'sd.lc.port'
    _description = 'LC Port'
    _order = 'name'

    name = fields.Char(
        string='Port Name',
        required=True,
        help='Full name of the port (e.g., Chittagong, Shanghai)',
    )
    code = fields.Char(
        string='Port Code',
        required=True,
        help='UN/LOCODE or custom port code (e.g., BDCGP, CNSHA)',
    )
    country_id = fields.Many2one(
        'res.country',
        string='Country',
        required=True,
    )
    port_type = fields.Selection(
        [
            ('sea', 'Sea Port'),
            ('air', 'Air Port'),
            ('land', 'Land Port'),
            ('river', 'River Port'),
        ],
        string='Port Type',
        default='sea',
        required=True,
    )
    city = fields.Char(
        string='City',
    )
    is_loading = fields.Boolean(
        string='Loading Port',
        default=True,
        help='Can be used as a loading port',
    )
    is_discharge = fields.Boolean(
        string='Discharge Port',
        default=True,
        help='Can be used as a discharge port',
    )
    description = fields.Text(
        string='Description',
    )
    active = fields.Boolean(
        default=True,
    )

    _sql_constraints = [
        ('code_uniq', 'UNIQUE(code)', 'Port code must be unique!'),
    ]