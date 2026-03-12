# -*- coding: utf-8 -*-
"""
Smart Distribution - Accounting Settings
========================================
Configuration settings for Bangladesh accounting.
"""

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    """
    Extend settings with Smart Distribution accounting configurations.
    """
    _inherit = 'res.config.settings'

    # Bangladesh fiscal settings
    bd_fiscal_year_start_month = fields.Integer(
        related='company_id.bd_fiscal_year_start_month',
        readonly=False,
        string='Fiscal Year Start Month'
    )
    
    bd_vat_registration = fields.Char(
        related='company_id.bd_vat_registration',
        readonly=False,
        string='VAT Registration Number'
    )
    
    bd_tax_identification_number = fields.Char(
        related='company_id.bd_tax_identification_number',
        readonly=False,
        string='Tax Identification Number (TIN)'
    )
    
    bd_circle = fields.Char(
        related='company_id.bd_circle',
        readonly=False,
        string='Tax Circle'
    )
    
    bd_zone = fields.Char(
        related='company_id.bd_zone',
        readonly=False,
        string='Tax Zone'
    )