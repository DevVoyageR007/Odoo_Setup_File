# -*- coding: utf-8 -*-
from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestPaymentTransaction(TransactionCase):
    """Test Payment Transaction model."""

    def setUp(self):
        super().setUp()
        self.config = self.env['sd.integration.config'].create({
            'name': 'Test Gateway',
            'code': 'test_gw',
            'integration_type': 'payment',
            'provider': 'bkash',
            'state': 'active',
            'last_test_result': 'success',
            'api_base_url': 'https://sandbox.bkash.com',
            'api_key': 'test',
            'api_secret': 'test',
            'username': 'test',
            'password': 'test',
        })

    def test_create_transaction(self):
        """Test creating payment transaction with auto sequence."""
        tx = self.env['sd.payment.transaction'].create({
            'integration_id': self.config.id,
            'amount': 1000.0,
            'partner_id': self.env.ref('base.partner_admin').id,
        })
        self.assertNotEqual(tx.name, 'New')
        self.assertEqual(tx.state, 'draft')

    def test_cancel_draft(self):
        """Test cancelling a draft transaction."""
        tx = self.env['sd.payment.transaction'].create({
            'integration_id': self.config.id,
            'amount': 500.0,
        })
        tx.action_cancel()
        self.assertEqual(tx.state, 'cancelled')

    def test_cancel_completed_fails(self):
        """Test cancelling completed transaction raises error."""
        tx = self.env['sd.payment.transaction'].create({
            'integration_id': self.config.id,
            'amount': 500.0,
        })
        tx.write({'state': 'completed'})
        with self.assertRaises(UserError):
            tx.action_cancel()