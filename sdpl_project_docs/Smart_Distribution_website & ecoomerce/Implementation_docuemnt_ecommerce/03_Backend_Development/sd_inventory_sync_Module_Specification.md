# sd_inventory_sync Module Specification

**Document ID:** SD-BE-013  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [Architecture](#2-architecture)
3. [Data Models](#3-data-models)
4. [Sync Engine](#4-sync-engine)
5. [Event-Driven Updates](#5-event-driven-updates)
6. [Multi-Channel Sync](#6-multi-channel-sync)
7. [Safety Stock Management](#7-safety-stock-management)
8. [FEFO/FIFO Support](#8-fefofifo-support)
9. [Error Handling](#9-error-handling)
10. [Testing](#10-testing)

---

## 1. Module Overview

### 1.1 Purpose

The `sd_inventory_sync` module provides real-time inventory synchronization between Odoo and all connected sales channels (D2C website, marketplaces).

### 1.2 Key Features

- Event-driven stock updates
- Multi-channel synchronization
- Reserved stock tracking
- Safety stock management
- FEFO (First Expired First Out) support
- Sync history and audit logs
- Automatic retry mechanism

---

## 2. Architecture

### 2.1 Sync Architecture

```
Stock Change Event
       │
       ▼
┌──────────────┐
│ Sync Manager │
└──────┬───────┘
       │
       ▼
┌─────────────────────────────────────────┐
│          CHANNEL QUEUES                  │
│  ┌────────┐ ┌────────┐ ┌────────┐      │
│  │  D2C   │ │Rokomari│ │Foodpanda│     │
│  │ Queue  │ │ Queue  │ │ Queue  │      │
│  └────┬───┘ └────┬───┘ └────┬───┘      │
└───────┼──────────┼──────────┼──────────┘
        │          │          │
        ▼          ▼          ▼
```

---

## 3. Data Models

### 3.1 Sync Manager

```python
class InventorySyncManager(models.Model):
    _name = 'inventory.sync.manager'
    _description = 'Inventory Sync Manager'
    
    name = fields.Char(default='Inventory Sync Manager')
    
    # Sync Settings
    sync_interval = fields.Integer(string='Sync Interval (minutes)', default=10)
    batch_size = fields.Integer(string='Batch Size', default=100)
    
    # Safety Stock
    global_safety_stock = fields.Float(string='Global Safety Stock %', default=10.0)
    
    # Status
    is_running = fields.Boolean(default=False)
    last_sync = fields.Datetime()


class InventorySyncQueue(models.Model):
    _name = 'inventory.sync.queue'
    _description = 'Inventory Sync Queue'
    _order = 'priority desc, create_date'
    
    product_id = fields.Many2one('product.product', required=True)
    channel = fields.Selection([
        ('d2c', 'D2C Website'),
        ('rokomari', 'Rokomari'),
        ('foodpanda', 'Foodpanda'),
        ('othoba', 'Othoba'),
        ('all', 'All Channels'),
    ], default='all')
    
    status = fields.Selection([
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('done', 'Done'),
        ('failed', 'Failed'),
    ], default='pending', index=True)
    
    priority = fields.Selection([
        ('low', 'Low'),
        ('normal', 'Normal'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ], default='normal')
    
    quantity = fields.Float()
    retry_count = fields.Integer(default=0)
    error_message = fields.Text()
```

### 3.2 Sync Log

```python
class InventorySyncLog(models.Model):
    _name = 'inventory.sync.log'
    _description = 'Inventory Sync Log'
    _order = 'create_date desc'
    
    product_id = fields.Many2one('product.product', required=True)
    channel = fields.Char(required=True)
    
    old_quantity = fields.Float()
    new_quantity = fields.Float()
    
    status = fields.Selection([
        ('success', 'Success'),
        ('failed', 'Failed'),
    ])
    
    error_message = fields.Text()
    response_data = fields.Text()
```

### 3.3 Reserved Stock

```python
class ReservedStock(models.Model):
    _name = 'reserved.stock'
    _description = 'Reserved Stock'
    
    product_id = fields.Many2one('product.product', required=True, index=True)
    
    reservation_type = fields.Selection([
        ('cart', 'Shopping Cart'),
        ('order', 'Confirmed Order'),
        ('pending', 'Pending Order'),
    ], required=True)
    
    reference = fields.Char(string='Reference', required=True)
    quantity = fields.Float(required=True)
    
    expires_at = fields.Datetime()
    
    @api.model
def cleanup_expired(self):
        """Clean up expired reservations"""
        expired = self.search([
            ('expires_at', '<', fields.Datetime.now()),
        ])
        expired.unlink()
```

---

## 4. Sync Engine

### 4.1 Sync Orchestrator

```python
class SyncOrchestrator:
    """Orchestrates inventory synchronization"""
    
    def sync_product(self, product, channels=None):
        """Sync single product to channels"""
        # Calculate available quantity
        available_qty = self._calculate_available_qty(product)
        
        # Determine channels
        if not channels:
            channels = self._get_active_channels()
        
        # Queue sync for each channel
        for channel in channels:
            self._queue_sync(product, channel, available_qty)
    
    def _calculate_available_qty(self, product):
        """Calculate available quantity for e-commerce"""
        # Base stock
        qty = product.qty_available
        
        # Subtract safety stock
        safety = product.safety_stock
        qty = max(0, qty - safety)
        
        # Subtract reserved stock
        reserved = sum(product.reserved_stock_ids.mapped('quantity'))
        qty = max(0, qty - reserved)
        
        return qty
    
    def _queue_sync(self, product, channel, quantity):
        """Add sync to queue"""
        self.env['inventory.sync.queue'].create({
            'product_id': product.id,
            'channel': channel,
            'quantity': quantity,
            'priority': 'normal',
        })
```

### 4.2 Batch Sync Processor

```python
@api.model
def process_sync_queue(self):
    """Process pending sync queue items"""
    # Get pending items
    items = self.env['inventory.sync.queue'].search([
        ('status', '=', 'pending'),
    ], limit=100, order='priority desc, create_date')
    
    for item in items:
        try:
            item.status = 'processing'
            
            # Execute sync based on channel
            if item.channel == 'd2c':
                self._sync_to_website(item)
            elif item.channel == 'rokomari':
                self._sync_to_rokomari(item)
            elif item.channel == 'foodpanda':
                self._sync_to_foodpanda(item)
            elif item.channel == 'all':
                self._sync_to_all(item)
            
            item.status = 'done'
            
        except Exception as e:
            item.retry_count += 1
            item.error_message = str(e)
            
            if item.retry_count >= 3:
                item.status = 'failed'
            else:
                item.status = 'pending'
```

---

## 5. Event-Driven Updates

### 5.1 Stock Move Events

```python
class StockMove(models.Model):
    _inherit = 'stock.move'
    
    def _action_done(self, cancel_backorder=False):
        """Override to trigger sync after stock move"""
        result = super()._action_done(cancel_backorder)
        
        # Trigger sync for affected products
        for move in self:
            if move.product_id.type == 'product':
                move.product_id._trigger_inventory_sync()
        
        return result


class ProductProduct(models.Model):
    _inherit = 'product.product'
    
    def _trigger_inventory_sync(self):
        """Trigger inventory sync for this product"""
        # Add to sync queue
        self.env['inventory.sync.queue'].sudo().create({
            'product_id': self.id,
            'channel': 'all',
            'priority': 'high',
        })
```

---

## 6. Multi-Channel Sync

### 6.1 Channel-Specific Sync

```python
def _sync_to_rokomari(self, queue_item):
    """Sync inventory to Rokomari"""
    product = queue_item.product_id
    
    # Find mapping
    mapping = self.env['marketplace.product.map'].search([
        ('product_id', '=', product.id),
        ('marketplace_id.platform', '=', 'rokomari'),
    ], limit=1)
    
    if not mapping:
        return
    
    # Get connector
    connector = mapping.marketplace_id.get_connector()
    
    # Update stock
    connector.update_stock(mapping, queue_item.quantity)
    
    # Log success
    self._log_sync(product, 'rokomari', queue_item.quantity)


def _sync_to_foodpanda(self, queue_item):
    """Sync inventory to Foodpanda"""
    product = queue_item.product_id
    
    mapping = self.env['marketplace.product.map'].search([
        ('product_id', '=', product.id),
        ('marketplace_id.platform', '=', 'foodpanda'),
    ], limit=1)
    
    if not mapping:
        return
    
    connector = mapping.marketplace_id.get_connector()
    connector.update_menu_item(mapping)
```

---

## 7. Safety Stock Management

### 7.1 Dynamic Safety Stock

```python
def calculate_safety_stock(self, product):
    """Calculate dynamic safety stock"""
    # Base safety stock percentage
    base_pct = self.env['inventory.sync.manager'].sudo().global_safety_stock
    
    # Adjust based on product velocity
    daily_sales = self._get_avg_daily_sales(product, days=30)
    
    if daily_sales > 10:
        # High velocity - higher safety stock
        safety_days = 3
    elif daily_sales > 5:
        safety_days = 2
    else:
        safety_days = 1
    
    return daily_sales * safety_days
```

---

## 8. FEFO/FIFO Support

### 8.1 Expiry Tracking

```python
class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'
    
    def get_available_qty(self, location):
        """Get available quantity considering expiry"""
        now = fields.Datetime.now()
        
        quants = self.env['stock.quant'].search([
            ('lot_id', '=', self.id),
            ('location_id', '=', location.id),
        ])
        
        # Check expiry
        if self.expiration_date and self.expiration_date < now:
            return 0  # Expired
        
        return sum(quants.mapped('quantity'))
```

---

## 9. Error Handling

### 9.1 Retry with Exponential Backoff

```python
def _schedule_retry(self, queue_item):
    """Schedule retry with exponential backoff"""
    delay = 2 ** queue_item.retry_count  # 1, 2, 4 minutes
    
    queue_item.write({
        'status': 'pending',
        'retry_after': fields.Datetime.now() + timedelta(minutes=delay),
    })
```

---

## 10. Testing

### 10.1 Sync Tests

```python
class TestInventorySync(TransactionCase):
    def test_stock_update_triggers_sync(self):
        """Test that stock update triggers sync"""
        product = self.env['product.product'].create({
            'name': 'Test Product',
            'type': 'product',
        })
        
        # Add stock
        self.env['stock.quant'].create({
            'product_id': product.id,
            'location_id': self.env.ref('stock.stock_location_stock').id,
            'quantity': 100,
        })
        
        # Check sync queue
        queue_items = self.env['inventory.sync.queue'].search([
            ('product_id', '=', product.id),
        ])
        
        self.assertTrue(queue_items)
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of sd_inventory_sync Module Specification*
