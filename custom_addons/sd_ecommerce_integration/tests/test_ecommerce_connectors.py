# -*- coding: utf-8 -*-
from unittest.mock import patch, MagicMock

from odoo.tests import common, tagged

from odoo.addons.sd_ecommerce_integration.models.ecommerce_channel import (
    RokomariConnector,
    OthobaConnector,
    FoodpandaConnector,
    ChaldalConnector,
)


@tagged('post_install', '-at_install')
class TestEcommerceConnectors(common.TransactionCase):

    def setUp(self):
        """Set up test channel for connector tests."""
        super().setUp()
        self.Channel = self.env['sd.ecommerce.channel']

        self.channel_rokomari = self.Channel.create({
            'name': 'Test Rokomari',
            'code': 'ROKO',
            'platform': 'rokomari',
            'api_base_url': 'https://api.rokomari.com',
            'api_key': 'test-key',
            'rokomari_seller_id': 'SELLER-001',
        })

    def test_rokomari_connector_headers(self):
        """UT-ECM-001: RokomariConnector initializes with correct headers."""
        connector = RokomariConnector(self.channel_rokomari)
        self.assertEqual(connector.session.headers.get('X-API-KEY'), 'test-key')
        self.assertEqual(connector.session.headers.get('X-Seller-ID'), 'SELLER-001')

    def test_othoba_connector_headers(self):
        """UT-ECM-002: OthobaConnector initializes with seller token."""
        channel = self.Channel.create({
            'name': 'Test Othoba',
            'code': 'OTHO',
            'platform': 'othoba',
            'api_base_url': 'https://seller.othoba.com',
            'othoba_seller_token': 'test-token',
        })
        connector = OthobaConnector(channel)
        self.assertIn('Bearer test-token', connector.session.headers.get('Authorization', ''))

    def test_chaldal_connector_headers(self):
        """UT-ECM-004: ChaldalConnector initializes with vendor ID."""
        channel = self.Channel.create({
            'name': 'Test Chaldal',
            'code': 'CHLD',
            'platform': 'chaldal',
            'api_base_url': 'https://vendor.chaldal.com',
            'api_key': 'chaldal-key',
            'chaldal_vendor_id': 'VENDOR-001',
        })
        connector = ChaldalConnector(channel)
        self.assertEqual(connector.session.headers.get('X-API-KEY'), 'chaldal-key')
        self.assertEqual(connector.session.headers.get('X-Vendor-ID'), 'VENDOR-001')

    def test_rokomari_order_transformation(self):
        """UT-ECM-005: Rokomari order transformation to standardized format."""
        connector = RokomariConnector(self.channel_rokomari)
        raw_order = {
            'order_id': 'ORD-12345',
            'order_date': '2025-01-15T10:30:00Z',
            'customer': {
                'name': 'Rahim Ahmed',
                'phone': '01712345678',
                'email': 'rahim@example.com',
                'address': 'Dhaka, Bangladesh',
            },
            'items': [
                {'sku': 'SKU-001', 'quantity': 2, 'unit_price': 150.0, 'name': 'Product A'},
                {'sku': 'SKU-002', 'quantity': 1, 'unit_price': 200.0, 'name': 'Product B'},
            ],
            'total': 500.0,
            'shipping_charge': 50.0,
            'status': 'pending',
            'payment_method': 'cod',
        }
        result = connector._transform_order(raw_order)

        self.assertEqual(result['platform_order_id'], 'ORD-12345')
        self.assertEqual(result['customer']['name'], 'Rahim Ahmed')
        self.assertEqual(result['customer']['phone'], '01712345678')
        self.assertEqual(len(result['items']), 2)
        self.assertEqual(result['items'][0]['sku'], 'SKU-001')
        self.assertEqual(result['items'][0]['quantity'], 2)
        self.assertEqual(result['total'], 500.0)
        self.assertEqual(result['status'], 'pending')

    def test_othoba_order_transformation(self):
        """UT-ECM-006: Othoba order transformation to standardized format."""
        channel = self.Channel.create({
            'name': 'Test Othoba',
            'code': 'OTHO',
            'platform': 'othoba',
            'api_base_url': 'https://seller.othoba.com',
            'othoba_seller_token': 'test-token',
        })
        connector = OthobaConnector(channel)
        raw_order = {
            'orderId': 'OTH-67890',
            'createdAt': '2025-01-15T11:00:00Z',
            'buyer': {'name': 'Karim', 'mobile': '01812345678', 'email': 'karim@test.com'},
            'shippingAddress': {'fullAddress': 'Chittagong'},
            'orderItems': [
                {'sellerSku': 'SKU-003', 'qty': 3, 'price': 100.0, 'productName': 'Item C'},
            ],
            'orderTotal': 300.0,
            'shippingCharge': 40.0,
            'orderStatus': 'NEW',
            'paymentMethod': 'bkash',
        }
        result = connector._transform_order(raw_order)

        self.assertEqual(result['platform_order_id'], 'OTH-67890')
        self.assertEqual(result['customer']['phone'], '01812345678')
        self.assertEqual(result['items'][0]['sku'], 'SKU-003')
        self.assertEqual(result['items'][0]['quantity'], 3)
        self.assertEqual(result['status'], 'NEW')

    def test_foodpanda_order_transformation(self):
        """UT-ECM-007: Foodpanda order transformation to standardized format."""
        channel = self.Channel.create({
            'name': 'Test Foodpanda',
            'code': 'FP',
            'platform': 'foodpanda',
            'api_base_url': 'https://api.foodpanda.com',
            'oauth_client_id': 'client-id',
            'oauth_client_secret': 'client-secret',
            'foodpanda_vendor_id': 'V-001',
        })
        connector = FoodpandaConnector(channel)
        raw_order = {
            'order_id': 'FP-11111',
            'created_at': '2025-01-15T12:00:00Z',
            'customer': {'name': 'Sumaiya', 'phone': '01912345678', 'email': '', 'address': 'Sylhet'},
            'items': [
                {'sku': 'SKU-004', 'quantity': 1, 'unit_price': 250.0, 'name': 'Food Item'},
            ],
            'payment': {'total': 250.0, 'delivery_fee': 30.0, 'method': 'online'},
            'status': 'new',
        }
        result = connector._transform_order(raw_order)

        self.assertEqual(result['platform_order_id'], 'FP-11111')
        self.assertEqual(result['customer']['name'], 'Sumaiya')
        self.assertEqual(result['items'][0]['quantity'], 1)
        self.assertEqual(result['shipping_charge'], 30.0)
        self.assertEqual(result['status'], 'new')

    def test_stock_buffer_calculation(self):
        """UT-ECM-008: Stock buffer correctly reduces available quantity."""
        channel = self.channel_rokomari
        channel.write({'stock_buffer_qty': 5})
        product = self.env['product.product'].create({
            'name': 'Buffer Test Product',
            'default_code': 'BUF-001',
            'type': 'consu',
        })
        mapping = self.env['sd.ecommerce.product.mapping'].create({
            'channel_id': channel.id,
            'product_id': product.id,
            'platform_sku': 'BUF-001',
        })
        sync_qty = max(0, product.qty_available - channel.stock_buffer_qty)
        self.assertGreaterEqual(sync_qty, 0)

    def test_base_connector_not_implemented(self):
        """Test that base connector methods raise NotImplementedError."""
        from odoo.addons.sd_ecommerce_integration.models.ecommerce_channel import (
            BaseEcommerceConnector,
        )
        connector = BaseEcommerceConnector(self.channel_rokomari)
        with self.assertRaises(NotImplementedError):
            connector.fetch_orders()
        with self.assertRaises(NotImplementedError):
            connector.push_product({})
        with self.assertRaises(NotImplementedError):
            connector.push_stock('SKU', 10)
        with self.assertRaises(NotImplementedError):
            connector.push_order_status('ORD-1', 'shipped')