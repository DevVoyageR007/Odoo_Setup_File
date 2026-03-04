# API Polling Strategy

**Document ID:** INT-003  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document defines the API polling strategy for integrating with external systems that do not support webhooks. This includes marketplaces like Rokomari, Othoba, and Chaldal where we must periodically fetch data to maintain synchronization.

---

## 2. Polling Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        API POLLING ARCHITECTURE                              │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                         CELERY BEAT SCHEDULER                                │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │  Schedule Configuration                                             │    │
│  │  ────────────────────────────────────────────────────────────────   │    │
│  │  • Rokomari: Every 5 minutes     ┌─────────────────────────────┐    │    │
│  │  • Othoba: Every 10 minutes      │  Celery Beat Schedule       │    │    │
│  │  • Chaldal: Every 15 minutes     │  ────────────────────────   │    │    │
│  │  • Inventory: Every 2 minutes    │  • Interval-based           │    │    │
│  │  • Orders: Every 3 minutes       │  • Crontab-based            │    │    │
│  │                                  │  • Dynamic scheduling       │    │    │
│  │                                  └──────────────┬──────────────┘    │    │
│  └─────────────────────────────────────────────────┼───────────────────┘    │
└────────────────────────────────────────────────────┼────────────────────────┘
                                                     │
                                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         CELERY WORKER POOL                                   │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌─────────────────────┐ │
│  │   Worker 1          │  │   Worker 2          │  │   Worker N          │ │
│  │   (Orders)          │  │   (Inventory)       │  │   (Products)        │ │
│  │  ────────────────   │  │  ────────────────   │  │  ────────────────   │ │
│  │ • Rokomari Orders   │  │ • Stock Sync        │  │ • Product Updates   │ │
│  │ • Othoba Orders     │  │ • Price Sync        │  │ • Image Sync        │ │
│  │ • Chaldal Orders    │  │ • Status Updates    │  │ • Category Sync     │ │
│  └──────────┬──────────┘  └──────────┬──────────┘  └──────────┬──────────┘ │
└─────────────┼────────────────────────┼────────────────────────┼────────────┘
              │                        │                        │
              ▼                        ▼                        ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         EXTERNAL API GATEWAYS                                │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐          │
│  │   Rokomari API   │  │   Othoba API     │  │   Chaldal API    │          │
│  │   ────────────   │  │   ────────────   │  │   ────────────   │          │
│  │ • Rate Limited   │  │ • Rate Limited   │  │ • Rate Limited   │          │
│  │ • Paginated      │  │ • Paginated      │  │ • Paginated      │          │
│  │ • OAuth2 Auth    │  │ • API Key Auth   │  │ • API Key Auth   │          │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘          │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Polling Schedule Matrix

| Data Type | Rokomari | Othoba | Chaldal | Priority | Max Records/Call |
|-----------|----------|--------|---------|----------|------------------|
| Orders | 5 min | 10 min | 15 min | High | 100 |
| Order Status | 5 min | 10 min | 15 min | High | 100 |
| Inventory | 2 min | 5 min | 5 min | Critical | 200 |
| Products | 30 min | 60 min | 60 min | Medium | 50 |
| Pricing | 15 min | 30 min | 30 min | Medium | 100 |
| Returns | 15 min | 30 min | 30 min | Medium | 50 |

---

## 3. Polling Implementation

### 3.1 Base Polling Service

