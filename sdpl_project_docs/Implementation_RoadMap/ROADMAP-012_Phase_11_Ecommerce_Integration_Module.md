# Phase 11: E-commerce Integration Module (sd_ecommerce_integration)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-012 |
| **Version** | 2.0 |
| **Phase Number** | Phase 11 |
| **Phase Duration** | Week 20 - Week 22 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Revised Date** | 2026-02-08 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 3 |
| **Change Log** | v2.0 - Replaced WooCommerce/Shopify with Bangladesh platforms (Rokomari, Othoba, Foodpanda, Chaldal, Company Website) per RFP Section 10.1 and INT-001 |

> **v2.0 Technology Stack Update (March 01, 2026):** This document also aligns with the 3-tier module strategy. The platform connector framework leverages OCA `connector` for bi-directional sync patterns and `base_rest` for REST API standardization. Async order import processing uses OCA `queue_job`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Implement Foodpanda Q-Commerce API integration (OAuth 2.0) | Critical |
| 2 | Implement Rokomari.com marketplace API integration | Critical |
| 3 | Implement Othoba.com marketplace API integration | Critical |
| 4 | Implement Chaldal.com grocery platform API integration | High |
| 5 | Implement Company Website (Odoo-native) integration | Medium |
| 6 | Create standardized order import with platform-specific transformers | Critical |
| 7 | Implement real-time inventory sync to all platforms | Critical |
| 8 | Create webhook handlers for Foodpanda real-time events | High |
| 9 | Create unified sync monitoring dashboard | Medium |
| 10 | Achieve 80%+ test coverage | High |

> **Reference:** RFP Section 2.2.3, RFP Section 10.1, INT-001 Sections 1-8

### 1.2 Integration Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                      SMART DISTRIBUTION ERP                          │
│                          (Odoo 19 CE)                                │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │                sd_ecommerce_integration                        │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌───────────────────┐    │  │
│  │  │ Product      │  │ Order        │  │ Inventory         │    │  │
│  │  │ Sync         │  │ Import       │  │ Sync              │    │  │
│  │  └──────┬───────┘  └──────┬───────┘  └────────┬──────────┘    │  │
│  │         │                 │                    │               │  │
│  │  ┌──────┴─────────────────┴────────────────────┴────────────┐  │  │
│  │  │              Base Connector Layer (ABC)                   │  │  │
│  │  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐    │  │  │
│  │  │  │Rokomari  │ │ Othoba   │ │Foodpanda │ │ Chaldal  │    │  │  │
│  │  │  │Connector │ │Connector │ │Connector │ │Connector │    │  │  │
│  │  │  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘    │  │  │
│  │  │       │            │            │            │           │  │  │
│  │  │  ┌────┴────────────┴────────────┴────────────┴────────┐  │  │  │
│  │  │  │         Message Queue (Redis)                       │  │  │  │
│  │  │  └─────────────────────────────────────────────────────┘  │  │  │
│  │  └───────────────────────────────────────────────────────────┘  │  │
│  │                                                                 │  │
│  │  ┌──────────────────────────────────────────┐                   │  │
│  │  │  Company Website (Odoo Native D2C)       │                   │  │
│  │  │  Direct Odoo model integration           │                   │  │
│  │  └──────────────────────────────────────────┘                   │  │
│  └─────────────────────────────────────────────────────────────────┘  │
└───────────┬──────────┬──────────┬──────────┬─────────────────────────┘
            │          │          │          │
   ┌────────┴───┐ ┌────┴────┐ ┌──┴───────┐ ┌┴─────────┐
   │ Rokomari   │ │ Othoba  │ │Foodpanda │ │ Chaldal  │
   │ REST API   │ │Seller   │ │Q-Commerce│ │ Vendor   │
   │ (API Key)  │ │API      │ │API       │ │ API      │
   │            │ │(API Key)│ │(OAuth2.0)│ │(API Key) │
   └────────────┘ └─────────┘ └──────────┘ └──────────┘
