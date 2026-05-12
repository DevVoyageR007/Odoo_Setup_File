# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution - Sales Return',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Sales',
    'summary': 'Sales return workflow with approval, stock return, and credit note',
    'author': 'Unisoft Systems Ltd',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'sale',
        'sale_stock',
        'stock',
        'stock_account',
        'account',
        'mail',
    ],
    'data': [
        'security/sd_sales_return_security.xml',
        'security/ir.model.access.csv',
        'data/sales_return_data.xml',
        'wizard/sales_return_reject_wizard_views.xml',
        'wizard/sales_return_report_wizard_views.xml',
        'reports/sales_return_report.xml',
        'views/sales_return_views.xml',
        'views/sales_return_action.xml',
        'views/sales_return_menu.xml',
        'views/sale_order_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_sales_return/static/src/components/**/*.js',
            'sd_sales_return/static/src/**/*.xml',
        ],
    },
    'installable': True,
    'application': True,
}
