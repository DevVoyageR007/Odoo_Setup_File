# Integration Error Handling Guide

**Document ID:** INT-006  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document provides comprehensive error handling strategies for all integration points in the Smart Distribution E-Commerce platform, including marketplaces, payment gateways, and logistics providers.

---

## 2. Error Classification

### 2.1 Error Categories

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       ERROR CLASSIFICATION HIERARCHY                         │
└─────────────────────────────────────────────────────────────────────────────┘

Integration Errors
├── Network Errors
│   ├── Connection Timeout
│   ├── Read Timeout
│   ├── DNS Resolution Failure
│   ├── SSL/TLS Handshake Failure
│   └── Connection Reset
│
├── HTTP Errors
│   ├── 4xx Client Errors
│   │   ├── 400 Bad Request
│   │   ├── 401 Unauthorized
│   │   ├── 403 Forbidden
│   │   ├── 404 Not Found
│   │   ├── 409 Conflict
│   │   ├── 422 Unprocessable Entity
│   │   └── 429 Too Many Requests
│   └── 5xx Server Errors
│       ├── 500 Internal Server Error
│       ├── 502 Bad Gateway
│       ├── 503 Service Unavailable
│       └── 504 Gateway Timeout
│
├── Application Errors
│   ├── Data Validation Errors
│   ├── Schema Mismatch
│   ├── Missing Required Fields
│   ├── Invalid Data Format
│   └── Business Logic Violations
│
├── Authentication Errors
│   ├── Invalid Credentials
│   ├── Expired Token
│   ├── Insufficient Permissions
│   └── IP Whitelist Rejection
│
└── Rate Limiting Errors
    ├── Quota Exceeded
    ├── Burst Limit Exceeded
    └── Throttling Applied
```

### 2.2 Error Severity Matrix

| Error Type | Severity | Auto-Retry | Alert | Example |
|------------|----------|------------|-------|---------|
| Connection Timeout | Medium | Yes (3x) | No | Network hiccup |
| Read Timeout | High | Yes (5x) | Yes | Slow response |
| 400 Bad Request | Critical | No | Yes | Invalid payload |
| 401 Unauthorized | Critical | No | Immediate | Token expired |
| 404 Not Found | High | No | Yes | Resource missing |
| 429 Rate Limited | Low | Yes (backoff) | No | Throttled |
| 500 Server Error | Medium | Yes (5x) | Yes | Provider error |
| 503 Service Unavailable | Medium | Yes (exponential) | Yes | Maintenance |
| Data Validation | High | No | Yes | Schema mismatch |

---

## 3. Error Handling Patterns

### 3.1 Retry Pattern with Exponential Backoff

```python
# error_handling/retry_handler.py

import time
import random
import logging
from functools import wraps
from typing import Type, Tuple, Optional, Callable

logger = logging.getLogger(__name__)

class RetryConfig:
    """Configuration for retry behavior."""
    
    def __init__(
        self,
        max_retries: int = 3,
        base_delay: float = 1.0,
        max_delay: float = 60.0,
        exponential_base: float = 2.0,
        jitter: bool = True,
        retryable_exceptions: Tuple[Type[Exception], ...] = (Exception,),
        on_retry: Optional[Callable] = None
    ):
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.exponential_base = exponential_base
        self.jitter = jitter
        self.retryable_exceptions = retryable_exceptions
        self.on_retry = on_retry

def with_retry(config: RetryConfig = None):
    """Decorator for adding retry logic to functions."""
    if config is None:
        config = RetryConfig()
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(config.max_retries + 1):
                try:
                    return func(*args, **kwargs)
                    
                except config.retryable_exceptions as e:
                    last_exception = e
                    
                    if attempt == config.max_retries:
                        logger.error(
                            f"Max retries ({config.max_retries}) exceeded for {func.__name__}: {e}"
                        )
                        raise
                    
                    # Calculate delay
                    delay = min(
                        config.base_delay * (config.exponential_base ** attempt),
                        config.max_delay
                    )
                    
                    if config.jitter:
                        # Add randomness to prevent thundering herd
                        delay = delay * (0.5 + random.random())
                    
                    logger.warning(
                        f"Attempt {attempt + 1}/{config.max_retries + 1} failed for {func.__name__}: {e}. "
                        f"Retrying in {delay:.2f}s..."
                    )
                    
                    if config.on_retry:
                        config.on_retry(func.__name__, attempt + 1, config.max_retries, delay, e)
                    
                    time.sleep(delay)
            
            raise last_exception
        
        return wrapper
    return decorator

