# -*- coding: utf-8 -*-
"""
Configuration Settings - Smart Distribution Core.

Extends Odoo settings with Smart Distribution specific settings.
"""
from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    """
    Configuration settings for Smart Distribution Core.

    Inherits from base to extend Odoo settings.
    """
    _inherit = 'res.config.settings'

    sd_company_tin = fields.Char(
        string='Company TIN',
        config_parameter='sd.company.tin',
        help='Tax Identification Number for the company',
    )

    sd_company_bin = fields.Char(
        string='Company BIN',
        config_parameter='sd.company.bin',
        help='Business Identification Number (VAT) for the company',
    )

    sd_vat_standard_rate = fields.Float(
        string='Standard VAT Rate (%)',
        config_parameter='sd_vat.standard_rate',
        default=15.0,
        digits=(5, 2),
        help='Standard VAT rate as percentage (e.g., 15.0 for 15%)',
    )

    sd_ait_goods_with_tin = fields.Float(
        string='AIT Rate (Goods with TIN) (%)',
        config_parameter='sd_ait.goods_with_tin',
        default=5.0,
        digits=(5, 3),
        help='AIT rate for goods from suppliers with TIN',
    )

    sd_ait_goods_without_tin = fields.Float(
        string='AIT Rate (Goods without TIN) (%)',
        config_parameter='sd_ait.goods_without_tin',
        default=7.5,
        digits=(5, 3),
        help='AIT rate for goods from suppliers without TIN',
    )

    sd_lc_default_margin = fields.Float(
        string='Default LC Margin (%)',
        config_parameter='sd_lc.default_margin',
        default=10.0,
        digits=(5, 2),
        help='Default LC margin percentage',
    )