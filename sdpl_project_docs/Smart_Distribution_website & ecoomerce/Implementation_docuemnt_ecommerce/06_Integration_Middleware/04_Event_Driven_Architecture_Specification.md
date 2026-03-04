# Event-Driven Architecture Specification

**Document ID:** INT-004  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document specifies the Event-Driven Architecture (EDA) for the Smart Distribution E-Commerce platform. EDA enables loose coupling, scalability, and real-time responsiveness across the distributed system components.

---

## 2. Event-Driven Architecture Overview

### 2.1 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    EVENT-DRIVEN ARCHITECTURE OVERVIEW                        │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                           EVENT BUS (Redis Pub/Sub)                          │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                     │    │
│  │   Topics:                                                           │    │
│  │   • orders:created, orders:updated, orders:cancelled               │    │
│  │   • inventory:updated, inventory:low_stock, inventory:out_of_stock │    │
│  │   • payments:success, payments:failed, payments:refunded           │    │
│  │   • shipments:created, shipments:shipped, shipments:delivered      │    │
│  │   • products:created, products:updated, products:deleted           │    │
│  │   • notifications:email, notifications:sms, notifications:push     │    │
│  │                                                                     │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
          │            │            │            │            │
          ▼            ▼            ▼            ▼            ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   Order     │ │  Inventory  │ │   Payment   │ │   Shipping  │ │ Notification│
│   Service   │ │   Service   │ │   Service   │ │   Service   │ │   Service   │
├─────────────┤ ├─────────────┤ ├─────────────┤ ├─────────────┤ ├─────────────┤
│Publish:     │ │Publish:     │ │Publish:     │ │Publish:     │ │Consume:     │
│• Created    │ │• Updated    │ │• Success    │ │• Created    │ │• All events │
│• Updated    │ │• Reserved   │ │• Failed     │ │• Shipped    │ │             │
│• Cancelled  │ │• Released   │ │• Refunded   │ │• Delivered  │ │Publish:     │
│             │ │             │ │             │ │             │ │• Email sent │
│Consume:     │ │Consume:     │ │Consume:     │ │Consume:     │ │• SMS sent   │
│• Payment OK │ │• Order Paid │ │• Order Conf │ │• Order Paid │ │• Push sent  │
│• Inventory  │ │• Stock Move │ │• Ship Conf  │ │• Label Gen  │ │             │
│  Reserved   │ │             │ │             │ │             │ │             │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
```

### 2.2 Event Flow Examples

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    ORDER CREATION EVENT FLOW                                 │
└─────────────────────────────────────────────────────────────────────────────┘

Step 1: Customer places order
┌─────────────┐      orders:created       ┌─────────────┐
│  Customer   │──────────────────────────>│ Order Service│
│   (Next.js) │  {order_id, items, total} │              │
└─────────────┘                           └──────┬──────┘
                                                  │
                                                  ▼
Step 2: Inventory reservation                          ┌─────────────┐
┌─────────────┐      inventory:reserve      │ Inventory   │
│ Order Svc   │──────────────────────────>│   Service   │
│             │  {order_id, items}          │             │
└─────────────┘                           └──────┬──────┘
                                                  │
                                           inventory:reserved
                                                  │
                                                  ▼
Step 3: Payment processing                     ┌─────────────┐
┌─────────────┐      payment:process      │   Payment   │
│ Order Svc   │──────────────────────────>│   Service   │
│             │  {order_id, amount}       │             │
└─────────────┘                           └──────┬──────┘
                                                  │
           ┌──────────────────────────────────────┼────────────────┐
           │                                      │                │
           ▼                                      ▼                ▼
    payments:success                      payments:failed     payments:pending
           │                                      │                │
           ▼                                      ▼                ▼
Step 4: Based on payment result
    ┌─────────────┐                        ┌─────────────┐    ┌─────────────┐
    │   Create    │                        │   Release   │    │   Hold      │
    │  Shipment   │                        │  Inventory  │    │   Order     │
    │             │                        │             │    │             │
    └─────────────┘                        └─────────────┘    └─────────────┘
```

---

## 3. Event Schema Definition

