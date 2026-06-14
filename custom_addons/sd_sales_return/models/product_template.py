from odoo import api, fields, models, _


class ProductTemplate(models.Model):
    """Modify Reference field of Product Template"""
    _inherit = 'product.template'

    default_code = fields.Char(string="Product Code")