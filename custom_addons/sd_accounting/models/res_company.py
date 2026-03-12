# -*- coding: utf-8 -*-
"""
Smart Distribution - Company Extension
======================================
Extends res.company with Bangladesh-specific accounting fields.
"""

from odoo import fields, models


class ResCompany(models.Model):
    """
    Extend company with Smart Distribution accounting configurations.
    """
    _inherit = 'res.company'

    # Bangladesh-specific fiscal settings
    bd_fiscal_year_start_month = fields.Integer(
        string='Fiscal Year Start Month',
        default=7,
        help='July = 7 (Bangladesh fiscal year starts in July)'
    )
    
    bd_vat_registration = fields.Char(
        string='VAT Registration Number',
        help='Bangladesh VAT registration number (11-digit BIN)'
    )
    
    bd_tax_identification_number = fields.Char(
        string='Tax Identification Number (TIN)',
        help='Bangladesh TIN for income tax purposes'
    )
    
    bd_circle = fields.Char(
        string='Tax Circle',
        help='Tax circle/jurisdiction for the company'
    )
    
    bd_zone = fields.Char(
        string='Tax Zone',
        help='Tax zone for the company'
    )