# -*- coding: utf-8 -*-
{
    'name': 'SD Reports',
    'version': '19.0.1.0.0',
    'category': 'Reporting',
    'summary': 'Custom MIS Reports for Smart Distribution',
    'description': """
        SD Reports Module
        ==================
        * MIS Reports
        * Daily Invoice Report (PDF & Excel)
        * Product Sales & Gross Margin Report (PDF & Excel)
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sale',
        'account',
        'stock',
        'report_xlsx',
        'sd_customer_zones',
        'sd_reports_dashboard',
    ],
    'data': [
        'security/ir.model.access.csv',
        'wizards/daily_invoice_wizard_views.xml',
        'wizards/stock_report_wizard_views.xml',
        'wizards/gross_margin_wizard_views.xml',
        'reports/daily_invoice_report.xml',
        'reports/daily_invoice_report_xlsx.xml',
        'reports/stock_report.xml',
        'reports/stock_report_xlsx.xml',
        'reports/gross_margin_report.xml',
        'reports/gross_margin_pdf_template.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
