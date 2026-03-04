# Integration Patterns Document

**Document ID:** INT-001  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document defines the integration patterns used for connecting the Smart Distribution E-Commerce platform with external systems including marketplaces (Rokomari, Foodpanda, Othoba, Chaldal), payment gateways (bKash, Nagad, SSLCommerz), and logistics providers (Pathao, Redx). These patterns ensure reliable, scalable, and maintainable integrations.

---

## 2. Integration Architecture Overview

### 2.1 High-Level Integration Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    SMART DISTRIBUTION INTEGRATION ARCHITECTURE               │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                         SMART DISTRIBUTION ERP                               │
│                    (Odoo 19 CE + Next.js Frontend)                           │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐             │
│  │   E-Commerce    │  │   Inventory     │  │    Orders       │             │
│  │    Module       │  │    Module       │  │   Management    │             │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘             │
└───────────┼───────────────────┼───────────────────┼────────────────────────┘
            │                   │                   │
            ▼                   ▼                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                     INTEGRATION LAYER (Middleware)                           │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │              Message Queue: Redis + Celery 5.x                       │    │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌─────────────┐ │    │
│  │  │   Webhook    │ │   API        │ │   Event      │ │   Retry     │ │    │
│  │  │   Handler    │ │   Gateway    │ │   Processor  │ │   Manager   │ │    │
│  │  └──────────────┘ └──────────────┘ └──────────────┘ └─────────────┘ │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
            │                   │                   │
            ▼                   ▼                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         EXTERNAL SYSTEMS                                     │
├─────────────────────┬─────────────────────┬─────────────────────────────────┤
│   MARKETPLACES      │   PAYMENT GATEWAYS  │      LOGISTICS PROVIDERS        │
│  ┌───────────────┐  │  ┌───────────────┐  │  ┌───────────────┐             │
│  │  Rokomari     │  │  │    bKash      │  │  │    Pathao     │             │
│  │     API       │  │  │    API        │  │  │    API        │             │
│  └───────────────┘  │  └───────────────┘  │  └───────────────┘             │
│  ┌───────────────┐  │  ┌───────────────┐  │  ┌───────────────┐             │
│  │  Foodpanda    │  │  │    Nagad      │  │  │     Redx      │             │
│  │   Webhooks    │  │  │    API        │  │  │    API        │             │
│  └───────────────┘  │  └───────────────┘  │  └───────────────┘             │
│  ┌───────────────┐  │  ┌───────────────┐  │                                 │
│  │    Othoba     │  │  │  SSLCommerz   │  │                                 │
│  │     API       │  │  │    API        │  │                                 │
│  └───────────────┘  │  └───────────────┘  │                                 │
│  ┌───────────────┐  │                     │                                 │
│  │    Chaldal    │  │                     │                                 │
│  │     API       │  │                     │                                 │
│  └───────────────┘  │                     │                                 │
└─────────────────────┴─────────────────────┴─────────────────────────────────┘
```

### 2.2 Integration Patterns Matrix

| Pattern | Use Case | Systems | Implementation |
|---------|----------|---------|----------------|
| **Webhook** | Real-time notifications | Foodpanda | HTTPS POST with signature verification |
| **API Polling** | Periodic data sync | Rokomari, Othoba, Chaldal | Celery scheduled tasks (5-15 min) |
| **Event-Driven** | Async processing | Inventory updates | Redis Pub/Sub + Celery workers |
| **Request-Response** | Synchronous operations | Payments, Tracking | REST API with timeout handling |
| **CQRS** | Read/Write separation | Product catalog | Separate read models with caching |
| **Saga Pattern** | Distributed transactions | Order fulfillment | Compensating transactions |

---

## 3. Pattern 1: Webhook Integration Pattern

### 3.1 Pattern Description

Webhooks enable real-time, event-driven communication where external systems push data to our platform immediately when events occur.

### 3.2 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     WEBHOOK PATTERN FLOW                         │
└─────────────────────────────────────────────────────────────────┘

External System                           Smart Distribution
(Foodpanda)                                    Platform
     │                                             │
     │  1. Order Created Event                     │
     │────────────────────────────────────────────>│
     │     POST /webhooks/foodpanda/order          │
     │     Headers: X-Signature, X-Timestamp       │
     │                                             │
     │  2. Signature Verification                  │
     │     [Webhook Middleware]                    │
     │                                             │
     │  3. Queue for Processing                    │
     │     Redis LPUSH webhook:queue               │
     │                                             │
     │  4. Async Processing                        │
     │     Celery Worker                           │
     │     ├─ Parse payload                        │
     │     ├─ Validate data                        │
     │     ├─ Create order in Odoo                 │
     │     └─ Send confirmation                    │
     │                                             │
     │  5. Acknowledge Receipt                     │
     │<────────────────────────────────────────────│
     │     HTTP 200 OK                             │
     │     { "status": "accepted", "id": "..." }   │
```

