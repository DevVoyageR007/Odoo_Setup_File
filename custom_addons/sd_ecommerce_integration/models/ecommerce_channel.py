# -*- coding: utf-8 -*-
import json
import logging

import requests

from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

PLATFORM_SELECTION = [
    ('rokomari', 'Rokomari.com'),
    ('othoba', 'Othoba.com'),
    ('foodpanda', 'Foodpanda'),
    ('chaldal', 'Chaldal.com'),
    ('website', 'Company Website'),
]


class EcommerceChannel(models.Model):
    """E-commerce Channel for Bangladesh platform integration.

    Manages connections to Bangladesh e-commerce platforms (Rokomari, Othoba,
    Foodpanda, Chaldal) and the company website. Handles product sync, order
    import, inventory sync, and order status updates.

    Reference: INT-001 Section 2 (Platform Specifications)
    """
    _name = 'sd.ecommerce.channel'
    _description = 'E-commerce Channel'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    name = fields.Char(
        string='Channel Name',
        required=True,
        tracking=True,
    )
    code = fields.Char(
        string='Channel Code',
        required=True,
        size=10,
        tracking=True,
    )
    platform = fields.Selection(
        PLATFORM_SELECTION,
        string='Platform',
        required=True,
        tracking=True,
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('testing', 'Testing'),
        ('active', 'Active'),
        ('paused', 'Paused'),
    ], string='Status', default='draft', tracking=True)

    # API Configuration
    api_base_url = fields.Char(
        string='API Base URL',
        tracking=True,
    )
    api_key = fields.Char(
        string='API Key',
        tracking=True,
    )
    webhook_secret = fields.Char(
        string='Webhook Secret',
        tracking=True,
    )
    webhook_url = fields.Char(
        string='Webhook URL',
        compute='_compute_webhook_url',
    )

    # Platform-specific: Rokomari
    rokomari_seller_id = fields.Char(
        string='Rokomari Seller ID',
        tracking=True,
    )

    # Platform-specific: Othoba
    othoba_seller_token = fields.Char(
        string='Othoba Seller Token',
        tracking=True,
    )

    # Platform-specific: Foodpanda (OAuth 2.0)
    oauth_client_id = fields.Char(
        string='OAuth Client ID',
        tracking=True,
    )
    oauth_client_secret = fields.Char(
        string='OAuth Client Secret',
        tracking=True,
    )
    foodpanda_vendor_id = fields.Char(
        string='Foodpanda Vendor ID',
        tracking=True,
    )
    access_token = fields.Char(
        string='Access Token',
        readonly=True,
    )
    token_expiry = fields.Datetime(
        string='Token Expiry',
        readonly=True,
    )

    # Platform-specific: Chaldal
    chaldal_vendor_id = fields.Char(
        string='Chaldal Vendor ID',
        tracking=True,
    )

    # Default settings
    default_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Default Warehouse',
    )
    default_pricelist_id = fields.Many2one(
        'product.pricelist',
        string='Default Pricelist',
    )
    default_payment_term_id = fields.Many2one(
        'account.payment.term',
        string='Default Payment Term',
    )
    default_team_id = fields.Many2one(
        'crm.team',
        string='Default Sales Team',
    )
    stock_buffer_qty = fields.Integer(
        string='Stock Buffer Quantity',
        default=5,
        help='Quantity to subtract from available stock to prevent overselling.',
    )

    # Sync settings
    auto_sync_products = fields.Boolean(
        string='Auto Sync Products',
        default=True,
    )
    auto_import_orders = fields.Boolean(
        string='Auto Import Orders',
        default=True,
    )
    auto_sync_inventory = fields.Boolean(
        string='Auto Sync Inventory',
        default=True,
    )
    sync_interval = fields.Integer(
        string='Sync Interval (minutes)',
        default=15,
    )

    # Sync statistics
    last_product_sync = fields.Datetime(
        string='Last Product Sync',
        readonly=True,
    )
    last_order_sync = fields.Datetime(
        string='Last Order Sync',
        readonly=True,
    )
    last_inventory_sync = fields.Datetime(
        string='Last Inventory Sync',
        readonly=True,
    )
    total_products_synced = fields.Integer(
        string='Total Products Synced',
        compute='_compute_sync_stats',
    )
    total_orders_imported = fields.Integer(
        string='Total Orders Imported',
        compute='_compute_sync_stats',
    )

    # Related records
    product_mapping_ids = fields.One2many(
        'sd.ecommerce.product.mapping',
        'channel_id',
        string='Product Mappings',
    )
    sync_log_ids = fields.One2many(
        'sd.ecommerce.sync.log',
        'channel_id',
        string='Sync Logs',
    )

    @api.depends_context('uid')
    def _compute_webhook_url(self):
        """Compute the webhook URL for this channel."""
        base_url = self.env['ir.config_parameter'].sudo().get_param(
            'web.base.url', 'http://localhost:8069'
        )
        for rec in self:
            rec.webhook_url = f'{base_url}/sd_ecommerce/webhook/{rec.id}'

    def _compute_sync_stats(self):
        """Compute sync statistics from product mappings and sale orders."""
        for rec in self:
            rec.total_products_synced = self.env[
                'sd.ecommerce.product.mapping'
            ].search_count([
                ('channel_id', '=', rec.id),
                ('sync_status', '=', 'synced'),
            ])
            rec.total_orders_imported = self.env['sale.order'].search_count([
                ('ecommerce_channel_id', '=', rec.id),
            ])

    # --- Workflow Actions ---

    def action_test_connection(self):
        """Test API connection to the platform.

        Attempts a simple API call to verify credentials and connectivity.
        Updates channel state to 'testing' on success.

        Returns:
            dict: Action notification result.

        Raises:
            UserError: If connection test fails.
        """
        self.ensure_one()
        try:
            connector = self._get_connector()
            result = connector.test_connection()
            if result:
                self.write({'state': 'testing'})
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': _('Success'),
                        'message': _('Connection test successful!'),
                        'type': 'success',
                    }
                }
            raise UserError(_('Connection test failed.'))
        except Exception as e:
            raise UserError(_('Connection test failed: %s') % str(e))

    def action_activate(self):
        """Activate the channel for live sync operations."""
        self.ensure_one()
        self.write({'state': 'active'})

    def action_pause(self):
        """Pause all sync operations for this channel."""
        self.ensure_one()
        self.write({'state': 'paused'})

    def action_resume(self):
        """Resume sync operations for a paused channel."""
        self.ensure_one()
        self.write({'state': 'active'})

    def action_sync_products(self):
        """Manual trigger for product sync to this channel."""
        self.ensure_one()
        self.env['sd.ecommerce.product.sync'].sync_products_to_channel(self)

    def action_import_orders(self):
        """Manual trigger for order import from this channel."""
        self.ensure_one()
        self.env['sd.ecommerce.order.import'].import_orders_from_channel(self)

    def action_sync_inventory(self):
        """Manual trigger for inventory sync to this channel."""
        self.ensure_one()
        self.env['sd.ecommerce.product.sync'].sync_stock_to_channel(self)

    # --- Connector Factory ---

    def _get_connector(self):
        """Get the platform-specific connector instance.

        Returns the appropriate connector class based on the platform selection.

        Returns:
            BaseEcommerceConnector: Platform-specific connector instance.
        """
        self.ensure_one()
        connectors = {
            'rokomari': RokomariConnector,
            'othoba': OthobaConnector,
            'foodpanda': FoodpandaConnector,
            'chaldal': ChaldalConnector,
        }
        connector_class = connectors.get(self.platform)
        if not connector_class:
            raise UserError(
                _('No connector available for platform: %s') % self.platform
            )
        return connector_class(self)

    # --- Cron Methods ---

    @api.model
    def _cron_sync_products(self):
        """Cron: Sync products to all active channels."""
        channels = self.search([
            ('state', '=', 'active'),
            ('auto_sync_products', '=', True),
            ('platform', '!=', 'website'),
        ])
        for channel in channels:
            try:
                self.env['sd.ecommerce.product.sync'].sync_products_to_channel(
                    channel
                )
            except Exception as e:
                _logger.error(
                    'Product sync cron error for %s: %s',
                    channel.name, str(e)
                )

    @api.model
    def _cron_import_orders(self):
        """Cron: Import orders from all active channels."""
        channels = self.search([
            ('state', '=', 'active'),
            ('auto_import_orders', '=', True),
        ])
        for channel in channels:
            try:
                self.env[
                    'sd.ecommerce.order.import'
                ].import_orders_from_channel(channel)
            except Exception as e:
                _logger.error(
                    'Order import cron error for %s: %s',
                    channel.name, str(e)
                )

    @api.model
    def _cron_sync_inventory(self):
        """Cron: Sync inventory to all active channels."""
        channels = self.search([
            ('state', '=', 'active'),
            ('auto_sync_inventory', '=', True),
            ('platform', '!=', 'website'),
        ])
        for channel in channels:
            try:
                self.env['sd.ecommerce.product.sync'].sync_stock_to_channel(
                    channel
                )
            except Exception as e:
                _logger.error(
                    'Inventory sync cron error for %s: %s',
                    channel.name, str(e)
                )

    @api.model
    def _cron_refresh_foodpanda_tokens(self):
        """Cron: Refresh Foodpanda OAuth tokens before expiry."""
        channels = self.search([
            ('state', '=', 'active'),
            ('platform', '=', 'foodpanda'),
        ])
        for channel in channels:
            try:
                connector = channel._get_connector()
                connector.authenticate()
            except Exception as e:
                _logger.error(
                    'Foodpanda token refresh error for %s: %s',
                    channel.name, str(e)
                )


