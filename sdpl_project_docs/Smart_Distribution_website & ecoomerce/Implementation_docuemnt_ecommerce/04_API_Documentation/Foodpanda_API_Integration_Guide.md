# Foodpanda API Integration Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Authentication](#authentication)
4. [API Endpoints](#api-endpoints)
5. [Order Integration](#order-integration)
6. [Menu/Inventory Sync](#menuinventory-sync)
7. [Webhook Integration](#webhook-integration)
8. [Error Handling](#error-handling)
9. [Testing](#testing)

---

## Overview

Foodpanda integration enables real-time order processing from Foodpanda platform with webhook-based order notifications and API-based menu/inventory synchronization.

### Key Features

- **Real-time Orders:** Webhook notifications for new orders
- **Menu Sync:** Product availability and pricing synchronization
- **Order Management:** Accept/reject orders via API
- **Preparation Time:** Dynamic preparation time updates

---

## Prerequisites

### Foodpanda Requirements

1. **Merchant Account:** Active Foodpanda merchant account
2. **API Credentials:** Client ID and Secret
3. **Webhook URL:** HTTPS endpoint for receiving events
4. **Store ID:** Foodpanda store identifier

### Configuration Parameters

```json
{
  "client_id": "fp_client_xxx",
  "client_secret": "fp_secret_xxx",
  "store_id": "fp_store_xxx",
  "webhook_secret": "wh_secret_xxx",
  "sandbox": false
}
```

---

## Authentication

### OAuth 2.0 Flow

**Token Endpoint:** `POST https://api.foodpanda.com/oauth/token`

**Request:**
```json
{
  "grant_type": "client_credentials",
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "scope": "menu orders"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

---

## API Endpoints

### Base URL

```
Production: https://api.foodpanda.com/v1
Sandbox: https://api-sandbox.foodpanda.com/v1
```

### Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/stores/{id}/menu` | Get menu items |
| PUT | `/stores/{id}/menu` | Update menu |
| GET | `/stores/{id}/orders` | Get orders |
| GET | `/orders/{id}` | Get order details |
| POST | `/orders/{id}/accept` | Accept order |
| POST | `/orders/{id}/reject` | Reject order |
| POST | `/orders/{id}/ready` | Mark as ready |

---

## Order Integration

### Order Webhook

**Endpoint:** `POST /webhooks/foodpanda`

**Event: order.created**

```json
{
  "event": "order.created",
  "timestamp": "2026-02-08T12:30:00Z",
  "data": {
    "order_id": "FP-20260208-123456",
    "store_id": "fp_store_xxx",
    "status": "pending",
    "customer": {
      "name": "Sarah Khan",
      "phone": "+8801712345678"
    },
    "items": [
      {
        "product_id": "fp_product_123",
        "name": "Nannys Baby Diapers Size 4",
        "quantity": 2,
        "unit_price": 850.00,
        "total_price": 1700.00
      }
    ],
    "totals": {
      "subtotal": 1700.00,
      "delivery_fee": 50.00,
      "discount": 0,
      "total": 1750.00
    },
    "delivery": {
      "address": "House 25, Road 12, Gulshan 1",
      "instructions": "Call when arriving"
    },
    "created_at": "2026-02-08T12:30:00Z"
  }
}
```

### Accept Order

**Request:**
```bash
curl -X POST https://api.foodpanda.com/v1/orders/FP-20260208-123456/accept \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "preparation_time": 15
  }'
```

### Reject Order

**Request:**
```bash
curl -X POST https://api.foodpanda.com/v1/orders/FP-20260208-123456/reject \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "reason": "out_of_stock",
    "message": "Product temporarily out of stock"
  }'
```

---

## Menu/Inventory Sync

### Update Menu Item

**Request:**
```bash
curl -X PUT https://api.foodpanda.com/v1/stores/fp_store_xxx/menu \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {
        "product_id": "fp_product_123",
        "name": "Nannys Baby Diapers Size 4",
        "price": 850.00,
        "available": true,
        "stock_count": 150
      }
    ]
  }'
```

### Stock Update Schedule

| Operation | Frequency | Method |
|-----------|-----------|--------|
| Stock Sync | Every 5 minutes | API Push |
| Price Sync | On change | API Push |
| Availability | Real-time | API Push |

---

## Webhook Integration

### Webhook Events

| Event | Description |
|-------|-------------|
| `order.created` | New order received |
| `order.cancelled` | Order cancelled |
| `order.picked_up` | Order picked up by rider |
| `order.delivered` | Order delivered |

### Webhook Verification

```python
import hmac
import hashlib

def verify_foodpanda_webhook(payload, signature, secret):
    expected = hmac.new(
        secret.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(signature, expected)
```

---

## Error Handling

### Common Errors

| Error Code | Description | Resolution |
|------------|-------------|------------|
| `invalid_token` | Authentication failed | Refresh token |
| `order_not_found` | Order doesn't exist | Check order ID |
| `already_processed` | Order already handled | Skip processing |
| `menu_sync_failed` | Menu update failed | Retry with backoff |

### Retry Logic

```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
def sync_menu_to_foodpanda(store_id, menu_data):
    response = requests.put(
        f"{BASE_URL}/stores/{store_id}/menu",
        json=menu_data,
        headers=get_auth_headers()
    )
    response.raise_for_status()
    return response.json()
```

---

## Testing

### Sandbox Environment

Use Foodpanda sandbox for testing:

```
Base URL: https://api-sandbox.foodpanda.com/v1
```

### Test Scenarios

1. Order creation webhook
2. Order acceptance/rejection
3. Menu synchronization
4. Stock updates
5. Error handling

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