### 3.3 Implementation Example

```python
# controllers/webhook_controller.py

from odoo import http, _
from odoo.http import request
import hmac
import hashlib
import json
import time
from datetime import datetime, timedelta

class WebhookController(http.Controller):
    
    @http.route('/webhooks/foodpanda/order', type='json', auth='public', 
                methods=['POST'], csrf=False)
    def foodpanda_order_webhook(self, **kwargs):
        """Handle Foodpanda order webhook."""
        
        # 1. Verify signature
        signature = request.httprequest.headers.get('X-Foodpanda-Signature')
        timestamp = request.httprequest.headers.get('X-Foodpanda-Timestamp')
        
        if not self._verify_foodpanda_signature(
            request.httprequest.data, signature, timestamp
        ):
            return {'status': 'error', 'message': 'Invalid signature'}, 401
        
        # 2. Check timestamp (prevent replay attacks)
        if not self._is_timestamp_valid(timestamp):
            return {'status': 'error', 'message': 'Timestamp expired'}, 400
        
        # 3. Parse payload
        payload = request.jsonrequest
        
        # 4. Queue for async processing
        request.env['webhook.queue'].sudo().create({
            'source': 'foodpanda',
            'event_type': payload.get('event_type'),
            'payload': json.dumps(payload),
            'status': 'pending',
            'received_at': datetime.now()
        })
        
        # 5. Trigger async processing
        request.env['webhook.processor'].sudo().process_webhook.delay(
            payload['order_id']
        )
        
        return {'status': 'accepted', 'order_id': payload['order_id']}
    
    def _verify_foodpanda_signature(self, payload, signature, timestamp):
        """Verify webhook signature using HMAC-SHA256."""
        secret = request.env['ir.config_parameter'].sudo().get_param(
            'foodpanda.webhook_secret'
        )
        
        expected_signature = hmac.new(
            secret.encode('utf-8'),
            f'{timestamp}.{payload.decode("utf-8")}'.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        return hmac.compare_digest(signature, expected_signature)
    
    def _is_timestamp_valid(self, timestamp, tolerance=300):
        """Check if timestamp is within tolerance (seconds)."""
        try:
            event_time = datetime.fromtimestamp(int(timestamp))
            return datetime.now() - event_time < timedelta(seconds=tolerance)
        except (ValueError, TypeError):
            return False
```

### 3.4 Webhook Security Checklist

- [x] HMAC-SHA256 signature verification
- [x] Timestamp validation (prevent replay attacks)
- [x] IP allowlisting where possible
- [x] HTTPS only (TLS 1.2+)
- [x] Payload size limits
- [x] Rate limiting per source
- [x] Idempotency key handling

---

## 4. Pattern 2: API Polling Pattern

### 4.1 Pattern Description

Scheduled polling fetches data from external systems at regular intervals for systems that don't support webhooks.

### 4.2 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    API POLLING PATTERN                          │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────┐         ┌───────────────────────────────┐
│  Celery Beat     │         │      Celery Worker            │
│  Scheduler       │         │                               │
│  ─────────────── │         │  ┌─────────────────────────┐  │
│  Every 5 minutes─┼────────>│  │   Rokomari Sync Task    │  │
│  Every 15 minutes┼────────>│  │  ─────────────────────  │  │
└──────────────────┘         │  │ 1. Get last sync time   │  │
                             │  │ 2. Call Rokomari API    │  │
                             │  │ 3. Fetch new orders     │  │
                             │  │ 4. Process each order   │  │
                             │  │ 5. Update sync timestamp│  │
                             │  └─────────────────────────┘  │
                             │               │               │
                             │               ▼               │
                             │  ┌─────────────────────────┐  │
                             │  │   Redis Cache Layer     │  │
                             │  │  - Rate limit tracking  │  │
                             │  │  - Last sync timestamps │  │
                             │  │  - API response cache   │  │
                             │  └─────────────────────────┘  │
                             └───────────────────────────────┘
