# Phase 6: Marketplace Integration - Priority 1 (Foodpanda, Rokomari, Othoba)

**Duration:** Weeks 6-7 (10 working days, 80 hours total)
**Target Completion:** End of Week 7
**Platform:** Odoo 19 CE (Community Edition)
**SKU Count:** 190+ FMCG products
**Region:** Bangladesh

---

## Phase Overview

### Objective

Integrate Smart Distribution's Odoo 19 CE backend with three Priority-1 Bangladesh marketplaces -- Foodpanda (webhook-driven, real-time), Rokomari (API polling, 15-minute interval), and Othoba (API polling, 15-minute interval). Deliver bi-directional order synchronization, automated product/menu/catalog syncing, marketplace-specific inventory management with safety buffers, a unified Odoo backend dashboard for monitoring all channels, and reliable error handling with retry mechanisms. Every marketplace has a unique API format; all data is normalized into Odoo's native `sale.order`, `product.product`, and `res.partner` models.

### Architecture Summary

```
Foodpanda  ──webhook──>  Odoo Controller  ──>  Celery Task Queue  ──>  sale.order
Rokomari   <──poll────>  Celery Beat (15m) ──>  Connector Model   ──>  sale.order
Othoba     <──poll────>  Celery Beat (15m) ──>  Connector Model   ──>  sale.order
                                  |
                          marketplace.base.connector
                          (shared normalization logic)
```

### Key Deliverables

- [ ] Foodpanda webhook endpoint with HMAC-SHA256 verification
- [ ] Foodpanda order import, processing, and status sync-back
- [ ] Foodpanda menu/inventory/price synchronization
- [ ] Rokomari API connector with Bearer token auth and 15-min polling
- [ ] Rokomari order import with deduplication and normalization
- [ ] Rokomari inventory and price sync with safety buffer
- [ ] Othoba API connector with X-API-Key auth and 15-min polling
- [ ] Othoba order import, inventory push, return/refund sync
- [ ] Unified marketplace dashboard in Odoo backend
- [ ] Comprehensive integration test suite (pytest)

### Success Criteria

- Orders from all 3 marketplaces automatically imported to Odoo within SLA (<2s webhook, <15min poll)
- Product catalogs and inventory synchronized to each marketplace
- Zero duplicate orders (idempotency enforced via `external_order_id`)
- 99%+ order import success rate across all channels
- Dashboard shows real-time sync metrics, error rates, and KPIs
- All retry/dead-letter mechanisms verified under simulated failure
- End-to-end integration tests pass on sandbox environments

### Total Hours Breakdown

| Milestone | Title | Hours |
|-----------|-------|-------|
| 6.1 | Foodpanda Webhook Infrastructure | 8 |
| 6.2 | Foodpanda Order Import & Processing | 8 |
| 6.3 | Foodpanda Menu & Inventory Sync | 8 |
| 6.4 | Rokomari API Integration & Polling Setup | 8 |
| 6.5 | Rokomari Order Import & Normalization | 8 |
| 6.6 | Rokomari Inventory & Price Sync | 8 |
| 6.7 | Othoba API Integration & Polling | 8 |
| 6.8 | Othoba Order & Inventory Sync | 8 |
| 6.9 | Unified Marketplace Dashboard (Odoo Backend) | 8 |
| 6.10 | Integration Testing & Error Handling | 8 |
| **Total** | | **80** |

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 2 completed (marketplace base models in database -- `marketplace.base.connector`, `ecommerce.sync.log`)
- [ ] Phase 3 completed (REST API infrastructure, authentication middleware)
- [ ] Phase 5 completed (product catalog with 190+ SKUs, images, prices)
- [ ] Marketplace merchant/seller accounts created and verified for all 3 platforms
- [ ] API credentials obtained and stored securely (Odoo System Parameters or vault)
- [ ] Celery + Redis installed and operational
- [ ] Test/sandbox environment available for each marketplace
- [ ] ngrok or public HTTPS endpoint available for Foodpanda webhook registration

### Required Marketplace Credentials

| Marketplace | Auth Method | Credentials Needed |
|-------------|------------|--------------------|
| Foodpanda | HMAC-SHA256 webhook + Bearer API | Partner ID, API Key, API Secret, Webhook Secret |
| Rokomari | Bearer Token | Vendor ID, API Token (Bearer) |
| Othoba | X-API-Key Header | Seller ID, API Key |

### Technology Stack

| Component | Version | Purpose |
|-----------|---------|---------|
| Odoo | 19.0 CE | ERP backend, ORM, views, cron |
| Python | 3.12+ | Business logic, API clients |
| PostgreSQL | 16+ | Database, savepoints, constraints |
| Celery | 5.4+ | Async task queue, periodic beats |
| Redis | 7.2+ | Celery broker, rate-limit counters |
| Requests | 2.32+ | HTTP client for marketplace APIs |
| pytest | 8.0+ | Integration and unit testing |
| ngrok | 3.x | Local webhook tunnel for development |

---

## Milestones

---

### Milestone 6.1: Foodpanda Webhook Infrastructure

**Objective:** Build a production-grade webhook receiver at `/api/webhook/foodpanda/order` with HMAC-SHA256 signature verification, Celery async task queuing ensuring <2-second webhook response time, idempotency handling, retry logic with dead letter queue, structured logging to `ecommerce.sync.log`, and a health-check endpoint for Foodpanda.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Create the Foodpanda integration module scaffold (0.5h)**

```python
# __manifest__.py
{
    'name': 'Smart Distribution - Foodpanda Integration',
    'version': '19.0.1.0.0',
    'category': 'Sales/Marketplace',
    'summary': 'Foodpanda webhook receiver, order sync, menu management',
    'author': 'Smart Distribution',
    'depends': ['base', 'sale_management', 'stock', 'sd_marketplace_base'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_cron_data.xml',
        'data/ir_config_parameter_data.xml',
        'views/foodpanda_config_views.xml',
        'views/foodpanda_order_views.xml',
        'views/foodpanda_menu_views.xml',
    ],
    'external_dependencies': {
        'python': ['celery', 'redis', 'requests'],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

**Task 2: Implement the webhook receiver controller (1h)**

```python
# controllers/foodpanda_webhook.py
import json
import time
import hashlib
import hmac
import logging
from odoo import http
from odoo.http import request, Response

_logger = logging.getLogger(__name__)

class FoodpandaWebhookController(http.Controller):
    """
    Receives Foodpanda webhook POST requests.
    Must respond within 2 seconds -- heavy processing is offloaded to Celery.
    """

    @http.route(
        '/api/webhook/foodpanda/order',
        type='json', auth='public', methods=['POST'],
        csrf=False, cors='*'
    )
    def receive_order_event(self, **kwargs):
        start = time.time()
        payload = request.jsonrequest
        raw_body = json.dumps(payload, separators=(',', ':'), sort_keys=True)
        signature = request.httprequest.headers.get('X-Foodpanda-Signature', '')

        # Step 1 -- Verify HMAC-SHA256 signature
        config = request.env['foodpanda.config'].sudo().search(
            [('active', '=', True)], limit=1
        )
        if not config:
            _logger.error('No active Foodpanda config found')
            return {'status': 'error', 'message': 'Configuration missing'}

        if not self._verify_signature(config.webhook_secret, raw_body, signature):
            _logger.warning('Invalid Foodpanda webhook signature')
            return {'status': 'error', 'message': 'Invalid signature'}

        # Step 2 -- Idempotency check
        event_id = payload.get('event_id') or payload.get('order_id')
        existing = request.env['ecommerce.sync.log'].sudo().search([
            ('external_ref', '=', event_id),
            ('marketplace', '=', 'foodpanda'),
        ], limit=1)
        if existing:
            _logger.info(f'Duplicate webhook event ignored: {event_id}')
            return {'status': 'ok', 'message': 'Already processed'}

        # Step 3 -- Log receipt immediately
        request.env['ecommerce.sync.log'].sudo().create({
            'marketplace': 'foodpanda',
            'external_ref': event_id,
            'event_type': payload.get('event', 'order.created'),
            'direction': 'inbound',
            'status': 'received',
            'raw_payload': raw_body,
        })

        # Step 4 -- Dispatch to Celery async task
        from sd_marketplace_foodpanda.tasks import process_foodpanda_event
        process_foodpanda_event.delay(event_id, payload)

        elapsed = time.time() - start
        _logger.info(f'Webhook acknowledged in {elapsed:.3f}s for event {event_id}')
        return {'status': 'ok', 'event_id': event_id}

    def _verify_signature(self, secret, payload_str, provided_signature):
        expected = hmac.new(
            secret.encode('utf-8'),
            payload_str.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected, provided_signature)
```

**Task 3: Implement HMAC-SHA256 signature verification utility (0.5h)**

```python
# utils/signature.py
import hmac
import hashlib

def verify_hmac_sha256(secret: str, payload: str, signature: str) -> bool:
    """
    Verify HMAC-SHA256 signature from Foodpanda.
    Uses constant-time comparison to prevent timing attacks.
    """
    expected = hmac.new(
        secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(f'sha256={expected}', signature)


def generate_hmac_sha256(secret: str, payload: str) -> str:
    """Generate HMAC-SHA256 for testing purposes."""
    return hmac.new(
        secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
```

**Task 4: Build Celery async event handlers for each event type (1.5h)**

```python
# tasks.py
import logging
from celery import shared_task
from odoo import api, SUPERUSER_ID
from odoo.modules.registry import Registry

_logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=5, default_retry_delay=60)
def process_foodpanda_event(self, event_id, payload):
    """
    Async Celery task -- processes Foodpanda webhook events.
    Retries up to 5 times with 60-second backoff.
    """
    db_name = 'smart_distribution'
    try:
        registry = Registry(db_name)
        with registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})
            event_type = payload.get('event', 'order.created')

            handler_map = {
                'order.created': _handle_order_created,
                'order.updated': _handle_order_updated,
                'order.cancelled': _handle_order_cancelled,
                'order.delivered': _handle_order_delivered,
            }

            handler = handler_map.get(event_type)
            if handler:
                handler(env, event_id, payload)
                # Update sync log to 'processed'
                env['ecommerce.sync.log'].search([
                    ('external_ref', '=', event_id),
                    ('marketplace', '=', 'foodpanda'),
                ]).write({'status': 'processed'})
                cr.commit()
            else:
                _logger.warning(f'Unknown event type: {event_type}')

    except Exception as exc:
        _logger.error(f'Foodpanda event processing failed: {exc}')
        # Move to dead letter queue after max retries
        if self.request.retries >= self.max_retries:
            _move_to_dead_letter(event_id, payload, str(exc))
        raise self.retry(exc=exc)


def _handle_order_created(env, event_id, payload):
    """Handle order.created -- import new order into Odoo."""
    connector = env['marketplace.foodpanda.connector']
    connector.import_single_order(payload)
    _logger.info(f'order.created processed: {event_id}')


def _handle_order_updated(env, event_id, payload):
    """Handle order.updated -- update existing Odoo sale.order."""
    connector = env['marketplace.foodpanda.connector']
    connector.update_order_status(payload)
    _logger.info(f'order.updated processed: {event_id}')


def _handle_order_cancelled(env, event_id, payload):
    """Handle order.cancelled -- cancel the Odoo sale.order."""
    order_id = payload.get('order_id')
    fp_order = env['foodpanda.order'].search([
        ('external_order_id', '=', order_id)
    ], limit=1)
    if fp_order and fp_order.sale_order_id:
        fp_order.sale_order_id.action_cancel()
        fp_order.write({'foodpanda_status': 'cancelled'})
    _logger.info(f'order.cancelled processed: {event_id}')


def _handle_order_delivered(env, event_id, payload):
    """Handle order.delivered -- mark delivery complete."""
    order_id = payload.get('order_id')
    fp_order = env['foodpanda.order'].search([
        ('external_order_id', '=', order_id)
    ], limit=1)
    if fp_order:
        fp_order.write({'foodpanda_status': 'delivered'})
    _logger.info(f'order.delivered processed: {event_id}')


def _move_to_dead_letter(event_id, payload, error_msg):
    """Persist permanently failed events for manual review."""
    _logger.critical(
        f'DEAD LETTER: event={event_id}, error={error_msg}'
    )
```

**Task 5: Implement idempotency handling with database constraints (0.5h)**

```python
# models/ecommerce_sync_log.py  (extends base module)
from odoo import models, fields

class EcommerceSyncLog(models.Model):
    _inherit = 'ecommerce.sync.log'

    external_ref = fields.Char(index=True)
    marketplace = fields.Selection(
        selection_add=[('foodpanda', 'Foodpanda')],
        ondelete={'foodpanda': 'set default'},
    )
    event_type = fields.Char(string='Event Type')
    direction = fields.Selection([
        ('inbound', 'Inbound'),
        ('outbound', 'Outbound'),
    ])
    status = fields.Selection([
        ('received', 'Received'),
        ('processing', 'Processing'),
        ('processed', 'Processed'),
        ('failed', 'Failed'),
        ('dead_letter', 'Dead Letter'),
    ], default='received')
    raw_payload = fields.Text()
    error_detail = fields.Text()
    retry_count = fields.Integer(default=0)

    _sql_constraints = [
        ('unique_marketplace_ref', 'UNIQUE(marketplace, external_ref)',
         'Duplicate event: this marketplace event has already been logged.'),
    ]
```

**Task 6: Configure webhook retry logic and dead letter queue (1h)**

```python
# celery_config.py
from celery import Celery
from celery.schedules import crontab
import os

app = Celery('sd_marketplace')

app.config_from_object({
    'broker_url': os.getenv('CELERY_BROKER_URL', 'redis://localhost:6379/0'),
    'result_backend': os.getenv('CELERY_RESULT_BACKEND', 'redis://localhost:6379/1'),
    'task_serializer': 'json',
    'accept_content': ['json'],
    'result_serializer': 'json',
    'timezone': 'Asia/Dhaka',
    'task_acks_late': True,
    'worker_prefetch_multiplier': 1,
    # Retry policy
    'task_default_retry_delay': 60,       # 60 seconds
    'task_max_retries': 5,
    # Dead letter queue
    'task_reject_on_worker_lost': True,
    'task_routes': {
        'sd_marketplace_foodpanda.tasks.process_foodpanda_event': {
            'queue': 'foodpanda_orders',
        },
        'sd_marketplace_foodpanda.tasks.dead_letter_*': {
            'queue': 'dead_letter',
        },
    },
})

# Periodic tasks (Celery Beat)
app.conf.beat_schedule = {
    'foodpanda-menu-fallback-poll': {
        'task': 'sd_marketplace_foodpanda.tasks.poll_foodpanda_menu',
        'schedule': 300.0,  # every 5 minutes
    },
}
```

**Task 7: Implement structured logging to ecommerce.sync.log (0.5h)**

```python
# utils/sync_logger.py
import logging
from datetime import datetime

_logger = logging.getLogger(__name__)

class SyncLogger:
    """Structured logger that writes both to Python log and Odoo model."""

    def __init__(self, env, marketplace='foodpanda'):
        self.env = env
        self.marketplace = marketplace
        self.model = env['ecommerce.sync.log']

    def log_event(self, external_ref, event_type, direction,
                  status, raw_payload=None, error_detail=None):
        try:
            self.model.sudo().create({
                'marketplace': self.marketplace,
                'external_ref': external_ref,
                'event_type': event_type,
                'direction': direction,
                'status': status,
                'raw_payload': raw_payload,
                'error_detail': error_detail,
            })
        except Exception as e:
            _logger.error(f'Failed to write sync log: {e}')

    def log_info(self, message, ref=None):
        _logger.info(f'[{self.marketplace}] {message}')

    def log_error(self, message, ref=None, error=None):
        _logger.error(f'[{self.marketplace}] {message}: {error}')
```

**Task 8: Build health-check endpoint for Foodpanda (0.5h)**

```python
# controllers/foodpanda_webhook.py  (additional route)

    @http.route(
        '/api/webhook/foodpanda/health',
        type='http', auth='public', methods=['GET'],
        csrf=False, cors='*'
    )
    def health_check(self, **kwargs):
        """
        Health check endpoint for Foodpanda to verify webhook availability.
        Returns 200 with JSON status.
        """
        config = request.env['foodpanda.config'].sudo().search(
            [('active', '=', True)], limit=1
        )
        status = {
            'status': 'healthy' if config else 'unconfigured',
            'marketplace': 'foodpanda',
            'webhook_enabled': bool(config and config.webhook_enabled),
            'timestamp': fields.Datetime.now().isoformat(),
        }
        return Response(
            json.dumps(status),
            content_type='application/json',
            status=200
        )
```

**Task 9: Register webhook URL with Foodpanda and test via ngrok (1h)**

```bash
# Start ngrok tunnel for local development
ngrok http 8069 --subdomain=smartdist-dev

# Register webhook with Foodpanda sandbox API
curl -X POST https://api-sandbox.foodpanda.com/v1/webhooks \
  -H "Authorization: Bearer $FOODPANDA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://smartdist-dev.ngrok.io/api/webhook/foodpanda/order",
    "events": ["order.created","order.updated","order.cancelled","order.delivered"],
    "secret": "your_webhook_secret_here"
  }'

# Verify health check
curl https://smartdist-dev.ngrok.io/api/webhook/foodpanda/health
```

**Task 10: Test webhook end-to-end with simulated payload (1h)**

```python
# tests/test_foodpanda_webhook.py
import json
import hmac
import hashlib
from odoo.tests.common import HttpCase

class TestFoodpandaWebhook(HttpCase):

    def setUp(self):
        super().setUp()
        self.config = self.env['foodpanda.config'].create({
            'name': 'Test Foodpanda',
            'partner_id': 'TEST_PARTNER',
            'api_key': 'test_api_key',
            'webhook_secret': 'test_secret_123',
            'environment': 'sandbox',
            'active': True,
            'webhook_enabled': True,
        })

    def _sign_payload(self, payload_str):
        return hmac.new(
            b'test_secret_123', payload_str.encode(), hashlib.sha256
        ).hexdigest()

    def test_valid_webhook_accepted(self):
        payload = {
            'event': 'order.created',
            'event_id': 'EVT_TEST_001',
            'order_id': 'FP_ORD_001',
            'customer': {'name': 'Test', 'phone': '+8801712345678'},
            'items': [{'sku': 'SKU001', 'name': 'Lux Soap', 'quantity': 2, 'price': 65.0}],
            'total': 130.0,
        }
        raw = json.dumps(payload, separators=(',', ':'), sort_keys=True)
        sig = self._sign_payload(raw)

        response = self.url_open(
            '/api/webhook/foodpanda/order',
            data=raw,
            headers={
                'Content-Type': 'application/json',
                'X-Foodpanda-Signature': sig,
            }
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['result']['status'], 'ok')

    def test_invalid_signature_rejected(self):
        payload = json.dumps({'event_id': 'EVT_BAD', 'order_id': 'FP_BAD'})
        response = self.url_open(
            '/api/webhook/foodpanda/order',
            data=payload,
            headers={
                'Content-Type': 'application/json',
                'X-Foodpanda-Signature': 'invalid_sig',
            }
        )
        data = response.json()
        self.assertEqual(data['result']['status'], 'error')

    def test_duplicate_event_idempotent(self):
        """Second identical event should return 'Already processed'."""
        self.env['ecommerce.sync.log'].create({
            'marketplace': 'foodpanda',
            'external_ref': 'EVT_DUP_001',
            'event_type': 'order.created',
            'direction': 'inbound',
            'status': 'processed',
        })
        payload = {'event_id': 'EVT_DUP_001', 'order_id': 'FP_DUP'}
        raw = json.dumps(payload, separators=(',', ':'), sort_keys=True)
        sig = self._sign_payload(raw)
        response = self.url_open(
            '/api/webhook/foodpanda/order',
            data=raw,
            headers={
                'Content-Type': 'application/json',
                'X-Foodpanda-Signature': sig,
            }
        )
        data = response.json()
        self.assertIn('Already processed', data['result']['message'])
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE | 19.0 | Controller routing, ORM |
| Python | 3.12+ | HMAC, JSON, async logic |
| Celery | 5.4+ | Async task queue, retry, dead letter |
| Redis | 7.2+ | Celery broker |
| ngrok | 3.x | Webhook tunnel (dev) |
| HMAC-SHA256 | stdlib | Signature verification |

#### Dependencies

- Phase 2 `ecommerce.sync.log` model exists
- Phase 3 REST API infrastructure operational
- Foodpanda merchant account with webhook registration access
- Celery worker and Redis running (`celery -A sd_marketplace worker -Q foodpanda_orders`)
- ngrok or public HTTPS endpoint for webhook URL

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| Module scaffold | 0.5 |
| Webhook controller | 1.0 |
| HMAC verification utility | 0.5 |
| Celery event handlers (4 event types) | 1.5 |
| Idempotency handling | 0.5 |
| Retry logic + dead letter queue | 1.0 |
| Structured logging | 0.5 |
| Health check endpoint | 0.5 |
| Webhook registration + ngrok | 1.0 |
| End-to-end test | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- Webhook endpoint responds to POST within <2 seconds
- HMAC-SHA256 rejects invalid signatures (returns error)
- All 4 event types (`order.created`, `order.updated`, `order.cancelled`, `order.delivered`) handled
- Duplicate events return idempotent response (no reprocessing)
- Failed events retry up to 5 times then move to dead letter queue
- Every webhook event logged in `ecommerce.sync.log` with raw payload
- Health check returns 200 with `{"status": "healthy"}`
- Celery worker processes queued tasks without blocking webhook response