```

> **Reference:** INT-001 Section 1.3 Integration Architecture

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | sd_ecommerce_integration module | Odoo Module |
| 2 | Base connector abstract class (BaseEcommerceConnector) | Python |
| 3 | Rokomari.com connector | Python |
| 4 | Othoba.com connector | Python |
| 5 | Foodpanda connector (OAuth 2.0) | Python |
| 6 | Chaldal.com connector | Python |
| 7 | Company Website integration (Odoo-native) | Python |
| 8 | Standardized order import service with platform transformers | Python |
| 9 | Inventory sync service (stock push to all platforms) | Python |
| 10 | Webhook handlers (Foodpanda, Rokomari, Othoba) | Python |
| 11 | Sync monitoring dashboard | QWeb Views |
| 12 | Integration test suite | Python |
| 13 | API documentation | Markdown |

### 1.4 Platform Priority & Phasing

Per INT-001 Section 8.1, platforms are implemented in this order:

| Sub-Phase | Platform | Duration | Auth Method | Priority |
|-----------|----------|----------|-------------|----------|
| 11.A | Foodpanda | 3 days | OAuth 2.0 | Critical |
| 11.B | Rokomari.com | 2 days | API Key + Bearer | Critical |
| 11.C | Othoba.com | 2 days | API Key + Seller Token | Critical |
| 11.D | Chaldal.com | 2 days | API Key | High |
| 11.E | Company Website | 1 day | Odoo Native / Session | Medium |

> **Reference:** INT-001 Section 8.1 Implementation Phases

---

## 2. Milestone 1: Module Structure & Configuration

### 2.1 Module Manifest

```python
# __manifest__.py
{
    'name': 'SD E-commerce Integration',
    'version': '19.0.2.0.0',
    'category': 'Sales/E-commerce',
    'summary': 'Bangladesh E-commerce Platform Integration for Smart Distribution',
    'description': """
        E-commerce Integration Module
        =============================
        * Rokomari.com Integration (Marketplace)
        * Othoba.com Integration (General Marketplace)
        * Foodpanda Integration (Quick Commerce, OAuth 2.0)
        * Chaldal.com Integration (Online Grocery)
        * Company Website Integration (Odoo Native D2C)
        * Standardized Order Import
        * Real-time Inventory Synchronization
        * Webhook Event Handlers
        * Unified Sync Monitoring Dashboard

        Target Platforms (per RFP Section 10.1):
        - Rokomari.com
        - Othoba.com (Pran-RFL Group)
        - Foodpanda (Delivery Hero Q-Commerce)
        - Chaldal.com
        - Smart Distribution Company Website
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'sale',
        'stock',
        'product',
        'contacts',
        'website_sale',  # For Company Website D2C integration
    ],
    'data': [
        'security/ecommerce_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_cron_data.xml',
        'data/platform_config_data.xml',
        'views/ecommerce_channel_views.xml',
        'views/ecommerce_product_views.xml',
        'views/ecommerce_order_views.xml',
        'views/ecommerce_sync_log_views.xml',
        'views/ecommerce_dashboard_views.xml',
        'views/menus.xml',
        'wizards/sync_wizard_views.xml',
    ],
    'demo': [
        'demo/demo_data.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### 2.2 E-commerce Channel Model

```python
# models/ecommerce_channel.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError
import requests
import json
import hmac
import hashlib
import base64
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class EcommerceChannel(models.Model):
    """E-commerce Sales Channel for Bangladesh Platforms"""
    _name = 'sd.ecommerce.channel'
    _description = 'E-commerce Sales Channel'
    _inherit = ['mail.thread', 'sd.mixin.audit']

    name = fields.Char(string='Channel Name', required=True)
    code = fields.Char(string='Code', required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    # Platform Configuration - Bangladesh E-commerce Platforms
    # Reference: RFP Section 10.1, INT-001 Section 1.1
    platform = fields.Selection([
        ('rokomari', 'Rokomari.com'),
        ('othoba', 'Othoba.com'),
        ('foodpanda', 'Foodpanda'),
        ('chaldal', 'Chaldal.com'),
        ('website', 'Company Website'),
    ], string='Platform', required=True)

    # Connection Settings (Common)
    api_base_url = fields.Char(string='API Base URL', required=True)
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret / Seller ID')

    # Rokomari-Specific Fields
    # Reference: INT-001 Section 2.1
    rokomari_seller_id = fields.Char(string='Rokomari Seller ID')

    # Othoba-Specific Fields
    # Reference: INT-001 Section 2.2
    othoba_seller_token = fields.Char(string='Othoba Seller Token')

    # Foodpanda-Specific Fields (OAuth 2.0)
    # Reference: INT-001 Section 2.3
    oauth_client_id = fields.Char(string='OAuth Client ID')
    oauth_client_secret = fields.Char(string='OAuth Client Secret')
    access_token = fields.Char(string='Access Token')
    token_expiry = fields.Datetime(string='Token Expiry')
    foodpanda_vendor_id = fields.Char(string='Foodpanda Vendor ID')

    # Chaldal-Specific Fields
    # Reference: INT-001 Section 2.4
    chaldal_vendor_id = fields.Char(string='Chaldal Vendor ID')

    # Company Website (Odoo Native)
    # Reference: INT-001 Section 2.5
    website_id = fields.Many2one('website', string='Odoo Website')

    # Webhook Configuration
    webhook_secret = fields.Char(string='Webhook Secret')
    webhook_url = fields.Char(string='Webhook URL', compute='_compute_webhook_url')

    # Sync Settings
    auto_sync_products = fields.Boolean(string='Auto Sync Products', default=True)
    auto_import_orders = fields.Boolean(string='Auto Import Orders', default=True)
    auto_sync_inventory = fields.Boolean(string='Auto Sync Inventory', default=True)
    sync_interval = fields.Integer(string='Sync Interval (minutes)', default=15,
                                   help='RFP requires 15-30 minute sync interval')

    # Stock Buffer (to prevent overselling per RFP Section 10.1)
    stock_buffer_qty = fields.Integer(
        string='Stock Buffer Quantity', default=5,
        help='Safety buffer to prevent overselling across platforms'
    )

    # Default Values
    default_warehouse_id = fields.Many2one('stock.warehouse', string='Default Warehouse')
    default_pricelist_id = fields.Many2one('product.pricelist', string='Default Pricelist')
    default_payment_term_id = fields.Many2one('account.payment.term', string='Payment Terms')
    default_team_id = fields.Many2one('crm.team', string='Sales Team')

    # Mapping
    product_mapping_ids = fields.One2many(
        'sd.ecommerce.product.mapping', 'channel_id', string='Product Mappings'
    )

    # Statistics
    last_product_sync = fields.Datetime(string='Last Product Sync')
    last_order_sync = fields.Datetime(string='Last Order Sync')
    last_inventory_sync = fields.Datetime(string='Last Inventory Sync')
    total_products_synced = fields.Integer(compute='_compute_statistics')
    total_orders_imported = fields.Integer(compute='_compute_statistics')

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('testing', 'Testing'),
        ('active', 'Active'),
        ('paused', 'Paused'),
    ], default='draft', tracking=True)

    _sql_constraints = [
        ('code_uniq', 'unique(code, company_id)', 'Channel code must be unique per company!')
    ]

    @api.depends('code')
    def _compute_webhook_url(self):
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for channel in self:
            if channel.code and channel.platform:
                channel.webhook_url = f"{base_url}/ecommerce/webhook/{channel.platform}/{channel.code}"
            else:
                channel.webhook_url = False

    def _compute_statistics(self):
        for channel in self:
            channel.total_products_synced = self.env['sd.ecommerce.product.mapping'].search_count([
                ('channel_id', '=', channel.id)
            ])
            channel.total_orders_imported = self.env['sale.order'].search_count([
                ('ecommerce_channel_id', '=', channel.id)
            ])

    def action_test_connection(self):
        """Test API connection to the Bangladesh e-commerce platform."""
        self.ensure_one()
        connector = self._get_connector()
        try:
            result = connector.test_connection()
            if result:
                self.write({'state': 'testing'})
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': _('Connection Successful'),
                        'message': _('Successfully connected to %s') % self.name,
                        'type': 'success',
                    }
                }
        except Exception as e:
            raise UserError(_('Connection failed: %s') % str(e))

    def action_activate(self):
        """Activate channel."""
        self.write({'state': 'active'})

    def action_pause(self):
        """Pause channel."""
        self.write({'state': 'paused'})

    def _get_connector(self):
        """
        Get the appropriate API connector for the Bangladesh e-commerce platform.
        Reference: INT-001 Section 3.1 Base Connector Class
        """
        self.ensure_one()
        if self.platform == 'rokomari':
            return RokomariConnector(self)
        elif self.platform == 'othoba':
            return OthobaConnector(self)
        elif self.platform == 'foodpanda':
            return FoodpandaConnector(self)
        elif self.platform == 'chaldal':
            return ChaldalConnector(self)
        elif self.platform == 'website':
            return CompanyWebsiteConnector(self)
        else:
            raise UserError(_('Unknown platform: %s') % self.platform)
```

### 2.3 Base Connector (Abstract)

```python
# connectors/base_connector.py
from abc import ABC, abstractmethod
import requests
import logging
import time
import functools

_logger = logging.getLogger(__name__)

# Reference: INT-001 Section 5.2 Retry Strategy
RETRY_CONFIG = {
    'max_retries': 3,
    'initial_delay': 1,  # seconds
    'backoff_multiplier': 2,
    'max_delay': 60,
}


def retry_with_backoff(func):
    """Decorator for retry with exponential backoff.
    Reference: INT-001 Section 5.2
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        delay = RETRY_CONFIG['initial_delay']
        for attempt in range(RETRY_CONFIG['max_retries']):
            try:
                return func(*args, **kwargs)
            except (requests.exceptions.Timeout,
                    requests.exceptions.ConnectionError) as e:
                if attempt == RETRY_CONFIG['max_retries'] - 1:
                    raise
                _logger.warning(
                    f"Request failed (attempt {attempt + 1}/{RETRY_CONFIG['max_retries']}): {e}"
                )
                time.sleep(delay)
                delay = min(
                    delay * RETRY_CONFIG['backoff_multiplier'],
                    RETRY_CONFIG['max_delay']
                )
    return wrapper


class BaseEcommerceConnector(ABC):
    """
    Abstract base class for all Bangladesh e-commerce platform connectors.
    Reference: INT-001 Section 3.1
    """

    def __init__(self, channel):
        self.channel = channel
        self.base_url = channel.api_base_url
        self.timeout = 30
        self.max_retries = RETRY_CONFIG['max_retries']

    @abstractmethod
    def authenticate(self):
        """Authenticate with the platform API."""
        pass

    @abstractmethod
    def fetch_orders(self, since=None):
        """Fetch orders from platform and return in standardized format."""
        pass

    @abstractmethod
    def update_order_status(self, order, status):
        """Update order status on platform."""
        pass

    @abstractmethod
    def push_product(self, mapping):
        """Push product to platform."""
        pass

    @abstractmethod
    def update_stock(self, sku, quantity):
        """Update stock on platform."""
        pass

    @retry_with_backoff
    def _make_request(self, method, endpoint, **kwargs):
        """
        Make HTTP request with retry logic.
        Reference: INT-001 Section 3.1 _make_request
        """
        url = f"{self.base_url}{endpoint}"
        headers = self._get_headers()

        response = requests.request(
            method,
            url,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )
        response.raise_for_status()
        return response.json()

    def _get_headers(self):
        """Get request headers - override in subclass."""
        return {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

    def test_connection(self):
        """Test API connection."""
        try:
            self.authenticate()
            return True
        except Exception as e:
            _logger.error(f"Connection test failed: {e}")
            return False
```

---

## 3. Milestone 2: Rokomari.com Connector

### 3.1 Rokomari Connector Implementation

> **Reference:** INT-001 Section 2.1, Section 3.1 (RokomariConnector)

```python
# connectors/rokomari_connector.py

class RokomariConnector(BaseEcommerceConnector):
    """
    Connector for Rokomari.com REST API.
    Reference: INT-001 Section 2.1

    Platform: Online Marketplace
    Products: Books, Baby Care, Household
    Auth: API Key (Bearer Token)
    API Endpoints: /api/v1/*
    """

    def authenticate(self):
        """Rokomari uses API key authentication - no token refresh needed."""
        return True

    def _get_headers(self):
        """
        Rokomari authentication headers.
        Reference: INT-001 Section 2.1.3
        """
        return {
            'Authorization': f'Bearer {self.channel.api_key}',
            'Content-Type': 'application/json',
            'X-Seller-ID': self.channel.rokomari_seller_id or self.channel.api_secret
        }

    def fetch_orders(self, since=None):
        """
        Fetch orders from Rokomari.com.
        Reference: INT-001 Section 2.1.2 - GET /api/v1/orders
        """
        params = {}
        if since:
            params['since'] = since.isoformat()

        result = self._make_request('GET', '/api/v1/orders', params=params)
        return self._transform_orders(result.get('data', []))

    def _transform_orders(self, platform_orders):
        """
        Transform Rokomari orders to standardized format.
        Reference: INT-001 Section 2.1.4 (Order Data Structure),
                   INT-001 Section 4.3.2 (Order Data Mapping)
        """
        transformed = []
        for order in platform_orders:
            transformed.append({
                'platform_order_id': order['order_id'],
                'order_date': order['order_date'],
                'status': order['status'],
                'customer': {
                    'name': order['customer']['name'],
                    'phone': order['customer']['phone'],
                    'email': order['customer'].get('email'),
                    'address': {
                        'street': order['customer']['address'].get('line1', ''),
                        'street2': order['customer']['address'].get('line2', ''),
                        'city': order['customer']['address'].get('city', 'Dhaka'),
                        'zip': order['customer']['address'].get('postal_code', ''),
                    }
                },
                'items': [
                    {
                        'sku': item['sku'],
                        'name': item.get('name', ''),
                        'quantity': item['quantity'],
                        'price': item['unit_price']
                    }
                    for item in order['items']
                ],
                'subtotal': order.get('subtotal', 0),
                'shipping': order.get('shipping', 0),
                'discount': order.get('discount', 0),
                'total': order['total'],
                'payment_method': order.get('payment_method', 'COD'),
                'delivery_method': order.get('delivery_method', 'standard'),
            })
        return transformed

    def update_order_status(self, order, status):
        """
        Update order status on Rokomari.
        Reference: INT-001 Section 2.1.5 (Status Mapping)

        Odoo -> Rokomari mapping:
            quotation -> pending
            sale -> confirmed
            picking_created -> processing
            shipped -> shipped
            delivered -> delivered
            cancelled -> cancelled
        """
        status_map = {
            'confirmed': 'confirmed',
            'processing': 'processing',
            'shipped': 'shipped',
            'delivered': 'delivered',
            'cancelled': 'cancelled',
        }
        platform_status = status_map.get(status)
        if platform_status:
            return self._make_request(
                'PUT',
                f"/api/v1/orders/{order.ecommerce_order_id}/status",
                json={'status': platform_status}
            )

    def push_product(self, mapping):
        """
        Push/update product on Rokomari.
        Reference: INT-001 Section 2.1.2 - POST /api/v1/products
        """
        product = mapping.product_id
        data = {
            'sku': mapping.platform_sku or product.default_code,
            'name': product.name,
            'description': product.description_sale or '',
            'price': mapping.platform_price or product.list_price,
            'category': mapping.platform_category or '',
            'weight': product.weight or 0,
            'barcode': product.barcode or '',
        }
        return self._make_request('POST', '/api/v1/products', json=data)

    def update_stock(self, sku, quantity):
        """
        Update stock on Rokomari.
        Reference: INT-001 Section 2.1.2 - PUT /api/v1/products/{sku}/stock
        """
        return self._make_request(
            'PUT',
            f'/api/v1/products/{sku}/stock',
            json={'quantity': int(quantity)}
        )

    def get_product_info(self, sku):
        """
        Get product info from Rokomari.
        Reference: INT-001 Section 2.1.2 - GET /api/v1/products/{sku}
        """
        return self._make_request('GET', f'/api/v1/products/{sku}')
```

---

## 4. Milestone 3: Othoba.com Connector

### 4.1 Othoba Connector Implementation

> **Reference:** INT-001 Section 2.2

```python
# connectors/othoba_connector.py

class OthobaConnector(BaseEcommerceConnector):
    """
    Connector for Othoba.com Seller API.
    Reference: INT-001 Section 2.2

    Platform: General Marketplace (Pran-RFL Group)
    Products: All categories
    Auth: API Key + Seller Token
    API Endpoints: /seller/api/*
    """

    def authenticate(self):
        """Othoba uses API key + seller token - no refresh needed."""
        return True

    def _get_headers(self):
        """
        Othoba authentication headers.
        Reference: INT-001 Section 2.2.3
        """
        return {
            'X-API-Key': self.channel.api_key,
            'X-Seller-Token': self.channel.othoba_seller_token or self.channel.api_secret,
            'Content-Type': 'application/json'
        }

    def fetch_orders(self, since=None):
        """
        Fetch orders from Othoba.com.
        Reference: INT-001 Section 2.2.2 - GET /seller/api/orders
        """
        params = {}
        if since:
            params['since'] = since.isoformat()

        result = self._make_request('GET', '/seller/api/orders', params=params)
        return self._transform_orders(result.get('data', []))

    def _transform_orders(self, platform_orders):
        """
        Transform Othoba orders to standardized format.
        Reference: INT-001 Section 2.2.4 (Order Data Structure),
                   INT-001 Section 4.3.2 (Order Data Mapping)
        """
        transformed = []
        for order in platform_orders:
            buyer = order.get('buyer', {})
            shipping_addr = buyer.get('shippingAddress', {})

            transformed.append({
                'platform_order_id': order['orderId'],
                'order_date': order['createdAt'],
                'status': order['orderStatus'],
                'customer': {
                    'name': buyer.get('name', ''),
                    'phone': buyer.get('mobile', ''),
                    'email': buyer.get('email'),
                    'address': {
                        'street': shipping_addr.get('street', ''),
                        'street2': shipping_addr.get('area', ''),
                        'city': shipping_addr.get('city', 'Dhaka'),
                        'zip': shipping_addr.get('postCode', ''),
                    }
                },
                'items': [
                    {
                        'sku': item['sellerSku'],
                        'name': item.get('productName', ''),
                        'quantity': item['qty'],
                        'price': item['price']
                    }
                    for item in order.get('orderItems', [])
                ],
                'subtotal': order.get('orderTotal', 0) - order.get('shippingCharge', 0),
                'shipping': order.get('shippingCharge', 0),
                'discount': 0,
                'total': order['orderTotal'],
                'payment_method': order.get('paymentType', 'CashOnDelivery'),
                'delivery_method': 'standard',
            })
        return transformed

    def update_order_status(self, order, status):
        """
        Update fulfillment status on Othoba.
        Reference: INT-001 Section 2.2.2 - POST /seller/api/orders/{id}/fulfill
        """
        if status in ('shipped', 'delivered'):
            return self._make_request(
                'POST',
                f"/seller/api/orders/{order.ecommerce_order_id}/fulfill",
                json={'status': status}
            )

    def push_product(self, mapping):
        """
        Create/update product on Othoba.
        Reference: INT-001 Section 2.2.2 - POST/PUT /seller/api/products
        """
        product = mapping.product_id
        data = {
            'sellerSku': mapping.platform_sku or product.default_code,
            'productName': product.name,
            'description': product.description_sale or '',
            'price': mapping.platform_price or product.list_price,
            'categoryName': mapping.platform_category or '',
            'weight': product.weight or 0,
            'ean': product.barcode or '',
        }
        return self._make_request('POST', '/seller/api/products', json=data)

    def update_stock(self, sku, quantity):
        """
        Update inventory on Othoba.
        Reference: INT-001 Section 2.2.2 - PUT /seller/api/inventory
        """
        return self._make_request(
            'PUT',
            '/seller/api/inventory',
            json={'sellerSku': sku, 'stockQuantity': int(quantity)}
        )
```

---

## 5. Milestone 4: Foodpanda Connector (OAuth 2.0)

### 5.1 Foodpanda Connector Implementation

> **Reference:** INT-001 Section 2.3 (most complex connector - OAuth 2.0, webhook-based, Q-Commerce)

```python
# connectors/foodpanda_connector.py
from datetime import datetime, timedelta

class FoodpandaConnector(BaseEcommerceConnector):
    """
    Connector for Foodpanda Q-Commerce API (Delivery Hero).
    Reference: INT-001 Section 2.3

    Platform: Quick Commerce
    Auth: OAuth 2.0 (client_credentials)
    Real-time: Webhook-based order events
    API Documentation: https://developer.foodpanda.com/
    API Endpoints: /v1/*
    """

    def __init__(self, channel):
        super().__init__(channel)
        self.access_token = channel.access_token
        self.token_expiry = channel.token_expiry

    def authenticate(self):
        """
        OAuth 2.0 authentication with token caching.
        Reference: INT-001 Section 2.3.3
        """
        # Check if current token is still valid
        if self.access_token and self.token_expiry and self.token_expiry > datetime.now():
            return True

        response = requests.post(
            f'{self.base_url}/oauth/token',
            data={
                'grant_type': 'client_credentials',
                'client_id': self.channel.oauth_client_id,
                'client_secret': self.channel.oauth_client_secret,
                'scope': 'orders:read orders:write assortment:write'
            },
            timeout=self.timeout
        )
        response.raise_for_status()
        token_data = response.json()

        self.access_token = token_data['access_token']
        self.token_expiry = datetime.now() + timedelta(
            seconds=token_data.get('expires_in', 3600)
        )

        # Persist token in channel record
        self.channel.sudo().write({
            'access_token': self.access_token,
            'token_expiry': self.token_expiry,
        })

        return True

    def _get_headers(self):
        """
        Foodpanda OAuth Bearer headers.
        Reference: INT-001 Section 2.3.3
        """
        self.authenticate()
        return {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

    def fetch_orders(self, since=None):
        """
        Fetch pending orders from Foodpanda.
        Reference: INT-001 Section 2.3.2 - GET /v1/orders
        """
        params = {'status': 'new'}
        if since:
            params['created_after'] = since.isoformat()

        result = self._make_request('GET', '/v1/orders', params=params)
        return self._transform_orders(result.get('orders', []))

    def _transform_orders(self, platform_orders):
        """
        Transform Foodpanda orders to standardized format.
        Reference: INT-001 Section 2.3.4 (Order Data Structure),
                   INT-001 Section 4.3.2 (Order Data Mapping)
        """
        transformed = []
        for order in platform_orders:
            customer = order.get('customer', {})
            delivery = order.get('delivery_address', {})
            payment = order.get('payment', {})

            transformed.append({
                'platform_order_id': order['order_id'],
                'order_date': order['created_at'],
                'status': order['status'],
                'customer': {
                    'name': f"{customer.get('first_name', '')} {customer.get('last_name', '')}".strip(),
                    'phone': customer.get('phone', ''),
                    'email': customer.get('email'),
                    'address': {
                        'street': delivery.get('street_address', ''),
                        'street2': delivery.get('district', ''),
                        'city': delivery.get('city', 'Dhaka'),
                        'zip': '',
                        'latitude': delivery.get('latitude'),
                        'longitude': delivery.get('longitude'),
                    }
                },
                'items': [
                    {
                        'sku': item['sku'],
                        'name': item.get('name', ''),
                        'quantity': item['quantity'],
                        'price': item['unit_price'],
                        'special_instructions': item.get('special_instructions', ''),
                    }
                    for item in order.get('items', [])
                ],
                'subtotal': payment.get('total', 0) - order.get('delivery', {}).get('fee', 0),
                'shipping': order.get('delivery', {}).get('fee', 0),
                'discount': 0,
                'total': payment.get('total', 0),
                'payment_method': payment.get('method', 'online'),
                'delivery_method': order.get('delivery', {}).get('type', 'express'),
                # Foodpanda-specific fields
                'vendor_id': order.get('vendor_id'),
                'expected_delivery': order.get('delivery', {}).get('expected_time'),
            })
        return transformed

    def accept_order(self, order_id, preparation_time=15):
        """
        Accept incoming Foodpanda order.
        Reference: INT-001 Section 2.3.2 - POST /v1/orders/{id}/accept
        """
        return self._make_request(
            'POST',
            f'/v1/orders/{order_id}/accept',
            json={'preparation_time': preparation_time}
        )

    def reject_order(self, order_id, reason='Out of stock'):
        """
        Reject incoming Foodpanda order.
        Reference: INT-001 Section 2.3.2 - POST /v1/orders/{id}/reject
        """
        return self._make_request(
            'POST',
            f'/v1/orders/{order_id}/reject',
            json={'reason': reason}
        )

    def mark_ready(self, order_id):
        """
        Mark order as ready for pickup by Foodpanda rider.
        Reference: INT-001 Section 2.3.2 - POST /v1/orders/{id}/ready
        """
        return self._make_request(
            'POST',
            f'/v1/orders/{order_id}/ready'
        )

    def update_order_status(self, order, status):
        """
        Update order status on Foodpanda.
        Foodpanda has specific actions instead of generic status updates.
        """
        if status == 'confirmed':
            return self.accept_order(order.ecommerce_order_id)
        elif status == 'ready':
            return self.mark_ready(order.ecommerce_order_id)
        elif status == 'cancelled':
            return self.reject_order(order.ecommerce_order_id, 'Out of stock')

    def push_product(self, mapping):
        """
        Update menu item on Foodpanda (assortment).
        Reference: INT-001 Section 2.3.2 - PUT /v1/assortment/items
        """
        product = mapping.product_id
        data = {
            'items': [{
                'sku': mapping.platform_sku or product.default_code,
                'name': product.name,
                'description': product.description_sale or '',
                'price': mapping.platform_price or product.list_price,
                'available': True
            }]
        }
        return self._make_request('PUT', '/v1/assortment/items', json=data)

    def update_stock(self, sku, quantity):
        """
        Update item availability on Foodpanda.
        Reference: INT-001 Section 2.3.6

        Foodpanda uses availability flag + quantity.
        When quantity = 0, item is marked unavailable.
        """
        available = quantity > 0
        data = {
            'items': [{
                'sku': sku,
                'available': available,
                'quantity': quantity if available else None
            }]
        }
        return self._make_request('PUT', '/v1/assortment/availability', json=data)
```

---

## 6. Milestone 5: Chaldal.com & Company Website Connectors

### 6.1 Chaldal Connector Implementation

> **Reference:** INT-001 Section 2.4

```python
# connectors/chaldal_connector.py

class ChaldalConnector(BaseEcommerceConnector):
    """
    Connector for Chaldal.com Vendor API.
    Reference: INT-001 Section 2.4

    Platform: Online Grocery
    Products: Grocery, Household, Baby Care
    Auth: API Key
    API Endpoints: /vendor/*
    """

    def authenticate(self):
        """Chaldal uses API key - no token refresh needed."""
        return True

    def _get_headers(self):
        return {
            'Authorization': f'Bearer {self.channel.api_key}',
            'Content-Type': 'application/json',
            'X-Vendor-ID': self.channel.chaldal_vendor_id or ''
        }

    def fetch_orders(self, since=None):
        """
        Fetch orders from Chaldal.
        Reference: INT-001 Section 2.4.2 - GET /vendor/orders
        """
        params = {}
        if since:
            params['since'] = since.isoformat()

        result = self._make_request('GET', '/vendor/orders', params=params)
        return self._transform_orders(result.get('orders', []))

    def _transform_orders(self, platform_orders):
        """Transform Chaldal orders to standardized format."""
        transformed = []
        for order in platform_orders:
            transformed.append({
                'platform_order_id': order.get('order_id'),
                'order_date': order.get('created_at'),
                'status': order.get('status', 'pending'),
                'customer': {
                    'name': order.get('customer', {}).get('name', ''),
                    'phone': order.get('customer', {}).get('phone', ''),
                    'email': order.get('customer', {}).get('email'),
                    'address': {
                        'street': order.get('delivery_address', {}).get('street', ''),
                        'street2': order.get('delivery_address', {}).get('area', ''),
                        'city': order.get('delivery_address', {}).get('city', 'Dhaka'),
                        'zip': order.get('delivery_address', {}).get('postal_code', ''),
                    }
                },
                'items': [
                    {
                        'sku': item.get('sku'),
                        'name': item.get('name', ''),
                        'quantity': item.get('quantity', 1),
                        'price': item.get('unit_price', 0)
                    }
                    for item in order.get('items', [])
                ],
                'subtotal': order.get('subtotal', 0),
                'shipping': order.get('delivery_charge', 0),
                'discount': order.get('discount', 0),
                'total': order.get('total', 0),
                'payment_method': order.get('payment_method', 'COD'),
                'delivery_method': 'standard',
            })
        return transformed

    def update_order_status(self, order, status):
        """
        Mark order as dispatched on Chaldal.
        Reference: INT-001 Section 2.4.2 - POST /vendor/orders/{id}/dispatch
        """
        if status == 'shipped':
            return self._make_request(
                'POST',
                f"/vendor/orders/{order.ecommerce_order_id}/dispatch"
            )

    def push_product(self, mapping):
        """Push product to Chaldal (if supported)."""
        product = mapping.product_id
        data = {
            'sku': mapping.platform_sku or product.default_code,
            'name': product.name,
            'price': mapping.platform_price or product.list_price,
        }
        return self._make_request('POST', '/vendor/products', json=data)

    def update_stock(self, sku, quantity):
        """
        Update stock on Chaldal.
        Reference: INT-001 Section 2.4.2 - POST /vendor/inventory/update
        """
        return self._make_request(
            'POST',
            '/vendor/inventory/update',
            json={'sku': sku, 'quantity': int(quantity)}
        )
```

### 6.2 Company Website Connector (Odoo Native)

> **Reference:** INT-001 Section 2.5

```python
# connectors/website_connector.py

class CompanyWebsiteConnector(BaseEcommerceConnector):
    """
    Connector for Smart Distribution Company Website.
    Reference: INT-001 Section 2.5

    Platform: D2C Website (built on Odoo)
    Technology: Odoo Website / Custom
    Auth: Session / Odoo Native
    Integration: Direct Odoo model integration (no external API calls)
    """

    def authenticate(self):
        """No external authentication needed - Odoo native."""
        return True

    def fetch_orders(self, since=None):
        """
        Fetch website orders directly from Odoo.
        Reference: INT-001 Section 2.5.2
        """
        domain = [
            ('website_id', '!=', False),
            ('ecommerce_channel_id', '=', self.channel.id),
        ]
        if since:
            domain.append(('date_order', '>=', since))

        orders = self.channel.env['sale.order'].search(domain)
        return self._transform_orders(orders)

    def _transform_orders(self, odoo_orders):
        """Transform Odoo website orders to standardized format."""
        transformed = []
        for order in odoo_orders:
            transformed.append({
                'platform_order_id': order.name,
                'order_date': order.date_order.isoformat() if order.date_order else '',
                'status': order.state,
                'customer': {
                    'name': order.partner_id.name,
                    'phone': order.partner_id.phone or '',
                    'email': order.partner_id.email or '',
                    'address': {
                        'street': order.partner_id.street or '',
                        'street2': order.partner_id.street2 or '',
                        'city': order.partner_id.city or 'Dhaka',
                        'zip': order.partner_id.zip or '',
                    }
                },
                'items': [
                    {
                        'sku': line.product_id.default_code or '',
                        'name': line.product_id.name,
                        'quantity': line.product_uom_qty,
                        'price': line.price_unit,
                    }
                    for line in order.order_line
                ],
                'total': order.amount_total,
                'payment_method': 'website',
                'delivery_method': 'standard',
            })
        return transformed

    def update_order_status(self, order, status):
        """Direct Odoo model update - no API call needed."""
        pass

    def push_product(self, mapping):
        """Products are already in Odoo - no push needed for website."""
        mapping.product_id.write({'website_published': True})

    def update_stock(self, sku, quantity):
        """Stock is already in Odoo - no external sync needed."""
        pass

    def _make_request(self, method, endpoint, **kwargs):
        """No external API calls for website connector."""
        return {}
```

---

## 7. Milestone 6: Product Mapping & Sync Service

### 7.1 Product Mapping Model

```python
# models/ecommerce_product_mapping.py
from odoo import api, fields, models, _


class EcommerceProductMapping(models.Model):
    """E-commerce Product Mapping for Bangladesh Platforms"""
    _name = 'sd.ecommerce.product.mapping'
    _description = 'E-commerce Product Mapping'
    _rec_name = 'product_id'

    channel_id = fields.Many2one(
        'sd.ecommerce.channel',
        string='Channel',
        required=True,
        ondelete='cascade'
    )
    product_id = fields.Many2one(
        'product.product',
        string='Odoo Product',
        required=True
    )

    # Platform-specific mapping
    # Reference: INT-001 Section 4.3.1 (Product Data Mapping)
    platform_sku = fields.Char(
        string='Platform SKU',
        help='SKU as known on the external platform (maps to: '
             'Rokomari=sku, Othoba=sellerSku, Foodpanda=sku)'
    )
    platform_name = fields.Char(string='Platform Product Name')
    platform_category = fields.Char(
        string='Platform Category',
        help='Category on external platform (maps to: '
             'Rokomari=category, Othoba=categoryName, Foodpanda=category_id)'
    )
    platform_price = fields.Float(
        string='Platform Price (BDT)',
        help='Price specific to this platform. If 0, uses Odoo list_price.'
    )

    # Sync Settings
    sync_price = fields.Boolean(string='Sync Price', default=True)
    sync_stock = fields.Boolean(string='Sync Stock', default=True)
    sync_images = fields.Boolean(string='Sync Images', default=False)

    # Status
    last_sync = fields.Datetime(string='Last Sync')
    sync_status = fields.Selection([
        ('synced', 'Synced'),
        ('pending', 'Pending'),
        ('error', 'Error'),
    ], default='pending')
    sync_error = fields.Text(string='Sync Error')

    _sql_constraints = [
        ('mapping_uniq', 'unique(channel_id, product_id)',
         'Product can only be mapped once per channel!'),
        ('platform_sku_uniq', 'unique(channel_id, platform_sku)',
         'Platform SKU can only be mapped once per channel!')
    ]

    def get_effective_price(self):
        """Get effective price: platform-specific or Odoo default."""
        return self.platform_price if self.platform_price > 0 else self.product_id.list_price


class ProductProductEcommerce(models.Model):
    """Product Extensions for E-commerce"""
    _inherit = 'product.product'

    ecommerce_mapping_ids = fields.One2many(
        'sd.ecommerce.product.mapping',
        'product_id',
        string='E-commerce Mappings'
    )
    ecommerce_enabled = fields.Boolean(
        string='E-commerce Enabled',
        default=False,
        help='Enable this product for e-commerce sync to Bangladesh platforms'
    )

    def action_sync_to_ecommerce(self):
        """Sync product to all mapped e-commerce channels."""
        for product in self:
            for mapping in product.ecommerce_mapping_ids:
                if mapping.channel_id.state == 'active':
                    try:
                        connector = mapping.channel_id._get_connector()
                        connector.push_product(mapping)
                        mapping.write({
                            'last_sync': fields.Datetime.now(),
                            'sync_status': 'synced',
                            'sync_error': False,
                        })
                    except Exception as e:
                        mapping.write({
                            'sync_status': 'error',
                            'sync_error': str(e),
                        })
```

### 7.2 Product Sync Service

```python
# services/product_sync.py
from odoo import api, fields, models, _
import logging

_logger = logging.getLogger(__name__)


class ProductSyncService(models.AbstractModel):
    """Product Synchronization Service for Bangladesh E-commerce Platforms"""
    _name = 'sd.ecommerce.product.sync'
    _description = 'Product Sync Service'

    @api.model
    def sync_products_to_channel(self, channel):
        """
        Push products to e-commerce platform.
        Reference: INT-001 Section 4.3.1 (Product Data Mapping)
        """
        connector = channel._get_connector()
        sync_log = self._create_sync_log(channel, 'product', 'export')

        try:
            mappings = self.env['sd.ecommerce.product.mapping'].search([
                ('channel_id', '=', channel.id),
                ('product_id.ecommerce_enabled', '=', True),
            ])

            total_processed = 0
            total_success = 0

            for mapping in mappings:
                total_processed += 1
                try:
                    connector.push_product(mapping)
                    mapping.write({
                        'last_sync': fields.Datetime.now(),
                        'sync_status': 'synced',
                        'sync_error': False,
                    })
                    total_success += 1
                except Exception as e:
                    _logger.error(f"Product push error for {mapping.product_id.name}: {e}")
                    mapping.write({
                        'sync_status': 'error',
                        'sync_error': str(e),
                    })

            sync_log.write({
                'state': 'done',
                'records_processed': total_processed,
                'records_success': total_success,
                'end_time': fields.Datetime.now(),
            })
            channel.write({'last_product_sync': fields.Datetime.now()})

        except Exception as e:
            _logger.error(f"Product sync error: {str(e)}")
            sync_log.write({
                'state': 'error',
                'error_message': str(e),
                'end_time': fields.Datetime.now(),
            })
            raise

    @api.model
    def sync_stock_to_channel(self, channel):
        """
        Sync inventory levels to e-commerce platform.
        Applies stock buffer to prevent overselling (per RFP Section 10.1).
        Reference: INT-001 Section 4.2 (Inventory Sync Flow)
        """
        connector = channel._get_connector()
        sync_log = self._create_sync_log(channel, 'inventory', 'export')

        try:
            mappings = self.env['sd.ecommerce.product.mapping'].search([
                ('channel_id', '=', channel.id),
                ('sync_stock', '=', True)
            ])

            total_processed = 0
            total_success = 0

            for mapping in mappings:
                total_processed += 1
                try:
                    product = mapping.product_id
                    # Get available stock from designated warehouse
                    qty = product.with_context(
                        warehouse=channel.default_warehouse_id.id
                    ).qty_available

                    # Apply stock buffer to prevent overselling
                    effective_qty = max(0, qty - channel.stock_buffer_qty)

                    sku = mapping.platform_sku or product.default_code
                    connector.update_stock(sku, effective_qty)

                    mapping.write({
                        'last_sync': fields.Datetime.now(),
                        'sync_status': 'synced',
                    })
                    total_success += 1

                except Exception as e:
                    _logger.error(
                        f"Stock sync error for {mapping.product_id.name} "
                        f"on {channel.name}: {e}"
                    )
                    mapping.write({
                        'sync_status': 'error',
                        'sync_error': str(e),
                    })

            sync_log.write({
                'state': 'done',
                'records_processed': total_processed,
                'records_success': total_success,
                'end_time': fields.Datetime.now(),
            })
            channel.write({'last_inventory_sync': fields.Datetime.now()})

        except Exception as e:
            _logger.error(f"Inventory sync error: {str(e)}")
            sync_log.write({
                'state': 'error',
                'error_message': str(e),
                'end_time': fields.Datetime.now(),
            })
            raise

    def _create_sync_log(self, channel, sync_type, direction):
        """Create sync log entry."""
        return self.env['sd.ecommerce.sync.log'].create({
            'channel_id': channel.id,
            'sync_type': sync_type,
            'direction': direction,
            'start_time': fields.Datetime.now(),
            'state': 'running'
        })
```

---

## 8. Milestone 7: Order Import Service

### 8.1 Order Import Model & Service

```python
# models/ecommerce_order.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)


class SaleOrderEcommerce(models.Model):
    """Sale Order Extensions for Bangladesh E-commerce Platforms"""
    _inherit = 'sale.order'

    ecommerce_channel_id = fields.Many2one(
        'sd.ecommerce.channel',
        string='E-commerce Channel',
        readonly=True
    )
    ecommerce_order_id = fields.Char(
        string='Platform Order ID',
        readonly=True,
        help='Order ID from the e-commerce platform (e.g., ROK-2026..., OTH2026..., FP-BD-...)'
    )
    ecommerce_order_number = fields.Char(
        string='Platform Order #',
        readonly=True
    )
    ecommerce_status = fields.Char(
        string='Platform Status',
        readonly=True
    )
    ecommerce_payment_method = fields.Char(
        string='Payment Method',
        readonly=True,
        help='COD, Online, bKash, etc.'
    )
    ecommerce_shipping_method = fields.Char(
        string='Delivery Method',
        readonly=True
    )
    ecommerce_platform = fields.Selection(
        related='ecommerce_channel_id.platform',
        string='Platform',
        store=True
    )

    # Timestamps
    ecommerce_created_at = fields.Datetime(
        string='Platform Created',
        readonly=True
    )
    ecommerce_updated_at = fields.Datetime(
        string='Platform Updated',
        readonly=True
    )

    _sql_constraints = [
        ('ecommerce_order_uniq', 'unique(ecommerce_channel_id, ecommerce_order_id)',
         'E-commerce order already imported!')
    ]


class OrderImportService(models.AbstractModel):
    """
    Order Import Service for Bangladesh E-commerce Platforms.
    Handles standardized order format from all connectors.
    Reference: INT-001 Section 4.1 (Order Import Flow)
    """
    _name = 'sd.ecommerce.order.import'
    _description = 'Order Import Service'

    @api.model
    def import_orders_from_channel(self, channel):
        """
        Import orders from any Bangladesh e-commerce platform.
        Uses the standardized order format returned by each connector.

        Target: 99% order import accuracy (INT-001 Section 1.2)
        Target: < 5 minutes processing time (INT-001 Section 1.2)
        """
        connector = channel._get_connector()
        sync_log = self.env['sd.ecommerce.product.sync']._create_sync_log(
            channel, 'order', 'import'
        )

        try:
            # Fetch orders since last sync
            last_sync = channel.last_order_sync
            orders = connector.fetch_orders(since=last_sync)

            total_processed = 0
            total_success = 0

            for order_data in orders:
                total_processed += 1
                try:
                    self._process_standardized_order(channel, order_data)
                    total_success += 1
                except Exception as e:
                    _logger.error(
                        f"Error processing {channel.platform} order "
                        f"{order_data.get('platform_order_id')}: {str(e)}"
                    )

            sync_log.write({
                'state': 'done',
                'records_processed': total_processed,
                'records_success': total_success,
                'end_time': fields.Datetime.now(),
            })
            channel.write({'last_order_sync': fields.Datetime.now()})

        except Exception as e:
            _logger.error(f"Order import error for {channel.name}: {str(e)}")
            sync_log.write({
                'state': 'error',
                'error_message': str(e),
                'end_time': fields.Datetime.now(),
            })
            raise

    def _process_standardized_order(self, channel, order_data):
        """
        Process a single order in standardized format.
        This method works identically for all platforms since
        each connector transforms its data to the standard format.
        Reference: INT-001 Section 4.1 (Order Import Flow steps 1-9)
        """
        SaleOrder = self.env['sale.order']

        platform_order_id = order_data['platform_order_id']

        # Step 1: Check if already imported
        existing = SaleOrder.search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id))
        ], limit=1)

        if existing:
            # Update status only
            existing.write({
                'ecommerce_status': order_data.get('status'),
                'ecommerce_updated_at': fields.Datetime.now(),
            })
            return existing

        # Step 2-3: Validate order data
        if not order_data.get('items'):
            raise UserError(_('Order %s has no items') % platform_order_id)

        # Step 4: Get or create customer
        partner = self._get_or_create_partner(order_data.get('customer', {}))

        # Step 5: Create Sale Order
        order_vals = {
            'partner_id': partner.id,
            'ecommerce_channel_id': channel.id,
            'ecommerce_order_id': str(platform_order_id),
            'ecommerce_order_number': str(platform_order_id),
            'ecommerce_status': order_data.get('status'),
            'ecommerce_payment_method': order_data.get('payment_method'),
            'ecommerce_shipping_method': order_data.get('delivery_method'),
            'ecommerce_created_at': order_data.get('order_date'),
            'warehouse_id': channel.default_warehouse_id.id,
            'pricelist_id': channel.default_pricelist_id.id,
            'payment_term_id': channel.default_payment_term_id.id,
            'team_id': channel.default_team_id.id,
        }

        order = SaleOrder.create(order_vals)

        # Step 6: Create order lines from standardized items
        for item in order_data.get('items', []):
            self._create_order_line(order, channel, item)

        # Add shipping line if applicable
        shipping = float(order_data.get('shipping', 0))
        if shipping > 0:
            self._create_shipping_line(order, shipping)

        # Step 7-8: Auto-confirm if configured
        if channel.auto_import_orders:
            order.action_confirm()

        # Step 9: Confirm on platform (for platforms that require it)
        try:
            connector = channel._get_connector()
            connector.update_order_status(order, 'confirmed')
        except Exception as e:
            _logger.warning(f"Could not confirm order on platform: {e}")

        return order

    def _get_or_create_partner(self, customer_data):
        """
        Get or create partner from standardized customer data.
        Searches by phone (primary in Bangladesh) then by email.
        """
        Partner = self.env['res.partner']

        phone = customer_data.get('phone', '').strip()
        email = customer_data.get('email', '').strip()
        name = customer_data.get('name', 'Unknown Customer').strip()

        # Search by phone (primary identifier in Bangladesh market)
        partner = False
        if phone:
            partner = Partner.search([('phone', '=', phone)], limit=1)
            if not partner:
                partner = Partner.search([('mobile', '=', phone)], limit=1)

        # Search by email as fallback
        if not partner and email:
            partner = Partner.search([('email', '=', email)], limit=1)

        if not partner:
            address = customer_data.get('address', {})
            # Get Bangladesh country ID
            bd_country = self.env['res.country'].search([
                ('code', '=', 'BD')
            ], limit=1)

            partner = Partner.create({
                'name': name,
                'phone': phone,
                'email': email,
                'street': address.get('street', ''),
                'street2': address.get('street2', ''),
                'city': address.get('city', 'Dhaka'),
                'zip': address.get('zip', ''),
                'country_id': bd_country.id if bd_country else False,
                'customer_rank': 1,
            })

        return partner

    def _create_order_line(self, order, channel, item):
        """
        Create order line from standardized item data.
        Reference: INT-001 Section 4.3.2 (Order Data Mapping)
        """
        ProductMapping = self.env['sd.ecommerce.product.mapping']

        sku = item.get('sku', '')

        # Find product by platform mapping first
        mapping = ProductMapping.search([
            ('channel_id', '=', channel.id),
            ('platform_sku', '=', sku)
        ], limit=1)

        if mapping:
            product = mapping.product_id
        else:
            # Try by Odoo internal reference (default_code)
            product = self.env['product.product'].search([
                ('default_code', '=', sku)
            ], limit=1)

        if not product:
            # Create placeholder product
            product = self.env['product.product'].create({
                'name': item.get('name') or f'Unknown Product ({sku})',
                'default_code': sku,
                'type': 'consu',
                'list_price': float(item.get('price', 0)),
            })
            _logger.warning(f"Created placeholder product for SKU: {sku}")

        self.env['sale.order.line'].create({
            'order_id': order.id,
            'product_id': product.id,
            'product_uom_qty': item.get('quantity', 1),
            'price_unit': float(item.get('price', 0)),
        })

    def _create_shipping_line(self, order, amount):
        """Create shipping charge line."""
        shipping_product = self.env.ref(
            'sd_ecommerce_integration.product_shipping_charge',
            raise_if_not_found=False
        )
        if not shipping_product:
            shipping_product = self.env['product.product'].create({
                'name': 'Delivery Charge',
                'type': 'service',
                'list_price': 0,
                'default_code': 'DELIVERY-CHARGE',
            })

        self.env['sale.order.line'].create({
            'order_id': order.id,
            'product_id': shipping_product.id,
            'product_uom_qty': 1,
            'price_unit': amount,
            'name': 'Delivery Charge',
        })
