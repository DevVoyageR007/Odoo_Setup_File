# Message Queue Architecture - Celery & Redis

**Document ID:** INT-005  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document specifies the message queue architecture using Celery as the distributed task queue and Redis as the message broker and result backend. This architecture enables reliable asynchronous processing for the Smart Distribution E-Commerce platform.

---

## 2. Architecture Overview

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    MESSAGE QUEUE ARCHITECTURE                                │
│                        Celery + Redis Implementation                         │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                         TASK PRODUCERS                                       │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │   Web App   │ │  Webhooks   │ │  Scheduled  │ │  Admin      │           │
│  │   (Next.js) │ │  (Odoo)     │ │  Tasks      │ │  Actions    │           │
│  └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘           │
└─────────┼───────────────┼───────────────┼───────────────┼──────────────────┘
          │               │               │               │
          │  .delay()     │  .delay()     │  Celery Beat  │  .delay()
          │               │               │               │
          ▼               ▼               ▼               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                    REDIS MESSAGE BROKER                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                                                                     │    │
│  │   Queues (Redis Lists)                                              │    │
│  │   ─────────────────────                                             │    │
│  │   • celery: Queue for default tasks                                 │    │
│  │   • orders: High priority order processing                          │    │
│  │   • inventory: Inventory sync operations                            │    │
│  │   • payments: Payment processing                                    │    │
│  │   • notifications: Email/SMS notifications                          │    │
│  │   • webhooks: Webhook processing                                    │    │
│  │   • images: Image processing/optimization                           │    │
│  │   • reports: Report generation                                      │    │
│  │   • exports: Data export operations                                 │    │
│  │                                                                     │    │
│  │   Routing (Redis Pub/Sub)                                           │    │
│  │   ───────────────────────                                           │    │
│  │   • events:order_created                                            │    │
│  │   • events:inventory_updated                                        │    │
│  │   • events:payment_completed                                        │    │
│  │                                                                     │    │
│  │   Results Backend (Redis)                                           │    │
│  │   ─────────────────────────                                         │    │
│  │   • Task results with TTL                                           │    │
│  │   • Task metadata and status                                        │    │
│  │                                                                     │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────────────┘
          │
          │  BLPOP / SUBSCRIBE
          ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         CELERY WORKER CLUSTER                                │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Worker Pool: orders (4 processes)                                  │    │
│  │  ─────────────────────────────────                                  │    │
│  │  • Process Order                                                    │    │
│  │  • Sync Order Status                                                │    │
│  │  • Handle Order Cancellation                                        │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Worker Pool: inventory (3 processes)                               │    │
│  │  ────────────────────────────────────                               │    │
│  │  • Sync Stock Levels                                                │    │
│  │  • Update Product Data                                              │    │
│  │  • Process Inventory Alerts                                         │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Worker Pool: payments (2 processes)                                │    │
│  │  ──────────────────────────────────                                 │    │
│  │  • Process bKash Payments                                           │    │
│  │  • Process Nagad Payments                                           │    │
│  │  • Verify SSLCommerz Transactions                                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Worker Pool: notifications (2 processes)                           │    │
│  │  ───────────────────────────────────────                            │    │
│  │  • Send Order Confirmation Emails                                   │    │
│  │  • Send SMS Notifications                                           │    │
│  │  • Send Delivery Updates                                            │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Worker Pool: webhooks (2 processes)                                │    │
│  │  ──────────────────────────────────                                 │    │
│  │  • Process Foodpanda Webhooks                                       │    │
│  │  • Process Payment Webhooks                                         │    │
│  │  • Handle Delivery Status Updates                                   │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Worker Pool: default (3 processes)                                 │    │
│  │  ─────────────────────────────────                                  │    │
│  │  • Image Processing                                                 │    │
│  │  • Report Generation                                                │    │
│  │  • Data Export                                                      │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Queue Configuration

