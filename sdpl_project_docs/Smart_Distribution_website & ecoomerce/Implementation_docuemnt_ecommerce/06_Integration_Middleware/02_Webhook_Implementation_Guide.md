# Webhook Implementation Guide

**Document ID:** INT-002  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce + Multi-Channel Integration  
**Status:** Draft  

---

## 1. Executive Summary

This document provides comprehensive implementation guidelines for webhook-based integrations in the Smart Distribution E-Commerce platform. Webhooks enable real-time, event-driven communication with external systems including Foodpanda, payment gateways, and logistics providers.

---

## 2. Webhook Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         WEBHOOK ARCHITECTURE                                 │
└─────────────────────────────────────────────────────────────────────────────┘

External System                             Smart Distribution Platform
(Foodpanda/Payment)                                 
       │                                                    │
       │ 1. Event Occurs (Order Created/Payment Success)    │
       │───────────────────────────────────────────────────>│
       │    POST /webhooks/{provider}/{event}               │
       │    Headers: Signature, Timestamp, Event-ID         │
       │                                                    │
       │                                         ┌──────────┴──────────┐
       │                                         │   Nginx Ingress     │
       │                                         │   (SSL/TLS Term.)   │
       │                                         └──────────┬──────────┘
       │                                                    │
       │                                         ┌──────────┴──────────┐
       │                                         │ Webhook Middleware  │
       │                                         │ ─────────────────── │
       │                                         │ • Signature Verify  │
       │                                         │ • Timestamp Check   │
       │                                         │ • Rate Limiting     │
       │                                         │ • IP Whitelist      │
       │                                         └──────────┬──────────┘
       │                                                    │
       │                                         ┌──────────┴──────────┐
       │                                         │   Redis Queue       │
       │                                         │   (Immediate Ack)   │
       │                                         └──────────┬──────────┘
       │                                                    │
       │ 2. Acknowledge Receipt                             │
       │<───────────────────────────────────────────────────│
       │    HTTP 200 OK { "status": "queued" }               │
       │                                                    │
       │                                         ┌──────────┴──────────┐
       │                                         │  Celery Worker      │
       │                                         │  (Async Processing) │
       │                                         │ ─────────────────── │
       │                                         │ • Payload Parse     │
       │                                         │ • Data Validation   │
       │                                         │ • Business Logic    │
       │                                         │ • Database Update   │
       │                                         └──────────┬──────────┘
       │                                                    │
       │ 3. Optional: Callback/Status Update                │
       │<───────────────────────────────────────────────────│
       │    (If required by provider)                       │
```

### 2.2 Webhook Event Types

| Provider | Event Type | Endpoint | Priority |
|----------|------------|----------|----------|
| Foodpanda | order.created | /webhooks/foodpanda/order | High |
| Foodpanda | order.cancelled | /webhooks/foodpanda/cancel | High |
| Foodpanda | order.status_update | /webhooks/foodpanda/status | Medium |
| bKash | payment.success | /webhooks/bkash/payment | Critical |
| bKash | payment.failed | /webhooks/bkash/payment | High |
| Nagad | payment.complete | /webhooks/nagad/payment | Critical |
| SSLCommerz | transaction.complete | /webhooks/sslcommerz/tx | Critical |
| Pathao | delivery.status | /webhooks/pathao/delivery | Medium |
| Redx | shipment.update | /webhooks/redx/shipment | Medium |

---

## 3. Webhook Security Implementation

### 3.1 Security Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                  WEBHOOK SECURITY LAYERS                         │
└─────────────────────────────────────────────────────────────────┘

Layer 1: Transport Security          Layer 2: Authentication
┌─────────────────────┐             ┌─────────────────────┐
│ • TLS 1.2+ Required │             │ • HMAC-SHA256       │
│ • Certificate Pin   │             │ • API Key + Secret  │
│ • HTTPS Only        │             │ • Timestamp Verify  │
└─────────────────────┘             └─────────────────────┘

Layer 3: Request Validation          Layer 4: Rate Limiting
┌─────────────────────┐             ┌─────────────────────┐
│ • Payload Schema    │             │ • Per-source limits │
│ • Size Limits       │             │ • Burst handling    │
│ • Replay Detection  │             │ • IP-based limits   │
└─────────────────────┘             └─────────────────────┘
```