```

---

## 9. Milestone 8: Webhook Handlers

### 9.1 Webhook Controller for Bangladesh Platforms

> **Reference:** INT-001 Section 3.2, Section 2.3.5 (Foodpanda Webhook Events)

```python
# controllers/webhook.py
from odoo import http
from odoo.http import request
import json
import hmac
import hashlib
import base64
import logging

_logger = logging.getLogger(__name__)


class EcommerceWebhookController(http.Controller):
    """
    Webhook Controller for Bangladesh E-commerce Platforms.
    Reference: INT-001 Section 3.2
    """

    # ─────────────────────────────────────────────
    # Foodpanda Webhooks (Real-time, OAuth 2.0)
    # Reference: INT-001 Section 2.3.5
    # ─────────────────────────────────────────────

    @http.route('/ecommerce/webhook/foodpanda/<string:channel_code>',
                type='json', auth='none', methods=['POST'], csrf=False)
    def foodpanda_webhook(self, channel_code):
        """
        Handle Foodpanda webhook events.
        Events: order.created, order.cancelled, order.modified, delivery.completed
        Reference: INT-001 Section 2.3.5
        """
        try:
            channel = request.env['sd.ecommerce.channel'].sudo().search([
                ('code', '=', channel_code),
                ('platform', '=', 'foodpanda'),
                ('state', '=', 'active')
            ], limit=1)

            if not channel:
                _logger.warning(f"Unknown Foodpanda channel: {channel_code}")
                return {'status': 'error', 'message': 'Unknown channel'}

            # Verify webhook signature (HMAC)
            signature = request.httprequest.headers.get('X-Webhook-Signature')
            if not self._verify_webhook_signature(channel, signature, request.httprequest.data):
                _logger.warning("Invalid Foodpanda webhook signature")
                return {'status': 'error', 'message': 'Invalid signature'}

            data = json.loads(request.httprequest.data)
            event_type = data.get('event_type')
            payload = data.get('payload', data)

            _logger.info(f"Processing Foodpanda webhook: {event_type}")

            if event_type == 'order.created':
                self._handle_foodpanda_order_created(channel, payload)
            elif event_type == 'order.cancelled':
                self._handle_order_cancellation(channel, payload)
            elif event_type == 'order.modified':
                self._handle_order_update(channel, payload)
            elif event_type == 'delivery.completed':
                self._handle_delivery_complete(channel, payload)

            return {'status': 'success'}

        except Exception as e:
            _logger.error(f"Foodpanda webhook error: {str(e)}")
            return {'status': 'error', 'message': str(e)}

    def _handle_foodpanda_order_created(self, channel, payload):
        """Import new Foodpanda order via webhook (real-time)."""
        connector = channel._get_connector()
        order_data = connector._transform_orders([payload])
        if order_data:
            request.env['sd.ecommerce.order.import'].sudo().with_delay()._process_standardized_order(
                channel, order_data[0]
            )

    # ─────────────────────────────────────────────
    # Rokomari Webhooks
    # Reference: INT-001 Section 3.2
    # ─────────────────────────────────────────────

    @http.route('/ecommerce/webhook/rokomari/<string:channel_code>',
                type='json', auth='none', methods=['POST'], csrf=False)
    def rokomari_webhook(self, channel_code):
        """Handle Rokomari.com webhook events."""
        try:
            channel = request.env['sd.ecommerce.channel'].sudo().search([
                ('code', '=', channel_code),
                ('platform', '=', 'rokomari'),
                ('state', '=', 'active')
            ], limit=1)

            if not channel:
                return {'status': 'error', 'message': 'Unknown channel'}

            signature = request.httprequest.headers.get('X-Webhook-Signature')
            if not self._verify_webhook_signature(channel, signature, request.httprequest.data):
                return {'status': 'error', 'message': 'Invalid signature'}

            data = json.loads(request.httprequest.data)
            event_type = data.get('event_type', data.get('event'))

            if event_type in ('order.created', 'new_order'):
                self._handle_rokomari_order_created(channel, data)
            elif event_type in ('order.cancelled', 'order_cancelled'):
                self._handle_order_cancellation(channel, data)
            elif event_type in ('order.updated', 'order_updated'):
                self._handle_order_update(channel, data)

            return {'status': 'success'}

        except Exception as e:
            _logger.error(f"Rokomari webhook error: {str(e)}")
            return {'status': 'error', 'message': str(e)}

    def _handle_rokomari_order_created(self, channel, payload):
        """Import new Rokomari order via webhook."""
        connector = channel._get_connector()
        order_data = connector._transform_orders([payload])
        if order_data:
            request.env['sd.ecommerce.order.import'].sudo()._process_standardized_order(
                channel, order_data[0]
            )

    # ─────────────────────────────────────────────
    # Othoba Webhooks
    # Reference: INT-001 Section 3.2
    # ─────────────────────────────────────────────

    @http.route('/ecommerce/webhook/othoba/<string:channel_code>',
                type='json', auth='none', methods=['POST'], csrf=False)
    def othoba_webhook(self, channel_code):
        """Handle Othoba.com webhook events."""
        try:
            channel = request.env['sd.ecommerce.channel'].sudo().search([
                ('code', '=', channel_code),
                ('platform', '=', 'othoba'),
                ('state', '=', 'active')
            ], limit=1)

            if not channel:
                return {'status': 'error', 'message': 'Unknown channel'}

            signature = request.httprequest.headers.get('X-Webhook-Signature')
            if not self._verify_webhook_signature(channel, signature, request.httprequest.data):
                return {'status': 'error', 'message': 'Invalid signature'}

            data = json.loads(request.httprequest.data)
            event_type = data.get('event_type', data.get('event'))

            if event_type in ('order.created', 'NEW_ORDER'):
                self._handle_othoba_order_created(channel, data)
            elif event_type in ('order.cancelled', 'ORDER_CANCELLED'):
                self._handle_order_cancellation(channel, data)

            return {'status': 'success'}

        except Exception as e:
            _logger.error(f"Othoba webhook error: {str(e)}")
            return {'status': 'error', 'message': str(e)}

    def _handle_othoba_order_created(self, channel, payload):
        """Import new Othoba order via webhook."""
        connector = channel._get_connector()
        order_data = connector._transform_orders([payload])
        if order_data:
            request.env['sd.ecommerce.order.import'].sudo()._process_standardized_order(
                channel, order_data[0]
            )

    # ─────────────────────────────────────────────
    # Chaldal Webhooks
    # ─────────────────────────────────────────────

    @http.route('/ecommerce/webhook/chaldal/<string:channel_code>',
                type='json', auth='none', methods=['POST'], csrf=False)
    def chaldal_webhook(self, channel_code):
        """Handle Chaldal.com webhook events."""
        try:
            channel = request.env['sd.ecommerce.channel'].sudo().search([
                ('code', '=', channel_code),
                ('platform', '=', 'chaldal'),
                ('state', '=', 'active')
            ], limit=1)

            if not channel:
                return {'status': 'error', 'message': 'Unknown channel'}

            data = json.loads(request.httprequest.data)
            event_type = data.get('event_type', data.get('event'))

            if event_type in ('order.created', 'new_order'):
                connector = channel._get_connector()
                order_data = connector._transform_orders([data])
                if order_data:
                    request.env['sd.ecommerce.order.import'].sudo()._process_standardized_order(
                        channel, order_data[0]
                    )

            return {'status': 'success'}

        except Exception as e:
            _logger.error(f"Chaldal webhook error: {str(e)}")
            return {'status': 'error', 'message': str(e)}

    # ─────────────────────────────────────────────
    # Common Handlers
    # ─────────────────────────────────────────────

    def _handle_order_cancellation(self, channel, payload):
        """Handle order cancellation from any platform."""
        platform_order_id = payload.get('order_id') or payload.get('orderId')
        if not platform_order_id:
            return

        order = request.env['sale.order'].sudo().search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id))
        ], limit=1)

        if order:
            order.action_cancel()
            order.write({
                'ecommerce_status': 'cancelled',
                'ecommerce_updated_at': fields.Datetime.now(),
            })

    def _handle_order_update(self, channel, payload):
        """Handle order update from any platform."""
        platform_order_id = payload.get('order_id') or payload.get('orderId')
        if not platform_order_id:
            return

        order = request.env['sale.order'].sudo().search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id))
        ], limit=1)

        if order:
            order.write({
                'ecommerce_status': payload.get('status', payload.get('orderStatus')),
                'ecommerce_updated_at': fields.Datetime.now(),
            })

    def _handle_delivery_complete(self, channel, payload):
        """Handle delivery completion from any platform."""
        platform_order_id = payload.get('order_id') or payload.get('orderId')
        if not platform_order_id:
            return

        order = request.env['sale.order'].sudo().search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id))
        ], limit=1)

        if order:
            order.write({
                'ecommerce_status': 'delivered',
                'ecommerce_updated_at': fields.Datetime.now(),
            })

    def _verify_webhook_signature(self, channel, signature, payload):
        """
        Verify webhook HMAC signature.
        Reference: INT-001 Section 6.2 (API Security - Request Signing)
        """
        if not signature or not channel.webhook_secret:
            return not channel.webhook_secret  # No secret = no verification required

        secret = channel.webhook_secret.encode()
        computed = hmac.new(secret, payload, hashlib.sha256).hexdigest()
        return hmac.compare_digest(signature, computed)
