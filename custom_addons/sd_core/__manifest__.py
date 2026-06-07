# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution Core',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Core',
    'summary': 'Core module for Smart Distribution ERP',
    'description': """
        Smart Distribution Core Module
        ==============================

        This module provides the foundation for all Smart Distribution
        custom modules including:

        * Base model mixins (Audit, Approval, Currency, Sequence)
        * Utility functions (Date, Number, Validation)
        * System parameter helpers
        * Abstract base classes for documents
        * Security group foundation
        * Common UI components

        This module is required by all other SD modules.
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'mail',
        'web',
        'uom',
        'stock',
        'purchase_stock',
    ],
    'data': [
        'security/sd_core_security.xml',
        'security/ir.model.access.csv',
        'data/ir_config_parameter.xml',
        # Phase 5: Master Data Configuration (disabled — client will enter their own data)
        # 'data/res_partner_category.xml',
        # 'data/product_category.xml',
        # 'data/product_attribute.xml',
        # 'data/uom_uom.xml',
        # 'data/product_pricelist.xml',
        # 'data/product_product.xml',
        # 'data/res_partner.xml',
        'views/res_config_settings_views.xml',
    ],
    'demo': [
        # 'data/res_users_demo.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_core/static/src/scss/sd_core.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}