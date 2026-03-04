# System Integration Architecture

## Smart Distribution E-Commerce Website & Multi-Channel Integration Project

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Status:** Draft for Review  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Integration Strategy](#2-integration-strategy)
3. [Integration Patterns](#3-integration-patterns)
4. [External System Integrations](#4-external-system-integrations)
5. [Data Transformation](#5-data-transformation)
6. [Error Handling and Recovery](#6-error-handling-and-recovery)
7. [Security Considerations](#7-security-considerations)
8. [Monitoring and Governance](#8-monitoring-and-governance)
9. [Appendices](#9-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines the integration architecture for connecting the Smart Distribution E-Commerce platform with external systems including marketplaces, payment gateways, courier services, and notification providers.

### 1.2 Integration Landscape

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    INTEGRATION LANDSCAPE                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                           ┌───────────────┐                             │
│                           │ Smart Dist    │                             │
│                           │ E-Commerce    │                             │
│                           │ Platform      │                             │
│                           └───────┬───────┘                             │
│                                   │                                      │
│        ┌──────────────────────────┼──────────────────────────┐          │
│        │                          │                          │          │
│        ▼                          ▼                          ▼          │
│  ┌──────────┐              ┌──────────┐              ┌──────────┐      │
│  │MARKETPLACES│            │ PAYMENTS │              │ LOGISTICS│      │
│  ├──────────┤              ├──────────┤              ├──────────┤      │
│  │Rokomari  │              │bKash     │              │Pathao    │      │
│  │Foodpanda │              │Nagad     │              │Redx      │      │
│  │Othoba    │              │SSLCommerz│              │          │      │
│  │Chaldal   │              │          │              │          │      │
│  └──────────┘              └──────────┘              └──────────┘      │
│                                                                          │
│        ┌──────────────────────────┬──────────────────────────┐          │
│        │                          │                          │          │
│        ▼                          ▼                          ▼          │
│  ┌──────────┐              ┌──────────┐              ┌──────────┐      │
│  │NOTIFICATIONS             │ ERP      │              │ SOCIAL   │      │
│  ├──────────┤              ├──────────┤              ├──────────┤      │
│  │SMS Gateway│              │Odoo 19   │              │Facebook  │      │
│  │Email     │              │ERP Core  │              │Instagram │      │
│  │WhatsApp  │              │          │              │          │      │
│  └──────────┘              └──────────┘              └──────────┘      │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Integration Requirements Summary

| Category | Count | Priority |
|----------|-------|----------|
| Marketplaces | 4 | Critical |
| Payment Gateways | 3 | Critical |
| Courier Services | 2 | Critical |
| Notification Services | 3 | High |
| Social Platforms | 2 | Medium |

---

## 2. Integration Strategy

### 2.1 Integration Approach

The system employs a hybrid integration approach combining multiple patterns based on external system capabilities:

| Pattern | Use Case | Systems |
|---------|----------|---------|
| **API Polling** | Scheduled data retrieval | Rokomari, Othoba, Chaldal |
| **Webhook Push** | Real-time notifications | Foodpanda, Payments |
| **Event-Driven** | Internal state changes | Inventory sync |
| **Message Queue** | Async processing | All integrations |

### 2.2 Integration Architecture Layers

```
┌─────────────────────────────────────────────────────────────────────────┐
│                   INTEGRATION ARCHITECTURE LAYERS                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  LAYER 4: EXTERNAL SYSTEMS                                         │  │
│  │  - Marketplace APIs (Rokomari, Foodpanda, Othoba, Chaldal)         │  │
│  │  - Payment APIs (bKash, Nagad, SSLCommerz)                         │  │
│  │  - Courier APIs (Pathao, Redx)                                     │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    ▲                                     │
│                                    │ HTTPS / REST / Webhook              │
│                                    ▼                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  LAYER 3: CONNECTOR ADAPTERS                                       │  │
│  │  - Authentication handling (OAuth, API Keys, HMAC)                 │  │
│  │  - Protocol translation (REST, SOAP, GraphQL)                      │  │
│  │  - Rate limiting and throttling                                    │  │
│  │  - Retry logic and circuit breakers                                │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    ▲                                     │
│                                    │ Internal API                        │
│                                    ▼                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  LAYER 2: INTEGRATION SERVICES                                     │  │
│  │  - Order Import Service                                            │  │
│  │  - Inventory Sync Service                                          │  │
│  │  - Payment Processing Service                                      │  │
│  │  - Notification Service                                            │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                    ▲                                     │
│                                    │ Events / ORM                        │
│                                    ▼                                     │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  LAYER 1: CORE BUSINESS MODULES                                    │  │
│  │  - Sales Management                                                │  │
│  │  - Inventory Management                                            │  │
│  │  - Customer Management                                             │  │
│  │  - Product Catalog                                                 │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Integration Patterns

### 3.1 API Polling Pattern

**Description:** Scheduled polling of external APIs for new data

**Used By:** Rokomari, Othoba, Chaldal

**Architecture:**

```
┌──────────┐    ┌──────────────┐    ┌──────────┐    ┌──────────┐
│  Celery  │───►│   Polling    │───►│ External │───►│  Order   │
│  Scheduler    │   Connector  │    │   API    │    │ Processor│
└──────────┘    └──────────────┘    └──────────┘    └────┬─────┘
                              │                          │
                              │ Error                    │ Success
                              ▼                          ▼
                       ┌──────────┐               ┌──────────┐
                       │ Retry    │               │ Create   │
                       │ Queue    │               │ Sale     │
                       └──────────┘               │ Order    │
                                                  └──────────┘
```

**Implementation:**

```python
# Celery scheduled task
@shared_task(bind=True, max_retries=3)
def poll_marketplace_orders(self, marketplace_name: str):
    """
    Poll marketplace for new orders.
    
    Args:
        marketplace_name: Name of marketplace connector to use
    """
    connector = get_connector(marketplace_name)
    
    try:
        last_sync = connector.get_last_sync_time()
        orders = connector.import_orders(since=last_sync)
        
        for order_data in orders:
            try:
                connector.create_sale_order(order_data)
            except DuplicateOrderError:
                logger.info(f"Skipping duplicate: {order_data['external_id']}")
                continue
            except ValidationError as e:
                logger.error(f"Validation error: {e}")
                log_failed_order(connector, order_data, str(e))
        
        connector.update_last_sync_time()
        
    except APIRateLimitError as e:
        # Retry with exponential backoff
        retry_in = e.retry_after or 60
        raise self.retry(countdown=retry_in)
        
    except APIError as e:
        logger.error(f"API error: {e}")
        raise self.retry(countdown=300)
```

**Configuration:**

| Marketplace | Frequency | Batch Size | Timeout |
|-------------|-----------|------------|---------|
| Rokomari | 15 minutes | 50 orders | 30s |
| Othoba | 15 minutes | 50 orders | 30s |
| Chaldal | 15 minutes | 50 orders | 30s |

### 3.2 Webhook Push Pattern

**Description:** Real-time event notifications from external systems

**Used By:** Foodpanda, Payment Gateways

**Architecture:**

```
┌──────────┐    ┌──────────────┐    ┌──────────┐    ┌──────────┐
│ External │───►│   Webhook    │───►│  Event   │───►│ Async    │
│  System  │    │   Endpoint   │    │  Queue   │    │ Processor│
└──────────┘    └──────────────┘    └──────────┘    └──────────┘
                       │
                       │ Signature
                       │ Verification
                       ▼
                ┌──────────┐
                │  HMAC    │
                │ Validate │
                └──────────┘
```

**Implementation:**

```python
# Webhook controller
class FoodpandaWebhook(http.Controller):
    
    @http.route('/api/webhook/foodpanda/order', 
                type='json', auth='none', methods=['POST'], csrf=False)
    def handle_order_webhook(self, **kwargs):
        """
        Handle Foodpanda order webhook.
        
        Requirements:
        - Respond within 2 seconds
        - Verify HMAC signature
        - Queue for async processing
        """
        try:
            # Get signature from header
            signature = request.httprequest.headers.get('X-Foodpanda-Signature')
            payload = request.jsonrequest
            
            # Verify signature
            if not self._verify_signature(payload, signature):
                return {'error': 'Invalid signature'}, 401
            
            # Validate payload structure
            if not self._validate_payload(payload):
                return {'error': 'Invalid payload'}, 400
            
            # Queue for processing (must respond quickly)
            process_foodpanda_order.delay(payload)
            
            return {
                'status': 'accepted',
                'message': 'Order queued for processing',
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Webhook error: {e}")
            return {'error': 'Internal server error'}, 500
    
    def _verify_signature(self, payload: dict, signature: str) -> bool:
        """Verify webhook HMAC signature."""
        secret = get_webhook_secret('foodpanda')
        expected = hmac.new(
            secret.encode(),
            json.dumps(payload, separators=(',', ':')).encode(),
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected, signature)
```

### 3.3 Event-Driven Pattern

**Description:** Internal events trigger integration actions

**Used By:** Inventory synchronization

**Architecture:**

```
┌──────────┐    ┌──────────────┐    ┌──────────┐    ┌──────────┐
│  Stock   │───►│   Odoo       │───►│  Celery  │───►│  Push to │
│  Change  │    │   Event      │    │  Task    │    │  All     │
│          │    │   Listener   │    │          │    │Channels  │
└──────────┘    └──────────────┘    └──────────┘    └──────────┘
```

**Implementation:**

```python
# Event listener on stock move
class StockMove(models.Model):
    _inherit = 'stock.move'
    
    def _action_done(self, cancel_backorder=False):
        """Override to trigger inventory sync."""
        result = super()._action_done(cancel_backorder)
        
        # Trigger sync for affected products
        for move in self:
            if move.product_id.type == 'product':
                self.env['inventory.sync.manager'].sudo().trigger_sync(
                    move.product_id.id
                )
        
        return result

# Sync manager
class InventorySyncManager(models.Model):
    _name = 'inventory.sync.manager'
    
    def trigger_sync(self, product_id: int):
        """
        Trigger inventory sync for product across all channels.
        
        Creates parallel tasks for each marketplace.
        """
        product = self.env['product.product'].browse(product_id)
        
        # Get active marketplace mappings
        mappings = self.env['marketplace.product.mapping'].search([
            ('product_id', '=', product_id),
            ('active', '=', True)
        ])
        
        # Create parallel sync tasks
        tasks = []
        for mapping in mappings:
            tasks.append(
                sync_inventory_to_marketplace.s(
                    product_id,
                    mapping.marketplace_id.id
                )
            )
        
        # Execute in parallel
        if tasks:
            group(tasks).apply_async()
```

### 3.4 Message Queue Pattern

**Description:** Asynchronous processing via message queue

**Used By:** All background operations

**Architecture:**

```
┌──────────┐    ┌──────────────┐    ┌──────────┐    ┌──────────┐
│  Service │───►│    Redis     │───►│  Celery  │───►│  Worker  │
│          │    │    Queue     │    │  Broker  │    │  Pool    │
└──────────┘    └──────────────┘    └──────────┘    └──────────┘
                                                       │
                                    ┌──────────────────┼──────────────────┐
                                    │                  │                  │
                                    ▼                  ▼                  ▼
                              ┌──────────┐      ┌──────────┐      ┌──────────┐
                              │ Success  │      │ Retry    │      │ Dead     │
                              │ Handler  │      │ Handler  │      │ Letter   │
                              └──────────┘      └──────────┘      └──────────┘
```

---

## 4. External System Integrations

### 4.1 Marketplace Integrations

#### 4.1.1 Rokomari.com

**Integration Type:** REST API (Polling)

**Capabilities:**
- Order import
- Order status update
- Inventory sync
- Product catalog sync

**API Details:**

```yaml
BaseURL: https://api.rokomari.com/v2
Authentication: Bearer Token
RateLimit: 100 requests/minute

Endpoints:
  GetOrders:
    Method: GET
    Path: /orders
    Parameters:
      - from_date (ISO 8601)
      - status (pending, confirmed)
      - limit (max 100)
    Response: Order[]
  
  UpdateOrderStatus:
    Method: PUT
    Path: /orders/{order_id}/status
    Body:
      status: string
      tracking_number: string (optional)
  
  UpdateStock:
    Method: PUT
    Path: /products/{product_id}/stock
    Body:
      stock_quantity: integer
      available: boolean
```

**Data Mapping:**

| Rokomari Field | Odoo Field | Transform |
|----------------|------------|-----------|
| order_id | external_order_id | Direct |
| customer.phone | partner.phone | Normalize +880 |
| items[].sku | product.default_code | Direct |
| items[].quantity | order_line.product_uom_qty | Direct |
| total_amount | amount_total | Direct |

#### 4.1.2 Foodpanda

**Integration Type:** Webhook + REST

**Capabilities:**
- Real-time order notifications
- Order acceptance/rejection
- Menu availability sync
- Preparation time updates

**Webhook Events:**

| Event | Description | Payload |
|-------|-------------|---------|
| order.created | New order received | Order details |
| order.updated | Order modified | Changes |
| order.cancelled | Order cancelled | Reason |
| menu.sync | Menu sync request | - |

#### 4.1.3 Othoba.com

**Integration Type:** REST API (Polling)

Similar to Rokomari with platform-specific field mappings.

#### 4.1.4 Chaldal.com

**Integration Type:** REST API (Polling)

Vendor-specific API for grocery marketplace.

### 4.2 Payment Gateway Integrations

#### 4.2.1 SSLCommerz (Primary Gateway)

**Integration Type:** Hosted Payment Page + Webhook

**Flow:**

```
1. Customer selects SSLCommerz at checkout
2. System creates order with status 'pending_payment'
3. Redirect to SSLCommerz hosted page
4. Customer completes payment on SSLCommerz
5. SSLCommerz redirects to success/fail URL
6. SSLCommerz sends IPN webhook
7. System validates and confirms order
```

**API Details:**

```yaml
Sandbox: https://sandbox.sslcommerz.com
Production: https://securepay.sslcommerz.com

Endpoints:
  InitiatePayment:
    Method: POST
    Path: /gwprocess/v4/api.php
    Required Fields:
      - store_id
      - store_passwd
      - total_amount
      - currency (BDT)
      - tran_id (unique)
      - success_url
      - fail_url
      - cancel_url
      - cus_name
      - cus_email
      - cus_phone
  
  ValidatePayment:
    Method: GET
    Path: /validator/api/validationserverAPI.php
    Parameters:
      - val_id
      - store_id
      - store_passwd
```

#### 4.2.2 bKash (Direct Integration)

**Integration Type:** REST API

**Flow:**

```
1. Create Payment (get paymentID)
2. Execute Payment (confirm)
3. Query Payment (verify status)
4. Refund (if needed)
```

### 4.3 Courier Integrations

#### 4.3.1 Pathao Courier

**Integration Type:** REST API

**Capabilities:**
- Create parcel
- Schedule pickup
- Track shipment
- COD reconciliation

**API Endpoints:**

```yaml
BaseURL: https://api.pathao.com/v1
Authentication: Bearer Token

Endpoints:
  CreateParcel:
    Method: POST
    Path: /parcels
    Body:
      store_id: string
      merchant_order_id: string
      recipient_name: string
      recipient_phone: string
      recipient_address: string
      recipient_city: string
      recipient_zone: string
      recipient_area: string
      delivery_type: 48 (normal) | 24 (express)
      item_type: 1 (parcel) | 2 (document)
      special_instruction: string
      item_quantity: integer
      item_weight: float
      amount_to_collect: float
      item_description: string
```

---

## 5. Data Transformation

### 5.1 Order Normalization

All marketplace orders are normalized to a common format:

```python
NormalizedOrder = {
    "external_id": str,           # Platform order ID
    "external_order_number": str, # Platform order number
    "order_date": datetime,       # Order creation time
    "customer": {
        "name": str,
        "phone": str,             # Normalized BD format
        "email": Optional[str],
    },
    "items": [{
        "sku": str,
        "name": str,
        "quantity": int,
        "unit_price": Decimal,
    }],
    "shipping_address": {
        "name": str,
        "phone": str,
        "address_line1": str,
        "address_line2": Optional[str],
        "city": str,
        "area": str,
        "postal_code": Optional[str],
    },
    "billing_address": {
        # Same structure as shipping
    },
    "payment_method": str,        # bkash, cod, card, etc.
    "payment_status": str,        # pending, paid, failed
    "total_amount": Decimal,
    "shipping_cost": Decimal,
    "discount_amount": Decimal,
    "currency": str,              # BDT
    "notes": Optional[str],
    "raw_data": dict,             # Original platform response
}
```

### 5.2 Phone Number Normalization

Bangladesh phone numbers are normalized to a standard format:

```python
def normalize_bd_phone(phone: str) -> str:
    """
    Normalize Bangladesh phone number to 01XXXXXXXXX format.
    
    Examples:
        +8801712345678 → 01712345678
        8801712345678 → 01712345678
        01712-345-678 → 01712345678
    """
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', phone)
    
    # Remove country code if present
    if digits.startswith('88'):
        digits = digits[2:]
    
    # Ensure valid Bangladesh mobile format
    if len(digits) == 10 and digits.startswith('1'):
        digits = '0' + digits
    
    return digits if len(digits) == 11 else ''
```

---

## 6. Error Handling and Recovery

### 6.1 Error Classification

| Category | Description | Retry Strategy |
|----------|-------------|----------------|
| Transient | Network timeout, rate limit | Exponential backoff |
| Business | Validation error, duplicate | Log and skip |
| System | Server error (5xx) | Retry with backoff |
| Auth | Authentication failure | Alert admin |

### 6.2 Retry Configuration

```python
# Celery retry settings
RETRY_CONFIG = {
    'max_retries': 3,
    'retry_backoff': True,
    'retry_backoff_max': 600,  # 10 minutes
    'retry_jitter': True,      # Add randomness
}

# Platform-specific delays
PLATFORM_RETRY_DELAYS = {
    'rokomari': [60, 300, 900],      # 1min, 5min, 15min
    'foodpanda': [5, 30, 120],       # 5s, 30s, 2min
    'othoba': [60, 300, 900],
    'chaldal': [60, 300, 900],
}
```

### 6.3 Circuit Breaker Pattern

```python
class CircuitBreaker:
    """
    Circuit breaker for external API calls.
    
    States:
    - CLOSED: Normal operation
    - OPEN: Failing, reject requests
    - HALF_OPEN: Testing if recovered
    """
    
    def __init__(self, failure_threshold=5, recovery_timeout=60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = 'CLOSED'
    
    def call(self, func, *args, **kwargs):
        if self.state == 'OPEN':
            if self._should_attempt_reset():
                self.state = 'HALF_OPEN'
            else:
                raise CircuitBreakerOpenError()
        
        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
        except Exception as e:
            self._on_failure()
            raise
    
    def _on_failure(self):
        self.failure_count += 1
        self.last_failure_time = time.time()
        if self.failure_count >= self.failure_threshold:
            self.state = 'OPEN'
    
    def _on_success(self):
        self.failure_count = 0
        self.state = 'CLOSED'
    
    def _should_attempt_reset(self):
        return time.time() - self.last_failure_time >= self.recovery_timeout
```

---

## 7. Security Considerations

### 7.1 Authentication Methods

| System | Method | Implementation |
|--------|--------|----------------|
| Rokomari | Bearer Token | Header: Authorization: Bearer {token} |
| Foodpanda | HMAC-SHA256 | Signature in header |
| SSLCommerz | API Key + Password | POST parameters |
| bKash | OAuth 2.0 | Token exchange |
| Pathao | Bearer Token | Header: Authorization: Bearer {token} |

### 7.2 Credential Storage

All credentials stored encrypted in database:

```python
class EncryptedCredentials:
    """
    Encrypt sensitive credentials using AES-256.
    """
    
    def encrypt(self, plaintext: str) -> str:
        """Encrypt credential."""
        key = get_encryption_key()
        cipher = AES.new(key, AES.MODE_GCM)
        ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode())
        return base64.b64encode(cipher.nonce + tag + ciphertext).decode()
    
    def decrypt(self, encrypted: str) -> str:
        """Decrypt credential."""
        key = get_encryption_key()
        data = base64.b64decode(encrypted)
        nonce, tag, ciphertext = data[:16], data[16:32], data[32:]
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        return cipher.decrypt_and_verify(ciphertext, tag).decode()
```

### 7.3 Webhook Security

All webhooks validated using:
- HMAC signature verification
- Timestamp validation (reject old requests)
- IP allowlisting (where applicable)

---

## 8. Monitoring and Governance

### 8.1 Integration Metrics

| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| sync_success_rate | % of successful syncs | <95% |
| avg_sync_duration | Average sync time | >60s |
| pending_sync_count | Queued syncs | >100 |
| api_error_rate | Failed API calls | >5% |
| webhook_latency | Webhook response time | >2s |

### 8.2 Integration Dashboard

Real-time monitoring of:
- Active integrations
- Last sync times
- Error logs
- Queue depths
- API rate limit status

---

## 9. Appendices

### 9.1 Integration Test Matrix

| Integration | Unit Tests | Integration Tests | E2E Tests |
|-------------|------------|-------------------|-----------|
| Rokomari | ✓ | ✓ | ✓ |
| Foodpanda | ✓ | ✓ | ✓ |
| Othoba | ✓ | ✓ | ✓ |
| Chaldal | ✓ | ✓ | ✓ |
| bKash | ✓ | ✓ | ✓ (Sandbox) |
| SSLCommerz | ✓ | ✓ | ✓ (Sandbox) |
| Pathao | ✓ | ✓ | ✓ (Sandbox) |

### 9.2 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

**End of Document**