```

---

## 10. Milestone 9: Sync Logging, Monitoring & Scheduled Actions

### 10.1 Sync Log Model

```python
# models/ecommerce_sync_log.py
from odoo import api, fields, models


class EcommerceSyncLog(models.Model):
    """E-commerce Sync Log for all Bangladesh Platforms"""
    _name = 'sd.ecommerce.sync.log'
    _description = 'E-commerce Sync Log'
    _order = 'start_time desc'

    channel_id = fields.Many2one(
        'sd.ecommerce.channel',
        string='Channel',
        required=True,
        ondelete='cascade'
    )
    platform = fields.Selection(
        related='channel_id.platform',
        string='Platform',
        store=True
    )
    sync_type = fields.Selection([
        ('product', 'Product'),
        ('order', 'Order'),
        ('inventory', 'Inventory'),
        ('customer', 'Customer'),
    ], string='Sync Type', required=True)
    direction = fields.Selection([
        ('import', 'Import'),
        ('export', 'Export'),
    ], string='Direction', required=True)

    start_time = fields.Datetime(string='Start Time', required=True)
    end_time = fields.Datetime(string='End Time')
    duration = fields.Float(string='Duration (seconds)', compute='_compute_duration')

    records_processed = fields.Integer(string='Records Processed', default=0)
    records_success = fields.Integer(string='Records Success', default=0)
    records_failed = fields.Integer(string='Records Failed', compute='_compute_failed')

    state = fields.Selection([
        ('running', 'Running'),
        ('done', 'Completed'),
        ('error', 'Error'),
    ], default='running')
    error_message = fields.Text(string='Error Message')
    raw_data = fields.Text(string='Raw Data (Debug)')

    @api.depends('start_time', 'end_time')
    def _compute_duration(self):
        for log in self:
            if log.start_time and log.end_time:
                delta = log.end_time - log.start_time
                log.duration = delta.total_seconds()
            else:
                log.duration = 0

    @api.depends('records_processed', 'records_success')
    def _compute_failed(self):
        for log in self:
            log.records_failed = log.records_processed - log.records_success