```python
# services/base_polling_service.py

from abc import ABC, abstractmethod
from datetime import datetime, timedelta
import requests
import logging
from typing import List, Dict, Any, Optional

_logger = logging.getLogger(__name__)

class BasePollingService(ABC):
    """Abstract base class for API polling services."""
    
    def __init__(self, env, marketplace_code):
        self.env = env
        self.marketplace_code = marketplace_code
        self.config = self._load_config()
        self.session = requests.Session()
        self.session.headers.update(self._get_headers())
    
    def _load_config(self):
        """Load marketplace configuration."""
        return self.env['marketplace.config'].search([
            ('code', '=', self.marketplace_code),
            ('active', '=', True)
        ], limit=1)
    
    @abstractmethod
    def _get_headers(self) -> Dict[str, str]:
        """Return request headers."""
        pass
    
    @abstractmethod
    def _get_auth_params(self) -> Dict[str, str]:
        """Return authentication parameters."""
        pass
    
    def poll(self, endpoint: str, params: Dict = None, 
             method: str = 'GET') -> Optional[Dict]:
        """
        Execute polling request with rate limiting and retry logic.
        
        Args:
            endpoint: API endpoint (relative to base URL)
            params: Query parameters
            method: HTTP method
            
        Returns:
            Response data or None on failure
        """
        # Check rate limit
        if not self._check_rate_limit():
            _logger.warning(f"Rate limit exceeded for {self.marketplace_code}")
            return None
        
        url = f"{self.config.base_url}{endpoint}"
        full_params = {**self._get_auth_params(), **(params or {})}
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                params=full_params,
                timeout=self.config.request_timeout or 30
            )
            
            # Update rate limit tracking
            self._update_rate_limit(response)
            
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            _logger.error(f"API request failed for {self.marketplace_code}: {str(e)}")
            self._handle_request_error(e)
            return None
    
    def poll_paginated(self, endpoint: str, params: Dict = None,
                       data_key: str = 'data') -> List[Dict]:
        """
        Poll with automatic pagination handling.
        
        Args:
            endpoint: API endpoint
            params: Query parameters
            data_key: Key containing data array in response
            
        Returns:
            Combined list of all records
        """
        all_data = []
        page = 1
        params = params or {}
        
        while True:
            params['page'] = page
            params['per_page'] = self.config.page_size or 100
            
            response = self.poll(endpoint, params)
            if not response:
                break
            
            data = response.get(data_key, [])
            if not data:
                break
            
            all_data.extend(data)
            
            # Check if last page
            total_pages = response.get('total_pages', 1)
            if page >= total_pages:
                break
            
            page += 1
            
            # Safety limit
            if page > 100:
                _logger.warning(f"Pagination safety limit reached for {endpoint}")
                break
        
        return all_data
    
    def _check_rate_limit(self) -> bool:
        """Check if request can proceed within rate limits."""
        redis_client = self.env['redis.client'].get_client()
        
        key = f"rate_limit:{self.marketplace_code}"
        current = redis_client.get(key)
        
        if current is None:
            return True
        
        return int(current) < self.config.rate_limit_per_minute
    
    def _update_rate_limit(self, response):
        """Update rate limit tracking from response headers."""
        redis_client = self.env['redis.client'].get_client()
        key = f"rate_limit:{self.marketplace_code}"
        
        # Try to extract from standard headers
        remaining = response.headers.get('X-RateLimit-Remaining')
        reset_time = response.headers.get('X-RateLimit-Reset')
        
        if remaining:
            redis_client.setex(key, 60, remaining)
        else:
            # Increment counter if no header provided
            redis_client.incr(key)
            redis_client.expire(key, 60)
    
    def _handle_request_error(self, error):
        """Handle request errors."""
        if isinstance(error, requests.exceptions.Timeout):
            # Log for monitoring
            self.env['api.error.log'].create({
                'marketplace': self.marketplace_code,
                'error_type': 'timeout',
                'message': str(error),
                'timestamp': datetime.now()
            })
        
        elif isinstance(error, requests.exceptions.HTTPError):
            status_code = error.response.status_code
            if status_code == 429:  # Rate limited
                # Back off and retry later
                self._apply_backoff()
            elif status_code in (500, 502, 503, 504):
                # Server error, log and retry
                _logger.error(f"Server error from {self.marketplace_code}: {status_code}")
    
    def _apply_backoff(self):
        """Apply exponential backoff after rate limiting."""
        redis_client = self.env['redis.client'].get_client()
        key = f"backoff:{self.marketplace_code}"
        
        current_backoff = int(redis_client.get(key) or 0)
        new_backoff = min(current_backoff * 2, 3600)  # Max 1 hour
        
        if new_backoff == 0:
            new_backoff = 60  # Start with 1 minute
        
        redis_client.setex(key, new_backoff, new_backoff)
```

### 3.2 Marketplace-Specific Implementations

