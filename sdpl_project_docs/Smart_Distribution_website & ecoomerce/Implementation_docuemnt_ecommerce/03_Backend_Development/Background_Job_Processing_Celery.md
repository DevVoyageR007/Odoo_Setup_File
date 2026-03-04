# Background Job Processing with Celery

**Document ID:** SD-BE-019  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Architecture](#2-architecture)
3. [Celery Configuration](#3-celery-configuration)
4. [Task Definitions](#4-task-definitions)
5. [Task Patterns](#5-task-patterns)
6. [Scheduled Tasks](#6-scheduled-tasks)
7. [Error Handling](#7-error-handling)
8. [Monitoring](#8-monitoring)
9. [Queue Management](#9-queue-management)

---

## 1. Introduction

This document describes the Celery-based background job processing system for the Smart Distribution E-Commerce platform.

### 1.1 Use Cases

| Task Type | Example | Priority |
|-----------|---------|----------|
| API Sync | Marketplace order import | High |
| Inventory Sync | Stock updates | High |
| Notifications | Email/SMS sending | Medium |
| Reports | Daily sales reports | Low |
| Cleanup | Old data cleanup | Low |

---

## 2. Architecture

### 2.1 Celery Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        CELERY ARCHITECTURE                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐            │
│  │   Odoo App   │────▶│  Celery      │────▶│    Redis     │            │
│  │              │     │  Broker      │     │   (Broker)   │            │
│  └──────────────┘     └──────────────┘     └──────┬───────┘            │
│                                                    │                     │
│                              ┌─────────────────────┼─────────────────┐  │
│                              │                     │                 │  │
│                              ▼                     ▼                 ▼  │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                      CELERY WORKERS                               │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌──────────┐ │  │
│  │  │  High Queue │  │ Default     │  │ Low Queue   │  │ Beat     │ │  │
│  │  │  Worker     │  │ Worker      │  │ Worker      │  │ Scheduler│ │  │
│  │  │  (2 processes)│ (4 processes)│  │ (2 processes)│  │          │ │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └──────────┘ │  │
│  └──────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Celery Configuration

### 3.1 Celery App Setup

```python
# config/celery_app.py
from celery import Celery
from celery.schedules import crontab

app = Celery('smart_distribution')

# Configuration
app.conf.update(
    broker_url='redis://localhost:6379/0',
    result_backend='redis://localhost:6379/1',
    
    # Serialization
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    
    # Timezone
    timezone='Asia/Dhaka',
    enable_utc=True,
    
    # Task execution
    task_always_eager=False,
    task_store_eager_result=False,
    task_ignore_result=False,
    task_track_started=True,
    
    # Retries
    task_default_retry_delay=60,
    task_max_retries=3,
    
    # Queue configuration
    task_default_queue='default',
    task_routes={
        'tasks.sync.*': {'queue': 'high'},
        'tasks.inventory.*': {'queue': 'high'},
        'tasks.notifications.*': {'queue': 'default'},
        'tasks.reports.*': {'queue': 'low'},
        'tasks.cleanup.*': {'queue': 'low'},
    },
)

# Auto-discover tasks
app.autodiscover_tasks(['custom_addons.sd_marketplace_integration.tasks'])
```

### 3.2 Odoo Integration

```python
# utils/celery_helper.py
from celery import Task
from odoo import api, registry

class OdooTask(Task):
    """Base task class with Odoo environment"""
    
    _env = None
    
    def __call__(self, *args, **kwargs):
        """Execute task with Odoo environment"""
        db_name = kwargs.get('db_name', 'smart_distribution_prod')
        
        with registry(db_name).cursor() as cr:
            self._env = api.Environment(cr, api.SUPERUSER_ID, {})
            return self.run(*args, **kwargs)
    
    @property
    def env(self):
        return self._env
```

---

## 4. Task Definitions

### 4.1 Marketplace Sync Tasks

```python
# tasks/marketplace_tasks.py
from celery import shared_task
from .utils.celery_helper import OdooTask

@shared_task(base=OdooTask, bind=True, max_retries=3)
def sync_rokomari_orders(self, db_name=None):
    """Sync orders from Rokomari"""
    try:
        connector = self.env['marketplace.rokomari.connector'].search([
            ('active', '=', True)
        ], limit=1)
        
        if connector:
            orders = connector.sync_orders()
            return {
                'status': 'success',
                'orders_imported': len(orders),
            }
        
        return {'status': 'no_connector'}
        
    except Exception as exc:
        self.retry(exc=exc, countdown=60)


@shared_task(base=OdooTask, bind=True)
def sync_foodpanda_menu(self, db_name=None):
    """Sync menu to Foodpanda"""
    try:
        connector = self.env['marketplace.foodpanda.connector'].search([
            ('active', '=', True)
        ], limit=1)
        
        if connector:
            connector.sync_menu()
            
        return {'status': 'success'}
        
    except Exception as exc:
        self.retry(exc=exc, countdown=60)
```

### 4.2 Inventory Sync Tasks

```python
# tasks/inventory_tasks.py
from celery import shared_task

@shared_task(base=OdooTask, bind=True)
def sync_inventory_to_marketplace(self, marketplace_id, db_name=None):
    """Sync inventory to specific marketplace"""
    marketplace = self.env['marketplace.config'].browse(marketplace_id)
    
    if not marketplace.exists():
        return {'status': 'error', 'message': 'Marketplace not found'}
    
    try:
        result = marketplace.sync_inventory()
        return {
            'status': 'success',
            'products_synced': result.get('count', 0),
        }
    except Exception as exc:
        self.retry(exc=exc, countdown=300)


@shared_task(base=OdooTask)
def process_inventory_queue(self, db_name=None):
    """Process pending inventory sync queue"""
    queue_items = self.env['inventory.sync.queue'].search([
        ('status', '=', 'pending'),
    ], limit=100)
    
    for item in queue_items:
        try:
            item.process()
        except Exception as e:
            _logger.error(f'Failed to process queue item {item.id}: {e}')
```

### 4.3 Notification Tasks

```python
# tasks/notification_tasks.py
from celery import shared_task

@shared_task(base=OdooTask)
def send_order_confirmation_email(self, order_id, db_name=None):
    """Send order confirmation email"""
    order = self.env['sale.order'].browse(order_id)
    
    if order.exists():
        order.action_send_confirmation_email()
        return {'status': 'sent'}
    
    return {'status': 'order_not_found'}


@shared_task(base=OdooTask)
def send_sms_notification(self, phone, message, db_name=None):
    """Send SMS notification"""
    try:
        self.env['sms.notification.service'].send_sms(phone, message)
        return {'status': 'sent'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}
```

---

## 5. Task Patterns

### 5.1 Task Chaining

```python
from celery import chain

# Chain tasks: Process order -> Send confirmation -> Update inventory
def process_new_order(order_id):
    chain(
        process_order.s(order_id),
        send_confirmation.s(),
        update_inventory.s(),
    ).apply_async()
```

### 5.2 Task Groups

```python
from celery import group

# Sync all marketplaces in parallel
def sync_all_marketplaces():
    marketplaces = get_active_marketplaces()
    
    job = group(
        sync_marketplace.s(m.id) for m in marketplaces
    )
    
    result = job.apply_async()
    return result
```

### 5.3 Task Callbacks

```python
# Execute callback after task completes
sync_orders.apply_async(
    args=[marketplace_id],
    link=notify_admin.s(),  # On success
    link_error=handle_sync_error.s(),  # On failure
)
```

---

## 6. Scheduled Tasks

### 6.1 Celery Beat Schedule

```python
# config/celery_beat.py
from celery.schedules import crontab

beat_schedule = {
    # Sync Rokomari orders every 15 minutes
    'sync-rokomari-orders': {
        'task': 'tasks.sync_rokomari_orders',
        'schedule': crontab(minute='*/15'),
    },
    
    # Sync Foodpanda menu every 5 minutes
    'sync-foodpanda-menu': {
        'task': 'tasks.sync_foodpanda_menu',
        'schedule': crontab(minute='*/5'),
    },
    
    # Full inventory sync every 10 minutes
    'sync-inventory-all': {
        'task': 'tasks.sync_inventory_all',
        'schedule': crontab(minute='*/10'),
    },
    
    # Daily report at 6 AM
    'daily-report': {
        'task': 'tasks.generate_daily_report',
        'schedule': crontab(hour=6, minute=0),
    },
    
    # Cleanup old carts daily at 2 AM
    'cleanup-carts': {
        'task': 'tasks.cleanup_expired_carts',
        'schedule': crontab(hour=2, minute=0),
    },
}
```

### 6.2 Dynamic Scheduling

```python
def schedule_one_time_task(task_func, eta, args=None, kwargs=None):
    """Schedule a one-time task"""
    task_func.apply_async(
        args=args or [],
        kwargs=kwargs or {},
        eta=eta,  # datetime object
    )

# Example: Schedule payment reminder
schedule_one_time_task(
    send_payment_reminder,
    eta=datetime.now() + timedelta(hours=1),
    args=[order_id],
)
```

---

## 7. Error Handling

### 7.1 Retry Configuration

```python
@shared_task(
    bind=True,
    max_retries=5,
    default_retry_delay=60,
    retry_backoff=True,  # Exponential backoff
    retry_backoff_max=3600,  # Max 1 hour delay
)
def unreliable_task(self, data):
    try:
        # Task logic
        result = process_data(data)
        return result
    except TemporaryError as exc:
        # Retry on temporary errors
        raise self.retry(exc=exc)
    except PermanentError as exc:
        # Don't retry permanent errors
        return {'status': 'failed', 'error': str(exc)}
```

### 7.2 Dead Letter Queue

```python
@shared_task(bind=True)
def process_with_dlq(self, data):
    try:
        return process_data(data)
    except Exception as exc:
        if self.request.retries >= self.max_retries:
            # Send to dead letter queue
            send_to_dlq.delay(self.request.id, data, str(exc))
        raise

@shared_task
def send_to_dlq(task_id, data, error):
    """Store failed task for manual review"""
    store_failed_task(task_id, data, error)
```

---

## 8. Monitoring

### 8.1 Flower Monitoring

```bash
# Start Flower monitoring
flower -A config.celery_app --port=5555

# Access at http://localhost:5555
```

### 8.2 Task Metrics

```python
from celery.events import Event

class TaskMonitor:
    """Monitor task execution"""
    
    def on_task_started(self, task_id, task_name):
        """Log task start"""
        _logger.info(f'Task started: {task_name} ({task_id})')
    
    def on_task_completed(self, task_id, task_name, result):
        """Log task completion"""
        _logger.info(f'Task completed: {task_name} ({task_id})')
    
    def on_task_failed(self, task_id, task_name, error):
        """Log task failure"""
        _logger.error(f'Task failed: {task_name} ({task_id}): {error}')
```

### 8.3 Health Checks

```python
@shared_task
def health_check():
    """System health check task"""
    checks = {
        'database': check_database(),
        'redis': check_redis(),
        'disk_space': check_disk_space(),
    }
    
    if all(checks.values()):
        return {'status': 'healthy', 'checks': checks}
    else:
        return {'status': 'unhealthy', 'checks': checks}
```

---

## 9. Queue Management

### 9.1 Queue Configuration

```python
# Define queues
from kombu import Queue

task_queues = (
    Queue('high', routing_key='tasks.high'),
    Queue('default', routing_key='tasks.default'),
    Queue('low', routing_key='tasks.low'),
)

# Route tasks to queues
task_routes = {
    'tasks.sync.*': {'queue': 'high'},
    'tasks.inventory.*': {'queue': 'high'},
    'tasks.notifications.*': {'queue': 'default'},
    'tasks.reports.*': {'queue': 'low'},
}
```

### 9.2 Worker Start Commands

```bash
# Start high priority worker
celery -A config.celery_app worker -Q high -n high-worker@%h --loglevel=info

# Start default worker (4 processes)
celery -A config.celery_app worker -Q default -n default-worker@%h --concurrency=4 --loglevel=info

# Start low priority worker
celery -A config.celery_app worker -Q low -n low-worker@%h --loglevel=info

# Start beat scheduler
celery -A config.celery_app beat --loglevel=info

# Start with auto-reload for development
watchmedo auto-restart --directory=./ --pattern=*.py -- celery -A config.celery_app worker -l info
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Background Job Processing with Celery Document*