```

### 10.2 Scheduled Actions (Cron Jobs)

> **Reference:** RFP Section 10.1 - "Real-time or scheduled sync (every 15-30 minutes)"

```xml
<!-- data/ir_cron_data.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Product Sync Cron - Push products to all platforms (hourly) -->
    <record id="ir_cron_ecommerce_product_sync" model="ir.cron">
        <field name="name">E-commerce: Sync Products to Platforms</field>
        <field name="model_id" ref="model_sd_ecommerce_channel"/>
        <field name="state">code</field>
        <field name="code">model._cron_sync_products()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">hours</field>
        <field name="numbercall">-1</field>
        <field name="active">True</field>
    </record>

    <!-- Order Import Cron - Fetch orders from all platforms (every 15 min)
         Reference: RFP Section 10.1 "every 15-30 minutes" -->
    <record id="ir_cron_ecommerce_order_import" model="ir.cron">
        <field name="name">E-commerce: Import Orders from Platforms</field>
        <field name="model_id" ref="model_sd_ecommerce_channel"/>
        <field name="state">code</field>
        <field name="code">model._cron_import_orders()</field>
        <field name="interval_number">15</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active">True</field>
    </record>

    <!-- Inventory Sync Cron - Push stock to all platforms (every 30 min)
         Reference: RFP Section 10.1 "Prevent overselling" -->
    <record id="ir_cron_ecommerce_inventory_sync" model="ir.cron">
        <field name="name">E-commerce: Sync Inventory to Platforms</field>
        <field name="model_id" ref="model_sd_ecommerce_channel"/>
        <field name="state">code</field>
        <field name="code">model._cron_sync_inventory()</field>
        <field name="interval_number">30</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active">True</field>
    </record>

    <!-- Foodpanda Token Refresh (every 45 min to ensure OAuth tokens stay fresh) -->
    <record id="ir_cron_foodpanda_token_refresh" model="ir.cron">
        <field name="name">E-commerce: Refresh Foodpanda OAuth Tokens</field>
        <field name="model_id" ref="model_sd_ecommerce_channel"/>
        <field name="state">code</field>
        <field name="code">model._cron_refresh_foodpanda_tokens()</field>
        <field name="interval_number">45</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active">True</field>
    </record>