# Provider-specific retry configurations
RETRY_CONFIGS = {
    'rokomari': RetryConfig(
        max_retries=3,
        base_delay=2.0,
        max_delay=30.0,
        retryable_exceptions=(ConnectionError, TimeoutError, requests.HTTPError)
    ),
    'foodpanda': RetryConfig(
        max_retries=5,
        base_delay=1.0,
        max_delay=60.0,
        retryable_exceptions=(ConnectionError, TimeoutError)
    ),
    'bkash': RetryConfig(
        max_retries=3,
        base_delay=3.0,
        max_delay=30.0,
        retryable_exceptions=(ConnectionError, TimeoutError)
    ),
    'pathao': RetryConfig(
        max_retries=5,
        base_delay=1.0,
        max_delay=60.0,
        retryable_exceptions=(ConnectionError, TimeoutError)
    ),
    'default': RetryConfig(
        max_retries=3,
        base_delay=2.0,
        max_delay=60.0
    )
}

# Usage example
class MarketplaceClient:
    """Generic marketplace client with retry support."""
    
    def __init__(self, marketplace_code):
        self.marketplace = marketplace_code
        self.retry_config = RETRY_CONFIGS.get(marketplace_code, RETRY_CONFIGS['default'])
    
    @with_retry(RETRY_CONFIGS['rokomari'])
    def fetch_orders(self, since=None):
        """Fetch orders with automatic retry."""
        response = requests.get(
            f"{self.base_url}/orders",
            params={'since': since},
            timeout=30
        )
        response.raise_for_status()
        return response.json()
```

### 3.2 Circuit Breaker Pattern

```python
# error_handling/circuit_breaker.py

import time
import threading
from enum import Enum
from datetime import datetime, timedelta
from typing import Optional, Callable
import logging

logger = logging.getLogger(__name__)

class CircuitState(Enum):
    CLOSED = "closed"       # Normal operation
    OPEN = "open"          # Failing fast
    HALF_OPEN = "half_open"  # Testing recovery

class CircuitBreaker:
    """Circuit breaker for protecting external service calls."""
    
    def __init__(
        self,
        name: str,
        failure_threshold: int = 5,
        recovery_timeout: int = 60,
        half_open_max_calls: int = 3,
        expected_exception: type = Exception
    ):
        self.name = name
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.half_open_max_calls = half_open_max_calls
        self.expected_exception = expected_exception
        
        self._state = CircuitState.CLOSED
        self._failure_count = 0
        self._success_count = 0
        self._last_failure_time: Optional[datetime] = None
        self._half_open_calls = 0
        self._lock = threading.Lock()
    
    @property
    def state(self) -> CircuitState:
        """Get current circuit state."""
        with self._lock:
            if self._state == CircuitState.OPEN:
                if self._should_attempt_reset():
                    self._state = CircuitState.HALF_OPEN
                    self._half_open_calls = 0
                    logger.info(f"Circuit {self.name}: Moving to HALF_OPEN")
            return self._state
    
    def _should_attempt_reset(self) -> bool:
        """Check if recovery timeout has passed."""
        if not self._last_failure_time:
            return True
        return datetime.now() - self._last_failure_time > timedelta(
            seconds=self.recovery_timeout
        )
    
    def call(self, func: Callable, *args, **kwargs):
        """Execute function with circuit breaker protection."""
        current_state = self.state
        
        if current_state == CircuitState.OPEN:
            raise CircuitBreakerOpenException(
                f"Circuit {self.name} is OPEN"
            )
        
        if current_state == CircuitState.HALF_OPEN:
            with self._lock:
                if self._half_open_calls >= self.half_open_max_calls:
                    raise CircuitBreakerOpenException(
                        f"Circuit {self.name} HALF_OPEN limit reached"
                    )
                self._half_open_calls += 1
        
        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
            
        except self.expected_exception as e:
            self._on_failure()
            raise
    
    def _on_success(self):
        """Handle successful call."""
        with self._lock:
            if self._state == CircuitState.HALF_OPEN:
                self._success_count += 1
                if self._success_count >= self.half_open_max_calls:
                    self._reset()
                    logger.info(f"Circuit {self.name}: CLOSED (recovered)")
            else:
                self._failure_count = max(0, self._failure_count - 1)
    
    def _on_failure(self):
        """Handle failed call."""
        with self._lock:
            self._failure_count += 1
            self._last_failure_time = datetime.now()
            
            if self._failure_count >= self.failure_threshold:
                self._state = CircuitState.OPEN
                logger.error(
                    f"Circuit {self.name}: OPENED after {self._failure_count} failures"
                )
    
    def _reset(self):
        """Reset circuit to closed state."""
        self._state = CircuitState.CLOSED
        self._failure_count = 0
        self._success_count = 0
        self._half_open_calls = 0
        self._last_failure_time = None
    
    def force_open(self):
        """Manually open the circuit."""
        with self._lock:
            self._state = CircuitState.OPEN
            self._last_failure_time = datetime.now()
            logger.warning(f"Circuit {self.name}: Manually OPENED")
    
    def force_close(self):
        """Manually close the circuit."""
        with self._lock:
            self._reset()
            logger.warning(f"Circuit {self.name}: Manually CLOSED")

