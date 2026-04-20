# -*- coding: utf-8 -*-

from odoo import fields, models


class ScrapReason(models.Model):
    """Scrap Reason Master for categorizing production scrap."""
    _name = 'sd.scrap.reason'
    _description = 'Scrap Reason'

    name = fields.Char(string='Reason', required=True)
    code = fields.Char(string='Code')
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)