# --- Base Connector ---

class BaseEcommerceConnector:
    """Abstract base connector for e-commerce platforms.

    Provides common HTTP methods with retry logic and error handling.
    Subclasses must implement platform-specific transformation methods.

    Reference: INT-001 Section 3.1 (Base Connector)
    """

    MAX_RETRIES = 3
    RETRY_DELAY = 2

    def __init__(self, channel):
        """Initialize connector with channel record.

        Args:
            channel: sd.ecommerce.channel recordset.
        """
        self.channel = channel
        self.session = requests.Session()
        self.session.headers.update(self._get_headers())

    def _get_headers(self):
        """Return default HTTP headers for the platform.

        Returns:
            dict: HTTP headers.
        """
        return {'Content-Type': 'application/json'}

    def test_connection(self):
        """Test connectivity to the platform API.

        Returns:
            bool: True if connection successful.
        """
        return True

    def _make_request(self, method, endpoint, payload=None, params=None):
        """Execute an HTTP request with retry logic.

        Args:
            method: HTTP method ('GET', 'POST', 'PUT', 'PATCH').
            endpoint: API endpoint path.
            payload: Request body data.
            params: Query parameters.

        Returns:
            dict: JSON response data.

        Raises:
            Exception: On request failure after max retries.
        """
        url = f'{self.channel.api_base_url}{endpoint}'
        for attempt in range(self.MAX_RETRIES):
            try:
                response = self.session.request(
                    method, url, json=payload, params=params, timeout=30
                )
                response.raise_for_status()
                return response.json()
            except requests.exceptions.RequestException as e:
                if attempt < self.MAX_RETRIES - 1:
                    import time
                    time.sleep(self.RETRY_DELAY * (attempt + 1))
                    continue
                _logger.error(
                    'API request failed after %d retries: %s',
                    self.MAX_RETRIES, str(e)
                )
                raise

    def fetch_orders(self, **kwargs):
        """Fetch orders from the platform.

        Args:
            **kwargs: Platform-specific filter parameters.

        Returns:
            list: Standardized order data dicts.
        """
        raise NotImplementedError

    def push_product(self, product_data):
        """Push/update a product on the platform.

        Args:
            product_data: Standardized product data dict.

        Returns:
            dict: Platform response.
        """
        raise NotImplementedError

    def push_stock(self, sku, quantity):
        """Push stock quantity for a product to the platform.

        Args:
            sku: Product SKU on the platform.
            quantity: Available stock quantity.

        Returns:
            dict: Platform response.
        """
        raise NotImplementedError

    def push_order_status(self, platform_order_id, status, tracking=None):
        """Push order status update to the platform.

        Args:
            platform_order_id: Order ID on the platform.
            status: New status value.
            tracking: Tracking number (optional).

        Returns:
            dict: Platform response.
        """
        raise NotImplementedError

    def _transform_order(self, raw_order):
        """Transform platform-specific order to standardized format.

        Args:
            raw_order: Raw order data from platform API.

        Returns:
            dict: Standardized order data.
        """
        raise NotImplementedError


