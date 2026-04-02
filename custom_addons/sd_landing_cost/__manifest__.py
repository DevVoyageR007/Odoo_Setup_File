# -*- coding: utf-8 -*-
{
    'name': 'Smart Distribution Landing Cost Calculator',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/LC',
    'summary': 'Bangladesh customs duty calculation and landing cost allocation',
    'description': """
        Smart Distribution Landing Cost Calculator
        ===========================================

        Comprehensive landing cost calculation for import operations:

        * HS Code master data with configurable duty rates
        * Bangladesh customs duty calculation engine:
          - Customs Duty (CD)
          - Regulatory Duty (RD)
          - Supplementary Duty (SD)
          - Advance Tax (AT)
          - Advance Income Tax (AIT)
          - Import VAT
        * CIF value computation (FOB + Freight + Insurance)
        * Sequential cascading duty calculation per Bangladesh rules
        * Cost allocation by Quantity, Value, Weight, or Volume
        * Multi-currency support with exchange rate tracking
        * Integration with LC Management and Shipment tracking
        * Product standard price update after cost calculation
        * Cost breakdown reports
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft-bd.com',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'sd_lc_management',
        'purchase',
        'stock',
        'account',
        'mail',
    ],
    'data': [
        'security/sd_landing_cost_security.xml',
        'security/ir.model.access.csv',
        'data/sd_landing_cost_sequences.xml',
        'data/sd_hs_code.xml',
        'data/sd_landing_cost_params.xml',
        'views/sd_hs_code_views.xml',
        'views/sd_landing_cost_views.xml',
        'views/sd_landing_cost_menu.xml',
        'wizard/sd_landing_cost_import_wizard_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}