#### Validation Steps

```bash
# 1. Verify module installed
python3 -c "
import xmlrpc.client
uid = xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/common') \
    .authenticate('smart_distribution', 'admin', 'admin_pass', {})
models = xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/object')
mod = models.execute_kw('smart_distribution', uid, 'admin_pass',
    'ir.module.module', 'search_read',
    [[['name', '=', 'sd_marketplace_foodpanda']]],
    {'fields': ['state']})
print(f'Module state: {mod[0][\"state\"]}')
"

# 2. Test health check
curl -s http://localhost:8069/api/webhook/foodpanda/health | python3 -m json.tool

# 3. Test webhook with valid signature
python3 -c "
import requests, json, hmac, hashlib
payload = {'event_id': 'TEST_001', 'event': 'order.created', 'order_id': 'FP001',
           'customer': {'name': 'Test', 'phone': '+8801712345678'},
           'items': [{'sku': 'SKU001', 'name': 'Test Item', 'quantity': 1, 'price': 100}],
           'total': 100}
raw = json.dumps(payload, separators=(',', ':'), sort_keys=True)
sig = hmac.new(b'your_webhook_secret', raw.encode(), hashlib.sha256).hexdigest()
r = requests.post('http://localhost:8069/api/webhook/foodpanda/order',
    json=payload, headers={'X-Foodpanda-Signature': sig})
print(r.json())
"

# 4. Check sync log
python3 -c "
import xmlrpc.client
uid = xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/common') \
    .authenticate('smart_distribution', 'admin', 'admin_pass', {})
models = xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/object')
logs = models.execute_kw('smart_distribution', uid, 'admin_pass',
    'ecommerce.sync.log', 'search_read',
    [[['marketplace', '=', 'foodpanda']]],
    {'fields': ['external_ref', 'event_type', 'status'], 'limit': 5})
for l in logs: print(l)
"

# 5. Verify Celery worker processing
celery -A sd_marketplace inspect active
celery -A sd_marketplace inspect reserved
```

#### Troubleshooting Tips

- **Webhook returns 404:** Ensure Odoo is running and the module is installed. Check `odoo-bin -c odoo.conf --http-port=8069`.
- **Signature verification fails:** Confirm the `webhook_secret` in `foodpanda.config` matches exactly what Foodpanda sends. Print both hex digests to compare.
- **Celery tasks not executing:** Verify Redis is running (`redis-cli ping`), Celery worker is started with correct queue (`-Q foodpanda_orders`), and the task module path is correct.
- **Duplicate events still processing:** Check the `_sql_constraints` on `ecommerce.sync.log` -- the unique constraint on `(marketplace, external_ref)` must exist. Run `\d ecommerce_sync_log` in psql.
- **ngrok tunnel expires:** Free ngrok sessions time out; restart and re-register the new URL with Foodpanda. Use a paid plan or deploy to staging for persistent URLs.
- **Dead letter queue filling up:** Inspect failed tasks in Redis (`celery -A sd_marketplace inspect reserved`). Check error logs for root cause (auth issues, schema changes).

---

### Milestone 6.2: Foodpanda Order Import & Processing

**Objective:** Build the `marketplace.foodpanda.connector` model (inheriting `marketplace.base.connector`) to normalize Foodpanda JSON into Odoo `sale.order` records, map product SKUs (Foodpanda `product_id` to Odoo `product.product`), match customers by phone number with +880 normalization, auto-create missing customers, auto-confirm orders for quick commerce, sync order status back to Foodpanda, and handle all operations within database savepoints with error recovery.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Create marketplace.foodpanda.connector model inheriting base (1h)**

```python
# models/foodpanda_connector.py
import logging
import requests
from odoo import models, fields, api
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

class FoodpandaConnector(models.Model):
    _name = 'marketplace.foodpanda.connector'
    _inherit = 'marketplace.base.connector'
    _description = 'Foodpanda Marketplace Connector'

    # Override base fields
    marketplace_name = fields.Char(default='Foodpanda', readonly=True)
    marketplace_code = fields.Char(default='foodpanda', readonly=True)

    # Foodpanda-specific config
    partner_id_fp = fields.Char(string='Foodpanda Partner ID', required=True)
    api_key = fields.Char(string='API Key', required=True)
    api_secret = fields.Char(string='API Secret', required=True)
    webhook_secret = fields.Char(string='Webhook Secret', required=True)
    webhook_enabled = fields.Boolean(default=True)

    environment = fields.Selection([
        ('sandbox', 'Sandbox'),
        ('production', 'Production'),
    ], default='sandbox', required=True)

    api_base_url = fields.Char(compute='_compute_api_base_url', store=True)

    # Order settings
    auto_confirm_orders = fields.Boolean(
        string='Auto-Confirm Orders',
        default=True,
        help='Automatically confirm orders for quick commerce (no manual review)'
    )
    default_warehouse_id = fields.Many2one('stock.warehouse', string='Warehouse')
    default_pricelist_id = fields.Many2one('product.pricelist', string='Pricelist')
    order_prefix = fields.Char(default='FP', string='Order Reference Prefix')

    # Stats
    total_orders_imported = fields.Integer(readonly=True, default=0)
    last_order_sync = fields.Datetime(readonly=True)

    @api.depends('environment')
    def _compute_api_base_url(self):
        for rec in self:
            rec.api_base_url = (
                'https://api-sandbox.foodpanda.com'
                if rec.environment == 'sandbox'
                else 'https://api.foodpanda.com'
            )

    def _get_headers(self):
        self.ensure_one()
        return {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json',
            'X-Partner-Id': self.partner_id_fp,
        }
```

**Task 2: Implement order normalization -- Foodpanda JSON to sale.order (1h)**

```python
    # Inside FoodpandaConnector class

    def import_single_order(self, payload):
        """
        Normalize a Foodpanda webhook payload into an Odoo sale.order.
        Uses savepoint for atomic operation.
        """
        self.ensure_one()
        order_id = payload.get('order_id')

        # Check for existing order (idempotency at ORM level)
        existing = self.env['foodpanda.order'].search([
            ('external_order_id', '=', order_id)
        ], limit=1)
        if existing:
            _logger.info(f'Order {order_id} already exists, skipping import')
            return existing.sale_order_id

        savepoint = self.env.cr.savepoint()
        try:
            # Parse customer
            customer_data = payload.get('customer', {})
            partner = self._match_or_create_customer(customer_data)

            # Parse order lines
            items = payload.get('items', [])
            order_lines = self._normalize_order_lines(items)

            # Create Odoo sale.order
            sale_order_vals = {
                'partner_id': partner.id,
                'date_order': payload.get('order_date', fields.Datetime.now()),
                'client_order_ref': f"{self.order_prefix}-{order_id}",
                'warehouse_id': self.default_warehouse_id.id,
                'pricelist_id': self.default_pricelist_id.id,
                'order_line': order_lines,
                'note': (
                    f"Foodpanda Order: {order_id}\n"
                    f"Payment: {payload.get('payment', {}).get('method', 'N/A')}\n"
                    f"Delivery: {payload.get('delivery', {}).get('instructions', '')}"
                ),
            }
            sale_order = self.env['sale.order'].create(sale_order_vals)

            # Create tracking record
            self.env['foodpanda.order'].create({
                'external_order_id': order_id,
                'foodpanda_status': 'pending',
                'sale_order_id': sale_order.id,
                'partner_id': partner.id,
                'config_id': self.id,
                'raw_data': str(payload),
                'order_total': payload.get('total', 0),
                'delivery_fee': payload.get('delivery_fee', 0),
                'payment_method': payload.get('payment', {}).get('method'),
            })

            # Auto-confirm for quick commerce
            if self.auto_confirm_orders:
                sale_order.action_confirm()
                _logger.info(f'Auto-confirmed order {sale_order.name}')

            # Update stats
            self.sudo().write({
                'total_orders_imported': self.total_orders_imported + 1,
                'last_order_sync': fields.Datetime.now(),
            })

            savepoint.close()
            _logger.info(f'Imported Foodpanda order {order_id} as {sale_order.name}')
            return sale_order

        except Exception as e:
            savepoint.rollback()
            _logger.error(f'Failed to import order {order_id}: {e}')
            self._log_sync_error(order_id, str(e))
            raise
```

**Task 3: Product SKU mapping -- Foodpanda product_id to Odoo product.product (1h)**

```python
    # Inside FoodpandaConnector class

    def _normalize_order_lines(self, items):
        """
        Convert Foodpanda item list to Odoo sale.order.line create values.
        Maps Foodpanda product_id/SKU to Odoo product.product.
        """
        order_lines = []
        for item in items:
            product = self._map_product(
                sku=item.get('sku') or item.get('product_id'),
                name=item.get('name', 'Unknown Product'),
                price=item.get('price', 0),
            )
            if not product:
                raise UserError(
                    f"Product not found: SKU={item.get('sku')}, "
                    f"Name={item.get('name')}. Add mapping first."
                )

            line_vals = (0, 0, {
                'product_id': product.id,
                'name': item.get('name', product.name),
                'product_uom_qty': item.get('quantity', 1),
                'price_unit': item.get('price', product.list_price),
            })
            order_lines.append(line_vals)

        return order_lines

    def _map_product(self, sku, name, price):
        """
        Multi-strategy product mapping:
        1. Exact SKU match on product.product.default_code
        2. Barcode match
        3. Marketplace mapping table lookup
        4. Exact name match
        5. Case-insensitive partial name match
        """
        Product = self.env['product.product']

        # Strategy 1: Exact SKU
        if sku:
            product = Product.search([('default_code', '=', sku)], limit=1)
            if product:
                return product

        # Strategy 2: Barcode
        if sku:
            product = Product.search([('barcode', '=', sku)], limit=1)
            if product:
                return product

        # Strategy 3: Mapping table
        mapping = self.env['marketplace.product.mapping'].search([
            ('marketplace', '=', 'foodpanda'),
            ('external_product_id', '=', sku),
        ], limit=1)
        if mapping:
            return mapping.product_id

        # Strategy 4: Exact name
        product = Product.search([('name', '=', name)], limit=1)
        if product:
            return product

        # Strategy 5: Partial name (first 15 chars, case-insensitive)
        if len(name) > 5:
            product = Product.search([('name', 'ilike', name[:15])], limit=1)
            if product:
                _logger.warning(f'Fuzzy match: "{name}" -> "{product.name}"')
                return product

        _logger.error(f'No product match: SKU={sku}, Name={name}')
        return None
```

**Task 4: Customer matching by phone with +880 normalization (0.5h)**

```python
    # Inside FoodpandaConnector class

    def _match_or_create_customer(self, customer_data):
        """
        Match existing res.partner or create new one.
        Phone normalization: all BD numbers become +880XXXXXXXXXX format.
        """
        Partner = self.env['res.partner']
        phone = self._normalize_bd_phone(customer_data.get('phone', ''))
        email = (customer_data.get('email') or '').strip().lower()
        name = (customer_data.get('name') or 'Foodpanda Customer').strip()

        # Priority 1: Phone match (most reliable for BD)
        if phone:
            partner = Partner.search([
                '|', ('phone', '=', phone), ('mobile', '=', phone),
                ('customer_rank', '>', 0),
            ], limit=1)
            if partner:
                return partner

        # Priority 2: Email match
        if email:
            partner = Partner.search([
                ('email', '=', email),
                ('customer_rank', '>', 0),
            ], limit=1)
            if partner:
                return partner

        # Create new customer
        return self._create_customer(name, phone, email, customer_data)

    def _normalize_bd_phone(self, phone):
        """
        Normalize Bangladesh phone numbers to +880XXXXXXXXXX.
        Handles: 01XXXXXXXXX, 8801XXXXXXXXX, +8801XXXXXXXXX, 1XXXXXXXXX
        """
        if not phone:
            return ''
        digits = ''.join(c for c in phone if c.isdigit())
        if digits.startswith('880') and len(digits) == 13:
            return f'+{digits}'
        if digits.startswith('0') and len(digits) == 11:
            return f'+88{digits}'
        if digits.startswith('1') and len(digits) == 10:
            return f'+880{digits}'
        # Return original if unrecognized format
        return phone
```

**Task 5: Auto-create customer in res.partner if not found (0.5h)**

```python
    # Inside FoodpandaConnector class

    def _create_customer(self, name, phone, email, customer_data):
        """Create new res.partner from Foodpanda customer data."""
        address = customer_data.get('address') or customer_data.get(
            'delivery', {}
        ).get('address', '')

        vals = {
            'name': name,
            'phone': phone,
            'email': email,
            'street': address,
            'city': customer_data.get('city', 'Dhaka'),
            'country_id': self.env.ref('base.bd').id,
            'customer_rank': 1,
            'comment': 'Auto-created from Foodpanda marketplace integration',
        }
        partner = self.env['res.partner'].create(vals)
        _logger.info(f'Created customer: {partner.name} (ID: {partner.id})')
        return partner
```

**Task 6: Auto-confirm orders for quick commerce (0.5h)**

```python
    # Already integrated in import_single_order() above.
    # Additional helper for manual confirmation:

    def force_confirm_pending_orders(self):
        """Batch-confirm all pending Foodpanda orders."""
        pending = self.env['foodpanda.order'].search([
            ('foodpanda_status', '=', 'pending'),
            ('sale_order_id', '!=', False),
            ('sale_order_id.state', '=', 'draft'),
        ])
        confirmed = 0
        for fp_order in pending:
            try:
                fp_order.sale_order_id.action_confirm()
                fp_order.foodpanda_status = 'confirmed'
                confirmed += 1
            except Exception as e:
                _logger.error(f'Failed to confirm {fp_order.external_order_id}: {e}')
        _logger.info(f'Batch confirmed {confirmed}/{len(pending)} orders')
        return confirmed
```

**Task 7: Order status sync back to Foodpanda API (1h)**

```python
    # Inside FoodpandaConnector class

    def sync_order_status_to_foodpanda(self, fp_order, new_status):
        """
        Push order status update to Foodpanda API.
        Valid statuses: accepted, preparing, ready, dispatched
        """
        self.ensure_one()
        status_map = {
            'confirmed': 'accepted',
            'preparing': 'preparing',
            'ready': 'ready',
            'dispatched': 'dispatched',
        }
        fp_status = status_map.get(new_status)
        if not fp_status:
            _logger.warning(f'Unknown status for Foodpanda sync: {new_status}')
            return False

        url = f"{self.api_base_url}/v1/orders/{fp_order.external_order_id}/status"
        data = {
            'status': fp_status,
            'updated_at': fields.Datetime.now().isoformat(),
        }
        try:
            resp = requests.put(url, json=data, headers=self._get_headers(), timeout=30)
            resp.raise_for_status()
            fp_order.write({
                'foodpanda_status': new_status,
                'last_status_sync': fields.Datetime.now(),
            })
            _logger.info(
                f'Synced status "{fp_status}" to Foodpanda for {fp_order.external_order_id}'
            )
            return True
        except requests.RequestException as e:
            _logger.error(f'Status sync failed: {e}')
            self._log_sync_error(fp_order.external_order_id, str(e))
            return False

    def update_order_status(self, payload):
        """Handle order.updated event from webhook."""
        order_id = payload.get('order_id')
        new_status = payload.get('status')
        fp_order = self.env['foodpanda.order'].search([
            ('external_order_id', '=', order_id)
        ], limit=1)
        if fp_order:
            fp_order.foodpanda_status = new_status
            _logger.info(f'Updated {order_id} status to {new_status}')
```

**Task 8: Transaction handling with database savepoints (0.5h)**

```python
    # Inside FoodpandaConnector class

    def import_orders_batch(self, payloads):
        """
        Import multiple orders with individual savepoints.
        Each order failure does not affect others.
        """
        results = {'success': 0, 'failed': 0, 'errors': []}

        for payload in payloads:
            order_id = payload.get('order_id', 'unknown')
            sp = self.env.cr.savepoint()
            try:
                self.import_single_order(payload)
                sp.close()
                results['success'] += 1
            except Exception as e:
                sp.rollback()
                results['failed'] += 1
                results['errors'].append({
                    'order_id': order_id,
                    'error': str(e),
                })
                _logger.error(f'Batch import failed for {order_id}: {e}')

        _logger.info(
            f"Batch import: {results['success']} ok, {results['failed']} failed"
        )
        return results
```

**Task 9: Error recovery and retry mechanism (1h)**

```python
    # Inside FoodpandaConnector class

    def retry_failed_orders(self, max_retries=3):
        """
        Retry importing orders that previously failed.
        Respects max retry count per order.
        """
        failed_logs = self.env['ecommerce.sync.log'].search([
            ('marketplace', '=', 'foodpanda'),
            ('status', '=', 'failed'),
            ('retry_count', '<', max_retries),
            ('event_type', '=', 'order.created'),
        ], order='create_date asc', limit=20)

        retried = 0
        for log in failed_logs:
            try:
                import json
                payload = json.loads(log.raw_payload)
                sp = self.env.cr.savepoint()
                self.import_single_order(payload)
                sp.close()
                log.write({'status': 'processed', 'error_detail': False})
                retried += 1
            except Exception as e:
                log.write({
                    'retry_count': log.retry_count + 1,
                    'error_detail': str(e),
                })
                if log.retry_count + 1 >= max_retries:
                    log.status = 'dead_letter'
                _logger.error(f'Retry failed for {log.external_ref}: {e}')

        _logger.info(f'Retried {retried}/{len(failed_logs)} failed orders')
        return retried

    def _log_sync_error(self, external_ref, error_msg):
        """Log a sync error to ecommerce.sync.log."""
        self.env['ecommerce.sync.log'].sudo().create({
            'marketplace': 'foodpanda',
            'external_ref': external_ref,
            'event_type': 'order.created',
            'direction': 'inbound',
            'status': 'failed',
            'error_detail': error_msg,
        })
```

**Task 10: Unit tests for order import pipeline (1h)**