# --- Rokomari Connector ---

class RokomariConnector(BaseEcommerceConnector):
    """Rokomari.com API Connector.

    Authentication: API Key in headers.
    Reference: INT-001 Section 2.1
    """

    def _get_headers(self):
        """Return Rokomari-specific headers with API key."""
        return {
            'Content-Type': 'application/json',
            'X-API-KEY': self.channel.api_key,
            'X-Seller-ID': self.channel.rokomari_seller_id or '',
        }

    def test_connection(self):
        """Test Rokomari API connectivity."""
        try:
            result = self._make_request('GET', '/api/v1/seller/profile')
            return bool(result)
        except Exception:
            return False

    def fetch_orders(self, **kwargs):
        """Fetch orders from Rokomari.

        Returns list of standardized order dicts.
        """
        params = {
            'status': kwargs.get('status', 'pending'),
            'page': kwargs.get('page', 1),
            'limit': kwargs.get('limit', 50),
        }
        result = self._make_request('GET', '/api/v1/seller/orders', params=params)
        orders = result.get('data', result.get('orders', []))
        return [self._transform_order(o) for o in orders]

    def push_product(self, product_data):
        """Push product to Rokomari."""
        payload = {
            'sku': product_data.get('sku'),
            'name': product_data.get('name'),
            'description': product_data.get('description'),
            'price': product_data.get('price'),
            'stock': product_data.get('stock'),
            'category': product_data.get('category'),
            'weight': product_data.get('weight'),
            'barcode': product_data.get('barcode'),
        }
        return self._make_request('POST', '/api/v1/seller/products', payload=payload)

    def push_stock(self, sku, quantity):
        """Push stock to Rokomari."""
        payload = {'sku': sku, 'stock': quantity}
        return self._make_request('PUT', '/api/v1/seller/products/stock', payload=payload)

    def push_order_status(self, platform_order_id, status, tracking=None):
        """Push order status to Rokomari."""
        payload = {
            'order_id': platform_order_id,
            'status': status,
        }
        if tracking:
            payload['tracking_number'] = tracking
        return self._make_request(
            'PUT', f'/api/v1/seller/orders/{platform_order_id}/status',
            payload=payload,
        )

    def _transform_order(self, raw_order):
        """Transform Rokomari order to standardized format."""
        items = raw_order.get('items', [])
        return {
            'platform_order_id': str(raw_order.get('order_id', '')),
            'order_date': raw_order.get('order_date', ''),
            'customer': {
                'name': raw_order.get('customer', {}).get('name', ''),
                'phone': raw_order.get('customer', {}).get('phone', ''),
                'email': raw_order.get('customer', {}).get('email', ''),
                'address': raw_order.get('customer', {}).get('address', ''),
            },
            'items': [{
                'sku': item.get('sku', ''),
                'quantity': item.get('quantity', 0),
                'unit_price': item.get('unit_price', 0.0),
                'name': item.get('name', ''),
            } for item in items],
            'total': raw_order.get('total', 0.0),
            'shipping_charge': raw_order.get('shipping_charge', 0.0),
            'status': raw_order.get('status', 'pending'),
            'payment_method': raw_order.get('payment_method', 'cod'),
            'raw_data': raw_order,
        }


