# -*- coding: utf-8 -*-
"""
Currency Mixin - Add multi-currency support to models.

This mixin adds multi-currency support capabilities to models.
"""
from odoo import api, fields, models


class CurrencyMixin(models.AbstractModel):
    """
    Mixin to add multi-currency support to models.

    Usage:
        class MyModel(models.Model):
            _name = 'my.model'
            _inherit = ['sd.currency.mixin']

            amount = fields.Monetary(currency_field='currency_id')
    """
    _name = 'sd.currency.mixin'
    _description = 'Multi-Currency Mixin'

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company,
        help='Company for this record',
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.company.currency_id,
        help='Transaction currency',
    )
    
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Company Currency',
        related='company_id.currency_id',
        readonly=True,
        help='Company currency for conversion',
    )
    
    exchange_rate = fields.Float(
        string='Exchange Rate',
        digits=(12, 6),
        default=1.0,
        help='Exchange rate from transaction currency to company currency',
    )
    
    rate_date = fields.Date(
        string='Rate Date',
        help='Date used for exchange rate lookup',
    )

    @api.onchange('currency_id', 'rate_date')
    def _onchange_currency(self):
        """Update exchange rate when currency or date changes."""
        for record in self:
            if record.currency_id and record.currency_id != record.company_currency_id:
                date = record.rate_date or fields.Date.today()
                record.exchange_rate = record.currency_id._get_rates(
                    record.company_id, date
                ).get(record.currency_id.id, 1.0)
            else:
                record.exchange_rate = 1.0

    def _get_exchange_rate(self, date=None):
        """
        Get exchange rate for the given date.

        Args:
            date: Date for rate lookup. Defaults to today.

        Returns:
            float: Exchange rate
        """
        self.ensure_one()
        if self.currency_id == self.company_currency_id:
            return 1.0
        date = date or fields.Date.today()
        return self.currency_id._get_conversion_rate(
            self.currency_id,
            self.company_currency_id,
            self.company_id,
            date,
        )

    def _convert_to_company_currency(self, amount, date=None):
        """
        Convert amount to company currency.

        Args:
            amount: Amount in transaction currency
            date: Date for rate lookup

        Returns:
            float: Amount in company currency
        """
        self.ensure_one()
        if self.currency_id == self.company_currency_id:
            return amount
        rate = self._get_exchange_rate(date)
        return amount * rate

    def _convert_from_company_currency(self, amount, date=None):
        """
        Convert amount from company currency to transaction currency.

        Args:
            amount: Amount in company currency
            date: Date for rate lookup

        Returns:
            float: Amount in transaction currency
        """
        self.ensure_one()
        if self.currency_id == self.company_currency_id:
            return amount
        rate = self._get_exchange_rate(date)
        return amount / rate if rate else 0.0