class CircuitBreakerOpenException(Exception):
    """Exception raised when circuit breaker is open."""
    pass

# Circuit breaker registry
class CircuitBreakerRegistry:
    """Registry for managing circuit breakers."""
    
    _breakers: dict = {}
    _lock = threading.Lock()
    
    @classmethod
    def get(cls, name: str) -> CircuitBreaker:
        """Get or create circuit breaker."""
        with cls._lock:
            if name not in cls._breakers:
                cls._breakers[name] = CircuitBreaker(
                    name=name,
                    failure_threshold=5,
                    recovery_timeout=60
                )
            return cls._breakers[name]
    
    @classmethod
    def get_status(cls) -> dict:
        """Get status of all circuit breakers."""
        return {
            name: {
                'state': breaker.state.value,
                'failure_count': breaker._failure_count,
                'last_failure': breaker._last_failure_time.isoformat() if breaker._last_failure_time else None
            }
            for name, breaker in cls._breakers.items()
        }

# Usage example
class PaymentGatewayClient:
    """Payment gateway client with circuit breaker."""
    
    def __init__(self, gateway_name):
        self.gateway = gateway_name
        self.circuit_breaker = CircuitBreakerRegistry.get(f"payment:{gateway_name}")
    
    def create_payment(self, amount, currency, order_id):
        """Create payment with circuit breaker protection."""
        return self.circuit_breaker.call(
            self._create_payment_internal,
            amount, currency, order_id
        )
    
    def _create_payment_internal(self, amount, currency, order_id):
        """Internal payment creation."""
        # Actual API call
        pass
```

### 3.3 Dead Letter Queue (DLQ)

```python
# error_handling/dead_letter_queue.py

from odoo import models, fields, api
from datetime import datetime
import json
import logging

logger = logging.getLogger(__name__)