# --- Othoba Connector ---

class OthobaConnector(BaseEcommerceConnector):
    """Othoba.com Seller API Connector.

    Authentication: Seller Token in headers.
    Reference: INT-001 Section 2.2
    """

    def _get_headers(self):
        """Return Othoba-specific headers with seller token."""
        return {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.channel.othoba_seller_token}',
        }

    def test_connection(self):
        """Test Othoba API connectivity."""
        try:
            result = self._make_request('GET', '/api/seller/profile')
            return bool(result)
        except Exception:
            return False

    def fetch_orders(self, **kwargs):
        """Fetch orders from Othoba."""
        params = {
            'status': kwargs.get('status', 'NEW'),
            'page': kwargs.get('page', 1),
            'size': kwargs.get('limit', 50),
        }
        result = self._make_request(
            'GET', '/api/seller/orders', params=params
        )
        orders = result.get('content', result.get('orders', []))
        return [self._transform_order(o) for o in orders]

    def push_product(self, product_data):
        """Push product to Othoba."""
        payload = {
            'sellerSku': product_data.get('sku'),
            'productName': product_data.get('name'),
            'description': product_data.get('description'),
            'price': product_data.get('price'),
            'stockQuantity': product_data.get('stock'),
            'categoryName': product_data.get('category'),
        }
        return self._make_request('POST', '/api/seller/products', payload=payload)

    def push_stock(self, sku, quantity):
        """Push stock to Othoba."""
        payload = {'sellerSku': sku, 'stockQuantity': quantity}
        return self._make_request(
            'PUT', '/api/seller/products/stock', payload=payload
        )

    def push_order_status(self, platform_order_id, status, tracking=None):
        """Push order status to Othoba."""
        payload = {'orderId': platform_order_id, 'orderStatus': status}
        if tracking:
            payload['trackingNumber'] = tracking
        return self._make_request(
            'PUT', f'/api/seller/orders/{platform_order_id}/status',
            payload=payload,
        )

    def _transform_order(self, raw_order):
        """Transform Othoba order to standardized format."""
        items = raw_order.get('orderItems', [])
        return {
            'platform_order_id': str(raw_order.get('orderId', '')),
            'order_date': raw_order.get('createdAt', ''),
            'customer': {
                'name': raw_order.get('buyer', {}).get('name', ''),
                'phone': raw_order.get('buyer', {}).get('mobile', ''),
                'email': raw_order.get('buyer', {}).get('email', ''),
                'address': raw_order.get('shippingAddress', {}).get('fullAddress', ''),
            },
            'items': [{
                'sku': item.get('sellerSku', ''),
                'quantity': item.get('qty', 0),
                'unit_price': item.get('price', 0.0),
                'name': item.get('productName', ''),
            } for item in items],
            'total': raw_order.get('orderTotal', 0.0),
            'shipping_charge': raw_order.get('shippingCharge', 0.0),
            'status': raw_order.get('orderStatus', 'NEW'),
            'payment_method': raw_order.get('paymentMethod', 'cod'),
            'raw_data': raw_order,
        }


