# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.

{
    'name': 'Payment Provider: SSLCommerz',
    'version': '1.0',
    'category': 'Accounting/Payment Providers',
    'sequence': 350,
    'summary': "SSLCommerz Bangladesh payment gateway integration for Odoo 19.",
    'description': """
SSLCommerz Payment Provider
===========================
Integrates SSLCommerz (Bangladesh's leading payment gateway) with Odoo 19's
payment framework.

Features:
- Sandbox and Production mode support
- Redirect-based payment flow
- Server-side validation via SSLCommerz Validation API
- IPN/webhook callback support
- Full transaction state management
- Automatic invoice and accounting integration

Supported Payment Methods:
- Credit/Debit Cards (Visa, Mastercard, Amex, etc.)
- Mobile Banking (bKash, Nagad, Rocket, etc.)
- Internet Banking
- EMI (installment plans)
""",
    'depends': ['payment', 'account_payment'],
    'data': [
        'security/ir.model.access.csv',
        'views/payment_provider_views.xml',
        'views/payment_sslcommerz_templates.xml',
        'data/payment_provider_data.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'assets': {
        'web.assets_frontend': [
            # No custom JS needed - uses Odoo's standard redirect form
        ],
    },
    'author': 'UniSoft Systems Limited',
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}