```python
# celeryconfig.py

from kombu import Queue, Exchange

# Broker settings
BROKER_URL = 'redis://localhost:6379/0'
BROKER_CONNECTION_RETRY_ON_STARTUP = True
BROKER_CONNECTION_MAX_RETRIES = 10

# Result backend
CELERY_RESULT_BACKEND = 'redis://localhost:6379/1'
CELERY_RESULT_EXPIRES = 86400  # 1 day
CELERY_RESULT_EXTENDED = True

# Serialization
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_ACCEPT_CONTENT = ['json']

# Timezone
CELERY_TIMEZONE = 'Asia/Dhaka'
CELERY_ENABLE_UTC = True

# Task execution
CELERY_TASK_ALWAYS_EAGER = False  # Don't run tasks synchronously
CELERY_TASK_ACKS_LATE = True  # Acknowledge after task completes
CELERY_WORKER_PREFETCH_MULTIPLIER = 1  # One task at a time per worker

# Task result
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 1800  # 30 minutes max
CELERY_TASK_SOFT_TIME_LIMIT = 1500  # 25 minutes soft limit

# Queue definitions
default_exchange = Exchange('default', type='direct')
orders_exchange = Exchange('orders', type='direct')
inventory_exchange = Exchange('inventory', type='direct')
payments_exchange = Exchange('payments', type='direct')
notifications_exchange = Exchange('notifications', type='direct')
webhooks_exchange = Exchange('webhooks', type='direct')

CELERY_QUEUES = (
    Queue('default', default_exchange, routing_key='default'),
    Queue('orders', orders_exchange, routing_key='orders'),
    Queue('orders.priority', orders_exchange, routing_key='orders.priority'),
    Queue('inventory', inventory_exchange, routing_key='inventory'),
    Queue('inventory.sync', inventory_exchange, routing_key='inventory.sync'),
    Queue('payments', payments_exchange, routing_key='payments'),
    Queue('payments.refunds', payments_exchange, routing_key='payments.refunds'),
    Queue('notifications', notifications_exchange, routing_key='notifications'),
    Queue('notifications.sms', notifications_exchange, routing_key='notifications.sms'),
    Queue('webhooks', webhooks_exchange, routing_key='webhooks'),
    Queue('webhooks.retry', webhooks_exchange, routing_key='webhooks.retry'),
)

CELERY_DEFAULT_QUEUE = 'default'
CELERY_DEFAULT_EXCHANGE = 'default'
CELERY_DEFAULT_ROUTING_KEY = 'default'

# Task routing
CELERY_TASK_ROUTES = {
    # Order tasks
    'tasks.orders.*': {'queue': 'orders'},
    'tasks.orders.process_urgent': {'queue': 'orders.priority'},
    
    # Inventory tasks
    'tasks.inventory.*': {'queue': 'inventory'},
    'tasks.inventory.sync_*': {'queue': 'inventory.sync'},
    
    # Payment tasks
    'tasks.payments.*': {'queue': 'payments'},
    'tasks.payments.refund_*': {'queue': 'payments.refunds'},
    
    # Notification tasks
    'tasks.notifications.*': {'queue': 'notifications'},
    'tasks.notifications.send_sms': {'queue': 'notifications.sms'},
    
    # Webhook tasks
    'tasks.webhooks.*': {'queue': 'webhooks'},
    'tasks.webhooks.retry_*': {'queue': 'webhooks.retry'},
}

# Task annotations (rate limits)
CELERY_TASK_ANNOTATIONS = {
    'tasks.payments.*': {'rate_limit': '10/m'},  # 10 per minute
    'tasks.notifications.send_sms': {'rate_limit': '30/m'},  # 30 SMS per minute
    'tasks.webhooks.*': {'rate_limit': '100/m'},
    'tasks.inventory.sync_*': {'rate_limit': '60/m'},
}
```

---

## 3. Task Implementation

### 3.1 Base Task Class