### 3.2 HMAC Signature Verification

```python
# webhook/security.py

import hmac
import hashlib
import time
from datetime import datetime, timedelta

class WebhookSecurity:
    """Webhook security utilities."""
    
    @staticmethod
    def verify_signature(payload, signature, secret, algorithm='sha256'):
        """
        Verify webhook signature using constant-time comparison.
        
        Args:
            payload: Raw request body (bytes)
            signature: Provided signature (hex string)
            secret: Webhook secret key
            algorithm: Hash algorithm (sha256, sha512)
        
        Returns:
            bool: True if signature is valid
        """
        expected = hmac.new(
            secret.encode('utf-8'),
            payload,
            getattr(hashlib, algorithm)
        ).hexdigest()
        
        return hmac.compare_digest(expected, signature)
    
    @staticmethod
    def verify_timestamp(timestamp, tolerance=300):
        """
        Verify timestamp is within tolerance window.
        
        Args:
            timestamp: Unix timestamp (int or string)
            tolerance: Maximum age in seconds (default 5 min)
        
        Returns:
            bool: True if timestamp is valid
        """
        try:
            event_time = datetime.fromtimestamp(int(timestamp))
            now = datetime.now()
            return abs((now - event_time).total_seconds()) <= tolerance
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def extract_signature_header(request, provider):
        """Extract signature from request headers based on provider."""
        header_map = {
            'foodpanda': 'X-Foodpanda-Signature',
            'bkash': 'X-Auth-Signature',
            'nagad': 'X-Nagad-Signature',
            'sslcommerz': 'Verify-Key',
            'pathao': 'X-Pathao-Signature',
            'redx': 'X-Redx-Signature'
        }
        
        header_name = header_map.get(provider, 'X-Webhook-Signature')
        return request.headers.get(header_name)

# Provider-specific signature builders
class SignatureBuilders:
    """Provider-specific signature construction."""
    
    @staticmethod
    def foodpanda_signature(payload, timestamp, secret):
        """Build Foodpanda signature: HMAC(timestamp.payload)."""
        message = f"{timestamp}.{payload.decode('utf-8')}"
        return hmac.new(
            secret.encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    @staticmethod
    def bkash_signature(payload, secret):
        """Build bKash signature: HMAC(payload)."""
        return hmac.new(
            secret.encode('utf-8'),
            payload,
            hashlib.sha256
        ).hexdigest()
    
    @staticmethod
    def sslcommerz_signature(params, secret):
        """Build SSLCommerz signature: MD5 hash of sorted params."""
        sorted_params = sorted(params.items())
        param_string = '&'.join(f"{k}={v}" for k, v in sorted_params)
        param_string += f"&{secret}"
        return hashlib.md5(param_string.encode()).hexdigest()
```

### 3.3 Webhook Middleware

```python
# webhook/middleware.py

from odoo import http
from odoo.http import request
import json
import logging

_logger = logging.getLogger(__name__)

class WebhookMiddleware:
    """Middleware for webhook request processing."""
    
    def __init__(self, app):
        self.app = app
    
    def __call__(self, environ, start_response):
        path = environ.get('PATH_INFO', '')
        
        # Only process webhook paths
        if not path.startswith('/webhooks/'):
            return self.app(environ, start_response)
        
        # Extract provider from path
        parts = path.strip('/').split('/')
        if len(parts) >= 2:
            provider = parts[1]
            
            # Validate IP whitelist
            if not self._check_ip_whitelist(environ, provider):
                return self._error_response(start_response, 'Forbidden', 403)
            
            # Check rate limit
            if not self._check_rate_limit(environ, provider):
                return self._error_response(start_response, 'Rate Limited', 429)
        
        return self.app(environ, start_response)
    
    def _check_ip_whitelist(self, environ, provider):
        """Check if request IP is whitelisted."""
        # Get allowed IPs from configuration
        allowed_ips = request.env['webhook.config'].get_allowed_ips(provider)
        
        if not allowed_ips:
            return True  # No whitelist configured
        
        remote_ip = environ.get('REMOTE_ADDR')
        forwarded_for = environ.get('HTTP_X_FORWARDED_FOR', '').split(',')[0].strip()
        client_ip = forwarded_for or remote_ip
        
        return client_ip in allowed_ips
    
    def _check_rate_limit(self, environ, provider):
        """Check rate limit for webhook source."""
        redis_client = request.env['redis.client'].get_client()
        
        # Get client identifier (IP or API key)
        client_id = environ.get('REMOTE_ADDR')
        key = f"webhook:ratelimit:{provider}:{client_id}"
        
        # Increment counter
        current = redis_client.incr(key)
        
        # Set expiry on first request
        if current == 1:
            redis_client.expire(key, 60)  # 1 minute window
        
        # Get limit from config
        limit = request.env['webhook.config'].get_rate_limit(provider)
        
        return current <= limit
    
    def _error_response(self, start_response, message, status):
        """Generate error response."""
        start_response(f'{status} {message}', [
            ('Content-Type', 'application/json')
        ])
        return [json.dumps({'error': message}).encode()]
```

