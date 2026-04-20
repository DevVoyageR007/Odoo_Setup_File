# -*- coding: utf-8 -*-
from odoo.exceptions import UserError
from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestEcommerceChannel(common.TransactionCase):

    def setUp(self):
        """Set up test data for e-commerce channel tests."""
        super().setUp()
        self.Channel = self.env['sd.ecommerce.channel']
        self.Mapping = self.env['sd.ecommerce.product.mapping']
        self.SyncLog = self.env['sd.ecommerce.sync.log']
        self.Product = self.env['product.product']

        self.warehouse = self.env.ref('stock.warehouse0')
        self.pricelist = self.env.ref('product.list0')

        self.test_product = self.Product.create({
            'name': 'Test Product',
            'default_code': 'TEST-SKU-001',
            'list_price': 100.0,
            'type': 'consu',
        })

        self.channel_rokomari = self.Channel.create({
            'name': 'Test Rokomari Channel',
            'code': 'ROKO',
            'platform': 'rokomari',
            'api_base_url': 'https://api.rokomari.com',
            'api_key': 'test-api-key-123',
            'rokomari_seller_id': 'SELLER-001',
            'default_warehouse_id': self.warehouse.id,
            'default_pricelist_id': self.pricelist.id,
            'stock_buffer_qty': 5,
        })

    def test_channel_creation(self):
        """UT-ECM-001: Channel creation with correct default values."""
        channel = self.channel_rokomari
        self.assertEqual(channel.name, 'Test Rokomari Channel')
        self.assertEqual(channel.code, 'ROKO')
        self.assertEqual(channel.platform, 'rokomari')
        self.assertEqual(channel.state, 'draft')
        self.assertEqual(channel.stock_buffer_qty, 5)

    def test_channel_state_workflow(self):
        """Test channel state transitions."""
        channel = self.channel_rokomari
        self.assertEqual(channel.state, 'draft')

        channel.write({'state': 'testing'})
        self.assertEqual(channel.state, 'testing')

        channel.action_activate()
        self.assertEqual(channel.state, 'active')

        channel.action_pause()
        self.assertEqual(channel.state, 'paused')

        channel.action_resume()
        self.assertEqual(channel.state, 'active')

    def test_channel_webhook_url(self):
        """Test webhook URL computation."""
        channel = self.channel_rokomari
        self.assertIn('/sd_ecommerce/webhook/', channel.webhook_url)
        self.assertIn(str(channel.id), channel.webhook_url)

    def test_product_mapping_creation(self):
        """Test product mapping with unique constraints."""
        mapping = self.Mapping.create({
            'channel_id': self.channel_rokomari.id,
            'product_id': self.test_product.id,
            'platform_sku': 'ROKO-SKU-001',
            'platform_name': 'Test Product Rokomari',
            'platform_price': 120.0,
            'platform_category': 'Books',
        })
        self.assertEqual(mapping.platform_sku, 'ROKO-SKU-001')
        self.assertEqual(mapping.sync_status, 'pending')
        self.assertTrue(mapping.sync_price)
        self.assertTrue(mapping.sync_stock)

    def test_product_mapping_unique_sku_constraint(self):
        """Test that duplicate SKU per channel is rejected."""
        self.Mapping.create({
            'channel_id': self.channel_rokomari.id,
            'product_id': self.test_product.id,
            'platform_sku': 'UNIQUE-SKU',
        })
        with self.assertRaises(Exception):
            product2 = self.Product.create({
                'name': 'Test Product 2',
                'default_code': 'TEST-SKU-002',
            })
            self.Mapping.create({
                'channel_id': self.channel_rokomari.id,
                'product_id': product2.id,
                'platform_sku': 'UNIQUE-SKU',
            })

    def test_sync_log_creation(self):
        """Test sync log record creation and computed fields."""
        from datetime import datetime, timedelta
        start = datetime.now()
        end = start + timedelta(seconds=30)
        log = self.SyncLog.create({
            'channel_id': self.channel_rokomari.id,
            'sync_type': 'order',
            'direction': 'import',
            'start_time': start,
            'end_time': end,
            'records_processed': 10,
            'records_success': 8,
            'state': 'done',
        })
        self.assertAlmostEqual(log.duration, 30.0, places=1)
        self.assertEqual(log.records_failed, 2)

    def test_connector_factory(self):
        """Test connector factory returns correct connector class."""
        channel = self.channel_rokomari
        connector = channel._get_connector()
        self.assertIsNotNone(connector)

    def test_connector_factory_invalid_platform(self):
        """Test connector factory raises error for website platform."""
        channel = self.Channel.create({
            'name': 'Test Website',
            'code': 'WEB',
            'platform': 'website',
        })
        with self.assertRaises(UserError):
            channel._get_connector()

    def test_cron_methods_dont_crash(self):
        """Test that cron methods execute without errors on empty data."""
        self.Channel._cron_sync_products()
        self.Channel._cron_import_orders()
        self.Channel._cron_sync_inventory()
        self.Channel._cron_refresh_foodpanda_tokens()

    def test_multiple_platforms(self):
        """Test creating channels for all platform types."""
        platforms = ['rokomari', 'othoba', 'foodpanda', 'chaldal', 'website']
        for platform in platforms:
            channel = self.Channel.create({
                'name': f'Test {platform}',
                'code': platform[:4].upper(),
                'platform': platform,
            })
            self.assertEqual(channel.platform, platform)