```python
# tasks/base_task.py

from celery import Task
from celery.exceptions import SoftTimeLimitExceeded
from odoo import api, SUPERUSER_ID
import logging

_logger = logging.getLogger(__name__)

class OdooTask(Task):
    """Base task class with Odoo environment setup."""
    
    _odoo_env = None
    
    def __call__(self, *args, **kwargs):
        """Set up Odoo environment before task execution."""
        # Initialize Odoo environment
        self._odoo_env = api.Environment(
            self._get_cursor(),
            SUPERUSER_ID,
            {}
        )
        
        try:
            return self.run(*args, **kwargs)
        finally:
            if self._odoo_env:
                self._odoo_env.cr.close()
    
    def run(self, *args, **kwargs):
        """Override in subclasses."""
        raise NotImplementedError
    
    def on_failure(self, exc, task_id, args, kwargs, einfo):
        """Handle task failure."""
        _logger.error(f"Task {self.name} failed: {exc}")
        
        # Log to database
        if self._odoo_env:
            self._odoo_env['task.failure.log'].create({
                'task_id': task_id,
                'task_name': self.name,
                'error': str(exc),
                'args': str(args),
                'kwargs': str(kwargs)
            })
    
    def on_success(self, retval, task_id, args, kwargs):
        """Handle task success."""
        _logger.info(f"Task {self.name} completed successfully")
    
    def on_retry(self, exc, task_id, args, kwargs, einfo):
        """Handle task retry."""
        _logger.warning(f"Task {self.name} retrying: {exc}")
    
    def _get_cursor(self):
        """Get database cursor."""
        import odoo
        registry = odoo.registry('smart_distribution')
        return registry.cursor()
    
    @property
    def env(self):
        """Get Odoo environment."""
        return self._odoo_env

class RetryableTask(OdooTask):
    """Task with automatic retry logic."""
    
    autoretry_for = (Exception,)
    retry_kwargs = {'max_retries': 3, 'countdown': 60}
    retry_backoff = True
    retry_backoff_max = 600  # 10 minutes max
    retry_jitter = True

class IdempotentTask(OdooTask):
    """Task that can be safely executed multiple times."""
    
    def __call__(self, *args, **kwargs):
        task_id = self.request.id
        
        # Check if already processed
        env = api.Environment(self._get_cursor(), SUPERUSER_ID, {})
        existing = env['task.execution.log'].search([
            ('celery_task_id', '=', task_id)
        ], limit=1)
        
        if existing:
            _logger.info(f"Task {task_id} already executed, skipping")
            return existing.result
        
        # Execute task
        result = super().__call__(*args, **kwargs)
        
        # Log execution
        env['task.execution.log'].create({
            'celery_task_id': task_id,
            'task_name': self.name,
            'result': str(result),
            'executed_at': fields.Datetime.now()
        })
        
        return result
```

### 3.2 Task Definitions

