# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution - Bangladesh VAT/AIT Compliance',
    'version': '19.0.1.0.0',
    'summary': 'Bangladesh VAT Act 2012 compliance with Mushak forms and AIT management',
    'description': """
Smart Distribution Bangladesh VAT/AIT Compliance Module
========================================================

Implements Bangladesh VAT Act 2012 compliance including Mushak forms
and Advance Income Tax (AIT) deduction management.

Key Features:
-------------
- Tax Configuration (VAT 15%, AIT rates)
- Mushak 6.3 - Sales VAT Challan
- Mushak 6.4 - VAT Deduction at Source (VDS)
- Mushak 6.5 - VAT Credit Note
- AIT Calculation Engine (goods/services, TIN-based rates)
- Automated challan numbering
- NBR submission reports (QWeb)
- Tax reconciliation

Bangladesh Tax Rates:
---------------------
- VAT Standard: 15%
- VAT Zero-Rated: 0% (exports)
- AIT Goods (TIN): 5%
- AIT Goods (No TIN): 7.5%
- AIT Services (TIN): 7.5%
- AIT Services (No TIN): 10%

Dependencies:
-------------
- sd_core (Foundation module)
- sd_accounting (Chart of Accounts)
- account (Odoo Accounting)
    """,
    'author': 'Unisoft Solutions Ltd',
    'website': 'https://unisoftltd.com',
    'license': 'LGPL-3',
    'category': 'Accounting/Localisation',
    'depends': [
        'sd_core',
        'sd_accounting',
        'account',
    ],
    'data': [
        'security/sd_bangladesh_vat_ait_security.xml',
        'security/ir.model.access.csv',
        'data/sequences.xml',
        'data/ir_config_parameter.xml',
        'views/tax_config_views.xml',
        'views/mushak_63_views.xml',
        'views/mushak_64_views.xml',
        'views/mushak_65_views.xml',
        'views/ait_deduction_views.xml',
        'reports/mushak_63_report.xml',
        'reports/mushak_64_report.xml',
        'reports/report_templates.xml',
        'reports/report_wizard_views.xml',
        'views/menu.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'external_dependencies': {
        'python': [],
    },
}