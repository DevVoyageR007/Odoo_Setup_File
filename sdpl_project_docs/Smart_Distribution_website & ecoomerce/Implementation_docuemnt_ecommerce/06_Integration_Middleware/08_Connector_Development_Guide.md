# Connector Development Guide

**Document ID:** CON-002  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This guide provides step-by-step instructions for developing new connectors for the Smart Distribution E-Commerce platform. It covers the complete development lifecycle from setup to deployment.

---

## 2. Prerequisites

### 2.1 Development Environment

- Python 3.11+
- Odoo 19 CE development environment
- Redis for testing message queues
- API documentation for the target provider

### 2.2 Required Knowledge

- Odoo ORM and module development
- REST API integration patterns
- Python async/await (for async operations)
- OAuth 2.0 authentication flows

---

## 3. Connector Development Steps

### 3.1 Step 1: Create Connector Structure

```
sd_connector_newprovider/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── newprovider_config.py
├── connectors/
│   ├── __init__.py
│   └── newprovider_connector.py
├── tests/
│   ├── __init__.py
│   └── test_newprovider.py
├── data/
│   └── newprovider_data.xml
└── views/
    └── newprovider_views.xml
```

### 3.2 Step 2: Define Connector Manifest

```python
# __manifest__.py

{
    'name': 'NewProvider Connector',
    'version': '1.0.0',
    'category': 'Connectors',
    'summary': 'Integration with NewProvider marketplace/payment/logistics',
    'description': """
        Connector for integrating Smart Distribution with NewProvider.
        
        Features:
        - Product synchronization
        - Order management
        - Inventory updates
        - [Add specific features]
    """,
    'author': 'Smart Distribution',
    'website': 'https://smartdistributionbd.com',
    'depends': [
        'base',
        'sd_connector_base',  # Base connector framework
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/newprovider_config_views.xml',
        'data/newprovider_data.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### 3.3 Step 3: Implement Connector Class

```python
# connectors/newprovider_connector.py

from typing import List, Dict, Optional, Any
from datetime import datetime
import logging
import requests

from odoo.addons.sd_connector_base.connectors import (
    BaseConnector,
    register_connector,
    ConnectorConfig,
    AuthToken
)
from odoo.addons.sd_connector_base.connectors.capabilities import (
    ProductSyncCapability,
    OrderManagementCapability,
    ProductData,
    OrderData
)

_logger = logging.getLogger(__name__)

