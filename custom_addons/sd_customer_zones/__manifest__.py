# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution Customer Zones',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Sales',
    'summary': 'Customer block management with visual map view',
    'description': """
        Smart Distribution Customer Zones
        ==================================

        Block management for customers:
        * Simple block assignment on contacts
        * Visual card/tile grid view for block browsing
        * Interactive OWL-based block map
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'contacts',
        'mail',
    ],
    'data': [
        'security/sd_customer_zones_security.xml',
        'security/ir.model.access.csv',
        'views/sd_block_area_views.xml',
        'views/sd_res_partner_views.xml',
        'views/sd_customer_zones_action.xml',
        'views/sd_customer_zones_menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_customer_zones/static/src/scss/sd_customer_zones.scss',
            'sd_customer_zones/static/src/components/**/*.js',
            'sd_customer_zones/static/src/components/**/*.xml',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}
