# RESTful API Specification Document

## Smart Distribution E-Commerce API

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Draft for Review

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [API Architecture Overview](#api-architecture-overview)
3. [Base URL and Environments](#base-url-and-environments)
4. [Authentication Methods](#authentication-methods)
5. [Request/Response Format](#requestresponse-format)
6. [HTTP Status Codes](#http-status-codes)
7. [API Endpoints Overview](#api-endpoints-overview)
8. [Pagination](#pagination)
9. [Filtering and Sorting](#filtering-and-sorting)
10. [Rate Limiting](#rate-limiting)
11. [Error Handling](#error-handling)
12. [Code Examples](#code-examples)

---

## Executive Summary

This document defines the RESTful API specifications for the Smart Distribution E-Commerce platform. The API enables integration between the Next.js frontend, Odoo 19 CE backend, and various third-party services including marketplaces, payment gateways, and courier services.

**API Design Principles:**
- RESTful architecture with resource-oriented URLs
- JSON data format for all requests and responses
- HTTPS only for all communications
- OAuth 2.0 + API Key authentication
- Comprehensive error handling with descriptive messages
- Versioned API paths for backward compatibility

---

## API Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        API GATEWAY                               │
│                   (Nginx Reverse Proxy)                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐   │
│  │   REST API   │  │  JSON-RPC    │  │     Webhooks         │   │
│  │   (Public)   │  │  (Internal)  │  │   (External)         │   │
│  └──────┬───────┘  └──────┬───────┘  └──────────┬───────────┘   │
│         │                  │                      │              │
│         └──────────────────┼──────────────────────┘              │
│                            │                                     │
│                   ┌────────▼────────┐                            │
│                   │  Odoo 19 CE     │                            │
│                   │  (Python 3.11)  │                            │
│                   └────────┬────────┘                            │
│                            │                                     │
│         ┌──────────────────┼──────────────────┐                 │
│         │                  │                  │                 │
│    ┌────▼────┐       ┌────▼────┐       ┌────▼────┐             │
│    │PostgreSQL│       │  Redis  │       │  Celery │             │
│    │   15    │       │   7.x   │       │   5.x   │             │
│    └─────────┘       └─────────┘       └─────────┘             │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Base URL and Environments

### Environment URLs

| Environment | Base URL | Description |
|-------------|----------|-------------|
| **Development** | `https://api-dev.smartdistributionbd.com/v1` | Local development and testing |
| **Staging** | `https://api-staging.smartdistributionbd.com/v1` | Pre-production testing |
| **Production** | `https://api.smartdistributionbd.com/v1` | Live production environment |

### API Versioning

- Current Version: `v1`
- Version included in URL path
- Breaking changes trigger new version (v2, v3, etc.)
- Previous versions supported for minimum 12 months

---

## Authentication Methods

### 1. OAuth 2.0 (Primary)

Used for user authentication and session management.

**Token Endpoint:**
```
POST /oauth/token
```

**Request:**
```json
{
  "grant_type": "password",
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "username": "user@example.com",
  "password": "secure_password",
  "scope": "read write"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "refresh_token": "def50200a4c8d3b2e9f1...",
  "scope": "read write"
}
```

**Usage in Requests:**
```
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
```

### 2. API Key Authentication

Used for server-to-server integrations and webhook verification.

**Header Format:**
```
X-API-Key: sd_live_xxxxxxxxxxxxxxxxxxxxxxxx
```

**API Key Types:**
| Type | Prefix | Usage |
|------|--------|-------|
| Live | `sd_live_` | Production environment |
| Test | `sd_test_` | Development/Testing |
| Webhook | `sd_wh_` | Webhook endpoints |

### 3. Phone OTP Authentication

Bangladesh-specific mobile-first authentication.

**Request OTP:**
```
POST /auth/phone-otp
```
```json
{
  "phone": "+8801712345678"
}
```

**Verify OTP:**
```
POST /auth/verify-otp
```
```json
{
  "phone": "+8801712345678",
  "otp": "123456",
  "device_id": "unique_device_identifier"
}
```

---

## Request/Response Format

### Standard Request Headers

| Header | Required | Description |
|--------|----------|-------------|
| `Content-Type` | Yes | `application/json` |
| `Authorization` | Yes* | `Bearer {token}` or `X-API-Key {key}` |
| `X-Request-ID` | No | Unique request identifier (UUID) |
| `X-Device-ID` | No | Device identifier for tracking |
| `Accept-Language` | No | `en` or `bn` (default: `en`) |

### Standard Response Format

**Success Response (200 OK):**
```json
{
  "success": true,
  "data": {
    // Response data
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

**Error Response (4xx/5xx):**
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request data is invalid",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ]
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

---

## HTTP Status Codes

| Code | Status | Description |
|------|--------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created successfully |
| 204 | No Content | Request successful, no body |
| 400 | Bad Request | Invalid request format |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 409 | Conflict | Resource conflict (e.g., duplicate) |
| 422 | Unprocessable Entity | Validation error |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server error |
| 502 | Bad Gateway | Upstream service error |
| 503 | Service Unavailable | Temporary maintenance |

---

## API Endpoints Overview

### Product Catalog API
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products` | List all products |
| GET | `/products/{id}` | Get product details |
| GET | `/products/search` | Search products |
| GET | `/categories` | List categories |
| GET | `/categories/{id}/products` | Products by category |

### Order Management API
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/orders` | List orders |
| POST | `/orders` | Create new order |
| GET | `/orders/{id}` | Get order details |
| PUT | `/orders/{id}` | Update order |
| POST | `/orders/{id}/cancel` | Cancel order |
| GET | `/orders/{id}/tracking` | Track order |

### Customer Account API
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register new customer |
| POST | `/auth/login` | Customer login |
| POST | `/auth/logout` | Customer logout |
| GET | `/account/profile` | Get profile |
| PUT | `/account/profile` | Update profile |
| GET | `/account/orders` | Get order history |
| GET | `/account/addresses` | Get saved addresses |
| POST | `/account/addresses` | Add new address |

### Inventory API
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/inventory/products/{id}` | Get product stock |
| GET | `/inventory/warehouses` | List warehouses |
| POST | `/inventory/reserve` | Reserve stock |
| POST | `/inventory/release` | Release reservation |

### Payment API
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/payments/initiate` | Initiate payment |
| POST | `/payments/verify` | Verify payment |
| POST | `/payments/refund` | Process refund |
| GET | `/payments/{id}/status` | Check payment status |

### Shipping API
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/shipping/calculate` | Calculate shipping |
| GET | `/shipping/zones` | Get delivery zones |
| POST | `/shipping/create-parcel` | Create parcel |
| GET | `/shipping/track/{id}` | Track shipment |

### Webhook API
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/webhooks/register` | Register webhook |
| GET | `/webhooks` | List webhooks |
| DELETE | `/webhooks/{id}` | Delete webhook |
| POST | `/webhooks/{provider}` | Receive webhook |

---

## Pagination

### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `page` | Integer | 1 | Page number |
| `per_page` | Integer | 20 | Items per page (max: 100) |
| `offset` | Integer | 0 | Offset for cursor pagination |

### Response Format

```json
{
  "success": true,
  "data": [
    // Array of items
  ],
  "pagination": {
    "total": 150,
    "per_page": 20,
    "current_page": 1,
    "last_page": 8,
    "from": 1,
    "to": 20,
    "has_more": true
  },
  "links": {
    "first": "/api/v1/products?page=1",
    "last": "/api/v1/products?page=8",
    "prev": null,
    "next": "/api/v1/products?page=2"
  }
}
```

---

## Filtering and Sorting

### Filtering Syntax

```
GET /products?filter[category]=baby-care&filter[price_min]=100&filter[price_max]=1000
```

### Supported Filters

| Filter | Operators | Example |
|--------|-----------|---------|
| `eq` | Equal | `?filter[status]=active` |
| `ne` | Not equal | `?filter[status][ne]=inactive` |
| `gt` | Greater than | `?filter[price][gt]=100` |
| `gte` | Greater than or equal | `?filter[price][gte]=100` |
| `lt` | Less than | `?filter[price][lt]=1000` |
| `lte` | Less than or equal | `?filter[price][lte]=1000` |
| `in` | In array | `?filter[category][in]=baby-care,household` |
| `like` | Contains | `?filter[name][like]=diaper` |

### Sorting

```
GET /products?sort=-created_at,name
```

- Prefix `-` for descending order
- Multiple fields supported (comma-separated)

---

## Rate Limiting

### Limits by Endpoint Type

| Endpoint Type | Limit | Window |
|---------------|-------|--------|
| Public (read) | 1000 | per hour |
| Authenticated (read) | 5000 | per hour |
| Authenticated (write) | 1000 | per hour |
| Payment | 100 | per minute |
| Webhooks | 10000 | per hour |

### Rate Limit Headers

```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1644324000
```

### Rate Limit Exceeded Response

```json
{
  "success": false,
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Rate limit exceeded. Try again in 60 seconds.",
    "retry_after": 60
  }
}
```

---

## Error Handling

### Error Code Categories

| Prefix | Category |
|--------|----------|
| `AUTH_*` | Authentication errors |
| `VAL_*` | Validation errors |
| `RES_*` | Resource errors |
| `PAY_*` | Payment errors |
| `INV_*` | Inventory errors |
| `EXT_*` | External service errors |
| `SYS_*` | System errors |

### Common Error Codes

| Code | HTTP | Description |
|------|------|-------------|
| `AUTH_INVALID_CREDENTIALS` | 401 | Invalid login credentials |
| `AUTH_TOKEN_EXPIRED` | 401 | Access token expired |
| `AUTH_INSUFFICIENT_SCOPE` | 403 | Insufficient permissions |
| `VAL_INVALID_INPUT` | 400 | Invalid input data |
| `VAL_REQUIRED_FIELD` | 422 | Required field missing |
| `RES_NOT_FOUND` | 404 | Resource not found |
| `RES_ALREADY_EXISTS` | 409 | Resource already exists |
| `PAY_INSUFFICIENT_FUNDS` | 422 | Payment declined |
| `INV_OUT_OF_STOCK` | 422 | Product out of stock |
| `EXT_GATEWAY_ERROR` | 502 | Payment gateway error |
| `SYS_INTERNAL_ERROR` | 500 | Internal server error |

---

## Code Examples

### cURL Examples

**Get Products:**
```bash
curl -X GET "https://api.smartdistributionbd.com/v1/products?page=1&per_page=20" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json"
```

**Create Order:**
```bash
curl -X POST "https://api.smartdistributionbd.com/v1/orders" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 123,
    "items": [
      {
        "product_id": 456,
        "quantity": 2,
        "price": 250.00
      }
    ],
    "shipping_address": {
      "name": "John Doe",
      "phone": "+8801712345678",
      "address": "123 Gulshan Avenue",
      "city": "Dhaka",
      "postal_code": "1212"
    },
    "payment_method": "bkash"
  }'
```

### Python Example

```python
import requests

BASE_URL = "https://api.smartdistributionbd.com/v1"
HEADERS = {
    "Authorization": "Bearer YOUR_ACCESS_TOKEN",
    "Content-Type": "application/json"
}

# Get products
response = requests.get(
    f"{BASE_URL}/products",
    headers=HEADERS,
    params={"page": 1, "per_page": 20}
)
products = response.json()

# Create order
order_data = {
    "customer_id": 123,
    "items": [{"product_id": 456, "quantity": 2}],
    "shipping_address": {
        "name": "John Doe",
        "phone": "+8801712345678",
        "address": "123 Gulshan Avenue",
        "city": "Dhaka",
        "postal_code": "1212"
    },
    "payment_method": "bkash"
}

response = requests.post(
    f"{BASE_URL}/orders",
    headers=HEADERS,
    json=order_data
)
order = response.json()
```

### JavaScript/TypeScript Example

```typescript
const BASE_URL = 'https://api.smartdistributionbd.com/v1';

class SmartDistributionAPI {
  private token: string;

  constructor(token: string) {
    this.token = token;
  }

  private async request(endpoint: string, options: RequestInit = {}) {
    const response = await fetch(`${BASE_URL}${endpoint}`, {
      ...options,
      headers: {
        'Authorization': `Bearer ${this.token}`,
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      throw new Error(`API Error: ${response.status}`);
    }

    return response.json();
  }

  async getProducts(params?: { page?: number; per_page?: number }) {
    const query = new URLSearchParams(params as Record<string, string>);
    return this.request(`/products?${query}`);
  }

  async getProduct(id: number) {
    return this.request(`/products/${id}`);
  }

  async createOrder(orderData: CreateOrderRequest) {
    return this.request('/orders', {
      method: 'POST',
      body: JSON.stringify(orderData),
    });
  }

  async getOrderTracking(orderId: string) {
    return this.request(`/orders/${orderId}/tracking`);
  }
}

// Usage
const api = new SmartDistributionAPI('YOUR_ACCESS_TOKEN');

const products = await api.getProducts({ page: 1, per_page: 20 });
console.log(products.data);
```

---

## Document Control

| Version | Date | Author | Changes | Status |
|---------|------|--------|---------|--------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial draft | Draft |
| 1.0 | Feb 8, 2026 | Technical Team | Complete specification | Review |

---

## Related Documents

- API Endpoint Catalog
- OpenAPI/Swagger Specification
- API Authentication Guide
- API Rate Limiting Specification
- API Error Codes and Messages
