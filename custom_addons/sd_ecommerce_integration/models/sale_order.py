# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SaleOrder(models.Model):
    """Extend sale.order with e-commerce integration fields.

    Adds tracking fields for e-commerce platform orders including channel,
    platform order ID, payment method, status, and raw data storage.

    Reference: INT-001 Section 4.3.2 (Order Data Mapping)
    """
    _inherit = 'sale.order'

    ecommerce_channel_id = fields.Many2one(
        'sd.ecommerce.channel',
        string='E-commerce Channel',
        tracking=True,
        index=True,
    )
    ecommerce_platform = fields.Selection([
        ('rokomari', 'Rokomari.com'),
        ('othoba', 'Othoba.com'),
        ('foodpanda', 'Foodpanda'),
        ('chaldal', 'Chaldal.com'),
        ('website', 'Company Website'),
    ], string='Platform', tracking=True, index=True)
    ecommerce_order_id = fields.Char(
        string='Platform Order ID',
        index=True,
        tracking=True,
    )
    ecommerce_status = fields.Char(
        string='E-commerce Status',
        tracking=True,
    )
    ecommerce_payment_method = fields.Char(
        string='Payment Method',
    )
    ecommerce_raw_data = fields.Text(
        string='Raw Order Data',
    )
    ecommerce_updated_at = fields.Datetime(
        string='Platform Updated At',
    )
    is_ecommerce_order = fields.Boolean(
        string='E-commerce Order',
        compute='_compute_is_ecommerce_order',
        store=True,
    )

    @api.depends('ecommerce_channel_id')
    def _compute_is_ecommerce_order(self):
        """Determine if this order originated from an e-commerce platform."""
        for order in self:
            order.is_ecommerce_order = bool(order.ecommerce_channel_id)