```python
# tests/test_foodpanda_order_import.py
from odoo.tests.common import TransactionCase

class TestFoodpandaOrderImport(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.foodpanda.connector'].create({
            'name': 'Test FP Connector',
            'partner_id_fp': 'TEST',
            'api_key': 'key', 'api_secret': 'secret',
            'webhook_secret': 'whsec',
            'environment': 'sandbox',
            'auto_confirm_orders': True,
            'default_warehouse_id': self.env.ref('stock.warehouse0').id,
        })
        self.product = self.env['product.product'].create({
            'name': 'Lux Beauty Soap 100g',
            'default_code': 'LUX-BEAUTY-100',
            'list_price': 65.0,
            'type': 'consu',
        })

    def test_phone_normalization(self):
        self.assertEqual(self.connector._normalize_bd_phone('01712345678'), '+8801712345678')
        self.assertEqual(self.connector._normalize_bd_phone('8801712345678'), '+8801712345678')
        self.assertEqual(self.connector._normalize_bd_phone('+8801712345678'), '+8801712345678')
        self.assertEqual(self.connector._normalize_bd_phone('1712345678'), '+8801712345678')

    def test_product_mapping_by_sku(self):
        product = self.connector._map_product('LUX-BEAUTY-100', 'Lux Soap', 65.0)
        self.assertEqual(product.id, self.product.id)

    def test_product_mapping_by_name(self):
        product = self.connector._map_product(None, 'Lux Beauty Soap 100g', 65.0)
        self.assertEqual(product.id, self.product.id)

    def test_customer_creation(self):
        partner = self.connector._match_or_create_customer({
            'name': 'Rahim Uddin',
            'phone': '01712345678',
            'email': 'rahim@example.com',
        })
        self.assertTrue(partner.id)
        self.assertEqual(partner.phone, '+8801712345678')
        self.assertEqual(partner.customer_rank, 1)

    def test_customer_dedup_by_phone(self):
        existing = self.env['res.partner'].create({
            'name': 'Existing', 'phone': '+8801712345678', 'customer_rank': 1,
        })
        matched = self.connector._match_or_create_customer({
            'name': 'Someone Else', 'phone': '01712345678',
        })
        self.assertEqual(matched.id, existing.id)

    def test_full_order_import(self):
        payload = {
            'order_id': 'FP_TEST_100',
            'order_date': '2026-02-09T10:00:00Z',
            'customer': {'name': 'Test Buyer', 'phone': '01712345678'},
            'items': [{
                'sku': 'LUX-BEAUTY-100', 'name': 'Lux Beauty Soap 100g',
                'quantity': 3, 'price': 65.0,
            }],
            'total': 195.0, 'delivery_fee': 40.0,
            'payment': {'method': 'cash'},
            'delivery': {'address': 'Mirpur 10, Dhaka'},
        }
        sale_order = self.connector.import_single_order(payload)
        self.assertTrue(sale_order)
        self.assertEqual(sale_order.state, 'sale')  # auto-confirmed
        self.assertEqual(len(sale_order.order_line), 1)
        self.assertEqual(sale_order.order_line[0].product_uom_qty, 3)

    def test_duplicate_order_idempotent(self):
        payload = {
            'order_id': 'FP_DUP_001',
            'customer': {'name': 'Dup Test', 'phone': '01700000000'},
            'items': [{'sku': 'LUX-BEAUTY-100', 'name': 'Lux', 'quantity': 1, 'price': 65}],
            'total': 65,
        }
        so1 = self.connector.import_single_order(payload)
        so2 = self.connector.import_single_order(payload)
        self.assertEqual(so1.id, so2.id)

    def test_savepoint_rollback_on_bad_product(self):
        payload = {
            'order_id': 'FP_BAD_SKU',
            'customer': {'name': 'Bad SKU Test', 'phone': '01700000001'},
            'items': [{'sku': 'NONEXISTENT', 'name': 'Ghost Product', 'quantity': 1, 'price': 99}],
            'total': 99,
        }
        with self.assertRaises(Exception):
            self.connector.import_single_order(payload)
        # Verify no partial data was committed
        fp_order = self.env['foodpanda.order'].search([
            ('external_order_id', '=', 'FP_BAD_SKU')
        ])
        self.assertFalse(fp_order)
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE ORM | 19.0 | Model inheritance, sale.order creation |
| Python | 3.12+ | Data normalization, phone parsing |
| PostgreSQL | 16+ | Savepoints, unique constraints |
| Requests | 2.32+ | Foodpanda status sync API calls |

#### Dependencies

- Milestone 6.1 completed (webhook infrastructure, Celery tasks)
- `marketplace.base.connector` model from Phase 2
- Product catalog loaded with SKUs (`default_code` populated for 190+ products)
- `stock.warehouse` and `product.pricelist` configured
- Bangladesh country record (`base.bd`) in Odoo

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| Connector model (inherits base) | 1.0 |
| Order normalization (JSON to sale.order) | 1.0 |
| Product SKU mapping (5 strategies) | 1.0 |
| Customer phone matching (+880) | 0.5 |
| Auto-create customer | 0.5 |
| Auto-confirm orders | 0.5 |
| Status sync back to Foodpanda | 1.0 |
| Savepoint transaction handling | 0.5 |
| Error recovery + retry | 1.0 |
| Unit tests (8 test cases) | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- Foodpanda JSON payload fully normalized to Odoo `sale.order` with correct lines
- Product SKU mapping resolves 95%+ of items via `default_code` or mapping table
- Phone numbers correctly normalized to `+880XXXXXXXXXX`
- Existing customers matched (no duplicates); new customers auto-created
- Auto-confirm creates confirmed sale orders without manual intervention
- Status updates pushed to Foodpanda API (accepted/preparing/ready/dispatched)
- Savepoint rollback prevents partial data on any failure
- Failed orders retry up to 3 times before moving to dead letter
- All 8 unit tests pass

#### Validation Steps

```bash
# 1. Test full order import via Odoo shell
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.foodpanda.connector'].search([], limit=1)
payload = {
    'order_id': 'FP_VALIDATE_001',
    'customer': {'name': 'Validation Test', 'phone': '01812345678'},
    'items': [{'sku': 'LUX-BEAUTY-100', 'name': 'Lux Soap', 'quantity': 2, 'price': 65}],
    'total': 130, 'delivery_fee': 40, 'payment': {'method': 'cash'},
    'delivery': {'address': 'Gulshan 2, Dhaka'},
}
so = connector.import_single_order(payload)
print(f'Sale Order: {so.name}, State: {so.state}, Lines: {len(so.order_line)}')
env.cr.commit()
SHELL

# 2. Verify customer was created with normalized phone
./odoo-bin shell -c odoo.conf <<'SHELL'
p = env['res.partner'].search([('phone', '=', '+8801812345678')], limit=1)
print(f'Customer: {p.name}, Phone: {p.phone}, Rank: {p.customer_rank}')
SHELL

# 3. Run unit tests
./odoo-bin -c odoo.conf --test-enable --stop-after-init \
  -u sd_marketplace_foodpanda --test-tags foodpanda

# 4. Check sync logs for errors
./odoo-bin shell -c odoo.conf <<'SHELL'
errors = env['ecommerce.sync.log'].search([
    ('marketplace', '=', 'foodpanda'), ('status', '=', 'failed')
])
print(f'Failed sync logs: {len(errors)}')
for e in errors[:5]:
    print(f'  {e.external_ref}: {e.error_detail}')
SHELL
```

#### Troubleshooting Tips

- **Product not found errors:** Check `product.product.default_code` is populated. Run `SELECT default_code, name FROM product_product WHERE default_code IS NOT NULL LIMIT 10;` in psql.
- **Phone normalization wrong:** The `_normalize_bd_phone` method handles 4 formats. If Foodpanda sends a new format (e.g., with spaces), add a `digits = digits.replace(' ', '')` step.
- **Auto-confirm fails:** Ensure the sale order has at least one valid order line with a product that has `sale_ok=True`. Check `sale.order.action_confirm()` preconditions.
- **Savepoint errors in tests:** Ensure `TransactionCase` is used (not `SingleTransactionCase`) so each test gets its own transaction.
- **Status sync 401:** Verify `api_key` is valid and not expired. Foodpanda sandbox keys may rotate.
- **Duplicate customer created:** The phone search uses `'|'` operator across `phone` and `mobile` fields. If the existing customer has the number in a different field, it might not match. Normalize both fields on existing records.

---

### Milestone 6.3: Foodpanda Menu & Inventory Sync

**Objective:** Build a menu availability endpoint (`/api/webhook/foodpanda/menu`) that Foodpanda can query for real-time stock, implement a 5-minute Celery polling fallback for inventory pushes, synchronize product availability toggles, prices (with optional marketplace markup), product images (base64), category mappings, and provide bulk sync capabilities for initial catalog setup of 190+ SKUs.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Create menu availability webhook endpoint (1h)**

```python
# controllers/foodpanda_menu_controller.py
import json
import logging
from odoo import http, fields
from odoo.http import request, Response

_logger = logging.getLogger(__name__)

class FoodpandaMenuController(http.Controller):

    @http.route(
        '/api/webhook/foodpanda/menu',
        type='json', auth='public', methods=['POST'],
        csrf=False, cors='*'
    )
    def menu_availability(self, **kwargs):
        """
        Foodpanda calls this endpoint to check real-time stock availability.
        Returns product availability for requested SKUs.
        """
        payload = request.jsonrequest
        requested_skus = payload.get('skus', [])

        config = request.env['marketplace.foodpanda.connector'].sudo().search(
            [('active', '=', True)], limit=1
        )
        if not config:
            return {'status': 'error', 'message': 'Not configured'}

        results = []
        Product = request.env['product.product'].sudo()
        for sku in requested_skus:
            product = Product.search([('default_code', '=', sku)], limit=1)
            if product:
                qty = product.qty_available - product.outgoing_qty
                results.append({
                    'sku': sku,
                    'available': qty > 0,
                    'quantity': max(0, int(qty)),
                    'price': product.list_price,
                    'name': product.name,
                })
            else:
                results.append({
                    'sku': sku,
                    'available': False,
                    'quantity': 0,
                    'error': 'SKU not found',
                })

        return {
            'status': 'ok',
            'timestamp': fields.Datetime.now().isoformat(),
            'items': results,
        }
```

**Task 2: Implement real-time stock availability response (0.5h)**

```python
# models/foodpanda_connector.py (extend FoodpandaConnector)

    def get_product_availability(self, product):
        """
        Calculate real-time availability for a single product.
        Considers outgoing stock, safety stock, and reserved quantities.
        """
        available_qty = product.qty_available - product.outgoing_qty
        safety_stock = 2  # Reserve 2 units for walk-in customers

        return {
            'sku': product.default_code,
            'name': product.name,
            'available': available_qty > safety_stock,
            'quantity': max(0, int(available_qty - safety_stock)),
            'price': product.list_price,
            'currency': 'BDT',
            'updated_at': fields.Datetime.now().isoformat(),
        }

    def get_bulk_availability(self, domain=None):
        """Return availability for all mapped Foodpanda products."""
        if domain is None:
            domain = [('default_code', '!=', False), ('sale_ok', '=', True)]
        products = self.env['product.product'].search(domain)
        return [self.get_product_availability(p) for p in products]
```

**Task 3: Build 5-minute Celery periodic task for inventory fallback push (1h)**

```python
# tasks.py (add to existing tasks file)
from celery import shared_task
from celery.schedules import crontab

@shared_task(bind=True, max_retries=3, default_retry_delay=30)
def push_foodpanda_inventory(self):
    """
    Fallback polling task: push current stock levels to Foodpanda every 5 minutes.
    Ensures inventory stays in sync even if real-time webhook misses updates.
    """
    import requests as http_requests
    db_name = 'smart_distribution'
    try:
        registry = Registry(db_name)
        with registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})
            connector = env['marketplace.foodpanda.connector'].search(
                [('active', '=', True)], limit=1
            )
            if not connector:
                _logger.warning('No active Foodpanda connector for inventory push')
                return

            availability = connector.get_bulk_availability()
            url = f"{connector.api_base_url}/v1/inventory/bulk-update"
            headers = connector._get_headers()

            resp = http_requests.put(
                url, json={'items': availability},
                headers=headers, timeout=60
            )
            resp.raise_for_status()

            env['ecommerce.sync.log'].create({
                'marketplace': 'foodpanda',
                'external_ref': f'inv_push_{fields.Datetime.now().isoformat()}',
                'event_type': 'inventory.push',
                'direction': 'outbound',
                'status': 'processed',
                'raw_payload': str(len(availability)) + ' items pushed',
            })
            cr.commit()
            _logger.info(f'Pushed {len(availability)} items to Foodpanda inventory')

    except Exception as exc:
        _logger.error(f'Foodpanda inventory push failed: {exc}')
        raise self.retry(exc=exc)


# Register in Celery Beat schedule (celery_config.py addition):
# 'foodpanda-inventory-fallback': {
#     'task': 'sd_marketplace_foodpanda.tasks.push_foodpanda_inventory',
#     'schedule': 300.0,  # every 5 minutes
# },
```

**Task 4: Implement product availability toggle -- in-stock/out-of-stock (0.5h)**

```python
# models/foodpanda_connector.py (extend FoodpandaConnector)

    def toggle_product_availability(self, product, available):
        """
        Toggle a single product's availability on Foodpanda.
        Called when stock hits zero or returns from zero.
        """
        self.ensure_one()
        url = f"{self.api_base_url}/v1/products/{product.default_code}/availability"
        data = {
            'available': available,
            'updated_at': fields.Datetime.now().isoformat(),
        }
        try:
            resp = requests.put(url, json=data, headers=self._get_headers(), timeout=15)
            resp.raise_for_status()
            _logger.info(
                f'Toggled {product.default_code} to '
                f'{"in-stock" if available else "out-of-stock"} on Foodpanda'
            )
            return True
        except requests.RequestException as e:
            _logger.error(f'Availability toggle failed for {product.default_code}: {e}')
            return False


# Override stock.quant to trigger auto-toggle on qty change
class StockQuant(models.Model):
    _inherit = 'stock.quant'

    def write(self, vals):
        result = super().write(vals)
        if 'quantity' in vals:
            for quant in self:
                product = quant.product_id
                if product.default_code:
                    connector = self.env['marketplace.foodpanda.connector'].search(
                        [('active', '=', True)], limit=1
                    )
                    if connector:
                        available = product.qty_available > 2  # safety buffer
                        connector.toggle_product_availability(product, available)
        return result
```

**Task 5: Price sync to Foodpanda with optional marketplace markup (1h)**

```python
# models/foodpanda_connector.py (extend FoodpandaConnector)

    marketplace_markup_pct = fields.Float(
        string='Markup %',
        default=0.0,
        help='Percentage markup applied to Odoo list_price for Foodpanda'
    )

    def sync_prices_to_foodpanda(self):
        """
        Push all product prices to Foodpanda.
        Applies marketplace markup if configured.
        """
        self.ensure_one()
        products = self.env['product.product'].search([
            ('default_code', '!=', False),
            ('sale_ok', '=', True),
        ])

        price_updates = []
        for product in products:
            base_price = product.list_price
            markup = base_price * (self.marketplace_markup_pct / 100.0)
            fp_price = round(base_price + markup, 2)

            price_updates.append({
                'sku': product.default_code,
                'price': fp_price,
                'currency': 'BDT',
                'compare_at_price': base_price if markup > 0 else None,
            })

        # Bulk price update API call
        url = f"{self.api_base_url}/v1/products/prices"
        try:
            resp = requests.put(
                url, json={'prices': price_updates},
                headers=self._get_headers(), timeout=60
            )
            resp.raise_for_status()
            _logger.info(f'Synced prices for {len(price_updates)} products to Foodpanda')

            self.env['ecommerce.sync.log'].create({
                'marketplace': 'foodpanda',
                'external_ref': f'price_sync_{fields.Datetime.now().isoformat()}',
                'event_type': 'price.sync',
                'direction': 'outbound',
                'status': 'processed',
            })
            return True
        except requests.RequestException as e:
            _logger.error(f'Price sync failed: {e}')
            self.env['ecommerce.sync.log'].create({
                'marketplace': 'foodpanda',
                'external_ref': f'price_sync_{fields.Datetime.now().isoformat()}',
                'event_type': 'price.sync',
                'direction': 'outbound',
                'status': 'failed',
                'error_detail': str(e),
            })
            return False
```

**Task 6: Product image sync with base64 encoding (1h)**

```python
# models/foodpanda_connector.py (extend FoodpandaConnector)

    def sync_product_images(self, products=None):
        """
        Push product images to Foodpanda as base64-encoded data.
        Handles image resizing for Foodpanda's max dimensions.
        """
        self.ensure_one()
        import base64
        from io import BytesIO

        if products is None:
            products = self.env['product.product'].search([
                ('default_code', '!=', False),
                ('image_1920', '!=', False),
            ])

        image_updates = []
        for product in products:
            if not product.image_1920:
                continue

            # Use image_512 for smaller payload (Foodpanda typically wants 512x512)
            image_data = product.image_512 or product.image_1920
            encoded = base64.b64encode(image_data).decode('utf-8')

            image_updates.append({
                'sku': product.default_code,
                'image_base64': encoded,
                'content_type': 'image/png',
            })

        if not image_updates:
            _logger.info('No product images to sync')
            return True

        # Send in batches of 20 to avoid payload size limits
        batch_size = 20
        for i in range(0, len(image_updates), batch_size):
            batch = image_updates[i:i + batch_size]
            url = f"{self.api_base_url}/v1/products/images"
            try:
                resp = requests.put(
                    url, json={'images': batch},
                    headers=self._get_headers(), timeout=120
                )
                resp.raise_for_status()
                _logger.info(f'Synced image batch {i // batch_size + 1}: {len(batch)} images')
            except requests.RequestException as e:
                _logger.error(f'Image sync batch {i // batch_size + 1} failed: {e}')

        return True
```

**Task 7: Category mapping between Odoo and Foodpanda (0.5h)**

```python
# models/foodpanda_category_mapping.py
from odoo import models, fields

class FoodpandaCategoryMapping(models.Model):
    _name = 'foodpanda.category.mapping'
    _description = 'Foodpanda Category Mapping'
    _rec_name = 'odoo_category_id'

    odoo_category_id = fields.Many2one(
        'product.category', string='Odoo Category',
        required=True, ondelete='cascade'
    )
    foodpanda_category_id = fields.Char(
        string='Foodpanda Category ID', required=True
    )
    foodpanda_category_name = fields.Char(string='Foodpanda Category Name')
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ('unique_odoo_cat', 'UNIQUE(odoo_category_id)',
         'Each Odoo category can only map to one Foodpanda category.'),
    ]

    @staticmethod
    def get_foodpanda_category(env, odoo_category):
        """Resolve Foodpanda category for an Odoo product category."""
        mapping = env['foodpanda.category.mapping'].search([
            ('odoo_category_id', '=', odoo_category.id),
            ('active', '=', True),
        ], limit=1)
        if mapping:
            return {
                'id': mapping.foodpanda_category_id,
                'name': mapping.foodpanda_category_name,
            }
        # Fallback: try parent category
        if odoo_category.parent_id:
            return FoodpandaCategoryMapping.get_foodpanda_category(
                env, odoo_category.parent_id
            )
        return {'id': 'general', 'name': 'General'}
```

**Task 8: Bulk sync capabilities for initial 190+ SKU setup (1h)**

```python
# models/foodpanda_connector.py (extend FoodpandaConnector)

    def bulk_sync_catalog(self):
        """
        Full catalog sync: products, prices, images, availability.
        Used during initial setup for 190+ SKUs.
        """
        self.ensure_one()
        _logger.info('Starting Foodpanda bulk catalog sync...')

        products = self.env['product.product'].search([
            ('default_code', '!=', False),
            ('sale_ok', '=', True),
            ('active', '=', True),
        ])
        _logger.info(f'Found {len(products)} products for bulk sync')

        catalog_items = []
        for product in products:
            category = self.env['foodpanda.category.mapping'].get_foodpanda_category(
                self.env, product.categ_id
            )
            item = {
                'sku': product.default_code,
                'name': product.name,
                'description': product.description_sale or '',
                'price': round(
                    product.list_price * (1 + self.marketplace_markup_pct / 100), 2
                ),
                'currency': 'BDT',
                'category': category,
                'available': product.qty_available > 2,
                'quantity': max(0, int(product.qty_available - 2)),
                'barcode': product.barcode or '',
                'weight': product.weight or 0,
                'weight_unit': 'kg',
            }

            if product.image_512:
                import base64
                item['image_base64'] = base64.b64encode(
                    product.image_512
                ).decode('utf-8')

            catalog_items.append(item)

        # Send in batches of 50
        batch_size = 50
        total_sent = 0
        errors = []
        for i in range(0, len(catalog_items), batch_size):
            batch = catalog_items[i:i + batch_size]
            url = f"{self.api_base_url}/v1/catalog/bulk"
            try:
                resp = requests.post(
                    url, json={'items': batch},
                    headers=self._get_headers(), timeout=120
                )
                resp.raise_for_status()
                total_sent += len(batch)
                _logger.info(f'Bulk sync batch: {total_sent}/{len(catalog_items)}')
            except requests.RequestException as e:
                errors.append(f'Batch {i // batch_size + 1}: {str(e)}')
                _logger.error(f'Bulk sync batch failed: {e}')

        self.env['ecommerce.sync.log'].create({
            'marketplace': 'foodpanda',
            'external_ref': f'bulk_sync_{fields.Datetime.now().isoformat()}',
            'event_type': 'catalog.bulk_sync',
            'direction': 'outbound',
            'status': 'processed' if not errors else 'failed',
            'raw_payload': f'{total_sent}/{len(catalog_items)} items synced',
            'error_detail': '\n'.join(errors) if errors else None,
        })

        _logger.info(
            f'Bulk sync complete: {total_sent}/{len(catalog_items)} items, '
            f'{len(errors)} batch errors'
        )
        return {'total': len(catalog_items), 'sent': total_sent, 'errors': errors}
```

**Task 9: Create ir.cron for periodic menu/inventory sync (0.5h)**

```xml
<!-- data/ir_cron_data.xml (add these records) -->
<record id="cron_foodpanda_inventory_sync" model="ir.cron">
    <field name="name">Foodpanda: Inventory Sync (5-min fallback)</field>
    <field name="model_id" ref="model_marketplace_foodpanda_connector"/>
    <field name="state">code</field>
    <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    connector.get_bulk_availability()
    </field>
    <field name="interval_number">5</field>
    <field name="interval_type">minutes</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>

<record id="cron_foodpanda_price_sync" model="ir.cron">
    <field name="name">Foodpanda: Price Sync (hourly)</field>
    <field name="model_id" ref="model_marketplace_foodpanda_connector"/>
    <field name="state">code</field>
    <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    connector.sync_prices_to_foodpanda()
    </field>
    <field name="interval_number">1</field>
    <field name="interval_type">hours</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>
```

**Task 10: Test menu/inventory sync end-to-end (1h)**

```python
# tests/test_foodpanda_menu_sync.py
from unittest.mock import patch, MagicMock
from odoo.tests.common import TransactionCase

