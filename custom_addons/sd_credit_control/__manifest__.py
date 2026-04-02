# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution Credit Control',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Credit',
    'summary': 'Credit control, partner credit limits, and risk management',
    'description': """
        Smart Distribution Credit Control
        ==================================

        Comprehensive credit management for distribution operations:

        * Credit policy configuration with follow-up levels
        * Partner credit limits with risk exposure tracking
        * Sales order credit check on confirmation
        * Multi-level approval for credit exceptions
        * Payment behavior scoring and risk categorization
        * Aging analysis (30/60/90/90+ days)
        * Automated payment reminders via email
        * Credit control dashboard
        * Bangladesh BDT-specific defaults
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'account_financial_risk',
        'sale',
        'account',
        'mail',
    ],
    'data': [
        'security/sd_credit_control_security.xml',
        'security/ir.model.access.csv',
        'data/sd_credit_control_data.xml',
        'data/sd_credit_policy_data.xml',
        'data/sd_credit_cron.xml',
        'views/sd_credit_policy_views.xml',
        'views/sd_partner_credit_views.xml',
        'views/sd_sale_order_credit_views.xml',
        'views/sd_credit_control_menu.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}