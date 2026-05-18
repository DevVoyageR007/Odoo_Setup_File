# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution Discount Approval',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Sales',
    'summary': 'Discount approval workflow for sales orders',
    'description': """
        Smart Distribution Discount Approval
        =====================================

        Intercepts discount applications on sales orders and routes them
        through an approval workflow before they take effect.

        * Automatic discount interception (wizard + per-line)
        * Approval workflow with pending/approved/rejected states
        * Confirmation warning for pending discounts
        * Discount Approver security group
        * Chatter integration for audit trail
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'sale',
        'mail',
    ],
    'data': [
        'security/sd_discount_approval_security.xml',
        'security/ir.model.access.csv',
        'data/sd_discount_approval_data.xml',
        'wizard/sd_discount_confirm_wizard_views.xml',
        'wizard/sd_discount_reject_wizard_views.xml',
        'views/sd_discount_approval_views.xml',
        'views/sd_discount_approval_menu.xml',
        'views/sd_sale_order_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
