# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution E-commerce Integration',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Sales',
    'summary': 'Bangladesh e-commerce platform integration (Rokomari, Othoba, Foodpanda, Chaldal)',
    'description': """
        Smart Distribution E-commerce Integration Module
        ================================================

        Multi-platform e-commerce integration for Bangladesh market:

        * Rokomari.com - API Key authentication
        * Othoba.com - Seller Token authentication
        * Foodpanda - OAuth 2.0 authentication
        * Chaldal.com - Vendor API authentication
        * Company Website - Odoo native integration

        Key Features:
        - Bidirectional product sync (push products, prices, stock)
        - Order import from all platforms with standardized format
        - Real-time inventory sync with stock buffer (prevent overselling)
        - Order status update push to platforms
        - Webhook support for instant order notifications
        - Automated scheduled sync (15-30 minute intervals)
        - Sync logging and monitoring dashboard

        Dependencies:
        - sd_core: Base functionality
        - sale: Sales order management
        - stock: Inventory management
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'sale',
        'stock',
        'mail',
    ],
    'data': [
        'security/ecommerce_security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/cron_data.xml',
        'data/config_parameter_data.xml',
        'data/platform_config_data.xml',
        'views/ecommerce_channel_views.xml',
        'views/ecommerce_product_mapping_views.xml',
        'views/ecommerce_sync_log_views.xml',
        'views/sale_order_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}