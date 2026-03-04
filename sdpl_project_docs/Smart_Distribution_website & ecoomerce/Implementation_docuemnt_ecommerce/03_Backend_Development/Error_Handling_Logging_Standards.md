# Error Handling and Logging Standards

**Document ID:** SD-BE-020  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Error Handling Principles](#2-error-handling-principles)
3. [Exception Hierarchy](#3-exception-hierarchy)
4. [Logging Standards](#4-logging-standards)
5. [Error Response Format](#5-error-response-format)
6. [API Error Handling](#6-api-error-handling)
7. [Background Job Errors](#7-background-job-errors)
8. [Alerting and Monitoring](#8-alerting-and-monitoring)
9. [Debugging Guidelines](#9-debugging-guidelines)

---

## 1. Introduction

This document establishes standards for error handling and logging across the Smart Distribution E-Commerce platform.

### 1.1 Goals

- Consistent error handling across all modules
- Comprehensive logging for debugging
- Clear error messages for users
- Proactive alerting for critical issues

---

## 2. Error Handling Principles

### 2.1 Core Principles

1. **Fail Fast**: Detect and report errors as early as possible
2. **Fail Safe**: Graceful degradation when errors occur
3. **Be Specific**: Use specific exception types
4. **Log Context**: Include relevant context in logs
5. **Don't Expose Internals**: Sanitize error messages for users

### 2.2 Exception Handling Pattern

```python
# Good: Specific exception handling
from odoo.exceptions import ValidationError, UserError, AccessError

def process_order(self):
    try:
        self._validate_stock()
        self._process_payment()
    except ValidationError as e:
        # Business validation failed
        _logger.warning(f'Order validation failed: {e}')
        raise UserError(f'Cannot process order: {e}')
    except PaymentError as e:
        # Payment gateway error
        _logger.error(f'Payment failed: {e}', exc_info=True)
        raise UserError('Payment processing failed. Please try again.')
    except Exception as e:
        # Unexpected error
        _logger.exception('Unexpected error processing order')
        raise UserError('An error occurred. Our team has been notified.')
```

---

## 3. Exception Hierarchy

### 3.1 Odoo Exceptions

```python
from odoo.exceptions import (
    ValidationError,   # Business logic validation
    UserError,         # User-facing errors
    AccessError,       # Permission errors
    RedirectWarning,   # Redirect with warning
    except_orm,        # Base ORM exception
)
```

### 3.2 Custom Exceptions

```python
# utils/exceptions.py
class PaymentError(Exception):
    """Payment processing error"""
    pass

class SyncError(Exception):
    """Synchronization error"""
    def __init__(self, message, platform=None):
        super().__init__(message)
        self.platform = platform

class CourierError(Exception):
    """Courier integration error"""
    pass

class InventorySyncError(Exception):
    """Inventory sync error"""
    pass
```

### 3.3 Exception Usage Guidelines

| Exception | Use When | Don't Use For |
|-----------|----------|---------------|
| ValidationError | Business rule violation | System errors |
| UserError | Invalid user input | Internal errors |
| AccessError | Permission denied | Validation |
| PaymentError | Payment gateway issues | Validation |
| SyncError | API sync failures | User input |

---

## 4. Logging Standards

### 4.1 Logger Configuration

```python
import logging

# Get logger for module
_logger = logging.getLogger(__name__)

# Log levels usage:
# DEBUG: Detailed information for debugging
# INFO: General information
# WARNING: Something unexpected but not an error
# ERROR: Error that didn't stop execution
# CRITICAL: Serious error, execution may stop
```

### 4.2 Logging Patterns

```python
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_confirm(self):
        """Confirm order with logging"""
        _logger.info(f'Confirming order {self.name} (ID: {self.id})')
        
        try:
            result = super().action_confirm()
            _logger.info(f'Order {self.name} confirmed successfully')
            return result
            
        except Exception as e:
            _logger.exception(f'Failed to confirm order {self.name}')
            raise
    
    def process_payment(self):
        """Process payment with detailed logging"""
        _logger.debug(f'Starting payment for order {self.name}')
        _logger.debug(f'Amount: {self.amount_total}, Method: {self.payment_method}')
        
        try:
            transaction = self._create_transaction()
            _logger.info(f'Payment transaction created: {transaction.reference}')
            
            result = transaction.process()
            _logger.info(f'Payment processed: {result}')
            
            return result
            
        except PaymentError as e:
            _logger.error(
                f'Payment failed for order {self.name}: {e}',
                extra={
                    'order_id': self.id,
                    'amount': self.amount_total,
                    'method': self.payment_method,
                }
            )
            raise
```

### 4.3 Structured Logging

```python
import json
import logging

class StructuredLogFormatter(logging.Formatter):
    """JSON formatter for structured logging"""
    
    def format(self, record):
        log_data = {
            'timestamp': self.formatTime(record),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno,
        }
        
        # Add extra fields
        if hasattr(record, 'order_id'):
            log_data['order_id'] = record.order_id
        if hasattr(record, 'user_id'):
            log_data['user_id'] = record.user_id
        
        # Add exception info
        if record.exc_info:
            log_data['exception'] = self.formatException(record.exc_info)
        
        return json.dumps(log_data)

# Configure handler with structured formatter
handler = logging.StreamHandler()
handler.setFormatter(StructuredLogFormatter())
_logger.addHandler(handler)
```

---

## 5. Error Response Format

### 5.1 API Error Format

```python
def error_response(message, code=None, status=400, details=None):
    """Standard error response format"""
    response = {
        'success': False,
        'error': {
            'message': message,
            'code': code or 'ERROR',
        }
    }
    
    if details:
        response['error']['details'] = details
    
    return request.make_json_response(response, status=status)


# Usage examples:
# Validation error
error_response('Invalid email format', 'VALIDATION_ERROR', 400)

# Not found
error_response('Product not found', 'NOT_FOUND', 404)

# Authentication
error_response('Authentication required', 'UNAUTHORIZED', 401)

# Permission
error_response('Access denied', 'FORBIDDEN', 403)
```

### 5.2 Error Codes

```python
class ErrorCodes:
    """Standard error codes"""
    
    # Validation errors (400)
    VALIDATION_ERROR = 'VALIDATION_ERROR'
    INVALID_FORMAT = 'INVALID_FORMAT'
    REQUIRED_FIELD = 'REQUIRED_FIELD'
    DUPLICATE_ENTRY = 'DUPLICATE_ENTRY'
    
    # Authentication errors (401)
    UNAUTHORIZED = 'UNAUTHORIZED'
    INVALID_TOKEN = 'INVALID_TOKEN'
    TOKEN_EXPIRED = 'TOKEN_EXPIRED'
    
    # Permission errors (403)
    FORBIDDEN = 'FORBIDDEN'
    INSUFFICIENT_PERMISSIONS = 'INSUFFICIENT_PERMISSIONS'
    
    # Not found errors (404)
    NOT_FOUND = 'NOT_FOUND'
    PRODUCT_NOT_FOUND = 'PRODUCT_NOT_FOUND'
    ORDER_NOT_FOUND = 'ORDER_NOT_FOUND'
    
    # Conflict errors (409)
    CONFLICT = 'CONFLICT'
    OUTDATED_VERSION = 'OUTDATED_VERSION'
    
    # Server errors (500)
    INTERNAL_ERROR = 'INTERNAL_ERROR'
    DATABASE_ERROR = 'DATABASE_ERROR'
    EXTERNAL_SERVICE_ERROR = 'EXTERNAL_SERVICE_ERROR'
```

---

## 6. API Error Handling

### 6.1 Controller Error Handling

```python
class APIController(http.Controller):
    """Base API controller with error handling"""
    
    @http.route('/api/v1/orders', type='json', auth='user')
    def create_order(self, **kwargs):
        try:
            data = request.jsonrequest
            order = self._create_order(data)
            return {'success': True, 'data': {'order_id': order.id}}
            
        except ValidationError as e:
            _logger.warning(f'Order validation failed: {e}')
            return error_response(str(e), ErrorCodes.VALIDATION_ERROR, 400)
            
        except AccessError as e:
            _logger.warning(f'Access denied: {e}')
            return error_response('Access denied', ErrorCodes.FORBIDDEN, 403)
            
        except Exception as e:
            _logger.exception('Unexpected error creating order')
            return error_response(
                'An error occurred. Please try again.',
                ErrorCodes.INTERNAL_ERROR,
                500
            )
```

### 6.2 Decorator Pattern

```python
def handle_errors(func):
    """Decorator for consistent error handling"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValidationError as e:
            return error_response(str(e), ErrorCodes.VALIDATION_ERROR, 400)
        except AccessError as e:
            return error_response('Access denied', ErrorCodes.FORBIDDEN, 403)
        except Exception as e:
            _logger.exception(f'Error in {func.__name__}')
            return error_response(
                'Internal server error',
                ErrorCodes.INTERNAL_ERROR,
                500
            )
    return wrapper


# Usage
class ProductController(http.Controller):
    @http.route('/api/v1/products', type='json', auth='public')
    @handle_errors
    def list_products(self, **kwargs):
        products = self._get_products()
        return {'success': True, 'data': products}
```

---

## 7. Background Job Errors

### 7.1 Celery Task Error Handling

```python
@shared_task(bind=True, max_retries=3)
def sync_marketplace_orders(self, marketplace_id):
    """Sync orders with comprehensive error handling"""
    try:
        marketplace = get_marketplace(marketplace_id)
        orders = marketplace.sync_orders()
        
        return {
            'status': 'success',
            'orders_synced': len(orders),
        }
        
    except SyncError as e:
        # Log sync error
        _logger.error(
            f'Sync failed for marketplace {marketplace_id}: {e}',
            extra={'marketplace_id': marketplace_id, 'platform': e.platform}
        )
        
        # Retry with backoff
        retry_count = self.request.retries
        countdown = 60 * (2 ** retry_count)  # 1min, 2min, 4min
        
        raise self.retry(exc=e, countdown=countdown)
        
    except Exception as e:
        # Unexpected error
        _logger.exception(f'Unexpected error syncing marketplace {marketplace_id}')
        
        # Alert on critical error
        if self.request.retries >= self.max_retries:
            alert_ops_team(
                'Marketplace sync failed',
                f'Marketplace ID: {marketplace_id}\nError: {e}'
            )
        
        raise
```

### 7.2 Dead Letter Queue

```python
@shared_task
def process_failed_task(task_id, original_task, error_info):
    """Process tasks that failed after all retries"""
    _logger.critical(f'Task {task_id} moved to DLQ')
    
    # Store for manual review
    create_failed_task_record(
        task_id=task_id,
        task_data=original_task,
        error=error_info,
        timestamp=datetime.now(),
    )
    
    # Alert if critical
    if original_task.get('critical'):
        send_alert('Critical task failed', error_info)
```

---

## 8. Alerting and Monitoring

### 8.1 Error Alert Service

```python
class ErrorAlertService:
    """Service for sending error alerts"""
    
    CRITICAL_ERRORS = [
        'payment_gateway_down',
        'database_connection_failed',
        'sync_failure_all_platforms',
    ]
    
    def send_alert(self, level, title, message, context=None):
        """Send alert through configured channels"""
        alert = {
            'level': level,  # critical, warning, info
            'title': title,
            'message': message,
            'context': context or {},
            'timestamp': datetime.now(),
        }
        
        if level == 'critical':
            self._send_email_alert(alert)
            self._send_sms_alert(alert)
            self._send_slack_alert(alert)
        elif level == 'warning':
            self._send_email_alert(alert)
            self._send_slack_alert(alert)
        else:
            self._send_slack_alert(alert)
    
    def _send_email_alert(self, alert):
        """Send email alert"""
        template = self.env.ref('sd_ecommerce_website.email_error_alert')
        template.send_mail(
            0,  # No specific record
            email_values={
                'subject': f"[{alert['level'].upper()}] {alert['title']}",
                'body': alert['message'],
            }
        )
```

### 8.2 Error Metrics

```python
class ErrorMetrics:
    """Track error metrics"""
    
    def record_error(self, error_type, module=None):
        """Record error occurrence"""
        metric = {
            'timestamp': datetime.now(),
            'type': error_type,
            'module': module,
        }
        
        # Store in time-series database
        store_metric(metric)
    
    def get_error_rate(self, time_window='1h'):
        """Get error rate for time window"""
        # Implementation
        pass
    
    def get_top_errors(self, limit=10):
        """Get most frequent errors"""
        # Implementation
        pass
```

---

## 9. Debugging Guidelines

### 9.1 Debug Logging

```python
# Enable debug logging for specific module
import logging
logging.getLogger('odoo.addons.sd_ecommerce_website').setLevel(logging.DEBUG)

# Log detailed information
def complex_operation(self):
    _logger.debug(f'Input: {self.input_data}')
    _logger.debug(f'Context: {self.env.context}')
    
    result = self._process()
    
    _logger.debug(f'Result: {result}')
    return result
```

### 9.2 Trace Context

```python
import uuid

class TracedOperation:
    """Operation with trace context"""
    
    def __init__(self):
        self.trace_id = str(uuid.uuid4())
    
    def execute(self):
        """Execute with trace context"""
        _logger.info(f'[{self.trace_id}] Starting operation')
        
        try:
            result = self._do_work()
            _logger.info(f'[{self.trace_id}] Operation completed')
            return result
        except Exception as e:
            _logger.exception(f'[{self.trace_id}] Operation failed')
            raise
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of Error Handling and Logging Standards Document*