```python
# services/marketplace_pollers.py

from .base_polling_service import BasePollingService

class RokomariPollingService(BasePollingService):
    """Rokomari-specific polling implementation."""
    
    def __init__(self, env):
        super().__init__(env, 'rokomari')
    
    def _get_headers(self):
        return {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'X-API-Version': 'v2'
        }
    
    def _get_auth_params(self):
        return {
            'api_key': self.config.api_key,
            'merchant_id': self.config.merchant_id
        }
    
    def fetch_orders(self, since: datetime = None) -> List[Dict]:
        """Fetch new orders from Rokomari."""
        params = {}
        if since:
            params['from_date'] = since.isoformat()
        params['status'] = 'pending,processing'
        
        return self.poll_paginated('/merchant/orders', params, 'orders')
    
    def fetch_inventory(self) -> List[Dict]:
        """Fetch inventory/stock levels."""
        return self.poll_paginated('/merchant/inventory', {}, 'products')
    
    def update_stock(self, sku: str, quantity: int) -> bool:
        """Update stock level for a product."""
        response = self.poll(
            '/merchant/inventory/update',
            method='POST',
            params={
                'sku': sku,
                'quantity': quantity
            }
        )
        return response is not None and response.get('success')

class OthobaPollingService(BasePollingService):
    """Othoba-specific polling implementation."""
    
    def __init__(self, env):
        super().__init__(env, 'othoba')
    
    def _get_headers(self):
        token = self._get_access_token()
        return {
            'Accept': 'application/json',
            'Authorization': f'Bearer {token}'
        }
    
    def _get_auth_params(self):
        return {}  # Uses Authorization header
    
    def _get_access_token(self):
        """Get or refresh OAuth access token."""
        redis_client = self.env['redis.client'].get_client()
        token_key = f"othoba:access_token"
        
        token = redis_client.get(token_key)
        if token:
            return token
        
        # Request new token
        response = requests.post(
            f"{self.config.base_url}/oauth/token",
            data={
                'grant_type': 'client_credentials',
                'client_id': self.config.client_id,
                'client_secret': self.config.client_secret
            }
        )
        
        data = response.json()
        token = data['access_token']
        expires_in = data.get('expires_in', 3600)
        
        # Cache token
        redis_client.setex(token_key, expires_in - 300, token)  # 5 min buffer
        
        return token
    
    def fetch_orders(self, since: datetime = None) -> List[Dict]:
        """Fetch orders from Othoba."""
        params = {'limit': 100}
        if since:
            params['modified_after'] = since.isoformat()
        
        return self.poll_paginated('/api/v1/orders', params, 'orders')

class ChaldalPollingService(BasePollingService):
    """Chaldal-specific polling implementation."""
    
    def __init__(self, env):
        super().__init__(env, 'chaldal')
    
    def _get_headers(self):
        return {
            'Accept': 'application/json',
            'X-API-Key': self.config.api_key
        }
    
    def _get_auth_params(self):
        return {
            'partner_id': self.config.partner_id
        }
    
    def fetch_orders(self, since: datetime = None) -> List[Dict]:
        """Fetch orders from Chaldal."""
        params = {}
        if since:
            params['since'] = since.strftime('%Y-%m-%d %H:%M:%S')
        
        return self.poll_paginated('/partner/orders', params, 'orders')
```

### 3.3 Celery Task Definitions

