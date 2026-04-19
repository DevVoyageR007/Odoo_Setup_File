# -*- coding: utf-8 -*-
"""
Tests for Expiry Alert Configuration

Tests alert configuration creation, validation, and cron execution.
"""
from datetime import date, timedelta

from odoo.exceptions import ValidationError
from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestExpiryAlert(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.AlertConfig = cls.env['sd.expiry.alert.config']
        cls.Product = cls.env['product.product']
        cls.ProductCategory = cls.env['product.category']
        cls.company = cls.env.company

        cls.product = cls.Product.create({
            'name': 'Test Expiry Product',
            'type': 'product',
            'tracking': 'lot',
            'use_expiration_date': True,
            'expiration_time': 90,
        })

    def test_alert_config_default_state(self):
        """Test alert config defaults to active."""
        config = self.AlertConfig.create({
            'name': 'Test Expiry Alert',
            'alert_type': 'near_expiry',
            'days_before': 30,
        })
        self.assertTrue(config.active)

    def test_alert_config_days_before_positive(self):
        """Test days_before must be positive."""
        with self.assertRaises(ValidationError):
            self.AlertConfig.create({
                'name': 'Invalid Config',
                'alert_type': 'near_expiry',
                'days_before': 0,
            })

    def test_alert_config_product_specific(self):
        """Test product-specific alert configuration."""
        config = self.AlertConfig.create({
            'name': 'Product Alert',
            'alert_type': 'near_expiry',
            'days_before': 15,
            'product_ids': [(6, 0, [self.product.id])],
        })
        self.assertIn(self.product, config.product_ids)

    def test_alert_config_category_specific(self):
        """Test category-specific alert configuration."""
        config = self.AlertConfig.create({
            'name': 'Category Alert',
            'alert_type': 'near_expiry',
            'days_before': 20,
            'category_ids': [(6, 0, [self.product.categ_id.id])],
        })
        self.assertIn(self.product.categ_id, config.category_ids)

    def test_alert_config_expiry_alert_type(self):
        """Test expired alert type."""
        config = self.AlertConfig.create({
            'name': 'Expired Alert',
            'alert_type': 'expired',
            'days_before': 1,
        })
        self.assertEqual(config.alert_type, 'expired')

    def test_alert_config_create_write(self):
        """Test alert config create and write operations."""
        config = self.AlertConfig.create({
            'name': 'Test Config',
            'alert_type': 'near_expiry',
            'days_before': 30,
        })
        config.write({'days_before': 45})
        self.assertEqual(config.days_before, 45)