# --- Foodpanda Connector ---

class FoodpandaConnector(BaseEcommerceConnector):
    """Foodpanda Vendor API Connector with OAuth 2.0.

    Authentication: OAuth 2.0 client credentials flow.
    Reference: INT-001 Section 2.3
    """

    def _get_headers(self):
        """Return Foodpanda-specific headers with access token."""
        return {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.channel.access_token or ""}',
        }

    def authenticate(self):
        """Authenticate with Foodpanda OAuth 2.0.

        Obtains access token using client credentials grant type.
        """
        if not self.channel.oauth_client_id or not self.channel.oauth_client_secret:
            return
        try:
            response = requests.post(
                f'{self.channel.api_base_url}/oauth/token',
                data={
                    'grant_type': 'client_credentials',
                    'client_id': self.channel.oauth_client_id,
                    'client_secret': self.channel.oauth_client_secret,
                },
                timeout=30,
            )
            response.raise_for_status()
            token_data = response.json()
            from datetime import timedelta
            self.channel.write({
                'access_token': token_data.get('access_token'),
                'token_expiry': fields.Datetime.now() + timedelta(
                    seconds=token_data.get('expires_in', 3600)
                ),
            })
            self.session.headers.update({
                'Authorization': f'Bearer {token_data.get("access_token")}',
            })
        except Exception as e:
            _logger.error('Foodpanda OAuth error: %s', str(e))

    def test_connection(self):
        """Test Foodpanda API connectivity."""
        try:
            if not self.channel.access_token:
                self.authenticate()
            result = self._make_request('GET', '/api/v1/vendor/profile')
            return bool(result)
        except Exception:
            return False

    def fetch_orders(self, **kwargs):
        """Fetch orders from Foodpanda."""
        params = {
            'status': kwargs.get('status', 'new'),
            'page': kwargs.get('page', 1),
            'limit': kwargs.get('limit', 50),
        }
        result = self._make_request(
            'GET', '/api/v1/vendor/orders', params=params
        )
        orders = result.get('data', result.get('orders', []))
        return [self._transform_order(o) for o in orders]

    def push_product(self, product_data):
        """Push product to Foodpanda."""
        payload = {
            'sku': product_data.get('sku'),
            'name': product_data.get('name'),
            'description': product_data.get('description'),
            'price': product_data.get('price'),
            'quantity': product_data.get('stock'),
            'category_id': product_data.get('category'),
        }
        return self._make_request('POST', '/api/v1/vendor/products', payload=payload)

    def push_stock(self, sku, quantity):
        """Push stock to Foodpanda."""
        payload = {'sku': sku, 'quantity': quantity}
        return self._make_request(
            'PUT', '/api/v1/vendor/products/stock', payload=payload
        )

    def push_order_status(self, platform_order_id, status, tracking=None):
        """Push order status to Foodpanda."""
        payload = {'order_id': platform_order_id, 'status': status}
        return self._make_request(
            'PUT', f'/api/v1/vendor/orders/{platform_order_id}/status',
            payload=payload,
        )

    def _transform_order(self, raw_order):
        """Transform Foodpanda order to standardized format."""
        items = raw_order.get('items', [])
        customer = raw_order.get('customer', {})
        payment = raw_order.get('payment', {})
        return {
            'platform_order_id': str(raw_order.get('order_id', '')),
            'order_date': raw_order.get('created_at', ''),
            'customer': {
                'name': customer.get('name', ''),
                'phone': customer.get('phone', ''),
                'email': customer.get('email', ''),
                'address': customer.get('address', ''),
            },
            'items': [{
                'sku': item.get('sku', ''),
                'quantity': item.get('quantity', 0),
                'unit_price': item.get('unit_price', 0.0),
                'name': item.get('name', ''),
            } for item in items],
            'total': payment.get('total', 0.0),
            'shipping_charge': payment.get('delivery_fee', 0.0),
            'status': raw_order.get('status', 'new'),
            'payment_method': payment.get('method', 'cod'),
            'raw_data': raw_order,
        }