```

### 4.3 Implementation Example

```python
# tasks/marketplace_sync.py

from celery import Celery
from datetime import datetime, timedelta
import requests
from odoo import models, api

app = Celery('smart_distribution')

class MarketplaceSync(models.Model):
    _name = 'marketplace.sync'
    _description = 'Marketplace Synchronization'
    
    @app.task(bind=True, max_retries=3, default_retry_delay=60)
    def sync_rokomari_orders(self):
        """Sync orders from Rokomari API."""
        self = self.env['marketplace.sync']
        
        # Get sync configuration
        config = self.env['marketplace.config'].get_config('rokomari')
        last_sync = config.get_last_sync_time()
        
        try:
            # API request with pagination
            page = 1
            total_processed = 0
            
            while True:
                response = self._call_rokomari_api(
                    endpoint='/orders',
                    params={
                        'from_date': last_sync.isoformat(),
                        'page': page,
                        'per_page': 100
                    }
                )
                
                orders = response.get('orders', [])
                if not orders:
                    break
                
                # Process orders
                for order_data in orders:
                    self._process_rokomari_order(order_data)
                    total_processed += 1
                
                # Check if more pages
                if page >= response.get('total_pages', 1):
                    break
                page += 1
            
            # Update last sync time
            config.update_last_sync_time(datetime.now())
            
            return {
                'status': 'success',
                'orders_processed': total_processed,
                'timestamp': datetime.now().isoformat()
            }
            
        except requests.exceptions.RequestException as exc:
            # Retry on network errors
            raise self.retry(exc=exc)
    
    def _call_rokomari_api(self, endpoint, params=None, method='GET'):
        """Make authenticated API call to Rokomari."""
        config = self.env['marketplace.config'].get_config('rokomari')
        
        # Rate limiting check
        if not config.check_rate_limit():
            raise Exception("Rate limit exceeded for Rokomari API")
        
        url = f"{config.base_url}{endpoint}"
        headers = {
            'Authorization': f"Bearer {config.access_token}",
            'Content-Type': 'application/json',
            'X-API-Version': 'v2'
        }
        
        response = requests.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            timeout=30
        )
        
        # Update rate limit tracking
        config.update_rate_limit(
            remaining=response.headers.get('X-RateLimit-Remaining'),
            reset_time=response.headers.get('X-RateLimit-Reset')
        )
        
        response.raise_for_status()
        return response.json()