</odoo>
```

### 10.3 Cron Method Implementations

```python
# models/ecommerce_channel.py (extension)
class EcommerceChannel(models.Model):
    _inherit = 'sd.ecommerce.channel'

    @api.model
    def _cron_sync_products(self):
        """Cron job for product sync to all active Bangladesh platforms."""
        channels = self.search([
            ('state', '=', 'active'),
            ('auto_sync_products', '=', True),
            ('platform', '!=', 'website'),  # Website doesn't need product push
        ])
        for channel in channels:
            try:
                self.env['sd.ecommerce.product.sync'].sync_products_to_channel(channel)
            except Exception as e:
                _logger.error(f"Product sync cron error for {channel.name}: {str(e)}")

    @api.model
    def _cron_import_orders(self):
        """Cron job for order import from all active Bangladesh platforms."""
        channels = self.search([
            ('state', '=', 'active'),
            ('auto_import_orders', '=', True)
        ])
        for channel in channels:
            try:
                self.env['sd.ecommerce.order.import'].import_orders_from_channel(channel)
            except Exception as e:
                _logger.error(f"Order import cron error for {channel.name}: {str(e)}")

    @api.model
    def _cron_sync_inventory(self):
        """Cron job for inventory sync to all active Bangladesh platforms."""
        channels = self.search([
            ('state', '=', 'active'),
            ('auto_sync_inventory', '=', True),
            ('platform', '!=', 'website'),  # Website stock is Odoo-native
        ])
        for channel in channels:
            try:
                self.env['sd.ecommerce.product.sync'].sync_stock_to_channel(channel)
            except Exception as e:
                _logger.error(f"Inventory sync cron error for {channel.name}: {str(e)}")

    @api.model
    def _cron_refresh_foodpanda_tokens(self):
        """Proactively refresh Foodpanda OAuth tokens before expiry."""
        channels = self.search([
            ('state', '=', 'active'),
            ('platform', '=', 'foodpanda'),
        ])
        for channel in channels:
            try:
                connector = channel._get_connector()
                connector.authenticate()
            except Exception as e:
                _logger.error(f"Foodpanda token refresh error for {channel.name}: {str(e)}")
