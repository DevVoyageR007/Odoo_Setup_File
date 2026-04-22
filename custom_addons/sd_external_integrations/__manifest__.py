# -*- coding: utf-8 -*-
{
    'name': 'SD External Integrations',
    'version': '19.0.1.0.0',
    'category': 'Integration',
    'summary': 'External API Integrations for Smart Distribution',
    'description': """
        External Integrations Module
        ============================
        * bKash Payment Gateway
        * Nagad Payment Gateway
        * SSLCommerz Payment Gateway
        * Bangladesh Bank Exchange Rate
        * SMS Gateway Integration
        * Email Notifications
        * Webhook Handling
        * Integration Monitoring
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'account',
        'sale',
        'purchase',
    ],
    'data': [
        'security/integration_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_cron_data.xml',
        'views/integration_config_views.xml',
        'views/payment_transaction_views.xml',
        'views/exchange_rate_views.xml',
        'views/sms_log_views.xml',
        'views/integration_log_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}