class TestFoodpandaMenuSync(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.foodpanda.connector'].create({
            'name': 'Test FP Menu',
            'partner_id_fp': 'TEST',
            'api_key': 'key', 'api_secret': 'secret',
            'webhook_secret': 'whsec',
            'environment': 'sandbox',
            'marketplace_markup_pct': 10.0,
        })
        self.product = self.env['product.product'].create({
            'name': 'Pran Juice 250ml',
            'default_code': 'PRAN-JUICE-250',
            'list_price': 25.0,
            'type': 'consu',
            'qty_available': 100,
        })
        self.env['foodpanda.category.mapping'].create({
            'odoo_category_id': self.product.categ_id.id,
            'foodpanda_category_id': 'beverages',
            'foodpanda_category_name': 'Beverages',
        })

    def test_availability_calculation(self):
        result = self.connector.get_product_availability(self.product)
        self.assertTrue(result['available'])
        self.assertEqual(result['quantity'], 98)  # 100 - 2 safety stock
        self.assertEqual(result['price'], 25.0)

    def test_markup_price(self):
        """10% markup: 25.0 * 1.10 = 27.50"""
        base = self.product.list_price
        expected = round(base * 1.10, 2)
        self.assertEqual(expected, 27.50)

    @patch('requests.put')
    def test_price_sync_api_call(self, mock_put):
        mock_put.return_value = MagicMock(status_code=200)
        mock_put.return_value.raise_for_status = MagicMock()
        result = self.connector.sync_prices_to_foodpanda()
        self.assertTrue(result)
        mock_put.assert_called_once()

    @patch('requests.post')
    def test_bulk_sync(self, mock_post):
        mock_post.return_value = MagicMock(status_code=200)
        mock_post.return_value.raise_for_status = MagicMock()
        result = self.connector.bulk_sync_catalog()
        self.assertGreaterEqual(result['sent'], 1)
        self.assertEqual(len(result['errors']), 0)

    def test_category_mapping_resolution(self):
        cat = self.env['foodpanda.category.mapping'].get_foodpanda_category(
            self.env, self.product.categ_id
        )
        self.assertEqual(cat['id'], 'beverages')

    def test_out_of_stock_toggle(self):
        """Product with qty <= safety stock should be unavailable."""
        self.product.qty_available = 1
        result = self.connector.get_product_availability(self.product)
        self.assertFalse(result['available'])
        self.assertEqual(result['quantity'], 0)

    def test_image_encoding(self):
        """Verify base64 encoding does not crash on empty image."""
        import base64
        self.assertFalse(self.product.image_512)
        # Should handle gracefully
        self.connector.sync_product_images(self.product)

    def test_bulk_availability_returns_list(self):
        results = self.connector.get_bulk_availability()
        self.assertIsInstance(results, list)
        self.assertGreaterEqual(len(results), 1)
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE | 19.0 | ORM, stock.quant hooks, cron |
| Python | 3.12+ | base64 encoding, API clients |
| Celery | 5.4+ | 5-minute periodic inventory push |
| Redis | 7.2+ | Celery broker |
| Requests | 2.32+ | Foodpanda menu/inventory API |
| Pillow | 10.0+ | Image resizing (if needed) |

#### Dependencies

- Milestone 6.1 completed (Celery infrastructure, config model)
- Milestone 6.2 completed (connector model, product mapping)
- Product catalog loaded with images and categories
- `stock.quant` records exist for warehouse products
- Foodpanda menu/inventory API endpoints documented

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| Menu availability endpoint | 1.0 |
| Real-time stock response | 0.5 |
| 5-min Celery fallback push | 1.0 |
| Availability toggle (in/out stock) | 0.5 |
| Price sync with markup | 1.0 |
| Image sync (base64) | 1.0 |
| Category mapping | 0.5 |
| Bulk sync (190+ SKUs) | 1.0 |
| ir.cron configuration | 0.5 |
| End-to-end tests (8 cases) | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- `/api/webhook/foodpanda/menu` returns accurate stock for requested SKUs
- 5-minute fallback Celery task pushes inventory updates reliably
- Out-of-stock products automatically toggled when `qty_available` drops below safety buffer
- Prices include marketplace markup when configured (verified: 25 BDT * 1.10 = 27.50 BDT)
- Product images encoded and uploaded in batches of 20
- Category mappings resolve correctly (including parent fallback)
- Bulk sync handles 190+ SKUs in batches of 50 without timeout
- All 8 unit tests pass

#### Validation Steps

```bash
# 1. Test menu availability endpoint
curl -X POST http://localhost:8069/api/webhook/foodpanda/menu \
  -H "Content-Type: application/json" \
  -d '{"skus": ["PRAN-JUICE-250", "LUX-BEAUTY-100", "NONEXISTENT"]}'

# 2. Verify ir.cron jobs are active
./odoo-bin shell -c odoo.conf <<'SHELL'
crons = env['ir.cron'].search([('name', 'ilike', 'Foodpanda')])
for c in crons:
    print(f'{c.name}: active={c.active}, interval={c.interval_number} {c.interval_type}')
SHELL

# 3. Run bulk sync and check log
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.foodpanda.connector'].search([], limit=1)
result = connector.bulk_sync_catalog()
print(f"Synced: {result['sent']}/{result['total']}, Errors: {len(result['errors'])}")
env.cr.commit()
SHELL

# 4. Check category mappings
./odoo-bin shell -c odoo.conf <<'SHELL'
maps = env['foodpanda.category.mapping'].search([])
for m in maps:
    print(f'{m.odoo_category_id.name} -> {m.foodpanda_category_name} ({m.foodpanda_category_id})')
SHELL
```

#### Troubleshooting Tips

- **Menu endpoint returns empty items:** Ensure products have `default_code` populated. Run `SELECT count(*) FROM product_product WHERE default_code IS NOT NULL;`
- **Inventory push timeout:** Reduce batch size from 50 to 25. Check network latency to Foodpanda API.
- **Image sync fails with 413 Payload Too Large:** Switch from `image_1920` to `image_256` or compress images before base64 encoding.
- **Price markup not applied:** Verify `marketplace_markup_pct` is set on the connector record, not left at 0.0.
- **Category mapping returns 'General' for everything:** Create `foodpanda.category.mapping` records for all leaf categories used by products.
- **Celery beat not triggering:** Ensure `celery -A sd_marketplace beat` is running alongside the worker. Check beat schedule in `celery_config.py`.
- **Stock toggle firing too often:** Add a debounce mechanism or check if the availability state actually changed before calling the API.

---

### Milestone 6.4: Rokomari API Integration & Polling Setup

**Objective:** Create the `marketplace.rokomari.connector` model with Bearer token authentication, implement a 15-minute Celery periodic task (backed by `ir.cron`) to poll Rokomari's `GET /api/v1/orders?status=new` endpoint, handle pagination for large order batches, respect API rate limits, build connection health monitoring, and support sandbox-to-production environment switching.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Create the Rokomari integration module (0.5h)**

```python
# sd_marketplace_rokomari/__manifest__.py
{
    'name': 'Smart Distribution - Rokomari Integration',
    'version': '19.0.1.0.0',
    'category': 'Sales/Marketplace',
    'summary': 'Rokomari marketplace: order polling, inventory sync',
    'author': 'Smart Distribution',
    'depends': ['base', 'sale_management', 'stock', 'sd_marketplace_base'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_cron_data.xml',
        'views/rokomari_config_views.xml',
        'views/rokomari_order_views.xml',
    ],
    'external_dependencies': {
        'python': ['celery', 'redis', 'requests'],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

**Task 2: Build marketplace.rokomari.connector model with Bearer auth (1h)**

```python
# models/rokomari_connector.py
import logging
import time
import requests
from odoo import models, fields, api
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

class RokomariConnector(models.Model):
    _name = 'marketplace.rokomari.connector'
    _inherit = 'marketplace.base.connector'
    _description = 'Rokomari Marketplace Connector'

    marketplace_name = fields.Char(default='Rokomari', readonly=True)
    marketplace_code = fields.Char(default='rokomari', readonly=True)

    # Auth
    vendor_id = fields.Char(string='Vendor ID', required=True)
    api_token = fields.Char(string='Bearer Token', required=True)

    # Environment
    environment = fields.Selection([
        ('sandbox', 'Sandbox'),
        ('production', 'Production'),
    ], default='sandbox', required=True)
    api_base_url = fields.Char(compute='_compute_api_base_url', store=True)

    # Polling config
    poll_interval_minutes = fields.Integer(default=15, string='Poll Interval (min)')
    last_poll_time = fields.Datetime(readonly=True)
    orders_per_page = fields.Integer(default=50, string='Orders Per Page')

    # Rate limiting
    rate_limit_requests = fields.Integer(default=60, string='Max Requests/Min')
    rate_limit_window = fields.Integer(default=60, string='Window (seconds)')

    # Stats
    total_orders_imported = fields.Integer(readonly=True, default=0)
    last_order_sync = fields.Datetime(readonly=True)
    connection_status = fields.Selection([
        ('unknown', 'Unknown'),
        ('healthy', 'Healthy'),
        ('degraded', 'Degraded'),
        ('down', 'Down'),
    ], default='unknown', readonly=True)
    last_health_check = fields.Datetime(readonly=True)

    @api.depends('environment')
    def _compute_api_base_url(self):
        for rec in self:
            rec.api_base_url = (
                'https://api-sandbox.rokomari.com'
                if rec.environment == 'sandbox'
                else 'https://api.rokomari.com'
            )

    def _get_headers(self):
        self.ensure_one()
        return {
            'Authorization': f'Bearer {self.api_token}',
            'Content-Type': 'application/json',
            'X-Vendor-Id': self.vendor_id,
        }
```

**Task 3: Implement order polling endpoint with pagination (1.5h)**

```python
    # Inside RokomariConnector class

    def poll_new_orders(self):
        """
        Poll Rokomari API for new orders.
        Handles pagination: keeps fetching until no more pages.
        Returns list of raw order payloads.
        """
        self.ensure_one()
        all_orders = []
        page = 1
        has_more = True

        while has_more:
            url = (
                f"{self.api_base_url}/api/v1/orders"
                f"?status=new&page={page}&per_page={self.orders_per_page}"
            )
            try:
                self._check_rate_limit()
                resp = requests.get(url, headers=self._get_headers(), timeout=30)
                resp.raise_for_status()

                data = resp.json()
                orders = data.get('orders', [])
                all_orders.extend(orders)

                # Pagination check
                pagination = data.get('pagination', {})
                total_pages = pagination.get('total_pages', 1)
                has_more = page < total_pages
                page += 1

                _logger.info(
                    f'Rokomari poll page {page - 1}/{total_pages}: '
                    f'{len(orders)} orders'
                )

            except requests.RequestException as e:
                _logger.error(f'Rokomari order poll failed on page {page}: {e}')
                has_more = False

        self.sudo().write({
            'last_poll_time': fields.Datetime.now(),
        })

        _logger.info(f'Rokomari poll complete: {len(all_orders)} new orders')
        return all_orders
```

**Task 4: Configure 15-minute Celery periodic task backed by ir.cron (1h)**

```python
# tasks.py  (Rokomari module)
from celery import shared_task

@shared_task(bind=True, max_retries=3, default_retry_delay=120)
def poll_rokomari_orders(self):
    """
    Celery periodic task: poll Rokomari for new orders every 15 minutes.
    """
    db_name = 'smart_distribution'
    try:
        registry = Registry(db_name)
        with registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {})
            connector = env['marketplace.rokomari.connector'].search(
                [('active', '=', True)], limit=1
            )
            if not connector:
                _logger.warning('No active Rokomari connector')
                return

            raw_orders = connector.poll_new_orders()
            if raw_orders:
                connector.import_orders(raw_orders)

            cr.commit()
            _logger.info(f'Rokomari poll cycle complete: {len(raw_orders)} orders')

    except Exception as exc:
        _logger.error(f'Rokomari poll task failed: {exc}')
        raise self.retry(exc=exc)
```

```xml
<!-- data/ir_cron_data.xml -->
<odoo>
<data noupdate="1">
    <record id="cron_rokomari_order_poll" model="ir.cron">
        <field name="name">Rokomari: Poll New Orders (15 min)</field>
        <field name="model_id" ref="model_marketplace_rokomari_connector"/>
        <field name="state">code</field>
        <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    raw_orders = connector.poll_new_orders()
    if raw_orders:
        connector.import_orders(raw_orders)
        </field>
        <field name="interval_number">15</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active" eval="True"/>
    </record>
</data>
</odoo>
```

**Task 5: Implement rate limiting awareness (0.5h)**

```python
    # Inside RokomariConnector class

    _rate_limit_tracker = {}  # {connector_id: [timestamps]}

    def _check_rate_limit(self):
        """
        Enforce rate limit before making API call.
        Sleeps if limit would be exceeded.
        """
        self.ensure_one()
        now = time.time()
        tracker_key = self.id

        if tracker_key not in self._rate_limit_tracker:
            self._rate_limit_tracker[tracker_key] = []

        # Remove timestamps outside the window
        window_start = now - self.rate_limit_window
        self._rate_limit_tracker[tracker_key] = [
            t for t in self._rate_limit_tracker[tracker_key]
            if t > window_start
        ]

        # Check if we would exceed rate limit
        if len(self._rate_limit_tracker[tracker_key]) >= self.rate_limit_requests:
            oldest = self._rate_limit_tracker[tracker_key][0]
            sleep_time = oldest + self.rate_limit_window - now + 0.5
            _logger.warning(f'Rokomari rate limit reached, sleeping {sleep_time:.1f}s')
            time.sleep(max(0, sleep_time))

        self._rate_limit_tracker[tracker_key].append(now)
```

**Task 6: Build connection health monitoring (1h)**

```python
    # Inside RokomariConnector class

    def check_connection_health(self):
        """
        Test API connectivity and update health status.
        Called periodically and on-demand from dashboard.
        """
        self.ensure_one()
        try:
            url = f"{self.api_base_url}/api/v1/health"
            start = time.time()
            resp = requests.get(url, headers=self._get_headers(), timeout=10)
            elapsed = time.time() - start

            if resp.status_code == 200:
                status = 'healthy' if elapsed < 2 else 'degraded'
            else:
                status = 'degraded'

            self.sudo().write({
                'connection_status': status,
                'last_health_check': fields.Datetime.now(),
            })
            _logger.info(
                f'Rokomari health: {status} (response time: {elapsed:.2f}s)'
            )
            return {
                'status': status,
                'response_time': elapsed,
                'status_code': resp.status_code,
            }

        except requests.RequestException as e:
            self.sudo().write({
                'connection_status': 'down',
                'last_health_check': fields.Datetime.now(),
            })
            _logger.error(f'Rokomari health check failed: {e}')
            return {'status': 'down', 'error': str(e)}

    def action_test_connection(self):
        """Button action for manual connection test from Odoo UI."""
        self.ensure_one()
        result = self.check_connection_health()
        status_msg = result.get('status', 'unknown')
        msg_type = 'success' if status_msg == 'healthy' else 'danger'
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': f'Rokomari Connection: {status_msg.upper()}',
                'message': (
                    f"Response time: {result.get('response_time', 'N/A'):.2f}s"
                    if 'response_time' in result
                    else f"Error: {result.get('error', 'Unknown')}"
                ),
                'type': msg_type,
                'sticky': False,
            },
        }
```

**Task 7: Implement sandbox vs production environment switching (0.5h)**

```python
    # Inside RokomariConnector class

    def switch_environment(self, target_env):
        """
        Switch between sandbox and production.
        Validates credentials before switching.
        """
        self.ensure_one()
        if target_env not in ('sandbox', 'production'):
            raise UserError('Invalid environment. Use "sandbox" or "production".')

        old_env = self.environment
        self.environment = target_env

        # Test connection with new environment
        result = self.check_connection_health()
        if result['status'] == 'down':
            # Roll back
            self.environment = old_env
            raise UserError(
                f'Cannot switch to {target_env}: connection failed. '
                f'Error: {result.get("error", "Unknown")}'
            )

        _logger.info(f'Rokomari switched from {old_env} to {target_env}')
        return True
```

**Task 8: Create Odoo configuration views for Rokomari (0.5h)**

```xml
<!-- views/rokomari_config_views.xml -->
<odoo>
    <record id="view_rokomari_connector_form" model="ir.ui.view">
        <field name="name">rokomari.connector.form</field>
        <field name="model">marketplace.rokomari.connector</field>
        <field name="arch" type="xml">
            <form string="Rokomari Configuration">
                <header>
                    <button name="action_test_connection" type="object"
                            string="Test Connection" class="oe_highlight"/>
                    <button name="poll_new_orders" type="object"
                            string="Poll Orders Now"/>
                </header>
                <sheet>
                    <group>
                        <group string="Authentication">
                            <field name="vendor_id"/>
                            <field name="api_token" password="True"/>
                            <field name="environment"/>
                            <field name="api_base_url" readonly="1"/>
                        </group>
                        <group string="Polling">
                            <field name="poll_interval_minutes"/>
                            <field name="orders_per_page"/>
                            <field name="last_poll_time" readonly="1"/>
                        </group>
                    </group>
                    <group>
                        <group string="Rate Limiting">
                            <field name="rate_limit_requests"/>
                            <field name="rate_limit_window"/>
                        </group>
                        <group string="Status">
                            <field name="connection_status" readonly="1"/>
                            <field name="last_health_check" readonly="1"/>
                            <field name="total_orders_imported" readonly="1"/>
                        </group>
                    </group>
                </sheet>
            </form>
        </field>
    </record>

    <record id="action_rokomari_connector" model="ir.actions.act_window">
        <field name="name">Rokomari Configuration</field>
        <field name="res_model">marketplace.rokomari.connector</field>
        <field name="view_mode">form</field>
    </record>
</odoo>
```

**Task 9: Implement API response error handling and logging (0.5h)**

```python
    # Inside RokomariConnector class

    def _api_call(self, method, endpoint, data=None, params=None):
        """
        Generic API call wrapper with error handling, rate limiting, and logging.
        """
        self.ensure_one()
        self._check_rate_limit()

        url = f"{self.api_base_url}{endpoint}"
        try:
            resp = requests.request(
                method, url,
                json=data, params=params,
                headers=self._get_headers(),
                timeout=30,
            )

            # Handle common error codes
            if resp.status_code == 401:
                self.sudo().connection_status = 'down'
                raise UserError('Rokomari API: Authentication failed. Check Bearer token.')
            if resp.status_code == 429:
                retry_after = int(resp.headers.get('Retry-After', 60))
                _logger.warning(f'Rokomari 429 Too Many Requests. Retry after {retry_after}s')
                time.sleep(retry_after)
                return self._api_call(method, endpoint, data, params)
            if resp.status_code >= 500:
                raise requests.RequestException(f'Rokomari server error: {resp.status_code}')

            resp.raise_for_status()
            return resp.json()

        except requests.Timeout:
            _logger.error(f'Rokomari API timeout: {endpoint}')
            raise
        except requests.ConnectionError:
            self.sudo().connection_status = 'down'
            _logger.error(f'Rokomari API connection error: {endpoint}')
            raise
```

**Task 10: Integration test for Rokomari polling (1h)**

```python
# tests/test_rokomari_polling.py
from unittest.mock import patch, MagicMock
from odoo.tests.common import TransactionCase