---

## 4. Webhook Controller Implementation

### 4.1 Base Webhook Controller

```python
# controllers/webhook_controller.py

from odoo import http, _
from odoo.http import request
import json
import logging
from datetime import datetime

from ..webhook.security import WebhookSecurity, SignatureBuilders

_logger = logging.getLogger(__name__)

class WebhookController(http.Controller):
    """Base controller for webhook handling."""
    
    def _get_provider_config(self, provider):
        """Get webhook configuration for provider."""
        return request.env['webhook.config'].sudo().get_config(provider)
    
    def _verify_webhook(self, provider, request):
        """Verify webhook authenticity."""
        config = self._get_provider_config(provider)
        
        # Extract signature
        signature = WebhookSecurity.extract_signature_header(request, provider)
        if not signature:
            _logger.warning(f"Missing signature for {provider} webhook")
            return False
        
        # Verify timestamp (prevent replay attacks)
        timestamp = request.headers.get('X-Webhook-Timestamp')
        if timestamp and not WebhookSecurity.verify_timestamp(timestamp):
            _logger.warning(f"Invalid timestamp for {provider} webhook")
            return False
        
        # Verify signature
        raw_body = request.httprequest.data
        is_valid = WebhookSecurity.verify_signature(
            raw_body,
            signature,
            config.secret_key
        )
        
        if not is_valid:
            _logger.warning(f"Invalid signature for {provider} webhook")
        
        return is_valid
    
    def _queue_event(self, provider, event_type, payload, headers):
        """Queue webhook event for async processing."""
        webhook_log = request.env['webhook.event.log'].sudo().create({
            'provider': provider,
            'event_type': event_type,
            'payload': json.dumps(payload),
            'headers': json.dumps(dict(headers)),
            'received_at': datetime.now(),
            'status': 'queued',
            'ip_address': request.httprequest.remote_addr
        })
        
        # Trigger async processing
        request.env['webhook.processor'].sudo().process_event.delay(
            webhook_log.id
        )
        
        return webhook_log

class FoodpandaWebhookController(WebhookController):
    """Foodpanda-specific webhook handlers."""
    
    @http.route('/webhooks/foodpanda/order', type='json', 
                auth='public', methods=['POST'], csrf=False)
    def handle_order_created(self, **kwargs):
        """Handle Foodpanda order creation webhook."""
        
        # Verify webhook
        if not self._verify_webhook('foodpanda', request):
            return {'status': 'error', 'message': 'Unauthorized'}, 401
        
        # Queue for processing
        payload = request.jsonrequest
        log = self._queue_event('foodpanda', 'order.created', payload, 
                                request.httprequest.headers)
        
        return {
            'status': 'accepted',
            'event_id': log.id,
            'message': 'Order queued for processing'
        }
    
    @http.route('/webhooks/foodpanda/cancel', type='json',
                auth='public', methods=['POST'], csrf=False)
    def handle_order_cancelled(self, **kwargs):
        """Handle Foodpanda order cancellation."""
        
        if not self._verify_webhook('foodpanda', request):
            return {'status': 'error', 'message': 'Unauthorized'}, 401
        
        payload = request.jsonrequest
        log = self._queue_event('foodpanda', 'order.cancelled', payload,
                                request.httprequest.headers)
        
        return {'status': 'accepted', 'event_id': log.id}
    
    @http.route('/webhooks/foodpanda/status', type='json',
                auth='public', methods=['POST'], csrf=False)
    def handle_status_update(self, **kwargs):
        """Handle Foodpanda status updates."""
        
        if not self._verify_webhook('foodpanda', request):
            return {'status': 'error', 'message': 'Unauthorized'}, 401
        
        payload = request.jsonrequest
        log = self._queue_event('foodpanda', 'order.status_update', payload,
                                request.httprequest.headers)
        
        return {'status': 'accepted', 'event_id': log.id}

class PaymentWebhookController(WebhookController):
    """Payment gateway webhook handlers."""
    
    @http.route('/webhooks/bkash/payment', type='json',
                auth='public', methods=['POST'], csrf=False)
    def handle_bkash_payment(self, **kwargs):
        """Handle bKash payment webhooks."""
        
        if not self._verify_webhook('bkash', request):
            return {'status': 'error', 'message': 'Unauthorized'}, 401
        
        payload = request.jsonrequest
        event_type = 'payment.success' if payload.get('status') == 'success' else 'payment.failed'
        
        log = self._queue_event('bkash', event_type, payload,
                                request.httprequest.headers)
        
        return {'status': 'accepted', 'event_id': log.id}
    
    @http.route('/webhooks/nagad/payment', type='json',
                auth='public', methods=['POST'], csrf=False)
    def handle_nagad_payment(self, **kwargs):
        """Handle Nagad payment webhooks."""
        
        if not self._verify_webhook('nagad', request):
            return {'status': 'error', 'message': 'Unauthorized'}, 401
        
        payload = request.jsonrequest
        log = self._queue_event('nagad', 'payment.complete', payload,
                                request.httprequest.headers)
        
        return {'status': 'accepted', 'event_id': log.id}
    
    @http.route('/webhooks/sslcommerz/tx', type='json',
                auth='public', methods=['POST'], csrf=False)
    def handle_sslcommerz_transaction(self, **kwargs):
        """Handle SSLCommerz transaction webhooks."""
        
        if not self._verify_webhook('sslcommerz', request):
            return {'status': 'error', 'message': 'Unauthorized'}, 401
        
        payload = request.jsonrequest
        log = self._queue_event('sslcommerz', 'transaction.complete', payload,
                                request.httprequest.headers)
        
        return {'status': 'accepted', 'event_id': log.id}
```