```

---

## 11. Milestone 10: Dashboard Views & Menus

### 11.1 E-commerce Dashboard

```xml
<!-- views/ecommerce_dashboard_views.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- Dashboard Action -->
    <record id="action_ecommerce_dashboard" model="ir.actions.client">
        <field name="name">E-commerce Dashboard</field>
        <field name="tag">sd_ecommerce_dashboard</field>
    </record>

    <!-- Channel Kanban View (Bangladesh Platforms) -->
    <record id="sd_ecommerce_channel_kanban" model="ir.ui.view">
        <field name="name">sd.ecommerce.channel.kanban</field>
        <field name="model">sd.ecommerce.channel</field>
        <field name="arch" type="xml">
            <kanban class="o_kanban_dashboard">
                <field name="name"/>
                <field name="platform"/>
                <field name="state"/>
                <field name="total_products_synced"/>
                <field name="total_orders_imported"/>
                <field name="last_order_sync"/>
                <templates>
                    <t t-name="kanban-box">
                        <div class="oe_kanban_card oe_kanban_global_click">
                            <div class="o_kanban_card_header">
                                <div class="o_kanban_card_header_title">
                                    <span class="o_primary"><field name="name"/></span>
                                </div>
                                <div class="o_kanban_manage_button_section">
                                    <field name="state" widget="label_selection"
                                           options="{'classes': {'draft': 'default', 'active': 'success', 'paused': 'warning', 'testing': 'info'}}"/>
                                </div>
                            </div>
                            <div class="container o_kanban_card_content">
                                <div class="row">
                                    <div class="col-6">
                                        <strong>Platform:</strong>
                                        <span class="badge bg-info"><field name="platform"/></span>
                                    </div>
                                </div>
                                <div class="row mt-2">
                                    <div class="col-6">
                                        <strong>Products</strong>
                                        <div class="h3 mb-0"><field name="total_products_synced"/></div>
                                    </div>
                                    <div class="col-6">
                                        <strong>Orders</strong>
                                        <div class="h3 mb-0"><field name="total_orders_imported"/></div>
                                    </div>
                                </div>
                                <div class="row mt-2">
                                    <div class="col-12 text-muted">
                                        Last sync: <field name="last_order_sync" widget="datetime"/>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>

    <!-- Channel Form View -->
    <record id="sd_ecommerce_channel_form" model="ir.ui.view">
        <field name="name">sd.ecommerce.channel.form</field>
        <field name="model">sd.ecommerce.channel</field>
        <field name="arch" type="xml">
            <form>
                <header>
                    <button name="action_test_connection" string="Test Connection"
                            type="object" class="btn-primary"
                            attrs="{'invisible': [('state', 'not in', ['draft', 'testing'])]}"/>
                    <button name="action_activate" string="Activate"
                            type="object" class="btn-success"
                            attrs="{'invisible': [('state', '!=', 'testing')]}"/>
                    <button name="action_pause" string="Pause"
                            type="object"
                            attrs="{'invisible': [('state', '!=', 'active')]}"/>
                    <field name="state" widget="statusbar"
                           statusbar_visible="draft,testing,active"/>
                </header>
                <sheet>
                    <group>
                        <group string="Channel Info">
                            <field name="name"/>
                            <field name="code"/>
                            <field name="platform"/>
                            <field name="api_base_url"/>
                        </group>
                        <group string="Defaults">
                            <field name="default_warehouse_id"/>
                            <field name="default_pricelist_id"/>
                            <field name="default_payment_term_id"/>
                            <field name="default_team_id"/>
                            <field name="stock_buffer_qty"/>
                        </group>
                    </group>

                    <!-- Rokomari-specific settings -->
                    <group string="Rokomari.com Settings"
                           attrs="{'invisible': [('platform', '!=', 'rokomari')]}">
                        <field name="api_key" password="True"/>
                        <field name="rokomari_seller_id"/>
                    </group>

                    <!-- Othoba-specific settings -->
                    <group string="Othoba.com Settings"
                           attrs="{'invisible': [('platform', '!=', 'othoba')]}">
                        <field name="api_key" password="True"/>
                        <field name="othoba_seller_token" password="True"/>
                    </group>

                    <!-- Foodpanda-specific settings (OAuth 2.0) -->
                    <group string="Foodpanda Settings (OAuth 2.0)"
                           attrs="{'invisible': [('platform', '!=', 'foodpanda')]}">
                        <field name="oauth_client_id"/>
                        <field name="oauth_client_secret" password="True"/>
                        <field name="foodpanda_vendor_id"/>
                        <field name="access_token" readonly="1"/>
                        <field name="token_expiry" readonly="1"/>
                    </group>

                    <!-- Chaldal-specific settings -->
                    <group string="Chaldal.com Settings"
                           attrs="{'invisible': [('platform', '!=', 'chaldal')]}">
                        <field name="api_key" password="True"/>
                        <field name="chaldal_vendor_id"/>
                    </group>

                    <!-- Website-specific settings -->
                    <group string="Company Website Settings"
                           attrs="{'invisible': [('platform', '!=', 'website')]}">
                        <field name="website_id"/>
                    </group>

                    <!-- Webhook & Sync Settings -->
                    <group string="Webhook Configuration">
                        <field name="webhook_secret" password="True"/>
                        <field name="webhook_url" readonly="1"/>
                    </group>
                    <group string="Sync Settings">
                        <field name="auto_sync_products"/>
                        <field name="auto_import_orders"/>
                        <field name="auto_sync_inventory"/>
                        <field name="sync_interval"/>
                    </group>

                    <notebook>
                        <page string="Product Mappings" name="mappings">
                            <field name="product_mapping_ids">
                                <tree editable="bottom">
                                    <field name="product_id"/>
                                    <field name="platform_sku"/>
                                    <field name="platform_name"/>
                                    <field name="platform_category"/>
                                    <field name="platform_price"/>
                                    <field name="sync_price"/>
                                    <field name="sync_stock"/>
                                    <field name="last_sync"/>
                                    <field name="sync_status" widget="badge"/>
                                </tree>
                            </field>
                        </page>
                        <page string="Sync Statistics" name="statistics">
                            <group>
                                <field name="last_product_sync"/>
                                <field name="last_order_sync"/>
                                <field name="last_inventory_sync"/>
                                <field name="total_products_synced"/>
                                <field name="total_orders_imported"/>
                            </group>
                        </page>
                    </notebook>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- Sync Log Tree View -->
    <record id="sd_ecommerce_sync_log_tree" model="ir.ui.view">
        <field name="name">sd.ecommerce.sync.log.tree</field>
        <field name="model">sd.ecommerce.sync.log</field>
        <field name="arch" type="xml">
            <tree>
                <field name="start_time"/>
                <field name="channel_id"/>
                <field name="platform"/>
                <field name="sync_type"/>
                <field name="direction"/>
                <field name="records_processed"/>
                <field name="records_success"/>
                <field name="records_failed"/>
                <field name="duration" widget="float_time"/>
                <field name="state" widget="badge"
                       decoration-success="state == 'done'"
                       decoration-danger="state == 'error'"
                       decoration-warning="state == 'running'"/>
            </tree>
        </field>
    </record>

    <!-- E-commerce Orders Tree (filtered view) -->
    <record id="sd_ecommerce_sale_order_tree" model="ir.ui.view">
        <field name="name">sd.ecommerce.sale.order.tree</field>
        <field name="model">sale.order</field>
        <field name="arch" type="xml">
            <tree>
                <field name="name"/>
                <field name="ecommerce_channel_id"/>
                <field name="ecommerce_platform"/>
                <field name="ecommerce_order_id"/>
                <field name="partner_id"/>
                <field name="date_order"/>
                <field name="amount_total"/>
                <field name="ecommerce_payment_method"/>
                <field name="ecommerce_status"/>
                <field name="state"/>
            </tree>
        </field>
    </record>
</odoo>
```

---

## 12. Security Configuration

> **Reference:** INT-001 Section 6 (Security Specifications)

```xml
<!-- security/ecommerce_security.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <record id="group_ecommerce_user" model="res.groups">
        <field name="name">E-commerce User</field>
        <field name="category_id" ref="base.module_category_sales_sales"/>
    </record>

    <record id="group_ecommerce_manager" model="res.groups">
        <field name="name">E-commerce Manager</field>
        <field name="category_id" ref="base.module_category_sales_sales"/>
        <field name="implied_ids" eval="[(4, ref('group_ecommerce_user'))]"/>
    </record>

    <!-- API credential fields restricted to managers only
         Reference: INT-001 Section 6.1 (Credential Management) -->
