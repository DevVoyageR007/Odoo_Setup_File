# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution LC Management',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/LC',
    'summary': 'Letter of Credit lifecycle management for import operations',
    'description': """
        Smart Distribution LC Management Module
        ========================================

        Comprehensive LC (Letter of Credit) management for import operations:

        * LC Master with 13-state lifecycle workflow
        * Multi-level approval (PM / FD / MD) based on LC value
        * 6 LC types: Sight, Usance, At-Sight, Deferred, Revolving, Back-to-Back
        * Amendment tracking with bank confirmation
        * Shipment tracking with B/L and container details
        * Document checklist management with verification workflow
        * Bank charge tracking and landed cost integration
        * Payment tracking with forex gain/loss calculation
        * Automated alert system via cron jobs
        * Port master data and document type master data
        * Integration with Purchase, Accounting, and Stock modules
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'purchase',
        'purchase_stock',
        'account',
        'mail',
    ],
    'data': [
        'security/sd_lc_security.xml',
        'security/ir.model.access.csv',
        'data/sd_lc_sequences.xml',
        'data/sd_lc_document_type.xml',
        'data/sd_lc_port.xml',
        'data/sd_lc_cron.xml',
        'views/sd_lc_master_views.xml',
        'views/sd_lc_amendment_views.xml',
        'views/sd_lc_shipment_views.xml',
        'views/sd_lc_document_views.xml',
        'views/sd_lc_bank_charge_views.xml',
        'views/sd_lc_payment_views.xml',
        'views/sd_lc_alert_views.xml',
        'views/sd_lc_port_views.xml',
        'views/sd_lc_document_type_views.xml',
        'views/sd_lc_menu.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}