### 3.1 Event Structure

```json
{
  "event": {
    "metadata": {
      "event_id": "evt_1234567890abcdef",
      "event_type": "orders:created",
      "event_version": "1.0",
      "timestamp": "2026-02-08T12:00:00Z",
      "source": "order-service",
      "correlation_id": "corr_9876543210fedcba",
      "causation_id": "evt_previous_event_id"
    },
    "payload": {
      "order_id": "SO2026001234",
      "customer_id": "CUST12345",
      "channel": "d2c_website",
      "items": [
        {
          "product_id": "PROD001",
          "sku": "NANNY-DIAPER-L-50",
          "quantity": 2,
          "unit_price": 450.00,
          "total_price": 900.00
        }
      ],
      "total_amount": 900.00,
      "currency": "BDT",
      "shipping_address": {
        "name": "John Doe",
        "phone": "01712345678",
        "address": "123 Gulshan Avenue",
        "city": "Dhaka",
        "postal_code": "1212"
      }
    }
  }
}
```

### 3.2 Event Types Catalog

| Domain | Event Type | Description | Priority |
|--------|------------|-------------|----------|
| **Orders** | orders:created | New order created | High |
| **Orders** | orders:confirmed | Order confirmed | High |
| **Orders** | orders:processing | Order in processing | Medium |
| **Orders** | orders:shipped | Order shipped | High |
| **Orders** | orders:delivered | Order delivered | Medium |
| **Orders** | orders:cancelled | Order cancelled | High |
| **Orders** | orders:refunded | Order refunded | High |
| **Inventory** | inventory:updated | Stock level changed | Critical |
| **Inventory** | inventory:reserved | Stock reserved | High |
| **Inventory** | inventory:released | Stock released | High |
| **Inventory** | inventory:low_stock | Stock below threshold | High |
| **Inventory** | inventory:out_of_stock | Stock depleted | Critical |
| **Payments** | payments:initiated | Payment started | Medium |
| **Payments** | payments:success | Payment successful | Critical |
| **Payments** | payments:failed | Payment failed | High |
| **Payments** | payments:refunded | Payment refunded | High |
| **Products** | products:created | New product added | Low |
| **Products** | products:updated | Product modified | Medium |
| **Products** | products:deleted | Product removed | Medium |
| **Shipments** | shipments:created | Shipment created | Medium |
| **Shipments** | shipments:shipped | Package shipped | High |
| **Shipments** | shipments:in_transit | Package in transit | Medium |
| **Shipments** | shipments:delivered | Package delivered | High |
| **Customers** | customers:registered | New customer | Low |
| **Customers** | customers:updated | Profile updated | Low |
| **Notifications** | notifications:pending | Notification queued | Medium |
| **Notifications** | notifications:sent | Notification sent | Low |
| **Notifications** | notifications:failed | Notification failed | Medium |

---

## 4. Event Implementation

### 4.1 Event Publisher