# Celery Beat Schedule
celerybeat_schedule = {
    'sync-rokomari-orders': {
        'task': 'smart_distribution.sync_rokomari_orders',
        'schedule': 300.0,  # 5 minutes
    },
    'sync-othoba-orders': {
        'task': 'smart_distribution.sync_othoba_orders',
        'schedule': 600.0,  # 10 minutes
    },
    'sync-chaldal-orders': {
        'task': 'smart_distribution.sync_chaldal_orders',
        'schedule': 900.0,  # 15 minutes
    },
}
```

### 4.4 Polling Configuration Matrix

| System | Frequency | Endpoint | Timeout | Retry Strategy |
|--------|-----------|----------|---------|----------------|
| Rokomari | 5 min | /orders | 30s | 3 retries, 60s delay |
| Othoba | 10 min | /api/orders | 30s | 3 retries, 60s delay |
| Chaldal | 15 min | /v1/orders | 30s | 3 retries, 60s delay |
| Inventory Sync | 2 min | /products/stock | 15s | 5 retries, 30s delay |

---

## 5. Pattern 3: Event-Driven Architecture

### 5.1 Pattern Description

Event-driven architecture enables loose coupling between systems by using events as the communication mechanism.

### 5.2 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                  EVENT-DRIVEN ARCHITECTURE                       │
└─────────────────────────────────────────────────────────────────┘

                         ┌───────────────────┐
                         │   Redis Pub/Sub   │
                         │   Event Bus       │
                         └─────────┬─────────┘
                                   │
           ┌───────────────────────┼───────────────────────┐
           │                       │                       │
           ▼                       ▼                       ▼
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│  Event Producers │    │   Event Router   │    │ Event Consumers  │
├──────────────────┤    ├──────────────────┤    ├──────────────────┤
│ • Inventory      │    │ • Topic Routing  │    │ • Order Service  │
│   Updates        │    │ • Filter Rules   │    │ • Notification   │
│ • Order Events   │    │ • Priority Queue │    │   Service        │
│ • Payment Events │    └──────────────────┘    │ • Sync Service   │
└──────────────────┘                            └──────────────────┘

Event Flow:
===========

1. Inventory Update Event
   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
   │   Odoo ERP   │───>│ inventory:   │───>│  Sync to     │
   │  Stock Move  │    │ updated      │    │  Marketplaces│
   └──────────────┘    └──────────────┘    └──────────────┘
                              │
                              ▼
                       ┌──────────────┐
                       │  Invalidate  │
                       │  Cache       │
                       └──────────────┘

2. Order Event Processing
   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
   │  New Order   │───>│ order:       │───>│  Payment     │
   │   Created    │    │ created      │    │  Processing  │
   └──────────────┘    └──────────────┘    └──────────────┘
                              │
                              ├──────────>┌──────────────┐
                              │           │  Inventory   │
                              │           │  Reservation │
                              │           └──────────────┘
                              │
                              └──────────>┌──────────────┐
                                          │ Notification │
                                          │   Service    │
                                          └──────────────┘
```

### 5.3 Implementation Example

```python
# events/event_bus.py

import json
import redis
from odoo import models, api, fields
from datetime import datetime

class EventBus(models.Model):
    _name = 'event.bus'
    _description = 'Event Bus for Async Communication'
    
    def publish_event(self, topic, event_type, payload, priority='normal'):
        """Publish event to Redis Pub/Sub."""
        redis_client = redis.Redis(
            host=self.env['ir.config_parameter'].sudo().get_param('redis.host'),
            port=int(self.env['ir.config_parameter'].sudo().get_param('redis.port', 6379)),
            decode_responses=True
        )
        
        event = {
            'id': self.env['ir.sequence'].next_by_code('event.id'),
            'type': event_type,
            'topic': topic,
            'payload': payload,
            'timestamp': datetime.utcnow().isoformat(),
            'priority': priority,
            'source': 'odoo'
        }
        
        # Publish to topic
        redis_client.publish(f"events:{topic}", json.dumps(event))
        
        # Also push to queue for persistent processing
        queue_name = f"queue:{topic}:{priority}"
        redis_client.lpush(queue_name, json.dumps(event))
        
        return event['id']
    
    def subscribe_to_topic(self, topic, handler):
        """Subscribe to events on a topic."""
        redis_client = redis.Redis(decode_responses=True)
        pubsub = redis_client.pubsub()
        pubsub.subscribe(f"events:{topic}")
        
        for message in pubsub.listen():
            if message['type'] == 'message':
                event = json.loads(message['data'])
                handler(event)

# Example: Inventory Event Publishing
class StockMove(models.Model):
    _inherit = 'stock.move'
    
    def _action_done(self, cancel_backorder=False):
        """Override to publish inventory update events."""
        result = super()._action_done(cancel_backorder=cancel_backorder)
        
        # Publish inventory update event
        for move in self:
            self.env['event.bus'].publish_event(
                topic='inventory',
                event_type='stock_updated',
                payload={
                    'product_id': move.product_id.id,
                    'product_sku': move.product_id.default_code,
                    'quantity': move.quantity_done,
                    'location_id': move.location_id.id,
                    'warehouse_id': move.warehouse_id.id if hasattr(move, 'warehouse_id') else None,
                    'movement_type': 'in' if move.location_dest_id.usage == 'internal' else 'out'
                },
                priority='high' if move.quantity_done > 100 else 'normal'
            )
        
        return result

# Celery Worker for Event Processing
@app.task
def process_inventory_event(event_data):
    """Process inventory update events."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    payload = event_data['payload']
    
    # Sync to all connected marketplaces
    marketplaces = env['marketplace.config'].search([('active', '=', True)])
    
    for marketplace in marketplaces:
        env['inventory.sync.service'].sync_stock_to_marketplace(
            marketplace=marketplace.code,
            product_sku=payload['product_sku'],
            quantity=payload['quantity']
        )
```