# --- Chaldal Connector ---

class ChaldalConnector(BaseEcommerceConnector):
    """Chaldal.com Vendor API Connector.

    Authentication: API Key with Vendor ID.
    Reference: INT-001 Section 2.4
    """

    def _get_headers(self):
        """Return Chaldal-specific headers with API key and vendor ID."""
        return {
            'Content-Type': 'application/json',
            'X-API-KEY': self.channel.api_key,
            'X-Vendor-ID': self.channel.chaldal_vendor_id or '',
        }

    def test_connection(self):
        """Test Chaldal API connectivity."""
        try:
            result = self._make_request('GET', '/api/vendor/profile')
            return bool(result)
        except Exception:
            return False

    def fetch_orders(self, **kwargs):
        """Fetch orders from Chaldal."""
        params = {
            'status': kwargs.get('status', 'pending'),
            'page': kwargs.get('page', 1),
            'limit': kwargs.get('limit', 50),
        }
        result = self._make_request(
            'GET', '/api/vendor/orders', params=params
        )
        orders = result.get('orders', result.get('data', []))
        return [self._transform_order(o) for o in orders]

    def push_product(self, product_data):
        """Push product to Chaldal."""
        payload = {
            'sku': product_data.get('sku'),
            'name': product_data.get('name'),
            'description': product_data.get('description'),
            'price': product_data.get('price'),
            'quantity': product_data.get('stock'),
            'category': product_data.get('category'),
        }
        return self._make_request('POST', '/api/vendor/products', payload=payload)

    def push_stock(self, sku, quantity):
        """Push stock to Chaldal."""
        payload = {'sku': sku, 'quantity': quantity}
        return self._make_request(
            'PUT', '/api/vendor/products/stock', payload=payload
        )

    def push_order_status(self, platform_order_id, status, tracking=None):
        """Push order status to Chaldal."""
        payload = {
            'order_id': platform_order_id,
            'status': status,
        }
        if tracking:
            payload['tracking_number'] = tracking
        return self._make_request(
            'PUT', f'/api/vendor/orders/{platform_order_id}/status',
            payload=payload,
        )

    def _transform_order(self, raw_order):
        """Transform Chaldal order to standardized format."""
        items = raw_order.get('items', [])
        return {
            'platform_order_id': str(raw_order.get('order_id', '')),
            'order_date': raw_order.get('created_at', ''),
            'customer': {
                'name': raw_order.get('customer', {}).get('name', ''),
                'phone': raw_order.get('customer', {}).get('phone', ''),
                'email': raw_order.get('customer', {}).get('email', ''),
                'address': raw_order.get('customer', {}).get('address', ''),
            },
            'items': [{
                'sku': item.get('sku', ''),
                'quantity': item.get('quantity', 0),
                'unit_price': item.get('unit_price', 0.0),
                'name': item.get('name', ''),
            } for item in items],
            'total': raw_order.get('total', 0.0),
            'shipping_charge': raw_order.get('shipping_charge', 0.0),
            'status': raw_order.get('status', 'pending'),
            'payment_method': raw_order.get('payment_method', 'cod'),
            'raw_data': raw_order,
        }


