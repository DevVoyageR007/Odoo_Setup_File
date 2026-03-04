# Webhook API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Webhook Registration](#webhook-registration)
3. [Webhook Events](#webhook-events)
4. [Event Payloads](#event-payloads)
5. [Webhook Security](#webhook-security)
6. [Retry Policy](#retry-policy)
7. [Webhook Testing](#webhook-testing)
8. [Best Practices](#best-practices)
9. [Integration Guide](#integration-guide)

---

## Overview

Webhooks provide real-time event notifications from the Smart Distribution E-Commerce platform to external systems. Instead of polling for changes, subscribe to events and receive push notifications.

### Supported Events

| Category | Events |
|----------|--------|
| **Orders** | created, updated, cancelled, shipped, delivered |
| **Payments** | initiated, completed, failed, refunded |
| **Products** | created, updated, stock_changed |
| **Inventory** | low_stock, out_of_stock, restocked |
| **Customers** | created, updated |

---

## Webhook Registration

### Register Webhook

**Endpoint:** `POST /webhooks`

**Authentication:** Required (Admin)

**Request Body:**
```json
{
  "url": "https://your-domain.com/webhook",
  "events": [
    "order.created",
    "order.shipped",
    "payment.completed"
  ],
  "secret": "your_webhook_secret",
  "is_active": true,
  "description": "Production webhook endpoint"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "id": "wh_abc123",
    "url": "https://your-domain.com/webhook",
    "events": ["order.created", "order.shipped", "payment.completed"],
    "secret": "whsec_xxx",
    "is_active": true,
    "created_at": "2026-02-08T12:00:00+06:00"
  }
}
```

### List Webhooks

**Endpoint:** `GET /webhooks`

### Update Webhook

**Endpoint:** `PUT /webhooks/{id}`

### Delete Webhook

**Endpoint:** `DELETE /webhooks/{id}`

### Test Webhook

**Endpoint:** `POST /webhooks/{id}/test`

**Request Body:**
```json
{
  "event": "order.created"
}
```

---

## Webhook Events

### Event Format

All webhook events follow this structure:

```json
{
  "id": "evt_abc123",
  "object": "event",
  "type": "order.created",
  "created": 1707402000,
  "data": {
    "object": {
      // Event-specific data
    }
  }
}
```

### Event Types

| Event | Description |
|-------|-------------|
| `order.created` | New order placed |
| `order.updated` | Order details changed |
| `order.cancelled` | Order cancelled |
| `order.shipped` | Order shipped |
| `order.delivered` | Order delivered |
| `payment.completed` | Payment successful |
| `payment.failed` | Payment failed |
| `product.updated` | Product information changed |
| `product.stock_changed` | Product stock level changed |
| `inventory.low_stock` | Product stock running low |
| `customer.created` | New customer registered |

---

## Event Payloads

### Order Created

```json
{
  "id": "evt_order_001",
  "type": "order.created",
  "created": 1707402000,
  "data": {
    "object": {
      "id": "SD-20260208-0001",
      "order_number": "SD-20260208-0001",
      "channel": "d2c",
      "status": "pending",
      "customer": {
        "id": 123,
        "name": "Sarah Khan",
        "email": "sarah@example.com",
        "phone": "+8801712345678"
      },
      "items": [
        {
          "product_id": 456,
          "name": "Nannys Baby Diapers",
          "quantity": 2,
          "price": 850.00
        }
      ],
      "total": 1834.50,
      "currency": "BDT",
      "created_at": "2026-02-08T12:30:00+06:00"
    }
  }
}
```

### Payment Completed

```json
{
  "id": "evt_pay_001",
  "type": "payment.completed",
  "created": 1707402300,
  "data": {
    "object": {
      "id": "PAY-20260208-001",
      "order_id": "SD-20260208-0001",
      "method": "bkash",
      "amount": 1834.50,
      "transaction_id": "BK8J8A8M8X",
      "paid_at": "2026-02-08T12:35:00+06:00"
    }
  }
}
```

### Product Stock Changed

```json
{
  "id": "evt_stock_001",
  "type": "product.stock_changed",
  "created": 1707402400,
  "data": {
    "object": {
      "product_id": 456,
      "sku": "NAN-DBL-S4-50",
      "name": "Nannys Baby Diapers Size 4",
      "previous_quantity": 150,
      "current_quantity": 45,
      "previous_status": "in_stock",
      "current_status": "low_stock",
      "reason": "sale"
    }
  }
}
```

---

## Webhook Security

### Signature Verification

Each webhook request includes a signature header for verification:

```
X-Webhook-Signature: sha256=<hex_encoded_signature>
```

**Verification Code (Python):**
```python
import hmac
import hashlib

def verify_webhook(payload: bytes, signature: str, secret: str) -> bool:
    expected_signature = hmac.new(
        secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(
        f"sha256={expected_signature}",
        signature
    )
```

**Verification Code (Node.js):**
```javascript
const crypto = require('crypto');

function verifyWebhook(payload, signature, secret) {
  const expectedSignature = crypto
    .createHmac('sha256', secret)
    .update(payload)
    .digest('hex');
  
  return crypto.timingSafeEqual(
    Buffer.from(signature),
    Buffer.from(`sha256=${expectedSignature}`)
  );
}
```

### Security Best Practices

1. **Always verify signatures**
2. **Use HTTPS endpoints only**
3. **Implement idempotency checks**
4. **Return 200 OK quickly**
5. **Process webhooks asynchronously**

---

## Retry Policy

### Retry Schedule

| Attempt | Delay | Total Time |
|---------|-------|------------|
| 1 | Immediate | 0s |
| 2 | 5 seconds | 5s |
| 3 | 25 seconds | 30s |
| 4 | 2 minutes | 2m 30s |
| 5 | 10 minutes | 12m 30s |
| 6 | 1 hour | 1h 12m |

### Failed Delivery

After 6 failed attempts:
- Webhook is disabled
- Notification sent to admin
- Events stored for manual review

---

## Webhook Testing

### Using ngrok for Local Development

```bash
# Start ngrok
ngrok http 3000

# Register webhook with ngrok URL
curl -X POST https://api.smartdistributionbd.com/v1/webhooks \
  -H "Authorization: Bearer TOKEN" \
  -d '{
    "url": "https://abc123.ngrok.io/webhook",
    "events": ["order.created"]
  }'

# Trigger test event
curl -X POST https://api.smartdistributionbd.com/v1/webhooks/wh_xxx/test \
  -H "Authorization: Bearer TOKEN" \
  -d '{"event": "order.created"}'
```

---

## Best Practices

### Idempotency

Handle duplicate events gracefully:

```python
class WebhookHandler:
    def handle_order_created(self, event_data):
        order_id = event_data['id']
        
        # Check if already processed
        if self.is_processed(order_id):
            return {'status': 'already_processed'}
        
        # Process order
        self.process_order(event_data)
        
        # Mark as processed
        self.mark_processed(order_id)
        
        return {'status': 'processed'}
```

### Asynchronous Processing

```python
from celery import shared_task

@shared_task
def process_webhook_async(event_type, event_data):
    handler = WebhookHandler()
    handler.process(event_type, event_data)

# In your webhook endpoint
def webhook_endpoint(request):
    payload = request.body
    
    # Verify signature
    if not verify_webhook(payload, request.headers['X-Webhook-Signature']):
        return {'error': 'Invalid signature'}, 401
    
    event = json.loads(payload)
    
    # Queue for async processing
    process_webhook_async.delay(event['type'], event['data'])
    
    # Return immediately
    return {'status': 'received'}, 200
```

---

## Integration Guide

### Step-by-Step Integration

1. **Create HTTPS endpoint** on your server
2. **Register webhook** with your endpoint URL
3. **Implement signature verification**
4. **Process events asynchronously**
5. **Return 200 OK** within 5 seconds
6. **Implement retry handling**

### Example Webhook Endpoint

```python
from flask import Flask, request, jsonify
import hmac
import hashlib

app = Flask(__name__)
WEBHOOK_SECRET = "your_webhook_secret"

@app.route('/webhook', methods=['POST'])
def webhook():
    # Get signature from header
    signature = request.headers.get('X-Webhook-Signature')
    if not signature:
        return jsonify({'error': 'Missing signature'}), 401
    
    # Verify signature
    expected = hmac.new(
        WEBHOOK_SECRET.encode(),
        request.data,
        hashlib.sha256
    ).hexdigest()
    
    if not hmac.compare_digest(f"sha256={expected}", signature):
        return jsonify({'error': 'Invalid signature'}), 401
    
    # Parse event
    event = request.json
    
    # Process based on event type
    if event['type'] == 'order.created':
        handle_order_created(event['data']['object'])
    elif event['type'] == 'payment.completed':
        handle_payment_completed(event['data']['object'])
    
    return jsonify({'status': 'success'}), 200

def handle_order_created(order_data):
    # Process new order
    print(f"New order: {order_data['order_number']}")

def handle_payment_completed(payment_data):
    # Process payment
    print(f"Payment completed: {payment_data['transaction_id']}")
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
