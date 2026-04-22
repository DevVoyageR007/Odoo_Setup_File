# -*- coding: utf-8 -*-
from odoo.tests import TransactionCase


class TestExchangeRate(TransactionCase):
    """Test Exchange Rate model."""

    def test_create_rate(self):
        """Test creating exchange rate."""
        usd = self.env.ref('base.USD')
        rate = self.env['sd.exchange.rate'].create({
            'date': '2026-04-20',
            'currency_id': usd.id,
            'rate': 121.50,
            'source': 'manual',
        })
        self.assertEqual(rate.rate, 121.50)

    def test_inverse_rate(self):
        """Test inverse rate computation."""
        usd = self.env.ref('base.USD')
        rate = self.env['sd.exchange.rate'].create({
            'date': '2026-04-20',
            'currency_id': usd.id,
            'rate': 121.50,
        })
        self.assertAlmostEqual(rate.inverse_rate, 1 / 121.50, places=6)

    def test_unique_constraint(self):
        """Test unique date/currency constraint."""
        usd = self.env.ref('base.USD')
        self.env['sd.exchange.rate'].create({
            'date': '2026-04-20',
            'currency_id': usd.id,
            'rate': 121.50,
        })
        from odoo.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            self.env['sd.exchange.rate'].create({
                'date': '2026-04-20',
                'currency_id': usd.id,
                'rate': 122.00,
            })