# --- Transient Sync Helpers ---

class EcommerceProductSync(models.TransientModel):
    """Transient helper for product sync operations.

    Handles pushing product data and stock to e-commerce platforms.
    """
    _name = 'sd.ecommerce.product.sync'
    _description = 'E-commerce Product Sync Helper'

    @api.model
    def sync_products_to_channel(self, channel):
        """Sync all active product mappings to the specified channel.

        Args:
            channel: sd.ecommerce.channel recordset.
        """
        mappings = self.env['sd.ecommerce.product.mapping'].search([
            ('channel_id', '=', channel.id),
            ('sync_price', '=', True),
        ])
        connector = channel._get_connector()
        for mapping in mappings:
            try:
                product = mapping.product_id
                product_data = {
                    'sku': mapping.platform_sku or product.default_code,
                    'name': mapping.platform_name or product.name,
                    'description': product.description_sale or '',
                    'price': mapping.platform_price or product.list_price,
                    'stock': max(
                        0,
                        product.qty_available - channel.stock_buffer_qty
                    ),
                    'category': product.categ_id.name,
                    'weight': product.weight,
                    'barcode': product.barcode,
                }
                connector.push_product(product_data)
                mapping.write({
                    'sync_status': 'synced',
                    'last_sync': fields.Datetime.now(),
                })
            except Exception as e:
                _logger.error(
                    'Product sync error for %s: %s',
                    mapping.display_name, str(e)
                )
                mapping.write({'sync_status': 'error'})
        channel.write({'last_product_sync': fields.Datetime.now()})

    @api.model
    def sync_stock_to_channel(self, channel):
        """Sync stock quantities to the specified channel.

        Applies stock buffer to prevent overselling.

        Args:
            channel: sd.ecommerce.channel recordset.
        """
        mappings = self.env['sd.ecommerce.product.mapping'].search([
            ('channel_id', '=', channel.id),
            ('sync_stock', '=', True),
        ])
        connector = channel._get_connector()
        for mapping in mappings:
            try:
                product = mapping.product_id
                sync_qty = max(
                    0,
                    product.qty_available - channel.stock_buffer_qty
                )
                connector.push_stock(
                    mapping.platform_sku or product.default_code, sync_qty
                )
                mapping.write({'last_sync': fields.Datetime.now()})
            except Exception as e:
                _logger.error(
                    'Stock sync error for %s: %s',
                    mapping.display_name, str(e)
                )
        channel.write({'last_inventory_sync': fields.Datetime.now()})


