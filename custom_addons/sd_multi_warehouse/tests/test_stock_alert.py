# -*- coding: utf-8 -*-
"""
Tests for Stock Alert

Tests low stock alert creation, expiry alert generation, and status management.
"""
from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestStockAlert(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Alert = cls.env['sd.stock.alert']
        cls.Product = cls.env['product.product']
        cls.Warehouse = cls.env['stock.warehouse']
        cls.company = cls.env.company

        cls.product = cls.Product.create({
            'name': 'Test Alert Product',
            'type': 'product',
        })
        cls.warehouse = cls.Warehouse.create({
            'name': 'Test Alert WH',
            'code': 'TAWH',
        })

    def test_alert_sequence(self):
        """Test alert auto-generates sequence."""
        alert = self.Alert.create({
            'product_id': self.product.id,
            'warehouse_id': self.warehouse.id,
            'alert_type': 'low_stock',
            'severity': 'warning',
            'message': 'Stock below reorder point',
            'current_qty': 5,
            'threshold_qty': 10,
        })
        self.assertNotEqual(alert.name, 'New')
        self.assertTrue(alert.name.startswith('ALT/'))

    def test_alert_default_state(self):
        """Test alert defaults to 'new' state."""
        alert = self.Alert.create({
            'product_id': self.product.id,
            'warehouse_id': self.warehouse.id,
            'alert_type': 'low_stock',
            'severity': 'warning',
            'message': 'Stock below reorder point',
        })
        self.assertEqual(alert.state, 'new')

    def test_alert_acknowledge(self):
        """Test acknowledge changes state."""
        alert = self.Alert.create({
            'product_id': self.product.id,
            'warehouse_id': self.warehouse.id,
            'alert_type': 'low_stock',
            'severity': 'warning',
            'message': 'Test',
        })
        alert.action_acknowledge()
        self.assertEqual(alert.state, 'acknowledged')
        self.assertEqual(alert.acknowledged_by, self.env.user)

    def test_alert_resolve(self):
        """Test resolve changes state."""
        alert = self.Alert.create({
            'product_id': self.product.id,
            'warehouse_id': self.warehouse.id,
            'alert_type': 'low_stock',
            'severity': 'warning',
            'message': 'Test',
        })
        alert.action_resolve()
        self.assertEqual(alert.state, 'resolved')
        self.assertTrue(alert.resolved_date)

    def test_alert_severity_levels(self):
        """Test different severity levels."""
        for severity in ['info', 'warning', 'critical']:
            alert = self.Alert.create({
                'product_id': self.product.id,
                'warehouse_id': self.warehouse.id,
                'alert_type': 'low_stock',
                'severity': severity,
                'message': f'Test {severity}',
            })
            self.assertEqual(alert.severity, severity)

    def test_alert_types(self):
        """Test different alert types."""
        for alert_type in ['low_stock', 'expiry', 'overstock']:
            alert = self.Alert.create({
                'product_id': self.product.id,
                'warehouse_id': self.warehouse.id,
                'alert_type': alert_type,
                'severity': 'info',
                'message': f'Test {alert_type}',
            })
            self.assertEqual(alert.alert_type, alert_type)
