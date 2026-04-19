# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution Multi-Warehouse',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Inventory',
    'summary': 'Multi-warehouse inventory with FEFO and batch tracking',
    'description': """
        Smart Distribution Multi-Warehouse Module
        =========================================

        This module provides comprehensive multi-warehouse inventory management:

        * FEFO (First Expiry First Out) reservation strategy
        * Enhanced batch/lot tracking with expiry management
        * Inter-warehouse transfer management
        * Quarantine management for QC workflow
        * Stock alerts (low stock, expiry alerts)
        * Integration with LC Management and Landing Cost

        Key Features:
        - FEFO enforcement for perishable goods
        - Lot-level expiry tracking with remaining life calculation
        - Quality status workflow (pending, approved, rejected, quarantine)
        - Automated expiry alert notifications
        - Warehouse-wise stock valuation
        - Transfer order management between warehouses

        Dependencies:
        - sd_core: Base functionality
        - stock: Inventory management
        - product_expiry: Native expiry date tracking (Odoo 19)
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'stock',
        'product_expiry',
        'mail',
    ],
    'data': [
        'security/sd_multi_warehouse_security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/cron_data.xml',
        'data/config_parameter_data.xml',
        'views/inter_warehouse_transfer_views.xml',
        'views/quarantine_views.xml',
        'views/stock_alert_views.xml',
        'views/expiry_alert_views.xml',
        'views/stock_warehouse_views.xml',
        'views/stock_lot_views.xml',
        'views/report_wizard_views.xml',
        'reports/inventory_reports.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}