class EcommerceOrderImport(models.TransientModel):
    """Transient helper for order import operations.

    Handles importing orders from e-commerce platforms and creating
    corresponding sale orders in Odoo.
    """
    _name = 'sd.ecommerce.order.import'
    _description = 'E-commerce Order Import Helper'

    @api.model
    def import_orders_from_channel(self, channel):
        """Import orders from the specified channel.

        Fetches orders from the platform, transforms them to standardized
        format, and creates sale orders in Odoo.

        Args:
            channel: sd.ecommerce.channel recordset.

        Returns:
            int: Number of orders successfully imported.
        """
        connector = channel._get_connector()
        orders = connector.fetch_orders()
        imported = 0

        for order_data in orders:
            platform_order_id = order_data.get('platform_order_id', '')
            if not platform_order_id:
                continue

            existing = self.env['sale.order'].search([
                ('ecommerce_channel_id', '=', channel.id),
                ('ecommerce_order_id', '=', platform_order_id),
            ], limit=1)
            if existing:
                continue

            try:
                sale_order = self._create_sale_order(channel, order_data)
                if sale_order:
                    imported += 1
            except Exception as e:
                _logger.error(
                    'Order import error for %s/%s: %s',
                    channel.name, platform_order_id, str(e)
                )

        channel.write({'last_order_sync': fields.Datetime.now()})
        return imported

    @api.model
    def _create_sale_order(self, channel, order_data):
        """Create a sale order from standardized order data.

        Args:
            channel: sd.ecommerce.channel recordset.
            order_data: Standardized order data dict.

        Returns:
            sale.order: Created sale order recordset.
        """
        partner = self._find_or_create_partner(order_data.get('customer', {}))
        sale_line_data = []

        for item in order_data.get('items', []):
            product = self._find_product(channel, item.get('sku', ''))
            if product:
                sale_line_data.append((0, 0, {
                    'product_id': product.id,
                    'product_uom_qty': item.get('quantity', 1),
                    'price_unit': item.get('unit_price', 0.0),
                    'name': item.get('name', product.name),
                }))

        if not sale_line_data:
            return None

        order_vals = {
            'partner_id': partner.id,
            'ecommerce_channel_id': channel.id,
            'ecommerce_platform': channel.platform,
            'ecommerce_order_id': order_data.get('platform_order_id', ''),
            'ecommerce_status': order_data.get('status', 'pending'),
            'ecommerce_payment_method': order_data.get('payment_method', 'cod'),
            'ecommerce_raw_data': json.dumps(
                order_data.get('raw_data', {}), default=str
            ),
            'client_order_ref': order_data.get('platform_order_id', ''),
            'warehouse_id': channel.default_warehouse_id.id or False,
            'pricelist_id': channel.default_pricelist_id.id or False,
            'payment_term_id': channel.default_payment_term_id.id or False,
            'team_id': channel.default_team_id.id or False,
            'order_line': sale_line_data,
        }
        return self.env['sale.order'].sudo().create(order_vals)

    @api.model
    def _find_or_create_partner(self, customer_data):
        """Find or create a partner from customer data.

        Uses phone number as primary match criterion. Creates partner
        with Bangladesh country if new.

        Args:
            customer_data: Customer data dict with name, phone, email, address.

        Returns:
            res.partner: Found or created partner recordset.
        """
        phone = customer_data.get('phone', '')
        if phone:
            partner = self.env['res.partner'].search([
                ('phone', '=', phone),
                ('company_id', 'in', [False, self.env.company.id]),
            ], limit=1)
            if partner:
                return partner

        bangladesh = self.env.ref('base.bd', raise_if_not_found=False)
        partner_vals = {
            'name': customer_data.get('name', 'E-commerce Customer'),
            'phone': phone,
            'email': customer_data.get('email', ''),
            'street': customer_data.get('address', ''),
            'country_id': bangladesh.id if bangladesh else False,
            'customer_rank': 1,
            'company_id': self.env.company.id,
        }
        return self.env['res.partner'].sudo().create(partner_vals)

    @api.model
    def _find_product(self, channel, sku):
        """Find a product by SKU via product mapping.

        Args:
            channel: sd.ecommerce.channel recordset.
            sku: Platform SKU to look up.

        Returns:
            product.product: Found product or empty recordset.
        """
        mapping = self.env['sd.ecommerce.product.mapping'].search([
            ('channel_id', '=', channel.id),
            ('platform_sku', '=', sku),
        ], limit=1)
        if mapping:
            return mapping.product_id

        product = self.env['product.product'].search([
            ('default_code', '=', sku),
        ], limit=1)
        return product