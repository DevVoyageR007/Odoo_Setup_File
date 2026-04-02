# -*- coding: utf-8 -*-
from odoo.exceptions import UserError
from odoo.tests.common import TransactionCase


class TestSaleOrderCredit(TransactionCase):
    """Test credit limit enforcement on sales order confirmation."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({
            'name': 'Credit Test Customer',
            'customer_rank': 1,
        })
        cls.product = cls.env['product.product'].create({
            'name': 'Test Product for Credit',
            'type': 'consu',
            'list_price': 10000.0,
        })

    def _create_sale_order(self, amount_qty=1):
        """Helper to create a sale order."""
        return self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'order_line': [(0, 0, {
                'product_id': self.product.id,
                'product_uom_qty': amount_qty,
                'price_unit': 10000.0,
            })],
        })

    def test_confirm_without_credit_limit(self):
        """SO confirms normally when partner has no credit limit."""
        order = self._create_sale_order(amount_qty=5)
        order.action_confirm()
        self.assertEqual(order.state, 'sale')

    def test_confirm_within_credit_limit(self):
        """SO confirms when within partner credit limit."""
        self.partner.credit_limit = 100000.0
        order = self._create_sale_order(amount_qty=5)
        order.action_confirm()
        self.assertEqual(order.state, 'sale')

    def test_confirm_exceeds_credit_limit_blocked(self):
        """SO confirmation is blocked when exceeding credit limit."""
        self.partner.credit_limit = 30000.0
        order = self._create_sale_order(amount_qty=5)
        with self.assertRaises(UserError):
            order.action_confirm()

    def test_credit_hold_blocks_confirmation(self):
        """SO confirmation is blocked when partner is on credit hold."""
        self.partner.action_credit_hold()
        order = self._create_sale_order(amount_qty=1)
        with self.assertRaises(UserError):
            order.action_confirm()

    def test_zero_credit_limit_no_block(self):
        """Partner with credit limit 0 is not blocked."""
        self.partner.credit_limit = 0
        order = self._create_sale_order(amount_qty=50)
        order.action_confirm()
        self.assertEqual(order.state, 'sale')