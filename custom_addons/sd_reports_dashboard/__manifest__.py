# -*- coding: utf-8 -*-
{
    'name': 'SD Reports & Dashboards',
    'version': '19.0.1.0.0',
    'category': 'Reporting',
    'summary': 'Reports and Dashboards for Smart Distribution',
    'description': """
        Reports & Dashboards Module
        ===========================
        * Executive Dashboard
        * Sales Analytics
        * Financial Reports (P&L, Balance Sheet)
        * Inventory Reports
        * LC & Import Reports
        * VAT/AIT Reports
        * HR Reports
        * Export to Excel (via OCA report_xlsx)
        * Scheduled Reports
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'mail',
        'sale',
        'purchase',
        'account',
        'stock',
    ],
    'data': [
        'security/report_security.xml',
        'security/ir.model.access.csv',
        'data/ir_cron_data.xml',
        'data/mail_template_data.xml',
        'views/dashboard_views.xml',
        'views/report_config_views.xml',
        'views/menus.xml',
        'reports/financial_reports.xml',
        'reports/sales_reports.xml',
        'reports/inventory_reports.xml',
        'reports/vat_ait_reports.xml',
        'wizards/report_wizard_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_reports_dashboard/static/src/components/**/*.js',
            'sd_reports_dashboard/static/src/components/**/*.xml',
            'sd_reports_dashboard/static/src/components/**/*.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}