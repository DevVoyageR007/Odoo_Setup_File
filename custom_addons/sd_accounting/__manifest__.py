# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution - Accounting Foundation',
    'version': '19.0.1.0.0',
    'summary': 'Bangladesh Chart of Accounts and Financial Foundation',
    'description': """
Smart Distribution Accounting Foundation Module
==============================================

This module provides the Bangladesh-compliant Chart of Accounts and 
financial foundation for Smart Distribution ERP.

Key Features:
-------------
- Complete Bangladesh Chart of Accounts (82 accounts)
- Account groups for Balance Sheet and P&L reporting
- Fiscal year configuration (July-June)
- Accounting journals setup
- Tax account integration for VAT/AIT

Account Structure:
------------------
- Assets (1000-1999)
- Liabilities (2000-2999)
- Equity (3000-3999)
- Revenue (4000-4999)
- Cost of Goods Sold (5000-5999)
- Expenses (6000-6999)

Dependencies:
-------------
- sd_core (Foundation module)
- account (Odoo Accounting)
- base (Odoo Base)
    """,
    'author': 'Unisoft Solutions Ltd',
    'website': 'https://unisoftltd.com',
    'license': 'LGPL-3',
    'category': 'Accounting/Localisation',
    'depends': [
        'sd_core',
        'account',
    ],
    'data': [
        'security/sd_accounting_security.xml',
        'security/ir.model.access.csv',
        'data/account_group.xml',
        'data/account_account.xml',
        'data/account_journal.xml',
        'data/account_payment_method_line.xml',
        'data/res_company.xml',
        'views/res_config_settings_views.xml',
        'menu.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'external_dependencies': {
        'python': [],
    },
}