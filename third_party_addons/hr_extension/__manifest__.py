# -*- coding: utf-8 -*-
{
    'name': 'SD HR Extension',
    'version': '19.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'HR Extension for Smart Distribution - Bangladesh Compliance',
    'description': """
        HR Extension Module
        ===================
        * Employee Master Extensions (Bangladesh NID, TIN, PF)
        * Bangladesh Attendance Management with Overtime
        * Leave Management (Bangladesh Labor Act compliant)
        * Bangladesh Payroll Structure (PF, Tax, Allowances)
        * Loan Management with EMI
        * HR Reports (Payslip, Attendance)
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'hr',
        'hr_attendance',
        'hr_holidays',
    ],
    'data': [
        'security/hr_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/leave_types_data.xml',
        'views/hr_employee_views.xml',
        'views/hr_attendance_views.xml',
        'views/hr_leave_views.xml',
        'views/hr_loan_views.xml',
        'views/hr_attendance_summary_views.xml',
        'views/menus.xml',
        'reports/payslip_report.xml',
        'reports/attendance_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}