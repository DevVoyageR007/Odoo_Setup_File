# API Gateway Design Document

## Smart Distribution E-Commerce Website & Multi-Channel Integration Project

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Status:** Draft for Review  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [API Gateway Architecture](#2-api-gateway-architecture)
3. [API Design Standards](#3-api-design-standards)
4. [Authentication and Security](#4-authentication-and-security)
5. [Rate Limiting](#5-rate-limiting)
6. [API Endpoints](#6-api-endpoints)
7. [Error Handling](#7-error-handling)
8. [Versioning Strategy](#8-versioning-strategy)
9. [Documentation](#9-documentation)
10. [Appendices](#10-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines the API Gateway architecture for the Smart Distribution E-Commerce platform, including RESTful API design standards, authentication mechanisms, rate limiting, and endpoint specifications.

### 1.2 Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                       API GATEWAY ARCHITECTURE                           │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  CLIENTS                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐                │
│  │  Web     │  │  Mobile  │  │  Admin   │  │ External │                │
│  │  Browser │  │   App    │  │  Portal  │  │  Systems │                │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘                │
│       │             │             │             │                        │
│       └─────────────┴─────────────┴─────────────┘                        │
│                         │                                                │
│                         ▼                                                │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                     API GATEWAY (Nginx + Odoo)                     │  │
│  │  ─────────────────────────────────────────────────────────────     │  │
│  │                                                                    │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                │  │
│  │  │   Routing   │  │  Rate Limit │  │   Auth      │                │  │
│  │  │             │  │             │  │   (JWT)     │                │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                │  │
│  │                                                                    │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                │  │
│  │  │   CORS      │  │   Cache     │  │   Logging   │                │  │
│  │  │             │  │             │  │             │                │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘                │  │
│  │                                                                    │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                         │                                                │
│            ┌────────────┼────────────┐                                  │
│            │            │            │                                  │
│            ▼            ▼            ▼                                  │
│  ┌──────────────┐ ┌──────────┐ ┌──────────────┐                        │
│  │   Product    │ │  Order   │ │  Customer    │                        │
│  │   Service    │ │  Service │ │  Service     │                        │
│  └──────────────┘ └──────────┘ └──────────────┘                        │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. API Gateway Architecture

### 2.1 Gateway Components

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Reverse Proxy** | Nginx 1.24 | Route requests, SSL termination |
| **API Controller** | Odoo/Python | Business logic, authentication |
| **Rate Limiter** | Redis + Nginx | Prevent abuse |
| **Cache Layer** | Redis | Response caching |
| **Load Balancer** | Nginx | Distribute traffic |

### 2.2 Request Flow

```
┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐
│ Client │───►│ Nginx  │───►│  Auth  │───►│  Rate  │───►│  Odoo  │
│        │    │ (SSL)  │    │ Check  │    │  Limit │    │  API   │
└────────┘    └────────┘    └────────┘    └────────┘    └────┬───┘
                                                              │
                                                   ┌──────────┼──────────┐
                                                   │          │          │
                                                   ▼          ▼          ▼
                                             ┌────────┐ ┌────────┐ ┌────────┐
                                             │Product │ │ Order  │ │Customer│
                                             │ Module │ │ Module │ │ Module │
                                             └────────┘ └────────┘ └────────┘
```

### 2.3 Response Flow

```
┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐    ┌────────┐
│ Client │◄───│ Nginx  │◄───│  Cache │◄───│ Transform    │◄───│  Odoo  │
│        │    │ (SSL)  │    │ Store  │    │ Response     │    │  API   │
└────────┘    └────────┘    └────────┘    └──────────────┘    └────────┘
```

---

## 3. API Design Standards

### 3.1 RESTful Design Principles

| Principle | Implementation |
|-----------|----------------|
| **Resource-based URLs** | `/products`, `/orders/{id}` |
| **HTTP Verbs** | GET, POST, PUT, DELETE, PATCH |
| **Stateless** | Each request contains all information |
| **Cacheable** | Appropriate Cache-Control headers |
| **Layered System** | Client unaware of intermediaries |

### 3.2 URL Structure

```
https://api.smartdistributionbd.com/v1/{resource}/{id}/{subresource}

Examples:
GET    /v1/products              # List products
GET    /v1/products/{slug}       # Get product detail
POST   /v1/orders                # Create order
GET    /v1/orders/{id}           # Get order
PUT    /v1/orders/{id}/cancel    # Cancel order
GET    /v1/customer/orders       # Get customer orders
```

### 3.3 HTTP Status Codes

| Code | Meaning | Usage |
|------|---------|-------|
| 200 | OK | Successful GET, PUT, PATCH |
| 201 | Created | Successful POST |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Validation error |
| 401 | Unauthorized | Missing/invalid auth |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Resource already exists |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Server Error | Internal error |

### 3.4 Request/Response Format

**Standard Request:**

```http
GET /v1/products?category=1&limit=20 HTTP/1.1
Host: api.smartdistributionbd.com
Authorization: Bearer {token}
Accept: application/json
Accept-Language: en
```

**Standard Success Response:**

```json
{
  "success": true,
  "data": {
    "products": [...],
    "pagination": {
      "total": 150,
      "limit": 20,
      "offset": 0,
      "has_more": true
    }
  },
  "meta": {
    "request_id": "req_123456",
    "timestamp": "2026-02-08T10:30:00Z"
  }
}
```

**Standard Error Response:**

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input parameters",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ]
  },
  "meta": {
    "request_id": "req_123456",
    "timestamp": "2026-02-08T10:30:00Z"
  }
}
```

---

## 4. Authentication and Security

### 4.1 Authentication Methods

| Method | Use Case | Implementation |
|--------|----------|----------------|
| **JWT Bearer** | Customer API access | Access token + Refresh token |
| **API Key** | Server-to-server | X-API-Key header |
| **OAuth 2.0** | Third-party apps | Authorization code flow |
| **Webhook HMAC** | Webhook verification | HMAC-SHA256 signature |

### 4.2 JWT Authentication

**Token Structure:**

```json
// JWT Header
{
  "alg": "HS256",
  "typ": "JWT"
}

// JWT Payload
{
  "sub": "user_id_123",
  "email": "customer@example.com",
  "role": "customer",
  "iat": 1707393600,
  "exp": 1707397200,
  "jti": "unique_token_id"
}
```

**Authentication Flow:**

```
┌─────────┐                     ┌─────────┐                     ┌─────────┐
│ Client  │───(1) Login────────►│  Odoo   │───(2) Validate────►│   DB    │
│         │                     │   API   │                     │         │
│         │◄──(3) JWT Tokens───│         │◄────────────────────│         │
│         │                     │         │                     │         │
│         │───(4) API Call────►│         │───(5) Verify JWT────│  Redis  │
│         │  + Bearer Token     │         │                     │ (Cache) │
│         │◄──(6) Response─────│         │◄────────────────────│         │
└─────────┘                     └─────────┘                     └─────────┘
```

**Implementation:**

```python
class AuthenticationController(http.Controller):
    """Handle authentication API endpoints."""
    
    @http.route('/api/v1/auth/login', type='json', auth='none', methods=['POST'])
    def login(self, **kwargs):
        """
        Authenticate user and return JWT tokens.
        
        Request:
            {
                "login": "phone or email",
                "password": "password"
            }
        
        Response:
            {
                "success": true,
                "data": {
                    "access_token": "...",
                    "refresh_token": "...",
                    "expires_in": 3600,
                    "user": {...}
                }
            }
        """
        data = request.jsonrequest
        
        # Validate credentials
        uid = request.session.authenticate(
            request.session.db,
            data.get('login'),
            data.get('password')
        )
        
        if not uid:
            return {
                'success': False,
                'error': {
                    'code': 'INVALID_CREDENTIALS',
                    'message': 'Invalid login or password'
                }
            }, 401
        
        user = request.env['res.users'].sudo().browse(uid)
        
        # Generate JWT tokens
        access_token = generate_access_token(user)
        refresh_token = generate_refresh_token(user)
        
        return {
            'success': True,
            'data': {
                'access_token': access_token,
                'refresh_token': refresh_token,
                'expires_in': 3600,
                'user': {
                    'id': user.id,
                    'name': user.name,
                    'email': user.email,
                    'phone': user.phone
                }
            }
        }
    
    @http.route('/api/v1/auth/refresh', type='json', auth='none', methods=['POST'])
    def refresh_token(self, **kwargs):
        """Refresh access token using refresh token."""
        data = request.jsonrequest
        refresh_token = data.get('refresh_token')
        
        # Validate refresh token
        payload = verify_refresh_token(refresh_token)
        if not payload:
            return {'success': False, 'error': {'code': 'INVALID_TOKEN'}}, 401
        
        user = request.env['res.users'].sudo().browse(payload['sub'])
        
        # Generate new tokens
        new_access = generate_access_token(user)
        new_refresh = generate_refresh_token(user)
        
        # Revoke old refresh token
        revoke_token(refresh_token)
        
        return {
            'success': True,
            'data': {
                'access_token': new_access,
                'refresh_token': new_refresh,
                'expires_in': 3600
            }
        }

def generate_access_token(user):
    """Generate short-lived access token."""
    payload = {
        'sub': user.id,
        'email': user.email,
        'role': 'customer',
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(hours=1),
        'jti': str(uuid.uuid4()),
        'type': 'access'
    }
    return jwt.encode(payload, JWT_SECRET, algorithm='HS256')

def generate_refresh_token(user):
    """Generate long-lived refresh token."""
    payload = {
        'sub': user.id,
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(days=30),
        'jti': str(uuid.uuid4()),
        'type': 'refresh'
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm='HS256')
    
    # Store in Redis for revocation capability
    redis.setex(f'refresh_token:{payload["jti"]}', 30 * 24 * 3600, user.id)
    
    return token
```

### 4.3 API Key Authentication

For server-to-server communication:

```python
class APIKeyAuth:
    """API Key authentication middleware."""
    
    def authenticate(self, request):
        """Authenticate using API key."""
        api_key = request.headers.get('X-API-Key')
        
        if not api_key:
            return None
        
        # Hash the key for lookup
        key_hash = hashlib.sha256(api_key.encode()).hexdigest()
        
        # Look up in database
        key_record = request.env['api.key'].sudo().search([
            ('key_hash', '=', key_hash),
            ('active', '=', True)
        ], limit=1)
        
        if not key_record or key_record.is_expired():
            return None
        
        # Log usage
        key_record.log_usage(request)
        
        return key_record.user_id
```

### 4.4 Webhook Authentication

```python
class WebhookAuth:
    """Webhook signature verification."""
    
    @staticmethod
    def verify_foodpanda_signature(payload, signature, secret):
        """Verify Foodpanda webhook HMAC signature."""
        expected = hmac.new(
            secret.encode(),
            json.dumps(payload, separators=(',', ':')).encode(),
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected, signature)
    
    @staticmethod
    def verify_sslcommerz_signature(data, signature, secret):
        """Verify SSLCommerz webhook signature."""
        # SSLCommerz uses different signing method
        expected = hashlib.md5(
            f"{secret}{data['tran_id']}{data['amount']}".encode()
        ).hexdigest()
        return expected == signature
```

---

## 5. Rate Limiting

### 5.1 Rate Limit Tiers

| Tier | Requests/Minute | Requests/Hour | Use Case |
|------|-----------------|---------------|----------|
| **Anonymous** | 30 | 500 | Unauthenticated browsing |
| **Authenticated** | 100 | 2,000 | Logged-in customers |
| **Premium** | 300 | 10,000 | High-volume customers |
| **Internal** | 1,000 | 50,000 | Internal services |
| **Webhook** | - | 10,000 | Incoming webhooks |

### 5.2 Rate Limit Implementation

```python
class RateLimiter:
    """Redis-based rate limiter."""
    
    def __init__(self, redis_client):
        self.redis = redis_client
    
    def is_allowed(self, key: str, limit: int, window: int) -> tuple:
        """
        Check if request is within rate limit.
        
        Args:
            key: Rate limit key (e.g., 'rate_limit:user_123')
            limit: Maximum requests allowed
            window: Time window in seconds
            
        Returns:
            (allowed: bool, remaining: int, reset_time: int)
        """
        pipe = self.redis.pipeline()
        now = time.time()
        window_start = now - window
        
        # Remove old entries
        pipe.zremrangebyscore(key, 0, window_start)
        
        # Count current entries
        pipe.zcard(key)
        
        # Add current request
        pipe.zadd(key, {str(now): now})
        
        # Set expiry on the key
        pipe.expire(key, window)
        
        results = pipe.execute()
        current_count = results[1]
        
        allowed = current_count <= limit
        remaining = max(0, limit - current_count)
        reset_time = int(now + window)
        
        return allowed, remaining, reset_time

# Middleware integration
class RateLimitMiddleware:
    """Rate limiting middleware for Odoo controllers."""
    
    def process_request(self, request):
        """Apply rate limiting to request."""
        # Determine tier
        if request.auth_method == 'jwt':
            tier = 'authenticated'
            key = f"rate_limit:user_{request.uid}"
        else:
            tier = 'anonymous'
            key = f"rate_limit:ip_{request.remote_addr}"
        
        limits = RATE_LIMITS[tier]
        
        limiter = RateLimiter(redis)
        allowed, remaining, reset = limiter.is_allowed(
            key, limits['requests'], limits['window']
        )
        
        # Add rate limit headers
        request.response_headers['X-RateLimit-Limit'] = str(limits['requests'])
        request.response_headers['X-RateLimit-Remaining'] = str(remaining)
        request.response_headers['X-RateLimit-Reset'] = str(reset)
        
        if not allowed:
            return Response(
                json.dumps({
                    'success': False,
                    'error': {
                        'code': 'RATE_LIMIT_EXCEEDED',
                        'message': 'Too many requests'
                    }
                }),
                status=429,
                headers={'Retry-After': str(60)}
            )
```

### 5.3 Rate Limit Headers

All API responses include rate limit information:

```http
HTTP/1.1 200 OK
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1707397200
```

---

## 6. API Endpoints

### 6.1 Product Endpoints

```yaml
# GET /v1/products
List Products:
  Summary: Get paginated list of products
  Parameters:
    - name: category
      in: query
      type: integer
      description: Filter by category ID
    - name: search
      in: query
      type: string
      description: Search term
    - name: min_price
      in: query
      type: number
      description: Minimum price
    - name: max_price
      in: query
      type: number
      description: Maximum price
    - name: sort
      in: query
      type: string
      enum: [price_asc, price_desc, newest, popular, name]
      default: newest
    - name: limit
      in: query
      type: integer
      default: 20
      maximum: 100
    - name: offset
      in: query
      type: integer
      default: 0
  Responses:
    200:
      description: List of products
      schema:
        success: true
        data:
          products: [Product]
          pagination: PaginationInfo

# GET /v1/products/{slug}
Get Product Detail:
  Summary: Get detailed product information
  Parameters:
    - name: slug
      in: path
      required: true
      type: string
  Responses:
    200:
      description: Product details
      schema: ProductDetail
    404:
      description: Product not found

# GET /v1/categories
List Categories:
  Summary: Get product categories
  Responses:
    200:
      description: List of categories
```

### 6.2 Order Endpoints

```yaml
# POST /v1/orders
Create Order:
  Summary: Create new order
  Authentication: Required
  Request Body:
    type: object
    properties:
      items:
        type: array
        items:
          product_id: integer
          quantity: integer
      shipping_address:
        type: object
        properties:
          name: string
          phone: string
          address_line1: string
          city: string
          area: string
      payment_method:
        type: string
        enum: [cod, bkash, nagad, card]
  Responses:
    201:
      description: Order created
    400:
      description: Validation error
    409:
      description: Insufficient stock

# GET /v1/orders/{id}
Get Order:
  Summary: Get order details
  Authentication: Required
  Parameters:
    - name: id
      in: path
      required: true
      type: integer
  Responses:
    200:
      description: Order details
    404:
      description: Order not found

# PUT /v1/orders/{id}/cancel
Cancel Order:
  Summary: Cancel an order
  Authentication: Required
  Responses:
    200:
      description: Order cancelled
    400:
      description: Cannot cancel order (already shipped)
```

### 6.3 Customer Endpoints

```yaml
# POST /v1/auth/login
Login:
  Summary: Authenticate user
  Request Body:
    login: string
    password: string
  Responses:
    200:
      description: Authentication successful
      schema: AuthTokens

# POST /v1/auth/register
Register:
  Summary: Register new customer
  Request Body:
    name: string
    phone: string
    email: string (optional)
    password: string
  Responses:
    201:
      description: Registration successful
    409:
      description: Phone already registered

# GET /v1/customer/profile
Get Profile:
  Summary: Get customer profile
  Authentication: Required
  Responses:
    200:
      description: Customer profile

# PUT /v1/customer/profile
Update Profile:
  Summary: Update customer profile
  Authentication: Required
  Request Body:
    name: string
    email: string
  Responses:
    200:
      description: Profile updated
```

### 6.4 Cart Endpoints

```yaml
# GET /v1/cart
Get Cart:
  Summary: Get current cart
  Authentication: Optional (guest cart supported)
  Responses:
    200:
      description: Cart contents

# POST /v1/cart/items
Add to Cart:
  Summary: Add item to cart
  Request Body:
    product_id: integer
    quantity: integer
  Responses:
    200:
      description: Item added
    400:
      description: Invalid quantity
    409:
      description: Insufficient stock

# PUT /v1/cart/items/{product_id}
Update Cart Item:
  Summary: Update item quantity
  Request Body:
    quantity: integer
  Responses:
    200:
      description: Cart updated

# DELETE /v1/cart/items/{product_id}
Remove from Cart:
  Summary: Remove item from cart
  Responses:
    204:
      description: Item removed
```

---

## 7. Error Handling

### 7.1 Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| INVALID_REQUEST | 400 | Malformed request |
| VALIDATION_ERROR | 400 | Input validation failed |
| INVALID_CREDENTIALS | 401 | Login failed |
| TOKEN_EXPIRED | 401 | JWT token expired |
| INSUFFICIENT_PERMISSIONS | 403 | Not authorized |
| RESOURCE_NOT_FOUND | 404 | Resource doesn't exist |
| RESOURCE_CONFLICT | 409 | Resource already exists |
| INSUFFICIENT_STOCK | 409 | Not enough inventory |
| RATE_LIMIT_EXCEEDED | 429 | Too many requests |
| INTERNAL_ERROR | 500 | Server error |
| SERVICE_UNAVAILABLE | 503 | External service down |

### 7.2 Error Response Format

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request validation failed",
    "details": [
      {
        "field": "quantity",
        "message": "Quantity must be at least 1",
        "code": "MIN_VALUE"
      }
    ],
    "documentation_url": "https://docs.smartdistributionbd.com/errors/VALIDATION_ERROR"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T10:30:00Z"
  }
}
```

---

## 8. Versioning Strategy

### 8.1 URL Versioning

API versions are included in the URL path:

```
/v1/products          # Current stable version
/v2/products          # Future version (when breaking changes needed)
```

### 8.2 Version Lifecycle

| Phase | Duration | Support Level |
|-------|----------|---------------|
| Beta | 1 month | Limited, may change |
| Current | 12 months | Full support |
| Deprecated | 6 months | Bug fixes only |
| Sunset | - | Removed |

### 8.3 Deprecation Headers

```http
Deprecation: true
Sunset: Sat, 01 Jun 2026 00:00:00 GMT
Link: </v2/products>; rel="successor-version"
```

---

## 9. Documentation

### 9.1 API Documentation

API documentation generated using OpenAPI (Swagger) specification:

```yaml
openapi: 3.0.0
info:
  title: Smart Distribution E-Commerce API
  version: 1.0.0
  description: |
    RESTful API for Smart Distribution E-Commerce platform.
    
    ## Authentication
    API uses JWT Bearer tokens. Include token in header:
    `Authorization: Bearer {token}`
    
    ## Rate Limiting
    API endpoints are rate-limited. Check response headers
    for current limit status.
    
servers:
  - url: https://api.smartdistributionbd.com/v1
    description: Production
  - url: https://api-staging.smartdistributionbd.com/v1
    description: Staging

paths:
  /products:
    get:
      summary: List products
      parameters:
        - $ref: '#/components/parameters/CategoryParam'
        - $ref: '#/components/parameters/SearchParam'
      responses:
        '200':
          description: Success
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProductListResponse'
```

### 9.2 Documentation Tools

| Tool | Purpose | URL |
|------|---------|-----|
| Swagger UI | Interactive API docs | /docs |
| ReDoc | Reference documentation | /redoc |
| Postman Collection | Testing | Available for download |

---

## 10. Appendices

### 10.1 API Endpoint Summary

| Method | Endpoint | Auth | Rate Limit |
|--------|----------|------|------------|
| GET | /v1/products | No | 30/min |
| GET | /v1/products/{slug} | No | 30/min |
| POST | /v1/orders | Yes | 10/min |
| GET | /v1/orders/{id} | Yes | 60/min |
| POST | /v1/auth/login | No | 5/min |
| POST | /v1/auth/register | No | 3/min |
| GET | /v1/customer/profile | Yes | 60/min |

### 10.2 Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

**End of Document**