### 4.2 Webhook Processing Worker

```python
# webhook/processor.py

from odoo import models, api, fields
from celery import Celery
import json
import logging
from datetime import datetime

_logger = logging.getLogger(__name__)
app = Celery('webhook_processor')

class WebhookProcessor(models.Model):
    _name = 'webhook.processor'
    _description = 'Webhook Event Processor'
    
    @app.task(bind=True, max_retries=5)
    def process_event(self, event_log_id):
        """Process queued webhook event."""
        env = api.Environment(self._cr, self._uid, self._context)
        
        event_log = env['webhook.event.log'].browse(event_log_id)
        if not event_log.exists():
            _logger.error(f"Event log {event_log_id} not found")
            return
        
        try:
            # Update status
            event_log.status = 'processing'
            event_log.processed_at = datetime.now()
            
            # Parse payload
            payload = json.loads(event_log.payload)
            
            # Route to appropriate handler
            handler_map = {
                ('foodpanda', 'order.created'): self._handle_foodpanda_order,
                ('foodpanda', 'order.cancelled'): self._handle_foodpanda_cancel,
                ('bkash', 'payment.success'): self._handle_payment_success,
                ('bkash', 'payment.failed'): self._handle_payment_failed,
                ('nagad', 'payment.complete'): self._handle_payment_success,
                ('sslcommerz', 'transaction.complete'): self._handle_sslcommerz_payment,
            }
            
            handler = handler_map.get((event_log.provider, event_log.event_type))
            
            if handler:
                handler(env, payload, event_log)
            else:
                _logger.warning(f"No handler for {event_log.provider}/{event_log.event_type}")
                event_log.status = 'skipped'
            
        except Exception as e:
            _logger.error(f"Error processing webhook: {str(e)}", exc_info=True)
            event_log.status = 'failed'
            event_log.error_message = str(e)
            
            # Retry with exponential backoff
            retry_count = self.request.retries
            if retry_count < 5:
                raise self.retry(countdown=60 * (2 ** retry_count))
    
    def _handle_foodpanda_order(self, env, payload, event_log):
        """Process Foodpanda order creation."""
        order_data = payload.get('order', {})
        
        # Create sale order in Odoo
        sale_order = env['foodpanda.connector'].create_order(order_data)
        
        event_log.status = 'completed'
        event_log.processed_data = json.dumps({
            'odoo_order_id': sale_order.id,
            'order_name': sale_order.name
        })
        
        _logger.info(f"Created Foodpanda order: {sale_order.name}")
    
    def _handle_foodpanda_cancel(self, env, payload, event_log):
        """Process Foodpanda order cancellation."""
        external_order_id = payload.get('order_id')
        
        # Find and cancel order
        order = env['sale.order'].search([
            ('foodpanda_order_id', '=', external_order_id)
        ], limit=1)
        
        if order:
            order.action_cancel()
            event_log.status = 'completed'
            _logger.info(f"Cancelled order: {order.name}")
        else:
            event_log.status = 'failed'
            event_log.error_message = f"Order {external_order_id} not found"
    
    def _handle_payment_success(self, env, payload, event_log):
        """Process successful payment webhook."""
        transaction_ref = payload.get('transaction_reference')
        
        # Find and confirm payment
        transaction = env['payment.transaction'].search([
            ('reference', '=', transaction_ref)
        ], limit=1)
        
        if transaction:
            transaction._set_done()
            event_log.status = 'completed'
            _logger.info(f"Payment confirmed: {transaction_ref}")
        else:
            event_log.status = 'failed'
            event_log.error_message = f"Transaction {transaction_ref} not found"
    
    def _handle_payment_failed(self, env, payload, event_log):
        """Process failed payment webhook."""
        transaction_ref = payload.get('transaction_reference')
        reason = payload.get('failure_reason', 'Unknown')
        
        transaction = env['payment.transaction'].search([
            ('reference', '=', transaction_ref)
        ], limit=1)
        
        if transaction:
            transaction._set_error(f"Payment failed: {reason}")
            event_log.status = 'completed'
        else:
            event_log.status = 'failed'
    
    def _handle_sslcommerz_payment(self, env, payload, event_log):
        """Process SSLCommerz payment notification."""
        val_id = payload.get('val_id')
        
        # Validate transaction with SSLCommerz
        validation_result = env['sslcommerz.gateway'].validate_transaction(val_id)
        
        if validation_result.get('status') == 'VALID':
            transaction_ref = payload.get('tran_id')
            transaction = env['payment.transaction'].search([
                ('reference', '=', transaction_ref)
            ], limit=1)
            
            if transaction:
                transaction._set_done()
                event_log.status = 'completed'
            else:
                event_log.status = 'failed'
                event_log.error_message = f"Transaction {transaction_ref} not found"
        else:
            event_log.status = 'failed'
            event_log.error_message = 'Transaction validation failed'
```

