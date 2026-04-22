# -*- coding: utf-8 -*-
from unittest.mock import patch, MagicMock

from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestSmsService(TransactionCase):
    """Test SMS Service and Log model."""

    def test_create_sms_log(self):
        """Test creating SMS log with auto sequence."""
        log = self.env['sd.sms.log'].create({
            'phone': '+8801712345678',
            'message': 'Test SMS message',
        })
        self.assertNotEqual(log.name, 'New')
        self.assertEqual(log.state, 'draft')

    def test_send_without_gateway(self):
        """Test sending SMS without configured gateway raises error."""
        log = self.env['sd.sms.log'].create({
            'phone': '+8801712345678',
            'message': 'Test message',
        })
        with self.assertRaises(UserError):
            log.action_send()

    def test_send_with_gateway(self):
        """Test sending SMS with configured gateway."""
        config = self.env['sd.integration.config'].create({
            'name': 'Test SMS GW',
            'code': 'test_sms_gw',
            'integration_type': 'sms',
            'provider': 'ssl_sms',
            'state': 'active',
            'last_test_result': 'success',
            'api_base_url': 'https://sms.sslwireless.com',
            'api_key': 'test_token',
            'merchant_id': 'TEST_SID',
        })
        log = self.env['sd.sms.log'].create({
            'phone': '+8801712345678',
            'message': 'Test message',
            'integration_id': config.id,
        })

        mock_response = MagicMock()
        mock_response.json.return_value = {
            'status': 'SUCCESS',
            'smsinfo': [{'sms_status': 'DELIVERED'}],
        }

        with patch('requests.request', return_value=mock_response):
            log.action_send()

        self.assertEqual(log.state, 'sent')