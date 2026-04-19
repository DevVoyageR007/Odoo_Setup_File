# -*- coding: utf-8 -*-
"""
Product Product Extension for Multi-Warehouse Module
"""
from odoo import fields, models


class ProductProduct(models.Model):
    """
    Extend product.product to add reordering fields.
    """
    _inherit = 'product.product'

    reordering_min_qty = fields.Float(
        string='Minimum Reorder Quantity',
        default=0.0,
        help='Minimum stock quantity threshold for reorder alerts',
    )