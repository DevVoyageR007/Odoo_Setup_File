{
    'name': 'Smart Distribution - Change Request',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Sales',
    'summary': 'Request changes to sale orders and invoices with approval workflow',
    'description': """
        Change request module for sale orders and invoices.
        - Request changes to line items (product, qty, price, discount, taxes)
        - Approval workflow with reason and attachment
        - Automatic journal adjustment for posted invoices (credit note + new draft)
        - Blocked if payment posted or delivery validated
    """,
    'author': 'Smart Distribution',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'sd_sales_return',
        'sale',
        'sale_stock',
        'account',
        'mail',
    ],
    'data': [
        'security/sd_change_request_security.xml',
        'security/ir.model.access.csv',
        'data/sd_change_request_data.xml',
        'wizard/change_request_reject_wizard_views.xml',
        'wizard/change_request_report_wizard_views.xml',
        'reports/change_request_report.xml',
        'views/sd_change_request_views.xml',
        'views/sd_change_request_menu.xml',
        'views/sale_order_views.xml',
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