```python
# tasks/order_tasks.py

from celery import shared_task
from .base_task import RetryableTask, IdempotentTask
import logging

_logger = logging.getLogger(__name__)

@shared_task(bind=True, base=RetryableTask)
def process_new_order(self, order_id):
    """Process a new order from any channel."""
    env = self.env
    
    order = env['sale.order'].browse(order_id)
    if not order.exists():
        raise ValueError(f"Order {order_id} not found")
    
    _logger.info(f"Processing order: {order.name}")
    
    # Step 1: Reserve inventory
    env['inventory.service'].reserve_stock(order_id)
    
    # Step 2: Process payment if not COD
    if order.payment_method != 'cod':
        env['payment.service'].initiate_payment(order_id)
    else:
        # COD - confirm directly
        order.action_confirm()
    
    # Step 3: Send confirmation notification
    env['notification.service'].send_order_confirmation.delay(order_id)
    
    return {'status': 'success', 'order_id': order.name}

@shared_task(bind=True, base=RetryableTask)
def sync_order_status(self, order_id, marketplace):
    """Sync order status to marketplace."""
    env = self.env
    
    connector = env['marketplace.connector'].get_connector(marketplace)
    order = env['sale.order'].browse(order_id)
    
    result = connector.update_order_status(
        external_id=order.marketplace_order_id,
        status=self._map_odoo_status(order.state),
        tracking_info=self._get_tracking_info(order)
    )
    
    return result

@shared_task(bind=True, base=IdempotentTask)
def cancel_order(self, order_id, reason=None):
    """Cancel an order and release resources."""
    env = self.env
    
    order = env['sale.order'].browse(order_id)
    if order.state == 'cancel':
        return {'status': 'already_cancelled'}
    
    # Release inventory
    env['inventory.service'].release_stock(order_id)
    
    # Cancel order
    order.action_cancel()
    
    # Process refund if paid
    if order.payment_state == 'paid':
        env['payment.service'].process_refund.delay(order_id)
    
    # Sync to marketplace
    for marketplace in order.marketplace_orders:
        sync_order_status.delay(order_id, marketplace.name)
    
    return {'status': 'cancelled', 'order_id': order.name}

# tasks/inventory_tasks.py

@shared_task(bind=True, base=RetryableTask)
def sync_inventory_to_marketplace(self, product_ids, marketplace):
    """Sync inventory levels to a marketplace."""
    env = self.env
    
    products = env['product.product'].browse(product_ids)
    connector = env['marketplace.connector'].get_connector(marketplace)
    
    results = []
    for product in products:
        try:
            result = connector.update_stock(
                sku=product.default_code,
                quantity=int(product.qty_available)
            )
            results.append({
                'sku': product.default_code,
                'status': 'success',
                'result': result
            })
        except Exception as e:
            results.append({
                'sku': product.default_code,
                'status': 'error',
                'error': str(e)
            })
    
    return {'marketplace': marketplace, 'results': results}

@shared_task(bind=True, base=RetryableTask, max_retries=5)
def bulk_inventory_sync(self):
    """Sync inventory to all marketplaces."""
    env = self.env
    
    # Get products with pending updates
    products = env['product.product'].search([
        ('sync_to_marketplace', '=', True),
        ('inventory_updated', '=', True)
    ])
    
    if not products:
        return {'status': 'no_updates'}
    
    # Sync to each marketplace
    marketplaces = ['rokomari', 'othoba', 'chaldal']
    
    for marketplace in marketplaces:
        # Split into chunks for parallel processing
        chunk_size = 50
        for i in range(0, len(products), chunk_size):
            chunk = products[i:i + chunk_size]
            sync_inventory_to_marketplace.delay(chunk.ids, marketplace)
    
    # Mark products as synced
    products.write({'inventory_updated': False})
    
    return {'status': 'queued', 'products': len(products)}

@shared_task(bind=True, base=RetryableTask)
def process_low_stock_alert(self, product_id, current_qty, threshold):
    """Process low stock alert."""
    env = self.env
    
    product = env['product.product'].browse(product_id)
    
    # Send notification to purchasing team
    env['notification.service'].send_low_stock_alert(
        product_name=product.name,
        sku=product.default_code,
        current_qty=current_qty,
        threshold=threshold
    )
    
    # Create purchase suggestion
    env['purchase.suggestion'].create({
        'product_id': product_id,
        'suggested_qty': threshold * 2,
        'reason': 'Low stock alert'
    })
    
    return {'status': 'processed'}

# tasks/payment_tasks.py

@shared_task(bind=True, base=RetryableTask, max_retries=3, default_retry_delay=30)
def process_bkash_payment(self, transaction_id):
    """Process bKash payment."""
    env = self.env
    
    transaction = env['payment.transaction'].browse(transaction_id)
    
    try:
        gateway = env['payment.gateway'].get_gateway('bkash')
        result = gateway.execute_payment(transaction.reference)
        
        if result['status'] == 'success':
            transaction._set_done()
            
            # Confirm order
            order = transaction.sale_order_ids[0]
            order.action_confirm()
            
            return {'status': 'success', 'transaction': transaction.reference}
        else:
            transaction._set_error(result.get('error', 'Payment failed'))
            return {'status': 'failed', 'error': result.get('error')}
            
    except Exception as exc:
        # Retry on transient errors
        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc)
        raise

@shared_task(bind=True, base=IdempotentTask)
def process_refund(self, order_id):
    """Process refund for an order."""
    env = self.env
    
    order = env['sale.order'].browse(order_id)
    
    for transaction in order.transaction_ids:
        if transaction.state == 'done':
            gateway = env['payment.gateway'].get_gateway(transaction.provider)
            result = gateway.refund(
                transaction_id=transaction.reference,
                amount=transaction.amount
            )
            
            if result['status'] == 'success':
                transaction._set_refunded()
    
    return {'status': 'refunded', 'order': order.name}

# tasks/notification_tasks.py

@shared_task(bind=True, base=RetryableTask, rate_limit='30/m')
def send_sms_notification(self, phone, message, template=None):
    """Send SMS notification via SSL Wireless."""
    env = self.env
    
    sms_gateway = env['sms.gateway'].get_gateway('ssl_wireless')
    
    result = sms_gateway.send(
        to=phone,
        message=message,
        template=template
    )
    
    # Log SMS
    env['sms.log'].create({
        'phone': phone,
        'message': message,
        'status': 'sent' if result['success'] else 'failed',
        'provider_response': result
    })
    
    return result

@shared_task(bind=True, base=RetryableTask)
def send_order_confirmation_email(self, order_id):
    """Send order confirmation email."""
    env = self.env
    
    order = env['sale.order'].browse(order_id)
    
    template = env.ref('smart_distribution.email_template_order_confirmation')
    
    email_values = {
        'subject': f'Order Confirmation - {order.name}',
        'email_to': order.partner_id.email,
        'body_html': template._render_template(
            template.body_html,
            'sale.order',
            order.id
        )
    }
    
    mail = env['mail.mail'].create(email_values)
    mail.send()
    
    return {'status': 'sent', 'email': order.partner_id.email}

# tasks/webhook_tasks.py

@shared_task(bind=True, base=RetryableTask, max_retries=10)
def process_webhook_event(self, event_id):
    """Process webhook event."""
    env = self.env
    
    event = env['webhook.event.log'].browse(event_id)
    
    try:
        handler = self._get_handler(event.provider, event.event_type)
        result = handler(event.payload)
        
        event.status = 'completed'
        event.result = str(result)
        
        return result
        
    except Exception as exc:
        event.retry_count += 1
        
        if event.retry_count < 10:
            # Exponential backoff: 5s, 10s, 20s, 40s, 80s, 160s, 300s, 300s, 300s...
            countdown = min(5 * (2 ** event.retry_count), 300)
            raise self.retry(exc=exc, countdown=countdown)
        else:
            event.status = 'failed'
            event.error_message = str(exc)
            raise
```

