# -*- coding: utf-8 -*-

import logging

from odoo import api, fields, models, _

_logger = logging.getLogger(__name__)


class ExchangeRate(models.Model):
    """Exchange Rate History from Bangladesh Bank and other sources."""
    _name = 'sd.exchange.rate'
    _description = 'Exchange Rate'
    _order = 'date desc, currency_id'

    date = fields.Date(string='Date', required=True, default=fields.Date.today)
    currency_id = fields.Many2one('res.currency', string='Currency', required=True)
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )

    rate = fields.Float(string='Rate', digits=(12, 6), required=True)
    inverse_rate = fields.Float(
        string='Inverse Rate',
        compute='_compute_inverse_rate',
        digits=(12, 6),
    )
    source = fields.Selection([
        ('manual', 'Manual'),
        ('bangladesh_bank', 'Bangladesh Bank'),
        ('api', 'External API'),
    ], string='Source', default='manual')

    _sql_constraints = [
        ('unique_rate', 'unique(date, currency_id, company_id)',
         'Rate already exists for this date and currency!'),
    ]

    @api.depends('rate')
    def _compute_inverse_rate(self):
        for rec in self:
            rec.inverse_rate = 1 / rec.rate if rec.rate else 0

    @api.model
    def fetch_rates_from_bb(self):
        """Scheduled action to fetch exchange rates from Bangladesh Bank."""
        config = self.env['sd.integration.config'].search([
            ('provider', '=', 'bangladesh_bank'),
            ('state', '=', 'active'),
        ], limit=1)

        if not config:
            _logger.warning('No active Bangladesh Bank integration configured')
            return

        connector = config._get_connector()
        try:
            rates = connector.get_exchange_rates()

            for rate_data in rates:
                currency = self.env['res.currency'].search([
                    ('name', '=', rate_data.get('currency')),
                ], limit=1)

                if currency:
                    existing = self.search([
                        ('date', '=', fields.Date.today()),
                        ('currency_id', '=', currency.id),
                        ('company_id', '=', self.env.company.id),
                    ], limit=1)
                    if existing:
                        existing.write({'rate': rate_data.get('rate', 0)})
                    else:
                        self.create({
                            'date': fields.Date.today(),
                            'currency_id': currency.id,
                            'rate': rate_data.get('rate', 0),
                            'source': 'bangladesh_bank',
                        })

            _logger.info('Exchange rates fetched successfully from Bangladesh Bank')

        except Exception as e:
            _logger.error('Failed to fetch exchange rates: %s', str(e))