```python
# tasks/polling_tasks.py

from celery import Celery
from celery.signals import task_prerun, task_postrun
from datetime import datetime
import logging

from ..services.marketplace_pollers import (
    RokomariPollingService,
    OthobaPollingService,
    ChaldalPollingService
)

app = Celery('polling_tasks')
logger = logging.getLogger(__name__)

# Task execution tracking
task_stats = {}

@task_prerun.connect
def task_prerun_handler(sender=None, task_id=None, task=None, args=None, kwargs=None):
    """Track task start time."""
    task_stats[task_id] = {'start_time': datetime.now()}

@task_postrun.connect
def task_postrun_handler(sender=None, task_id=None, task=None, retval=None, state=None):
    """Log task completion stats."""
    if task_id in task_stats:
        start_time = task_stats[task_id]['start_time']
        duration = (datetime.now() - start_time).total_seconds()
        
        logger.info(f"Task {task.name} completed in {duration:.2f}s with state {state}")
        
        # Store metrics
        # ...

@app.task(bind=True, max_retries=3, default_retry_delay=60)
def poll_rokomari_orders(self):
    """Poll Rokomari for new orders."""
    env = api.Environment(self._cr, self._uid, self._context)
    
    try:
        service = RokomariPollingService(env)
        
        # Get last sync time
        last_sync = env['sync.timestamp'].get_last('rokomari_orders')
        
        # Fetch orders
        orders = service.fetch_orders(since=last_sync)
        
        processed_count = 0
        for order_data in orders:
            try:
                env['rokomari.order.importer'].import_order(order_data)
                processed_count += 1
            except Exception as e:
                logger.error(f"Failed to import order: {str(e)}")
                # Continue with next order
        
        # Update sync timestamp
        env['sync.timestamp'].update('rokomari_orders', datetime.now())
        
        return {
            'status': 'success',
            'orders_fetched': len(orders),
            'orders_processed': processed_count
        }
        
    except Exception as exc:
        logger.error(f"Rokomari polling failed: {str(exc)}")
        raise self.retry(exc=exc)

@app.task(bind=True, max_retries=3, default_retry_delay=60)
def poll_othoba_orders(self):
    """Poll Othoba for new orders."""
    env = api.Environment(self._cr, self._uid, self._context)
    
    try:
        service = OthobaPollingService(env)
        last_sync = env['sync.timestamp'].get_last('othoba_orders')
        
        orders = service.fetch_orders(since=last_sync)
        
        processed_count = 0
        for order_data in orders:
            env['othoba.order.importer'].import_order(order_data)
            processed_count += 1
        
        env['sync.timestamp'].update('othoba_orders', datetime.now())
        
        return {
            'status': 'success',
            'orders_fetched': len(orders),
            'orders_processed': processed_count
        }
        
    except Exception as exc:
        logger.error(f"Othoba polling failed: {str(exc)}")
        raise self.retry(exc=exc)

@app.task(bind=True, max_retries=5, default_retry_delay=30)
def sync_inventory_to_marketplaces(self):
    """Sync inventory levels to all marketplaces."""
    env = api.Environment(self._cr, self._uid, self._context)
    
    results = {}
    
    # Get products with pending inventory updates
    products = env['product.product'].search([
        ('sync_to_marketplace', '=', True),
        ('inventory_updated', '=', True)
    ])
    
    for marketplace in ['rokomari', 'othoba', 'chaldal']:
        try:
            service_class = get_service_class(marketplace)
            service = service_class(env)
            
            sync_count = 0
            for product in products:
                try:
                    service.update_stock(
                        sku=product.default_code,
                        quantity=product.qty_available
                    )
                    sync_count += 1
                    product.inventory_updated = False
                except Exception as e:
                    logger.error(f"Failed to sync {product.default_code} to {marketplace}: {e}")
            
            results[marketplace] = {'status': 'success', 'synced': sync_count}
            
        except Exception as e:
            results[marketplace] = {'status': 'error', 'message': str(e)}
    
    return results

# Celery Beat Schedule Configuration
celerybeat_schedule = {
    # Order Polling
    'poll-rokomari-orders': {
        'task': 'polling_tasks.poll_rokomari_orders',
        'schedule': 300.0,  # 5 minutes
        'options': {'queue': 'orders'}
    },
    'poll-othoba-orders': {
        'task': 'polling_tasks.poll_othoba_orders',
        'schedule': 600.0,  # 10 minutes
        'options': {'queue': 'orders'}
    },
    'poll-chaldal-orders': {
        'task': 'polling_tasks.poll_chaldal_orders',
        'schedule': 900.0,  # 15 minutes
        'options': {'queue': 'orders'}
    },
    
    # Inventory Sync
    'sync-inventory': {
        'task': 'polling_tasks.sync_inventory_to_marketplaces',
        'schedule': 120.0,  # 2 minutes
        'options': {'queue': 'inventory'}
    },
    
    # Product Catalog Sync (less frequent)
    'sync-rokomari-products': {
        'task': 'polling_tasks.sync_rokomari_products',
        'schedule': 1800.0,  # 30 minutes
        'options': {'queue': 'products'}
    },
}
```

---

## 4. Rate Limiting and Throttling

### 4.1 Rate Limit Configuration