---

## 4. Celery Beat Schedule

```python
# beat_schedule.py

from celery.schedules import crontab
from datetime import timedelta

CELERYBEAT_SCHEDULE = {
    # Order polling (high frequency)
    'poll-rokomari-orders': {
        'task': 'tasks.marketplace.poll_rokomari_orders',
        'schedule': 300.0,  # 5 minutes
        'options': {'queue': 'orders'}
    },
    'poll-othoba-orders': {
        'task': 'tasks.marketplace.poll_othoba_orders',
        'schedule': 600.0,  # 10 minutes
        'options': {'queue': 'orders'}
    },
    'poll-chaldal-orders': {
        'task': 'tasks.marketplace.poll_chaldal_orders',
        'schedule': 900.0,  # 15 minutes
        'options': {'queue': 'orders'}
    },
    
    # Inventory sync (highest frequency)
    'sync-inventory-to-all': {
        'task': 'tasks.inventory.bulk_inventory_sync',
        'schedule': 120.0,  # 2 minutes
        'options': {'queue': 'inventory.sync'}
    },
    
    # Product catalog sync (lower frequency)
    'sync-product-catalog': {
        'task': 'tasks.marketplace.sync_product_catalog',
        'schedule': 1800.0,  # 30 minutes
        'options': {'queue': 'inventory'}
    },
    
    # Daily reports
    'generate-daily-sales-report': {
        'task': 'tasks.reports.generate_daily_sales_report',
        'schedule': crontab(hour=1, minute=0),  # 1:00 AM daily
        'options': {'queue': 'default'}
    },
    
    # Cleanup tasks
    'cleanup-old-task-results': {
        'task': 'tasks.maintenance.cleanup_task_results',
        'schedule': crontab(hour=2, minute=0),  # 2:00 AM daily
        'options': {'queue': 'default'}
    },
    
    # Health checks
    'worker-health-check': {
        'task': 'tasks.monitoring.worker_health_check',
        'schedule': 60.0,  # Every minute
        'options': {'queue': 'default'}
    }
}
```

---

## 5. Worker Deployment

### 5.1 Docker Compose Configuration

```yaml
# docker-compose.yml

version: '3.8'

services:
  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes
    ports:
      - "6379:6379"
    restart: unless-stopped

  celery-worker-default:
    build: .
    command: celery -A celery_app worker -Q default -n default@%h --concurrency=3
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    deploy:
      replicas: 1

  celery-worker-orders:
    build: .
    command: celery -A celery_app worker -Q orders,orders.priority -n orders@%h --concurrency=4
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    deploy:
      replicas: 2

  celery-worker-inventory:
    build: .
    command: celery -A celery_app worker -Q inventory,inventory.sync -n inventory@%h --concurrency=3
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    deploy:
      replicas: 2

  celery-worker-payments:
    build: .
    command: celery -A celery_app worker -Q payments,payments.refunds -n payments@%h --concurrency=2
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    deploy:
      replicas: 1

  celery-worker-notifications:
    build: .
    command: celery -A celery_app worker -Q notifications,notifications.sms -n notifications@%h --concurrency=2
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    deploy:
      replicas: 1

  celery-worker-webhooks:
    build: .
    command: celery -A celery_app worker -Q webhooks,webhooks.retry -n webhooks@%h --concurrency=2
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    deploy:
      replicas: 2

  celery-beat:
    build: .
    command: celery -A celery_app beat --scheduler django_celery_beat.schedulers:DatabaseScheduler
    environment:
      - BROKER_URL=redis://redis:6379/0
      - RESULT_BACKEND=redis://redis:6379/1
    depends_on:
      - redis
    restart: unless-stopped
    volumes:
      - ./celerybeat-schedule:/app/celerybeat-schedule

  flower:
    image: mher/flower:latest
    environment:
      - CELERY_BROKER_URL=redis://redis:6379/0
      - FLOWER_PORT=5555
    ports:
      - "5555:5555"
    depends_on:
      - redis
    restart: unless-stopped

volumes:
  redis_data:
```

---

## 6. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