---

## 5. Webhook Event Logging

### 5.1 Data Model

```python
# models/webhook_models.py

from odoo import models, fields, api

class WebhookEventLog(models.Model):
    _name = 'webhook.event.log'
    _description = 'Webhook Event Log'
    _order = 'received_at desc'
    
    # Event Identification
    provider = fields.Char(string='Provider', required=True, index=True)
    event_type = fields.Char(string='Event Type', required=True, index=True)
    event_id = fields.Char(string='External Event ID', index=True)
    
    # Payload Data
    payload = fields.Text(string='Payload (JSON)')
    headers = fields.Text(string='Headers (JSON)')
    processed_data = fields.Text(string='Processed Data (JSON)')
    
    # Processing Status
    status = fields.Selection([
        ('queued', 'Queued'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('skipped', 'Skipped'),
        ('retrying', 'Retrying')
    ], default='queued', index=True)
    
    # Timestamps
    received_at = fields.Datetime(string='Received At', default=fields.Datetime.now)
    processed_at = fields.Datetime(string='Processed At')
    
    # Error Tracking
    error_message = fields.Text(string='Error Message')
    retry_count = fields.Integer(string='Retry Count', default=0)
    
    # Request Metadata
    ip_address = fields.Char(string='IP Address')
    user_agent = fields.Char(string='User Agent')
    
    # Computed Fields
    processing_time = fields.Float(string='Processing Time (ms)', 
                                   compute='_compute_processing_time')
    
    @api.depends('received_at', 'processed_at')
    def _compute_processing_time(self):
        for log in self:
            if log.received_at and log.processed_at:
                delta = log.processed_at - log.received_at
                log.processing_time = delta.total_seconds() * 1000
            else:
                log.processing_time = 0

class WebhookConfig(models.Model):
    _name = 'webhook.config'
    _description = 'Webhook Configuration'
    
    provider = fields.Char(string='Provider', required=True, unique=True)
    secret_key = fields.Char(string='Secret Key', required=True)
    api_key = fields.Char(string='API Key')
    
    # Security Settings
    ip_whitelist = fields.Text(string='IP Whitelist (comma-separated)')
    signature_header = fields.Char(string='Signature Header Name',
                                   default='X-Webhook-Signature')
    timestamp_tolerance = fields.Integer(string='Timestamp Tolerance (seconds)',
                                         default=300)
    
    # Rate Limiting
    rate_limit_per_minute = fields.Integer(string='Rate Limit (per minute)',
                                           default=100)
    
    # Retry Configuration
    max_retries = fields.Integer(string='Max Retries', default=5)
    retry_backoff_base = fields.Integer(string='Retry Backoff Base (seconds)',
                                        default=60)
    
    # Status
    active = fields.Boolean(string='Active', default=True)
    
    def get_allowed_ips(self):
        """Parse IP whitelist."""
        if not self.ip_whitelist:
            return []
        return [ip.strip() for ip in self.ip_whitelist.split(',')]
```

