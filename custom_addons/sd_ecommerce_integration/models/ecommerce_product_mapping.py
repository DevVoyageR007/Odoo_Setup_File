# -*- coding: utf-8 -*-
from odoo import api, fields, models


class EcommerceProductMapping(models.Model):
    """Product mapping between Odoo products and e-commerce platform items.

    Maps Odoo products to their corresponding SKUs, names, categories, and
    prices on each e-commerce platform. Tracks sync status and timing.

    Reference: INT-001 Section 4.2 (Product Mapping)
    """
    _name = 'sd.ecommerce.product.mapping'
    _description = 'E-commerce Product Mapping'
    _order = 'channel_id, platform_sku'
    _rec_name = 'platform_sku'

    channel_id = fields.Many2one(
        'sd.ecommerce.channel',
        string='Channel',
        required=True,
        ondelete='cascade',
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        ondelete='cascade',
    )
    product_template_id = fields.Many2one(
        'product.template',
        string='Product Template',
        related='product_id.product_tmpl_id',
        store=True,
    )

    # Platform-specific fields
    platform_sku = fields.Char(
        string='Platform SKU',
        required=True,
        help='Product SKU on the e-commerce platform.',
    )
    platform_name = fields.Char(
        string='Platform Name',
        help='Product name on the platform (if different from Odoo).',
    )
    platform_category = fields.Char(
        string='Platform Category',
        help='Product category on the platform.',
    )
    platform_price = fields.Float(
        string='Platform Price',
        digits='Product Price',
        help='Selling price on the platform.',
    )
    platform_url = fields.Char(
        string='Platform URL',
        help='Direct URL to the product on the platform.',
    )

    # Sync settings
    sync_price = fields.Boolean(
        string='Sync Price',
        default=True,
        help='Include this product in price sync operations.',
    )
    sync_stock = fields.Boolean(
        string='Sync Stock',
        default=True,
        help='Include this product in stock sync operations.',
    )

    # Sync tracking
    sync_status = fields.Selection([
        ('pending', 'Pending'),
        ('synced', 'Synced'),
        ('error', 'Error'),
    ], string='Sync Status', default='pending')
    last_sync = fields.Datetime(
        string='Last Sync',
        readonly=True,
    )
    sync_error = fields.Text(
        string='Last Sync Error',
        readonly=True,
    )

    # Computed
    odoo_sku = fields.Char(
        string='Odoo SKU',
        related='product_id.default_code',
        store=True,
    )
    odoo_price = fields.Float(
        string='Odoo Price',
        related='product_id.list_price',
    )
    odoo_stock = fields.Float(
        string='Odoo Stock',
        related='product_id.qty_available',
    )
    platform = fields.Selection(
        related='channel_id.platform',
        string='Platform',
        store=True,
    )
    active = fields.Boolean(
        default=True,
    )

    _sql_constraints = [
        (
            'unique_channel_platform_sku',
            'UNIQUE(channel_id, platform_sku)',
            'Platform SKU must be unique per channel!',
        ),
        (
            'unique_channel_product',
            'UNIQUE(channel_id, product_id)',
            'Product must be unique per channel!',
        ),
    ]