# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SdTaxConfiguration(models.Model):
    """Bangladesh Tax Configuration for VAT/AIT rates and account mapping."""

    _name = 'sd.tax.config'
    _description = 'Bangladesh Tax Configuration'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    name = fields.Char(
        string='Configuration Name',
        required=True,
        tracking=True,
    )
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )

    # VAT Configuration
    vat_standard_rate = fields.Float(
        string='Standard VAT Rate (%)',
        default=15.0,
        tracking=True,
        help='Standard VAT rate as per Bangladesh VAT Act 2012',
    )
    vat_zero_rate = fields.Float(
        string='Zero Rate (%)',
        default=0.0,
        tracking=True,
    )

    # AIT Rates - Goods
    ait_goods_with_tin = fields.Float(
        string='AIT Goods - With TIN (%)',
        default=5.0,
        tracking=True,
    )
    ait_goods_without_tin = fields.Float(
        string='AIT Goods - No TIN (%)',
        default=7.5,
        tracking=True,
    )

    # AIT Rates - Services
    ait_services_with_tin = fields.Float(
        string='AIT Services - With TIN (%)',
        default=7.5,
        tracking=True,
    )
    ait_services_without_tin = fields.Float(
        string='AIT Services - No TIN (%)',
        default=10.0,
        tracking=True,
    )

    # Account Mapping
    output_vat_account_id = fields.Many2one(
        'account.account',
        string='Output VAT Account',
        domain=[('account_type', '=', 'liability_current')],
        tracking=True,
    )
    input_vat_account_id = fields.Many2one(
        'account.account',
        string='Input VAT Account',
        domain=[('account_type', '=', 'asset_current')],
        tracking=True,
    )
    ait_payable_account_id = fields.Many2one(
        'account.account',
        string='AIT Payable Account',
        domain=[('account_type', '=', 'liability_current')],
        tracking=True,
    )
    ait_receivable_account_id = fields.Many2one(
        'account.account',
        string='AIT Receivable Account',
        domain=[('account_type', '=', 'asset_current')],
        tracking=True,
    )

    # Sequences
    mushak_63_sequence_id = fields.Many2one(
        'ir.sequence',
        string='Mushak 6.3 Sequence',
    )
    mushak_64_sequence_id = fields.Many2one(
        'ir.sequence',
        string='Mushak 6.4 Sequence',
    )
    mushak_65_sequence_id = fields.Many2one(
        'ir.sequence',
        string='Mushak 6.5 Sequence',
    )

    def action_apply_rates(self):
        """Push current rates to ir.config_parameter for system-wide use."""
        ICP = self.env['ir.config_parameter'].sudo()
        for rec in self:
            ICP.set_param('sd_vat.standard_rate', rec.vat_standard_rate / 100)
            ICP.set_param('sd_vat.zero_rate', rec.vat_zero_rate / 100)
            ICP.set_param('sd_ait.goods_with_tin', rec.ait_goods_with_tin / 100)
            ICP.set_param('sd_ait.goods_without_tin', rec.ait_goods_without_tin / 100)
            ICP.set_param('sd_ait.services_with_tin', rec.ait_services_with_tin / 100)
            ICP.set_param('sd_ait.services_without_tin', rec.ait_services_without_tin / 100)