---

## 6. Pattern 4: Circuit Breaker Pattern

### 6.1 Pattern Description

The Circuit Breaker pattern prevents cascade failures by temporarily rejecting requests to failing services.

### 6.2 State Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                   CIRCUIT BREAKER STATES                         │
└─────────────────────────────────────────────────────────────────┘

                         ┌───────────────┐
     ┌──────────────────│    CLOSED     │◄─────────────────┐
     │    Success       │  (Normal Ops) │                  │
     │                  └───────┬───────┘                  │
     │                          │ Failure threshold        │
     │                          │ exceeded                 │
     │                          ▼                          │
     │                  ┌───────────────┐                  │
     │                  │    OPEN       │                  │
     │                  │  (Failing Fast)│                  │
     │                  └───────┬───────┘                  │
     │                          │ Timeout expired          │
     │                          ▼                          │
     │                  ┌───────────────┐                  │
     └─────────────────►│  HALF-OPEN    │──────────────────┘
           Success      │  (Testing)    │   Success
                        └───────────────┘
```

### 6.3 Implementation Example

```python
# utils/circuit_breaker.py

import time
from enum import Enum
from functools import wraps
from datetime import datetime, timedelta

class CircuitState(Enum):
    CLOSED = "closed"       # Normal operation
    OPEN = "open"          # Failing fast
    HALF_OPEN = "half_open"  # Testing

class CircuitBreaker:
    """Circuit breaker for external API calls."""
    
    def __init__(self, 
                 failure_threshold=5,
                 recovery_timeout=60,
                 expected_exception=Exception):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception
        
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
    
    def call(self, func, *args, **kwargs):
        """Execute function with circuit breaker protection."""
        
        if self.state == CircuitState.OPEN:
            if self._should_attempt_reset():
                self.state = CircuitState.HALF_OPEN
            else:
                raise CircuitBreakerOpenException(
                    f"Circuit breaker is OPEN for {func.__name__}"
                )
        
        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
            
        except self.expected_exception as e:
            self._on_failure()
            raise e
    
    def _should_attempt_reset(self):
        """Check if recovery timeout has passed."""
        if not self.last_failure_time:
            return True
        return datetime.now() - self.last_failure_time > timedelta(
            seconds=self.recovery_timeout
        )
    
    def _on_success(self):
        """Handle successful call."""
        self.failure_count = 0
        self.state = CircuitState.CLOSED
    
    def _on_failure(self):
        """Handle failed call."""
        self.failure_count += 1
        self.last_failure_time = datetime.now()
        
        if self.failure_count >= self.failure_threshold:
            self.state = CircuitState.OPEN

# Usage in API client
class BKashAPIClient:
    """bKash API client with circuit breaker."""
    
    def __init__(self):
        self.payment_breaker = CircuitBreaker(
            failure_threshold=3,
            recovery_timeout=300,  # 5 minutes
            expected_exception=(requests.RequestException, BKashAPIException)
        )
    
    def create_payment(self, amount, invoice_id, callback_url):
        """Create payment with circuit breaker protection."""
        return self.payment_breaker.call(
            self._create_payment_internal,
            amount, invoice_id, callback_url
        )
    
    def _create_payment_internal(self, amount, invoice_id, callback_url):
        """Internal payment creation logic."""
        # Actual API call implementation
        pass
```

---

## 7. Pattern 5: Retry Pattern with Exponential Backoff

### 7.1 Pattern Description

The retry pattern with exponential backoff prevents overwhelming failing services by progressively increasing wait times between retries.

### 7.2 Implementation Example

```python
# utils/retry.py

import time
import random
from functools import wraps
from odoo.exceptions import UserError

