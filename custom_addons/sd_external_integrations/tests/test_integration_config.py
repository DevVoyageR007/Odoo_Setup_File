# -*- coding: utf-8 -*-

from unittest.mock import patch, MagicMock

from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestIntegrationConfig(TransactionCase):
    """Test Integration Configuration model and connectors."""

    def setUp(self):
        super().setUp()
        self.config = self.env['sd.integration.config'].create({
            'name': 'Test bKash',
            'code': 'test_bkash',
            'integration_type': 'payment',
            'provider': 'bkash',
            'environment': 'sandbox',
            'api_base_url': 'https://sandbox.bkash.com',
            'api_key': 'test_key',
            'api_secret': 'test_secret',
            'username': 'test_user',
            'password': 'test_pass',
        })

    def test_create_config(self):
        """Test creating integration configuration."""
        self.assertEqual(self.config.name, 'Test bKash')
        self.assertEqual(self.config.state, 'draft')
        self.assertEqual(self.config.environment, 'sandbox')

    def test_unique_code_constraint(self):
        """Test code uniqueness constraint."""
        with self.assertRaises(Exception):
            self.env['sd.integration.config'].create({
                'name': 'Duplicate',
                'code': 'test_bkash',
                'integration_type': 'payment',
                'provider': 'bkash',
            })

    def test_get_connector_bkash(self):
        """Test getting bKash connector."""
        connector = self.config._get_connector()
        self.assertEqual(connector.__class__.__name__, 'BkashConnector')
        self.assertEqual(connector.app_key, 'test_key')

    def test_get_connector_sslcommerz(self):
        """Test getting SSLCommerz connector."""
        config = self.env['sd.integration.config'].create({
            'name': 'Test SSL',
            'code': 'test_ssl',
            'integration_type': 'payment',
            'provider': 'sslcommerz',
            'api_base_url': 'https://sandbox.sslcommerz.com',
        })
        connector = config._get_connector()
        self.assertEqual(connector.__class__.__name__, 'SSLCommerzConnector')

    def test_get_connector_sms(self):
        """Test getting SMS connector."""
        config = self.env['sd.integration.config'].create({
            'name': 'Test SMS',
            'code': 'test_sms',
            'integration_type': 'sms',
            'provider': 'ssl_sms',
            'api_base_url': 'https://sms.sslwireless.com',
        })
        connector = config._get_connector()
        self.assertEqual(connector.__class__.__name__, 'SSLSmsConnector')

    def test_activate_without_test(self):
        """Test activation fails without successful test."""
        with self.assertRaises(UserError):
            self.config.action_activate()

    def test_activate_after_test(self):
        """Test activation succeeds after successful test."""
        self.config.write({
            'last_test_result': 'success',
            'state': 'testing',
        })
        self.config.action_activate()
        self.assertEqual(self.config.state, 'active')

    def test_deactivate(self):
        """Test deactivation."""
        self.config.write({
            'last_test_result': 'success',
            'state': 'active',
        })
        self.config.action_deactivate()
        self.assertEqual(self.config.state, 'inactive')

    def test_nagad_connector(self):
        """Test Nagad connector instantiation."""
        config = self.env['sd.integration.config'].create({
            'name': 'Test Nagad',
            'code': 'test_nagad',
            'integration_type': 'payment',
            'provider': 'nagad',
            'merchant_id': 'TEST_MERCHANT',
            'api_base_url': 'https://api.nagad.com',
        })
        connector = config._get_connector()
        self.assertEqual(connector.__class__.__name__, 'NagadConnector')
        self.assertTrue(connector.test_connection())