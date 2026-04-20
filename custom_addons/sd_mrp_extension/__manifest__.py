# -*- coding: utf-8 -*-
{
    'name': 'SD Manufacturing Extension',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Manufacturing',
    'summary': 'Manufacturing Extension for Smart Distribution',
    'description': """
        SD Manufacturing Extension Module
        ==================================
        * Enhanced BOM Management with versioning
        * Production Cost Tracking (material, labor, overhead)
        * Batch Production with lot tracking
        * Work Order Management with labor tracking
        * Quality Control Integration
        * Production Schedule Planning
        * Scrap Management with rework
        * Production Reports
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'mrp',
        'mrp_account',
        'stock_account',
    ],
    'data': [
        'security/mrp_security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/mrp_bom_views.xml',
        'views/mrp_production_views.xml',
        'views/production_cost_views.xml',
        'views/production_qc_views.xml',
        'views/production_schedule_views.xml',
        'views/scrap_reason_views.xml',
        'views/menu.xml',
        'reports/production_cost_report.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}