# -*- coding: utf-8 -*-
{
    'name': 'Recurring Vendor Bill Alerts',
    'version': '19.1',
    'category': 'Accounting',
    'summary': 'This feature helps businesses avoid paying the same vendor bill twice.Odoo automatically '
               'detects recurring bills from the same vendor and matches them against previous records.'
               'If there is a duplicate or unexpected variation in the bill amount, the system alerts the accountant. '
               'This saves time, avoids errors, and ensures payment accuracy.',
    'description': """The Recurring Vendor Bill Detection & Smart Alerts feature in Odoo ensures that no vendor bill 
    is paid twice by mistake. It automatically detects recurring bills and warns you if there is a duplicate or an 
    unusual change in the amount. This keeps your accounting records accurate and saves your business from costly errors.
    Whether it’s monthly rent, a software subscription, or a utility bill — Odoo makes sure you only pay what’s necessary. """,
    'author': 'AppsComp Widgets Pvt Ltd',
    'company': 'AppsComp Widgets Pvt Ltd',
    'website': 'https://www.appscomp.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.png'],
    'depends': ['account', 'mail'],
    'data': ['views/account_move_views.xml', 'data/recurring_bill_cron.xml'],
     'installable': True,
    'application': True,
    'auto_install': False,
}