```python
# events/publisher.py

import json
import redis
import uuid
from datetime import datetime
from typing import Dict, Any, Optional
from odoo import models, api

class EventPublisher(models.Model):
    _name = 'event.publisher'
    _description = 'Event Publisher Service'
    
    def publish_event(self, event_type: str, payload: Dict[str, Any],
                      priority: str = 'normal',
                      correlation_id: Optional[str] = None) -> str:
        """
        Publish an event to the event bus.
        
        Args:
            event_type: Type of event (e.g., 'orders:created')
            payload: Event data payload
            priority: Event priority (low, normal, high, critical)
            correlation_id: Optional correlation ID for tracing
            
        Returns:
            event_id: Unique event identifier
        """
        # Generate event metadata
        event_id = f"evt_{uuid.uuid4().hex[:16]}"
        timestamp = datetime.utcnow().isoformat() + 'Z'
        
        event = {
            "metadata": {
                "event_id": event_id,
                "event_type": event_type,
                "event_version": "1.0",
                "timestamp": timestamp,
                "source": self._get_service_name(),
                "correlation_id": correlation_id or event_id,
                "priority": priority
            },
            "payload": payload
        }
        
        # Serialize event
        event_json = json.dumps(event, default=str)
        
        # Publish to Redis
        redis_client = self._get_redis_client()
        
        # Extract topic from event type (e.g., 'orders:created' -> 'orders')
        topic = event_type.split(':')[0]
        
        # Publish to topic channel
        redis_client.publish(f"events:{topic}", event_json)
        
        # Also push to priority queue for persistent processing
        queue_name = f"queue:events:{priority}"
        redis_client.lpush(queue_name, event_json)
        
        # Log event
        self._log_event(event)
        
        return event_id
    
    def _get_service_name(self) -> str:
        """Get the current service name."""
        # This would be configured per service instance
        return self.env.context.get('service_name', 'unknown-service')
    
    def _get_redis_client(self):
        """Get Redis client connection."""
        return redis.Redis(
            host=self.env['ir.config_parameter'].sudo().get_param('redis.host', 'localhost'),
            port=int(self.env['ir.config_parameter'].sudo().get_param('redis.port', 6379)),
            decode_responses=True
        )
    
    def _log_event(self, event: Dict):
        """Log event to database for auditing."""
        self.env['event.log'].sudo().create({
            'event_id': event['metadata']['event_id'],
            'event_type': event['metadata']['event_type'],
            'source': event['metadata']['source'],
            'correlation_id': event['metadata']['correlation_id'],
            'timestamp': datetime.utcnow(),
            'payload_size': len(json.dumps(event['payload']))
        })

# Convenience methods for common events
class OrderEventPublisher(EventPublisher):
    """Publisher for order-related events."""
    
    def publish_order_created(self, order):
        """Publish order created event."""
        return self.publish_event(
            event_type='orders:created',
            payload={
                'order_id': order.name,
                'odoo_order_id': order.id,
                'customer_id': order.partner_id.id,
                'customer_email': order.partner_id.email,
                'channel': order.ecommerce_channel or 'd2c',
                'items': [{
                    'product_id': line.product_id.id,
                    'sku': line.product_id.default_code,
                    'name': line.name,
                    'quantity': line.product_uom_qty,
                    'unit_price': line.price_unit,
                    'total_price': line.price_subtotal
                } for line in order.order_line],
                'total_amount': order.amount_total,
                'currency': order.currency_id.name,
                'created_at': order.date_order.isoformat() if order.date_order else None
            },
            priority='high'
        )
    
    def publish_order_confirmed(self, order):
        """Publish order confirmed event."""
        return self.publish_event(
            event_type='orders:confirmed',
            payload={
                'order_id': order.name,
                'odoo_order_id': order.id,
                'confirmed_at': datetime.utcnow().isoformat()
            },
            priority='high',
            correlation_id=order.event_correlation_id
        )
    
    def publish_order_cancelled(self, order, reason=None):
        """Publish order cancelled event."""
        return self.publish_event(
            event_type='orders:cancelled',
            payload={
                'order_id': order.name,
                'odoo_order_id': order.id,
                'reason': reason or 'Customer request',
                'cancelled_at': datetime.utcnow().isoformat()
            },
            priority='high'
        )

class InventoryEventPublisher(EventPublisher):
    """Publisher for inventory-related events."""
    
    def publish_stock_updated(self, product, location, quantity):
        """Publish stock updated event."""
        return self.publish_event(
            event_type='inventory:updated',
            payload={
                'product_id': product.id,
                'sku': product.default_code,
                'name': product.name,
                'location_id': location.id,
                'location_name': location.name,
                'quantity': quantity,
                'updated_at': datetime.utcnow().isoformat()
            },
            priority='critical'
        )
    
    def publish_low_stock(self, product, current_qty, threshold):
        """Publish low stock alert."""
        return self.publish_event(
            event_type='inventory:low_stock',
            payload={
                'product_id': product.id,
                'sku': product.default_code,
                'name': product.name,
                'current_quantity': current_qty,
                'threshold': threshold,
                'shortage': threshold - current_qty
            },
            priority='high'
        )
```

### 4.2 Event Consumer