</odoo>
```

```csv
# security/ir.model.access.csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_ecommerce_channel_user,sd.ecommerce.channel.user,model_sd_ecommerce_channel,group_ecommerce_user,1,0,0,0
access_ecommerce_channel_manager,sd.ecommerce.channel.manager,model_sd_ecommerce_channel,group_ecommerce_manager,1,1,1,1
access_ecommerce_product_mapping_user,sd.ecommerce.product.mapping.user,model_sd_ecommerce_product_mapping,group_ecommerce_user,1,0,0,0
access_ecommerce_product_mapping_manager,sd.ecommerce.product.mapping.manager,model_sd_ecommerce_product_mapping,group_ecommerce_manager,1,1,1,1
access_ecommerce_sync_log_user,sd.ecommerce.sync.log.user,model_sd_ecommerce_sync_log,group_ecommerce_user,1,0,0,0
access_ecommerce_sync_log_manager,sd.ecommerce.sync.log.manager,model_sd_ecommerce_sync_log,group_ecommerce_manager,1,1,1,1
```

---

## 13. Data Mapping Reference

### 13.1 Product Data Mapping (All Platforms)

> **Reference:** INT-001 Section 4.3.1

| Odoo ERP Field | Rokomari | Othoba | Foodpanda | Chaldal |
|----------------|----------|--------|-----------|---------|
| `default_code` | sku | sellerSku | sku | sku |
| `name` | name | productName | name | name |
| `description_sale` | description | description | description | description |
| `list_price` | price | price | price | price |
| `qty_available` | stock | stockQuantity | quantity | quantity |
| `categ_id.name` | category | categoryName | category_id | category |
| `weight` | weight | weight | - | - |
| `barcode` | barcode | ean | - | - |

### 13.2 Order Data Mapping (All Platforms)

> **Reference:** INT-001 Section 4.3.2

| Odoo ERP Field | Rokomari | Othoba | Foodpanda | Chaldal |
|----------------|----------|--------|-----------|---------|
| `client_order_ref` | order_id | orderId | order_id | order_id |
| `date_order` | order_date | createdAt | created_at | created_at |
| `partner_id.name` | customer.name | buyer.name | customer.name | customer.name |
| `partner_id.phone` | customer.phone | buyer.mobile | customer.phone | customer.phone |
| `order_line.product_id` | items[].sku | orderItems[].sellerSku | items[].sku | items[].sku |
| `order_line.product_uom_qty` | items[].quantity | orderItems[].qty | items[].quantity | items[].quantity |
| `order_line.price_unit` | items[].unit_price | orderItems[].price | items[].unit_price | items[].unit_price |
| `amount_total` | total | orderTotal | payment.total | total |

### 13.3 Status Mapping (All Platforms)

| Odoo Status | Rokomari | Othoba | Foodpanda | Chaldal |
|-------------|----------|--------|-----------|---------|
| Quotation | pending | NEW | new | pending |
| Confirmed | confirmed | CONFIRMED | accepted | confirmed |
| Processing | processing | PROCESSING | preparing | processing |
| Shipped | shipped | SHIPPED | ready_for_pickup | dispatched |
| Delivered | delivered | DELIVERED | delivered | delivered |
| Cancelled | cancelled | CANCELLED | rejected | cancelled |

---

## 14. Testing Requirements

### 14.1 Unit Tests

> **Reference:** INT-001 Section 7.1

| Test ID | Description | Expected Result |
|---------|-------------|-----------------|
| UT-ECM-001 | RokomariConnector initialization | Connector created with correct headers |
| UT-ECM-002 | OthobaConnector initialization | Connector created with seller token |
| UT-ECM-003 | FoodpandaConnector OAuth token refresh | New token obtained and cached |
| UT-ECM-004 | ChaldalConnector initialization | Connector created with vendor ID |
| UT-ECM-005 | Rokomari order transformation | Correct standardized format |
| UT-ECM-006 | Othoba order transformation | Correct standardized format |
| UT-ECM-007 | Foodpanda order transformation | Correct standardized format |
| UT-ECM-008 | Stock buffer calculation | Correct quantity after buffer |
| UT-ECM-009 | Partner creation (BD phone format) | Partner with BD country |
| UT-ECM-010 | Webhook signature verification | Valid/invalid signatures detected |

### 14.2 Integration Tests

> **Reference:** INT-001 Section 7.2

| Test ID | Description | Platforms |
|---------|-------------|-----------|
| IT-ECM-001 | Connection test | All 5 platforms |
| IT-ECM-002 | Order fetch and transform | All 4 external platforms |
| IT-ECM-003 | Order import to Sale Order | All 5 platforms |
| IT-ECM-004 | Status update push | All 4 external platforms |
| IT-ECM-005 | Stock push | All 4 external platforms |
| IT-ECM-006 | Product push | Rokomari, Othoba, Foodpanda |
| IT-ECM-007 | Webhook receive and process | Foodpanda, Rokomari, Othoba |
| IT-ECM-008 | OAuth token lifecycle | Foodpanda |

### 14.3 Sandbox Testing

> **Reference:** INT-001 Section 7.3

| Platform | Sandbox URL | Test Credentials |
|----------|-------------|------------------|
| Rokomari | Contact Rokomari | Test API key |
| Othoba | Contact Othoba | Test seller account |
| Foodpanda | sandbox.foodpanda.com | Test vendor account |
| Chaldal | Contact Chaldal | Test vendor account |

---

## 15. Platform Configuration Data

```xml
<!-- data/platform_config_data.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
    <!-- Default Shipping Product -->
    <record id="product_shipping_charge" model="product.product">
        <field name="name">Delivery Charge</field>
        <field name="type">service</field>
        <field name="list_price">0</field>
        <field name="default_code">DELIVERY-CHARGE</field>
        <field name="sale_ok">True</field>
        <field name="purchase_ok">False</field>
    </record>

    <!-- System Parameters for Platform URLs -->
    <record id="param_rokomari_api_url" model="ir.config_parameter">
        <field name="key">ecommerce.rokomari.api_url</field>
        <field name="value">https://api.rokomari.com</field>
    </record>

    <record id="param_othoba_api_url" model="ir.config_parameter">
        <field name="key">ecommerce.othoba.api_url</field>
        <field name="value">https://seller.othoba.com</field>
    </record>

    <record id="param_foodpanda_api_url" model="ir.config_parameter">
        <field name="key">ecommerce.foodpanda.api_url</field>
        <field name="value">https://api.foodpanda.com</field>
    </record>

    <record id="param_chaldal_api_url" model="ir.config_parameter">
        <field name="key">ecommerce.chaldal.api_url</field>
        <field name="value">https://vendor.chaldal.com</field>
    </record>
</odoo>
```

---

## 16. Implementation Checklist

> **Reference:** INT-001 Section 8.2, 8.3

### 16.1 Configuration Checklist

- [ ] Obtain API credentials from Rokomari.com
- [ ] Obtain API credentials and seller token from Othoba.com
- [ ] Obtain OAuth client credentials from Foodpanda
- [ ] Obtain vendor API credentials from Chaldal.com
- [ ] Configure sandbox environments for all platforms
- [ ] Create channel records for each platform
- [ ] Map all 135+ products to platform SKUs
- [ ] Configure webhook endpoints on each platform
- [ ] Set up scheduled jobs (15-30 minute intervals per RFP)
- [ ] Configure stock buffer quantities per channel
- [ ] Test all integrations in sandbox

### 16.2 Go-Live Checklist

- [ ] All products mapped to all platforms
- [ ] Stock buffers configured (prevent overselling per RFP)
- [ ] Webhook URLs registered with all platforms
- [ ] Monitoring dashboard operational
- [ ] Alert recipients configured
- [ ] All connectors tested against production APIs
- [ ] Foodpanda OAuth flow verified in production
- [ ] Documentation complete
- [ ] Support team trained on multi-channel order management

---

## 17. Phase Completion Criteria

| Criteria | Target | Reference |
|----------|--------|-----------|
| Rokomari.com integration | Working (API key auth) | INT-001 Sec 2.1 |
| Othoba.com integration | Working (Seller API) | INT-001 Sec 2.2 |
| Foodpanda integration | Working (OAuth 2.0) | INT-001 Sec 2.3 |
| Chaldal.com integration | Working (Vendor API) | INT-001 Sec 2.4 |
| Company Website integration | Working (Odoo native) | INT-001 Sec 2.5 |
| Order import accuracy | 99%+ | INT-001 Sec 1.2 |
| Order processing time | < 5 minutes | INT-001 Sec 1.2 |
| Inventory sync accuracy | 99%+ | INT-001 Sec 1.2 |
| Status update delivery | 99%+ | INT-001 Sec 1.2 |
| Test coverage | 80%+ | ROADMAP-000 |

---

## 18. Dependencies

### 18.1 Phase Dependencies

| Depends On | Description |
|------------|-------------|
| Phase 2 (sd_core) | Core module with AuditMixin, SequenceMixin |
| Phase 4 (Sales/CRM) | Sale order models, customer models |
| Phase 6 (Inventory) | Stock models, warehouse configuration |
| Phase 7 (Accounting) | Payment terms, pricelist models |

### 18.2 External Dependencies

| Dependency | Version | Purpose |
|------------|---------|---------|
| requests | 2.31+ | HTTP API calls to platforms |
| Redis | 7.x | Message queue for webhook processing |

---

## 19. Risk Register

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Platform API unavailable | High | Medium | Retry with backoff, queue failed syncs |
| Foodpanda OAuth token expiry | Medium | Low | Proactive token refresh cron (45 min) |
| Platform API changes | High | Low | Version-pinned connectors, monitoring |
| Stock overselling | High | Medium | Stock buffer, near-real-time sync |
| Webhook delivery failure | Medium | Medium | Fallback to polling (15 min cron) |
| Rate limiting by platforms | Medium | Medium | Respect rate limits, batch requests |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `connector` | OCA/connector | AGPL-3 | Generic bi-directional connector framework for platform sync |
| `base_rest` | OCA/rest-api | LGPL-3 | REST API framework for platform API consumption |
| `queue_job` | OCA/queue | AGPL-3 | Async job processing for order imports and inventory syncs |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 5.1.8 | Website & E-commerce Module Scope | Multi-platform e-commerce integration | Full |
| RFP 10.1 | E-commerce Platform Integration | Rokomari, Othoba, Foodpanda, Chaldal, Company Website | Full |
| RFP 2.2.3 | Retail & E-commerce Business (10% revenue) | Target: 10%→20% e-commerce revenue share | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| MOD-010 | E-Commerce Module Technical Specification | Detailed technical spec (360 hours) |
| INT-001 | E-Commerce Platform Integration Specification | Platform API specs (280 hours) |

**END OF PHASE 11 DOCUMENT (v2.0)**

**Change Summary v1.0 -> v2.0:**
- REMOVED: WooCommerce connector (not a target platform per RFP)
- REMOVED: Shopify connector (not a target platform per RFP)
- ADDED: Rokomari.com connector (RFP Section 10.1, INT-001 Section 2.1)
- ADDED: Othoba.com connector (RFP Section 10.1, INT-001 Section 2.2)
- ADDED: Foodpanda connector with OAuth 2.0 (RFP Section 10.1, INT-001 Section 2.3)
- ADDED: Chaldal.com connector (RFP Section 10.1, INT-001 Section 2.4)
- ADDED: Company Website connector - Odoo native (INT-001 Section 2.5)
- ADDED: Base abstract connector class with retry logic (INT-001 Section 3.1)
- ADDED: Standardized order format with per-platform transformers
- ADDED: Stock buffer for overselling prevention (RFP Section 10.1)
- ADDED: Bangladesh-specific customer handling (BD phone, country)
- ADDED: Foodpanda OAuth token refresh cron job
- ADDED: Complete data mapping tables (INT-001 Section 4.3)
- ADDED: Platform-specific form views with conditional field visibility
- ADDED: Platform configuration data (default API URLs)
- ADDED: Risk register
- ADDED: Full document cross-references to RFP and INT-001