class DeadLetterQueue(models.Model):
    _name = 'integration.dlq'
    _description = 'Integration Dead Letter Queue'
    _order = 'failed_at desc'
    
    # Identification
    name = fields.Char(string='Reference', required=True, index=True)
    integration_type = fields.Selection([
        ('marketplace', 'Marketplace'),
        ('payment', 'Payment Gateway'),
        ('logistics', 'Logistics'),
        ('webhook', 'Webhook'),
        ('other', 'Other')
    ], required=True, index=True)
    
    provider = fields.Char(string='Provider', required=True, index=True)
    operation = fields.Char(string='Operation', required=True)
    
    # Request data
    request_payload = fields.Text(string='Request Payload')
    request_headers = fields.Text(string='Request Headers')
    
    # Error details
    error_type = fields.Selection([
        ('network', 'Network Error'),
        ('timeout', 'Timeout'),
        ('http_4xx', 'HTTP 4xx Client Error'),
        ('http_5xx', 'HTTP 5xx Server Error'),
        ('validation', 'Validation Error'),
        ('authentication', 'Authentication Error'),
        ('rate_limit', 'Rate Limit'),
        ('business_logic', 'Business Logic Error'),
        ('unknown', 'Unknown Error')
    ], required=True)
    
    error_message = fields.Text(string='Error Message')
    error_code = fields.Char(string='Error Code')
    stack_trace = fields.Text(string='Stack Trace')
    
    # Retry tracking
    retry_count = fields.Integer(string='Retry Count', default=0)
    max_retries = fields.Integer(string='Max Retries', default=5)
    
    # Status
    status = fields.Selection([
        ('pending', 'Pending Retry'),
        ('retrying', 'Retrying'),
        ('failed', 'Failed Permanently'),
        ('resolved', 'Resolved'),
        ('discarded', 'Discarded')
    ], default='pending', index=True)
    
    # Timestamps
    failed_at = fields.Datetime(string='Failed At', default=fields.Datetime.now, index=True)
    last_retry_at = fields.Datetime(string='Last Retry At')
    resolved_at = fields.Datetime(string:'Resolved At')
    
    # Resolution
    resolution_notes = fields.Text(string='Resolution Notes')
    resolved_by = fields.Many2one('res.users', string='Resolved By')
    
    @api.model
    def add_to_dlq(self, integration_type, provider, operation,
                   request_payload, exception, max_retries=5):
        """Add failed operation to DLQ."""
        
        error_type = self._classify_error(exception)
        
        dlq_entry = self.create({
            'name': f"{provider}:{operation}:{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'integration_type': integration_type,
            'provider': provider,
            'operation': operation,
            'request_payload': json.dumps(request_payload, default=str) if request_payload else None,
            'error_type': error_type,
            'error_message': str(exception),
            'error_code': getattr(exception, 'code', None),
            'stack_trace': getattr(exception, '__traceback__', None),
            'max_retries': max_retries
        })
        
        logger.warning(f"Added to DLQ: {dlq_entry.name}")
        
        # Send alert if critical
        if error_type in ['authentication', 'http_5xx']:
            self._send_alert(dlq_entry)
        
        return dlq_entry
    
    def _classify_error(self, exception):
        """Classify error type."""
        error_name = type(exception).__name__
        
        if 'Timeout' in error_name or 'timeout' in str(exception).lower():
            return 'timeout'
        elif 'Connection' in error_name:
            return 'network'
        elif 'Auth' in error_name or '401' in str(exception):
            return 'authentication'
        elif 'RateLimit' in error_name or '429' in str(exception):
            return 'rate_limit'
        elif 'Validation' in error_name or '422' in str(exception):
            return 'validation'
        elif '404' in str(exception) or 'NotFound' in error_name:
            return 'http_4xx'
        elif '500' in str(exception) or '502' in str(exception) or '503' in str(exception):
            return 'http_5xx'
        else:
            return 'unknown'
    
    def retry_operation(self):
        """Retry the failed operation."""
        self.ensure_one()
        
        if self.status not in ['pending', 'retrying']:
            return {'status': 'error', 'message': 'Cannot retry this entry'}
        
        if self.retry_count >= self.max_retries:
            self.status = 'failed'
            return {'status': 'error', 'message': 'Max retries exceeded'}
        
        self.status = 'retrying'
        self.retry_count += 1
        self.last_retry_at = datetime.now()
        
        try:
            # Get appropriate handler
            handler = self._get_retry_handler()
            result = handler(self)
            
            # Success!
            self.status = 'resolved'
            self.resolved_at = datetime.now()
            self.resolution_notes = f"Retry successful on attempt {self.retry_count}"
            
            return {'status': 'success', 'result': result}
            
        except Exception as e:
            self.error_message = f"Retry {self.retry_count} failed: {str(e)}"
            
            if self.retry_count >= self.max_retries:
                self.status = 'failed'
                self._send_alert(self, is_final=True)
            else:
                self.status = 'pending'
            
            return {'status': 'error', 'message': str(e)}
    
    def _get_retry_handler(self):
        """Get the appropriate retry handler based on operation."""
        handlers = {
            'marketplace': self.env['marketplace.retry.handler'],
            'payment': self.env['payment.retry.handler'],
            'logistics': self.env['logistics.retry.handler'],
            'webhook': self.env['webhook.retry.handler']
        }
        return handlers.get(self.integration_type)
    
    def _send_alert(self, entry, is_final=False):
        """Send alert for DLQ entry."""
        severity = 'critical' if is_final else 'warning'
        
        self.env['notification.service'].send_alert(
            type='dlq_entry',
            severity=severity,
            message=f"DLQ Entry {entry.name}: {entry.error_message}",
            data={
                'dlq_id': entry.id,
                'provider': entry.provider,
                'operation': entry.operation,
                'retry_count': entry.retry_count
            }
        )
    
    @api.model
    def auto_retry_pending(self):
        """Auto-retry pending entries (scheduled job)."""
        pending = self.search([
            ('status', '=', 'pending'),
            ('retry_count', '<', self.max_retries),
            ('error_type', 'in', ['network', 'timeout', 'rate_limit', 'http_5xx'])
        ], limit=50)
        
        results = {'success': 0, 'failed': 0}
        
        for entry in pending:
            result = entry.retry_operation()
            if result['status'] == 'success':
                results['success'] += 1
            else:
                results['failed'] += 1
        
        return results