```python
# events/consumer.py

import json
import redis
import threading
from typing import Callable, Dict, Any
from odoo import models, api

class EventConsumer(models.Model):
    _name = 'event.consumer'
    _description = 'Event Consumer Service'
    
    def __init__(self):
        self.handlers: Dict[str, Callable] = {}
        self.running = False
        self.consumer_thread = None
    
    def register_handler(self, event_type: str, handler: Callable):
        """Register an event handler."""
        if event_type not in self.handlers:
            self.handlers[event_type] = []
        self.handlers[event_type].append(handler)
    
    def start_consuming(self, topics: list):
        """Start consuming events from specified topics."""
        self.running = True
        
        redis_client = self._get_redis_client()
        pubsub = redis_client.pubsub()
        
        # Subscribe to topics
        channels = [f"events:{topic}" for topic in topics]
        pubsub.subscribe(*channels)
        
        # Start listening in separate thread
        self.consumer_thread = threading.Thread(
            target=self._consume_loop,
            args=(pubsub,)
        )
        self.consumer_thread.daemon = True
        self.consumer_thread.start()
    
    def _consume_loop(self, pubsub):
        """Main consumption loop."""
        for message in pubsub.listen():
            if not self.running:
                break
            
            if message['type'] == 'message':
                try:
                    event = json.loads(message['data'])
                    self._process_event(event)
                except json.JSONDecodeError as e:
                    self._log_error(f"Invalid JSON in event: {e}")
                except Exception as e:
                    self._log_error(f"Error processing event: {e}")
    
    def _process_event(self, event: Dict[str, Any]):
        """Process received event."""
        event_type = event.get('metadata', {}).get('event_type')
        
        if event_type in self.handlers:
            for handler in self.handlers[event_type]:
                try:
                    handler(event)
                except Exception as e:
                    self._log_error(f"Handler error for {event_type}: {e}")
        else:
            # No handler registered
            self._log_warning(f"No handler for event type: {event_type}")
    
    def stop_consuming(self):
        """Stop the consumer."""
        self.running = False
        if self.consumer_thread:
            self.consumer_thread.join(timeout=5)

# Celery-based Event Worker
from celery import Celery

app = Celery('event_workers')

class EventWorker(models.Model):
    """Celery-based event processing workers."""
    
    @app.task(bind=True, max_retries=3)
    def process_inventory_event(self, event_data):
        """Process inventory update events."""
        env = api.Environment(self._cr, self._uid, self._context)
        
        payload = event_data['payload']
        event_type = event_data['metadata']['event_type']
        
        if event_type == 'inventory:updated':
            # Sync to marketplaces
            env['inventory.sync.service'].sync_to_all_marketplaces(
                product_id=payload['product_id'],
                sku=payload['sku'],
                quantity=payload['quantity']
            )
            
        elif event_type == 'inventory:low_stock':
            # Send alerts
            env['notification.service'].send_low_stock_alert(
                product_id=payload['product_id'],
                current_qty=payload['current_quantity']
            )
    
    @app.task(bind=True, max_retries=3)
    def process_order_event(self, event_data):
        """Process order events."""
        env = api.Environment(self._cr, self._uid, self._context)
        
        payload = event_data['payload']
        event_type = event_data['metadata']['event_type']
        
        if event_type == 'orders:created':
            # Reserve inventory
            env['inventory.service'].reserve_stock(
                order_id=payload['odoo_order_id'],
                items=payload['items']
            )
            
            # Send confirmation email
            env['notification.service'].send_order_confirmation(
                order_id=payload['order_id'],
                email=payload.get('customer_email')
            )
            
        elif event_type == 'orders:confirmed':
            # Create shipment
            env['shipping.service'].create_shipment(
                order_id=payload['odoo_order_id']
            )
            
        elif event_type == 'orders:cancelled':
            # Release reserved inventory
            env['inventory.service'].release_stock(
                order_id=payload['odoo_order_id']
            )
    
    @app.task(bind=True, max_retries=5)
    def process_payment_event(self, event_data):
        """Process payment events."""
        env = api.Environment(self._cr, self._uid, self._context)
        
        payload = event_data['payload']
        event_type = event_data['metadata']['event_type']
        
        if event_type == 'payments:success':
            # Confirm order
            order = env['sale.order'].search([
                ('name', '=', payload['order_id'])
            ], limit=1)
            
            if order:
                order.action_confirm()
                
                # Publish order confirmed event
                env['event.publisher'].publish_order_confirmed(order)
                
        elif event_type == 'payments:failed':
            # Cancel order or retry
            order = env['sale.order'].search([
                ('name', '=', payload['order_id'])
            ], limit=1)
            
            if order and order.state == 'draft':
                order.action_cancel()
```