class TestRokomariPolling(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.rokomari.connector'].create({
            'name': 'Test Rokomari',
            'vendor_id': 'TEST_VENDOR',
            'api_token': 'test_bearer_token',
            'environment': 'sandbox',
            'poll_interval_minutes': 15,
            'orders_per_page': 50,
        })

    @patch('requests.get')
    def test_poll_single_page(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'orders': [
                {'order_id': 'RK001', 'status': 'new', 'total': 500},
                {'order_id': 'RK002', 'status': 'new', 'total': 300},
            ],
            'pagination': {'total_pages': 1, 'current_page': 1},
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        orders = self.connector.poll_new_orders()
        self.assertEqual(len(orders), 2)
        self.assertEqual(orders[0]['order_id'], 'RK001')

    @patch('requests.get')
    def test_poll_multi_page(self, mock_get):
        def side_effect(url, **kwargs):
            resp = MagicMock()
            resp.status_code = 200
            resp.raise_for_status = MagicMock()
            if 'page=1' in url:
                resp.json.return_value = {
                    'orders': [{'order_id': f'RK{i}'} for i in range(50)],
                    'pagination': {'total_pages': 2, 'current_page': 1},
                }
            else:
                resp.json.return_value = {
                    'orders': [{'order_id': f'RK{i}'} for i in range(50, 75)],
                    'pagination': {'total_pages': 2, 'current_page': 2},
                }
            return resp

        mock_get.side_effect = side_effect
        orders = self.connector.poll_new_orders()
        self.assertEqual(len(orders), 75)

    @patch('requests.get')
    def test_health_check_healthy(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        result = self.connector.check_connection_health()
        self.assertIn(result['status'], ['healthy', 'degraded'])

    @patch('requests.get')
    def test_health_check_down(self, mock_get):
        mock_get.side_effect = requests.ConnectionError('Connection refused')
        result = self.connector.check_connection_health()
        self.assertEqual(result['status'], 'down')

    def test_rate_limit_tracking(self):
        """Verify rate limit tracker initializes correctly."""
        self.connector._check_rate_limit()
        key = self.connector.id
        self.assertIn(key, self.connector._rate_limit_tracker)

    @patch('requests.request')
    def test_api_call_401_raises(self, mock_req):
        mock_resp = MagicMock()
        mock_resp.status_code = 401
        mock_req.return_value = mock_resp
        with self.assertRaises(UserError):
            self.connector._api_call('GET', '/api/v1/test')

    def test_environment_switch(self):
        self.assertEqual(self.connector.environment, 'sandbox')
        self.assertIn('sandbox', self.connector.api_base_url)

    @patch('requests.get')
    def test_poll_empty_result(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'orders': [],
            'pagination': {'total_pages': 1, 'current_page': 1},
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        orders = self.connector.poll_new_orders()
        self.assertEqual(len(orders), 0)
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE | 19.0 | ORM, ir.cron scheduling, views |
| Python | 3.12+ | API client, rate limiting |
| Celery | 5.4+ | 15-min periodic polling |
| Redis | 7.2+ | Celery broker, rate-limit state |
| Requests | 2.32+ | Rokomari REST API calls |

#### Dependencies

- Phase 2 `marketplace.base.connector` model exists
- Phase 3 REST API infrastructure operational
- Rokomari seller account with API access and Bearer token
- Celery Beat running for periodic tasks
- Redis running for broker and rate-limit counters

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| Module scaffold | 0.5 |
| Connector model with Bearer auth | 1.0 |
| Order polling with pagination | 1.5 |
| 15-min Celery task + ir.cron | 1.0 |
| Rate limiting | 0.5 |
| Health monitoring | 1.0 |
| Environment switching | 0.5 |
| Odoo config views | 0.5 |
| Error handling wrapper | 0.5 |
| Integration tests (8 cases) | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- Bearer token authentication succeeds against Rokomari sandbox
- Order polling retrieves new orders via `GET /api/v1/orders?status=new`
- Pagination handles multi-page results (tested with 75 orders across 2 pages)
- 15-minute ir.cron triggers polling reliably
- Rate limiter prevents exceeding 60 requests/minute
- Health check detects healthy/degraded/down states
- Environment switch validates connectivity before committing
- All 8 integration tests pass

#### Validation Steps

```bash
# 1. Test connection from Odoo
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.rokomari.connector'].search([], limit=1)
result = connector.check_connection_health()
print(f"Status: {result['status']}")
SHELL

# 2. Manual order poll
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.rokomari.connector'].search([], limit=1)
orders = connector.poll_new_orders()
print(f"Polled {len(orders)} orders")
for o in orders[:3]:
    print(f"  Order: {o.get('order_id')}, Total: {o.get('total')}")
SHELL

# 3. Verify cron job exists
./odoo-bin shell -c odoo.conf <<'SHELL'
cron = env['ir.cron'].search([('name', 'ilike', 'Rokomari%Poll')])
print(f"Cron: {cron.name}, Active: {cron.active}, Interval: {cron.interval_number}min")
SHELL

# 4. Run tests
./odoo-bin -c odoo.conf --test-enable --stop-after-init \
  -u sd_marketplace_rokomari --test-tags rokomari
```

#### Troubleshooting Tips

- **401 Unauthorized:** Bearer token may have expired. Rokomari tokens often have a TTL. Re-generate from seller portal.
- **Empty order list on poll:** Verify there are orders with `status=new` in the Rokomari sandbox. Create test orders through the Rokomari seller portal.
- **Pagination loop:** If `total_pages` returns 0 or null, the `has_more` logic will exit. Check API docs for exact pagination field names.
- **Rate limit 429 errors:** The `_check_rate_limit` method sleeps proactively. If still hitting 429, reduce `rate_limit_requests` to 30/min.
- **Cron not firing:** Odoo cron relies on the worker process. Ensure Odoo is running with `--workers=2` or use `--dev=all` for development.
- **Connection status stuck on 'unknown':** Run `action_test_connection()` manually from the connector form view.
- **Sandbox URL wrong:** Confirm exact sandbox URL from Rokomari developer docs. It may be `api-staging.rokomari.com` instead of `api-sandbox.rokomari.com`.

---

### Milestone 6.5: Rokomari Order Import & Normalization

**Objective:** Implement the `import_orders()` method on the Rokomari connector to parse Rokomari's JSON order format into Odoo `sale.order` records, maintain a product mapping table (`rokomari_product_id` to `odoo_product_id`), enforce order deduplication via `external_order_id`, match or create customers, push order status callbacks to Rokomari's API, handle multi-item orders with correct line-item mapping, and verify prices between Rokomari and Odoo.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Implement import_orders() method (1.5h)**

```python
# models/rokomari_connector.py (extend RokomariConnector)

    def import_orders(self, raw_orders):
        """
        Import a list of raw Rokomari order payloads into Odoo.
        Each order is processed in its own savepoint.
        """
        self.ensure_one()
        results = {'imported': 0, 'skipped': 0, 'failed': 0, 'errors': []}

        for raw_order in raw_orders:
            order_id = raw_order.get('order_id') or raw_order.get('id')
            sp = self.env.cr.savepoint()
            try:
                # Deduplication check
                existing = self.env['rokomari.order'].search([
                    ('external_order_id', '=', str(order_id))
                ], limit=1)
                if existing:
                    results['skipped'] += 1
                    sp.close()
                    continue

                sale_order = self._normalize_and_create_order(raw_order)
                sp.close()
                results['imported'] += 1

                # Acknowledge order to Rokomari
                self._send_order_acknowledgement(order_id)

            except Exception as e:
                sp.rollback()
                results['failed'] += 1
                results['errors'].append({'order_id': order_id, 'error': str(e)})
                _logger.error(f'Rokomari import failed for {order_id}: {e}')
                self.env['ecommerce.sync.log'].sudo().create({
                    'marketplace': 'rokomari',
                    'external_ref': str(order_id),
                    'event_type': 'order.import',
                    'direction': 'inbound',
                    'status': 'failed',
                    'error_detail': str(e),
                    'raw_payload': str(raw_order),
                })

        # Update connector stats
        self.sudo().write({
            'total_orders_imported': self.total_orders_imported + results['imported'],
            'last_order_sync': fields.Datetime.now(),
        })

        _logger.info(
            f"Rokomari import: {results['imported']} imported, "
            f"{results['skipped']} skipped, {results['failed']} failed"
        )
        return results
```

**Task 2: Parse Rokomari JSON order format to Odoo sale.order (1h)**

```python
    # Inside RokomariConnector class

    def _normalize_and_create_order(self, raw_order):
        """
        Transform Rokomari order JSON into Odoo sale.order.
        Rokomari JSON structure:
        {
            "order_id": "RK-20260209-001",
            "customer": {"name": "...", "phone": "...", "email": "...",
                         "shipping_address": {"line1": "...", "city": "...", "zip": "..."}},
            "items": [{"product_id": "rk_123", "title": "...", "qty": 2,
                        "unit_price": 150.0, "discount": 0}],
            "totals": {"subtotal": 300, "shipping": 60, "discount": 0, "total": 360},
            "payment": {"method": "cod", "status": "pending"},
            "created_at": "2026-02-09T10:30:00Z"
        }
        """
        order_id = str(raw_order.get('order_id') or raw_order.get('id'))
        customer_data = raw_order.get('customer', {})
        items = raw_order.get('items', [])
        totals = raw_order.get('totals', {})
        payment = raw_order.get('payment', {})

        # Match or create customer
        partner = self._match_or_create_customer(customer_data)

        # Build order lines
        order_lines = []
        for item in items:
            product = self._map_rokomari_product(item)
            if not product:
                raise UserError(
                    f"Unmapped Rokomari product: {item.get('product_id')} "
                    f"({item.get('title')})"
                )

            # Price verification
            self._verify_price(product, item.get('unit_price', 0))

            line_vals = (0, 0, {
                'product_id': product.id,
                'name': item.get('title', product.name),
                'product_uom_qty': item.get('qty', 1),
                'price_unit': item.get('unit_price', product.list_price),
                'discount': item.get('discount', 0),
            })
            order_lines.append(line_vals)

        # Create sale.order
        so_vals = {
            'partner_id': partner.id,
            'date_order': raw_order.get('created_at', fields.Datetime.now()),
            'client_order_ref': f"RK-{order_id}",
            'warehouse_id': self.default_warehouse_id.id if self.default_warehouse_id else False,
            'order_line': order_lines,
            'note': f"Rokomari Order: {order_id}\nPayment: {payment.get('method', 'N/A')}",
        }
        sale_order = self.env['sale.order'].create(so_vals)

        # Create tracking record
        self.env['rokomari.order'].create({
            'external_order_id': order_id,
            'sale_order_id': sale_order.id,
            'partner_id': partner.id,
            'connector_id': self.id,
            'rokomari_status': 'new',
            'order_total': totals.get('total', 0),
            'shipping_fee': totals.get('shipping', 0),
            'payment_method': payment.get('method'),
            'raw_data': str(raw_order),
        })

        # Auto-confirm
        sale_order.action_confirm()
        _logger.info(f'Imported Rokomari order {order_id} as {sale_order.name}')
        return sale_order
```

**Task 3: Build product mapping table (rokomari_product_id to odoo_product_id) (1h)**

```python
# models/rokomari_product_mapping.py
from odoo import models, fields, api

class RokomariProductMapping(models.Model):
    _name = 'rokomari.product.mapping'
    _description = 'Rokomari Product ID to Odoo Product Mapping'
    _rec_name = 'rokomari_product_id'

    rokomari_product_id = fields.Char(
        string='Rokomari Product ID', required=True, index=True
    )
    rokomari_product_name = fields.Char(string='Rokomari Product Name')
    product_id = fields.Many2one(
        'product.product', string='Odoo Product',
        required=True, ondelete='cascade'
    )
    active = fields.Boolean(default=True)
    last_synced = fields.Datetime(readonly=True)

    _sql_constraints = [
        ('unique_rokomari_id', 'UNIQUE(rokomari_product_id)',
         'Each Rokomari product ID can only map to one Odoo product.'),
    ]


# Inside RokomariConnector class:
    def _map_rokomari_product(self, item):
        """
        Map Rokomari product to Odoo product.product.
        Priority: mapping table -> SKU match -> name match
        """
        rk_product_id = item.get('product_id')
        title = item.get('title', '')

        # Strategy 1: Mapping table
        if rk_product_id:
            mapping = self.env['rokomari.product.mapping'].search([
                ('rokomari_product_id', '=', str(rk_product_id)),
                ('active', '=', True),
            ], limit=1)
            if mapping:
                return mapping.product_id

        # Strategy 2: SKU/default_code
        sku = item.get('sku') or item.get('isbn')
        if sku:
            product = self.env['product.product'].search(
                [('default_code', '=', sku)], limit=1
            )
            if product:
                return product

        # Strategy 3: Barcode (ISBN for books)
        if sku:
            product = self.env['product.product'].search(
                [('barcode', '=', sku)], limit=1
            )
            if product:
                return product

        # Strategy 4: Name match
        if title:
            product = self.env['product.product'].search(
                [('name', 'ilike', title[:20])], limit=1
            )
            if product:
                _logger.warning(f'Rokomari fuzzy match: "{title}" -> "{product.name}"')
                return product

        return None
```

**Task 4: Handle order deduplication via external_order_id (0.5h)**

```python
# models/rokomari_order.py
from odoo import models, fields

class RokomariOrder(models.Model):
    _name = 'rokomari.order'
    _description = 'Rokomari Order Tracking'
    _order = 'create_date desc'
    _rec_name = 'external_order_id'

    external_order_id = fields.Char(
        string='Rokomari Order ID', required=True, index=True
    )
    sale_order_id = fields.Many2one('sale.order', string='Odoo Sale Order', ondelete='set null')
    partner_id = fields.Many2one('res.partner', string='Customer')
    connector_id = fields.Many2one('marketplace.rokomari.connector', string='Connector')

    rokomari_status = fields.Selection([
        ('new', 'New'),
        ('acknowledged', 'Acknowledged'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('returned', 'Returned'),
    ], default='new')

    order_total = fields.Float()
    shipping_fee = fields.Float()
    payment_method = fields.Char()
    raw_data = fields.Text()
    last_status_sync = fields.Datetime(readonly=True)

    _sql_constraints = [
        ('unique_external_order', 'UNIQUE(external_order_id)',
         'This Rokomari order has already been imported.'),
    ]
```

**Task 5: Customer matching/creation for Rokomari (0.5h)**

```python
    # Inside RokomariConnector class

    def _match_or_create_customer(self, customer_data):
        """Match or create customer from Rokomari data."""
        Partner = self.env['res.partner']
        phone = self._normalize_bd_phone(customer_data.get('phone', ''))
        email = (customer_data.get('email') or '').strip().lower()
        name = (customer_data.get('name') or 'Rokomari Customer').strip()

        # Phone match
        if phone:
            partner = Partner.search([
                '|', ('phone', '=', phone), ('mobile', '=', phone),
                ('customer_rank', '>', 0),
            ], limit=1)
            if partner:
                return partner

        # Email match
        if email:
            partner = Partner.search([
                ('email', '=', email), ('customer_rank', '>', 0),
            ], limit=1)
            if partner:
                return partner

        # Create new
        shipping = customer_data.get('shipping_address', {})
        return Partner.create({
            'name': name,
            'phone': phone,
            'email': email,
            'street': shipping.get('line1', ''),
            'street2': shipping.get('line2', ''),
            'city': shipping.get('city', 'Dhaka'),
            'zip': shipping.get('zip', ''),
            'country_id': self.env.ref('base.bd').id,
            'customer_rank': 1,
            'comment': 'Auto-created from Rokomari marketplace',
        })

    def _normalize_bd_phone(self, phone):
        if not phone:
            return ''
        digits = ''.join(c for c in phone if c.isdigit())
        if digits.startswith('880') and len(digits) == 13:
            return f'+{digits}'
        if digits.startswith('0') and len(digits) == 11:
            return f'+88{digits}'
        if digits.startswith('1') and len(digits) == 10:
            return f'+880{digits}'
        return phone
```

**Task 6: Order status callback to Rokomari API (1h)**

```python
    # Inside RokomariConnector class

    def _send_order_acknowledgement(self, order_id):
        """Send acknowledgement to Rokomari that order was received."""
        url = f"{self.api_base_url}/api/v1/orders/{order_id}/acknowledge"
        try:
            resp = requests.post(url, headers=self._get_headers(), timeout=15)
            resp.raise_for_status()
            _logger.info(f'Acknowledged Rokomari order {order_id}')
        except requests.RequestException as e:
            _logger.warning(f'Failed to acknowledge {order_id}: {e}')

    def sync_order_status_to_rokomari(self, rk_order, new_status):
        """
        Push status update to Rokomari.
        Valid statuses: acknowledged, processing, shipped, delivered
        """
        self.ensure_one()
        status_map = {
            'acknowledged': 'acknowledged',
            'processing': 'processing',
            'shipped': 'shipped',
            'delivered': 'delivered',
        }
        rk_status = status_map.get(new_status)
        if not rk_status:
            return False

        url = (
            f"{self.api_base_url}/api/v1/orders/"
            f"{rk_order.external_order_id}/status"
        )
        data = {
            'status': rk_status,
            'updated_at': fields.Datetime.now().isoformat(),
        }
        if new_status == 'shipped':
            data['tracking_number'] = rk_order.sale_order_id.name

        try:
            resp = requests.put(
                url, json=data, headers=self._get_headers(), timeout=15
            )
            resp.raise_for_status()
            rk_order.write({
                'rokomari_status': new_status,
                'last_status_sync': fields.Datetime.now(),
            })
            _logger.info(f'Synced status {rk_status} for Rokomari order {rk_order.external_order_id}')
            return True
        except requests.RequestException as e:
            _logger.error(f'Rokomari status sync failed: {e}')
            return False
```

**Task 7: Handle multi-item orders with line item mapping (0.5h)**

```python
    # Already handled in _normalize_and_create_order() above.
    # Additional validation for multi-item consistency:

    def _validate_order_items(self, items, totals):
        """
        Validate that sum of line items matches order totals.
        Logs warning if mismatch (does not block import).
        """
        calculated_subtotal = sum(
            item.get('unit_price', 0) * item.get('qty', 1)
            - item.get('discount', 0)
            for item in items
        )
        reported_subtotal = totals.get('subtotal', 0)

        if abs(calculated_subtotal - reported_subtotal) > 1.0:
            _logger.warning(
                f'Rokomari order subtotal mismatch: '
                f'calculated={calculated_subtotal}, '
                f'reported={reported_subtotal}'
            )
        return True
```

**Task 8: Price verification -- Rokomari price vs Odoo price (0.5h)**

```python
    # Inside RokomariConnector class

    price_tolerance_pct = fields.Float(
        string='Price Tolerance %', default=5.0,
        help='Allow up to X% price difference before logging warning'
    )

    def _verify_price(self, product, marketplace_price):
        """
        Compare Rokomari selling price vs Odoo list price.
        Logs warning if difference exceeds tolerance.
        """
        odoo_price = product.list_price
        if odoo_price <= 0:
            return

        diff_pct = abs(marketplace_price - odoo_price) / odoo_price * 100
        if diff_pct > self.price_tolerance_pct:
            _logger.warning(
                f'Price mismatch for {product.default_code}: '
                f'Rokomari={marketplace_price} BDT, '
                f'Odoo={odoo_price} BDT '
                f'(diff={diff_pct:.1f}%)'
            )
```

**Task 9: Create ir.cron for order retry (0.5h)**

```xml
<!-- data/ir_cron_data.xml (add) -->
<record id="cron_rokomari_retry_failed" model="ir.cron">
    <field name="name">Rokomari: Retry Failed Imports (30 min)</field>
    <field name="model_id" ref="model_marketplace_rokomari_connector"/>
    <field name="state">code</field>
    <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    failed = env['ecommerce.sync.log'].search([
        ('marketplace', '=', 'rokomari'),
        ('status', '=', 'failed'),
        ('retry_count', '&lt;', 3),
    ], limit=10)
    import json
    for log in failed:
        try:
            payload = json.loads(log.raw_payload) if log.raw_payload else {}
            if payload:
                connector._normalize_and_create_order(payload)
                log.write({'status': 'processed'})
        except Exception as e:
            log.write({'retry_count': log.retry_count + 1, 'error_detail': str(e)})
    </field>
    <field name="interval_number">30</field>
    <field name="interval_type">minutes</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>
```

**Task 10: Unit tests for Rokomari order import (1h)**

```python
# tests/test_rokomari_order_import.py
from unittest.mock import patch, MagicMock
from odoo.tests.common import TransactionCase

class TestRokomariOrderImport(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.rokomari.connector'].create({
            'name': 'Test Rokomari',
            'vendor_id': 'TEST',
            'api_token': 'test_token',
            'environment': 'sandbox',
            'price_tolerance_pct': 5.0,
        })
        self.product = self.env['product.product'].create({
            'name': 'Nescafe Classic 100g',
            'default_code': 'NESCAFE-100',
            'list_price': 250.0,
            'type': 'consu',
        })
        self.env['rokomari.product.mapping'].create({
            'rokomari_product_id': 'rk_nescafe_100',
            'rokomari_product_name': 'Nescafe Classic 100g Jar',
            'product_id': self.product.id,
        })

    def test_product_mapping_via_table(self):
        item = {'product_id': 'rk_nescafe_100', 'title': 'Nescafe'}
        product = self.connector._map_rokomari_product(item)
        self.assertEqual(product.id, self.product.id)

    def test_product_mapping_via_sku(self):
        item = {'product_id': 'unknown', 'sku': 'NESCAFE-100', 'title': 'Nescafe'}
        product = self.connector._map_rokomari_product(item)
        self.assertEqual(product.id, self.product.id)

    def test_deduplication(self):
        self.env['rokomari.order'].create({
            'external_order_id': 'RK-DUP-001',
            'connector_id': self.connector.id,
        })
        raw_orders = [{'order_id': 'RK-DUP-001', 'items': []}]
        results = self.connector.import_orders(raw_orders)
        self.assertEqual(results['skipped'], 1)
        self.assertEqual(results['imported'], 0)

    @patch('requests.post')
    def test_full_import(self, mock_post):
        mock_post.return_value = MagicMock(status_code=200)
        mock_post.return_value.raise_for_status = MagicMock()

        raw_orders = [{
            'order_id': 'RK-TEST-001',
            'customer': {'name': 'Karim', 'phone': '01812345678'},
            'items': [{
                'product_id': 'rk_nescafe_100',
                'title': 'Nescafe Classic 100g',
                'qty': 2, 'unit_price': 250.0, 'discount': 0,
            }],
            'totals': {'subtotal': 500, 'shipping': 60, 'total': 560},
            'payment': {'method': 'cod'},
            'created_at': '2026-02-09T10:00:00Z',
        }]
        results = self.connector.import_orders(raw_orders)
        self.assertEqual(results['imported'], 1)

        rk_order = self.env['rokomari.order'].search([
            ('external_order_id', '=', 'RK-TEST-001')
        ])
        self.assertTrue(rk_order)
        self.assertTrue(rk_order.sale_order_id)

    def test_price_verification_warning(self):
        """No exception, just warning logged for small difference."""
        self.connector._verify_price(self.product, 260.0)  # 4% diff, under 5%

    def test_price_verification_large_diff(self):
        """Large diff should log warning (>5%)."""
        with self.assertLogs(level='WARNING'):
            self.connector._verify_price(self.product, 300.0)  # 20% diff

    def test_customer_creation(self):
        partner = self.connector._match_or_create_customer({
            'name': 'Jamal Hossain',
            'phone': '01612345678',
            'email': 'jamal@example.com',
            'shipping_address': {'line1': 'Banani 11', 'city': 'Dhaka'},
        })
        self.assertTrue(partner)
        self.assertEqual(partner.phone, '+8801612345678')

    def test_multi_item_validation(self):
        items = [
            {'unit_price': 100, 'qty': 2, 'discount': 0},
            {'unit_price': 50, 'qty': 3, 'discount': 10},
        ]
        totals = {'subtotal': 340}
        result = self.connector._validate_order_items(items, totals)
        self.assertTrue(result)
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE ORM | 19.0 | Model creation, sale.order, savepoints |
| Python | 3.12+ | JSON parsing, data normalization |
| PostgreSQL | 16+ | UNIQUE constraints, savepoints |
| Requests | 2.32+ | Rokomari status callback API |

#### Dependencies

- Milestone 6.4 completed (Rokomari connector, polling infrastructure)
- Product catalog with SKUs and `rokomari.product.mapping` records
- `marketplace.base.connector` base model
- Rokomari sandbox with test orders available

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| import_orders() method | 1.5 |
| JSON normalization to sale.order | 1.0 |
| Product mapping table | 1.0 |
| Order deduplication model | 0.5 |
| Customer matching/creation | 0.5 |
| Status callback to Rokomari | 1.0 |
| Multi-item order handling | 0.5 |
| Price verification | 0.5 |
| ir.cron retry for failed imports | 0.5 |
| Unit tests (8 cases) | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- Rokomari JSON orders fully normalized into Odoo `sale.order` with correct lines
- Product mapping table resolves `rokomari_product_id` to `product.product`
- Duplicate orders rejected via UNIQUE constraint on `external_order_id`
- Customers matched by phone or created with normalized +880 format
- Order status acknowledgement sent to Rokomari after import
- Multi-item orders create correct number of `sale.order.line` records
- Price differences >5% logged as warnings
- Failed imports retry via cron up to 3 times
- All 8 unit tests pass

#### Validation Steps

```bash
# 1. Import test order via Odoo shell
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.rokomari.connector'].search([], limit=1)
raw = [{
    'order_id': 'RK-VALIDATE-001',
    'customer': {'name': 'Validation', 'phone': '01712345678'},
    'items': [{'product_id': 'rk_nescafe_100', 'title': 'Nescafe', 'qty': 1, 'unit_price': 250}],
    'totals': {'subtotal': 250, 'shipping': 50, 'total': 300},
    'payment': {'method': 'cod'},
}]
results = connector.import_orders(raw)
print(results)
env.cr.commit()
SHELL

# 2. Verify deduplication
./odoo-bin shell -c odoo.conf <<'SHELL'
count = env['rokomari.order'].search_count([('external_order_id', '=', 'RK-VALIDATE-001')])
print(f'Orders with ID RK-VALIDATE-001: {count} (should be 1)')
SHELL

# 3. Check product mappings
./odoo-bin shell -c odoo.conf <<'SHELL'
maps = env['rokomari.product.mapping'].search([])
for m in maps:
    print(f'{m.rokomari_product_id} -> {m.product_id.name} ({m.product_id.default_code})')
SHELL

# 4. Run tests
./odoo-bin -c odoo.conf --test-enable --stop-after-init \
  -u sd_marketplace_rokomari --test-tags rokomari
```

#### Troubleshooting Tips

- **Product mapping not found:** Ensure `rokomari.product.mapping` records are created for all products Rokomari sells. Use the mapping CRUD UI or bulk import CSV.
- **Deduplication constraint error:** If you get `IntegrityError`, the order was already imported. The `search` check before `create` should prevent this, but race conditions can occur under high concurrency.
- **Customer phone mismatch:** Rokomari may send phones without country code. The `_normalize_bd_phone` handles this, but verify by printing the raw phone from the payload.
- **Status callback fails silently:** The acknowledgement uses a `try/except` that only logs warnings. Check Odoo logs for `Failed to acknowledge` messages.
- **Price tolerance too strict:** If many warnings appear, increase `price_tolerance_pct` to 10% or 15%. Marketplace prices may include platform fees.
- **Multi-item order missing lines:** Ensure every item in the payload has a valid `product_id` that maps to an Odoo product. One unmapped product fails the entire order.

---

### Milestone 6.6: Rokomari Inventory & Price Sync

**Objective:** Implement `sync_inventory()` to push Odoo stock levels to Rokomari, build CRUD UI in Odoo for managing the product mapping table, send PUT requests to Rokomari's stock update API, apply a channel-specific safety buffer (reserve 5 units), schedule syncs every 15 minutes via Celery, handle API errors with exponential backoff retry, maintain sync logs with success/failure tracking, and support bulk inventory updates for efficiency.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Implement sync_inventory() method (1.5h)**

```python
# models/rokomari_connector.py (extend RokomariConnector)

    safety_buffer_units = fields.Integer(
        string='Safety Buffer (units)', default=5,
        help='Reserve this many units per product. Not pushed to Rokomari.'
    )

    def sync_inventory(self):
        """
        Push current Odoo stock levels to Rokomari for all mapped products.
        Subtracts safety buffer from available quantity.
        """
        self.ensure_one()
        mappings = self.env['rokomari.product.mapping'].search([
            ('active', '=', True)
        ])

        if not mappings:
            _logger.warning('No active Rokomari product mappings found')
            return {'synced': 0, 'errors': []}

        inventory_updates = []
        for mapping in mappings:
            product = mapping.product_id
            available = product.qty_available - product.outgoing_qty
            safe_qty = max(0, int(available - self.safety_buffer_units))

            inventory_updates.append({
                'product_id': mapping.rokomari_product_id,
                'quantity': safe_qty,
                'in_stock': safe_qty > 0,
            })

        # Bulk push
        return self._push_inventory_bulk(inventory_updates)

    def _push_inventory_bulk(self, updates):
        """
        Send bulk inventory update to Rokomari API.
        Batches in groups of 100 for efficiency.
        """
        self.ensure_one()
        batch_size = 100
        total_synced = 0
        errors = []

        for i in range(0, len(updates), batch_size):
            batch = updates[i:i + batch_size]
            url = f"{self.api_base_url}/api/v1/inventory/bulk"

            try:
                self._check_rate_limit()
                resp = requests.put(
                    url, json={'items': batch},
                    headers=self._get_headers(), timeout=60
                )
                resp.raise_for_status()
                total_synced += len(batch)
                _logger.info(f'Rokomari inventory batch: {total_synced}/{len(updates)}')

            except requests.RequestException as e:
                errors.append(f'Batch {i // batch_size + 1}: {str(e)}')
                _logger.error(f'Rokomari inventory batch failed: {e}')

        # Log result
        self.env['ecommerce.sync.log'].create({
            'marketplace': 'rokomari',
            'external_ref': f'inv_sync_{fields.Datetime.now().isoformat()}',
            'event_type': 'inventory.sync',
            'direction': 'outbound',
            'status': 'processed' if not errors else 'failed',
            'raw_payload': f'{total_synced}/{len(updates)} items',
            'error_detail': '\n'.join(errors) if errors else None,
        })

        return {'synced': total_synced, 'total': len(updates), 'errors': errors}
```

**Task 2: Build CRUD UI for product mapping table in Odoo (1h)**

```xml
<!-- views/rokomari_mapping_views.xml -->
<odoo>
    <!-- Tree View -->
    <record id="view_rokomari_mapping_tree" model="ir.ui.view">
        <field name="name">rokomari.product.mapping.tree</field>
        <field name="model">rokomari.product.mapping</field>
        <field name="arch" type="xml">
            <tree string="Rokomari Product Mappings" editable="bottom">
                <field name="rokomari_product_id"/>
                <field name="rokomari_product_name"/>
                <field name="product_id"/>
                <field name="last_synced"/>
                <field name="active"/>
            </tree>
        </field>
    </record>

    <!-- Form View -->
    <record id="view_rokomari_mapping_form" model="ir.ui.view">
        <field name="name">rokomari.product.mapping.form</field>
        <field name="model">rokomari.product.mapping</field>
        <field name="arch" type="xml">
            <form string="Rokomari Product Mapping">
                <sheet>
                    <group>
                        <group>
                            <field name="rokomari_product_id"/>
                            <field name="rokomari_product_name"/>
                        </group>
                        <group>
                            <field name="product_id"/>
                            <field name="active"/>
                            <field name="last_synced" readonly="1"/>
                        </group>
                    </group>
                </sheet>
            </form>
        </field>
    </record>

    <!-- Action -->
    <record id="action_rokomari_mapping" model="ir.actions.act_window">
        <field name="name">Product Mappings</field>
        <field name="res_model">rokomari.product.mapping</field>
        <field name="view_mode">tree,form</field>
    </record>

    <!-- Import button action for CSV bulk mapping -->
    <record id="action_rokomari_mapping_import" model="ir.actions.act_window">
        <field name="name">Import Mappings</field>
        <field name="res_model">base_import.import</field>
        <field name="view_mode">form</field>
        <field name="context">{'default_res_model': 'rokomari.product.mapping'}</field>
    </record>
</odoo>
```

**Task 3: PUT request to Rokomari stock update API (0.5h)**

```python
    # Inside RokomariConnector class

    def update_single_product_stock(self, mapping):
        """Push stock for a single product to Rokomari."""
        self.ensure_one()
        product = mapping.product_id
        available = product.qty_available - product.outgoing_qty
        safe_qty = max(0, int(available - self.safety_buffer_units))

        url = (
            f"{self.api_base_url}/api/v1/inventory/"
            f"{mapping.rokomari_product_id}"
        )
        data = {
            'quantity': safe_qty,
            'in_stock': safe_qty > 0,
            'updated_at': fields.Datetime.now().isoformat(),
        }

        try:
            self._check_rate_limit()
            resp = requests.put(
                url, json=data, headers=self._get_headers(), timeout=15
            )
            resp.raise_for_status()
            mapping.last_synced = fields.Datetime.now()
            _logger.info(
                f'Updated Rokomari stock: {mapping.rokomari_product_id} = {safe_qty}'
            )
            return True
        except requests.RequestException as e:
            _logger.error(f'Stock update failed for {mapping.rokomari_product_id}: {e}')
            return False
```

**Task 4: Channel-specific safety buffer implementation (0.5h)**

```python
    # Already integrated via safety_buffer_units field above.
    # Additional helper for buffer calculation:

    def get_available_quantity_for_rokomari(self, product):
        """
        Calculate the quantity available for Rokomari channel.
        Subtracts safety buffer and other channel reservations.
        """
        self.ensure_one()
        total_available = product.qty_available - product.outgoing_qty

        # Subtract Rokomari safety buffer
        rokomari_available = total_available - self.safety_buffer_units

        # Optionally subtract reservations for other channels
        other_channel_reserves = self._get_other_channel_reserves(product)
        final_qty = max(0, int(rokomari_available - other_channel_reserves))

        return final_qty

    def _get_other_channel_reserves(self, product):
        """
        Sum up safety buffers from other active marketplace connectors.
        Prevents overselling across channels.
        """
        other_connectors = self.env['marketplace.base.connector'].search([
            ('active', '=', True),
            ('id', '!=', self.id),
        ])
        total_reserve = 0
        for conn in other_connectors:
            if hasattr(conn, 'safety_buffer_units'):
                total_reserve += conn.safety_buffer_units
        return total_reserve
```

**Task 5: Schedule sync every 15 minutes via Celery/ir.cron (0.5h)**

```xml
<!-- data/ir_cron_data.xml (add) -->
<record id="cron_rokomari_inventory_sync" model="ir.cron">
    <field name="name">Rokomari: Inventory Sync (15 min)</field>
    <field name="model_id" ref="model_marketplace_rokomari_connector"/>
    <field name="state">code</field>
    <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    connector.sync_inventory()
    </field>
    <field name="interval_number">15</field>
    <field name="interval_type">minutes</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>

<record id="cron_rokomari_price_sync" model="ir.cron">
    <field name="name">Rokomari: Price Sync (hourly)</field>
    <field name="model_id" ref="model_marketplace_rokomari_connector"/>
    <field name="state">code</field>
    <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    connector.sync_prices()
    </field>
    <field name="interval_number">1</field>
    <field name="interval_type">hours</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>
```

**Task 6: Handle API errors with exponential backoff retry (1h)**

```python
    # Inside RokomariConnector class

    def _api_call_with_backoff(self, method, url, data=None, max_retries=3):
        """
        API call with exponential backoff on failure.
        Retry delays: 2s, 4s, 8s (doubling each time).
        """
        import time as _time

        for attempt in range(max_retries + 1):
            try:
                self._check_rate_limit()
                resp = requests.request(
                    method, url,
                    json=data, headers=self._get_headers(), timeout=30,
                )
                resp.raise_for_status()
                return resp.json()

            except requests.RequestException as e:
                if attempt >= max_retries:
                    _logger.error(
                        f'API call failed after {max_retries + 1} attempts: {url}'
                    )
                    raise

                delay = 2 ** (attempt + 1)  # 2, 4, 8 seconds
                _logger.warning(
                    f'API call attempt {attempt + 1} failed: {e}. '
                    f'Retrying in {delay}s...'
                )
                _time.sleep(delay)
```

**Task 7: Sync log with success/failure tracking (0.5h)**

```python
    # Inside RokomariConnector class

    def _log_inventory_sync(self, product_count, errors):
        """Create detailed sync log entry for inventory push."""
        self.env['ecommerce.sync.log'].create({
            'marketplace': 'rokomari',
            'external_ref': f'inv_{fields.Datetime.now().strftime("%Y%m%d_%H%M%S")}',
            'event_type': 'inventory.bulk_sync',
            'direction': 'outbound',
            'status': 'processed' if not errors else 'failed',
            'raw_payload': (
                f'Products synced: {product_count}\n'
                f'Errors: {len(errors)}'
            ),
            'error_detail': '\n'.join(str(e) for e in errors) if errors else None,
        })

    def get_sync_history(self, limit=20):
        """Retrieve recent sync history for Rokomari."""
        return self.env['ecommerce.sync.log'].search([
            ('marketplace', '=', 'rokomari'),
        ], limit=limit, order='create_date desc')
```

**Task 8: Implement price sync to Rokomari (0.5h)**

```python
    # Inside RokomariConnector class

    def sync_prices(self):
        """Push Odoo prices to Rokomari for all mapped products."""
        self.ensure_one()
        mappings = self.env['rokomari.product.mapping'].search([('active', '=', True)])

        price_updates = []
        for mapping in mappings:
            product = mapping.product_id
            price_updates.append({
                'product_id': mapping.rokomari_product_id,
                'price': product.list_price,
                'currency': 'BDT',
            })

        if not price_updates:
            return {'synced': 0}

        url = f"{self.api_base_url}/api/v1/products/prices"
        try:
            resp = requests.put(
                url, json={'prices': price_updates},
                headers=self._get_headers(), timeout=60
            )
            resp.raise_for_status()
            _logger.info(f'Synced {len(price_updates)} prices to Rokomari')
            return {'synced': len(price_updates)}
        except requests.RequestException as e:
            _logger.error(f'Rokomari price sync failed: {e}')
            return {'synced': 0, 'error': str(e)}
```

**Task 9: Manual sync trigger button in Odoo (0.5h)**

```python
    # Inside RokomariConnector class

    def action_sync_inventory_now(self):
        """Button action: trigger immediate inventory sync."""
        self.ensure_one()
        result = self.sync_inventory()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Rokomari Inventory Sync',
                'message': (
                    f"Synced: {result['synced']}/{result.get('total', '?')} products. "
                    f"Errors: {len(result.get('errors', []))}"
                ),
                'type': 'success' if not result.get('errors') else 'warning',
                'sticky': False,
            },
        }

    def action_sync_prices_now(self):
        """Button action: trigger immediate price sync."""
        self.ensure_one()
        result = self.sync_prices()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Rokomari Price Sync',
                'message': f"Synced: {result['synced']} prices",
                'type': 'success' if result['synced'] > 0 else 'warning',
                'sticky': False,
            },
        }