```

---

## 4. HTTP Error Handling

### 4.1 HTTP Client with Error Handling

```python
# error_handling/http_client.py

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import logging

logger = logging.getLogger(__name__)

class IntegrationHTTPClient:
    """HTTP client with comprehensive error handling."""
    
    def __init__(self, provider_name, config=None):
        self.provider = provider_name
        self.config = config or {}
        
        self.session = requests.Session()
        
        # Configure retries at transport level
        retry_strategy = Retry(
            total=0,  # We'll handle retries manually
            status_forcelist=None,
            allowed_methods=None
        )
        
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=10,
            pool_maxsize=10
        )
        
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
    
    def request(self, method, url, **kwargs):
        """Make HTTP request with error handling."""
        
        # Set default timeout
        kwargs.setdefault('timeout', self.config.get('timeout', 30))
        
        try:
            response = self.session.request(method, url, **kwargs)
            
            # Handle different status codes
            if response.status_code == 200:
                return response
                
            elif response.status_code == 201:
                return response
                
            elif response.status_code == 204:
                return response
                
            elif response.status_code == 400:
                raise BadRequestError(
                    f"Bad request to {self.provider}: {response.text}",
                    response=response
                )
                
            elif response.status_code == 401:
                raise AuthenticationError(
                    f"Authentication failed for {self.provider}",
                    response=response
                )
                
            elif response.status_code == 403:
                raise PermissionError(
                    f"Permission denied for {self.provider}",
                    response=response
                )
                
            elif response.status_code == 404:
                raise NotFoundError(
                    f"Resource not found at {self.provider}",
                    response=response
                )
                
            elif response.status_code == 409:
                raise ConflictError(
                    f"Conflict at {self.provider}: {response.text}",
                    response=response
                )
                
            elif response.status_code == 422:
                raise ValidationError(
                    f"Validation failed at {self.provider}: {response.text}",
                    response=response
                )
                
            elif response.status_code == 429:
                retry_after = int(response.headers.get('Retry-After', 60))
                raise RateLimitError(
                    f"Rate limited by {self.provider}. Retry after {retry_after}s",
                    retry_after=retry_after,
                    response=response
                )
                
            elif 500 <= response.status_code < 600:
                raise ServerError(
                    f"Server error at {self.provider}: {response.status_code}",
                    status_code=response.status_code,
                    response=response
                )
                
            else:
                raise IntegrationError(
                    f"Unexpected status {response.status_code} from {self.provider}",
                    response=response
                )
                
        except requests.exceptions.Timeout as e:
            raise TimeoutError(
                f"Request to {self.provider} timed out after {kwargs['timeout']}s",
                original_error=e
            )
            
        except requests.exceptions.ConnectionError as e:
            raise ConnectionError(
                f"Connection error to {self.provider}: {str(e)}",
                original_error=e
            )
            
        except requests.exceptions.RequestException as e:
            raise IntegrationError(
                f"Request to {self.provider} failed: {str(e)}",
                original_error=e
            )

