# E-COMMERCE PLATFORM INTEGRATION SPECIFICATION
## Smart Distribution ERP Implementation
### INT-001 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | INT-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | Technical Review |
| Estimated Implementation Effort | 280 Person-Hours |

---

## TABLE OF CONTENTS

1. [Integration Overview](#1-integration-overview)
2. [Platform Specifications](#2-platform-specifications)
3. [API Architecture](#3-api-architecture)
4. [Data Flow Specifications](#4-data-flow-specifications)
5. [Error Handling](#5-error-handling)
6. [Security Specifications](#6-security-specifications)
7. [Testing Requirements](#7-testing-requirements)
8. [Implementation Guidelines](#8-implementation-guidelines)

---

## 1. INTEGRATION OVERVIEW

### 1.1 Platforms to Integrate

| Platform | Type | Priority | Implementation Phase |
|----------|------|----------|---------------------|
| Rokomari.com | Marketplace | Critical | Phase 2 |
| Othoba.com | Marketplace | Critical | Phase 2 |
| Foodpanda | Quick Commerce | Critical | Phase 2 |
| Chaldal.com | Grocery | High | Phase 2 |
| Company Website | D2C | Medium | Phase 2 |

### 1.2 Integration Objectives

| Objective | Target Metric |
|-----------|--------------|
| Order import accuracy | 99% |
| Order processing time | < 5 minutes |
| Inventory sync accuracy | 99% |
| Status update delivery | 99% |
| API uptime | 99.5% |

### 1.3 Integration Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Smart Distribution ERP                       │
│                         (Odoo 19 CE)                            │
├─────────────────────────────────────────────────────────────────┤
│                   E-Commerce Integration Layer                   │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐  │
│  │Rokomari │ │ Othoba  │ │Foodpanda│ │ Chaldal │ │ Website │  │
│  │Connector│ │Connector│ │Connector│ │Connector│ │Connector│  │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘  │
│       │          │          │          │          │           │
│  ┌────┴──────────┴──────────┴──────────┴──────────┴────┐      │
│  │               Base Connector Class                    │      │
│  └───────────────────────┬───────────────────────────────┘      │
│                          │                                      │
│  ┌───────────────────────┴───────────────────────────────┐      │
│  │              Message Queue (Redis/RabbitMQ)            │      │
│  └───────────────────────┬───────────────────────────────┘      │
│                          │                                      │
│  ┌───────────────────────┴───────────────────────────────┐      │
│  │                    Odoo Models                         │      │
│  │   (sale.order, product.product, stock.quant, etc.)    │      │
│  └────────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────┘
                                │
                    ┌───────────┴───────────┐
                    │    External APIs      │
    ┌───────────────┼───────────────────────┼───────────────┐
    │               │                       │               │
    ▼               ▼                       ▼               ▼
┌────────┐    ┌────────┐             ┌────────┐      ┌────────┐
│Rokomari│    │ Othoba │             │Foodpanda│     │ Chaldal│
│  API   │    │  API   │             │   API   │     │  API   │
└────────┘    └────────┘             └────────┘      └────────┘
```

---

## 2. PLATFORM SPECIFICATIONS

### 2.1 Rokomari.com Integration

#### 2.1.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Platform Type | Online Marketplace |
| Primary Products | Books, Baby Care, Household |
| API Type | REST |
| Authentication | API Key |
| Documentation | Contact Rokomari for API docs |

#### 2.1.2 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/v1/orders` | GET | Fetch orders |
| `/api/v1/orders/{id}` | GET | Get order details |
| `/api/v1/orders/{id}/status` | PUT | Update order status |
| `/api/v1/products` | POST | Create/Update product |
| `/api/v1/products/{sku}/stock` | PUT | Update stock |
| `/api/v1/products/{sku}` | GET | Get product info |

#### 2.1.3 Authentication

```python
# Rokomari API Authentication
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json',
    'X-Seller-ID': seller_id
}
```

#### 2.1.4 Order Data Structure

```json
{
    "order_id": "ROK-2026020412345",
    "order_date": "2026-02-04T10:30:00+06:00",
    "status": "pending",
    "customer": {
        "name": "Customer Name",
        "phone": "01712345678",
        "email": "customer@email.com",
        "address": {
            "line1": "House 123, Road 5",
            "line2": "Dhanmondi",
            "city": "Dhaka",
            "postal_code": "1205"
        }
    },
    "items": [
        {
            "sku": "SC-WW-160",
            "name": "SmartCare Wet Wipes 160 pcs",
            "quantity": 2,
            "unit_price": 260.00,
            "total": 520.00
        }
    ],
    "subtotal": 520.00,
    "shipping": 50.00,
    "discount": 0.00,
    "total": 570.00,
    "payment_method": "COD",
    "delivery_method": "standard"
}
```

#### 2.1.5 Status Mapping

| Odoo Status | Rokomari Status |
|-------------|-----------------|
| quotation | pending |
| sale | confirmed |
| picking_created | processing |
| shipped | shipped |
| delivered | delivered |
| cancelled | cancelled |

---

### 2.2 Othoba.com Integration

#### 2.2.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Platform Type | General Marketplace |
| Parent Company | Pran-RFL Group |
| Primary Products | All categories |
| API Type | REST |
| Authentication | API Key |

#### 2.2.2 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/seller/api/orders` | GET | Fetch orders |
| `/seller/api/orders/{id}` | GET | Order details |
| `/seller/api/orders/{id}/fulfill` | POST | Update fulfillment |
| `/seller/api/inventory` | PUT | Update inventory |
| `/seller/api/products` | POST/PUT | Manage products |

#### 2.2.3 Authentication

```python
# Othoba API Authentication
headers = {
    'X-API-Key': api_key,
    'X-Seller-Token': seller_token,
    'Content-Type': 'application/json'
}
```

#### 2.2.4 Order Data Structure

```json
{
    "orderId": "OTH2026020498765",
    "createdAt": "2026-02-04T11:00:00.000Z",
    "orderStatus": "NEW",
    "buyer": {
        "name": "Buyer Name",
        "mobile": "+8801812345678",
        "shippingAddress": {
            "street": "123 Main Street",
            "area": "Uttara",
            "city": "Dhaka",
            "postCode": "1230"
        }
    },
    "orderItems": [
        {
            "sellerSku": "SC-WW-160",
            "productName": "SmartCare Wet Wipes 160 pcs",
            "qty": 3,
            "price": 255.00,
            "subtotal": 765.00
        }
    ],
    "orderTotal": 815.00,
    "shippingCharge": 50.00,
    "paymentType": "CashOnDelivery"
}
```

---

### 2.3 Foodpanda Integration

#### 2.3.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Platform Type | Quick Commerce |
| API Documentation | https://developer.foodpanda.com/ |
| API Type | REST |
| Authentication | OAuth 2.0 |
| Real-time Updates | Webhook-based |

#### 2.3.2 API Endpoints (Delivery Hero Q-Commerce API)

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/v1/orders` | GET | Fetch pending orders |
| `/v1/orders/{id}/accept` | POST | Accept order |
| `/v1/orders/{id}/reject` | POST | Reject order |
| `/v1/orders/{id}/ready` | POST | Mark ready for pickup |
| `/v1/assortment/items` | PUT | Update menu items |
| `/v1/assortment/availability` | PUT | Update availability |

#### 2.3.3 OAuth 2.0 Authentication

```python
# Foodpanda OAuth 2.0 Flow
def get_access_token():
    response = requests.post(
        'https://api.foodpanda.com/oauth/token',
        data={
            'grant_type': 'client_credentials',
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET,
            'scope': 'orders:read orders:write assortment:write'
        }
    )
    return response.json()['access_token']

headers = {
    'Authorization': f'Bearer {access_token}',
    'Content-Type': 'application/json'
}
```

#### 2.3.4 Order Data Structure (Foodpanda)

```json
{
    "order_id": "FP-BD-20260204-123456",
    "created_at": "2026-02-04T12:15:00+06:00",
    "status": "new",
    "vendor_id": "smart-distribution-dhaka",
    "customer": {
        "first_name": "John",
        "last_name": "Doe",
        "phone": "+8801712345678"
    },
    "delivery_address": {
        "street_address": "House 45, Road 12, Block C",
        "city": "Dhaka",
        "district": "Gulshan",
        "latitude": 23.7925,
        "longitude": 90.4078
    },
    "items": [
        {
            "id": "item-001",
            "sku": "SC-WW-80",
            "name": "SmartCare Wet Wipes 80 pcs",
            "quantity": 2,
            "unit_price": 145.00,
            "total_price": 290.00,
            "special_instructions": ""
        }
    ],
    "payment": {
        "method": "online",
        "status": "paid",
        "total": 340.00
    },
    "delivery": {
        "fee": 50.00,
        "type": "express",
        "expected_time": "2026-02-04T12:45:00+06:00"
    }
}
```

#### 2.3.5 Webhook Events

| Event | Description | Action |
|-------|-------------|--------|
| `order.created` | New order received | Import order |
| `order.cancelled` | Customer cancelled | Cancel SO |
| `order.modified` | Order items changed | Update SO |
| `delivery.completed` | Delivery done | Mark delivered |

#### 2.3.6 Availability Update

```python
# Update item availability
def update_availability(sku, available, quantity=None):
    payload = {
        "items": [
            {
                "sku": sku,
                "available": available,
                "quantity": quantity  # Optional
            }
        ]
    }
    response = requests.put(
        f'{BASE_URL}/v1/assortment/availability',
        headers=headers,
        json=payload
    )
    return response.json()
```

---

### 2.4 Chaldal.com Integration

#### 2.4.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Platform Type | Online Grocery |
| Primary Products | Grocery, Household, Baby Care |
| API Type | REST |
| Authentication | API Key |
| Documentation | Contact Chaldal for vendor API |

#### 2.4.2 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/vendor/orders` | GET | Fetch orders |
| `/vendor/orders/{id}` | GET | Order details |
| `/vendor/orders/{id}/dispatch` | POST | Mark dispatched |
| `/vendor/inventory/update` | POST | Update stock |

---

### 2.5 Company Website Integration

#### 2.5.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Platform Type | D2C Website |
| Technology | Odoo Website / Custom |
| API Type | Native Odoo / REST |
| Authentication | Session / API Key |

#### 2.5.2 Integration Approach

For the company website, integration is straightforward as it's built on Odoo:

```python
# Direct Odoo Integration
class WebsiteOrder(models.Model):
    _inherit = 'sale.order'

    is_website_order = fields.Boolean(
        string='Website Order',
        default=False
    )

    @api.model
    def create_from_website(self, order_data):
        # Direct creation in Odoo
        return self.create({
            'partner_id': order_data['customer_id'],
            'is_website_order': True,
            'ecommerce_channel_id': self.env.ref('ecommerce.channel_website').id,
            'order_line': [(0, 0, line) for line in order_data['lines']]
        })
```

---

## 3. API ARCHITECTURE

### 3.1 Base Connector Class

```python
from abc import ABC, abstractmethod
import requests
import logging

_logger = logging.getLogger(__name__)


class BaseEcommerceConnector(ABC):
    """
    Abstract base class for all e-commerce platform connectors
    """

    def __init__(self, channel):
        self.channel = channel
        self.base_url = channel.api_base_url
        self.timeout = 30
        self.max_retries = 3

    @abstractmethod
    def authenticate(self):
        """Authenticate with the platform API"""
        pass

    @abstractmethod
    def fetch_orders(self, since=None):
        """Fetch orders from platform"""
        pass

    @abstractmethod
    def update_order_status(self, order, status):
        """Update order status on platform"""
        pass

    @abstractmethod
    def push_product(self, mapping):
        """Push product to platform"""
        pass

    @abstractmethod
    def update_stock(self, sku, quantity):
        """Update stock on platform"""
        pass

    def _make_request(self, method, endpoint, **kwargs):
        """Make HTTP request with retry logic"""
        url = f"{self.base_url}{endpoint}"
        headers = self._get_headers()

        for attempt in range(self.max_retries):
            try:
                response = requests.request(
                    method,
                    url,
                    headers=headers,
                    timeout=self.timeout,
                    **kwargs
                )
                response.raise_for_status()
                return response.json()

            except requests.exceptions.RequestException as e:
                _logger.warning(f"Request failed (attempt {attempt + 1}): {e}")
                if attempt == self.max_retries - 1:
                    raise

        return None

    def _get_headers(self):
        """Get request headers - override in subclass"""
        return {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

    def test_connection(self):
        """Test API connection"""
        try:
            self.authenticate()
            return True
        except Exception as e:
            _logger.error(f"Connection test failed: {e}")
            return False


class RokomariConnector(BaseEcommerceConnector):
    """Connector for Rokomari.com API"""

    def authenticate(self):
        # Rokomari uses API key, no token refresh needed
        return True

    def _get_headers(self):
        return {
            'Authorization': f'Bearer {self.channel.api_key}',
            'Content-Type': 'application/json',
            'X-Seller-ID': self.channel.api_secret  # Seller ID stored in secret
        }

    def fetch_orders(self, since=None):
        params = {}
        if since:
            params['since'] = since.isoformat()

        orders = self._make_request('GET', '/api/v1/orders', params=params)
        return self._transform_orders(orders.get('data', []))

    def _transform_orders(self, platform_orders):
        """Transform Rokomari orders to standard format"""
        transformed = []
        for order in platform_orders:
            transformed.append({
                'order_id': order['order_id'],
                'order_date': order['order_date'],
                'status': order['status'],
                'customer': {
                    'name': order['customer']['name'],
                    'phone': order['customer']['phone'],
                    'address': self._format_address(order['customer']['address'])
                },
                'items': [
                    {
                        'sku': item['sku'],
                        'quantity': item['quantity'],
                        'price': item['unit_price']
                    }
                    for item in order['items']
                ],
                'total': order['total'],
                'payment_method': order['payment_method']
            })
        return transformed

    def update_order_status(self, order, status):
        status_map = {
            'confirmed': 'confirmed',
            'shipped': 'shipped',
            'delivered': 'delivered',
            'cancelled': 'cancelled'
        }
        platform_status = status_map.get(status)
        if platform_status:
            return self._make_request(
                'PUT',
                f"/api/v1/orders/{order.platform_order_id}/status",
                json={'status': platform_status}
            )

    def push_product(self, mapping):
        product = mapping.product_id
        data = {
            'sku': mapping.platform_sku,
            'name': product.name,
            'description': product.description_sale or '',
            'price': mapping.get_effective_price(),
            'category': mapping.platform_category
        }
        return self._make_request('POST', '/api/v1/products', json=data)

    def update_stock(self, sku, quantity):
        return self._make_request(
            'PUT',
            f'/api/v1/products/{sku}/stock',
            json={'quantity': quantity}
        )


class FoodpandaConnector(BaseEcommerceConnector):
    """Connector for Foodpanda Q-Commerce API"""

    def __init__(self, channel):
        super().__init__(channel)
        self.access_token = None
        self.token_expiry = None

    def authenticate(self):
        """OAuth 2.0 authentication"""
        if self.access_token and self.token_expiry > datetime.now():
            return True

        response = requests.post(
            f'{self.base_url}/oauth/token',
            data={
                'grant_type': 'client_credentials',
                'client_id': self.channel.oauth_client_id,
                'client_secret': self.channel.oauth_client_secret,
                'scope': 'orders:read orders:write assortment:write'
            }
        )
        response.raise_for_status()
        token_data = response.json()

        self.access_token = token_data['access_token']
        self.token_expiry = datetime.now() + timedelta(
            seconds=token_data.get('expires_in', 3600)
        )

        # Store token in channel
        self.channel.write({
            'access_token': self.access_token,
            'token_expiry': self.token_expiry
        })

        return True

    def _get_headers(self):
        self.authenticate()
        return {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

    def fetch_orders(self, since=None):
        params = {'status': 'new'}
        if since:
            params['created_after'] = since.isoformat()

        orders = self._make_request('GET', '/v1/orders', params=params)
        return self._transform_orders(orders.get('orders', []))

    def _transform_orders(self, platform_orders):
        """Transform Foodpanda orders to standard format"""
        transformed = []
        for order in platform_orders:
            transformed.append({
                'order_id': order['order_id'],
                'order_date': order['created_at'],
                'status': order['status'],
                'customer': {
                    'name': f"{order['customer']['first_name']} {order['customer']['last_name']}",
                    'phone': order['customer']['phone'],
                    'address': order['delivery_address']['street_address']
                },
                'items': [
                    {
                        'sku': item['sku'],
                        'quantity': item['quantity'],
                        'price': item['unit_price']
                    }
                    for item in order['items']
                ],
                'total': order['payment']['total'],
                'payment_method': order['payment']['method']
            })
        return transformed

    def accept_order(self, order_id, preparation_time=15):
        """Accept incoming order"""
        return self._make_request(
            'POST',
            f'/v1/orders/{order_id}/accept',
            json={'preparation_time': preparation_time}
        )

    def reject_order(self, order_id, reason):
        """Reject incoming order"""
        return self._make_request(
            'POST',
            f'/v1/orders/{order_id}/reject',
            json={'reason': reason}
        )

    def mark_ready(self, order_id):
        """Mark order ready for pickup"""
        return self._make_request(
            'POST',
            f'/v1/orders/{order_id}/ready'
        )

    def update_order_status(self, order, status):
        if status == 'confirmed':
            return self.accept_order(order.platform_order_id)
        elif status == 'ready':
            return self.mark_ready(order.platform_order_id)
        elif status == 'cancelled':
            return self.reject_order(order.platform_order_id, 'Out of stock')

    def push_product(self, mapping):
        """Update menu item"""
        product = mapping.product_id
        data = {
            'items': [{
                'sku': mapping.platform_sku,
                'name': product.name,
                'description': product.description_sale or '',
                'price': mapping.get_effective_price(),
                'available': True
            }]
        }
        return self._make_request('PUT', '/v1/assortment/items', json=data)

    def update_stock(self, sku, quantity):
        """Update item availability"""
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

### 3.2 Webhook Handler

```python
from odoo import http
from odoo.http import request
import json
import hmac
import hashlib


class EcommerceWebhookController(http.Controller):
    """
    Webhook endpoints for receiving real-time updates from platforms
    """

    @http.route('/webhook/foodpanda', type='json', auth='public', methods=['POST'], csrf=False)
    def foodpanda_webhook(self):
        """Handle Foodpanda webhook events"""
        data = request.jsonrequest
        event_type = data.get('event_type')
        payload = data.get('payload')

        # Verify webhook signature
        signature = request.httprequest.headers.get('X-Webhook-Signature')
        if not self._verify_foodpanda_signature(request.httprequest.data, signature):
            return {'status': 'error', 'message': 'Invalid signature'}

        # Get channel
        channel = request.env['ecommerce.channel'].sudo().search([
            ('platform_type', '=', 'foodpanda'),
            ('sync_enabled', '=', True)
        ], limit=1)

        if not channel:
            return {'status': 'error', 'message': 'Channel not found'}

        # Process event
        if event_type == 'order.created':
            self._process_new_order(channel, payload)
        elif event_type == 'order.cancelled':
            self._process_order_cancellation(channel, payload)
        elif event_type == 'delivery.completed':
            self._process_delivery_complete(channel, payload)

        return {'status': 'success'}

    def _verify_foodpanda_signature(self, payload, signature):
        """Verify HMAC signature from Foodpanda"""
        secret = request.env['ir.config_parameter'].sudo().get_param(
            'ecommerce.foodpanda_webhook_secret'
        )
        expected = hmac.new(
            secret.encode(),
            payload,
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(signature, expected)

    def _process_new_order(self, channel, payload):
        """Process new order webhook"""
        connector = channel._get_connector()
        order_data = connector._transform_orders([payload])[0]
        channel._import_order(order_data)

    def _process_order_cancellation(self, channel, payload):
        """Process order cancellation"""
        order = request.env['ecommerce.order'].sudo().search([
            ('channel_id', '=', channel.id),
            ('platform_order_id', '=', payload['order_id'])
        ], limit=1)

        if order and order.sale_order_id:
            order.sale_order_id.action_cancel()
            order.state = 'cancelled'

    def _process_delivery_complete(self, channel, payload):
        """Process delivery completion"""
        order = request.env['ecommerce.order'].sudo().search([
            ('channel_id', '=', channel.id),
            ('platform_order_id', '=', payload['order_id'])
        ], limit=1)

        if order:
            order.state = 'delivered'


    @http.route('/webhook/rokomari', type='json', auth='public', methods=['POST'], csrf=False)
    def rokomari_webhook(self):
        """Handle Rokomari webhook events"""
        # Similar implementation for Rokomari
        pass

    @http.route('/webhook/othoba', type='json', auth='public', methods=['POST'], csrf=False)
    def othoba_webhook(self):
        """Handle Othoba webhook events"""
        # Similar implementation for Othoba
        pass
```

---

## 4. DATA FLOW SPECIFICATIONS

### 4.1 Order Import Flow

```
Platform                    ERP System
   │                            │
   │  1. New Order Created      │
   │ ───────────────────────────│──> Webhook/Poll
   │                            │
   │                            │  2. Parse Order Data
   │                            │
   │                            │  3. Validate Order
   │                            │     - Products exist?
   │                            │     - Stock available?
   │                            │     - Customer valid?
   │                            │
   │                            │  4. Create/Find Customer
   │                            │
   │                            │  5. Create Sale Order
   │                            │
   │                            │  6. Create Ecommerce Order
   │                            │
   │  7. Confirm Order          │
   │ <──────────────────────────│
   │                            │
   │                            │  8. Auto-Confirm SO
   │                            │
   │  9. Status: Confirmed      │
   │ <──────────────────────────│
   │                            │
```

### 4.2 Inventory Sync Flow

```
ERP System                  Platform
   │                            │
   │  Stock Change Event        │
   │  (Sale, Receipt, Adjust)   │
   │        │                   │
   │        ▼                   │
   │  Queue Sync Job            │
   │        │                   │
   │        ▼                   │
   │  Calculate Available       │
   │  Stock per Channel         │
   │        │                   │
   │        ▼                   │
   │  Push to Platform ─────────│──> Update Stock
   │                            │
   │                            │  Platform Updates
   │                            │  Product Availability
   │                            │
```

### 4.3 Data Mapping Specifications

#### 4.3.1 Product Data Mapping

| ERP Field | Rokomari | Othoba | Foodpanda |
|-----------|----------|--------|-----------|
| default_code | sku | sellerSku | sku |
| name | name | productName | name |
| description_sale | description | description | description |
| list_price | price | price | price |
| qty_available | stock | stockQuantity | quantity |
| categ_id.name | category | categoryName | category_id |
| weight | weight | weight | - |
| barcode | barcode | ean | - |

#### 4.3.2 Order Data Mapping

| ERP Field | Rokomari | Othoba | Foodpanda |
|-----------|----------|--------|-----------|
| client_order_ref | order_id | orderId | order_id |
| date_order | order_date | createdAt | created_at |
| partner_id.name | customer.name | buyer.name | customer.name |
| partner_id.phone | customer.phone | buyer.mobile | customer.phone |
| order_line.product_id | items[].sku | orderItems[].sellerSku | items[].sku |
| order_line.product_uom_qty | items[].quantity | orderItems[].qty | items[].quantity |
| order_line.price_unit | items[].unit_price | orderItems[].price | items[].unit_price |
| amount_total | total | orderTotal | payment.total |

---

## 5. ERROR HANDLING

### 5.1 Error Categories

| Category | Examples | Handling |
|----------|----------|----------|
| Connection | Timeout, DNS failure | Retry with backoff |
| Authentication | Invalid token, expired | Refresh token, alert |
| Validation | Missing fields, invalid data | Log, skip, alert |
| Business | Out of stock, invalid SKU | Log, create alert |
| Rate Limit | Too many requests | Backoff, queue |

### 5.2 Retry Strategy

```python
RETRY_CONFIG = {
    'max_retries': 3,
    'initial_delay': 1,  # seconds
    'backoff_multiplier': 2,
    'max_delay': 60,
    'retry_on': [
        requests.exceptions.Timeout,
        requests.exceptions.ConnectionError,
        requests.exceptions.HTTPError  # 5xx errors only
    ]
}

def retry_with_backoff(func):
    """Decorator for retry with exponential backoff"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        delay = RETRY_CONFIG['initial_delay']

        for attempt in range(RETRY_CONFIG['max_retries']):
            try:
                return func(*args, **kwargs)
            except tuple(RETRY_CONFIG['retry_on']) as e:
                if attempt == RETRY_CONFIG['max_retries'] - 1:
                    raise
                time.sleep(delay)
                delay = min(
                    delay * RETRY_CONFIG['backoff_multiplier'],
                    RETRY_CONFIG['max_delay']
                )

    return wrapper
```

### 5.3 Error Logging

```python
def log_sync_error(channel, sync_type, error, order_data=None):
    """Log sync error for tracking and debugging"""
    env['ecommerce.sync.log'].create({
        'channel_id': channel.id,
        'sync_type': sync_type,
        'status': 'failed',
        'error_message': str(error),
        'raw_data': json.dumps(order_data) if order_data else None
    })

    # Create activity for follow-up
    if sync_type == 'orders':
        channel.activity_schedule(
            'mail.mail_activity_data_todo',
            note=f"Order sync failed: {error}",
            user_id=channel.create_uid.id
        )
```

---

## 6. SECURITY SPECIFICATIONS

### 6.1 Credential Management

| Credential | Storage | Encryption |
|------------|---------|------------|
| API Key | Odoo field | AES-256 |
| API Secret | Odoo field | AES-256 |
| OAuth Client ID | Odoo field | AES-256 |
| OAuth Secret | Odoo field | AES-256 |
| Access Token | Odoo field | AES-256 |
| Webhook Secret | System param | AES-256 |

### 6.2 API Security

| Requirement | Implementation |
|-------------|----------------|
| HTTPS | All API calls over TLS 1.2+ |
| IP Whitelist | Configure per platform |
| Rate Limiting | Respect platform limits |
| Request Signing | HMAC for webhooks |
| Token Rotation | Refresh before expiry |

### 6.3 Access Control

```xml
<!-- Security Groups -->
<record id="group_ecommerce_user" model="res.groups">
    <field name="name">E-Commerce User</field>
    <field name="category_id" ref="base.module_category_sales"/>
</record>

<record id="group_ecommerce_manager" model="res.groups">
    <field name="name">E-Commerce Manager</field>
    <field name="category_id" ref="base.module_category_sales"/>
    <field name="implied_ids" eval="[(4, ref('group_ecommerce_user'))]"/>
</record>

<!-- Credential field visibility -->
<field name="api_key" groups="ecommerce.group_ecommerce_manager"/>
<field name="api_secret" groups="ecommerce.group_ecommerce_manager"/>
```

---

## 7. TESTING REQUIREMENTS

### 7.1 Unit Tests

| Test ID | Description | Expected Result |
|---------|-------------|-----------------|
| UT-INT-001 | Connector initialization | Connector created |
| UT-INT-002 | Order transformation | Correct mapping |
| UT-INT-003 | Stock calculation | Accurate quantity |
| UT-INT-004 | Price markup | Correct price |

### 7.2 Integration Tests

| Test ID | Description | Platform |
|---------|-------------|----------|
| IT-INT-001 | Connection test | All platforms |
| IT-INT-002 | Order fetch | All platforms |
| IT-INT-003 | Status update | All platforms |
| IT-INT-004 | Stock push | All platforms |

### 7.3 Sandbox Testing

Each platform provides sandbox/test environments:

| Platform | Sandbox URL | Test Credentials |
|----------|-------------|------------------|
| Rokomari | Contact Rokomari | Test API key |
| Othoba | Contact Othoba | Test seller account |
| Foodpanda | sandbox.foodpanda.com | Test vendor account |
| Chaldal | Contact Chaldal | Test vendor account |

---

## 8. IMPLEMENTATION GUIDELINES

### 8.1 Implementation Phases

| Phase | Platform | Duration |
|-------|----------|----------|
| Phase 1 | Foodpanda (OAuth) | 3 weeks |
| Phase 2 | Rokomari | 2 weeks |
| Phase 3 | Othoba | 2 weeks |
| Phase 4 | Chaldal | 2 weeks |
| Phase 5 | Website | 1 week |

### 8.2 Configuration Checklist

- [ ] Obtain API credentials from each platform
- [ ] Configure sandbox environments
- [ ] Create channel records
- [ ] Map products to platforms
- [ ] Configure webhook endpoints
- [ ] Set up scheduled jobs
- [ ] Test all integrations
- [ ] Move to production

### 8.3 Go-Live Checklist

- [ ] All products mapped
- [ ] Stock buffers configured
- [ ] Webhook URLs registered
- [ ] Monitoring configured
- [ ] Alert recipients set
- [ ] Documentation complete
- [ ] Support team trained

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