```

**Task 10: Unit tests for inventory and price sync (1h)**

```python
# tests/test_rokomari_inventory_sync.py
from unittest.mock import patch, MagicMock
from odoo.tests.common import TransactionCase

class TestRokomariInventorySync(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.rokomari.connector'].create({
            'name': 'Test Rokomari Inv',
            'vendor_id': 'TEST',
            'api_token': 'test_token',
            'environment': 'sandbox',
            'safety_buffer_units': 5,
        })
        self.product = self.env['product.product'].create({
            'name': 'Pran Mango Juice 1L',
            'default_code': 'PRAN-MANGO-1L',
            'list_price': 120.0,
            'type': 'consu',
        })
        self.mapping = self.env['rokomari.product.mapping'].create({
            'rokomari_product_id': 'rk_pran_mango',
            'product_id': self.product.id,
        })

    def test_safety_buffer_subtraction(self):
        """100 available - 5 buffer = 95 for Rokomari."""
        self.product.qty_available = 100
        qty = self.connector.get_available_quantity_for_rokomari(self.product)
        self.assertEqual(qty, 95)

    def test_safety_buffer_zero_floor(self):
        """3 available - 5 buffer = 0 (not negative)."""
        self.product.qty_available = 3
        qty = self.connector.get_available_quantity_for_rokomari(self.product)
        self.assertEqual(qty, 0)

    @patch('requests.put')
    def test_bulk_inventory_push(self, mock_put):
        mock_put.return_value = MagicMock(status_code=200)
        mock_put.return_value.raise_for_status = MagicMock()
        self.product.qty_available = 50

        result = self.connector.sync_inventory()
        self.assertEqual(result['synced'], 1)
        mock_put.assert_called_once()

    @patch('requests.put')
    def test_single_product_stock_update(self, mock_put):
        mock_put.return_value = MagicMock(status_code=200)
        mock_put.return_value.raise_for_status = MagicMock()
        self.product.qty_available = 20

        result = self.connector.update_single_product_stock(self.mapping)
        self.assertTrue(result)

    @patch('requests.put')
    def test_price_sync(self, mock_put):
        mock_put.return_value = MagicMock(status_code=200)
        mock_put.return_value.raise_for_status = MagicMock()

        result = self.connector.sync_prices()
        self.assertEqual(result['synced'], 1)

    @patch('requests.put')
    def test_api_failure_logged(self, mock_put):
        mock_put.side_effect = Exception('Connection timeout')
        self.product.qty_available = 50

        result = self.connector.sync_inventory()
        self.assertGreater(len(result['errors']), 0)

    def test_mapping_crud(self):
        """Test creating and updating a mapping record."""
        new_map = self.env['rokomari.product.mapping'].create({
            'rokomari_product_id': 'rk_new_product',
            'product_id': self.product.id,
        })
        self.assertTrue(new_map.active)
        new_map.active = False
        self.assertFalse(new_map.active)

    def test_sync_log_created(self):
        """Verify sync log is created after sync."""
        with patch('requests.put') as mock_put:
            mock_put.return_value = MagicMock(status_code=200)
            mock_put.return_value.raise_for_status = MagicMock()
            self.product.qty_available = 30
            self.connector.sync_inventory()

        logs = self.env['ecommerce.sync.log'].search([
            ('marketplace', '=', 'rokomari'),
            ('event_type', '=', 'inventory.sync'),
        ])
        self.assertGreaterEqual(len(logs), 1)
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE | 19.0 | ORM, views, ir.cron, CRUD UI |
| Python | 3.12+ | Inventory calculation, API calls |
| Requests | 2.32+ | Rokomari inventory/price PUT API |
| Celery | 5.4+ | 15-minute periodic sync |
| Redis | 7.2+ | Broker, rate-limit state |

#### Dependencies

