# -*- coding: utf-8 -*-
"""
Tests for Stock Lot Extension

Tests batch tracking, expiry management, quality status, and
computed fields on stock.lot.
"""
from datetime import date, timedelta

from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestStockLot(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Product = cls.env['product.product']
        cls.Lot = cls.env['stock.lot']
        cls.company = cls.env.company

        cls.product = cls.Product.create({
            'name': 'Test Perishable Product',
            'type': 'product',
            'tracking': 'lot',
            'use_expiration_date': True,
            'expiration_time': 90,
        })

    def test_lot_expiry_status_ok(self):
        """Test that a lot with far expiry is status 'ok'."""
        lot = self.Lot.create({
            'name': 'LOT-OK-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=180),
        })
        self.assertEqual(lot.expiry_status, 'ok')
        self.assertTrue(lot.days_remaining > 30)

    def test_lot_expiry_status_near_expiry(self):
        """Test that a lot within 30 days is 'near_expiry'."""
        lot = self.Lot.create({
            'name': 'LOT-NEAR-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=15),
        })
        self.assertEqual(lot.expiry_status, 'near_expiry')

    def test_lot_expiry_status_expired(self):
        """Test that a past-due lot is 'expired'."""
        lot = self.Lot.create({
            'name': 'LOT-EXP-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() - timedelta(days=5),
        })
        self.assertEqual(lot.expiry_status, 'expired')
        self.assertEqual(lot.days_remaining, 0)

    def test_lot_no_expiry(self):
        """Test lot without expiration date shows 'no_expiry'."""
        product_no_exp = self.Product.create({
            'name': 'Non-Perishable Product',
            'type': 'product',
            'tracking': 'lot',
        })
        lot = self.Lot.create({
            'name': 'LOT-NOEXP-001',
            'product_id': product_no_exp.id,
            'company_id': self.company.id,
        })
        self.assertEqual(lot.expiry_status, 'no_expiry')

    def test_shelf_life_computation(self):
        """Test shelf life is computed from manufacturing to expiry."""
        mfg_date = date.today() - timedelta(days=100)
        exp_date = date.today() + timedelta(days=50)
        lot = self.Lot.create({
            'name': 'LOT-SHELF-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'manufacturing_date': mfg_date,
            'expiration_date': exp_date,
        })
        self.assertEqual(lot.shelf_life_days, 150)

    def test_remaining_life_computation(self):
        """Test remaining life days and percentage."""
        exp_date = date.today() + timedelta(days=30)
        mfg_date = date.today() - timedelta(days=60)
        lot = self.Lot.create({
            'name': 'LOT-REMAIN-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'manufacturing_date': mfg_date,
            'expiration_date': exp_date,
        })
        self.assertEqual(lot.remaining_life_days, 30)
        self.assertAlmostEqual(lot.remaining_life_percent, 33.33, places=1)

    def test_batch_information_fields(self):
        """Test batch number, supplier lot, certificate number fields."""
        lot = self.Lot.create({
            'name': 'LOT-BATCH-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'batch_number': 'BATCH-2026-001',
            'supplier_lot': 'SUP-LOT-123',
            'certificate_number': 'CERT-456',
            'expiration_date': date.today() + timedelta(days=90),
        })
        self.assertEqual(lot.batch_number, 'BATCH-2026-001')
        self.assertEqual(lot.supplier_lot, 'SUP-LOT-123')
        self.assertEqual(lot.certificate_number, 'CERT-456')

    def test_quality_status_default(self):
        """Test quality status defaults to 'pending'."""
        lot = self.Lot.create({
            'name': 'LOT-QC-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'expiration_date': date.today() + timedelta(days=90),
        })
        self.assertEqual(lot.quality_status, 'pending')

    def test_country_of_origin(self):
        """Test country of origin field."""
        bangladesh = self.env['res.country'].search(
            [('code', '=', 'BD')], limit=1
        )
        lot = self.Lot.create({
            'name': 'LOT-COUNTRY-001',
            'product_id': self.product.id,
            'company_id': self.company.id,
            'country_of_origin': bangladesh.id if bangladesh else False,
            'expiration_date': date.today() + timedelta(days=90),
        })
        if bangladesh:
            self.assertEqual(lot.country_of_origin.code, 'BD')