# Custom exception classes
class IntegrationError(Exception):
    """Base class for integration errors."""
    
    def __init__(self, message, response=None, original_error=None):
        super().__init__(message)
        self.response = response
        self.original_error = original_error
        self.code = self.__class__.__name__

class BadRequestError(IntegrationError):
    """400 Bad Request."""
    pass

class AuthenticationError(IntegrationError):
    """401 Unauthorized."""
    pass

class PermissionError(IntegrationError):
    """403 Forbidden."""
    pass

class NotFoundError(IntegrationError):
    """404 Not Found."""
    pass

class ConflictError(IntegrationError):
    """409 Conflict."""
    pass

class ValidationError(IntegrationError):
    """422 Unprocessable Entity."""
    pass

class RateLimitError(IntegrationError):
    """429 Too Many Requests."""
    
    def __init__(self, message, retry_after=60, **kwargs):
        super().__init__(message, **kwargs)
        self.retry_after = retry_after

class ServerError(IntegrationError):
    """5xx Server Error."""
    
    def __init__(self, message, status_code=500, **kwargs):
        super().__init__(message, **kwargs)
        self.status_code = status_code

class TimeoutError(IntegrationError):
    """Request timeout."""
    pass

class ConnectionError(IntegrationError):
    """Connection error."""
    pass
```

---

## 5. Monitoring and Alerting

### 5.1 Error Metrics

```python
# error_handling/metrics.py

from prometheus_client import Counter, Histogram, Gauge

# Error counters
integration_errors_total = Counter(
    'integration_errors_total',
    'Total integration errors by provider and type',
    ['provider', 'operation', 'error_type']
)

# Retry metrics
retry_attempts_total = Counter(
    'retry_attempts_total',
    'Total retry attempts by provider',
    ['provider', 'attempt_number']
)

retry_success_total = Counter(
    'retry_success_total',
    'Successful retries by provider',
    ['provider']
)

# Circuit breaker metrics
circuit_breaker_state = Gauge(
    'circuit_breaker_state',
    'Circuit breaker state (0=closed, 1=half-open, 2=open)',
    ['circuit_name']
)

circuit_breaker_failures = Counter(
    'circuit_breaker_failures_total',
    'Circuit breaker recorded failures',
    ['circuit_name']
)

# DLQ metrics
dlq_entries_total = Counter(
    'dlq_entries_total',
    'Total entries added to DLQ',
    ['provider', 'error_type']
)

dlq_entries_pending = Gauge(
    'dlq_entries_pending',
    'Current pending DLQ entries',
    ['provider']
)

# Response time histogram
integration_response_time = Histogram(
    'integration_response_time_seconds',
    'Integration response time',
    ['provider', 'operation'],
    buckets=[0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0, 30.0]
)
```

### 5.2 Alerting Rules

```yaml
# alerting_rules.yml

groups:
  - name: integration_alerts
    rules:
      # High error rate alert
      - alert: HighIntegrationErrorRate
        expr: |
          (
            sum(rate(integration_errors_total[5m])) by (provider)
            /
            sum(rate(integration_requests_total[5m])) by (provider)
          ) > 0.1
        for: 2m
        labels:
          severity: warning
        annotations:
          summary: "High error rate for {{ $labels.provider }}"
          description: "Error rate is {{ $value | humanizePercentage }} for {{ $labels.provider }}"
      
      # Circuit breaker opened
      - alert: CircuitBreakerOpen
        expr: circuit_breaker_state == 2
        for: 0m
        labels:
          severity: critical
        annotations:
          summary: "Circuit breaker opened for {{ $labels.circuit_name }}"
          description: "Circuit breaker {{ $labels.circuit_name }} is now OPEN"
      
      # DLQ backlog
      - alert: DLQBacklog
        expr: dlq_entries_pending > 100
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Large DLQ backlog for {{ $labels.provider }}"
          description: "{{ $value }} entries pending in DLQ for {{ $labels.provider }}"
      
      # Authentication failures
      - alert: IntegrationAuthenticationFailure
        expr: |
          increase(integration_errors_total{error_type="authentication"}[5m]) > 0
        for: 0m
        labels:
          severity: critical
        annotations:
          summary: "Authentication failure for {{ $labels.provider }}"
          description: "Check credentials for {{ $labels.provider }} integration"
```

---

## 6. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