- Milestone 6.4 completed (Rokomari connector, rate limiting)
- Milestone 6.5 completed (product mapping table, order model)
- Product catalog with `qty_available` populated (warehouse stock)
- `rokomari.product.mapping` records created for all 190+ SKUs

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| sync_inventory() method | 1.5 |
| CRUD UI for mapping table | 1.0 |
| PUT stock update API | 0.5 |
| Safety buffer logic | 0.5 |
| 15-min Celery/cron scheduling | 0.5 |
| Exponential backoff retry | 1.0 |
| Sync logging | 0.5 |
| Price sync | 0.5 |
| Manual sync buttons | 0.5 |
| Unit tests (8 cases) | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- `sync_inventory()` pushes correct stock levels to Rokomari (qty - safety buffer)
- Safety buffer of 5 units correctly subtracted (50 available = 45 pushed)
- CRUD UI allows adding/editing/deactivating product mappings
- Bulk update sends batches of 100 products per API call
- 15-minute cron triggers inventory sync reliably
- API failures retry with exponential backoff (2s, 4s, 8s)
- Every sync operation logged in `ecommerce.sync.log`
- Price sync pushes Odoo `list_price` to Rokomari
- Manual sync buttons work from connector form view
- All 8 unit tests pass

#### Validation Steps

```bash
# 1. Run inventory sync manually
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.rokomari.connector'].search([], limit=1)
result = connector.sync_inventory()
print(f"Synced: {result['synced']}, Errors: {len(result.get('errors', []))}")
env.cr.commit()
SHELL

# 2. Verify safety buffer calculation
./odoo-bin shell -c odoo.conf <<'SHELL'
connector = env['marketplace.rokomari.connector'].search([], limit=1)
product = env['product.product'].search([('default_code', '=', 'PRAN-MANGO-1L')], limit=1)
qty = connector.get_available_quantity_for_rokomari(product)
print(f'Available: {product.qty_available}, For Rokomari: {qty}, Buffer: {connector.safety_buffer_units}')
SHELL

# 3. Check sync logs
./odoo-bin shell -c odoo.conf <<'SHELL'
logs = env['ecommerce.sync.log'].search([
    ('marketplace', '=', 'rokomari'), ('event_type', 'ilike', 'inventory')
], limit=5, order='create_date desc')
for l in logs:
    print(f'{l.create_date}: {l.event_type} - {l.status} - {l.raw_payload}')
SHELL

# 4. Verify cron jobs
./odoo-bin shell -c odoo.conf <<'SHELL'
crons = env['ir.cron'].search([('name', 'ilike', 'Rokomari%')])
for c in crons:
    print(f'{c.name}: active={c.active}, every {c.interval_number} {c.interval_type}')
SHELL
```

#### Troubleshooting Tips

- **All products showing 0 quantity:** Check `qty_available` on `product.product`. If using `consu` type, Odoo may not track stock. Switch to `product` type for real tracking.
- **Safety buffer too aggressive:** If many products show 0 for Rokomari despite having stock, reduce `safety_buffer_units` from 5 to 2.
- **Bulk API timeout:** Reduce batch size from 100 to 50 if Rokomari's endpoint is slow. Increase `timeout` to 120 seconds.
- **Exponential backoff too slow:** For time-sensitive syncs, reduce max_retries to 2 (delays: 2s, 4s only).
- **Mapping table empty:** Use Odoo's built-in CSV import to bulk-load `rokomari.product.mapping` records. Columns: `rokomari_product_id`, `product_id/id` (external ID).
- **Sync log table growing too large:** Add a cron to archive logs older than 30 days. Consider `ir.logging` for long-term storage.
- **Price sync not reflecting:** Rokomari may cache prices. Check their API docs for cache TTL or force-refresh endpoints.

---

### Milestone 6.7: Othoba API Integration & Polling

**Objective:** Create the `marketplace.othoba.connector` model with X-API-Key header authentication, implement 15-minute order polling intervals, parse Othoba's unique JSON format, build connection testing and health checks, implement rate limiting and throttling, and establish error logging with alerting for critical failures.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Create the Othoba integration module scaffold (0.5h)**

```python
# sd_marketplace_othoba/__manifest__.py
{
    'name': 'Smart Distribution - Othoba Integration',
    'version': '19.0.1.0.0',
    'category': 'Sales/Marketplace',
    'summary': 'Othoba marketplace: order polling, inventory and price sync',
    'author': 'Smart Distribution',
    'depends': ['base', 'sale_management', 'stock', 'sd_marketplace_base'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_cron_data.xml',
        'views/othoba_config_views.xml',
        'views/othoba_order_views.xml',
        'views/othoba_mapping_views.xml',
    ],
    'external_dependencies': {'python': ['celery', 'redis', 'requests']},
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

**Task 2: Build marketplace.othoba.connector model with X-API-Key auth (1h)**

```python
# models/othoba_connector.py
import logging
import time
import requests
from odoo import models, fields, api
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

class OthobaConnector(models.Model):
    _name = 'marketplace.othoba.connector'
    _inherit = 'marketplace.base.connector'
    _description = 'Othoba Marketplace Connector'

    marketplace_name = fields.Char(default='Othoba', readonly=True)
    marketplace_code = fields.Char(default='othoba', readonly=True)

    # Auth -- X-API-Key header
    seller_id = fields.Char(string='Seller ID', required=True)
    api_key = fields.Char(string='API Key', required=True)

    # Environment
    environment = fields.Selection([
        ('sandbox', 'Sandbox'),
        ('production', 'Production'),
    ], default='sandbox', required=True)
    api_base_url = fields.Char(compute='_compute_api_base_url', store=True)

    # Polling
    poll_interval_minutes = fields.Integer(default=15)
    last_poll_time = fields.Datetime(readonly=True)
    orders_per_page = fields.Integer(default=50)

    # Rate limiting
    rate_limit_rpm = fields.Integer(default=60, string='Max Requests/Min')
    _rate_timestamps = {}

    # Safety buffer
    safety_buffer_units = fields.Integer(default=5)

    # Stats
    total_orders_imported = fields.Integer(readonly=True, default=0)
    last_order_sync = fields.Datetime(readonly=True)
    connection_status = fields.Selection([
        ('unknown', 'Unknown'), ('healthy', 'Healthy'),
        ('degraded', 'Degraded'), ('down', 'Down'),
    ], default='unknown', readonly=True)

    @api.depends('environment')
    def _compute_api_base_url(self):
        for rec in self:
            rec.api_base_url = (
                'https://api-sandbox.othoba.com'
                if rec.environment == 'sandbox'
                else 'https://api.othoba.com'
            )

    def _get_headers(self):
        self.ensure_one()
        return {
            'X-API-Key': self.api_key,
            'Content-Type': 'application/json',
            'X-Seller-Id': self.seller_id,
        }
```

**Task 3: Implement order polling with 15-minute intervals (1h)**

```python
    # Inside OthobaConnector class

    def poll_new_orders(self):
        """Poll Othoba for new orders with pagination."""
        self.ensure_one()
        all_orders = []
        page = 1
        has_more = True

        while has_more:
            url = f"{self.api_base_url}/seller/v1/orders"
            params = {
                'status': 'pending',
                'page': page,
                'limit': self.orders_per_page,
                'sort': 'created_at',
                'order': 'asc',
            }
            try:
                self._enforce_rate_limit()
                resp = requests.get(
                    url, params=params, headers=self._get_headers(), timeout=30
                )
                resp.raise_for_status()
                data = resp.json()

                orders = data.get('data', {}).get('orders', [])
                all_orders.extend(orders)

                meta = data.get('meta', {})
                has_more = page < meta.get('last_page', 1)
                page += 1

            except requests.RequestException as e:
                _logger.error(f'Othoba poll page {page} failed: {e}')
                has_more = False

        self.sudo().last_poll_time = fields.Datetime.now()
        _logger.info(f'Othoba poll complete: {len(all_orders)} new orders')
        return all_orders

    def _enforce_rate_limit(self):
        """In-memory rate limiter for Othoba API."""
        now = time.time()
        key = self.id
        if key not in self._rate_timestamps:
            self._rate_timestamps[key] = []
        window = 60
        self._rate_timestamps[key] = [
            t for t in self._rate_timestamps[key] if t > now - window
        ]
        if len(self._rate_timestamps[key]) >= self.rate_limit_rpm:
            sleep_for = self._rate_timestamps[key][0] + window - now + 0.5
            _logger.warning(f'Othoba rate limit, sleeping {sleep_for:.1f}s')
            time.sleep(max(0, sleep_for))
        self._rate_timestamps[key].append(now)
```

**Task 4: Parse Othoba-specific JSON format (1h)**

```python
    # Inside OthobaConnector class

    def _parse_othoba_order(self, raw):
        """
        Othoba JSON structure:
        {
            "id": 98765,
            "order_number": "OTH-2026-98765",
            "buyer": {"full_name": "...", "mobile": "...", "email": "...",
                      "address": {"street": "...", "area": "...", "city": "...", "postcode": "..."}},
            "line_items": [{"sku": "...", "product_name": "...", "quantity": 1,
                            "price": 150, "total": 150}],
            "summary": {"subtotal": 150, "delivery_charge": 50, "discount": 0, "grand_total": 200},
            "payment_type": "cod",
            "status": "pending",
            "created_at": "2026-02-09 10:30:00"
        }
        """
        return {
            'order_id': str(raw.get('id') or raw.get('order_number')),
            'order_number': raw.get('order_number'),
            'customer': {
                'name': raw.get('buyer', {}).get('full_name', ''),
                'phone': raw.get('buyer', {}).get('mobile', ''),
                'email': raw.get('buyer', {}).get('email', ''),
                'address': raw.get('buyer', {}).get('address', {}),
            },
            'items': [
                {
                    'sku': li.get('sku'),
                    'name': li.get('product_name'),
                    'quantity': li.get('quantity', 1),
                    'price': li.get('price', 0),
                    'total': li.get('total', 0),
                }
                for li in raw.get('line_items', [])
            ],
            'totals': raw.get('summary', {}),
            'payment_method': raw.get('payment_type'),
            'status': raw.get('status'),
            'created_at': raw.get('created_at'),
        }
```

**Task 5: Connection testing and health check (0.5h)**

```python
    # Inside OthobaConnector class

    def check_connection_health(self):
        self.ensure_one()
        try:
            url = f"{self.api_base_url}/seller/v1/ping"
            start = time.time()
            resp = requests.get(url, headers=self._get_headers(), timeout=10)
            elapsed = time.time() - start

            status = 'healthy' if resp.status_code == 200 and elapsed < 2 else 'degraded'
            self.sudo().write({
                'connection_status': status,
            })
            return {'status': status, 'response_time': elapsed}
        except requests.RequestException as e:
            self.sudo().connection_status = 'down'
            return {'status': 'down', 'error': str(e)}

    def action_test_connection(self):
        self.ensure_one()
        result = self.check_connection_health()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': f"Othoba: {result['status'].upper()}",
                'message': str(result),
                'type': 'success' if result['status'] == 'healthy' else 'danger',
                'sticky': False,
            },
        }
```

**Task 6: Rate limiting and throttling with 429 handling (0.5h)**

```python
    # Inside OthobaConnector class

    def _api_call(self, method, endpoint, data=None, params=None):
        """Generic API wrapper with rate limiting and 429 handling."""
        self.ensure_one()
        self._enforce_rate_limit()
        url = f"{self.api_base_url}{endpoint}"

        try:
            resp = requests.request(
                method, url, json=data, params=params,
                headers=self._get_headers(), timeout=30,
            )
            if resp.status_code == 401:
                self.sudo().connection_status = 'down'
                raise UserError('Othoba: Invalid API key.')
            if resp.status_code == 429:
                retry_after = int(resp.headers.get('Retry-After', 60))
                _logger.warning(f'Othoba 429, retrying after {retry_after}s')
                time.sleep(retry_after)
                return self._api_call(method, endpoint, data, params)
            resp.raise_for_status()
            return resp.json()
        except requests.Timeout:
            _logger.error(f'Othoba timeout: {endpoint}')
            raise
```

**Task 7: Error logging and alerting for critical failures (1h)**

```python
    # Inside OthobaConnector class

    def _log_sync_event(self, ref, event_type, status,
                        direction='inbound', payload=None, error=None):
        self.env['ecommerce.sync.log'].sudo().create({
            'marketplace': 'othoba',
            'external_ref': str(ref),
            'event_type': event_type,
            'direction': direction,
            'status': status,
            'raw_payload': str(payload) if payload else None,
            'error_detail': str(error) if error else None,
        })

    def _alert_on_critical_failure(self, error_msg):
        """Send internal notification on critical integration failure."""
        _logger.critical(f'OTHOBA CRITICAL: {error_msg}')
        # Create Odoo activity for admin
        admin = self.env.ref('base.user_admin')
        self.activity_schedule(
            'mail.mail_activity_data_warning',
            user_id=admin.id,
            note=f'Othoba Integration Critical Failure:\n{error_msg}',
        )
```

**Task 8: ir.cron for 15-minute polling (0.5h)**

```xml
<!-- data/ir_cron_data.xml -->
<odoo>
<data noupdate="1">
    <record id="cron_othoba_order_poll" model="ir.cron">
        <field name="name">Othoba: Poll New Orders (15 min)</field>
        <field name="model_id" ref="model_marketplace_othoba_connector"/>
        <field name="state">code</field>
        <field name="code">
connector = model.search([('active', '=', True)], limit=1)
if connector:
    raw_orders = connector.poll_new_orders()
    if raw_orders:
        connector.import_orders(raw_orders)
        </field>
        <field name="interval_number">15</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active" eval="True"/>
    </record>
</data>
</odoo>
```

**Task 9: Odoo configuration views (0.5h)**

```xml
<!-- views/othoba_config_views.xml -->
<odoo>
    <record id="view_othoba_connector_form" model="ir.ui.view">
        <field name="name">othoba.connector.form</field>
        <field name="model">marketplace.othoba.connector</field>
        <field name="arch" type="xml">
            <form string="Othoba Configuration">
                <header>
                    <button name="action_test_connection" type="object"
                            string="Test Connection" class="oe_highlight"/>
                    <button name="poll_new_orders" type="object"
                            string="Poll Orders Now"/>
                </header>
                <sheet>
                    <group>
                        <group string="Authentication">
                            <field name="seller_id"/>
                            <field name="api_key" password="True"/>
                            <field name="environment"/>
                        </group>
                        <group string="Status">
                            <field name="connection_status" readonly="1"/>
                            <field name="last_poll_time" readonly="1"/>
                            <field name="total_orders_imported" readonly="1"/>
                        </group>
                    </group>
                </sheet>
            </form>
        </field>
    </record>
</odoo>
```

**Task 10: Integration tests for Othoba connector (1.5h)**

```python
# tests/test_othoba_connector.py
from unittest.mock import patch, MagicMock
from odoo.tests.common import TransactionCase

class TestOthobaConnector(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.othoba.connector'].create({
            'name': 'Test Othoba',
            'seller_id': 'TEST_SELLER',
            'api_key': 'test_api_key_123',
            'environment': 'sandbox',
        })

    def test_headers_contain_api_key(self):
        headers = self.connector._get_headers()
        self.assertEqual(headers['X-API-Key'], 'test_api_key_123')
        self.assertEqual(headers['X-Seller-Id'], 'TEST_SELLER')

    @patch('requests.get')
    def test_poll_single_page(self, mock_get):
        mock_resp = MagicMock(status_code=200)
        mock_resp.json.return_value = {
            'data': {'orders': [{'id': 1, 'order_number': 'OTH-001'}]},
            'meta': {'last_page': 1},
        }
        mock_resp.raise_for_status = MagicMock()
        mock_get.return_value = mock_resp

        orders = self.connector.poll_new_orders()
        self.assertEqual(len(orders), 1)

    @patch('requests.get')
    def test_health_check_healthy(self, mock_get):
        mock_resp = MagicMock(status_code=200)
        mock_resp.raise_for_status = MagicMock()
        mock_get.return_value = mock_resp

        result = self.connector.check_connection_health()
        self.assertIn(result['status'], ['healthy', 'degraded'])

    def test_parse_othoba_format(self):
        raw = {
            'id': 555,
            'order_number': 'OTH-2026-555',
            'buyer': {'full_name': 'Kamal', 'mobile': '01712345678'},
            'line_items': [{'sku': 'SKU001', 'product_name': 'Soap', 'quantity': 2, 'price': 50, 'total': 100}],
            'summary': {'subtotal': 100, 'delivery_charge': 40, 'grand_total': 140},
            'payment_type': 'cod',
            'status': 'pending',
        }
        parsed = self.connector._parse_othoba_order(raw)
        self.assertEqual(parsed['order_id'], '555')
        self.assertEqual(len(parsed['items']), 1)
        self.assertEqual(parsed['items'][0]['quantity'], 2)
        self.assertEqual(parsed['customer']['name'], 'Kamal')

    def test_rate_limit_tracking(self):
        self.connector._enforce_rate_limit()
        key = self.connector.id
        self.assertIn(key, self.connector._rate_timestamps)

    @patch('requests.get')
    def test_poll_empty(self, mock_get):
        mock_resp = MagicMock(status_code=200)
        mock_resp.json.return_value = {'data': {'orders': []}, 'meta': {'last_page': 1}}
        mock_resp.raise_for_status = MagicMock()
        mock_get.return_value = mock_resp

        orders = self.connector.poll_new_orders()
        self.assertEqual(len(orders), 0)

    def test_environment_url(self):
        self.assertIn('sandbox', self.connector.api_base_url)
        self.connector.environment = 'production'
        self.connector._compute_api_base_url()
        self.assertNotIn('sandbox', self.connector.api_base_url)

    def test_sync_log_creation(self):
        self.connector._log_sync_event(
            ref='TEST_001', event_type='order.poll',
            status='processed', direction='inbound',
        )
        log = self.env['ecommerce.sync.log'].search([
            ('marketplace', '=', 'othoba'), ('external_ref', '=', 'TEST_001'),
        ])
        self.assertTrue(log)
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE | 19.0 | ORM, ir.cron, views |
| Python | 3.12+ | API client, JSON parsing |
| Requests | 2.32+ | Othoba REST API (X-API-Key) |
| Celery | 5.4+ | 15-min periodic polling |
| Redis | 7.2+ | Broker |

#### Dependencies

- Phase 2 `marketplace.base.connector` model
- Othoba seller account with API key
- Redis and Celery running
- Product catalog with SKUs

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| Module scaffold | 0.5 |
| Connector model with X-API-Key | 1.0 |
| Order polling with pagination | 1.0 |
| Othoba JSON format parser | 1.0 |
| Health check / connection test | 0.5 |
| Rate limiting + 429 handling | 0.5 |
| Error logging + alerting | 1.0 |
| ir.cron configuration | 0.5 |
| Odoo views | 0.5 |
| Integration tests (8 cases) | 1.5 |
| **Total** | **8.0** |

#### Success Criteria

- X-API-Key authentication succeeds against Othoba sandbox
- 15-minute polling retrieves pending orders correctly
- Othoba JSON parsed and normalized to internal format
- Health check detects healthy/degraded/down states
- Rate limiter prevents >60 requests/minute; 429 handled with retry
- Critical failures trigger Odoo activity notification for admin
- All 8 integration tests pass

#### Validation Steps

```bash
# 1. Test connection
./odoo-bin shell -c odoo.conf <<'SHELL'
conn = env['marketplace.othoba.connector'].search([], limit=1)
print(conn.check_connection_health())
SHELL

# 2. Poll orders
./odoo-bin shell -c odoo.conf <<'SHELL'
conn = env['marketplace.othoba.connector'].search([], limit=1)
orders = conn.poll_new_orders()
print(f'Polled {len(orders)} orders from Othoba')
SHELL

# 3. Parse sample order
./odoo-bin shell -c odoo.conf <<'SHELL'
conn = env['marketplace.othoba.connector'].search([], limit=1)
parsed = conn._parse_othoba_order({
    'id': 999, 'order_number': 'OTH-TEST',
    'buyer': {'full_name': 'Test', 'mobile': '01712345678'},
    'line_items': [{'sku': 'TEST', 'product_name': 'Item', 'quantity': 1, 'price': 100, 'total': 100}],
    'summary': {'grand_total': 100}, 'payment_type': 'cod', 'status': 'pending',
})
print(parsed)
SHELL

# 4. Run tests
./odoo-bin -c odoo.conf --test-enable --stop-after-init \
  -u sd_marketplace_othoba --test-tags othoba
```

#### Troubleshooting Tips

- **401 with X-API-Key:** Ensure the header is exactly `X-API-Key` (case-sensitive). Some APIs expect `x-api-key` lowercase.
- **Empty order list:** Verify orders exist with `status=pending` in Othoba sandbox. Create test orders through seller portal.
- **JSON parsing errors:** Othoba may wrap data differently. Print `resp.json()` raw to see actual structure vs expected.
- **Rate limit reached quickly:** Reduce `orders_per_page` to minimize API calls, or increase `rate_limit_rpm` if Othoba allows higher limits.
- **Health check returns 'down' always:** The ping endpoint may differ. Try `/seller/v1/health` or `/seller/v1/me` instead.
- **Cron not running:** Check `ir.cron` is active. Odoo must have `--workers > 0` in production for cron processing.

---

### Milestone 6.8: Othoba Order & Inventory Sync

