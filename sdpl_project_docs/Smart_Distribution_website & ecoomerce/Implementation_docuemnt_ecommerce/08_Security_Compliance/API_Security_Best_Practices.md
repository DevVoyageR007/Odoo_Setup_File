# API Security Best Practices

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-API-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [API Security Architecture](#api-security-architecture)
3. [Authentication & Authorization](#authentication--authorization)
4. [Input Validation](#input-validation)
5. [Rate Limiting](#rate-limiting)
6. [Output Encoding](#output-encoding)
7. [Error Handling](#error-handling)
8. [Logging & Monitoring](#logging--monitoring)
9. [CORS Configuration](#cors-configuration)
10. [API Versioning](#api-versioning)
11. [Security Headers](#security-headers)
12. [Implementation Examples](#implementation-examples)

---

## 1. Executive Summary

### 1.1 Purpose

This document establishes comprehensive security best practices for all APIs in the Smart Distribution E-Commerce Platform, ensuring protection against common web API vulnerabilities while maintaining performance and usability.

### 1.2 Scope

| API Category | Endpoints | Security Level |
|--------------|-----------|----------------|
| Public APIs | Product catalog, categories | Standard |
| Customer APIs | Orders, profile, cart | High |
| Admin APIs | Management functions | Critical |
| Webhook APIs | Platform integrations | High |
| Internal APIs | Service-to-service | Critical |

---

## 2. API Security Architecture

### 2.1 Defense in Depth

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        API SECURITY LAYERS                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Layer 1: Transport Security                                                 │
│  ├─ TLS 1.3 mandatory                                                        │
│  ├─ Certificate pinning (mobile)                                             │
│  └─ HSTS headers                                                             │
│                                                                              │
│  Layer 2: Edge Protection                                                    │
│  ├─ DDoS mitigation                                                          │
│  ├─ WAF rules                                                                │
│  └─ IP whitelist/blacklist                                                   │
│                                                                              │
│  Layer 3: API Gateway                                                        │
│  ├─ Rate limiting                                                            │
│  ├─ Authentication                                                           │
│  └─ Request validation                                                       │
│                                                                              │
│  Layer 4: Application Security                                               │
│  ├─ Input validation                                                         │
│  ├─ Output encoding                                                          │
│  └─ Authorization checks                                                     │
│                                                                              │
│  Layer 5: Data Security                                                      │
│  ├─ Parameterized queries                                                    │
│  ├─ Encryption at rest                                                       │
│  └─ Audit logging                                                            │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 API Security Checklist

| Category | Control | Priority |
|----------|---------|----------|
| Transport | HTTPS only (TLS 1.3) | Critical |
| Authentication | OAuth 2.0 + JWT | Critical |
| Authorization | RBAC with scope validation | Critical |
| Input | Strict validation & sanitization | Critical |
| Output | Proper encoding | High |
| Rate Limiting | Per-user & per-IP limits | High |
| Error Handling | Generic error messages | High |
| Logging | Security event logging | Critical |
| Versioning | API version in URL | Medium |
| CORS | Restrictive configuration | High |

---

## 3. Authentication & Authorization

### 3.1 JWT Token Validation

```python
# middleware/jwt_auth.py
from functools import wraps
import jwt
from flask import request, jsonify

class JWTAuthMiddleware:
    """JWT Authentication Middleware for Odoo API"""
    
    def __init__(self, secret_key, algorithm='RS256'):
        self.secret_key = secret_key
        self.algorithm = algorithm
    
    def validate_token(self, token):
        """Validate JWT token"""
        try:
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[self.algorithm],
                audience='smart-distribution-api',
                issuer='smart-distribution-auth'
            )
            return payload
        except jwt.ExpiredSignatureError:
            return {'error': 'Token has expired', 'code': 'TOKEN_EXPIRED'}
        except jwt.InvalidTokenError as e:
            return {'error': 'Invalid token', 'code': 'TOKEN_INVALID'}
    
    def require_auth(self, f):
        """Decorator to require authentication"""
        @wraps(f)
        def decorated(*args, **kwargs):
            auth_header = request.headers.get('Authorization')
            
            if not auth_header:
                return jsonify({'error': 'Missing authorization header'}), 401
            
            parts = auth_header.split()
            if len(parts) != 2 or parts[0].lower() != 'bearer':
                return jsonify({'error': 'Invalid authorization header format'}), 401
            
            token = parts[1]
            payload = self.validate_token(token)
            
            if 'error' in payload:
                return jsonify(payload), 401
            
            # Attach user info to request context
            request.current_user = payload
            return f(*args, **kwargs)
        
        return decorated
    
    def require_scope(self, required_scope):
        """Decorator to require specific scope"""
        def decorator(f):
            @wraps(f)
            def decorated(*args, **kwargs):
                if not hasattr(request, 'current_user'):
                    return jsonify({'error': 'Authentication required'}), 401
                
                scopes = request.current_user.get('scope', '').split()
                if required_scope not in scopes:
                    return jsonify({'error': 'Insufficient scope'}), 403
                
                return f(*args, **kwargs)
            return decorated
        return decorator
```

### 3.2 API Key Authentication

```python
class APIKeyAuth:
    """API Key authentication for service-to-service calls"""
    
    def __init__(self, redis_client):
        self.redis = redis_client
        self.rate_limits = {
            'default': 1000,  # requests per hour
            'premium': 10000,
        }
    
    def authenticate_api_key(self, api_key):
        """Validate API key and return client info"""
        # Hash the API key for lookup
        key_hash = hashlib.sha256(api_key.encode()).hexdigest()
        
        # Check Redis cache first
        client_info = self.redis.get(f'api_key:{key_hash}')
        if client_info:
            return json.loads(client_info)
        
        # Query database
        client = self.env['sd.api.client'].sudo().search([
            ('key_hash', '=', key_hash),
            ('is_active', '=', True)
        ], limit=1)
        
        if not client:
            return None
        
        # Check expiry
        if client.expires_at and client.expires_at < datetime.now():
            return None
        
        info = {
            'client_id': client.id,
            'name': client.name,
            'scopes': client.scopes,
            'rate_limit': self.rate_limits.get(client.tier, self.rate_limits['default'])
        }
        
        # Cache for 5 minutes
        self.redis.setex(f'api_key:{key_hash}', 300, json.dumps(info))
        
        return info
    
    def check_rate_limit(self, client_id):
        """Check and update rate limit for client"""
        key = f'rate_limit:{client_id}:{datetime.now().hour}'
        current = self.redis.incr(key)
        
        if current == 1:
            self.redis.expire(key, 3600)  # 1 hour expiry
        
        return current
```

---

## 4. Input Validation

### 4.1 Request Validation Schema

```python
from pydantic import BaseModel, validator, Field
from typing import Optional, List
import re

class CreateOrderRequest(BaseModel):
    """Validated order creation request"""
    
    customer_id: int = Field(..., gt=0, description='Customer ID')
    items: List[OrderItem] = Field(..., min_items=1, max_items=50)
    shipping_address: Address
    billing_address: Optional[Address] = None
    payment_method: str = Field(..., regex='^(bkash|nagad|card|cod)$')
    coupon_code: Optional[str] = Field(None, max_length=20)
    notes: Optional[str] = Field(None, max_length=500)
    
    @validator('coupon_code')
    def validate_coupon(cls, v):
        if v and not re.match(r'^[A-Z0-9]+$', v):
            raise ValueError('Invalid coupon code format')
        return v.upper() if v else v
    
    @validator('items')
    def validate_items(cls, v):
        total_quantity = sum(item.quantity for item in v)
        if total_quantity > 100:
            raise ValueError('Maximum 100 items per order')
        return v

class OrderItem(BaseModel):
    """Order item validation"""
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., ge=1, le=100)
    variant_id: Optional[int] = None

class Address(BaseModel):
    """Address validation"""
    name: str = Field(..., min_length=2, max_length=100)
    phone: str = Field(..., regex=r'^\+8801[3-9]\d{8}$')
    address_line1: str = Field(..., min_length=5, max_length=200)
    address_line2: Optional[str] = Field(None, max_length=200)
    city: str = Field(..., regex='^(Dhaka|Chittagong|Sylhet|Khulna|Rajshahi|Barisal|Rangpur|Mymensingh)$')
    postal_code: str = Field(..., regex=r'^\d{4}$')


# Usage in API endpoint
@app.route('/api/v1/orders', methods=['POST'])
@jwt_auth.require_auth
def create_order():
    try:
        # Validate request body
        data = CreateOrderRequest(**request.json)
        
        # Process validated order
        order = process_order(data)
        return jsonify({'success': True, 'order_id': order.id})
        
    except ValidationError as e:
        return jsonify({
            'error': 'Validation failed',
            'details': e.errors()
        }), 400
```

### 4.2 SQL Injection Prevention

```python
class SafeQueryBuilder:
    """Safe SQL query builder with parameterized queries"""
    
    @staticmethod
    def build_product_search(filters: dict) -> tuple:
        """Build safe product search query"""
        query_parts = ["SELECT * FROM product_template WHERE website_published = TRUE"]
        params = []
        
        if 'category_id' in filters:
            query_parts.append("AND public_categ_ids @> ARRAY[%s]")
            params.append(filters['category_id'])
        
        if 'min_price' in filters:
            query_parts.append("AND list_price >= %s")
            params.append(filters['min_price'])
        
        if 'max_price' in filters:
            query_parts.append("AND list_price <= %s")
            params.append(filters['max_price'])
        
        if 'search' in filters:
            # Use full-text search instead of LIKE for better performance
            query_parts.append("AND to_tsvector('english', name || ' ' || COALESCE(description, '')) @@ plainto_tsquery(%s)")
            params.append(filters['search'])
        
        query_parts.append("ORDER BY create_date DESC LIMIT %s OFFSET %s")
        params.extend([filters.get('limit', 20), filters.get('offset', 0)])
        
        return ' '.join(query_parts), tuple(params)

# Usage
query, params = SafeQueryBuilder.build_product_search({
    'category_id': 5,
    'min_price': 100,
    'max_price': 1000,
    'search': 'baby wipes',
    'limit': 20
})

# Execute with parameterized query
cursor.execute(query, params)
results = cursor.fetchall()
```

---

## 5. Rate Limiting

### 5.1 Multi-Tier Rate Limiting

```python
import redis
from functools import wraps
import time

class RateLimiter:
    """Advanced rate limiting with multiple strategies"""
    
    def __init__(self, redis_client):
        self.redis = redis_client
        self.limits = {
            'anonymous': {'requests': 100, 'window': 3600},  # 100/hour
            'authenticated': {'requests': 1000, 'window': 3600},  # 1000/hour
            'premium': {'requests': 10000, 'window': 3600},  # 10000/hour
            'burst': {'requests': 10, 'window': 1},  # 10/second burst
        }
    
    def is_allowed(self, key: str, limit_type: str = 'authenticated') -> tuple:
        """Check if request is allowed under rate limit"""
        limit = self.limits.get(limit_type, self.limits['authenticated'])
        window = limit['window']
        max_requests = limit['requests']
        
        current_time = time.time()
        window_start = int(current_time / window) * window
        redis_key = f'ratelimit:{key}:{window_start}'
        
        pipe = self.redis.pipeline()
        pipe.incr(redis_key)
        pipe.expireat(redis_key, int(window_start + window + 1))
        results = pipe.execute()
        
        current_count = results[0]
        
        if current_count > max_requests:
            reset_time = window_start + window
            return False, {
                'limit': max_requests,
                'remaining': 0,
                'reset': reset_time,
                'retry_after': int(reset_time - current_time)
            }
        
        return True, {
            'limit': max_requests,
            'remaining': max(0, max_requests - current_count),
            'reset': window_start + window
        }
    
    def sliding_window(self, key: str, limit: int, window: int) -> bool:
        """Sliding window rate limiting for stricter control"""
        now = time.time()
        window_start = now - window
        
        redis_key = f'ratelimit:sliding:{key}'
        
        # Remove old entries
        self.redis.zremrangebyscore(redis_key, 0, window_start)
        
        # Count current requests
        current = self.redis.zcard(redis_key)
        
        if current >= limit:
            return False
        
        # Add current request
        self.redis.zadd(redis_key, {str(now): now})
        self.redis.expire(redis_key, window)
        
        return True

def rate_limit(limit_type='authenticated', key_func=None):
    """Rate limiting decorator"""
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            # Generate rate limit key
            if key_func:
                key = key_func()
            elif hasattr(request, 'current_user'):
                key = f'user:{request.current_user["sub"]}'
            else:
                key = f'ip:{request.remote_addr}'
                limit_type = 'anonymous'
            
            limiter = RateLimiter(current_app.redis)
            allowed, headers = limiter.is_allowed(key, limit_type)
            
            # Add rate limit headers
            response_headers = {
                'X-RateLimit-Limit': str(headers['limit']),
                'X-RateLimit-Remaining': str(headers['remaining']),
                'X-RateLimit-Reset': str(headers['reset'])
            }
            
            if not allowed:
                response = jsonify({'error': 'Rate limit exceeded'})
                response.status_code = 429
                response.headers['Retry-After'] = str(headers['retry_after'])
                return response
            
            response = f(*args, **kwargs)
            
            # Add headers to response
            if isinstance(response, tuple):
                response[0].headers.update(response_headers)
            else:
                response.headers.update(response_headers)
            
            return response
        return decorated
    return decorator

# Usage
@app.route('/api/v1/products', methods=['GET'])
@rate_limit(limit_type='anonymous')
def get_products():
    return jsonify(products=get_product_list())

@app.route('/api/v1/orders', methods=['POST'])
@jwt_auth.require_auth
@rate_limit(limit_type='authenticated')
def create_order():
    return jsonify(order=create_new_order())
```

---

## 6. Output Encoding

### 6.1 Response Sanitization

```python
import html
import json
from datetime import datetime

class ResponseSanitizer:
    """Sanitize API responses to prevent XSS"""
    
    @staticmethod
    def sanitize_string(value: str) -> str:
        """Sanitize string value"""
        if not isinstance(value, str):
            return value
        return html.escape(value, quote=True)
    
    @staticmethod
    def sanitize_dict(data: dict, sensitive_fields: list = None) -> dict:
        """Recursively sanitize dictionary"""
        sensitive_fields = sensitive_fields or [
            'password', 'token', 'secret', 'api_key', 'credit_card'
        ]
        
        result = {}
        for key, value in data.items():
            # Skip sensitive fields
            if key in sensitive_fields:
                continue
            
            if isinstance(value, str):
                result[key] = ResponseSanitizer.sanitize_string(value)
            elif isinstance(value, dict):
                result[key] = ResponseSanitizer.sanitize_dict(value, sensitive_fields)
            elif isinstance(value, list):
                result[key] = ResponseSanitizer.sanitize_list(value, sensitive_fields)
            elif isinstance(value, datetime):
                result[key] = value.isoformat()
            else:
                result[key] = value
        
        return result
    
    @staticmethod
    def sanitize_list(data: list, sensitive_fields: list = None) -> list:
        """Recursively sanitize list"""
        return [
            ResponseSanitizer.sanitize_dict(item, sensitive_fields) 
            if isinstance(item, dict) 
            else ResponseSanitizer.sanitize_string(item) if isinstance(item, str)
            else item
            for item in data
        ]

# Usage in API response
@app.route('/api/v1/products/<int:product_id>')
def get_product(product_id):
    product = fetch_product(product_id)
    sanitized = ResponseSanitizer.sanitize_dict(product.to_dict())
    return jsonify(sanitized)
```

---

## 7. Error Handling

### 7.1 Secure Error Responses

```python
class APIError(Exception):
    """Custom API error with safe error messages"""
    
    # Error codes with safe messages
    ERROR_MAP = {
        'AUTH_REQUIRED': ('Authentication required', 401),
        'INVALID_TOKEN': ('Invalid or expired token', 401),
        'INSUFFICIENT_SCOPE': ('Insufficient permissions', 403),
        'RESOURCE_NOT_FOUND': ('Resource not found', 404),
        'VALIDATION_ERROR': ('Validation failed', 400),
        'RATE_LIMIT_EXCEEDED': ('Rate limit exceeded', 429),
        'INTERNAL_ERROR': ('Internal server error', 500),
    }
    
    def __init__(self, code, details=None):
        self.code = code
        self.message, self.status_code = self.ERROR_MAP.get(code, ('Unknown error', 500))
        self.details = details
    
    def to_dict(self):
        error_response = {
            'error': {
                'code': self.code,
                'message': self.message,
            }
        }
        if self.details:
            error_response['error']['details'] = self.details
        return error_response

@app.errorhandler(APIError)
def handle_api_error(error):
    """Handle API errors securely"""
    response = jsonify(error.to_dict())
    response.status_code = error.status_code
    return response

@app.errorhandler(Exception)
def handle_generic_error(error):
    """Handle unexpected errors without leaking information"""
    # Log the full error for debugging
    logger.error(f'Unexpected error: {str(error)}', exc_info=True)
    
    # Return generic error to client
    return jsonify({
        'error': {
            'code': 'INTERNAL_ERROR',
            'message': 'An unexpected error occurred'
        }
    }), 500
```

---

## 8. Logging & Monitoring

### 8.1 API Security Logging

```python
import logging
import json
from datetime import datetime

class APISecurityLogger:
    """Comprehensive API security logging"""
    
    def __init__(self):
        self.logger = logging.getLogger('api.security')
    
    def log_request(self, request, response, duration_ms):
        """Log API request and response"""
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'method': request.method,
            'path': request.path,
            'status_code': response.status_code,
            'duration_ms': duration_ms,
            'ip_address': request.remote_addr,
            'user_agent': request.headers.get('User-Agent'),
            'user_id': getattr(request, 'current_user', {}).get('sub'),
            'content_length': request.content_length,
        }
        
        # Log security-relevant information
        if response.status_code >= 400:
            log_entry['query_params'] = dict(request.args)
        
        self.logger.info(json.dumps(log_entry))
    
    def log_security_event(self, event_type, details):
        """Log security-specific events"""
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'event_type': event_type,
            'severity': self._get_severity(event_type),
            'ip_address': request.remote_addr,
            'user_id': getattr(request, 'current_user', {}).get('sub'),
            'details': details
        }
        
        if log_entry['severity'] == 'HIGH':
            self.logger.error(json.dumps(log_entry))
        else:
            self.logger.warning(json.dumps(log_entry))
    
    def _get_severity(self, event_type):
        severity_map = {
            'authentication_failure': 'MEDIUM',
            'authorization_failure': 'HIGH',
            'rate_limit_exceeded': 'LOW',
            'input_validation_failure': 'MEDIUM',
            'suspicious_activity': 'HIGH',
        }
        return severity_map.get(event_type, 'MEDIUM')
```

---

## 9. CORS Configuration

### 9.1 Secure CORS Setup

```python
from flask_cors import CORS

# Secure CORS configuration
cors_config = {
    'origins': [
        'https://shop.smartdistributionbd.com',
        'https://admin.smartdistributionbd.com',
        'https://app.smartdistributionbd.com',
    ],
    'methods': ['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
    'allow_headers': [
        'Content-Type',
        'Authorization',
        'X-Request-ID',
        'X-API-Key',
    ],
    'expose_headers': [
        'X-RateLimit-Limit',
        'X-RateLimit-Remaining',
        'X-RateLimit-Reset',
    ],
    'supports_credentials': True,
    'max_age': 3600,
}

CORS(app, **cors_config)

# Custom CORS validation for additional security
@app.before_request
def validate_cors():
    if request.method == 'OPTIONS':
        return
    
    origin = request.headers.get('Origin')
    if origin and origin not in cors_config['origins']:
        # Log potential CORS violation
        logger.warning(f'CORS violation from origin: {origin}')
        return jsonify({'error': 'CORS policy violation'}), 403
```

---

## 10. API Versioning

### 10.1 Version Management

```python
class APIVersionManager:
    """API version management"""
    
    CURRENT_VERSION = 'v1'
    SUPPORTED_VERSIONS = ['v1']
    DEPRECATED_VERSIONS = []
    
    @classmethod
    def get_version(cls, request) -> str:
        """Extract API version from request"""
        # Check URL path
        path_version = request.path.split('/')[2] if len(request.path.split('/')) > 2 else None
        if path_version and path_version.startswith('v'):
            return path_version
        
        # Check Accept header
        accept = request.headers.get('Accept', '')
        if 'version=' in accept:
            return accept.split('version=')[1].split(';')[0]
        
        # Check custom header
        header_version = request.headers.get('X-API-Version')
        if header_version:
            return header_version
        
        return cls.CURRENT_VERSION
    
    @classmethod
    def is_supported(cls, version: str) -> bool:
        """Check if version is supported"""
        return version in cls.SUPPORTED_VERSIONS
    
    @classmethod
    def is_deprecated(cls, version: str) -> bool:
        """Check if version is deprecated"""
        return version in cls.DEPRECATED_VERSIONS

# Version middleware
@app.before_request
def check_api_version():
    version = APIVersionManager.get_version(request)
    
    if APIVersionManager.is_deprecated(version):
        response = jsonify({'error': f'API version {version} is deprecated'})
        response.headers['Deprecation'] = 'true'
        response.status_code = 299
        return response
    
    if not APIVersionManager.is_supported(version):
        return jsonify({'error': f'API version {version} is not supported'}), 400
    
    g.api_version = version
```

---

## 11. Security Headers

### 11.1 HTTP Security Headers

```python
@app.after_request
def add_security_headers(response):
    """Add security headers to all API responses"""
    
    # Prevent MIME type sniffing
    response.headers['X-Content-Type-Options'] = 'nosniff'
    
    # Prevent clickjacking
    response.headers['X-Frame-Options'] = 'DENY'
    
    # XSS protection
    response.headers['X-XSS-Protection'] = '1; mode=block'
    
    # Content Security Policy for API
    response.headers['Content-Security-Policy'] = "default-src 'none'; frame-ancestors 'none'"
    
    # Referrer policy
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    
    # Strict Transport Security
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains; preload'
    
    # Permissions policy
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    
    return response
```

---

## 12. Implementation Examples

### 12.1 Complete Secure API Endpoint

```python
@app.route('/api/v1/orders', methods=['POST'])
@jwt_auth.require_auth
@jwt_auth.require_scope('orders:write')
@rate_limit(limit_type='authenticated')
@validate_request(CreateOrderRequest)
def create_order():
    """
    Create new order - Fully secured endpoint example
    
    Security controls:
    - JWT authentication required
    - Scope validation
    - Rate limiting
    - Input validation
    - Output sanitization
    - Audit logging
    """
    try:
        # Get validated data
        order_data = request.validated_data
        
        # Authorization check - user can only create orders for themselves
        if order_data.customer_id != int(request.current_user['sub']):
            if 'orders:write:any' not in request.current_user.get('scope', '').split():
                raise APIError('INSUFFICIENT_SCOPE')
        
        # Business logic
        order = order_service.create_order(order_data)
        
        # Sanitize response
        response_data = ResponseSanitizer.sanitize_dict(order.to_dict())
        
        # Log success
        security_logger.log_security_event(
            'order_created',
            {'order_id': order.id, 'amount': order.total_amount}
        )
        
        return jsonify(response_data), 201
        
    except ValidationError as e:
        security_logger.log_security_event(
            'input_validation_failure',
            {'errors': e.errors()}
        )
        raise APIError('VALIDATION_ERROR', details=e.errors())
    
    except Exception as e:
        logger.error(f'Order creation failed: {str(e)}', exc_info=True)
        raise APIError('INTERNAL_ERROR')
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
