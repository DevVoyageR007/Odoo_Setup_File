# sd_marketplace_integration Module Specification

**Document ID:** SD-BE-010  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [Supported Marketplaces](#2-supported-marketplaces)
3. [Architecture](#3-architecture)
4. [Data Models](#4-data-models)
5. [Connector Implementation](#5-connector-implementation)
6. [Order Import Flow](#6-order-import-flow)
7. [Inventory Sync](#7-inventory-sync)
8. [Error Handling](#8-error-handling)
9. [Configuration](#9-configuration)
10. [Testing](#10-testing)

---

## 1. Module Overview

### 1.1 Purpose

The `sd_marketplace_integration` module provides connectivity between Smart Distribution's Odoo ERP and third-party e-commerce marketplaces including Rokomari, Foodpanda, Othoba, and Chaldal.

### 1.2 Key Features

- Multi-platform order import and management
- Real-time inventory synchronization
- Automated order status updates
- Product catalog mapping
- Error logging and retry mechanisms
- Webhook support for instant notifications

---

## 2. Supported Marketplaces

### 2.1 Platform Matrix

| Platform | Order Import | Stock Sync | Price Sync | Webhook | Priority |
|----------|-------------|------------|------------|---------|----------|
| Rokomari | API Polling | Yes | Yes | No | P1 |
| Foodpanda | Webhook | Yes | Push | Yes | P1 |
| Othoba | API Polling | Yes | Yes | No | P1 |
| Chaldal | API Polling | Yes | No | No | P2 |

### 2.2 Sync Frequencies

| Platform | Order Import | Stock Sync | Price Sync |
|----------|-------------|------------|------------|
| Rokomari | 15 min | 15 min | 24 hours |
| Foodpanda | Real-time | 5 min | Push |
| Othoba | 15 min | 15 min | 24 hours |
| Chaldal | 30 min | 30 min | - |

---

## 3. Architecture

### 3.1 Connector Pattern

```python
# models/base_connector.py
from abc import ABC, abstractmethod

class MarketplaceConnector(ABC):
    """Abstract base class for marketplace connectors"""
    
    @abstractmethod
    def authenticate(self):
        """Authenticate with marketplace API"""
        pass
    
    @abstractmethod
    def fetch_orders(self, since):
        """Fetch orders from marketplace"""
        pass
    
    @abstractmethod
    def update_stock(self, sku, quantity):
        """Update stock for product"""
        pass
    
    @abstractmethod
    def update_order_status(self, order_id, status):
        """Update order status on marketplace"""
        pass
```

---

## 4. Data Models

### 4.1 Marketplace Configuration

```python
class MarketplaceConfig(models.Model):
    _name = 'marketplace.config'
    _description = 'Marketplace Configuration'
    
    name = fields.Char(required=True)
    platform = fields.Selection([
        ('rokomari', 'Rokomari'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba'),
        ('chaldal', 'Chaldal'),
    ], required=True)
    
    # API Configuration
    api_base_url = fields.Char(string='API Base URL')
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret')
    webhook_secret = fields.Char(string='Webhook Secret')
    
    # Sync Settings
    order_sync_enabled = fields.Boolean(default=True)
    stock_sync_enabled = fields.Boolean(default=True)
    price_sync_enabled = fields.Boolean(default=False)
    
    order_sync_interval = fields.Integer(string='Order Sync (minutes)', default=15)
    stock_sync_interval = fields.Integer(string='Stock Sync (minutes)', default=15)
    
    # Status
    active = fields.Boolean(default=True)
    last_order_sync = fields.Datetime()
    last_stock_sync = fields.Datetime()
    
    sync_status = fields.Selection([
        ('success', 'Success'),
        ('warning', 'Warning'),
        ('error', 'Error'),
        ('none', 'Never Synced'),
    ], default='none')
```

### 4.2 Product Mapping

```python
class MarketplaceProductMap(models.Model):
    _name = 'marketplace.product.map'
    _description = 'Marketplace Product Mapping'
    
    product_id = fields.Many2one('product.product', required=True)
    marketplace_id = fields.Many2one('marketplace.config', required=True)
    
    marketplace_sku = fields.Char(string='Marketplace SKU', required=True)
    marketplace_product_id = fields.Char(string='Marketplace Product ID')
    
    sync_price = fields.Boolean(default=True)
    sync_stock = fields.Boolean(default=True)
    
    price_markup = fields.Float(string='Price Markup %', default=0.0)
    
    _sql_constraints = [
        ('unique_mapping', 'unique(product_id, marketplace_id)', 
         'Product already mapped to this marketplace'),
    ]
```

### 4.3 Sync Log

```python
class MarketplaceSyncLog(models.Model):
    _name = 'marketplace.sync.log'
    _description = 'Marketplace Sync Log'
    _order = 'create_date desc'
    
    marketplace_id = fields.Many2one('marketplace.config', required=True)
    sync_type = fields.Selection([
        ('order_import', 'Order Import'),
        ('stock_update', 'Stock Update'),
        ('price_update', 'Price Update'),
        ('status_update', 'Status Update'),
    ])
    
    status = fields.Selection([
        ('success', 'Success'),
        ('partial', 'Partial'),
        ('failed', 'Failed'),
    ])
    
    records_processed = fields.Integer()
    records_failed = fields.Integer()
    
    error_message = fields.Text()
    details = fields.Text()
```

---

## 5. Connector Implementation

### 5.1 Rokomari Connector

```python
class RokomariConnector(models.Model):
    _name = 'marketplace.rokomari.connector'
    _inherit = 'marketplace.config'
    
    def fetch_orders(self, since=None):
        """Fetch orders from Rokomari API"""
        import requests
        
        headers = {'Authorization': f'Bearer {self.api_key}'}
        
        params = {}
        if since:
            params['from_date'] = since.strftime('%Y-%m-%d %H:%M:%S')
        
        response = requests.get(
            f'{self.api_base_url}/orders',
            headers=headers,
            params=params,
            timeout=30
        )
        response.raise_for_status()
        
        return response.json().get('orders', [])
    
    def process_order(self, order_data):
        """Convert Rokomari order to Odoo sale order"""
        # Find or create customer
        partner = self._get_or_create_partner(order_data)
        
        # Create order lines
        order_lines = []
        for item in order_data['items']:
            product = self._find_product_by_mapping(item['sku'])
            if product:
                order_lines.append((0, 0, {
                    'product_id': product.id,
                    'product_uom_qty': item['quantity'],
                    'price_unit': item['unit_price'],
                }))
        
        # Create sale order
        order = self.env['sale.order'].create({
            'partner_id': partner.id,
            'ecommerce_channel': 'rokomari',
            'external_order_id': str(order_data['order_id']),
            'external_order_url': order_data.get('order_url'),
            'order_line': order_lines,
        })
        
        order.action_confirm()
        return order
    
    def update_stock(self, product_map, quantity):
        """Update stock on Rokomari"""
        import requests
        
        headers = {'Authorization': f'Bearer {self.api_key}'}
        
        response = requests.post(
            f'{self.api_base_url}/products/{product_map.marketplace_product_id}/stock',
            headers=headers,
            json={'quantity': int(quantity)},
            timeout=30
        )
        
        return response.status_code == 200
```

### 5.2 Foodpanda Connector

```python
class FoodpandaConnector(models.Model):
    _name = 'marketplace.foodpanda.connector'
    _inherit = 'marketplace.config'
    
    def process_webhook_order(self, webhook_data):
        """Process order from Foodpanda webhook"""
        # Verify webhook signature
        if not self._verify_webhook(webhook_data):
            raise ValidationError('Invalid webhook signature')
        
        order_data = webhook_data.get('order')
        
        # Check for duplicate
        existing = self.env['sale.order'].search([
            ('external_order_id', '=', str(order_data['id'])),
            ('ecommerce_channel', '=', 'foodpanda'),
        ])
        
        if existing:
            return existing
        
        # Process order
        return self._create_order(order_data)
    
    def update_menu_item(self, product_map):
        """Update menu item on Foodpanda"""
        import requests
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json',
        }
        
        data = {
            'item_id': product_map.marketplace_product_id,
            'available': product_map.product_id.ecommerce_stock_qty > 0,
            'stock': int(product_map.product_id.ecommerce_stock_qty),
        }
        
        response = requests.put(
            f'{self.api_base_url}/menu/items',
            headers=headers,
            json=data,
            timeout=30
        )
        
        return response.status_code == 200
```

---

## 6. Order Import Flow

### 6.1 Import Process

```python
class OrderImportService(models.AbstractModel):
    _name = 'order.import.service'
    
    def import_orders(self, marketplace):
        """Import orders from marketplace"""
        # Get connector
        connector = self._get_connector(marketplace)
        
        # Calculate sync window
        since = marketplace.last_order_sync or (datetime.now() - timedelta(days=1))
        
        try:
            # Fetch orders
            orders_data = connector.fetch_orders(since)
            
            imported = 0
            failed = 0
            
            for order_data in orders_data:
                try:
                    # Check for duplicate
                    if self._is_duplicate(marketplace, order_data):
                        continue
                    
                    # Process order
                    connector.process_order(order_data)
                    imported += 1
                    
                except Exception as e:
                    _logger.error(f'Failed to import order: {e}')
                    failed += 1
            
            # Update sync status
            marketplace.write({
                'last_order_sync': datetime.now(),
                'sync_status': 'success' if failed == 0 else 'warning',
            })
            
            # Log sync
            self._log_sync(marketplace, 'order_import', imported, failed)
            
        except Exception as e:
            marketplace.sync_status = 'error'
            self._log_sync(marketplace, 'order_import', 0, 0, str(e))
            raise
```

---

## 7. Inventory Sync

### 7.1 Stock Synchronization

```python
class StockSyncService(models.AbstractModel):
    _name = 'stock.sync.service'
    
    def sync_to_marketplace(self, marketplace):
        """Sync stock to marketplace"""
        connector = self._get_connector(marketplace)
        
        # Get all mapped products
        mappings = self.env['marketplace.product.map'].search([
            ('marketplace_id', '=', marketplace.id),
            ('sync_stock', '=', True),
        ])
        
        success_count = 0
        failed_count = 0
        
        for mapping in mappings:
            try:
                quantity = mapping.product_id.ecommerce_stock_qty
                
                if connector.update_stock(mapping, quantity):
                    success_count += 1
                else:
                    failed_count += 1
                    
            except Exception as e:
                _logger.error(f'Stock sync failed for {mapping.product_id.name}: {e}')
                failed_count += 1
        
        # Update status
        marketplace.last_stock_sync = datetime.now()
        
        # Log sync
        self._log_sync(marketplace, 'stock_update', success_count, failed_count)
```

---

## 8. Error Handling

### 8.1 Retry Mechanism

```python
class SyncRetryManager(models.AbstractModel):
    _name = 'sync.retry.manager'
    
    MAX_RETRIES = 3
    RETRY_DELAYS = [5, 15, 60]  # minutes
    
    def execute_with_retry(self, operation, *args, **kwargs):
        """Execute operation with retry logic"""
        for attempt in range(self.MAX_RETRIES):
            try:
                return operation(*args, **kwargs)
            except requests.exceptions.RequestException as e:
                if attempt < self.MAX_RETRIES - 1:
                    delay = self.RETRY_DELAYS[attempt]
                    _logger.warning(f'Retry {attempt + 1} after {delay}min: {e}')
                    time.sleep(delay * 60)
                else:
                    raise
```

---

## 9. Configuration

### 9.1 Cron Jobs

```xml
<record id="cron_sync_rokomari" model="ir.cron">
    <field name="name">Sync Rokomari Orders</field>
    <field name="model_id" ref="model_marketplace_config"/>
    <field name="state">code</field>
    <field name="code">
env['marketplace.rokomari.connector'].search([('active', '=', True)]).sync_orders()
    </field>
    <field name="interval_number">15</field>
    <field name="interval_type">minutes</field>
</record>
```

---

## 10. Testing

### 10.1 Connector Tests

```python
class TestMarketplaceConnector(TransactionCase):
    def test_rokomari_order_import(self):
        """Test Rokomari order import"""
        connector = self.env['marketplace.rokomari.connector'].create({
            'name': 'Test Rokomari',
            'api_key': 'test_key',
        })
        
        # Mock API response
        order_data = {
            'order_id': 'ROK123',
            'customer_name': 'Test Customer',
            'customer_phone': '01712345678',
            'items': [{'sku': 'TEST001', 'quantity': 2, 'unit_price': 100}],
        }
        
        order = connector.process_order(order_data)
        self.assertEqual(order.external_order_id, 'ROK123')
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of sd_marketplace_integration Module Specification*