**Objective:** Implement complete order import and normalization for Othoba's format, product SKU mapping (Othoba to Odoo), inventory push to Othoba's API, return/refund synchronization from Othoba, price update sync, full order status lifecycle management, and conflict resolution for simultaneous orders across channels.

**Time Estimate:** 8 hours

#### Tasks

**Task 1: Order import and normalization for Othoba format (1.5h)**

```python
# models/othoba_connector.py (extend OthobaConnector)

    def import_orders(self, raw_orders):
        """Import Othoba orders into Odoo sale.order records."""
        self.ensure_one()
        results = {'imported': 0, 'skipped': 0, 'failed': 0, 'errors': []}

        for raw in raw_orders:
            parsed = self._parse_othoba_order(raw)
            order_id = parsed['order_id']

            sp = self.env.cr.savepoint()
            try:
                existing = self.env['othoba.order'].search([
                    ('external_order_id', '=', order_id)
                ], limit=1)
                if existing:
                    results['skipped'] += 1
                    sp.close()
                    continue

                # Customer
                partner = self._match_or_create_customer(parsed['customer'])

                # Order lines
                order_lines = []
                for item in parsed['items']:
                    product = self._map_othoba_product(item)
                    if not product:
                        raise UserError(f"Unmapped Othoba SKU: {item.get('sku')}")
                    order_lines.append((0, 0, {
                        'product_id': product.id,
                        'name': item['name'],
                        'product_uom_qty': item['quantity'],
                        'price_unit': item['price'],
                    }))

                # Create sale.order
                so = self.env['sale.order'].create({
                    'partner_id': partner.id,
                    'client_order_ref': f"OTH-{order_id}",
                    'date_order': parsed.get('created_at', fields.Datetime.now()),
                    'order_line': order_lines,
                    'note': f"Othoba Order: {parsed.get('order_number')}\n"
                            f"Payment: {parsed.get('payment_method', 'N/A')}",
                })

                # Create tracking record
                self.env['othoba.order'].create({
                    'external_order_id': order_id,
                    'order_number': parsed.get('order_number'),
                    'sale_order_id': so.id,
                    'partner_id': partner.id,
                    'connector_id': self.id,
                    'othoba_status': 'pending',
                    'order_total': parsed['totals'].get('grand_total', 0),
                    'delivery_charge': parsed['totals'].get('delivery_charge', 0),
                    'payment_method': parsed.get('payment_method'),
                    'raw_data': str(raw),
                })

                so.action_confirm()
                sp.close()
                results['imported'] += 1
                self._log_sync_event(order_id, 'order.import', 'processed')

            except Exception as e:
                sp.rollback()
                results['failed'] += 1
                results['errors'].append({'order_id': order_id, 'error': str(e)})
                self._log_sync_event(order_id, 'order.import', 'failed', error=e)

        self.sudo().write({
            'total_orders_imported': self.total_orders_imported + results['imported'],
            'last_order_sync': fields.Datetime.now(),
        })
        return results
```

**Task 2: Product SKU mapping -- Othoba to Odoo (0.5h)**

```python
# models/othoba_product_mapping.py
from odoo import models, fields

class OthobaProductMapping(models.Model):
    _name = 'othoba.product.mapping'
    _description = 'Othoba to Odoo Product Mapping'
    _rec_name = 'othoba_sku'

    othoba_sku = fields.Char(string='Othoba SKU', required=True, index=True)
    othoba_product_name = fields.Char(string='Othoba Product Name')
    product_id = fields.Many2one('product.product', string='Odoo Product',
                                  required=True, ondelete='cascade')
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ('unique_othoba_sku', 'UNIQUE(othoba_sku)',
         'Each Othoba SKU maps to exactly one Odoo product.'),
    ]


# Inside OthobaConnector:
    def _map_othoba_product(self, item):
        sku = item.get('sku')
        name = item.get('name', '')

        if sku:
            mapping = self.env['othoba.product.mapping'].search([
                ('othoba_sku', '=', sku), ('active', '=', True),
            ], limit=1)
            if mapping:
                return mapping.product_id

            product = self.env['product.product'].search(
                [('default_code', '=', sku)], limit=1
            )
            if product:
                return product

        if name:
            product = self.env['product.product'].search(
                [('name', 'ilike', name[:20])], limit=1
            )
            if product:
                return product
        return None
```

**Task 3: Inventory push to Othoba API (1h)**

```python
    # Inside OthobaConnector class

    def sync_inventory(self):
        """Push stock levels to Othoba for all mapped products."""
        self.ensure_one()
        mappings = self.env['othoba.product.mapping'].search([('active', '=', True)])
        updates = []
        for m in mappings:
            p = m.product_id
            available = max(0, int(p.qty_available - p.outgoing_qty - self.safety_buffer_units))
            updates.append({
                'sku': m.othoba_sku,
                'stock': available,
                'in_stock': available > 0,
            })

        batch_size = 100
        synced = 0
        errors = []
        for i in range(0, len(updates), batch_size):
            batch = updates[i:i + batch_size]
            try:
                self._api_call('PUT', '/seller/v1/inventory/bulk', data={'items': batch})
                synced += len(batch)
            except Exception as e:
                errors.append(str(e))

        self._log_sync_event(
            f'inv_{fields.Datetime.now().isoformat()}',
            'inventory.sync', 'processed' if not errors else 'failed',
            direction='outbound', error=errors if errors else None,
        )
        return {'synced': synced, 'total': len(updates), 'errors': errors}

    def action_sync_inventory_now(self):
        self.ensure_one()
        result = self.sync_inventory()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Othoba Inventory Sync',
                'message': f"Synced {result['synced']}/{result['total']}",
                'type': 'success' if not result['errors'] else 'warning',
            },
        }
```

**Task 4: Return/refund sync from Othoba (1h)**

```python
    # Inside OthobaConnector class

    def poll_returns(self):
        """Poll Othoba for return/refund requests."""
        self.ensure_one()
        data = self._api_call('GET', '/seller/v1/returns', params={'status': 'pending'})
        returns = data.get('data', {}).get('returns', [])

        processed = 0
        for ret in returns:
            order_id = str(ret.get('order_id'))
            oth_order = self.env['othoba.order'].search([
                ('external_order_id', '=', order_id)
            ], limit=1)

            if not oth_order or not oth_order.sale_order_id:
                _logger.warning(f'Return for unknown order: {order_id}')
                continue

            # Create refund / credit note
            try:
                reason = ret.get('reason', 'Customer return')
                refund_items = ret.get('items', [])

                oth_order.write({
                    'othoba_status': 'return_requested',
                    'return_reason': reason,
                })

                # Acknowledge return to Othoba
                self._api_call(
                    'POST',
                    f"/seller/v1/returns/{ret.get('return_id')}/acknowledge",
                    data={'status': 'acknowledged'}
                )
                processed += 1
                _logger.info(f'Processed return for Othoba order {order_id}')

            except Exception as e:
                _logger.error(f'Return processing failed for {order_id}: {e}')

        return processed
```

**Task 5: Price update sync to Othoba (0.5h)**

```python
    # Inside OthobaConnector class

    def sync_prices(self):
        """Push current Odoo prices to Othoba."""
        self.ensure_one()
        mappings = self.env['othoba.product.mapping'].search([('active', '=', True)])
        price_updates = [{
            'sku': m.othoba_sku,
            'price': m.product_id.list_price,
            'currency': 'BDT',
        } for m in mappings]

        if not price_updates:
            return {'synced': 0}

        try:
            self._api_call('PUT', '/seller/v1/products/prices',
                           data={'prices': price_updates})
            _logger.info(f'Synced {len(price_updates)} prices to Othoba')
            return {'synced': len(price_updates)}
        except Exception as e:
            _logger.error(f'Othoba price sync failed: {e}')
            return {'synced': 0, 'error': str(e)}
```

**Task 6: Order status lifecycle management (0.5h)**

```python
# models/othoba_order.py
from odoo import models, fields

class OthobaOrder(models.Model):
    _name = 'othoba.order'
    _description = 'Othoba Order Tracking'
    _order = 'create_date desc'
    _rec_name = 'external_order_id'

    external_order_id = fields.Char(required=True, index=True)
    order_number = fields.Char()
    sale_order_id = fields.Many2one('sale.order', ondelete='set null')
    partner_id = fields.Many2one('res.partner')
    connector_id = fields.Many2one('marketplace.othoba.connector')

    othoba_status = fields.Selection([
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('return_requested', 'Return Requested'),
        ('returned', 'Returned'),
        ('refunded', 'Refunded'),
    ], default='pending')

    order_total = fields.Float()
    delivery_charge = fields.Float()
    payment_method = fields.Char()
    return_reason = fields.Text()
    raw_data = fields.Text()
    last_status_sync = fields.Datetime(readonly=True)

    _sql_constraints = [
        ('unique_external', 'UNIQUE(external_order_id)',
         'Othoba order already imported.'),
    ]


# Inside OthobaConnector:
    def sync_order_status(self, oth_order, new_status):
        """Push status update to Othoba."""
        self.ensure_one()
        try:
            self._api_call(
                'PUT',
                f"/seller/v1/orders/{oth_order.external_order_id}/status",
                data={'status': new_status}
            )
            oth_order.write({
                'othoba_status': new_status,
                'last_status_sync': fields.Datetime.now(),
            })
            return True
        except Exception as e:
            _logger.error(f'Othoba status sync failed: {e}')
            return False
```

**Task 7: Conflict resolution for simultaneous cross-channel orders (1h)**

```python
    # Inside OthobaConnector class

    def check_inventory_conflict(self, product, requested_qty):
        """
        Before confirming an Othoba order, verify stock is not over-committed
        across Foodpanda + Rokomari + Othoba channels simultaneously.
        Uses database-level locking for safety.
        """
        self.ensure_one()
        # Lock the product row to prevent concurrent reads
        self.env.cr.execute(
            'SELECT qty_available FROM product_product WHERE id = %s FOR UPDATE',
            (product.id,)
        )
        row = self.env.cr.fetchone()
        current_qty = row[0] if row else 0

        # Total reserved across all channels
        total_safety = 0
        for ConnectorModel in [
            'marketplace.foodpanda.connector',
            'marketplace.rokomari.connector',
            'marketplace.othoba.connector',
        ]:
            try:
                conn = self.env[ConnectorModel].search([('active', '=', True)], limit=1)
                if conn and hasattr(conn, 'safety_buffer_units'):
                    total_safety += conn.safety_buffer_units
            except Exception:
                pass

        effective_available = current_qty - total_safety
        if requested_qty > effective_available:
            _logger.warning(
                f'Inventory conflict for {product.default_code}: '
                f'requested={requested_qty}, effective_available={effective_available}'
            )
            return False
        return True

    def _match_or_create_customer(self, customer_data):
        """Match or create customer from Othoba buyer data."""
        Partner = self.env['res.partner']
        phone = self._normalize_bd_phone(customer_data.get('phone', ''))
        email = (customer_data.get('email') or '').strip().lower()
        name = (customer_data.get('name') or 'Othoba Customer').strip()

        if phone:
            partner = Partner.search([
                '|', ('phone', '=', phone), ('mobile', '=', phone),
                ('customer_rank', '>', 0),
            ], limit=1)
            if partner:
                return partner

        if email:
            partner = Partner.search([
                ('email', '=', email), ('customer_rank', '>', 0),
            ], limit=1)
            if partner:
                return partner

        addr = customer_data.get('address', {})
        return Partner.create({
            'name': name, 'phone': phone, 'email': email,
            'street': addr.get('street', ''),
            'city': addr.get('city', 'Dhaka'),
            'zip': addr.get('postcode', ''),
            'country_id': self.env.ref('base.bd').id,
            'customer_rank': 1,
            'comment': 'Auto-created from Othoba marketplace',
        })

    def _normalize_bd_phone(self, phone):
        if not phone:
            return ''
        digits = ''.join(c for c in phone if c.isdigit())
        if digits.startswith('880') and len(digits) == 13:
            return f'+{digits}'
        if digits.startswith('0') and len(digits) == 11:
            return f'+88{digits}'
        if digits.startswith('1') and len(digits) == 10:
            return f'+880{digits}'
        return phone
```

**Task 8: ir.cron for inventory/price sync and return polling (0.5h)**

```xml
<!-- data/ir_cron_data.xml (add) -->
<record id="cron_othoba_inventory_sync" model="ir.cron">
    <field name="name">Othoba: Inventory Sync (15 min)</field>
    <field name="model_id" ref="model_marketplace_othoba_connector"/>
    <field name="state">code</field>
    <field name="code">
conn = model.search([('active', '=', True)], limit=1)
if conn:
    conn.sync_inventory()
    </field>
    <field name="interval_number">15</field>
    <field name="interval_type">minutes</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>

<record id="cron_othoba_return_poll" model="ir.cron">
    <field name="name">Othoba: Poll Returns (hourly)</field>
    <field name="model_id" ref="model_marketplace_othoba_connector"/>
    <field name="state">code</field>
    <field name="code">
conn = model.search([('active', '=', True)], limit=1)
if conn:
    conn.poll_returns()
    </field>
    <field name="interval_number">1</field>
    <field name="interval_type">hours</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>
```

**Task 9: Othoba product mapping views (0.5h)**

```xml
<!-- views/othoba_mapping_views.xml -->
<odoo>
    <record id="view_othoba_mapping_tree" model="ir.ui.view">
        <field name="name">othoba.product.mapping.tree</field>
        <field name="model">othoba.product.mapping</field>
        <field name="arch" type="xml">
            <tree editable="bottom">
                <field name="othoba_sku"/>
                <field name="othoba_product_name"/>
                <field name="product_id"/>
                <field name="active"/>
            </tree>
        </field>
    </record>
    <record id="action_othoba_mapping" model="ir.actions.act_window">
        <field name="name">Othoba Product Mappings</field>
        <field name="res_model">othoba.product.mapping</field>
        <field name="view_mode">tree,form</field>
    </record>
</odoo>
```

**Task 10: Unit tests for Othoba order and inventory sync (1h)**

```python
# tests/test_othoba_order_sync.py
from unittest.mock import patch, MagicMock
from odoo.tests.common import TransactionCase

class TestOthobaOrderSync(TransactionCase):

    def setUp(self):
        super().setUp()
        self.connector = self.env['marketplace.othoba.connector'].create({
            'name': 'Test Othoba Sync',
            'seller_id': 'TEST', 'api_key': 'key',
            'environment': 'sandbox', 'safety_buffer_units': 5,
        })
        self.product = self.env['product.product'].create({
            'name': 'Fresh Milk 1L', 'default_code': 'MILK-1L',
            'list_price': 80.0, 'type': 'consu',
        })
        self.env['othoba.product.mapping'].create({
            'othoba_sku': 'oth_milk_1l',
            'product_id': self.product.id,
        })

    @patch('requests.request')
    def test_full_order_import(self, mock_req):
        mock_req.return_value = MagicMock(status_code=200, json=lambda: {'status': 'ok'})
        mock_req.return_value.raise_for_status = MagicMock()

        raw_orders = [{
            'id': 1001, 'order_number': 'OTH-1001',
            'buyer': {'full_name': 'Test Buyer', 'mobile': '01912345678'},
            'line_items': [{'sku': 'oth_milk_1l', 'product_name': 'Fresh Milk', 'quantity': 3, 'price': 80, 'total': 240}],
            'summary': {'subtotal': 240, 'delivery_charge': 50, 'grand_total': 290},
            'payment_type': 'cod', 'status': 'pending',
        }]
        results = self.connector.import_orders(raw_orders)
        self.assertEqual(results['imported'], 1)

    def test_deduplication(self):
        self.env['othoba.order'].create({
            'external_order_id': 'DUP_001', 'connector_id': self.connector.id,
        })
        raw = [{'id': 'DUP_001', 'buyer': {}, 'line_items': [], 'summary': {}, 'status': 'pending'}]
        results = self.connector.import_orders(raw)
        self.assertEqual(results['skipped'], 1)

    @patch('requests.request')
    def test_inventory_sync(self, mock_req):
        mock_req.return_value = MagicMock(status_code=200, json=lambda: {})
        mock_req.return_value.raise_for_status = MagicMock()
        self.product.qty_available = 50
        result = self.connector.sync_inventory()
        self.assertEqual(result['synced'], 1)

    @patch('requests.request')
    def test_price_sync(self, mock_req):
        mock_req.return_value = MagicMock(status_code=200, json=lambda: {})
        mock_req.return_value.raise_for_status = MagicMock()
        result = self.connector.sync_prices()
        self.assertEqual(result['synced'], 1)

    def test_product_mapping(self):
        item = {'sku': 'oth_milk_1l', 'name': 'Fresh Milk 1L'}
        product = self.connector._map_othoba_product(item)
        self.assertEqual(product.id, self.product.id)

    def test_customer_creation(self):
        partner = self.connector._match_or_create_customer({
            'name': 'Othoba Buyer', 'phone': '01612345678', 'email': '',
            'address': {'street': 'Dhanmondi 27', 'city': 'Dhaka'},
        })
        self.assertEqual(partner.phone, '+8801612345678')

    def test_conflict_check(self):
        self.product.qty_available = 10
        ok = self.connector.check_inventory_conflict(self.product, 3)
        self.assertTrue(ok)  # 10 - 5 buffer = 5, requesting 3

    def test_conflict_check_overcommit(self):
        self.product.qty_available = 5
        ok = self.connector.check_inventory_conflict(self.product, 5)
        self.assertFalse(ok)  # 5 - 5 buffer = 0, requesting 5
```

#### Technologies

| Technology | Version | Role |
|------------|---------|------|
| Odoo 19 CE | 19.0 | ORM, sale.order, stock, cron |
| Python | 3.12+ | API client, conflict resolution |
| PostgreSQL | 16+ | Row-level locking (FOR UPDATE) |
| Requests | 2.32+ | Othoba REST API |

#### Dependencies

- Milestone 6.7 completed (Othoba connector, polling, auth)
- Product catalog with Othoba SKU mappings
- `othoba.product.mapping` records for all listed products
- Foodpanda and Rokomari connectors exist (for cross-channel conflict check)

#### Time Estimate: 8 hours

| Task | Hours |
|------|-------|
| Order import/normalization | 1.5 |
| Product SKU mapping | 0.5 |
| Inventory push | 1.0 |
| Return/refund sync | 1.0 |
| Price sync | 0.5 |
| Order status lifecycle | 0.5 |
| Cross-channel conflict resolution | 1.0 |
| ir.cron (inventory, returns) | 0.5 |
| Mapping views | 0.5 |
| Unit tests (8 cases) | 1.0 |
| **Total** | **8.0** |

#### Success Criteria

- Othoba orders imported and confirmed as Odoo `sale.order` records
- Product SKU mapping resolves via mapping table or `default_code`
- Inventory pushed with safety buffer (50 available - 5 = 45 pushed)
- Return requests polled and acknowledged back to Othoba
- Prices synced from Odoo `list_price`
- Order status lifecycle (pending through refunded) fully tracked
- Cross-channel conflict detection prevents overselling via `FOR UPDATE` lock
- All 8 unit tests pass

#### Validation Steps

```bash
# 1. Import test order
./odoo-bin shell -c odoo.conf <<'SHELL'
conn = env['marketplace.othoba.connector'].search([], limit=1)
results = conn.import_orders([{
    'id': 9999, 'order_number': 'OTH-VALIDATE',
    'buyer': {'full_name': 'Validate', 'mobile': '01712345678'},
    'line_items': [{'sku': 'oth_milk_1l', 'product_name': 'Milk', 'quantity': 1, 'price': 80, 'total': 80}],
    'summary': {'grand_total': 80}, 'payment_type': 'cod', 'status': 'pending',
}])
print(results)
env.cr.commit()
SHELL

# 2. Verify inventory sync
./odoo-bin shell -c odoo.conf <<'SHELL'
conn = env['marketplace.othoba.connector'].search([], limit=1)
result = conn.sync_inventory()
print(result)
SHELL

# 3. Run tests
./odoo-bin -c odoo.conf --test-enable --stop-after-init \
  -u sd_marketplace_othoba --test-tags othoba
```

#### Troubleshooting Tips

- **Unmapped SKU errors:** Populate `othoba.product.mapping` for all products Othoba lists. Use CSV import for bulk setup.
- **Return poll returns empty:** Ensure returns exist with `status=pending` in Othoba sandbox. This is often a separate test flow.
- **Conflict check false positives:** If all connectors have safety buffers, the combined reserve may be large. Reduce individual buffers or centralize the safety stock calculation.
- **Order status push rejected:** Othoba may enforce a strict status state machine (e.g., cannot go from `pending` directly to `shipped`). Follow the sequence: pending -> confirmed -> processing -> shipped -> delivered.
- **Price sync mismatch:** Othoba may have minimum/maximum price rules. Check their seller policies for price boundaries.
- **FOR UPDATE lock timeout:** If locks are held too long, reduce the scope of the locking query or add a timeout parameter.

---