---

## 5. Event Sourcing

### 5.1 Event Store

```python
# events/event_store.py

from odoo import models, fields, api
from datetime import datetime
import json

class EventStore(models.Model):
    _name = 'event.store'
    _description = 'Event Store for Event Sourcing'
    _order = 'sequence ASC'
    
    # Event identification
    event_id = fields.Char(string='Event ID', required=True, index=True)
    event_type = fields.Char(string='Event Type', required=True, index=True)
    aggregate_type = fields.Char(string='Aggregate Type', index=True)
    aggregate_id = fields.Char(string='Aggregate ID', index=True)
    
    # Versioning
    sequence = fields.Integer(string='Sequence Number', required=True)
    version = fields.Integer(string='Schema Version', default=1)
    
    # Event data
    payload = fields.Text(string='Payload (JSON)', required=True)
    metadata = fields.Text(string='Metadata (JSON)')
    
    # Timestamps
    occurred_at = fields.Datetime(string='Occurred At', required=True)
    recorded_at = fields.Datetime(string='Recorded At', 
                                   default=fields.Datetime.now)
    
    # Status
    processed = fields.Boolean(string='Processed', default=False)
    processed_at = fields.Datetime(string='Processed At')
    
    _sql_constraints = [
        ('unique_event_id', 'unique(event_id)', 'Event ID must be unique'),
        ('unique_sequence', 'unique(aggregate_type, aggregate_id, sequence)',
         'Sequence number must be unique per aggregate')
    ]
    
    @api.model
    def append_event(self, aggregate_type, aggregate_id, event_type, 
                     payload, metadata=None):
        """Append event to the store."""
        # Get next sequence number
        last_event = self.search([
            ('aggregate_type', '=', aggregate_type),
            ('aggregate_id', '=', aggregate_id)
        ], order='sequence DESC', limit=1)
        
        sequence = (last_event.sequence + 1) if last_event else 1
        
        event_id = f"{aggregate_type}:{aggregate_id}:{sequence}"
        
        return self.create({
            'event_id': event_id,
            'event_type': event_type,
            'aggregate_type': aggregate_type,
            'aggregate_id': aggregate_id,
            'sequence': sequence,
            'payload': json.dumps(payload, default=str),
            'metadata': json.dumps(metadata or {}, default=str),
            'occurred_at': datetime.utcnow()
        })
    
    def get_events_for_aggregate(self, aggregate_type, aggregate_id, 
                                  since_sequence=0):
        """Get all events for an aggregate."""
        events = self.search([
            ('aggregate_type', '=', aggregate_type),
            ('aggregate_id', '=', aggregate_id),
            ('sequence', '>', since_sequence)
        ], order='sequence ASC')
        
        return [json.loads(e.payload) for e in events]
    
    def replay_events(self, aggregate_type, aggregate_id):
        """Replay events to reconstruct aggregate state."""
        events = self.get_events_for_aggregate(aggregate_type, aggregate_id)
        
        state = {}
        for event in events:
            state = self._apply_event(state, event)
        
        return state
    
    def _apply_event(self, state, event):
        """Apply event to state."""
        event_type = event.get('event_type')
        
        handlers = {
            'order:created': self._apply_order_created,
            'order:item_added': self._apply_item_added,
            'order:confirmed': self._apply_order_confirmed,
            'order:cancelled': self._apply_order_cancelled,
        }
        
        handler = handlers.get(event_type)
        if handler:
            return handler(state, event.get('payload', {}))
        
        return state
```

---

## 6. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
