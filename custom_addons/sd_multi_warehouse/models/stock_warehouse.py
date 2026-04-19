# -*- coding: utf-8 -*-
"""
Stock Warehouse Extension for Multi-Warehouse Module
"""
from odoo import api, fields, models


class StockWarehouse(models.Model):
    """
    Extend stock.warehouse to add multi-warehouse related fields.
    """
    _inherit = 'stock.warehouse'

    low_stock_threshold_global = fields.Float(
        string='Global Low Stock Threshold (%)',
        default=10.0,
        help='Default low stock threshold percentage (0-100) applied to all products.',
    )

    near_expiry_days = fields.Integer(
        string='Near Expiry Warning Days',
        default=30,
        help='Number of days before expiry to trigger warnings',
    )

    responsible_user_id = fields.Many2one(
        'res.users',
        string='Warehouse Manager',
        help='Primary user responsible for this warehouse',
    )

    is_active_for_sd = fields.Boolean(
        string='Active for Smart Distribution',
        default=True,
        help='Enable this warehouse for Smart Distribution features',
    )

    allow_inter_wh_transfer = fields.Boolean(
        string='Allow Inter-Warehouse Transfer',
        default=True,
        help='Allow stock transfers from/to this warehouse',
    )
