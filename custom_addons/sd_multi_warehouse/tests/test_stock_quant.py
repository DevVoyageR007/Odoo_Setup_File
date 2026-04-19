# -*- coding: utf-8 -*-
"""
Tests for Stock Quant Extension (FEFO)

Tests FEFO computed fields, expiry status, and priority calculation.
"""
from datetime import date, timedelta

from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestStockQuant(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Product = cls.env['product.product']
        cls.Lot = cls.env['stock.lot']
        cls.Quant = cls.env['stock.quant']
        cls.company = cls.env.company

        cls.product = cls.Product.create({
            'name': 'Test FEFO Product',
            'type': 'product',
            'tracking': 'lot',
            'use_expiration_date': True,
            'expiration_time': 90,
        })

    def test_quant_days_to_expiry(self):
        """Test days_to_expiry computation on quant."""
        lot = self.Lot.create({
            'name': 'LOT-QT-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=45),
        })
        quant = self.Quant.create({
            'product_id': self.product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 100,
            'lot_id': lot.id,
        })
        self.assertEqual(quant.days_to_expiry, 45)

    def test_quant_is_near_expiry(self):
        """Test is_near_expiry flag for lots within threshold."""
        lot = self.Lot.create({
            'name': 'LOT-QT-NEAR',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=15),
        })
        quant = self.Quant.create({
            'product_id': self.product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 50,
            'lot_id': lot.id,
        })
        self.assertTrue(quant.is_near_expiry)
        self.assertFalse(quant.is_expired)

    def test_quant_is_expired(self):
        """Test is_expired flag for past-due lots."""
        lot = self.Lot.create({
            'name': 'LOT-QT-EXP',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() - timedelta(days=5),
        })
        quant = self.Quant.create({
            'product_id': self.product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 20,
            'lot_id': lot.id,
        })
        self.assertTrue(quant.is_expired)
        self.assertFalse(quant.is_near_expiry)

    def test_quant_fefo_priority(self):
        """Test FEFO priority ordering."""
        lot_far = self.Lot.create({
            'name': 'LOT-FAR',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=180),
        })
        lot_near = self.Lot.create({
            'name': 'LOT-NEAR',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=10),
        })
        quant_far = self.Quant.create({
            'product_id': self.product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 100,
            'lot_id': lot_far.id,
        })
        quant_near = self.Quant.create({
            'product_id': self.product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 50,
            'lot_id': lot_near.id,
        })
        self.assertLess(quant_near.fefo_priority, quant_far.fefo_priority)

    def test_quant_no_lot_defaults(self):
        """Test defaults when no lot is assigned."""
        quant = self.Quant.create({
            'product_id': self.product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 100,
        })
        self.assertEqual(quant.days_to_expiry, 9999)
        self.assertFalse(quant.is_near_expiry)
        self.assertFalse(quant.is_expired)

    def test_get_quants_by_expiry_status(self):
        """Test the summary method for expiry status."""
        result = self.Quant.get_quants_by_expiry_status()
        self.assertIn('expired_qty', result)
        self.assertIn('near_expiry_qty', result)
        self.assertIn('ok_qty', result)
        self.assertIn('expired_value', result)
        self.assertIn('near_expiry_value', result)
        self.assertIn('ok_value', result)