@register_connector('newprovider')
class NewProviderConnector(BaseConnector, ProductSyncCapability, OrderManagementCapability):
    """
    Connector for NewProvider integration.
    
    API Documentation: [Link to API docs]
    """
    
    provider_code = 'newprovider'
    
    # API Endpoints
    ENDPOINTS = {
        'auth': '/oauth/token',
        'products': '/api/v1/products',
        'orders': '/api/v1/orders',
        'inventory': '/api/v1/inventory',
        'health': '/api/v1/health',
    }
    
    def __init__(self, env, config=None):
        super().__init__(env, config)
        self._session = requests.Session()
    
    def authenticate(self) -> AuthToken:
        """
        Authenticate with NewProvider OAuth 2.0.
        
        Returns:
            AuthToken: Authentication token
        """
        url = f"{self.config.base_url}{self.ENDPOINTS['auth']}"
        
        payload = {
            'grant_type': 'client_credentials',
            'client_id': self.config.client_id,
            'client_secret': self.config.client_secret,
            'scope': 'read write'
        }
        
        response = self._session.post(
            url,
            data=payload,
            timeout=self.config.timeout
        )
        response.raise_for_status()
        
        data = response.json()
        
        return AuthToken(
            access_token=data['access_token'],
            refresh_token=data.get('refresh_token'),
            expires_at=datetime.now().timestamp() + data['expires_in'],
            token_type=data.get('token_type', 'Bearer')
        )
    
    def is_healthy(self) -> bool:
        """Check if NewProvider API is healthy."""
        try:
            url = f"{self.config.base_url}{self.ENDPOINTS['health']}"
            response = self._session.get(url, timeout=10)
            return response.status_code == 200
        except Exception as e:
            _logger.warning(f"Health check failed: {e}")
            return False
    
    def get_config_schema(self) -> Dict[str, Any]:
        """Get configuration schema."""
        return {
            'required': ['base_url', 'client_id', 'client_secret'],
            'optional': ['timeout', 'max_retries'],
            'fields': {
                'base_url': {
                    'type': 'string',
                    'description': 'API base URL',
                    'example': 'https://api.newprovider.com'
                },
                'client_id': {
                    'type': 'string',
                    'description': 'OAuth client ID'
                },
                'client_secret': {
                    'type': 'string',
                    'description': 'OAuth client secret',
                    'secret': True
                }
            }
        }
    
    # =========================================================================
    # ProductSyncCapability Implementation
    # =========================================================================
    
    def list_products(self, page: int = 1, per_page: int = 100) -> List[ProductData]:
        """List products from NewProvider."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['products']}"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}",
            'Content-Type': 'application/json'
        }
        
        params = {
            'page': page,
            'per_page': per_page
        }
        
        # Make request with circuit breaker
        response = self._make_request('GET', url, headers=headers, params=params)
        
        products = []
        for item in response.get('products', []):
            products.append(self._parse_product(item))
        
        return products
    
    def get_product(self, sku: str) -> Optional[ProductData]:
        """Get single product by SKU."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['products']}/{sku}"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}"
        }
        
        try:
            response = self._make_request('GET', url, headers=headers)
            return self._parse_product(response)
        except requests.HTTPError as e:
            if e.response.status_code == 404:
                return None
            raise
    
    def update_stock(self, sku: str, quantity: int) -> bool:
        """Update stock quantity for a product."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['inventory']}/{sku}"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}",
            'Content-Type': 'application/json'
        }
        
        payload = {
            'sku': sku,
            'quantity': quantity,
            'updated_at': datetime.now().isoformat()
        }
        
        try:
            response = self._make_request('PUT', url, headers=headers, json=payload)
            return response.get('success', False)
        except Exception as e:
            _logger.error(f"Failed to update stock for {sku}: {e}")
            return False
    
    def update_price(self, sku: str, price: float) -> bool:
        """Update product price."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['products']}/{sku}/price"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}",
            'Content-Type': 'application/json'
        }
        
        payload = {
            'price': price,
            'currency': 'BDT'
        }
        
        try:
            response = self._make_request('PUT', url, headers=headers, json=payload)
            return response.get('success', False)
        except Exception as e:
            _logger.error(f"Failed to update price for {sku}: {e}")
            return False
    
    # =========================================================================
    # OrderManagementCapability Implementation
    # =========================================================================
    
    def list_orders(self, since: Optional[datetime] = None) -> List[OrderData]:
        """List orders from NewProvider."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['orders']}"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}"
        }
        
        params = {}
        if since:
            params['modified_after'] = since.isoformat()
        
        response = self._make_request('GET', url, headers=headers, params=params)
        
        orders = []
        for item in response.get('orders', []):
            orders.append(self._parse_order(item))
        
        return orders
    
    def get_order(self, order_id: str) -> Optional[OrderData]:
        """Get order details."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['orders']}/{order_id}"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}"
        }
        
        try:
            response = self._make_request('GET', url, headers=headers)
            return self._parse_order(response)
        except requests.HTTPError as e:
            if e.response.status_code == 404:
                return None
            raise
    
    def update_order_status(self, order_id: str, status: str,
                           tracking_info: Optional[Dict] = None) -> bool:
        """Update order status."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['orders']}/{order_id}/status"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}",
            'Content-Type': 'application/json'
        }
        
        payload = {
            'status': self._map_status_to_provider(status),
            'updated_at': datetime.now().isoformat()
        }
        
        if tracking_info:
            payload['tracking'] = tracking_info
        
        try:
            response = self._make_request('PUT', url, headers=headers, json=payload)
            return response.get('success', False)
        except Exception as e:
            _logger.error(f"Failed to update order status: {e}")
            return False
    
    def cancel_order(self, order_id: str, reason: Optional[str] = None) -> bool:
        """Cancel an order."""
        token = self.get_auth_token()
        
        url = f"{self.config.base_url}{self.ENDPOINTS['orders']}/{order_id}/cancel"
        
        headers = {
            'Authorization': f"Bearer {token.access_token}",
            'Content-Type': 'application/json'
        }
        
        payload = {}
        if reason:
            payload['cancellation_reason'] = reason
        
        try:
            response = self._make_request('POST', url, headers=headers, json=payload)
            return response.get('success', False)
        except Exception as e:
            _logger.error(f"Failed to cancel order: {e}")
            return False
    
    # =========================================================================
    # Helper Methods
    # =========================================================================
    
    def _parse_product(self, data: Dict) -> ProductData:
        """Parse product data from API response."""
        return ProductData(
            sku=data['sku'],
            name=data['name'],
            description=data.get('description'),
            price=float(data['price']),
            stock_quantity=int(data.get('stock', 0)),
            category=data.get('category'),
            images=data.get('images', []),
            attributes=data.get('attributes', {})
        )
    
    def _parse_order(self, data: Dict) -> OrderData:
        """Parse order data from API response."""
        return OrderData(
            external_order_id=str(data['order_id']),
            customer_email=data['customer']['email'],
            customer_phone=data['customer']['phone'],
            shipping_address=data['shipping_address'],
            items=data['items'],
            total_amount=float(data['total']),
            currency=data.get('currency', 'BDT'),
            status=self._map_status_from_provider(data['status']),
            created_at=datetime.fromisoformat(data['created_at'].replace('Z', '+00:00'))
        )
    
    def _map_status_from_provider(self, provider_status: str) -> str:
        """Map provider status to internal status."""
        status_map = {
            'pending': 'pending',
            'confirmed': 'confirmed',
            'processing': 'processing',
            'shipped': 'shipped',
            'delivered': 'delivered',
            'cancelled': 'cancelled',
            'refunded': 'refunded'
        }
        return status_map.get(provider_status.lower(), 'unknown')
    
    def _map_status_to_provider(self, internal_status: str) -> str:
        """Map internal status to provider status."""
        status_map = {
            'confirmed': 'confirmed',
            'processing': 'processing',
            'shipped': 'shipped',
            'delivered': 'delivered',
            'cancelled': 'cancelled'
        }
        return status_map.get(internal_status, 'pending')
```

### 3.4 Step 4: Create Configuration Model

```python
# models/newprovider_config.py

from odoo import models, fields, api

class NewProviderConfig(models.Model):
    _name = 'newprovider.config'
    _description = 'NewProvider Configuration'
    _inherit = 'connector.config'
    
    # NewProvider-specific settings
    webhook_endpoint = fields.Char(
        string='Webhook Endpoint',
        default='/webhooks/newprovider'
    )
    
    default_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Default Warehouse'
    )
    
    sync_frequency = fields.Integer(
        string='Sync Frequency (minutes)',
        default=5
    )
    
    # Status mappings
    status_mapping_ids = fields.One2many(
        'newprovider.status.mapping',
        'config_id',
        string='Status Mappings'
    )

class NewProviderStatusMapping(models.Model):
    _name = 'newprovider.status.mapping'
    _description = 'NewProvider Status Mapping'
    
    config_id = fields.Many2one('newprovider.config', required=True)
    
    provider_status = fields.Char(string='Provider Status', required=True)
    internal_status = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ], string='Internal Status', required=True)
```

---

## 4. Testing the Connector

### 4.1 Unit Tests

```python
# tests/test_newprovider.py

from unittest.mock import Mock, patch, MagicMock
from datetime import datetime
import json

from odoo.tests.common import TransactionCase
from odoo.addons.sd_connector_newprovider.connectors import NewProviderConnector

class TestNewProviderConnector(TransactionCase):
    """Tests for NewProvider connector."""
    
    def setUp(self):
        super().setUp()
        
        # Create test configuration
        self.config = self.env['connector.config'].create({
            'provider_code': 'newprovider',
            'base_url': 'https://api.newprovider.com',
            'client_id': 'test_client_id',
            'client_secret': 'test_client_secret',
            'environment': 'sandbox',
            'active': True
        })
        
        self.connector = NewProviderConnector(self.env)
    
    @patch('requests.Session.post')
    def test_authenticate(self, mock_post):
        """Test OAuth authentication."""
        # Mock response
        mock_response = Mock()
        mock_response.json.return_value = {
            'access_token': 'test_token',
            'token_type': 'Bearer',
            'expires_in': 3600
        }
        mock_response.raise_for_status = Mock()
        mock_post.return_value = mock_response
        
        # Test
        token = self.connector.authenticate()
        
        # Assert
        self.assertEqual(token.access_token, 'test_token')
        self.assertEqual(token.token_type, 'Bearer')
        self.assertIsNotNone(token.expires_at)
    
    @patch('requests.Session.get')
    @patch.object(NewProviderConnector, 'authenticate')
    def test_list_products(self, mock_auth, mock_get):
        """Test listing products."""
        # Setup
        mock_auth.return_value = MagicMock(
            access_token='test_token',
            token_type='Bearer'
        )
        
        mock_response = Mock()
        mock_response.json.return_value = {
            'products': [
                {
                    'sku': 'TEST001',
                    'name': 'Test Product',
                    'price': '100.00',
                    'stock': 50,
                    'images': [],
                    'attributes': {}
                }
            ]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response
        
        # Test
        products = self.connector.list_products()
        
        # Assert
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0].sku, 'TEST001')
        self.assertEqual(products[0].price, 100.00)
    
    @patch('requests.Session.put')
    @patch.object(NewProviderConnector, 'authenticate')
    def test_update_stock(self, mock_auth, mock_put):
        """Test updating stock."""
        # Setup
        mock_auth.return_value = MagicMock(
            access_token='test_token',
            token_type='Bearer'
        )
        
        mock_response = Mock()
        mock_response.json.return_value = {'success': True}
        mock_response.raise_for_status = Mock()
        mock_put.return_value = mock_response
        
        # Test
        result = self.connector.update_stock('TEST001', 100)
        
        # Assert
        self.assertTrue(result)
```

### 4.2 Integration Tests

```python
# tests/test_newprovider_integration.py

import os
from odoo.tests.common import TransactionCase

class TestNewProviderIntegration(TransactionCase):
    """Integration tests with real NewProvider API (sandbox)."""
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        # Skip if no sandbox credentials
        if not os.environ.get('NEWPROVIDER_TEST_CLIENT_ID'):
            cls.skipTest('No sandbox credentials available')
    
    def test_end_to_end_order_flow(self):
        """Test complete order flow."""
        # Create real connector with sandbox credentials
        connector = NewProviderConnector(self.env)
        
        # 1. Test health check
        self.assertTrue(connector.is_healthy())
        
        # 2. List products
        products = connector.list_products(per_page=5)
        self.assertIsInstance(products, list)
        
        # 3. Get specific product
        if products:
            product = connector.get_product(products[0].sku)
            self.assertIsNotNone(product)
```

---

## 5. Best Practices

### 5.1 Code Organization

1. **Separation of Concerns**: Keep connector logic separate from Odoo business logic
2. **Error Handling**: Always use the framework's error handling utilities
3. **Logging**: Use structured logging for all operations
4. **Testing**: Write both unit and integration tests

### 5.2 Security

1. **Credential Storage**: Never hardcode credentials; use Odoo's config system
2. **HTTPS Only**: Always use HTTPS for API calls
3. **Token Management**: Implement proper token refresh logic
4. **Input Validation**: Validate all inputs before sending to external APIs

### 5.3 Performance

1. **Caching**: Cache authentication tokens and frequently accessed data
2. **Batch Operations**: Use batch APIs when available
3. **Rate Limiting**: Respect provider rate limits
4. **Async Processing**: Use Celery for long-running operations

---

## 6. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