def retry_with_backoff(
    max_retries=3,
    base_delay=1,
    max_delay=60,
    exponential_base=2,
    exceptions=(Exception,),
    on_retry=None
):
    """Decorator for retry with exponential backoff."""
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                    
                except exceptions as e:
                    last_exception = e
                    
                    if attempt == max_retries:
                        raise last_exception
                    
                    # Calculate delay with jitter
                    delay = min(
                        base_delay * (exponential_base ** attempt),
                        max_delay
                    )
                    jitter = random.uniform(0, delay * 0.1)  # 10% jitter
                    total_delay = delay + jitter
                    
                    # Log retry attempt
                    if on_retry:
                        on_retry(func.__name__, attempt + 1, max_retries, total_delay, e)
                    
                    time.sleep(total_delay)
            
            raise last_exception
        
        return wrapper
    return decorator

# Usage in integration code
class PaymentGatewayService:
    """Payment gateway integration with retry logic."""
    
    @retry_with_backoff(
        max_retries=5,
        base_delay=2,
        max_delay=30,
        exceptions=(requests.Timeout, requests.ConnectionError),
        on_retry=lambda name, attempt, max_retry, delay, exc: 
            logger.warning(f"Retry {attempt}/{max_retry} for {name}: {exc}. Waiting {delay:.2f}s")
    )
    def process_payment(self, payment_data):
        """Process payment with automatic retry."""
        response = requests.post(
            self.payment_url,
            json=payment_data,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
```

### 7.3 Retry Strategy Matrix

| Operation | Max Retries | Base Delay | Max Delay | Jitter |
|-----------|-------------|------------|-----------|--------|
| Payment Processing | 5 | 2s | 60s | 10% |
| Inventory Sync | 3 | 5s | 60s | 15% |
| Order Fetch | 3 | 1s | 30s | 10% |
| Webhook Delivery | 10 | 5s | 300s | 20% |
| Shipping Label | 3 | 2s | 30s | 10% |

---

## 8. Pattern 6: Saga Pattern for Distributed Transactions

### 8.1 Pattern Description

The Saga pattern manages distributed transactions across multiple services using compensating transactions.

### 8.2 Order Processing Saga Flow

```
┌─────────────────────────────────────────────────────────────────┐
│              ORDER PROCESSING SAGA PATTERN                       │
└─────────────────────────────────────────────────────────────────┘

Step 1: Reserve Inventory
┌───────────┐     ┌──────────────┐
│   Saga    │────>│   Inventory  │
│  Orchestrator    │   Service    │
└───────────┘     └──────────────┘
                        │
                        ▼ Success
Step 2: Process Payment
┌───────────┐     ┌──────────────┐
│   Saga    │────>│   Payment    │
│  Orchestrator    │   Service    │
└───────────┘     └──────────────┘
                        │
                   ┌────┴────┐
                   ▼         ▼
                Success   Failure
                   │         │
                   ▼         ▼
Step 3: Create    Compensate:
Shipment         Release Inventory
┌───────────┐     ┌──────────────┐
│   Saga    │────>│   Shipping   │
│  Orchestrator    │   Service    │
└───────────┘     └──────────────┘
                        │
                   ┌────┴────┐
                   ▼         ▼
                Success   Failure
                   │         │
                   ▼         ▼
              Complete    Compensate:
                         Refund Payment
```

### 8.3 Implementation Example

```python
# sagas/order_saga.py

from odoo import models, api, fields
from typing import List, Callable
import logging

_logger = logging.getLogger(__name__)

class SagaStep:
    """Individual saga step with action and compensation."""
    
    def __init__(self, name, action, compensation, compensation_data=None):
        self.name = name
        self.action = action
        self.compensation = compensation
        self.compensation_data = compensation_data or {}

class OrderSaga(models.Model):
    _name = 'order.saga'
    _description = 'Order Processing Saga Orchestrator'
    
    order_id = fields.Many2one('sale.order', string='Order')
    state = fields.Selection([
        ('pending', 'Pending'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('compensating', 'Compensating'),
        ('failed', 'Failed')
    ], default='pending')
    current_step = fields.Char(string='Current Step')
    completed_steps = fields.Text(string='Completed Steps')
    error_message = fields.Text(string='Error Message')
    
    def execute_order_saga(self, order):
        """Execute the complete order processing saga."""
        self.order_id = order.id
        self.state = 'running'
        
        steps = [
            SagaStep(
                name='reserve_inventory',
                action=self._reserve_inventory,
                compensation=self._release_inventory
            ),
            SagaStep(
                name='process_payment',
                action=self._process_payment,
                compensation=self._refund_payment
            ),
            SagaStep(
                name='create_shipment',
                action=self._create_shipment,
                compensation=self._cancel_shipment
            ),
            SagaStep(
                name='send_notification',
                action=self._send_confirmation,
                compensation=None  # No compensation needed
            )
        ]
        
        completed = []
        
        try:
            for step in steps:
                self.current_step = step.name
                _logger.info(f"Executing saga step: {step.name}")
                
                # Execute action
                result = step.action(order)
                step.compensation_data = result
                completed.append(step)
                
                self._update_completed_steps(step.name)
            
            self.state = 'completed'
            return {'status': 'success', 'order_id': order.id}
            
        except Exception as e:
            _logger.error(f"Saga failed at step {self.current_step}: {str(e)}")
            self.error_message = str(e)
            self.state = 'compensating'
            
            # Execute compensations in reverse order
            self._compensate_steps(completed)
            
            self.state = 'failed'
            raise
    
    def _reserve_inventory(self, order):
        """Reserve inventory for the order."""
        reservation = self.env['stock.reservation'].create({
            'order_id': order.id,
            'product_id': line.product_id.id,
            'quantity': line.product_uom_qty
        } for line in order.order_line)
        
        return {'reservation_ids': reservation.ids}
    
    def _release_inventory(self, order, compensation_data):
        """Release reserved inventory (compensation)."""
        if compensation_data.get('reservation_ids'):
            reservations = self.env['stock.reservation'].browse(
                compensation_data['reservation_ids']
            )
            reservations.unlink()
    
    def _process_payment(self, order):
        """Process payment for the order."""
        payment = self.env['payment.transaction'].create({
            'order_id': order.id,
            'amount': order.amount_total,
            'provider': order.payment_provider
        })
        payment.process()
        
        return {'transaction_id': payment.id, 'reference': payment.reference}
    
    def _refund_payment(self, order, compensation_data):
        """Refund payment (compensation)."""
        if compensation_data.get('transaction_id'):
            transaction = self.env['payment.transaction'].browse(
                compensation_data['transaction_id']
            )
            transaction.refund()
    
    def _compensate_steps(self, completed_steps):
        """Execute compensations in reverse order."""
        for step in reversed(completed_steps):
            if step.compensation:
                try:
                    _logger.info(f"Compensating step: {step.name}")
                    step.compensation(self.order_id, step.compensation_data)
                except Exception as e:
                    _logger.error(f"Compensation failed for {step.name}: {str(e)}")
                    # Log for manual intervention
                    self.env['saga.compensation.failure'].create({
                        'saga_id': self.id,
                        'step_name': step.name,
                        'error': str(e)
                    })
```

---

## 9. Integration Security Patterns

### 9.1 Authentication Patterns

| Pattern | Use Case | Implementation |
|---------|----------|----------------|
| API Key | Server-to-server | Header: `X-API-Key: <key>` |
| OAuth 2.0 | User delegation | Access tokens with refresh |
| HMAC | Webhook verification | SHA-256 signature |
| mTLS | High-security integrations | Certificate-based auth |
| JWT | Stateless authentication | Signed tokens with claims |

### 9.2 Implementation Example

```python
# security/api_auth.py

class APIAuthentication:
    """API authentication handler."""
    
    @staticmethod
    def verify_api_key(request):
        """Verify API key from request header."""
        api_key = request.headers.get('X-API-Key')
        if not api_key:
            raise AuthenticationError("API key missing")
        
        # Hash comparison to prevent timing attacks
        expected_key = config.API_KEY
        if not hmac.compare_digest(api_key, expected_key):
            raise AuthenticationError("Invalid API key")
        
        return True
    
    @staticmethod
    def generate_jwt_token(user_id, expires_in=3600):
        """Generate JWT token."""
        payload = {
            'user_id': user_id,
            'exp': datetime.utcnow() + timedelta(seconds=expires_in),
            'iat': datetime.utcnow(),
            'jti': str(uuid.uuid4())  # Unique token ID
        }
        return jwt.encode(payload, config.JWT_SECRET, algorithm='HS256')
```

---

## 10. Performance Optimization Patterns

### 10.1 Caching Strategy

```
┌─────────────────────────────────────────────────────────────────┐
│                    CACHING LAYERS                                │
└─────────────────────────────────────────────────────────────────┘

Level 1: In-Memory (Redis)          Level 2: CDN
┌─────────────────────┐            ┌─────────────────────┐
│ • Session data      │            │ • Static assets     │
│ • Rate limits       │            │ • Product images    │
│ • API responses     │            │ • CSS/JS files      │
│ • Inventory cache   │            │ • Cached API calls  │
│ TTL: 5-60 minutes   │            │ TTL: 1-24 hours     │
└─────────────────────┘            └─────────────────────┘
```

### 10.2 Implementation Example

```python
# cache/cache_manager.py

import redis
import json
import hashlib
from functools import wraps
from datetime import timedelta

class CacheManager:
    """Multi-layer caching manager."""
    
    def __init__(self):
        self.redis = redis.Redis(decode_responses=True)
    
    def get_or_set(self, key, func, ttl=300, tags=None):
        """Get from cache or compute and store."""
        cached = self.redis.get(key)
        if cached:
            return json.loads(cached)
        
        result = func()
        self.set(key, result, ttl, tags)
        return result
    
    def set(self, key, value, ttl=300, tags=None):
        """Set cache value with optional tags."""
        self.redis.setex(key, ttl, json.dumps(value))
        
        if tags:
            for tag in tags:
                self.redis.sadd(f"tag:{tag}", key)
    
    def invalidate_by_tag(self, tag):
        """Invalidate all keys with given tag."""
        keys = self.redis.smembers(f"tag:{tag}")
        if keys:
            self.redis.delete(*keys)
            self.redis.delete(f"tag:{tag}")

def cached(ttl=300, key_prefix='cache', tags=None):
    """Decorator for caching function results."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            cache = CacheManager()
            
            # Generate cache key
            key_data = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            key = f"{key_prefix}:{hashlib.md5(key_data.encode()).hexdigest()}"
            
            return cache.get_or_set(key, lambda: func(*args, **kwargs), ttl, tags)
        return wrapper
    return decorator

# Usage
class ProductService:
    
    @cached(ttl=600, key_prefix='product', tags=['inventory'])
    def get_product_stock(self, product_id):
        """Get product stock with caching."""
        return self.env['product.product'].browse(product_id).qty_available
```

---

## 11. Monitoring and Observability

### 11.1 Integration Health Metrics

| Metric | Description | Threshold | Alert |
|--------|-------------|-----------|-------|
| Response Time | API call latency | p95 < 2s | Warning > 1s, Critical > 3s |
| Error Rate | Failed requests % | < 1% | Warning > 0.5%, Critical > 5% |
| Throughput | Requests per minute | Baseline | Alert on significant drop |
| Queue Depth | Pending messages | < 1000 | Warning > 500, Critical > 2000 |
| Circuit State | Breaker status | CLOSED | Alert on OPEN |

### 11.2 Implementation Example

```python
# monitoring/integration_metrics.py

from prometheus_client import Counter, Histogram, Gauge

# Metrics
api_requests_total = Counter(
    'integration_api_requests_total',
    'Total API requests',
    ['system', 'endpoint', 'status']
)

api_request_duration = Histogram(
    'integration_api_request_duration_seconds',
    'API request duration',
    ['system', 'endpoint']
)

integration_queue_depth = Gauge(
    'integration_queue_depth',
    'Current queue depth',
    ['queue_name']
)

circuit_breaker_state = Gauge(
    'circuit_breaker_state',
    'Circuit breaker state (0=closed, 1=half-open, 2=open)',
    ['service']
)

def track_api_call(system, endpoint, duration, status):
    """Track API call metrics."""
    api_requests_total.labels(
        system=system,
        endpoint=endpoint,
        status=status
    ).inc()
    
    api_request_duration.labels(
        system=system,
        endpoint=endpoint
    ).observe(duration)
```

---

## 12. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |

---

## 13. References

1. Smart Distribution E-Commerce BRD 2026
2. Smart Distribution Technology Stack Document
3. Odoo 19 CE Integration Documentation
4. Redis Pub/Sub Documentation
5. Celery Distributed Task Queue Documentation