```python
# config/rate_limits.py

RATE_LIMITS = {
    'rokomari': {
        'requests_per_minute': 120,
        'requests_per_hour': 2000,
        'concurrent_requests': 5,
        'burst_allowance': 20
    },
    'othoba': {
        'requests_per_minute': 100,
        'requests_per_hour': 1500,
        'concurrent_requests': 3,
        'burst_allowance': 15
    },
    'chaldal': {
        'requests_per_minute': 80,
        'requests_per_hour': 1000,
        'concurrent_requests': 3,
        'burst_allowance': 10
    }
}

class RateLimiter:
    """Token bucket rate limiter using Redis."""
    
    def __init__(self, redis_client, marketplace):
        self.redis = redis_client
        self.marketplace = marketplace
        self.config = RATE_LIMITS.get(marketplace, {})
    
    def acquire(self, tokens=1, timeout=30):
        """
        Acquire tokens from the bucket.
        
        Returns True if tokens acquired, False if rate limited.
        """
        bucket_key = f"rate_limit:{self.marketplace}:bucket"
        last_update_key = f"rate_limit:{self.marketplace}:last_update"
        
        pipe = self.redis.pipeline()
        
        # Get current state
        pipe.get(bucket_key)
        pipe.get(last_update_key)
        
        current_tokens, last_update = pipe.execute()
        
        current_tokens = float(current_tokens) if current_tokens else self.config.get('requests_per_minute', 60)
        last_update = float(last_update) if last_update else time.time()
        
        # Calculate token replenishment
        now = time.time()
        elapsed = now - last_update
        rate = self.config.get('requests_per_minute', 60) / 60.0  # per second
        
        new_tokens = min(
            current_tokens + elapsed * rate,
            self.config.get('requests_per_minute', 60)
        )
        
        # Check if we have enough tokens
        if new_tokens >= tokens:
            new_tokens -= tokens
            pipe.set(bucket_key, new_tokens)
            pipe.set(last_update_key, now)
            pipe.execute()
            return True
        else:
            # Not enough tokens, update state and return False
            pipe.set(bucket_key, new_tokens)
            pipe.set(last_update_key, now)
            pipe.execute()
            return False
    
    def get_wait_time(self, tokens=1):
        """Get estimated wait time until tokens are available."""
        rate = self.config.get('requests_per_minute', 60) / 60.0
        return tokens / rate
```

---

## 5. Error Handling and Recovery

### 5.1 Error Classification

| Error Type | Retry Strategy | Alert Level | Example |
|------------|----------------|-------------|---------|
| Network Timeout | Immediate retry (3x) | Warning | Connection timeout |
| Rate Limited | Exponential backoff | Info | HTTP 429 |
| Server Error | Delayed retry (5x) | Error | HTTP 5xx |
| Authentication | No retry, alert | Critical | HTTP 401/403 |
| Data Validation | No retry, log | Warning | Invalid response format |
| Not Found | No retry | Info | HTTP 404 |

### 5.2 Dead Letter Queue

```python
# services/dead_letter_queue.py

class DeadLetterQueue(models.Model):
    _name = 'polling.dlq'
    _description = 'Polling Dead Letter Queue'
    
    marketplace = fields.Char(string='Marketplace', required=True)
    task_type = fields.Char(string='Task Type', required=True)
    payload = fields.Text(string='Payload (JSON)')
    error_message = fields.Text(string='Error Message')
    retry_count = fields.Integer(string='Retry Count', default=0)
    max_retries = fields.Integer(string='Max Retries', default=5)
    
    state = fields.Selection([
        ('pending', 'Pending Retry'),
        ('failed', 'Failed Permanently'),
        ('recovered', 'Recovered')
    ], default='pending')
    
    created_at = fields.Datetime(string='Created At', default=fields.Datetime.now)
    last_retry_at = fields.Datetime(string='Last Retry At')
    
    def retry_failed_tasks(self):
        """Retry tasks from DLQ."""
        pending = self.search([
            ('state', '=', 'pending'),
            ('retry_count', '<', self.max_retries)
        ])
        
        for task in pending:
            try:
                # Attempt retry based on task type
                handler = self._get_handler(task.task_type)
                handler(task)
                
                task.state = 'recovered'
                
            except Exception as e:
                task.retry_count += 1
                task.last_retry_at = datetime.now()
                task.error_message = str(e)
                
                if task.retry_count >= task.max_retries:
                    task.state = 'failed'
                    # Send alert for manual intervention
                    self._send_alert(task)
```

---

## 6. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