---

## 6. Webhook Testing

### 6.1 Test Webhook Endpoint

```python
# tests/test_webhooks.py

import json
import hmac
import hashlib
import requests
from unittest.mock import patch, MagicMock
from odoo.tests.common import HttpCase

class TestWebhookEndpoints(HttpCase):
    """Test webhook endpoint security and processing."""
    
    def setUp(self):
        super().setUp()
        self.webhook_secret = 'test_secret_key'
        self.env['webhook.config'].create({
            'provider': 'foodpanda',
            'secret_key': self.webhook_secret,
            'active': True
        })
    
    def _generate_signature(self, payload, secret):
        """Generate test signature."""
        return hmac.new(
            secret.encode('utf-8'),
            json.dumps(payload).encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
    
    def test_valid_webhook_signature(self):
        """Test webhook with valid signature."""
        payload = {
            'order_id': 'FP123456',
            'event': 'order.created',
            'data': {'total': 1500.00}
        }
        
        signature = self._generate_signature(payload, self.webhook_secret)
        
        response = self.url_open(
            '/webhooks/foodpanda/order',
            data=json.dumps(payload),
            headers={
                'Content-Type': 'application/json',
                'X-Foodpanda-Signature': signature,
                'X-Foodpanda-Timestamp': str(int(time.time()))
            }
        )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'accepted')
    
    def test_invalid_webhook_signature(self):
        """Test webhook with invalid signature returns 401."""
        payload = {'order_id': 'FP123456'}
        
        response = self.url_open(
            '/webhooks/foodpanda/order',
            data=json.dumps(payload),
            headers={
                'Content-Type': 'application/json',
                'X-Foodpanda-Signature': 'invalid_signature'
            }
        )
        
        self.assertEqual(response.status_code, 401)
    
    def test_missing_signature(self):
        """Test webhook without signature returns 401."""
        payload = {'order_id': 'FP123456'}
        
        response = self.url_open(
            '/webhooks/foodpanda/order',
            data=json.dumps(payload),
            headers={'Content-Type': 'application/json'}
        )
        
        self.assertEqual(response.status_code, 401)
```

### 6.2 Webhook Testing Tools

```bash
# ngrok for local webhook testing
ngrok http 8069

# curl test commands
# Valid webhook test
curl -X POST https://your-domain.com/webhooks/foodpanda/order \
  -H "Content-Type: application/json" \
  -H "X-Foodpanda-Signature: valid_signature" \
  -H "X-Foodpanda-Timestamp: $(date +%s)" \
  -d '{"order_id": "FP123456", "event": "order.created"}'

# Webhook verification test
curl -X GET https://your-domain.com/webhooks/verify \
  -H "X-Webhook-Provider: foodpanda"
```

---

## 7. Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Smart Distribution Technical Team | Initial document |
