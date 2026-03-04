# Phase 3: Odoo RESTful API Development

**Duration:** Week 3 (5 days, 40 hours)
**Target Completion:** End of Week 3
**Document Version:** 2.0
**Last Updated:** February 9, 2026

---

## Phase Overview

### Objective

Develop a comprehensive RESTful API layer on top of Odoo 19 CE to expose e-commerce functionality to the Next.js frontend, implementing OAuth 2.0 + API Key authentication, Redis-based caching and rate limiting, CSRF protection, standard error response formatting, Phone OTP authentication via SSL Wireless SMS, API versioning (/api/v1 with backward compatibility), Bangla language support (Accept-Language header), and full OpenAPI/Swagger documentation for all endpoints including products, categories, cart, checkout, orders, customer accounts, and search.

### Key Deliverables

- [ ] RESTful API architecture with /api/v1 versioning and backward compatibility strategy
- [ ] Product catalog API endpoints (list, detail, search, filtering, Bangla product names)
- [ ] Redis DB1 caching layer with 1h TTL and cache invalidation
- [ ] Category and brand API endpoints with hierarchical tree
- [ ] Shopping cart API (guest sessions via Redis DB5, user-based carts)
- [ ] Checkout and order creation APIs with delivery zone calculation
- [ ] Customer account APIs with Phone OTP authentication (SSL Wireless SMS)
- [ ] Order tracking and delivery status APIs (Pathao/Redx integration)
- [ ] Search and autocomplete APIs with PostgreSQL pg_trgm fuzzy search
- [ ] API rate limiting via Redis DB3 (configurable per endpoint)
- [ ] CSRF token middleware for Next.js frontend
- [ ] Standard API error response format across all endpoints
- [ ] Comprehensive API documentation (OpenAPI/Swagger + Postman collection)

### Success Criteria

- All API endpoints return standard JSON response format with success/error structure
- Redis DB1 caching achieves 90%+ cache hit rate with <200ms response time
- API rate limiting enforced per endpoint via Redis DB3
- CSRF tokens validated on all state-changing requests from Next.js
- Phone OTP authentication functional via SSL Wireless SMS gateway
- Bangla language responses returned when Accept-Language: bn header is sent
- API versioning supports /api/v1 with documented backward compatibility
- JWT + OAuth 2.0 authentication working for protected endpoints
- OpenAPI/Swagger documentation accessible and complete at /api/docs
- All error responses follow standard format with error codes
- CORS configured for frontend access (localhost:3000 dev, production domain)

### Standard API Error Response Format

All endpoints across the entire API return this consistent structure:

```json
// Success Response
{
  "success": true,
  "status": 200,
  "timestamp": "2026-02-09T10:30:00.000Z",
  "message": "Products retrieved successfully",
  "data": { ... },
  "pagination": {
    "total": 150,
    "limit": 20,
    "offset": 0,
    "has_next": true,
    "has_prev": false,
    "pages": 8,
    "current_page": 1
  }
}

// Error Response
{
  "success": false,
  "status": 422,
  "timestamp": "2026-02-09T10:30:00.000Z",
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request parameters",
    "details": [
      {"field": "email", "message": "Valid email address is required"},
      {"field": "phone", "message": "Phone number must start with +880"}
    ]
  },
  "request_id": "req_abc123def456"
}
```

**Standard Error Codes:**

| HTTP Status | Error Code | Description |
|-------------|-----------|-------------|
| 400 | BAD_REQUEST | Malformed request syntax |
| 401 | UNAUTHORIZED | Missing or invalid authentication |
| 403 | FORBIDDEN | Insufficient permissions |
| 404 | NOT_FOUND | Resource does not exist |
| 409 | CONFLICT | Duplicate resource or state conflict |
| 422 | VALIDATION_ERROR | Request validation failed |
| 429 | RATE_LIMITED | Too many requests |
| 500 | INTERNAL_ERROR | Unexpected server error |
| 503 | SERVICE_UNAVAILABLE | Dependency unavailable (Redis, SMS gateway) |

### API Versioning Strategy

```
Base URL: https://api.smartdistribution.com.bd/api/v1/
Development: http://localhost:8069/api/v1/

Versioning Rules:
- All endpoints prefixed with /api/v1/
- Breaking changes require new version /api/v2/
- Non-breaking additions (new fields, new endpoints) allowed in current version
- Deprecated fields marked in response with _deprecated suffix
- Sunset header sent for deprecated endpoints: Sunset: Sat, 01 Jan 2027 00:00:00 GMT
- Minimum 6-month deprecation notice before removal
- API version negotiation via URL path (primary) or Accept header (secondary)
  Accept: application/vnd.smartdistribution.v1+json
```

### Redis Database Allocation

| DB Number | Purpose | TTL | Notes |
|-----------|---------|-----|-------|
| DB0 | Odoo sessions | 24h | Default Odoo session store |
| DB1 | API response cache | 1h (products), 24h (categories) | Product/category/search caching |
| DB2 | General application cache | Varies | Odoo ir.config_parameter cache |
| DB3 | Rate limiting counters | 60s sliding window | Per-endpoint rate limit tracking |
| DB4 | OTP codes | 5min | Phone OTP verification codes |
| DB5 | Guest cart sessions | 7 days | Anonymous shopping cart tokens |

---

## Prerequisites

### Before Starting This Phase

- [ ] Phase 1 completed (Development environment ready)
- [ ] Phase 2 completed (Database schema and modules created)
- [ ] Odoo 19 CE custom modules installed and activated
- [ ] Redis server running with databases 0-5 available
- [ ] PostgreSQL with pg_trgm extension enabled
- [ ] SSL Wireless SMS API credentials obtained (for OTP)
- [ ] Postman or similar API testing tool ready
- [ ] Next.js frontend scaffold ready (for CSRF integration testing)

### Required Knowledge

- RESTful API design principles and HTTP methods (GET, POST, PUT, DELETE)
- JSON data format and API response standards
- Odoo 19 CE controllers, routing, and ORM
- Redis caching strategies, TTL management, and rate limiting patterns
- JWT / OAuth 2.0 authentication
- PostgreSQL full-text search and pg_trgm trigram matching
- CORS and CSRF security concepts

---

## Milestones

### Milestone 3.1: API Architecture & Standards Setup

**Objective:** Establish RESTful API architecture with /api/v1 versioning, OAuth 2.0 + API Key authentication, standard error response format, Redis DB3-based rate limiting (configurable per endpoint), CORS configuration, and CSRF token middleware for Next.js integration.

**Time Estimate:** 6 hours

**Tasks:**

1. Create API controller directory structure
   ```bash
   cd ~/projects/smart_distribution/custom_modules/sd_ecommerce_website
   mkdir -p controllers/api/v1

   touch controllers/api/__init__.py
   touch controllers/api/v1/__init__.py
   touch controllers/api/v1/base.py
   touch controllers/api/v1/auth.py
   touch controllers/api/v1/rate_limiter.py
   touch controllers/api/v1/csrf_middleware.py
   touch controllers/api/v1/i18n.py
   ```

2. Create base API controller with standard response format and Bangla language support
   ```python
   # controllers/api/v1/base.py
   # -*- coding: utf-8 -*-
   import json
   import uuid
   import logging
   import functools
   from datetime import datetime
   from odoo import http
   from odoo.http import request, Response

   _logger = logging.getLogger(__name__)

   # Bangla translations for common API messages
   TRANSLATIONS = {
       'bn': {
           'products_retrieved': 'পণ্য সফলভাবে প্রাপ্ত হয়েছে',
           'product_not_found': 'পণ্য পাওয়া যায়নি',
           'categories_retrieved': 'ক্যাটাগরি সফলভাবে প্রাপ্ত হয়েছে',
           'cart_retrieved': 'কার্ট প্রাপ্ত হয়েছে',
           'cart_updated': 'কার্ট আপডেট হয়েছে',
           'order_placed': 'অর্ডার সফলভাবে সম্পন্ন হয়েছে',
           'auth_success': 'সফলভাবে লগইন হয়েছে',
           'auth_failed': 'লগইন ব্যর্থ হয়েছে',
           'otp_sent': 'OTP পাঠানো হয়েছে',
           'otp_invalid': 'ভুল OTP কোড',
           'rate_limited': 'অনুগ্রহ করে কিছুক্ষণ পর আবার চেষ্টা করুন',
           'validation_error': 'তথ্য যাচাই ত্রুটি',
           'internal_error': 'সার্ভার ত্রুটি',
           'unauthorized': 'অনুমোদন প্রয়োজন',
           'forbidden': 'অনুমতি নেই',
           'not_found': 'খুঁজে পাওয়া যায়নি',
           'bad_request': 'ভুল অনুরোধ',
       }
   }


   def get_locale():
       """Detect language from Accept-Language header"""
       accept_lang = request.httprequest.headers.get('Accept-Language', 'en')
       if 'bn' in accept_lang.lower():
           return 'bn'
       return 'en'


   def translate(key, locale=None):
       """Get translated message"""
       if locale is None:
           locale = get_locale()
       if locale == 'bn' and key in TRANSLATIONS.get('bn', {}):
           return TRANSLATIONS['bn'][key]
       return key


   class BaseAPIController(http.Controller):
       """Base controller for all /api/v1/ endpoints"""

       def _json_response(self, data=None, status=200, message=None, error=None,
                          pagination=None):
           """
           Standard JSON response format used by ALL endpoints.

           :param data: Response data (dict or list)
           :param status: HTTP status code
           :param message: Success message (auto-translated if Accept-Language: bn)
           :param error: Error dict with code, message, details
           :param pagination: Pagination metadata dict
           :return: HTTP Response with JSON body
           """
           request_id = f"req_{uuid.uuid4().hex[:12]}"
           locale = get_locale()

           response_body = {
               'success': status < 400,
               'status': status,
               'timestamp': datetime.utcnow().isoformat() + 'Z',
               'request_id': request_id,
           }

           if message:
               response_body['message'] = translate(message, locale) if locale == 'bn' else message

           if data is not None:
               response_body['data'] = data

           if pagination:
               response_body['pagination'] = pagination

           if error:
               response_body['error'] = error

           return Response(
               json.dumps(response_body, default=str, ensure_ascii=False),
               status=status,
               mimetype='application/json',
               headers={
                   'Content-Type': 'application/json; charset=utf-8',
                   'X-Request-ID': request_id,
                   'X-API-Version': 'v1',
                   'Content-Language': locale,
               }
           )

       def _error_response(self, error_code, error_message, status=400, details=None):
           """
           Standard error response used by ALL endpoints.

           :param error_code: Machine-readable error code (e.g., VALIDATION_ERROR)
           :param error_message: Human-readable error description
           :param status: HTTP status code
           :param details: List of field-level error dicts
           :return: HTTP Response with error JSON
           """
           locale = get_locale()
           error_data = {
               'code': error_code,
               'message': translate(error_message, locale) if locale == 'bn' else error_message,
           }
           if details:
               error_data['details'] = details

           return self._json_response(status=status, error=error_data)

       def _paginate(self, model, domain, limit=20, offset=0, order=None):
           """
           Paginate model records with standard pagination metadata.

           :param model: Odoo model name (e.g., 'product.template')
           :param domain: Odoo search domain
           :param limit: Records per page (max 100)
           :param offset: Offset for pagination
           :param order: Sort order string
           :return: dict with 'records' and 'pagination'
           """
           limit = min(int(limit), 100)  # Cap at 100
           offset = max(int(offset), 0)

           Model = request.env[model].sudo()
           total_count = Model.search_count(domain)
           records = Model.search(domain, limit=limit, offset=offset, order=order)

           return {
               'records': records,
               'pagination': {
                   'total': total_count,
                   'limit': limit,
                   'offset': offset,
                   'has_next': (offset + limit) < total_count,
                   'has_prev': offset > 0,
                   'pages': (total_count + limit - 1) // limit if limit > 0 else 0,
                   'current_page': (offset // limit) + 1 if limit > 0 else 1,
               }
           }

       def _validate_required_fields(self, data, required_fields):
           """Validate required fields, return list of error detail dicts"""
           errors = []
           for field in required_fields:
               if field not in data or data[field] is None or data[field] == '':
                   errors.append({
                       'field': field,
                       'message': f'{field} is required'
                   })
           return errors

       def _get_cache_key(self, prefix, *args):
           """Generate cache key with consistent naming convention"""
           key_parts = [prefix] + [str(arg) for arg in args if arg]
           return ':'.join(key_parts)

       def _get_redis_client(self, db=1):
           """Get Redis client for specified database"""
           import redis
           try:
               host = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.redis.host', 'localhost')
               port = int(request.env['ir.config_parameter'].sudo().get_param(
                   'sd.redis.port', '6379'))
               client = redis.Redis(host=host, port=port, db=db,
                                    decode_responses=True, socket_timeout=5)
               client.ping()
               return client
           except Exception as e:
               _logger.warning(f"Redis DB{db} connection error: {str(e)}")
               return None

       def _get_from_cache(self, key, db=1):
           """Get value from Redis cache (DB1 by default)"""
           try:
               client = self._get_redis_client(db=db)
               if client:
                   cached = client.get(key)
                   if cached:
                       return json.loads(cached)
           except Exception as e:
               _logger.warning(f"Redis cache GET error: {str(e)}")
           return None

       def _set_to_cache(self, key, value, expiry=3600, db=1):
           """Set value to Redis cache with TTL (DB1 by default, 1h default TTL)"""
           try:
               client = self._get_redis_client(db=db)
               if client:
                   client.setex(key, expiry, json.dumps(value, default=str,
                                ensure_ascii=False))
           except Exception as e:
               _logger.warning(f"Redis cache SET error: {str(e)}")

       def _clear_cache(self, pattern, db=1):
           """Clear cache keys by pattern"""
           try:
               client = self._get_redis_client(db=db)
               if client:
                   keys = client.keys(pattern)
                   if keys:
                       client.delete(*keys)
                       _logger.info(f"Cleared {len(keys)} cache keys: {pattern}")
           except Exception as e:
               _logger.warning(f"Redis cache CLEAR error: {str(e)}")
   ```

3. Create Redis DB3-based rate limiter (configurable per endpoint)
   ```python
   # controllers/api/v1/rate_limiter.py
   # -*- coding: utf-8 -*-
   import json
   import time
   import logging
   import functools
   import redis
   from odoo.http import request, Response

   _logger = logging.getLogger(__name__)

   # Per-endpoint rate limit configuration
   RATE_LIMIT_CONFIG = {
       # endpoint_pattern: (max_requests, window_seconds)
       '/api/v1/products': (120, 60),          # 120 req/min for browsing
       '/api/v1/categories': (120, 60),         # 120 req/min for browsing
       '/api/v1/brands': (120, 60),             # 120 req/min for browsing
       '/api/v1/search': (60, 60),              # 60 req/min for search
       '/api/v1/cart': (60, 60),                # 60 req/min for cart ops
       '/api/v1/checkout': (10, 60),            # 10 req/min for checkout
       '/api/v1/auth/login': (10, 60),          # 10 req/min for login
       '/api/v1/auth/register': (5, 60),        # 5 req/min for registration
       '/api/v1/auth/phone-otp': (3, 60),       # 3 req/min for OTP requests
       '/api/v1/customer': (30, 60),            # 30 req/min for account
       '/api/v1/orders': (30, 60),              # 30 req/min for orders
       'default': (100, 60),                    # 100 req/min default
   }


   def _get_rate_limit_redis():
       """Get Redis DB3 client for rate limiting"""
       try:
           client = redis.Redis(
               host='localhost', port=6379, db=3,
               decode_responses=True, socket_timeout=2
           )
           client.ping()
           return client
       except Exception:
           return None


   def _get_client_identifier():
       """Get unique client identifier for rate limiting"""
       # Use JWT user_id if authenticated, else IP address
       auth_header = request.httprequest.headers.get('Authorization', '')
       if auth_header.startswith('Bearer '):
           try:
               import jwt
               secret = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.jwt.secret', 'change-this-secret')
               payload = jwt.decode(auth_header[7:], secret, algorithms=['HS256'])
               return f"user:{payload.get('user_id', 'unknown')}"
           except Exception:
               pass
       return f"ip:{request.httprequest.remote_addr}"


   def _match_endpoint(path):
       """Match request path to rate limit config"""
       for pattern, limits in RATE_LIMIT_CONFIG.items():
           if pattern != 'default' and path.startswith(pattern):
               return limits
       return RATE_LIMIT_CONFIG['default']


   def rate_limit(max_requests=None, window=None):
       """
       Decorator for per-endpoint rate limiting using Redis DB3.

       Usage:
           @rate_limit()                    # Uses config-based limits
           @rate_limit(max_requests=10, window=60)  # Custom override
       """
       def decorator(func):
           @functools.wraps(func)
           def wrapper(*args, **kwargs):
               r = _get_rate_limit_redis()
               if not r:
                   # If Redis unavailable, allow request but log warning
                   _logger.warning("Rate limiter Redis DB3 unavailable, allowing request")
                   return func(*args, **kwargs)

               path = request.httprequest.path
               client_id = _get_client_identifier()
               config_max, config_window = _match_endpoint(path)

               effective_max = max_requests or config_max
               effective_window = window or config_window

               rate_key = f"ratelimit:{client_id}:{path}"
               now = time.time()
               window_start = now - effective_window

               try:
                   pipe = r.pipeline()
                   pipe.zremrangebyscore(rate_key, 0, window_start)
                   pipe.zadd(rate_key, {str(now): now})
                   pipe.zcard(rate_key)
                   pipe.expire(rate_key, effective_window + 1)
                   results = pipe.execute()
                   current_count = results[2]

                   if current_count > effective_max:
                       retry_after = int(effective_window - (now - window_start))
                       return Response(
                           json.dumps({
                               'success': False,
                               'status': 429,
                               'error': {
                                   'code': 'RATE_LIMITED',
                                   'message': 'Too many requests. Please try again later.',
                                   'retry_after': max(retry_after, 1),
                               }
                           }),
                           status=429,
                           mimetype='application/json',
                           headers={
                               'Retry-After': str(max(retry_after, 1)),
                               'X-RateLimit-Limit': str(effective_max),
                               'X-RateLimit-Remaining': '0',
                               'X-RateLimit-Reset': str(int(now + max(retry_after, 1))),
                           }
                       )

                   response = func(*args, **kwargs)

                   if hasattr(response, 'headers'):
                       response.headers['X-RateLimit-Limit'] = str(effective_max)
                       response.headers['X-RateLimit-Remaining'] = str(
                           max(effective_max - current_count, 0))
                       response.headers['X-RateLimit-Reset'] = str(
                           int(now + effective_window))

                   return response

               except Exception as e:
                   _logger.error(f"Rate limiter error: {str(e)}")
                   return func(*args, **kwargs)

           return wrapper
       return decorator
   ```

4. Create CSRF token middleware for Next.js integration
   ```python
   # controllers/api/v1/csrf_middleware.py
   # -*- coding: utf-8 -*-
   import hmac
   import hashlib
   import secrets
   import logging
   import functools
   from datetime import datetime, timedelta
   from odoo import http
   from odoo.http import request, Response
   import json

   _logger = logging.getLogger(__name__)

   CSRF_TOKEN_EXPIRY = 3600  # 1 hour
   CSRF_HEADER_NAME = 'X-CSRF-Token'
   CSRF_COOKIE_NAME = 'csrf_token'


   def _generate_csrf_token():
       """Generate a cryptographically secure CSRF token"""
       secret = request.env['ir.config_parameter'].sudo().get_param(
           'sd.csrf.secret', secrets.token_hex(32))
       timestamp = str(int(datetime.utcnow().timestamp()))
       random_part = secrets.token_hex(16)
       payload = f"{timestamp}:{random_part}"
       signature = hmac.new(
           secret.encode(), payload.encode(), hashlib.sha256
       ).hexdigest()
       return f"{payload}:{signature}"


   def _validate_csrf_token(token):
       """Validate CSRF token signature and expiry"""
       if not token:
           return False
       try:
           parts = token.split(':')
           if len(parts) != 3:
               return False

           timestamp, random_part, signature = parts
           secret = request.env['ir.config_parameter'].sudo().get_param(
               'sd.csrf.secret', secrets.token_hex(32))

           expected = hmac.new(
               secret.encode(), f"{timestamp}:{random_part}".encode(),
               hashlib.sha256
           ).hexdigest()

           if not hmac.compare_digest(signature, expected):
               return False

           token_time = datetime.fromtimestamp(int(timestamp))
           if datetime.utcnow() - token_time > timedelta(seconds=CSRF_TOKEN_EXPIRY):
               return False

           return True
       except Exception:
           return False


   def csrf_protect(func):
       """
       Decorator to enforce CSRF validation on state-changing endpoints.
       Next.js frontend must:
         1. GET /api/v1/auth/csrf-token to obtain token
         2. Send token in X-CSRF-Token header on POST/PUT/DELETE requests
       """
       @functools.wraps(func)
       def wrapper(*args, **kwargs):
           method = request.httprequest.method
           if method in ('POST', 'PUT', 'DELETE', 'PATCH'):
               token = request.httprequest.headers.get(CSRF_HEADER_NAME)
               if not token:
                   token = request.httprequest.cookies.get(CSRF_COOKIE_NAME)

               if not _validate_csrf_token(token):
                   return Response(
                       json.dumps({
                           'success': False,
                           'status': 403,
                           'error': {
                               'code': 'CSRF_VALIDATION_FAILED',
                               'message': 'Invalid or missing CSRF token. '
                                          'Obtain a token from GET /api/v1/auth/csrf-token',
                           }
                       }),
                       status=403,
                       mimetype='application/json'
                   )
           return func(*args, **kwargs)
       return wrapper


   class CSRFController(http.Controller):
       """CSRF token endpoint for Next.js frontend"""

       @http.route('/api/v1/auth/csrf-token', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       def get_csrf_token(self, **kwargs):
           """
           Issue a CSRF token for the Next.js frontend.
           Token returned in both response body and Set-Cookie header.
           """
           token = _generate_csrf_token()
           response = Response(
               json.dumps({
                   'success': True,
                   'status': 200,
                   'data': {'csrf_token': token},
                   'message': 'CSRF token issued'
               }),
               status=200,
               mimetype='application/json'
           )
           response.set_cookie(
               CSRF_COOKIE_NAME, token,
               max_age=CSRF_TOKEN_EXPIRY,
               httponly=False,  # Must be readable by Next.js JS
               samesite='Lax',
               secure=True
           )
           return response
   ```

5. Create authentication controller with JWT, API Key, and Phone OTP
   ```python
   # controllers/api/v1/auth.py
   # -*- coding: utf-8 -*-
   import jwt
   import json
   import secrets
   import logging
   import requests as http_requests
   from datetime import datetime, timedelta
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController, translate
   from .rate_limiter import rate_limit
   from .csrf_middleware import csrf_protect

   _logger = logging.getLogger(__name__)


   def require_auth(func):
       """Decorator to require valid JWT token"""
       import functools
       @functools.wraps(func)
       def wrapper(*args, **kwargs):
           auth_header = request.httprequest.headers.get('Authorization', '')

           if not auth_header.startswith('Bearer '):
               api_key = request.httprequest.headers.get('X-API-Key')
               if api_key:
                   valid_key = request.env['ir.config_parameter'].sudo().get_param(
                       'sd.api.key')
                   if api_key == valid_key:
                       return func(*args, **kwargs)

               ctrl = BaseAPIController()
               return ctrl._error_response(
                   'UNAUTHORIZED',
                   'Authentication required. Provide Bearer token or X-API-Key.',
                   401
               )

           token = auth_header[7:]
           try:
               secret = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.jwt.secret', 'change-this-secret')
               payload = jwt.decode(token, secret, algorithms=['HS256'])
               request.jwt_payload = payload
           except jwt.ExpiredSignatureError:
               ctrl = BaseAPIController()
               return ctrl._error_response('UNAUTHORIZED', 'Token has expired', 401)
           except jwt.InvalidTokenError:
               ctrl = BaseAPIController()
               return ctrl._error_response('UNAUTHORIZED', 'Invalid token', 401)

           return func(*args, **kwargs)
       return wrapper


   class AuthAPI(BaseAPIController):
       """Authentication API endpoints"""

       def _generate_token(self, user_id, email, expiry_hours=24):
           """Generate JWT access token"""
           secret = request.env['ir.config_parameter'].sudo().get_param(
               'sd.jwt.secret', 'change-this-secret')
           payload = {
               'user_id': user_id,
               'email': email,
               'exp': datetime.utcnow() + timedelta(hours=expiry_hours),
               'iat': datetime.utcnow(),
               'iss': 'smart-distribution-api',
               'aud': 'sd-ecommerce-frontend',
           }
           return jwt.encode(payload, secret, algorithm='HS256')

       def _generate_refresh_token(self, user_id):
           """Generate refresh token (7-day expiry)"""
           secret = request.env['ir.config_parameter'].sudo().get_param(
               'sd.jwt.refresh.secret', 'change-this-refresh-secret')
           payload = {
               'user_id': user_id,
               'exp': datetime.utcnow() + timedelta(days=7),
               'iat': datetime.utcnow(),
               'type': 'refresh',
           }
           return jwt.encode(payload, secret, algorithm='HS256')

       @http.route('/api/v1/auth/login', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit(max_requests=10, window=60)
       def login(self, **kwargs):
           """
           Login with email and password.

           Request body:
             {"email": "user@example.com", "password": "secret"}

           Response:
             {"access_token": "...", "refresh_token": "...", "user": {...}}
           """
           try:
               data = request.jsonrequest
               errors = self._validate_required_fields(data, ['email', 'password'])
               if errors:
                   return self._error_response('VALIDATION_ERROR',
                       'validation_error', 422, errors)

               uid = request.session.authenticate(
                   request.db, data['email'], data['password'])

               if not uid:
                   return self._error_response('UNAUTHORIZED', 'auth_failed', 401)

               user = request.env['res.users'].sudo().browse(uid)
               access_token = self._generate_token(user.id, user.email)
               refresh_token = self._generate_refresh_token(user.id)

               return self._json_response(
                   data={
                       'access_token': access_token,
                       'refresh_token': refresh_token,
                       'token_type': 'Bearer',
                       'expires_in': 86400,
                       'user': {
                           'id': user.id,
                           'name': user.name,
                           'email': user.email,
                           'phone': user.partner_id.phone or '',
                       }
                   },
                   message='auth_success'
               )
           except Exception as e:
               _logger.error(f"Login error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', 'internal_error', 500)

       @http.route('/api/v1/auth/phone-otp', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit(max_requests=3, window=60)
       def request_phone_otp(self, **kwargs):
           """
           Request OTP via SSL Wireless SMS for phone-based authentication.

           Request body:
             {"phone": "+8801712345678"}

           SMS Integration: SSL Wireless SMS API
             API URL: https://smsplus.sslwireless.com/api/v3/send-sms
           """
           try:
               data = request.jsonrequest
               phone = data.get('phone', '').strip()

               if not phone or not phone.startswith('+880'):
                   return self._error_response('VALIDATION_ERROR',
                       'Phone number must start with +880', 422,
                       [{'field': 'phone', 'message': 'Valid BD phone required (+880...)'}])

               # Generate 6-digit OTP
               import random
               otp_code = str(random.randint(100000, 999999))

               # Store OTP in Redis DB4 with 5-minute TTL
               redis_client = self._get_redis_client(db=4)
               if redis_client:
                   otp_key = f"otp:{phone}"
                   redis_client.setex(otp_key, 300, otp_code)  # 5 min TTL
               else:
                   return self._error_response('SERVICE_UNAVAILABLE',
                       'OTP service temporarily unavailable', 503)

               # Send OTP via SSL Wireless SMS
               sms_api_token = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.sms.ssl_wireless.api_token')
               sms_sid = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.sms.ssl_wireless.sid')

               if sms_api_token and sms_sid:
                   sms_payload = {
                       'api_token': sms_api_token,
                       'sid': sms_sid,
                       'msisdn': phone.replace('+', ''),
                       'sms': f'Your Smart Distribution verification code is: {otp_code}. '
                              f'Valid for 5 minutes. Do not share this code.',
                       'csms_id': f'otp_{phone}_{int(datetime.utcnow().timestamp())}',
                   }
                   try:
                       sms_response = http_requests.post(
                           'https://smsplus.sslwireless.com/api/v3/send-sms',
                           json=sms_payload, timeout=10
                       )
                       if sms_response.status_code != 200:
                           _logger.error(f"SSL Wireless SMS error: {sms_response.text}")
                   except Exception as sms_err:
                       _logger.error(f"SMS send failed: {str(sms_err)}")
               else:
                   _logger.warning("SSL Wireless SMS credentials not configured")

               return self._json_response(
                   data={'phone': phone, 'expires_in': 300},
                   message='otp_sent'
               )
           except Exception as e:
               _logger.error(f"OTP request error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', 'internal_error', 500)

       @http.route('/api/v1/auth/phone-otp/verify', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit(max_requests=10, window=60)
       def verify_phone_otp(self, **kwargs):
           """
           Verify OTP and authenticate user by phone number.

           Request body:
             {"phone": "+8801712345678", "otp": "123456"}
           """
           try:
               data = request.jsonrequest
               phone = data.get('phone', '').strip()
               otp = data.get('otp', '').strip()

               if not phone or not otp:
                   return self._error_response('VALIDATION_ERROR',
                       'Phone and OTP required', 422)

               # Verify OTP from Redis DB4
               redis_client = self._get_redis_client(db=4)
               if not redis_client:
                   return self._error_response('SERVICE_UNAVAILABLE',
                       'OTP service unavailable', 503)

               otp_key = f"otp:{phone}"
               stored_otp = redis_client.get(otp_key)

               if not stored_otp or stored_otp != otp:
                   return self._error_response('UNAUTHORIZED', 'otp_invalid', 401)

               # OTP valid - delete it (one-time use)
               redis_client.delete(otp_key)

               # Find or create user by phone
               partner = request.env['res.partner'].sudo().search([
                   ('phone', '=', phone)
               ], limit=1)

               if not partner:
                   partner = request.env['res.partner'].sudo().search([
                       ('mobile', '=', phone)
                   ], limit=1)

               if not partner:
                   # Create new customer
                   partner = request.env['res.partner'].sudo().create({
                       'name': f'Customer {phone[-4:]}',
                       'phone': phone,
                       'customer_rank': 1,
                   })

               # Find or create user for partner
               user = request.env['res.users'].sudo().search([
                   ('partner_id', '=', partner.id)
               ], limit=1)

               if not user:
                   user = request.env['res.users'].sudo().create({
                       'name': partner.name,
                       'login': phone,
                       'partner_id': partner.id,
                       'groups_id': [(6, 0, [
                           request.env.ref('base.group_portal').id
                       ])],
                   })

               access_token = self._generate_token(user.id, user.login)
               refresh_token = self._generate_refresh_token(user.id)

               return self._json_response(
                   data={
                       'access_token': access_token,
                       'refresh_token': refresh_token,
                       'token_type': 'Bearer',
                       'expires_in': 86400,
                       'user': {
                           'id': user.id,
                           'name': partner.name,
                           'phone': phone,
                           'is_new_user': not partner.email,
                       }
                   },
                   message='auth_success'
               )
           except Exception as e:
               _logger.error(f"OTP verify error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', 'internal_error', 500)

       @http.route('/api/v1/auth/register', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit(max_requests=5, window=60)
       @csrf_protect
       def register(self, **kwargs):
           """
           Register new customer account.

           Request body:
             {
               "name": "Customer Name",
               "email": "customer@example.com",
               "phone": "+8801712345678",
               "password": "securepassword"
             }
           """
           try:
               data = request.jsonrequest
               errors = self._validate_required_fields(
                   data, ['name', 'email', 'password'])
               if errors:
                   return self._error_response('VALIDATION_ERROR',
                       'validation_error', 422, errors)

               # Check duplicate email
               existing = request.env['res.users'].sudo().search([
                   ('login', '=', data['email'])
               ], limit=1)
               if existing:
                   return self._error_response('CONFLICT',
                       'Account with this email already exists', 409)

               # Create partner and user
               partner = request.env['res.partner'].sudo().create({
                   'name': data['name'],
                   'email': data['email'],
                   'phone': data.get('phone', ''),
                   'customer_rank': 1,
               })

               user = request.env['res.users'].sudo().create({
                   'name': data['name'],
                   'login': data['email'],
                   'password': data['password'],
                   'partner_id': partner.id,
                   'groups_id': [(6, 0, [
                       request.env.ref('base.group_portal').id
                   ])],
               })

               access_token = self._generate_token(user.id, user.login)
               refresh_token = self._generate_refresh_token(user.id)

               return self._json_response(
                   data={
                       'access_token': access_token,
                       'refresh_token': refresh_token,
                       'token_type': 'Bearer',
                       'expires_in': 86400,
                       'user': {
                           'id': user.id,
                           'name': user.name,
                           'email': user.login,
                       }
                   },
                   status=201,
                   message='Registration successful'
               )
           except Exception as e:
               _logger.error(f"Registration error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', 'internal_error', 500)

       @http.route('/api/v1/auth/refresh', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit(max_requests=20, window=60)
       def refresh_token(self, **kwargs):
           """
           Refresh access token using refresh token.

           Request body:
             {"refresh_token": "eyJ..."}
           """
           try:
               data = request.jsonrequest
               refresh = data.get('refresh_token')
               if not refresh:
                   return self._error_response('VALIDATION_ERROR',
                       'refresh_token is required', 422)

               secret = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.jwt.refresh.secret', 'change-this-refresh-secret')
               payload = jwt.decode(refresh, secret, algorithms=['HS256'])

               if payload.get('type') != 'refresh':
                   return self._error_response('UNAUTHORIZED', 'Invalid refresh token', 401)

               user = request.env['res.users'].sudo().browse(payload['user_id'])
               if not user.exists():
                   return self._error_response('UNAUTHORIZED', 'User not found', 401)

               new_access = self._generate_token(user.id, user.login)

               return self._json_response(data={
                   'access_token': new_access,
                   'token_type': 'Bearer',
                   'expires_in': 86400,
               })
           except jwt.ExpiredSignatureError:
               return self._error_response('UNAUTHORIZED', 'Refresh token expired', 401)
           except Exception as e:
               _logger.error(f"Token refresh error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', 'internal_error', 500)
   ```

6. Configure CORS in Odoo configuration
   ```bash
   cat >> ~/projects/smart_distribution/config/odoo.conf << 'EOF'

   ; CORS Configuration
   enable_cors = True
   cors_origins = http://localhost:3000,http://localhost:3001,https://smartdistribution.com.bd

   ; API Security
   sd.jwt.secret = <generate-64-char-random-secret>
   sd.jwt.refresh.secret = <generate-64-char-random-secret>
   sd.api.key = <generate-api-key>
   sd.csrf.secret = <generate-32-char-random-secret>

   ; SSL Wireless SMS Configuration
   sd.sms.ssl_wireless.api_token = <your-ssl-wireless-api-token>
   sd.sms.ssl_wireless.sid = <your-ssl-wireless-sid>
   EOF
   ```

7. Create health check and API info endpoints
   ```python
   # controllers/main.py
   # -*- coding: utf-8 -*-
   from odoo import http
   from odoo.http import request, Response
   import json


   class MainController(http.Controller):
       """Main controller for health and API info"""

       @http.route('/api/health', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       def health_check(self, **kwargs):
           """Health check endpoint for monitoring"""
           import redis
           redis_ok = False
           try:
               r = redis.Redis(host='localhost', port=6379, db=0,
                               socket_timeout=2)
               r.ping()
               redis_ok = True
           except Exception:
               pass

           health = {
               'status': 'healthy' if redis_ok else 'degraded',
               'service': 'Smart Distribution API',
               'version': '1.0.0',
               'odoo_version': '19.0',
               'redis': 'connected' if redis_ok else 'disconnected',
               'timestamp': __import__('datetime').datetime.utcnow().isoformat() + 'Z',
           }
           return Response(json.dumps(health), status=200,
                          mimetype='application/json')

       @http.route('/api/v1', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       def api_info(self, **kwargs):
           """API information and endpoint directory"""
           api_info = {
               'name': 'Smart Distribution E-Commerce API',
               'version': 'v1',
               'base_url': '/api/v1',
               'documentation': '/api/docs',
               'endpoints': {
                   'auth': {
                       'login': 'POST /api/v1/auth/login',
                       'register': 'POST /api/v1/auth/register',
                       'phone_otp': 'POST /api/v1/auth/phone-otp',
                       'phone_otp_verify': 'POST /api/v1/auth/phone-otp/verify',
                       'refresh': 'POST /api/v1/auth/refresh',
                       'csrf_token': 'GET /api/v1/auth/csrf-token',
                   },
                   'products': 'GET /api/v1/products',
                   'categories': 'GET /api/v1/categories',
                   'brands': 'GET /api/v1/brands',
                   'cart': 'GET|POST|PUT|DELETE /api/v1/cart',
                   'checkout': 'POST /api/v1/checkout',
                   'customer': 'GET|PUT /api/v1/customer/*',
                   'orders': 'GET /api/v1/orders',
                   'search': 'GET /api/v1/search',
               },
               'rate_limiting': 'See X-RateLimit-* response headers',
               'languages': ['en', 'bn'],
               'language_header': 'Accept-Language: bn',
           }
           return Response(json.dumps(api_info, indent=2), status=200,
                          mimetype='application/json')
   ```

8. Create API initialization files
   ```python
   # controllers/api/__init__.py
   from . import v1

   # controllers/api/v1/__init__.py
   from . import base
   from . import rate_limiter
   from . import csrf_middleware
   from . import auth
   from . import products
   from . import categories
   from . import cart
   from . import checkout
   from . import customers
   from . import orders
   from . import search

   # controllers/__init__.py
   from . import main
   from . import api
   ```

9. Install required Python packages
   ```bash
   cd ~/projects/smart_distribution/odoo
   source venv/bin/activate
   pip install PyJWT redis requests
   deactivate
   ```

10. Create Redis connection helper model
    ```python
    # models/ir_config_parameter.py
    # -*- coding: utf-8 -*-
    import redis
    import logging
    from odoo import models

    _logger = logging.getLogger(__name__)


    class IrConfigParameter(models.Model):
        _inherit = 'ir.config_parameter'

        def _get_redis_client(self, db=1):
            """Get Redis client instance for specified database"""
            try:
                host = self.sudo().get_param('sd.redis.host', 'localhost')
                port = int(self.sudo().get_param('sd.redis.port', '6379'))
                client = redis.Redis(
                    host=host, port=port, db=db,
                    decode_responses=True, socket_timeout=5,
                    max_connections=50
                )
                client.ping()
                return client
            except Exception as e:
                _logger.error(f"Redis DB{db} connection error: {str(e)}")
                return None
    ```

**Technologies Used:**
- Odoo 19 CE HTTP Controllers and routing
- Python 3.11+ with PyJWT, redis, requests libraries
- Redis DB3 for rate limiting (sorted sets with sliding window)
- Redis DB4 for OTP codes (5-minute TTL)
- HMAC-SHA256 for CSRF token signing
- SSL Wireless SMS API for Phone OTP delivery
- JWT (HS256) for access/refresh token authentication
- API Key authentication via X-API-Key header

**Dependencies:**
- Phase 2 completed (database schema and Odoo modules)
- Redis server running with DB0-DB5 accessible
- SSL Wireless SMS account credentials (for OTP feature)

**Success Criteria:**
- Base API controller returns standard JSON response format
- Rate limiting enforced per endpoint via Redis DB3 with X-RateLimit headers
- CSRF token endpoint issues valid tokens, POST/PUT/DELETE validated
- JWT login, registration, and refresh token flow working
- Phone OTP sent via SSL Wireless SMS, verified against Redis DB4
- API Key authentication via X-API-Key header working
- Health check endpoint responds with service status
- Bangla messages returned when Accept-Language: bn header sent
- CORS headers present for configured origins

**Validation Steps:**
```bash
# Start Odoo
cd ~/projects/smart_distribution/odoo
source venv/bin/activate
./odoo-bin -c ../config/odoo.conf &
ODOO_PID=$!
sleep 15

# Test health endpoint
curl -s http://localhost:8069/api/health | jq .

# Test API info
curl -s http://localhost:8069/api/v1 | jq .

# Test CSRF token
curl -s http://localhost:8069/api/v1/auth/csrf-token | jq .data.csrf_token

# Test login
curl -s -X POST http://localhost:8069/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","params":{"email":"admin@example.com","password":"admin"}}' | jq .

# Test Bangla response
curl -s http://localhost:8069/api/v1/products \
  -H "Accept-Language: bn" | jq .message

# Test rate limiting (send 11 rapid requests to login)
for i in $(seq 1 12); do
  curl -s -o /dev/null -w "%{http_code} " \
    -X POST http://localhost:8069/api/v1/auth/login \
    -H "Content-Type: application/json" \
    -d '{"jsonrpc":"2.0","params":{"email":"test","password":"test"}}'
done

# Verify Redis DB3 rate limit keys exist
redis-cli -n 3 KEYS "ratelimit:*"

# Test Redis DB4 OTP storage
redis-cli -n 4 SET "otp:+8801712345678" "123456" EX 300
redis-cli -n 4 GET "otp:+8801712345678"
redis-cli -n 4 DEL "otp:+8801712345678"

kill $ODOO_PID
deactivate
```

**Troubleshooting Tips:**
- If CORS errors, verify cors_origins in odoo.conf matches frontend URL exactly
- If JWT errors, ensure PyJWT is installed (`pip install PyJWT` not `pip install jwt`)
- If Redis connection fails, check each DB (0-5) individually: `redis-cli -n 3 PING`
- If rate limiting not working, verify Redis DB3 is accessible and sorted sets are created
- If CSRF validation fails, ensure Next.js sends token in X-CSRF-Token header
- If OTP SMS not received, check SSL Wireless API credentials and phone number format
- If Bangla text garbled, ensure `ensure_ascii=False` in json.dumps and UTF-8 charset header
- If routes not found, restart Odoo and check `__init__.py` import chain

---

### Milestone 3.2: Product Catalog API

**Objective:** Develop comprehensive product catalog API endpoints for listing products with filtering, limit/offset pagination, search by name/SKU/description, category filtering, Bangla product names support, and product detail by slug.

**Time Estimate:** 5 hours

**Tasks:**

1. Create products API controller with full filtering and Bangla support
   ```python
   # controllers/api/v1/products.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController, get_locale
   from .rate_limiter import rate_limit

   _logger = logging.getLogger(__name__)


   class ProductsAPI(BaseAPIController):
       """Product Catalog API - GET /api/v1/products"""

       def _serialize_product(self, product, include_variants=False):
           """
           Serialize product.template record for API response.
           Returns Bangla name if Accept-Language: bn and name_bn field exists.
           """
           locale = get_locale()
           name = product.name
           description = product.description_sale or ''

           # Bangla fields (if available on model)
           if locale == 'bn':
               if hasattr(product, 'name_bn') and product.name_bn:
                   name = product.name_bn
               if hasattr(product, 'description_sale_bn') and product.description_sale_bn:
                   description = product.description_sale_bn

           data = {
               'id': product.id,
               'name': name,
               'name_en': product.name,
               'slug': product.website_url if hasattr(product, 'website_url') else f'/products/{product.id}',
               'sku': product.default_code or '',
               'description': description,
               'list_price': product.list_price,
               'standard_price': product.standard_price,
               'currency': product.currency_id.name if product.currency_id else 'BDT',
               'categ_id': product.categ_id.id if product.categ_id else None,
               'category_name': product.categ_id.name if product.categ_id else None,
               'brand_id': product.brand_id.id if hasattr(product, 'brand_id') and product.brand_id else None,
               'brand_name': product.brand_id.name if hasattr(product, 'brand_id') and product.brand_id else None,
               'image_url': f'/web/image/product.template/{product.id}/image_1920' if product.image_1920 else None,
               'image_thumb_url': f'/web/image/product.template/{product.id}/image_128' if product.image_1920 else None,
               'is_published': product.is_published if hasattr(product, 'is_published') else False,
               'rating_avg': float(product.rating_avg) if hasattr(product, 'rating_avg') else 0.0,
               'review_count': product.review_count if hasattr(product, 'review_count') else 0,
               'is_featured': product.is_featured if hasattr(product, 'is_featured') else False,
               'is_new_arrival': product.is_new_arrival if hasattr(product, 'is_new_arrival') else False,
               'is_bestseller': product.is_bestseller if hasattr(product, 'is_bestseller') else False,
               'discount_percentage': float(product.discount_percentage) if hasattr(product, 'discount_percentage') else 0.0,
               'qty_available': product.qty_available,
               'in_stock': product.qty_available > 0,
               'weight': product.weight if hasattr(product, 'weight') else 0.0,
           }

           if include_variants and product.product_variant_ids:
               data['variants'] = [
                   {
                       'id': v.id,
                       'name': v.name,
                       'sku': v.default_code or '',
                       'barcode': v.barcode or '',
                       'price': v.list_price,
                       'qty_available': v.qty_available,
                       'in_stock': v.qty_available > 0,
                       'weight': v.weight if hasattr(v, 'weight') else 0.0,
                       'image_url': f'/web/image/product.product/{v.id}/image_128' if v.image_variant_1920 else None,
                   }
                   for v in product.product_variant_ids
               ]

           return data

       @http.route('/api/v1/products', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def list_products(self, **kwargs):
           """
           List products with filtering, search, and pagination.

           Query Parameters:
             - limit: int (default 20, max 100)
             - offset: int (default 0)
             - category_id: int - filter by category
             - brand_id: int - filter by brand
             - search: string - search name, SKU, description
             - featured: true/false
             - new_arrival: true/false
             - bestseller: true/false
             - in_stock: true/false
             - min_price: float
             - max_price: float
             - sort: name_asc|name_desc|price_asc|price_desc|newest|rating
           """
           try:
               limit = min(int(kwargs.get('limit', 20)), 100)
               offset = max(int(kwargs.get('offset', 0)), 0)
               category_id = kwargs.get('category_id')
               brand_id = kwargs.get('brand_id')
               search_term = kwargs.get('search', '').strip()
               featured = kwargs.get('featured')
               new_arrival = kwargs.get('new_arrival')
               bestseller = kwargs.get('bestseller')
               in_stock = kwargs.get('in_stock')
               min_price = kwargs.get('min_price')
               max_price = kwargs.get('max_price')
               sort = kwargs.get('sort', 'newest')

               # Build cache key
               cache_key = self._get_cache_key(
                   'product:list', limit, offset,
                   category_id or '', brand_id or '', search_term,
                   featured or '', new_arrival or '', bestseller or '',
                   in_stock or '', min_price or '', max_price or '', sort,
                   get_locale()
               )

               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(
                       data=cached['data'],
                       pagination=cached['pagination'],
                       message='products_retrieved'
                   )

               # Build domain
               domain = [('is_published', '=', True)]

               if category_id:
                   domain.append(('categ_id', 'child_of', int(category_id)))
               if brand_id and hasattr(request.env['product.template'], 'brand_id'):
                   domain.append(('brand_id', '=', int(brand_id)))
               if featured == 'true':
                   domain.append(('is_featured', '=', True))
               if new_arrival == 'true':
                   domain.append(('is_new_arrival', '=', True))
               if bestseller == 'true':
                   domain.append(('is_bestseller', '=', True))
               if in_stock == 'true':
                   domain.append(('qty_available', '>', 0))
               if min_price:
                   domain.append(('list_price', '>=', float(min_price)))
               if max_price:
                   domain.append(('list_price', '<=', float(max_price)))
               if search_term:
                   domain.append('|')
                   domain.append('|')
                   domain.append(('name', 'ilike', search_term))
                   domain.append(('default_code', 'ilike', search_term))
                   domain.append(('description_sale', 'ilike', search_term))

               # Sort mapping
               order_map = {
                   'name_asc': 'name asc',
                   'name_desc': 'name desc',
                   'price_asc': 'list_price asc',
                   'price_desc': 'list_price desc',
                   'newest': 'create_date desc',
                   'rating': 'rating_avg desc',
               }
               order = order_map.get(sort, 'create_date desc')

               result = self._paginate('product.template', domain,
                                       limit=limit, offset=offset, order=order)

               products = [self._serialize_product(p) for p in result['records']]

               cache_data = {'data': products, 'pagination': result['pagination']}
               self._set_to_cache(cache_key, cache_data, expiry=3600)  # 1h TTL

               return self._json_response(
                   data=products,
                   pagination=result['pagination'],
                   message='products_retrieved'
               )

           except Exception as e:
               _logger.error(f"Product list error: {str(e)}")
               return self._error_response('INTERNAL_ERROR',
                   f'Failed to retrieve products: {str(e)}', 500)

       @http.route('/api/v1/products/<string:slug>', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_product_by_slug(self, slug, **kwargs):
           """
           Get single product by slug or ID with variants.

           URL: /api/v1/products/premium-basmati-rice-1kg-42
           URL: /api/v1/products/42
           """
           try:
               # Extract ID from slug (last segment after final hyphen)
               product_id = None
               if slug.isdigit():
                   product_id = int(slug)
               else:
                   parts = slug.rsplit('-', 1)
                   if len(parts) == 2 and parts[1].isdigit():
                       product_id = int(parts[1])

               if not product_id:
                   return self._error_response('NOT_FOUND', 'product_not_found', 404)

               cache_key = self._get_cache_key('product:detail', product_id, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached, message='products_retrieved')

               product = request.env['product.template'].sudo().browse(product_id)
               if not product.exists() or not getattr(product, 'is_published', True):
                   return self._error_response('NOT_FOUND', 'product_not_found', 404)

               # Increment view count
               if hasattr(product, 'view_count'):
                   product.sudo().write({'view_count': product.view_count + 1})

               product_data = self._serialize_product(product, include_variants=True)

               # Add SEO metadata
               product_data['seo'] = {
                   'meta_title': getattr(product, 'meta_title', '') or product.name,
                   'meta_description': getattr(product, 'meta_description', '') or product.description_sale or '',
                   'meta_keywords': getattr(product, 'meta_keywords', '') or '',
               }

               # Add related products
               if product.categ_id:
                   related = request.env['product.template'].sudo().search([
                       ('categ_id', '=', product.categ_id.id),
                       ('id', '!=', product.id),
                       ('is_published', '=', True),
                   ], limit=4, order='rating_avg desc')
                   product_data['related_products'] = [
                       self._serialize_product(r) for r in related
                   ]

               self._set_to_cache(cache_key, product_data, expiry=3600)

               return self._json_response(data=product_data, message='products_retrieved')

           except Exception as e:
               _logger.error(f"Product detail error: {str(e)}")
               return self._error_response('INTERNAL_ERROR',
                   f'Failed to retrieve product: {str(e)}', 500)

       @http.route('/api/v1/products/featured', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_featured_products(self, **kwargs):
           """Get featured products for homepage"""
           try:
               limit = min(int(kwargs.get('limit', 8)), 50)
               cache_key = self._get_cache_key('product:featured', limit, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached)

               products = request.env['product.template'].sudo().search([
                   ('is_published', '=', True),
                   ('is_featured', '=', True),
               ], limit=limit, order='sequence, id desc')

               data = [self._serialize_product(p) for p in products]
               self._set_to_cache(cache_key, data, expiry=3600)
               return self._json_response(data=data, message='products_retrieved')
           except Exception as e:
               _logger.error(f"Featured products error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/products/new-arrivals', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_new_arrivals(self, **kwargs):
           """Get new arrival products"""
           try:
               limit = min(int(kwargs.get('limit', 8)), 50)
               cache_key = self._get_cache_key('product:new_arrivals', limit, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached)

               products = request.env['product.template'].sudo().search([
                   ('is_published', '=', True),
                   ('is_new_arrival', '=', True),
               ], limit=limit, order='create_date desc')

               data = [self._serialize_product(p) for p in products]
               self._set_to_cache(cache_key, data, expiry=3600)
               return self._json_response(data=data, message='products_retrieved')
           except Exception as e:
               _logger.error(f"New arrivals error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/products/bestsellers', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_bestsellers(self, **kwargs):
           """Get bestseller products"""
           try:
               limit = min(int(kwargs.get('limit', 8)), 50)
               cache_key = self._get_cache_key('product:bestsellers', limit, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached)

               products = request.env['product.template'].sudo().search([
                   ('is_published', '=', True),
                   ('is_bestseller', '=', True),
               ], limit=limit, order='sequence, id desc')

               data = [self._serialize_product(p) for p in products]
               self._set_to_cache(cache_key, data, expiry=3600)
               return self._json_response(data=data, message='products_retrieved')
           except Exception as e:
               _logger.error(f"Bestsellers error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

2. Create product model with Bangla fields and cache invalidation
   ```python
   # models/product_template.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api


   class ProductTemplate(models.Model):
       _name = 'product.template'
       _inherit = ['product.template', 'cache.invalidation.mixin']

       # E-commerce fields
       is_published = fields.Boolean('Published on Website', default=False)
       website_url = fields.Char('Website URL', compute='_compute_website_url', store=True)
       meta_title = fields.Char('SEO Title', size=255)
       meta_description = fields.Text('SEO Description')
       meta_keywords = fields.Char('SEO Keywords', size=500)
       view_count = fields.Integer('View Count', default=0, readonly=True)
       rating_avg = fields.Float('Average Rating', default=0.0, digits=(3, 2))
       review_count = fields.Integer('Review Count', default=0)
       is_featured = fields.Boolean('Featured Product', default=False)
       is_new_arrival = fields.Boolean('New Arrival', default=False)
       is_bestseller = fields.Boolean('Bestseller', default=False)
       discount_percentage = fields.Float('Discount %', default=0.0, digits=(5, 2))
       brand_id = fields.Many2one('product.brand', 'Brand', ondelete='restrict')

       # Bangla language fields
       name_bn = fields.Char('Product Name (Bangla)')
       description_sale_bn = fields.Text('Sales Description (Bangla)')

       @api.depends('name')
       def _compute_website_url(self):
           for product in self:
               if product.name:
                   import re
                   slug = re.sub(r'[^a-z0-9]+', '-', product.name.lower()).strip('-')
                   product.website_url = f"/products/{slug}-{product.id}"
               else:
                   product.website_url = False

       def _invalidate_related_cache(self, records):
           """Invalidate product-related caches in Redis DB1"""
           self._invalidate_cache_pattern('product:list:*')
           self._invalidate_cache_pattern('product:featured:*')
           self._invalidate_cache_pattern('product:new_arrivals:*')
           self._invalidate_cache_pattern('product:bestsellers:*')
           for record in records:
               self._invalidate_cache_pattern(f'product:detail:{record.id}:*')
               if record.categ_id:
                   self._invalidate_cache_pattern(
                       f'category:products:{record.categ_id.id}:*')
   ```

3. Create demo product data with Bangla names
   ```xml
   <!-- data/demo_products.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data noupdate="1">
       <record id="product_rice_premium" model="product.template">
         <field name="name">Premium Basmati Rice 1kg</field>
         <field name="name_bn">প্রিমিয়াম বাসমতি চাল ১ কেজি</field>
         <field name="list_price">250.00</field>
         <field name="standard_price">200.00</field>
         <field name="type">product</field>
         <field name="is_published" eval="True"/>
         <field name="is_featured" eval="True"/>
         <field name="rating_avg">4.5</field>
         <field name="review_count">25</field>
         <field name="description_sale">Premium quality basmati rice, aromatic and fluffy</field>
         <field name="description_sale_bn">প্রিমিয়াম মানের বাসমতি চাল, সুগন্ধি এবং ফোলা</field>
       </record>

       <record id="product_oil_mustard" model="product.template">
         <field name="name">Mustard Oil 1L</field>
         <field name="name_bn">সরিষার তেল ১ লিটার</field>
         <field name="list_price">180.00</field>
         <field name="standard_price">150.00</field>
         <field name="type">product</field>
         <field name="is_published" eval="True"/>
         <field name="is_new_arrival" eval="True"/>
         <field name="rating_avg">4.2</field>
         <field name="review_count">15</field>
       </record>

       <record id="product_lentils_red" model="product.template">
         <field name="name">Red Lentils 500g</field>
         <field name="name_bn">মসুর ডাল ৫০০ গ্রাম</field>
         <field name="list_price">120.00</field>
         <field name="standard_price">100.00</field>
         <field name="type">product</field>
         <field name="is_published" eval="True"/>
         <field name="is_bestseller" eval="True"/>
         <field name="rating_avg">4.7</field>
         <field name="review_count">42</field>
       </record>
     </data>
   </odoo>
   ```

4. Test product API endpoints with filtering
   ```bash
   # List products with pagination
   curl -s "http://localhost:8069/api/v1/products?limit=5&offset=0" | jq .

   # Search by name
   curl -s "http://localhost:8069/api/v1/products?search=rice" | jq .data

   # Filter by category
   curl -s "http://localhost:8069/api/v1/products?category_id=1&sort=price_asc" | jq .

   # Get product by slug
   curl -s "http://localhost:8069/api/v1/products/premium-basmati-rice-1kg-1" | jq .data.name

   # Get product with Bangla response
   curl -s "http://localhost:8069/api/v1/products/1" \
     -H "Accept-Language: bn" | jq .data.name

   # Featured products
   curl -s "http://localhost:8069/api/v1/products/featured?limit=4" | jq '.data | length'

   # Price range filter
   curl -s "http://localhost:8069/api/v1/products?min_price=100&max_price=200" | jq .
   ```

5. Verify caching behavior
   ```bash
   # First request (cache miss)
   time curl -s "http://localhost:8069/api/v1/products?limit=10" > /dev/null

   # Second request (cache hit - should be faster)
   time curl -s "http://localhost:8069/api/v1/products?limit=10" > /dev/null

   # Check Redis DB1 for cached keys
   redis-cli -n 1 KEYS "product:*"
   redis-cli -n 1 TTL "product:list:10:0::::::::newest:en"
   ```

**Technologies Used:**
- Odoo ORM with search domains and pagination
- Redis DB1 caching (1h TTL for product listings)
- Slug-based URL routing with ID extraction
- Bangla field support (name_bn, description_sale_bn)
- Multi-field search (name, SKU, description)

**Dependencies:**
- Milestone 3.1 completed (base controller, rate limiter, auth)
- Product models with e-commerce fields installed

**Success Criteria:**
- Product listing API returns paginated results with limit/offset
- Search by name, SKU, and description works correctly
- Category and brand filtering functional
- Price range, featured, new arrival, bestseller filters work
- Product detail by slug returns variants, SEO data, related products
- Bangla product names returned when Accept-Language: bn sent
- Redis DB1 cache hit produces <200ms response time
- Rate limiting headers present (X-RateLimit-Limit, X-RateLimit-Remaining)

**Validation Steps:**
```bash
# Comprehensive endpoint test
curl -s "http://localhost:8069/api/v1/products?limit=5" | jq '.pagination'
curl -s "http://localhost:8069/api/v1/products?search=rice&category_id=1" | jq '.data | length'
curl -s "http://localhost:8069/api/v1/products/1" | jq '.data.variants'
curl -s "http://localhost:8069/api/v1/products/featured" -H "Accept-Language: bn" | jq '.data[0].name'

# Verify cache keys in Redis
redis-cli -n 1 KEYS "product:*"
redis-cli -n 1 INFO stats | grep keyspace
```

**Troubleshooting Tips:**
- If empty results, verify `is_published = True` on products
- If slug lookup fails, ensure URL format matches `{slug}-{id}` pattern
- If Bangla names not showing, check `name_bn` field is populated and Accept-Language header sent
- If search returns too many results, check domain operator precedence ('|' for OR)
- If cache stale after product update, verify cache invalidation mixin is inherited
- If serialization errors, use hasattr() to check optional field existence

---

### Milestone 3.3: Product API Caching with Redis

**Objective:** Implement dedicated Redis DB1 caching layer for product API responses with 1-hour TTL, standardized cache key naming convention (product:{id}), automatic cache invalidation on product updates, 90%+ cache hit rate target, and sub-200ms cached response times.

**Time Estimate:** 4 hours

**Tasks:**

1. Create Redis cache configuration model

   ```python
   # models/redis_config.py
   # -*- coding: utf-8 -*-
   import redis
   import logging
   from odoo import models, fields, api

   _logger = logging.getLogger(__name__)


   class RedisConfig(models.Model):
       _name = 'redis.config'
       _description = 'Redis Cache Configuration'

       name = fields.Char('Configuration Name', required=True)
       host = fields.Char('Redis Host', default='localhost', required=True)
       port = fields.Integer('Redis Port', default=6379, required=True)
       db = fields.Integer('Database Number', default=1, required=True,
                           help='DB1=API cache, DB3=Rate limits, DB4=OTP, DB5=Cart sessions')
       password = fields.Char('Password')
       max_connections = fields.Integer('Max Connections', default=50)
       socket_timeout = fields.Integer('Socket Timeout (sec)', default=5)
       is_active = fields.Boolean('Active', default=True)
       default_expiry = fields.Integer('Default TTL (sec)', default=3600,
                                       help='Default cache expiry: 3600s = 1 hour')

       cache_stats_enabled = fields.Boolean('Enable Statistics', default=True)
       cache_hit_count = fields.Integer('Cache Hits', readonly=True)
       cache_miss_count = fields.Integer('Cache Misses', readonly=True)
       cache_hit_rate = fields.Float('Hit Rate %', compute='_compute_hit_rate')

       @api.depends('cache_hit_count', 'cache_miss_count')
       def _compute_hit_rate(self):
           for rec in self:
               total = rec.cache_hit_count + rec.cache_miss_count
               rec.cache_hit_rate = (rec.cache_hit_count / total * 100) if total else 0.0

       def get_redis_client(self):
           """Get Redis client for this configuration"""
           self.ensure_one()
           try:
               client = redis.Redis(
                   host=self.host, port=self.port, db=self.db,
                   password=self.password or None,
                   decode_responses=True, socket_timeout=self.socket_timeout,
                   max_connections=self.max_connections
               )
               client.ping()
               return client
           except Exception as e:
               _logger.error(f"Redis connection error ({self.name}): {str(e)}")
               return None

       def clear_all_cache(self):
           """Clear all cache keys in this database"""
           self.ensure_one()
           client = self.get_redis_client()
           if client:
               client.flushdb()
               self.write({'cache_hit_count': 0, 'cache_miss_count': 0})
               _logger.info(f"Cache cleared for {self.name}")
               return True
           return False

       def get_cache_info(self):
           """Get live cache statistics from Redis"""
           self.ensure_one()
           client = self.get_redis_client()
           if not client:
               return {}
           info = client.info('stats')
           memory = client.info('memory')
           return {
               'keys_count': client.dbsize(),
               'memory_used': memory.get('used_memory_human'),
               'memory_peak': memory.get('used_memory_peak_human'),
               'hits': info.get('keyspace_hits', 0),
               'misses': info.get('keyspace_misses', 0),
               'connected_clients': info.get('connected_clients', 0),
           }
   ```

2. Create cache invalidation mixin for Odoo models

   ```python
   # models/cache_mixin.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import models, api

   _logger = logging.getLogger(__name__)


   class CacheInvalidationMixin(models.AbstractModel):
       _name = 'cache.invalidation.mixin'
       _description = 'Cache Invalidation Mixin'

       def _get_redis_client(self, db=1):
           """Get Redis DB1 client for cache operations"""
           try:
               return self.env['ir.config_parameter'].sudo()._get_redis_client(db=db)
           except Exception:
               return None

       def _invalidate_cache_pattern(self, pattern, db=1):
           """Delete all Redis keys matching pattern"""
           client = self._get_redis_client(db=db)
           if not client:
               return
           try:
               cursor = 0
               deleted = 0
               while True:
                   cursor, keys = client.scan(cursor, match=pattern, count=100)
                   if keys:
                       client.delete(*keys)
                       deleted += len(keys)
                   if cursor == 0:
                       break
               if deleted:
                   _logger.info(f"Invalidated {deleted} cache keys: {pattern}")
           except Exception as e:
               _logger.error(f"Cache invalidation error: {str(e)}")

       @api.model_create_multi
       def create(self, vals_list):
           records = super().create(vals_list)
           self._invalidate_related_cache(records)
           return records

       def write(self, vals):
           result = super().write(vals)
           self._invalidate_related_cache(self)
           return result

       def unlink(self):
           self._invalidate_related_cache(self)
           return super().unlink()

       def _invalidate_related_cache(self, records):
           """Override in concrete models to define cache patterns to invalidate"""
           pass
   ```

3. Create cache key naming convention documentation and constants

   ```python
   # controllers/api/v1/cache_keys.py
   # -*- coding: utf-8 -*-
   """
   Cache Key Naming Convention for Redis DB1

   Format: {entity}:{scope}:{identifiers}:{locale}

   Examples:
       product:detail:42:en          Single product, English
       product:detail:42:bn          Single product, Bangla
       product:list:20:0:...:en      Product listing with params
       product:featured:8:en         Featured products
       product:new_arrivals:8:en     New arrivals
       product:bestsellers:8:bn      Bestsellers, Bangla
       category:list:...:en          Category listing
       category:tree:en              Full category tree
       category:detail:5:True:en     Single category with products
       brand:list:en                 All brands
       search:query_hash:en          Search results
       search:autocomplete:rice:en   Autocomplete suggestions

   TTL Configuration:
       product:detail:*      -> 3600s  (1 hour)
       product:list:*        -> 3600s  (1 hour)
       product:featured:*    -> 3600s  (1 hour)
       category:*            -> 86400s (24 hours)
       brand:*               -> 86400s (24 hours)
       search:*              -> 1800s  (30 minutes)
   """

   CACHE_TTL = {
       'product_detail': 3600,       # 1 hour
       'product_list': 3600,         # 1 hour
       'product_featured': 3600,     # 1 hour
       'product_new_arrivals': 3600, # 1 hour
       'product_bestsellers': 3600,  # 1 hour
       'category_list': 86400,       # 24 hours
       'category_tree': 86400,       # 24 hours
       'category_detail': 86400,     # 24 hours
       'brand_list': 86400,          # 24 hours
       'search_results': 1800,       # 30 minutes
       'search_autocomplete': 1800,  # 30 minutes
   }
   ```

4. Create cache management API controller (admin only)

   ```python
   # controllers/api/v1/cache.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController
   from .auth import require_auth

   _logger = logging.getLogger(__name__)


   class CacheAPI(BaseAPIController):
       """Cache management API (admin only)"""

       @http.route('/api/v1/cache/info', type='http', auth='user',
                   methods=['GET'], csrf=False)
       @require_auth
       def cache_info(self, **kwargs):
           """Get Redis DB1 cache statistics"""
           try:
               if not request.env.user.has_group('base.group_system'):
                   return self._error_response('FORBIDDEN', 'forbidden', 403)

               client = self._get_redis_client(db=1)
               if not client:
                   return self._error_response('SERVICE_UNAVAILABLE',
                       'Redis DB1 not available', 503)

               info = client.info('stats')
               memory = client.info('memory')
               hits = info.get('keyspace_hits', 0)
               misses = info.get('keyspace_misses', 0)
               total = hits + misses
               hit_rate = round((hits / total * 100), 2) if total else 0.0

               return self._json_response(data={
                   'database': 'DB1 (API Cache)',
                   'keys_count': client.dbsize(),
                   'memory_used': memory.get('used_memory_human'),
                   'memory_peak': memory.get('used_memory_peak_human'),
                   'hits': hits,
                   'misses': misses,
                   'hit_rate_percent': hit_rate,
                   'target_hit_rate': '90%+',
                   'status': 'HEALTHY' if hit_rate >= 90 else 'BELOW_TARGET',
                   'connected_clients': info.get('connected_clients', 0),
                   'uptime_days': info.get('uptime_in_days', 0),
               })
           except Exception as e:
               _logger.error(f"Cache info error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/cache/clear', type='json', auth='user',
                   methods=['POST'], csrf=False)
       @require_auth
       def clear_cache(self, **kwargs):
           """Clear cache by pattern (admin only)"""
           try:
               if not request.env.user.has_group('base.group_system'):
                   return self._error_response('FORBIDDEN', 'forbidden', 403)

               data = request.jsonrequest
               pattern = data.get('pattern', '*')
               self._clear_cache(pattern, db=1)

               return self._json_response(
                   message=f'Cache cleared for pattern: {pattern}')
           except Exception as e:
               _logger.error(f"Clear cache error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

5. Create cache warming script

   ```python
   # scripts/warm_cache.py
   #!/usr/bin/env python3
   """
   Cache warming script for Redis DB1.
   Run after deployment or cache flush to pre-populate common queries.
   Target: 90%+ hit rate after warming.
   """
   import requests
   import time
   import logging

   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)

   API_BASE = 'http://localhost:8069/api/v1'

   WARM_ENDPOINTS = [
       '/products/featured?limit=8',
       '/products/new-arrivals?limit=8',
       '/products/bestsellers?limit=8',
       '/products?limit=20&offset=0',
       '/products?limit=20&offset=20',
       '/products?limit=20&offset=40',
       '/categories',
       '/categories/tree',
       '/brands',
   ]

   # Also warm Bangla variants
   WARM_ENDPOINTS_BN = [
       '/products/featured?limit=8',
       '/products/new-arrivals?limit=8',
       '/products?limit=20&offset=0',
   ]


   def warm_cache():
       logger.info("Starting cache warming (Redis DB1)...")
       success = 0
       failed = 0

       for endpoint in WARM_ENDPOINTS:
           try:
               r = requests.get(f"{API_BASE}{endpoint}", timeout=10)
               if r.status_code == 200:
                   logger.info(f"  OK: {endpoint} ({r.elapsed.total_seconds():.3f}s)")
                   success += 1
               else:
                   logger.warning(f"  FAIL: {endpoint} (HTTP {r.status_code})")
                   failed += 1
               time.sleep(0.3)
           except Exception as e:
               logger.error(f"  ERROR: {endpoint} - {e}")
               failed += 1

       for endpoint in WARM_ENDPOINTS_BN:
           try:
               r = requests.get(f"{API_BASE}{endpoint}",
                               headers={'Accept-Language': 'bn'}, timeout=10)
               if r.status_code == 200:
                   logger.info(f"  OK (bn): {endpoint}")
                   success += 1
               time.sleep(0.3)
           except Exception as e:
               logger.error(f"  ERROR (bn): {endpoint} - {e}")
               failed += 1

       logger.info(f"Cache warming complete: {success} success, {failed} failed")


   if __name__ == '__main__':
       warm_cache()
   ```

6. Create cache benchmark script

   ```bash
   #!/bin/bash
   # scripts/benchmark_cache.sh
   # Benchmark API response times: cold cache vs warm cache
   API_URL="http://localhost:8069/api/v1/products/featured?limit=8"

   echo "=== Cache Performance Benchmark ==="
   echo ""
   echo "Clearing Redis DB1 cache..."
   redis-cli -n 1 FLUSHDB

   echo ""
   echo "Request 1 (COLD cache - DB query):"
   time curl -s "$API_URL" -o /dev/null -w "  HTTP %{http_code}, %{time_total}s total\n"

   echo ""
   echo "Request 2 (WARM cache - Redis hit):"
   time curl -s "$API_URL" -o /dev/null -w "  HTTP %{http_code}, %{time_total}s total\n"

   echo ""
   echo "Request 3 (WARM cache - confirmation):"
   time curl -s "$API_URL" -o /dev/null -w "  HTTP %{http_code}, %{time_total}s total\n"

   echo ""
   echo "Redis DB1 key count:"
   redis-cli -n 1 DBSIZE

   echo ""
   echo "Cache hit stats:"
   redis-cli -n 1 INFO stats | grep keyspace
   echo ""
   echo "Target: Warm cache response < 200ms"
   ```

7. Add cache configuration to Odoo admin views

   ```xml
   <!-- views/redis_config_views.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data>
       <record id="view_redis_config_form" model="ir.ui.view">
         <field name="name">redis.config.form</field>
         <field name="model">redis.config</field>
         <field name="arch" type="xml">
           <form>
             <header>
               <button name="clear_all_cache" string="Flush Cache"
                       type="object" class="btn-danger"
                       confirm="This will delete ALL cached data. Continue?"/>
             </header>
             <sheet>
               <group>
                 <group string="Connection">
                   <field name="name"/>
                   <field name="host"/>
                   <field name="port"/>
                   <field name="db"/>
                   <field name="is_active"/>
                 </group>
                 <group string="Settings">
                   <field name="default_expiry"/>
                   <field name="max_connections"/>
                   <field name="socket_timeout"/>
                 </group>
               </group>
               <group string="Cache Statistics">
                 <group>
                   <field name="cache_hit_count"/>
                   <field name="cache_miss_count"/>
                 </group>
                 <group>
                   <field name="cache_hit_rate" widget="progressbar"/>
                 </group>
               </group>
             </sheet>
           </form>
         </field>
       </record>

       <record id="action_redis_config" model="ir.actions.act_window">
         <field name="name">Redis Cache Config</field>
         <field name="res_model">redis.config</field>
         <field name="view_mode">tree,form</field>
       </record>

       <menuitem id="menu_redis_config"
                 name="Cache Configuration"
                 parent="menu_ecommerce_config"
                 action="action_redis_config"
                 sequence="10"/>
     </data>
   </odoo>
   ```

8. Update models __init__.py

   ```python
   # models/__init__.py
   from . import ir_config_parameter
   from . import redis_config
   from . import cache_mixin
   from . import product_template
   from . import product_product
   from . import product_category
   from . import product_brand
   from . import sale_order
   from . import res_partner
   from . import product_review
   from . import customer_wishlist
   ```

**Technologies Used:**

- Redis 7.x DB1 for API response caching
- Python redis library with connection pooling
- Odoo ORM hooks (create/write/unlink) for automatic cache invalidation
- SCAN-based key deletion (safer than KEYS for production)
- Cache warming scripts for deployment

**Dependencies:**

- Milestone 3.1 completed (base controller with Redis helpers)
- Milestone 3.2 completed (product API endpoints)
- Redis server running with DB1 available

**Success Criteria:**

- Redis DB1 caching reduces API response time by 80%+ (cold ~500ms, warm <200ms)
- Cache keys follow naming convention: `product:{scope}:{id}:{locale}`
- Cache invalidation triggers automatically on product create/update/delete
- Cache hit rate above 90% after warming script runs
- Cache management API accessible to admins
- Memory usage monitored via cache info endpoint
- Bangla and English responses cached separately

**Validation Steps:**

```bash
# Run benchmark
chmod +x scripts/benchmark_cache.sh
./scripts/benchmark_cache.sh

# Verify cache keys follow naming convention
redis-cli -n 1 KEYS "product:*"
redis-cli -n 1 KEYS "category:*"

# Test cache invalidation: update a product, then verify key deleted
curl -s "http://localhost:8069/api/v1/products/1" > /dev/null
redis-cli -n 1 KEYS "product:detail:1:*"
# (Update product in Odoo admin)
redis-cli -n 1 KEYS "product:detail:1:*"
# Should return empty

# Run cache warming
python scripts/warm_cache.py

# Check hit rate
redis-cli -n 1 INFO stats | grep keyspace_hits
redis-cli -n 1 INFO stats | grep keyspace_misses

# Admin cache info API
curl -s http://localhost:8069/api/v1/cache/info \
  -H "Authorization: Bearer <admin_token>" | jq .data.hit_rate_percent
```

**Troubleshooting Tips:**

- If cache not invalidating, verify model inherits `cache.invalidation.mixin` and overrides `_invalidate_related_cache`
- If Redis memory full, check `maxmemory` config and set eviction policy: `redis-cli CONFIG SET maxmemory-policy allkeys-lru`
- If SCAN-based deletion slow, reduce pattern scope (avoid `*:*:*` patterns)
- If hit rate below 90%, run warming script and check if TTLs are too short
- If warm cache response > 200ms, check network latency between Odoo and Redis
- Monitor Redis with `redis-cli -n 1 MONITOR` for live debugging

---

### Milestone 3.4: Category & Brand API

**Objective:** Create API endpoints for product categories (GET /api/v1/categories with hierarchical tree) and brands (GET /api/v1/brands) with product counts, 24-hour cache TTL in Redis DB1, and Bangla name support.

**Time Estimate:** 3 hours

**Tasks:**

1. Create categories API controller with hierarchical tree

   ```python
   # controllers/api/v1/categories.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController, get_locale
   from .rate_limiter import rate_limit
   from .cache_keys import CACHE_TTL

   _logger = logging.getLogger(__name__)


   class CategoriesAPI(BaseAPIController):
       """Categories API - GET /api/v1/categories"""

       def _serialize_category(self, category, include_children=False,
                               include_products=False):
           locale = get_locale()
           name = category.name
           if locale == 'bn' and hasattr(category, 'name_bn') and category.name_bn:
               name = category.name_bn

           data = {
               'id': category.id,
               'name': name,
               'name_en': category.name,
               'complete_name': category.complete_name,
               'parent_id': category.parent_id.id if category.parent_id else None,
               'parent_name': category.parent_id.name if category.parent_id else None,
               'product_count': category.product_count,
               'image_url': f'/web/image/product.category/{category.id}/image'
                            if hasattr(category, 'image') and category.image else None,
               'description': getattr(category, 'description', '') or '',
           }

           if include_children and category.child_id:
               data['children'] = [
                   self._serialize_category(child, include_children=True)
                   for child in category.child_id.filtered(
                       lambda c: getattr(c, 'is_published', True))
               ]

           if include_products:
               products = request.env['product.template'].sudo().search([
                   ('categ_id', '=', category.id),
                   ('is_published', '=', True),
               ], limit=10, order='rating_avg desc')

               from .products import ProductsAPI
               api = ProductsAPI()
               data['sample_products'] = [
                   api._serialize_product(p) for p in products
               ]

           return data

       @http.route('/api/v1/categories', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def list_categories(self, **kwargs):
           """
           List all categories (flat list, root level by default).

           Query params:
             - parent_id: int - filter by parent (omit for root categories)
             - include_empty: true/false - include zero-product categories
           """
           try:
               parent_id = kwargs.get('parent_id')
               include_empty = kwargs.get('include_empty', 'false') == 'true'

               cache_key = self._get_cache_key('category:list',
                   parent_id or 'root', include_empty, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached, message='categories_retrieved')

               domain = []
               if parent_id:
                   domain.append(('parent_id', '=', int(parent_id)))
               else:
                   domain.append(('parent_id', '=', False))

               if not include_empty:
                   domain.append(('product_count', '>', 0))

               categories = request.env['product.category'].sudo().search(
                   domain, order='name')
               data = [self._serialize_category(c) for c in categories]

               self._set_to_cache(cache_key, data, expiry=CACHE_TTL['category_list'])
               return self._json_response(data=data, message='categories_retrieved')
           except Exception as e:
               _logger.error(f"Categories list error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/categories/tree', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_category_tree(self, **kwargs):
           """Get complete hierarchical category tree"""
           try:
               cache_key = self._get_cache_key('category:tree', get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached, message='categories_retrieved')

               root = request.env['product.category'].sudo().search([
                   ('parent_id', '=', False),
                   ('product_count', '>', 0),
               ], order='name')

               tree = [self._serialize_category(c, include_children=True)
                       for c in root]

               self._set_to_cache(cache_key, tree, expiry=CACHE_TTL['category_tree'])
               return self._json_response(data=tree, message='categories_retrieved')
           except Exception as e:
               _logger.error(f"Category tree error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/categories/<int:category_id>', type='http',
                   auth='public', methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_category(self, category_id, **kwargs):
           """Get single category with children and sample products"""
           try:
               include_products = kwargs.get('include_products', 'true') == 'true'
               cache_key = self._get_cache_key('category:detail',
                   category_id, include_products, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached, message='categories_retrieved')

               cat = request.env['product.category'].sudo().browse(category_id)
               if not cat.exists():
                   return self._error_response('NOT_FOUND', 'not_found', 404)

               data = self._serialize_category(cat, include_children=True,
                                               include_products=include_products)

               self._set_to_cache(cache_key, data, expiry=CACHE_TTL['category_detail'])
               return self._json_response(data=data, message='categories_retrieved')
           except Exception as e:
               _logger.error(f"Category detail error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/categories/<int:category_id>/products', type='http',
                   auth='public', methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_category_products(self, category_id, **kwargs):
           """Get paginated products in a category (includes subcategories)"""
           try:
               limit = min(int(kwargs.get('limit', 20)), 100)
               offset = max(int(kwargs.get('offset', 0)), 0)

               cache_key = self._get_cache_key('category:products',
                   category_id, limit, offset, get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(
                       data=cached['data'], pagination=cached['pagination'],
                       message='products_retrieved')

               cat = request.env['product.category'].sudo().browse(category_id)
               if not cat.exists():
                   return self._error_response('NOT_FOUND', 'not_found', 404)

               domain = [
                   ('categ_id', 'child_of', category_id),
                   ('is_published', '=', True),
               ]
               result = self._paginate('product.template', domain,
                                       limit=limit, offset=offset, order='sequence, name')

               from .products import ProductsAPI
               api = ProductsAPI()
               products = [api._serialize_product(p) for p in result['records']]

               cache_data = {'data': products, 'pagination': result['pagination']}
               self._set_to_cache(cache_key, cache_data, expiry=3600)

               return self._json_response(
                   data=products, pagination=result['pagination'],
                   message='products_retrieved')
           except Exception as e:
               _logger.error(f"Category products error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

2. Create brands API endpoints

   ```python
   # Appended to controllers/api/v1/categories.py (same file)

   class BrandsAPI(BaseAPIController):
       """Brands API - GET /api/v1/brands"""

       @http.route('/api/v1/brands', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def list_brands(self, **kwargs):
           """List all published brands with product counts"""
           try:
               cache_key = self._get_cache_key('brand:list', get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached, message='Brands retrieved')

               brands = request.env['product.brand'].sudo().search([
                   ('is_published', '=', True),
                   ('product_count', '>', 0),
               ], order='name')

               locale = get_locale()
               data = []
               for b in brands:
                   name = b.name
                   if locale == 'bn' and hasattr(b, 'name_bn') and b.name_bn:
                       name = b.name_bn
                   data.append({
                       'id': b.id,
                       'name': name,
                       'name_en': b.name,
                       'description': b.description or '',
                       'product_count': b.product_count,
                       'logo_url': f'/web/image/product.brand/{b.id}/logo'
                                   if b.logo else None,
                   })

               self._set_to_cache(cache_key, data, expiry=CACHE_TTL['brand_list'])
               return self._json_response(data=data, message='Brands retrieved')
           except Exception as e:
               _logger.error(f"Brands list error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/brands/<int:brand_id>/products', type='http',
                   auth='public', methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_brand_products(self, brand_id, **kwargs):
           """Get paginated products for a brand"""
           try:
               limit = min(int(kwargs.get('limit', 20)), 100)
               offset = max(int(kwargs.get('offset', 0)), 0)

               brand = request.env['product.brand'].sudo().browse(brand_id)
               if not brand.exists():
                   return self._error_response('NOT_FOUND', 'Brand not found', 404)

               domain = [
                   ('brand_id', '=', brand_id),
                   ('is_published', '=', True),
               ]
               result = self._paginate('product.template', domain,
                                       limit=limit, offset=offset)

               from .products import ProductsAPI
               api = ProductsAPI()
               products = [api._serialize_product(p) for p in result['records']]

               return self._json_response(
                   data=products, pagination=result['pagination'],
                   message='Brand products retrieved')
           except Exception as e:
               _logger.error(f"Brand products error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

3. Create product category model extension with cache invalidation

   ```python
   # models/product_category.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields


   class ProductCategory(models.Model):
       _name = 'product.category'
       _inherit = ['product.category', 'cache.invalidation.mixin']

       description = fields.Text('Description')
       image = fields.Binary('Category Image')
       is_published = fields.Boolean('Published on Website', default=True)
       seo_title = fields.Char('SEO Title')
       seo_description = fields.Text('SEO Description')
       sort_order = fields.Integer('Sort Order', default=10)
       name_bn = fields.Char('Category Name (Bangla)')

       def _invalidate_related_cache(self, records):
           self._invalidate_cache_pattern('category:*')
           self._invalidate_cache_pattern('brand:*')
           self._invalidate_cache_pattern('product:list:*')
   ```

4. Create product brand model

   ```python
   # models/product_brand.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api


   class ProductBrand(models.Model):
       _name = 'product.brand'
       _description = 'Product Brand'
       _inherit = ['cache.invalidation.mixin']
       _order = 'name'

       name = fields.Char('Brand Name', required=True, index=True)
       name_bn = fields.Char('Brand Name (Bangla)')
       description = fields.Text('Description')
       logo = fields.Binary('Brand Logo')
       is_published = fields.Boolean('Published', default=True)
       product_ids = fields.One2many('product.template', 'brand_id', 'Products')
       product_count = fields.Integer('Product Count',
                                      compute='_compute_product_count', store=True)

       @api.depends('product_ids', 'product_ids.is_published')
       def _compute_product_count(self):
           for brand in self:
               brand.product_count = len(
                   brand.product_ids.filtered(lambda p: p.is_published))

       def _invalidate_related_cache(self, records):
           self._invalidate_cache_pattern('brand:*')
           self._invalidate_cache_pattern('product:list:*')
   ```

5. Create demo category data with Bangla names

   ```xml
   <!-- data/demo_categories.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data noupdate="1">
       <record id="categ_groceries" model="product.category">
         <field name="name">Groceries</field>
         <field name="name_bn">মুদি সামগ্রী</field>
         <field name="is_published" eval="True"/>
       </record>
       <record id="categ_rice_grains" model="product.category">
         <field name="name">Rice &amp; Grains</field>
         <field name="name_bn">চাল ও শস্য</field>
         <field name="parent_id" ref="categ_groceries"/>
         <field name="is_published" eval="True"/>
       </record>
       <record id="categ_cooking_oils" model="product.category">
         <field name="name">Cooking Oils</field>
         <field name="name_bn">রান্নার তেল</field>
         <field name="parent_id" ref="categ_groceries"/>
         <field name="is_published" eval="True"/>
       </record>
       <record id="categ_pulses" model="product.category">
         <field name="name">Pulses &amp; Lentils</field>
         <field name="name_bn">ডাল ও শুটকি</field>
         <field name="parent_id" ref="categ_groceries"/>
         <field name="is_published" eval="True"/>
       </record>
     </data>
   </odoo>
   ```

6. Test category and brand API endpoints

   ```bash
   # Category tree (hierarchical)
   curl -s "http://localhost:8069/api/v1/categories/tree" | jq '.data[0]'

   # Category tree in Bangla
   curl -s "http://localhost:8069/api/v1/categories/tree" \
     -H "Accept-Language: bn" | jq '.data[0].name'

   # Category products with pagination
   curl -s "http://localhost:8069/api/v1/categories/1/products?limit=5" | jq '.pagination'

   # Brands list
   curl -s "http://localhost:8069/api/v1/brands" | jq '.data | length'

   # Verify 24h TTL on category cache
   redis-cli -n 1 TTL "category:tree:en"
   # Should return ~86400
   ```

**Technologies Used:**

- Odoo hierarchical models (parent_id, child_of domain operator)
- Recursive tree serialization for nested categories
- Redis DB1 with 24-hour TTL for category/brand data
- Bangla name fields (name_bn) on categories and brands

**Dependencies:**

- Milestones 3.1-3.3 completed
- Product catalog and caching functional

**Success Criteria:**

- Category tree API returns full hierarchical structure with children
- Category products endpoint returns paginated results including subcategories
- Brand listing shows only published brands with product_count > 0
- 24-hour cache TTL applied to category and brand endpoints
- Bangla category/brand names returned with Accept-Language: bn
- Cache invalidation fires on category/brand create/update/delete
- Product counts are accurate and update on product changes

**Validation Steps:**

```bash
# Test hierarchy depth
curl -s "http://localhost:8069/api/v1/categories/tree" | jq '.data[0].children'

# Verify product count accuracy
curl -s "http://localhost:8069/api/v1/categories/1" | jq '.data.product_count'

# Test cache TTL
redis-cli -n 1 TTL "category:tree:en"
redis-cli -n 1 TTL "brand:list:en"

# Test cache invalidation
redis-cli -n 1 KEYS "category:*"
# (Add new category in Odoo admin)
redis-cli -n 1 KEYS "category:*"
```

**Troubleshooting Tips:**

- If tree structure broken, check parent_id relationships in database
- If product_count wrong, recompute stored field: `env['product.brand']._compute_product_count()`
- If child_of domain fails, verify category hierarchy is not circular
- If 24h TTL not applied, check CACHE_TTL dict values in cache_keys.py
- If Bangla names missing, verify name_bn field populated on category records

---

### Milestone 3.5: Shopping Cart API

**Objective:** Implement shopping cart API supporting GET/POST/PUT/DELETE on /api/v1/cart, guest cart with session tokens stored in Redis DB5 (7-day TTL), stock validation before adding items, and cart-to-order conversion flow.

**Time Estimate:** 5 hours

**Tasks:**

1. Create shopping cart Odoo model

   ```python
   # models/shopping_cart.py
   # -*- coding: utf-8 -*-
   import uuid
   from datetime import timedelta
   from odoo import models, fields, api
   from odoo.exceptions import ValidationError

   _logger = __import__('logging').getLogger(__name__)


   class ShoppingCart(models.Model):
       _name = 'shopping.cart'
       _description = 'Shopping Cart'
       _order = 'write_date desc'

       session_token = fields.Char('Session Token', index=True,
                                   help='Guest cart identifier stored in Redis DB5')
       customer_id = fields.Many2one('res.partner', 'Customer',
                                     ondelete='cascade', index=True)
       cart_line_ids = fields.One2many('shopping.cart.line', 'cart_id', 'Cart Lines')
       total_quantity = fields.Integer('Total Qty', compute='_compute_totals', store=True)
       subtotal = fields.Float('Subtotal', compute='_compute_totals', store=True)
       tax_amount = fields.Float('Tax', compute='_compute_totals', store=True)
       total_amount = fields.Float('Total', compute='_compute_totals', store=True)
       currency_id = fields.Many2one('res.currency', 'Currency',
                                     default=lambda self: self.env.company.currency_id)
       state = fields.Selection([
           ('active', 'Active'),
           ('abandoned', 'Abandoned'),
           ('converted', 'Converted to Order'),
       ], default='active', index=True)
       last_activity = fields.Datetime('Last Activity', default=fields.Datetime.now)

       @api.depends('cart_line_ids.quantity', 'cart_line_ids.price_subtotal')
       def _compute_totals(self):
           for cart in self:
               cart.total_quantity = sum(cart.cart_line_ids.mapped('quantity'))
               cart.subtotal = sum(cart.cart_line_ids.mapped('price_subtotal'))
               cart.tax_amount = sum(cart.cart_line_ids.mapped('price_tax'))
               cart.total_amount = cart.subtotal + cart.tax_amount

       @api.model
       def get_or_create_cart(self, session_token=None, customer_id=None):
           """Get existing active cart or create new one"""
           domain = [('state', '=', 'active')]
           if customer_id:
               domain.append(('customer_id', '=', customer_id))
           elif session_token:
               domain.append(('session_token', '=', session_token))
           else:
               raise ValidationError('Either session_token or customer_id required')

           cart = self.search(domain, limit=1)
           if not cart:
               vals = {'state': 'active'}
               if customer_id:
                   vals['customer_id'] = customer_id
               if session_token:
                   vals['session_token'] = session_token
               cart = self.create(vals)
           return cart

       def add_product(self, product_id, quantity=1):
           """Add product to cart with stock validation"""
           self.ensure_one()
           product = self.env['product.product'].sudo().browse(product_id)
           if not product.exists():
               raise ValidationError('Product not found')

           # Stock validation
           if product.qty_available < quantity:
               raise ValidationError(
                   f'Insufficient stock. Available: {product.qty_available}')

           existing = self.cart_line_ids.filtered(
               lambda l: l.product_id.id == product_id)
           if existing:
               new_qty = existing.quantity + quantity
               if product.qty_available < new_qty:
                   raise ValidationError(
                       f'Cannot add {quantity} more. Stock: {product.qty_available}, '
                       f'In cart: {existing.quantity}')
               existing.quantity = new_qty
           else:
               self.env['shopping.cart.line'].create({
                   'cart_id': self.id,
                   'product_id': product_id,
                   'quantity': quantity,
                   'price_unit': product.list_price,
               })

           self.last_activity = fields.Datetime.now()
           return self

       def update_line(self, line_id, quantity):
           """Update cart line quantity with stock check"""
           self.ensure_one()
           line = self.cart_line_ids.filtered(lambda l: l.id == line_id)
           if not line:
               raise ValidationError('Cart line not found')

           if quantity <= 0:
               line.unlink()
           else:
               if line.product_id.qty_available < quantity:
                   raise ValidationError(
                       f'Insufficient stock. Available: {line.product_id.qty_available}')
               line.quantity = quantity

           self.last_activity = fields.Datetime.now()
           return self

       def remove_line(self, line_id):
           """Remove a line from cart"""
           self.ensure_one()
           line = self.cart_line_ids.filtered(lambda l: l.id == line_id)
           if line:
               line.unlink()
           self.last_activity = fields.Datetime.now()
           return self

       def clear_cart(self):
           """Remove all lines"""
           self.ensure_one()
           self.cart_line_ids.unlink()
           return self

       @api.model
       def _cron_mark_abandoned_carts(self):
           """Scheduled action: mark inactive carts as abandoned after 24h"""
           cutoff = fields.Datetime.now() - timedelta(hours=24)
           abandoned = self.search([
               ('state', '=', 'active'),
               ('last_activity', '<', cutoff),
           ])
           abandoned.write({'state': 'abandoned'})
           _logger.info(f"Marked {len(abandoned)} carts as abandoned")


   class ShoppingCartLine(models.Model):
       _name = 'shopping.cart.line'
       _description = 'Shopping Cart Line'
       _order = 'id desc'

       cart_id = fields.Many2one('shopping.cart', 'Cart', required=True,
                                 ondelete='cascade', index=True)
       product_id = fields.Many2one('product.product', 'Product', required=True,
                                    ondelete='cascade')
       quantity = fields.Float('Quantity', default=1.0)
       price_unit = fields.Float('Unit Price', required=True)
       discount = fields.Float('Discount %', default=0.0)
       price_subtotal = fields.Float('Subtotal', compute='_compute_amount', store=True)
       price_tax = fields.Float('Tax', compute='_compute_amount', store=True)
       price_total = fields.Float('Total', compute='_compute_amount', store=True)

       @api.depends('quantity', 'price_unit', 'discount')
       def _compute_amount(self):
           for line in self:
               price = line.price_unit * (1 - (line.discount or 0.0) / 100.0)
               line.price_subtotal = price * line.quantity
               line.price_tax = 0.0  # Computed at checkout with proper tax rules
               line.price_total = line.price_subtotal + line.price_tax

       @api.constrains('quantity')
       def _check_quantity(self):
           for line in self:
               if line.quantity <= 0:
                   raise ValidationError('Quantity must be greater than zero')
   ```

2. Create cart API controller with Redis DB5 guest sessions

   ```python
   # controllers/api/v1/cart.py
   # -*- coding: utf-8 -*-
   import uuid
   import logging
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController
   from .rate_limiter import rate_limit
   from .csrf_middleware import csrf_protect

   _logger = logging.getLogger(__name__)

   GUEST_CART_TTL = 7 * 24 * 3600  # 7 days in seconds


   class CartAPI(BaseAPIController):
       """Shopping Cart API - /api/v1/cart"""

       def _get_cart_context(self):
           """
           Determine cart owner: authenticated user or guest session.
           Guest sessions stored in Redis DB5 with 7-day TTL.
           Returns: (identifier_dict, cart_type)
           """
           user = request.env.user
           if user and user.id != request.env.ref('base.public_user').id:
               return {'customer_id': user.partner_id.id}, 'user'

           # Guest: read or create session token
           token = request.httprequest.headers.get('X-Cart-Session')
           if not token:
               token = request.httprequest.cookies.get('cart_session')

           if token:
               # Verify token exists in Redis DB5
               redis_client = self._get_redis_client(db=5)
               if redis_client and redis_client.exists(f"cart_session:{token}"):
                   redis_client.expire(f"cart_session:{token}", GUEST_CART_TTL)
                   return {'session_token': token}, 'guest'

           # New guest session
           token = str(uuid.uuid4())
           redis_client = self._get_redis_client(db=5)
           if redis_client:
               redis_client.setex(f"cart_session:{token}", GUEST_CART_TTL, 'active')

           return {'session_token': token}, 'guest'

       def _serialize_cart(self, cart):
           """Serialize cart for API response"""
           return {
               'id': cart.id,
               'total_quantity': cart.total_quantity,
               'subtotal': cart.subtotal,
               'tax_amount': cart.tax_amount,
               'total_amount': cart.total_amount,
               'currency': cart.currency_id.name,
               'state': cart.state,
               'items': [
                   {
                       'id': line.id,
                       'product_id': line.product_id.id,
                       'product_name': line.product_id.name,
                       'sku': line.product_id.default_code or '',
                       'quantity': line.quantity,
                       'price_unit': line.price_unit,
                       'discount': line.discount,
                       'subtotal': line.price_subtotal,
                       'in_stock': line.product_id.qty_available >= line.quantity,
                       'available_qty': line.product_id.qty_available,
                       'image_url': f'/web/image/product.product/{line.product_id.id}/image_128',
                   }
                   for line in cart.cart_line_ids
               ],
               'item_count': len(cart.cart_line_ids),
           }

       @http.route('/api/v1/cart', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_cart(self, **kwargs):
           """GET /api/v1/cart - Retrieve current cart"""
           try:
               identifier, cart_type = self._get_cart_context()
               cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   **identifier)

               cart_data = self._serialize_cart(cart)
               cart_data['cart_type'] = cart_type

               response = self._json_response(data=cart_data, message='cart_retrieved')

               if cart_type == 'guest':
                   token = identifier.get('session_token')
                   response.set_cookie('cart_session', token,
                                       max_age=GUEST_CART_TTL, httponly=True,
                                       samesite='Lax')
                   response.headers['X-Cart-Session'] = token

               return response
           except Exception as e:
               _logger.error(f"Get cart error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/cart', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit()
       @csrf_protect
       def add_to_cart(self, **kwargs):
           """
           POST /api/v1/cart - Add product to cart.

           Request body:
             {"product_id": 42, "quantity": 2}
           """
           try:
               data = request.jsonrequest
               product_id = data.get('product_id')
               quantity = data.get('quantity', 1)

               if not product_id:
                   return self._error_response('VALIDATION_ERROR',
                       'product_id is required', 422,
                       [{'field': 'product_id', 'message': 'Required'}])

               identifier, cart_type = self._get_cart_context()
               cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   **identifier)

               cart.add_product(int(product_id), float(quantity))

               return self._json_response(
                   data=self._serialize_cart(cart), message='cart_updated')
           except Exception as e:
               _logger.error(f"Add to cart error: {str(e)}")
               error_msg = str(e)
               if 'Insufficient stock' in error_msg:
                   return self._error_response('VALIDATION_ERROR', error_msg, 422)
               return self._error_response('INTERNAL_ERROR', error_msg, 500)

       @http.route('/api/v1/cart', type='json', auth='public',
                   methods=['PUT'], csrf=False, cors='*')
       @rate_limit()
       @csrf_protect
       def update_cart(self, **kwargs):
           """
           PUT /api/v1/cart - Update cart line quantity.

           Request body:
             {"line_id": 5, "quantity": 3}
           """
           try:
               data = request.jsonrequest
               line_id = data.get('line_id')
               quantity = data.get('quantity')

               if not line_id or quantity is None:
                   return self._error_response('VALIDATION_ERROR',
                       'line_id and quantity required', 422)

               identifier, _ = self._get_cart_context()
               cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   **identifier)
               cart.update_line(int(line_id), float(quantity))

               return self._json_response(
                   data=self._serialize_cart(cart), message='cart_updated')
           except Exception as e:
               _logger.error(f"Update cart error: {str(e)}")
               error_msg = str(e)
               if 'Insufficient stock' in error_msg:
                   return self._error_response('VALIDATION_ERROR', error_msg, 422)
               return self._error_response('INTERNAL_ERROR', error_msg, 500)

       @http.route('/api/v1/cart', type='json', auth='public',
                   methods=['DELETE'], csrf=False, cors='*')
       @rate_limit()
       @csrf_protect
       def delete_from_cart(self, **kwargs):
           """
           DELETE /api/v1/cart - Remove line or clear entire cart.

           Request body:
             {"line_id": 5}       # Remove specific line
             {"clear": true}      # Clear entire cart
           """
           try:
               data = request.jsonrequest
               identifier, _ = self._get_cart_context()
               cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   **identifier)

               if data.get('clear'):
                   cart.clear_cart()
               elif data.get('line_id'):
                   cart.remove_line(int(data['line_id']))
               else:
                   return self._error_response('VALIDATION_ERROR',
                       'Provide line_id or clear=true', 422)

               return self._json_response(
                   data=self._serialize_cart(cart), message='cart_updated')
           except Exception as e:
               _logger.error(f"Delete cart error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/cart/merge', type='json', auth='user',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit()
       def merge_guest_cart(self, **kwargs):
           """
           Merge guest cart into authenticated user cart after login.

           Request body:
             {"guest_session_token": "uuid-here"}
           """
           try:
               data = request.jsonrequest
               guest_token = data.get('guest_session_token')
               if not guest_token:
                   return self._error_response('VALIDATION_ERROR',
                       'guest_session_token required', 422)

               user = request.env.user
               user_cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   customer_id=user.partner_id.id)

               guest_cart = request.env['shopping.cart'].sudo().search([
                   ('session_token', '=', guest_token),
                   ('state', '=', 'active'),
               ], limit=1)

               if guest_cart and guest_cart.cart_line_ids:
                   for line in guest_cart.cart_line_ids:
                       try:
                           user_cart.add_product(line.product_id.id, line.quantity)
                       except Exception:
                           pass  # Skip if stock insufficient
                   guest_cart.write({'state': 'converted'})

                   # Clean Redis DB5 session
                   redis_client = self._get_redis_client(db=5)
                   if redis_client:
                       redis_client.delete(f"cart_session:{guest_token}")

               return self._json_response(
                   data=self._serialize_cart(user_cart),
                   message='Guest cart merged successfully')
           except Exception as e:
               _logger.error(f"Cart merge error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

3. Add security rules for cart models

   ```csv
   # security/ir.model.access.csv (append these lines)
   access_shopping_cart_public,shopping.cart.public,model_shopping_cart,base.group_public,1,1,1,1
   access_shopping_cart_line_public,shopping.cart.line.public,model_shopping_cart_line,base.group_public,1,1,1,1
   ```

4. Create abandoned cart cron job

   ```xml
   <!-- data/cron_data.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data noupdate="1">
       <record id="ir_cron_mark_abandoned_carts" model="ir.cron">
         <field name="name">Mark Abandoned Carts (24h inactive)</field>
         <field name="model_id" ref="model_shopping_cart"/>
         <field name="state">code</field>
         <field name="code">model._cron_mark_abandoned_carts()</field>
         <field name="interval_number">1</field>
         <field name="interval_type">hours</field>
         <field name="numbercall">-1</field>
         <field name="active" eval="True"/>
       </record>
     </data>
   </odoo>
   ```

5. Create shopping cart backend views

   ```xml
   <!-- views/shopping_cart_views.xml -->
   <?xml version="1.0" encoding="utf-8"?>
   <odoo>
     <data>
       <record id="view_shopping_cart_tree" model="ir.ui.view">
         <field name="name">shopping.cart.tree</field>
         <field name="model">shopping.cart</field>
         <field name="arch" type="xml">
           <tree>
             <field name="customer_id"/>
             <field name="session_token"/>
             <field name="total_quantity"/>
             <field name="total_amount" sum="Total"/>
             <field name="state"/>
             <field name="last_activity"/>
           </tree>
         </field>
       </record>

       <record id="view_shopping_cart_form" model="ir.ui.view">
         <field name="name">shopping.cart.form</field>
         <field name="model">shopping.cart</field>
         <field name="arch" type="xml">
           <form>
             <sheet>
               <group>
                 <group>
                   <field name="customer_id"/>
                   <field name="session_token"/>
                   <field name="state"/>
                 </group>
                 <group>
                   <field name="total_quantity"/>
                   <field name="subtotal"/>
                   <field name="tax_amount"/>
                   <field name="total_amount"/>
                   <field name="last_activity"/>
                 </group>
               </group>
               <notebook>
                 <page string="Cart Items">
                   <field name="cart_line_ids">
                     <tree editable="bottom">
                       <field name="product_id"/>
                       <field name="quantity"/>
                       <field name="price_unit"/>
                       <field name="discount"/>
                       <field name="price_subtotal"/>
                     </tree>
                   </field>
                 </page>
               </notebook>
             </sheet>
           </form>
         </field>
       </record>

       <record id="action_shopping_cart" model="ir.actions.act_window">
         <field name="name">Shopping Carts</field>
         <field name="res_model">shopping.cart</field>
         <field name="view_mode">tree,form</field>
       </record>

       <menuitem id="menu_shopping_cart" name="Shopping Carts"
                 parent="menu_ecommerce_root"
                 action="action_shopping_cart" sequence="40"/>
     </data>
   </odoo>
   ```

6. Test cart API complete workflow

   ```bash
   # 1. Get empty cart (guest)
   curl -s "http://localhost:8069/api/v1/cart" -c cookies.txt | jq '.data.item_count'

   # 2. Add product to cart
   curl -s -X POST "http://localhost:8069/api/v1/cart" -b cookies.txt \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"product_id":1,"quantity":2}}' | jq '.data.total_quantity'

   # 3. Update quantity
   curl -s -X PUT "http://localhost:8069/api/v1/cart" -b cookies.txt \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"line_id":1,"quantity":5}}' | jq '.data.subtotal'

   # 4. Remove item
   curl -s -X DELETE "http://localhost:8069/api/v1/cart" -b cookies.txt \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"line_id":1}}' | jq '.data.item_count'

   # 5. Verify Redis DB5 guest session
   redis-cli -n 5 KEYS "cart_session:*"
   redis-cli -n 5 TTL "cart_session:<token>"
   # Should return ~604800 (7 days)

   # 6. Test stock validation (add more than available)
   curl -s -X POST "http://localhost:8069/api/v1/cart" -b cookies.txt \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"product_id":1,"quantity":99999}}' | jq '.error'
   ```

**Technologies Used:**

- Odoo ORM models with computed fields and constraints
- Redis DB5 for guest cart session tokens (7-day TTL)
- UUID for secure session token generation
- Cookie-based session persistence for guests
- CSRF protection on state-changing operations (POST/PUT/DELETE)
- Stock validation against product.qty_available

**Dependencies:**

- Milestones 3.1-3.4 completed
- Product models functional with qty_available

**Success Criteria:**

- GET /api/v1/cart returns current cart with items and totals
- POST /api/v1/cart adds product with stock validation
- PUT /api/v1/cart updates line quantity with stock check
- DELETE /api/v1/cart removes specific line or clears cart
- Guest cart sessions stored in Redis DB5 with 7-day TTL
- Cart merge endpoint transfers guest cart to user after login
- Abandoned cart cron marks inactive carts after 24 hours
- Stock validation prevents adding unavailable quantities

**Validation Steps:**

```bash
# Full cart workflow test
curl -s "http://localhost:8069/api/v1/cart" -c cookies.txt | jq .
curl -s -X POST "http://localhost:8069/api/v1/cart" -b cookies.txt \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","params":{"product_id":1,"quantity":2}}'
curl -s "http://localhost:8069/api/v1/cart" -b cookies.txt | jq '.data.total_amount'

# Verify Redis DB5 sessions
redis-cli -n 5 KEYS "cart_session:*"
```

**Troubleshooting Tips:**

- If cart not persisting for guests, check cookie `cart_session` is being set and sent back
- If stock validation not working, verify `qty_available` is computed correctly on product
- If cart merge fails, ensure guest cart state is 'active' and has lines
- If Redis DB5 sessions expire early, check TTL is set to 604800 (7 days)
- If CSRF errors on POST/PUT/DELETE, obtain token from GET /api/v1/auth/csrf-token first
- If cart totals wrong, check computed field dependencies on cart_line_ids

---

### Milestone 3.6: Checkout & Order Creation API

**Objective:** Implement POST /api/v1/checkout for order creation with address validation, delivery zone calculation (Inside Dhaka BDT 60, Outside Dhaka BDT 120), duplicate order detection, coupon code application, VAT/AIT calculation, and Odoo sale.order integration.

**Time Estimate:** 5 hours

**Tasks:**

1. Create checkout API controller

   ```python
   # controllers/api/v1/checkout.py
   # -*- coding: utf-8 -*-
   import hashlib
   import logging
   from datetime import datetime, timedelta
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController
   from .rate_limiter import rate_limit
   from .csrf_middleware import csrf_protect
   from .auth import require_auth

   _logger = logging.getLogger(__name__)

   # Delivery zone pricing (BDT)
   DELIVERY_ZONES = {
       'inside_dhaka': {
           'label': 'Inside Dhaka',
           'label_bn': 'ঢাকার ভিতরে',
           'cost': 60.00,
           'estimated_days': '1-2',
           'districts': [
               'Dhaka', 'Gazipur', 'Narayanganj', 'Manikganj',
               'Munshiganj', 'Narsingdi',
           ],
       },
       'outside_dhaka': {
           'label': 'Outside Dhaka',
           'label_bn': 'ঢাকার বাইরে',
           'cost': 120.00,
           'estimated_days': '3-5',
           'districts': [],  # Everything not in inside_dhaka
       },
   }

   # VAT/AIT rates
   VAT_RATE = 0.075    # 7.5% VAT
   AIT_RATE = 0.0      # 0% AIT for B2C (configurable)


   class CheckoutAPI(BaseAPIController):
       """Checkout & Order Creation API - POST /api/v1/checkout"""

       def _determine_delivery_zone(self, district):
           """Determine delivery zone based on district name"""
           district_lower = (district or '').strip().lower()
           inside_districts = [d.lower() for d in
                               DELIVERY_ZONES['inside_dhaka']['districts']]
           if district_lower in inside_districts:
               return 'inside_dhaka'
           return 'outside_dhaka'

       def _calculate_delivery_cost(self, zone_key):
           """Get delivery cost for zone"""
           zone = DELIVERY_ZONES.get(zone_key, DELIVERY_ZONES['outside_dhaka'])
           return zone['cost']

       def _generate_order_fingerprint(self, customer_id, cart_id):
           """Generate fingerprint for duplicate detection (within 5 minutes)"""
           raw = f"{customer_id}:{cart_id}:{datetime.utcnow().strftime('%Y%m%d%H%M')}"
           return hashlib.md5(raw.encode()).hexdigest()[:16]

       def _apply_coupon(self, coupon_code, subtotal):
           """Validate and apply coupon code, return discount amount"""
           if not coupon_code:
               return 0.0, None

           coupon = request.env['sale.coupon'].sudo().search([
               ('code', '=', coupon_code.strip().upper()),
               ('state', '=', 'active'),
               ('expiry_date', '>=', datetime.utcnow().date()),
           ], limit=1)

           if not coupon:
               return 0.0, 'Invalid or expired coupon code'

           if coupon.min_order_amount and subtotal < coupon.min_order_amount:
               return 0.0, f'Minimum order BDT {coupon.min_order_amount} required'

           if coupon.discount_type == 'percentage':
               discount = subtotal * (coupon.discount_value / 100.0)
               if coupon.max_discount_amount:
                   discount = min(discount, coupon.max_discount_amount)
           else:
               discount = coupon.discount_value

           return discount, None

       def _calculate_taxes(self, subtotal, delivery_cost, discount):
           """Calculate VAT and AIT"""
           taxable = subtotal - discount
           vat = round(taxable * VAT_RATE, 2)
           ait = round(taxable * AIT_RATE, 2)
           return vat, ait

       @http.route('/api/v1/checkout/delivery-zones', type='http',
                   auth='public', methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def get_delivery_zones(self, **kwargs):
           """GET /api/v1/checkout/delivery-zones - List available delivery zones"""
           try:
               from .base import get_locale
               locale = get_locale()
               zones = []
               for key, zone in DELIVERY_ZONES.items():
                   zones.append({
                       'zone_key': key,
                       'label': zone['label_bn'] if locale == 'bn' else zone['label'],
                       'cost': zone['cost'],
                       'currency': 'BDT',
                       'estimated_days': zone['estimated_days'],
                   })
               return self._json_response(data=zones,
                   message='Delivery zones retrieved')
           except Exception as e:
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/checkout/calculate', type='json',
                   auth='public', methods=['POST'], csrf=False, cors='*')
       @rate_limit()
       def calculate_totals(self, **kwargs):
           """
           POST /api/v1/checkout/calculate - Preview order totals before placing.

           Request body:
             {
               "district": "Dhaka",
               "coupon_code": "SAVE10"
             }
           """
           try:
               data = request.jsonrequest

               # Get current cart
               from .cart import CartAPI
               cart_api = CartAPI()
               identifier, _ = cart_api._get_cart_context()
               cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   **identifier)

               if not cart.cart_line_ids:
                   return self._error_response('VALIDATION_ERROR',
                       'Cart is empty', 422)

               subtotal = cart.subtotal
               district = data.get('district', '')
               coupon_code = data.get('coupon_code', '')

               zone_key = self._determine_delivery_zone(district)
               delivery_cost = self._calculate_delivery_cost(zone_key)
               discount, coupon_error = self._apply_coupon(coupon_code, subtotal)
               vat, ait = self._calculate_taxes(subtotal, delivery_cost, discount)

               total = subtotal - discount + delivery_cost + vat + ait

               return self._json_response(data={
                   'subtotal': subtotal,
                   'discount': discount,
                   'coupon_applied': coupon_code if discount > 0 else None,
                   'coupon_error': coupon_error,
                   'delivery_zone': zone_key,
                   'delivery_cost': delivery_cost,
                   'vat': vat,
                   'vat_rate': f'{VAT_RATE * 100}%',
                   'ait': ait,
                   'ait_rate': f'{AIT_RATE * 100}%',
                   'total': round(total, 2),
                   'currency': 'BDT',
                   'item_count': len(cart.cart_line_ids),
               })
           except Exception as e:
               _logger.error(f"Calculate totals error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/checkout', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit(max_requests=10, window=60)
       @csrf_protect
       def create_order(self, **kwargs):
           """
           POST /api/v1/checkout - Place order from current cart.

           Request body:
             {
               "shipping_address": {
                 "name": "Customer Name",
                 "phone": "+8801712345678",
                 "street": "123 Main Road",
                 "street2": "Apt 4B",
                 "city": "Dhaka",
                 "district": "Dhaka",
                 "zip": "1205",
                 "country_code": "BD"
               },
               "billing_same_as_shipping": true,
               "payment_method": "cod",
               "coupon_code": "SAVE10",
               "notes": "Please call before delivery"
             }
           """
           try:
               data = request.jsonrequest

               # Validate required fields
               shipping = data.get('shipping_address', {})
               errors = []
               for field in ['name', 'phone', 'street', 'city', 'district']:
                   if not shipping.get(field):
                       errors.append({'field': f'shipping_address.{field}',
                                      'message': f'{field} is required'})
               if errors:
                   return self._error_response('VALIDATION_ERROR',
                       'validation_error', 422, errors)

               # Validate phone format
               phone = shipping.get('phone', '')
               if not phone.startswith('+880') and not phone.startswith('01'):
                   errors.append({'field': 'shipping_address.phone',
                                  'message': 'Valid BD phone number required'})
               if errors:
                   return self._error_response('VALIDATION_ERROR',
                       'validation_error', 422, errors)

               # Get cart
               from .cart import CartAPI
               cart_api = CartAPI()
               identifier, cart_type = cart_api._get_cart_context()
               cart = request.env['shopping.cart'].sudo().get_or_create_cart(
                   **identifier)

               if not cart.cart_line_ids:
                   return self._error_response('VALIDATION_ERROR',
                       'Cart is empty', 422)

               # Duplicate detection (same cart within 5 min window)
               fingerprint = self._generate_order_fingerprint(
                   cart.customer_id.id or cart.session_token, cart.id)
               redis_client = self._get_redis_client(db=1)
               if redis_client:
                   dup_key = f"order:fingerprint:{fingerprint}"
                   if redis_client.exists(dup_key):
                       return self._error_response('CONFLICT',
                           'Duplicate order detected. Please wait before resubmitting.',
                           409)
                   redis_client.setex(dup_key, 300, '1')  # 5-min window

               # Stock re-validation
               for line in cart.cart_line_ids:
                   if line.product_id.qty_available < line.quantity:
                       return self._error_response('VALIDATION_ERROR',
                           f'{line.product_id.name} has insufficient stock. '
                           f'Available: {line.product_id.qty_available}', 422)

               # Calculate totals
               subtotal = cart.subtotal
               district = shipping.get('district', '')
               coupon_code = data.get('coupon_code', '')
               zone_key = self._determine_delivery_zone(district)
               delivery_cost = self._calculate_delivery_cost(zone_key)
               discount, coupon_error = self._apply_coupon(coupon_code, subtotal)
               if coupon_error:
                   return self._error_response('VALIDATION_ERROR', coupon_error, 422)

               vat, ait = self._calculate_taxes(subtotal, delivery_cost, discount)
               total = round(subtotal - discount + delivery_cost + vat + ait, 2)

               # Find or create partner for shipping address
               partner_vals = {
                   'name': shipping['name'],
                   'phone': shipping['phone'],
                   'street': shipping['street'],
                   'street2': shipping.get('street2', ''),
                   'city': shipping['city'],
                   'zip': shipping.get('zip', ''),
                   'customer_rank': 1,
               }

               partner = None
               if cart.customer_id:
                   partner = cart.customer_id
                   partner.sudo().write(partner_vals)
               else:
                   partner = request.env['res.partner'].sudo().search([
                       ('phone', '=', shipping['phone'])
                   ], limit=1)
                   if not partner:
                       partner = request.env['res.partner'].sudo().create(
                           partner_vals)

               # Create Odoo sale.order
               order_vals = {
                   'partner_id': partner.id,
                   'partner_shipping_id': partner.id,
                   'partner_invoice_id': partner.id,
                   'date_order': datetime.utcnow(),
                   'note': data.get('notes', ''),
                   'order_line': [],
               }

               # Add product lines
               for line in cart.cart_line_ids:
                   order_vals['order_line'].append((0, 0, {
                       'product_id': line.product_id.id,
                       'product_uom_qty': line.quantity,
                       'price_unit': line.price_unit,
                       'discount': line.discount,
                   }))

               # Add delivery charge as order line
               delivery_product = request.env['ir.config_parameter'].sudo().get_param(
                   'sd.delivery.product_id')
               if delivery_product:
                   order_vals['order_line'].append((0, 0, {
                       'product_id': int(delivery_product),
                       'product_uom_qty': 1,
                       'price_unit': delivery_cost,
                       'name': f'Delivery ({DELIVERY_ZONES[zone_key]["label"]})',
                   }))

               sale_order = request.env['sale.order'].sudo().create(order_vals)

               # Mark cart as converted
               cart.write({'state': 'converted'})

               # Clean guest session from Redis DB5
               if cart_type == 'guest' and cart.session_token:
                   r = self._get_redis_client(db=5)
                   if r:
                       r.delete(f"cart_session:{cart.session_token}")

               return self._json_response(
                   data={
                       'order_id': sale_order.id,
                       'order_name': sale_order.name,
                       'status': 'confirmed',
                       'subtotal': subtotal,
                       'discount': discount,
                       'coupon_code': coupon_code if discount > 0 else None,
                       'delivery_zone': zone_key,
                       'delivery_cost': delivery_cost,
                       'vat': vat,
                       'ait': ait,
                       'total': total,
                       'currency': 'BDT',
                       'payment_method': data.get('payment_method', 'cod'),
                       'shipping_address': shipping,
                       'estimated_delivery': DELIVERY_ZONES[zone_key]['estimated_days'] + ' days',
                   },
                   status=201,
                   message='order_placed'
               )
           except Exception as e:
               _logger.error(f"Checkout error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/checkout/validate-coupon', type='json',
                   auth='public', methods=['POST'], csrf=False, cors='*')
       @rate_limit()
       def validate_coupon(self, **kwargs):
           """
           POST /api/v1/checkout/validate-coupon - Check coupon validity.

           Request body:
             {"coupon_code": "SAVE10", "subtotal": 500.00}
           """
           try:
               data = request.jsonrequest
               code = data.get('coupon_code', '')
               subtotal = float(data.get('subtotal', 0))

               discount, error = self._apply_coupon(code, subtotal)

               if error:
                   return self._json_response(data={
                       'valid': False, 'error': error, 'discount': 0})

               return self._json_response(data={
                   'valid': True, 'discount': discount,
                   'coupon_code': code.strip().upper()})
           except Exception as e:
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

2. Create sale.order extension model for e-commerce fields

   ```python
   # models/sale_order.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields


   class SaleOrder(models.Model):
       _inherit = 'sale.order'

       delivery_zone = fields.Selection([
           ('inside_dhaka', 'Inside Dhaka'),
           ('outside_dhaka', 'Outside Dhaka'),
       ], string='Delivery Zone')
       delivery_cost = fields.Float('Delivery Cost')
       coupon_code = fields.Char('Coupon Code')
       coupon_discount = fields.Float('Coupon Discount')
       payment_method = fields.Selection([
           ('cod', 'Cash on Delivery'),
           ('bkash', 'bKash'),
           ('nagad', 'Nagad'),
           ('card', 'Card Payment'),
           ('bank', 'Bank Transfer'),
       ], string='Payment Method', default='cod')
       order_source = fields.Selection([
           ('website', 'Website'),
           ('app', 'Mobile App'),
           ('manual', 'Manual Entry'),
       ], string='Order Source', default='website')
       customer_notes = fields.Text('Customer Notes')
       estimated_delivery = fields.Char('Estimated Delivery')
       courier_provider = fields.Selection([
           ('pathao', 'Pathao Courier'),
           ('redx', 'RedX'),
           ('own', 'Own Delivery'),
       ], string='Courier Provider')
       courier_tracking_id = fields.Char('Courier Tracking ID')
   ```

3. Create coupon model (if not using Odoo built-in)

   ```python
   # models/sale_coupon.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields


   class SaleCoupon(models.Model):
       _name = 'sale.coupon'
       _description = 'Sale Coupon'
       _order = 'code'

       code = fields.Char('Coupon Code', required=True, index=True)
       name = fields.Char('Description')
       discount_type = fields.Selection([
           ('percentage', 'Percentage'),
           ('fixed', 'Fixed Amount'),
       ], required=True, default='percentage')
       discount_value = fields.Float('Discount Value', required=True)
       max_discount_amount = fields.Float('Max Discount (BDT)',
           help='Cap for percentage discounts')
       min_order_amount = fields.Float('Min Order Amount (BDT)')
       expiry_date = fields.Date('Expiry Date')
       usage_limit = fields.Integer('Usage Limit', default=0,
           help='0 = unlimited')
       usage_count = fields.Integer('Times Used', readonly=True, default=0)
       state = fields.Selection([
           ('active', 'Active'),
           ('expired', 'Expired'),
           ('exhausted', 'Exhausted'),
       ], default='active')
   ```

4. Test checkout flow end-to-end

   ```bash
   # 1. Get delivery zones
   curl -s "http://localhost:8069/api/v1/checkout/delivery-zones" | jq '.data'

   # 2. Calculate totals preview
   curl -s -X POST "http://localhost:8069/api/v1/checkout/calculate" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"district":"Dhaka","coupon_code":"SAVE10"}}' | jq .

   # 3. Validate coupon
   curl -s -X POST "http://localhost:8069/api/v1/checkout/validate-coupon" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"coupon_code":"SAVE10","subtotal":500}}' | jq .

   # 4. Place order
   curl -s -X POST "http://localhost:8069/api/v1/checkout" -b cookies.txt \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{
       "shipping_address": {
         "name": "Test Customer",
         "phone": "+8801712345678",
         "street": "123 Main Road",
         "city": "Dhaka",
         "district": "Dhaka",
         "zip": "1205"
       },
       "payment_method": "cod",
       "coupon_code": "",
       "notes": "Ring doorbell"
     }}' | jq '.data.order_name'

   # 5. Verify sale.order created in Odoo
   # Check Odoo admin: Sales > Orders
   ```

5. Test delivery zone calculation

   ```bash
   # Inside Dhaka = BDT 60
   curl -s -X POST "http://localhost:8069/api/v1/checkout/calculate" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"district":"Dhaka"}}' | jq '.data.delivery_cost'
   # Expected: 60.0

   # Outside Dhaka = BDT 120
   curl -s -X POST "http://localhost:8069/api/v1/checkout/calculate" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"district":"Chittagong"}}' | jq '.data.delivery_cost'
   # Expected: 120.0
   ```

6. Test duplicate order detection

   ```bash
   # Place same order twice rapidly
   ORDER_DATA='{"jsonrpc":"2.0","params":{"shipping_address":{"name":"Test","phone":"+8801712345678","street":"123","city":"Dhaka","district":"Dhaka"},"payment_method":"cod"}}'

   curl -s -X POST "http://localhost:8069/api/v1/checkout" -b cookies.txt \
     -H "Content-Type: application/json" -d "$ORDER_DATA" | jq '.data.order_name'

   # Second attempt within 5 minutes should return 409 CONFLICT
   curl -s -X POST "http://localhost:8069/api/v1/checkout" -b cookies.txt \
     -H "Content-Type: application/json" -d "$ORDER_DATA" | jq '.error'
   ```

**Technologies Used:**

- Odoo sale.order ORM integration
- Redis DB1 for duplicate order fingerprinting (5-min window)
- District-based delivery zone calculation
- Coupon code validation and discount application
- VAT/AIT tax calculation

**Dependencies:**

- Milestones 3.1-3.5 completed (cart must be functional)
- sale.order model available in Odoo

**Success Criteria:**

- POST /api/v1/checkout creates Odoo sale.order from cart
- Delivery zone correctly determined: Inside Dhaka BDT 60, Outside BDT 120
- Duplicate order detection prevents same order within 5 minutes
- Coupon codes validated and discounts applied correctly
- VAT/AIT calculated on taxable amount
- Address validation enforces required fields
- Cart marked as 'converted' after successful order
- Guest session cleaned from Redis DB5 after order

**Validation Steps:**

```bash
# Full checkout flow
curl -s "http://localhost:8069/api/v1/checkout/delivery-zones" | jq .
curl -s -X POST "http://localhost:8069/api/v1/checkout/calculate" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","params":{"district":"Dhaka"}}' | jq .
# Place order and verify in Odoo admin
```

**Troubleshooting Tips:**

- If sale.order not created, check partner_id is valid and order_line format is correct
- If delivery cost wrong, verify district name matches DELIVERY_ZONES list (case-insensitive)
- If coupon not applying, check state='active' and expiry_date >= today
- If duplicate detection too aggressive, increase fingerprint TTL window
- If VAT calculation off, verify VAT_RATE constant and taxable amount formula
- If cart not marked converted, check write permission on shopping.cart model

---

### Milestone 3.7: Customer Account API

**Objective:** Implement customer account management APIs including POST /api/v1/auth/login, /auth/register, /auth/phone-otp (SSL Wireless SMS), and GET/PUT /api/v1/customer/profile, /customer/orders, /customer/addresses, /customer/wishlist.

**Time Estimate:** 4 hours

**Tasks:**

1. Create customer account API controller

   ```python
   # controllers/api/v1/customers.py
   # -*- coding: utf-8 -*-
   import logging
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController, get_locale
   from .rate_limiter import rate_limit
   from .csrf_middleware import csrf_protect
   from .auth import require_auth

   _logger = logging.getLogger(__name__)


   class CustomerAPI(BaseAPIController):
       """Customer Account API - /api/v1/customer/*"""

       def _get_current_partner(self):
           """Get current authenticated user's partner record"""
           payload = getattr(request, 'jwt_payload', None)
           if not payload:
               return None
           user = request.env['res.users'].sudo().browse(payload.get('user_id'))
           if user.exists():
               return user.partner_id
           return None

       @http.route('/api/v1/customer/profile', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       def get_profile(self, **kwargs):
           """GET /api/v1/customer/profile - Get current user profile"""
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               locale = get_locale()
               data = {
                   'id': partner.id,
                   'name': partner.name,
                   'email': partner.email or '',
                   'phone': partner.phone or '',
                   'mobile': partner.mobile or '',
                   'street': partner.street or '',
                   'street2': partner.street2 or '',
                   'city': partner.city or '',
                   'zip': partner.zip or '',
                   'country': partner.country_id.name if partner.country_id else 'Bangladesh',
                   'image_url': f'/web/image/res.partner/{partner.id}/image_128'
                                if partner.image_128 else None,
                   'customer_since': partner.create_date.isoformat() if partner.create_date else None,
                   'total_orders': request.env['sale.order'].sudo().search_count([
                       ('partner_id', '=', partner.id),
                       ('state', 'in', ['sale', 'done']),
                   ]),
               }

               return self._json_response(data=data, message='Profile retrieved')
           except Exception as e:
               _logger.error(f"Get profile error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/profile', type='json', auth='public',
                   methods=['PUT'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       @csrf_protect
       def update_profile(self, **kwargs):
           """
           PUT /api/v1/customer/profile - Update user profile.

           Request body:
             {
               "name": "Updated Name",
               "phone": "+8801712345678",
               "street": "456 New Road",
               "city": "Dhaka"
             }
           """
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               data = request.jsonrequest
               allowed_fields = [
                   'name', 'phone', 'mobile', 'street', 'street2',
                   'city', 'zip',
               ]
               update_vals = {}
               for field in allowed_fields:
                   if field in data:
                       update_vals[field] = data[field]

               if update_vals:
                   partner.sudo().write(update_vals)

               return self._json_response(
                   message='Profile updated successfully')
           except Exception as e:
               _logger.error(f"Update profile error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/orders', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       def get_orders(self, **kwargs):
           """
           GET /api/v1/customer/orders - Get order history.

           Query params:
             - limit: int (default 10)
             - offset: int (default 0)
             - status: draft|sale|done|cancel
           """
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               limit = min(int(kwargs.get('limit', 10)), 50)
               offset = max(int(kwargs.get('offset', 0)), 0)
               status = kwargs.get('status')

               domain = [('partner_id', '=', partner.id)]
               if status:
                   domain.append(('state', '=', status))

               result = self._paginate('sale.order', domain,
                   limit=limit, offset=offset, order='date_order desc')

               orders = []
               for order in result['records']:
                   orders.append({
                       'id': order.id,
                       'name': order.name,
                       'date': order.date_order.isoformat() if order.date_order else None,
                       'status': order.state,
                       'total': order.amount_total,
                       'currency': order.currency_id.name,
                       'item_count': len(order.order_line),
                       'payment_method': getattr(order, 'payment_method', 'cod'),
                       'delivery_zone': getattr(order, 'delivery_zone', ''),
                       'tracking_id': getattr(order, 'courier_tracking_id', ''),
                   })

               return self._json_response(
                   data=orders, pagination=result['pagination'],
                   message='Orders retrieved')
           except Exception as e:
               _logger.error(f"Get orders error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/addresses', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       def get_addresses(self, **kwargs):
           """GET /api/v1/customer/addresses - Get saved addresses"""
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               # Main address + child delivery addresses
               addresses = []
               all_partners = [partner] + list(
                   partner.child_ids.filtered(lambda c: c.type == 'delivery'))

               for addr in all_partners:
                   addresses.append({
                       'id': addr.id,
                       'name': addr.name,
                       'phone': addr.phone or '',
                       'street': addr.street or '',
                       'street2': addr.street2 or '',
                       'city': addr.city or '',
                       'zip': addr.zip or '',
                       'is_default': addr.id == partner.id,
                       'type': 'delivery' if addr.type == 'delivery' else 'primary',
                   })

               return self._json_response(data=addresses,
                   message='Addresses retrieved')
           except Exception as e:
               _logger.error(f"Get addresses error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/addresses', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       @csrf_protect
       def add_address(self, **kwargs):
           """
           POST /api/v1/customer/addresses - Add delivery address.

           Request body:
             {
               "name": "Office Address",
               "phone": "+8801712345678",
               "street": "789 Office Road",
               "city": "Chittagong",
               "zip": "4000"
             }
           """
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               data = request.jsonrequest
               errors = self._validate_required_fields(
                   data, ['name', 'phone', 'street', 'city'])
               if errors:
                   return self._error_response('VALIDATION_ERROR',
                       'validation_error', 422, errors)

               new_addr = request.env['res.partner'].sudo().create({
                   'parent_id': partner.id,
                   'type': 'delivery',
                   'name': data['name'],
                   'phone': data['phone'],
                   'street': data['street'],
                   'street2': data.get('street2', ''),
                   'city': data['city'],
                   'zip': data.get('zip', ''),
               })

               return self._json_response(
                   data={'id': new_addr.id, 'name': new_addr.name},
                   status=201, message='Address added')
           except Exception as e:
               _logger.error(f"Add address error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/addresses/<int:address_id>',
                   type='json', auth='public', methods=['DELETE'],
                   csrf=False, cors='*')
       @rate_limit()
       @require_auth
       @csrf_protect
       def delete_address(self, address_id, **kwargs):
           """DELETE /api/v1/customer/addresses/<id> - Remove delivery address"""
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               addr = request.env['res.partner'].sudo().browse(address_id)
               if not addr.exists() or addr.parent_id.id != partner.id:
                   return self._error_response('NOT_FOUND', 'not_found', 404)

               if addr.id == partner.id:
                   return self._error_response('FORBIDDEN',
                       'Cannot delete primary address', 403)

               addr.unlink()
               return self._json_response(message='Address deleted')
           except Exception as e:
               _logger.error(f"Delete address error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/wishlist', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       def get_wishlist(self, **kwargs):
           """GET /api/v1/customer/wishlist - Get customer wishlist"""
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               wishlists = request.env['customer.wishlist'].sudo().search([
                   ('customer_id', '=', partner.id),
               ], order='create_date desc')

               from .products import ProductsAPI
               api = ProductsAPI()
               items = []
               for w in wishlists:
                   if w.product_id and w.product_id.is_published:
                       item = api._serialize_product(w.product_id.product_tmpl_id)
                       item['wishlist_id'] = w.id
                       item['added_date'] = w.create_date.isoformat()
                       items.append(item)

               return self._json_response(data=items,
                   message='Wishlist retrieved')
           except Exception as e:
               _logger.error(f"Get wishlist error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/wishlist', type='json', auth='public',
                   methods=['POST'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       @csrf_protect
       def add_to_wishlist(self, **kwargs):
           """
           POST /api/v1/customer/wishlist - Add product to wishlist.

           Request body:
             {"product_id": 42}
           """
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               data = request.jsonrequest
               product_id = data.get('product_id')
               if not product_id:
                   return self._error_response('VALIDATION_ERROR',
                       'product_id required', 422)

               # Check duplicate
               existing = request.env['customer.wishlist'].sudo().search([
                   ('customer_id', '=', partner.id),
                   ('product_id', '=', int(product_id)),
               ], limit=1)

               if existing:
                   return self._error_response('CONFLICT',
                       'Product already in wishlist', 409)

               wishlist = request.env['customer.wishlist'].sudo().create({
                   'customer_id': partner.id,
                   'product_id': int(product_id),
               })

               return self._json_response(
                   data={'wishlist_id': wishlist.id},
                   status=201, message='Added to wishlist')
           except Exception as e:
               _logger.error(f"Add wishlist error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/customer/wishlist/<int:wishlist_id>',
                   type='json', auth='public', methods=['DELETE'],
                   csrf=False, cors='*')
       @rate_limit()
       @require_auth
       @csrf_protect
       def remove_from_wishlist(self, wishlist_id, **kwargs):
           """DELETE /api/v1/customer/wishlist/<id> - Remove from wishlist"""
           try:
               partner = self._get_current_partner()
               if not partner:
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               item = request.env['customer.wishlist'].sudo().browse(wishlist_id)
               if not item.exists() or item.customer_id.id != partner.id:
                   return self._error_response('NOT_FOUND', 'not_found', 404)

               item.unlink()
               return self._json_response(message='Removed from wishlist')
           except Exception as e:
               _logger.error(f"Remove wishlist error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

2. Create customer wishlist model

   ```python
   # models/customer_wishlist.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields, api
   from odoo.exceptions import ValidationError


   class CustomerWishlist(models.Model):
       _name = 'customer.wishlist'
       _description = 'Customer Wishlist'
       _order = 'create_date desc'
       _sql_constraints = [
           ('unique_customer_product', 'UNIQUE(customer_id, product_id)',
            'Product already in wishlist'),
       ]

       customer_id = fields.Many2one('res.partner', 'Customer',
                                     required=True, ondelete='cascade', index=True)
       product_id = fields.Many2one('product.product', 'Product',
                                    required=True, ondelete='cascade')
       product_tmpl_id = fields.Many2one(
           'product.template', related='product_id.product_tmpl_id',
           string='Product Template', store=True)
   ```

3. Create res.partner extension for customer fields

   ```python
   # models/res_partner.py
   # -*- coding: utf-8 -*-
   from odoo import models, fields


   class ResPartner(models.Model):
       _inherit = 'res.partner'

       wishlist_ids = fields.One2many('customer.wishlist', 'customer_id',
                                      'Wishlist Items')
       wishlist_count = fields.Integer('Wishlist Count',
                                       compute='_compute_wishlist_count')
       preferred_language = fields.Selection([
           ('en', 'English'),
           ('bn', 'Bangla'),
       ], string='Preferred Language', default='en')

       def _compute_wishlist_count(self):
           for partner in self:
               partner.wishlist_count = len(partner.wishlist_ids)
   ```

4. Test customer account endpoints

   ```bash
   # Login first to get token
   TOKEN=$(curl -s -X POST "http://localhost:8069/api/v1/auth/login" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"email":"customer@test.com","password":"test"}}' \
     | jq -r '.data.access_token')

   # Get profile
   curl -s "http://localhost:8069/api/v1/customer/profile" \
     -H "Authorization: Bearer $TOKEN" | jq '.data'

   # Update profile
   curl -s -X PUT "http://localhost:8069/api/v1/customer/profile" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"name":"Updated Name","phone":"+8801712345678"}}'

   # Get order history
   curl -s "http://localhost:8069/api/v1/customer/orders?limit=5" \
     -H "Authorization: Bearer $TOKEN" | jq '.data'

   # Get saved addresses
   curl -s "http://localhost:8069/api/v1/customer/addresses" \
     -H "Authorization: Bearer $TOKEN" | jq '.data'

   # Add delivery address
   curl -s -X POST "http://localhost:8069/api/v1/customer/addresses" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"name":"Office","phone":"+8801799999999","street":"456 Road","city":"Chittagong"}}'

   # Add to wishlist
   curl -s -X POST "http://localhost:8069/api/v1/customer/wishlist" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"product_id":1}}'

   # Get wishlist
   curl -s "http://localhost:8069/api/v1/customer/wishlist" \
     -H "Authorization: Bearer $TOKEN" | jq '.data | length'
   ```

5. Test phone OTP flow (from Milestone 3.1 auth)

   ```bash
   # Request OTP
   curl -s -X POST "http://localhost:8069/api/v1/auth/phone-otp" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"phone":"+8801712345678"}}'

   # Verify OTP (use code from SMS or Redis DB4)
   OTP=$(redis-cli -n 4 GET "otp:+8801712345678")
   curl -s -X POST "http://localhost:8069/api/v1/auth/phone-otp/verify" \
     -H "Content-Type: application/json" \
     -d "{\"jsonrpc\":\"2.0\",\"params\":{\"phone\":\"+8801712345678\",\"otp\":\"$OTP\"}}"
   ```

6. Add security rules for new models

   ```csv
   # security/ir.model.access.csv (append)
   access_customer_wishlist_user,customer.wishlist.user,model_customer_wishlist,base.group_portal,1,1,1,1
   access_sale_coupon_public,sale.coupon.public,model_sale_coupon,base.group_public,1,0,0,0
   ```

**Technologies Used:**

- JWT-authenticated endpoints with require_auth decorator
- Odoo res.partner model with child addresses (type='delivery')
- Customer wishlist with SQL uniqueness constraint
- Phone OTP via SSL Wireless SMS (from Milestone 3.1)
- CSRF protection on all state-changing operations

**Dependencies:**

- Milestone 3.1 completed (auth with Phone OTP)
- Milestone 3.6 completed (sale.order model)
- customer.wishlist model created

**Success Criteria:**

- GET /api/v1/customer/profile returns authenticated user data
- PUT /api/v1/customer/profile updates allowed fields only
- GET /api/v1/customer/orders returns paginated order history
- GET/POST/DELETE /api/v1/customer/addresses manage delivery addresses
- GET/POST/DELETE /api/v1/customer/wishlist manage product wishlist
- Phone OTP flow creates new user if phone number not found
- All endpoints require valid JWT token (401 if missing/expired)
- CSRF token required on POST/PUT/DELETE operations

**Validation Steps:**

```bash
# Verify all endpoints require auth
curl -s "http://localhost:8069/api/v1/customer/profile" | jq '.error.code'
# Should return "UNAUTHORIZED"

# Verify profile returns correct data
curl -s "http://localhost:8069/api/v1/customer/profile" \
  -H "Authorization: Bearer $TOKEN" | jq '.data.email'

# Verify wishlist duplicate prevention
curl -s -X POST "http://localhost:8069/api/v1/customer/wishlist" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","params":{"product_id":1}}' | jq '.error.code'
# Should return "CONFLICT" on second attempt
```

**Troubleshooting Tips:**

- If 401 on all endpoints, verify JWT token is valid and not expired
- If profile returns wrong user, check jwt_payload attachment in require_auth decorator
- If address delete fails, ensure address belongs to current user (parent_id check)
- If wishlist duplicate error, SQL constraint is working correctly
- If Phone OTP not creating user, check res.users creation with portal group
- If order history empty, verify sale.order partner_id matches authenticated user

---

### Milestone 3.8: Order Tracking API

**Objective:** Implement GET /api/v1/orders/<order_id> for order tracking with delivery status from courier integrations (Pathao/Redx), order timeline, and line items with product images.

**Time Estimate:** 3 hours

**Tasks:**

1. Create order tracking API controller

   ```python
   # controllers/api/v1/orders.py
   # -*- coding: utf-8 -*-
   import logging
   import requests as http_requests
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController, get_locale
   from .rate_limiter import rate_limit
   from .auth import require_auth

   _logger = logging.getLogger(__name__)

   # Courier API configurations
   COURIER_CONFIG = {
       'pathao': {
           'base_url': 'https://api-hermes.pathao.com',
           'tracking_endpoint': '/aladdin/api/v1/orders/{tracking_id}/info',
       },
       'redx': {
           'base_url': 'https://openapi.redx.com.bd',
           'tracking_endpoint': '/v1.0.0-beta/parcel/track/{tracking_id}',
       },
   }

   # Order status timeline mapping
   ORDER_STATUS_TIMELINE = {
       'draft': {'label': 'Order Placed', 'label_bn': 'অর্ডার করা হয়েছে', 'step': 1},
       'sent': {'label': 'Order Confirmed', 'label_bn': 'অর্ডার নিশ্চিত', 'step': 2},
       'sale': {'label': 'Processing', 'label_bn': 'প্রক্রিয়াধীন', 'step': 3},
       'shipped': {'label': 'Shipped', 'label_bn': 'পাঠানো হয়েছে', 'step': 4},
       'in_transit': {'label': 'In Transit', 'label_bn': 'পথে আছে', 'step': 5},
       'delivered': {'label': 'Delivered', 'label_bn': 'বিতরণ সম্পন্ন', 'step': 6},
       'done': {'label': 'Completed', 'label_bn': 'সম্পন্ন', 'step': 7},
       'cancel': {'label': 'Cancelled', 'label_bn': 'বাতিল', 'step': -1},
   }


   class OrdersAPI(BaseAPIController):
       """Order Tracking API - GET /api/v1/orders"""

       def _get_courier_status(self, courier_provider, tracking_id):
           """Fetch delivery status from courier API (Pathao or Redx)"""
           if not courier_provider or not tracking_id:
               return None

           config = COURIER_CONFIG.get(courier_provider)
           if not config:
               return None

           try:
               api_token = request.env['ir.config_parameter'].sudo().get_param(
                   f'sd.courier.{courier_provider}.api_token')
               if not api_token:
                   return None

               url = config['base_url'] + config['tracking_endpoint'].format(
                   tracking_id=tracking_id)
               headers = {'Authorization': f'Bearer {api_token}',
                          'Content-Type': 'application/json'}

               resp = http_requests.get(url, headers=headers, timeout=10)
               if resp.status_code == 200:
                   data = resp.json()
                   return {
                       'provider': courier_provider,
                       'tracking_id': tracking_id,
                       'status': data.get('delivery_status', 'unknown'),
                       'current_location': data.get('current_hub', ''),
                       'estimated_delivery': data.get('estimated_delivery', ''),
                       'last_update': data.get('updated_at', ''),
                       'raw': data,
                   }
           except Exception as e:
               _logger.warning(f"Courier API error ({courier_provider}): {str(e)}")

           return None

       def _build_order_timeline(self, order, courier_status):
           """Build order progress timeline"""
           locale = get_locale()
           timeline = []
           current_state = order.state

           # Map Odoo states to timeline
           if courier_status and courier_status.get('status') in ('delivered',):
               current_state = 'delivered'
           elif courier_status and courier_status.get('status') in ('in_transit', 'picked'):
               current_state = 'in_transit'
           elif getattr(order, 'courier_tracking_id', None):
               current_state = 'shipped'

           current_step = ORDER_STATUS_TIMELINE.get(
               current_state, {}).get('step', 1)

           for state_key, info in ORDER_STATUS_TIMELINE.items():
               if state_key == 'cancel' and current_state != 'cancel':
                   continue
               step = info['step']
               timeline.append({
                   'step': step,
                   'status': state_key,
                   'label': info['label_bn'] if locale == 'bn' else info['label'],
                   'completed': step <= current_step and current_state != 'cancel',
                   'current': step == current_step,
               })

           return sorted(timeline, key=lambda x: x['step'])

       @http.route('/api/v1/orders/<int:order_id>', type='http',
                   auth='public', methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       def get_order_detail(self, order_id, **kwargs):
           """
           GET /api/v1/orders/<order_id> - Get detailed order with tracking.

           Returns: order details, line items with images, delivery tracking,
                    and order timeline.
           """
           try:
               payload = getattr(request, 'jwt_payload', {})
               user = request.env['res.users'].sudo().browse(
                   payload.get('user_id'))
               if not user.exists():
                   return self._error_response('UNAUTHORIZED',
                       'unauthorized', 401)

               order = request.env['sale.order'].sudo().browse(order_id)
               if not order.exists():
                   return self._error_response('NOT_FOUND', 'not_found', 404)

               # Verify order belongs to user
               if order.partner_id.id != user.partner_id.id:
                   return self._error_response('FORBIDDEN', 'forbidden', 403)

               # Fetch courier tracking
               courier_provider = getattr(order, 'courier_provider', None)
               tracking_id = getattr(order, 'courier_tracking_id', None)
               courier_status = self._get_courier_status(
                   courier_provider, tracking_id)

               # Build timeline
               timeline = self._build_order_timeline(order, courier_status)

               # Serialize line items with images
               locale = get_locale()
               line_items = []
               for line in order.order_line:
                   product = line.product_id
                   name = product.name
                   if locale == 'bn' and hasattr(product.product_tmpl_id, 'name_bn'):
                       bn_name = product.product_tmpl_id.name_bn
                       if bn_name:
                           name = bn_name

                   line_items.append({
                       'id': line.id,
                       'product_id': product.id,
                       'product_name': name,
                       'sku': product.default_code or '',
                       'quantity': line.product_uom_qty,
                       'price_unit': line.price_unit,
                       'discount': line.discount,
                       'subtotal': line.price_subtotal,
                       'total': line.price_total,
                       'image_url': f'/web/image/product.product/{product.id}/image_128'
                                    if product.image_128 else None,
                   })

               order_data = {
                   'id': order.id,
                   'name': order.name,
                   'date': order.date_order.isoformat() if order.date_order else None,
                   'status': order.state,
                   'subtotal': order.amount_untaxed,
                   'tax': order.amount_tax,
                   'total': order.amount_total,
                   'currency': order.currency_id.name,
                   'payment_method': getattr(order, 'payment_method', 'cod'),
                   'notes': getattr(order, 'customer_notes', '') or order.note or '',
                   'delivery_zone': getattr(order, 'delivery_zone', ''),
                   'delivery_cost': getattr(order, 'delivery_cost', 0),
                   'estimated_delivery': getattr(order, 'estimated_delivery', ''),
                   'shipping_address': {
                       'name': order.partner_shipping_id.name,
                       'phone': order.partner_shipping_id.phone or '',
                       'street': order.partner_shipping_id.street or '',
                       'street2': order.partner_shipping_id.street2 or '',
                       'city': order.partner_shipping_id.city or '',
                       'zip': order.partner_shipping_id.zip or '',
                   },
                   'line_items': line_items,
                   'item_count': len(line_items),
                   'timeline': timeline,
                   'courier': courier_status,
               }

               return self._json_response(data=order_data,
                   message='Order retrieved')
           except Exception as e:
               _logger.error(f"Order detail error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/orders/<int:order_id>/track', type='http',
                   auth='public', methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       @require_auth
       def track_order(self, order_id, **kwargs):
           """GET /api/v1/orders/<order_id>/track - Get live courier tracking"""
           try:
               payload = getattr(request, 'jwt_payload', {})
               user = request.env['res.users'].sudo().browse(
                   payload.get('user_id'))

               order = request.env['sale.order'].sudo().browse(order_id)
               if not order.exists() or order.partner_id.id != user.partner_id.id:
                   return self._error_response('NOT_FOUND', 'not_found', 404)

               courier_provider = getattr(order, 'courier_provider', None)
               tracking_id = getattr(order, 'courier_tracking_id', None)

               if not courier_provider or not tracking_id:
                   return self._json_response(data={
                       'tracking_available': False,
                       'message': 'Tracking not yet available for this order',
                   })

               status = self._get_courier_status(courier_provider, tracking_id)
               if not status:
                   return self._json_response(data={
                       'tracking_available': False,
                       'message': 'Unable to fetch tracking information',
                   })

               return self._json_response(data={
                   'tracking_available': True,
                   'courier': status,
                   'timeline': self._build_order_timeline(order, status),
               })
           except Exception as e:
               _logger.error(f"Track order error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

2. Test order tracking endpoints

   ```bash
   TOKEN="<valid_jwt_token>"

   # Get order detail with timeline and line items
   curl -s "http://localhost:8069/api/v1/orders/1" \
     -H "Authorization: Bearer $TOKEN" | jq '.data.timeline'

   # Get line items with images
   curl -s "http://localhost:8069/api/v1/orders/1" \
     -H "Authorization: Bearer $TOKEN" | jq '.data.line_items[0]'

   # Get live courier tracking
   curl -s "http://localhost:8069/api/v1/orders/1/track" \
     -H "Authorization: Bearer $TOKEN" | jq '.data'

   # Test Bangla order timeline
   curl -s "http://localhost:8069/api/v1/orders/1" \
     -H "Authorization: Bearer $TOKEN" \
     -H "Accept-Language: bn" | jq '.data.timeline[0].label'

   # Verify access control (should fail for other user's order)
   curl -s "http://localhost:8069/api/v1/orders/999" \
     -H "Authorization: Bearer $TOKEN" | jq '.error.code'
   ```

3. Configure courier API credentials

   ```bash
   # Add to Odoo system parameters (Settings > Technical > Parameters)
   # sd.courier.pathao.api_token = <pathao-api-token>
   # sd.courier.redx.api_token = <redx-api-token>
   ```

**Technologies Used:**

- Pathao Courier API (https://api-hermes.pathao.com) for delivery tracking
- RedX API (https://openapi.redx.com.bd) for delivery tracking
- JWT authentication for order ownership verification
- Bangla order timeline labels with Accept-Language header

**Dependencies:**

- Milestones 3.1, 3.6, 3.7 completed
- sale.order with courier fields (from Milestone 3.6)
- Pathao/RedX API credentials configured

**Success Criteria:**

- GET /api/v1/orders/<id> returns full order detail with line items and images
- Order timeline shows progress steps with current status highlighted
- Courier tracking fetched from Pathao/Redx API when tracking_id available
- Bangla timeline labels returned with Accept-Language: bn
- Access control prevents viewing other users' orders (403)
- Graceful handling when courier API unavailable

**Validation Steps:**

```bash
# Order detail with all fields
curl -s "http://localhost:8069/api/v1/orders/1" \
  -H "Authorization: Bearer $TOKEN" | jq '.data | keys'

# Verify line_items have images
curl -s "http://localhost:8069/api/v1/orders/1" \
  -H "Authorization: Bearer $TOKEN" | jq '.data.line_items[0].image_url'

# Verify timeline structure
curl -s "http://localhost:8069/api/v1/orders/1" \
  -H "Authorization: Bearer $TOKEN" | jq '.data.timeline | length'
```

**Troubleshooting Tips:**

- If courier tracking returns null, verify API token and tracking_id are set on the sale.order
- If timeline incorrect, check ORDER_STATUS_TIMELINE mapping against actual Odoo states
- If 403 on valid order, verify partner_id chain: user -> partner -> order.partner_id
- If line item images missing, check product has image_128 binary field populated
- If Pathao/Redx API timeout, increase timeout or add retry logic

---

### Milestone 3.9: Search & Autocomplete API

**Objective:** Implement GET /api/v1/search with PostgreSQL pg_trgm fuzzy search, autocomplete dropdown endpoint, search history tracking, Bangla search support, and sub-500ms response time target.

**Time Estimate:** 3 hours

**Tasks:**

1. Enable PostgreSQL pg_trgm extension

   ```sql
   -- Run in PostgreSQL as superuser
   CREATE EXTENSION IF NOT EXISTS pg_trgm;

   -- Create trigram indexes for fuzzy search
   CREATE INDEX IF NOT EXISTS idx_product_name_trgm
       ON product_template USING gin (name gin_trgm_ops);

   CREATE INDEX IF NOT EXISTS idx_product_name_bn_trgm
       ON product_template USING gin (name_bn gin_trgm_ops)
       WHERE name_bn IS NOT NULL;

   CREATE INDEX IF NOT EXISTS idx_product_description_trgm
       ON product_template USING gin (description_sale gin_trgm_ops)
       WHERE description_sale IS NOT NULL;

   CREATE INDEX IF NOT EXISTS idx_product_default_code_trgm
       ON product_template USING gin (default_code gin_trgm_ops)
       WHERE default_code IS NOT NULL;

   -- Verify extension
   SELECT * FROM pg_extension WHERE extname = 'pg_trgm';
   ```

2. Create search API controller with fuzzy search and autocomplete

   ```python
   # controllers/api/v1/search.py
   # -*- coding: utf-8 -*-
   import hashlib
   import logging
   from odoo import http
   from odoo.http import request
   from .base import BaseAPIController, get_locale
   from .rate_limiter import rate_limit
   from .cache_keys import CACHE_TTL

   _logger = logging.getLogger(__name__)


   class SearchAPI(BaseAPIController):
       """Search & Autocomplete API - GET /api/v1/search"""

       def _fuzzy_search_products(self, query, limit=20, offset=0,
                                  category_id=None, min_price=None,
                                  max_price=None):
           """
           Fuzzy search using PostgreSQL pg_trgm similarity.
           Falls back to ILIKE if pg_trgm unavailable.
           """
           cr = request.env.cr

           # Build WHERE clauses
           where = ["pt.is_published = true"]
           params = []

           if category_id:
               where.append("pt.categ_id = %s")
               params.append(int(category_id))
           if min_price:
               where.append("pt.list_price >= %s")
               params.append(float(min_price))
           if max_price:
               where.append("pt.list_price <= %s")
               params.append(float(max_price))

           where_clause = " AND ".join(where)

           # pg_trgm similarity search
           try:
               sql = f"""
                   SELECT pt.id,
                          GREATEST(
                              similarity(pt.name, %s),
                              COALESCE(similarity(pt.name_bn, %s), 0),
                              COALESCE(similarity(pt.default_code, %s), 0),
                              COALESCE(similarity(pt.description_sale, %s), 0) * 0.5
                          ) AS score
                   FROM product_template pt
                   WHERE {where_clause}
                     AND (
                         similarity(pt.name, %s) > 0.1
                         OR similarity(COALESCE(pt.name_bn, ''), %s) > 0.1
                         OR similarity(COALESCE(pt.default_code, ''), %s) > 0.15
                         OR pt.name ILIKE %s
                         OR COALESCE(pt.name_bn, '') ILIKE %s
                         OR COALESCE(pt.default_code, '') ILIKE %s
                     )
                   ORDER BY score DESC, pt.name ASC
                   LIMIT %s OFFSET %s
               """
               like_pattern = f'%{query}%'
               search_params = params + [
                   query, query, query, query,  # GREATEST
                   query, query, query,          # similarity WHERE
                   like_pattern, like_pattern, like_pattern,  # ILIKE fallback
                   limit, offset
               ]

               cr.execute(sql, search_params)
               results = cr.fetchall()

               # Get total count
               count_sql = f"""
                   SELECT COUNT(*)
                   FROM product_template pt
                   WHERE {where_clause}
                     AND (
                         similarity(pt.name, %s) > 0.1
                         OR similarity(COALESCE(pt.name_bn, ''), %s) > 0.1
                         OR similarity(COALESCE(pt.default_code, ''), %s) > 0.15
                         OR pt.name ILIKE %s
                         OR COALESCE(pt.name_bn, '') ILIKE %s
                         OR COALESCE(pt.default_code, '') ILIKE %s
                     )
               """
               count_params = params + [
                   query, query, query,
                   like_pattern, like_pattern, like_pattern
               ]
               cr.execute(count_sql, count_params)
               total = cr.fetchone()[0]

               product_ids = [row[0] for row in results]
               return product_ids, total

           except Exception as e:
               _logger.warning(f"pg_trgm search failed, using ILIKE: {str(e)}")
               # Fallback to basic ILIKE search
               domain = [
                   ('is_published', '=', True),
                   '|', '|', '|',
                   ('name', 'ilike', query),
                   ('name_bn', 'ilike', query),
                   ('default_code', 'ilike', query),
                   ('description_sale', 'ilike', query),
               ]
               if category_id:
                   domain.append(('categ_id', 'child_of', int(category_id)))

               Model = request.env['product.template'].sudo()
               total = Model.search_count(domain)
               records = Model.search(domain, limit=limit, offset=offset,
                                      order='name')
               return records.ids, total

       def _track_search(self, query, results_count, user_id=None):
           """Track search query for analytics (async-safe)"""
           try:
               redis_client = self._get_redis_client(db=1)
               if redis_client:
                   # Increment search term counter
                   redis_client.zincrby('search:popular_terms', 1,
                                       query.lower().strip())
                   # Keep top 1000 search terms
                   redis_client.zremrangebyrank('search:popular_terms', 0, -1001)
           except Exception:
               pass  # Non-critical, don't fail the request

       @http.route('/api/v1/search', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def search_products(self, **kwargs):
           """
           GET /api/v1/search - Full-text fuzzy search.

           Query params:
             - q: search query (required, min 2 chars)
             - limit: int (default 20, max 100)
             - offset: int (default 0)
             - category_id: int
             - min_price: float
             - max_price: float
           """
           try:
               query = kwargs.get('q', '').strip()
               if len(query) < 2:
                   return self._error_response('VALIDATION_ERROR',
                       'Search query must be at least 2 characters', 422)

               limit = min(int(kwargs.get('limit', 20)), 100)
               offset = max(int(kwargs.get('offset', 0)), 0)
               category_id = kwargs.get('category_id')
               min_price = kwargs.get('min_price')
               max_price = kwargs.get('max_price')

               # Check cache
               cache_key = self._get_cache_key('search:results',
                   hashlib.md5(query.lower().encode()).hexdigest()[:8],
                   limit, offset, category_id or '',
                   min_price or '', max_price or '', get_locale())

               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(
                       data=cached['data'], pagination=cached['pagination'],
                       message='Search results retrieved')

               # Perform fuzzy search
               product_ids, total = self._fuzzy_search_products(
                   query, limit, offset, category_id, min_price, max_price)

               # Serialize results
               from .products import ProductsAPI
               api = ProductsAPI()
               products = request.env['product.template'].sudo().browse(product_ids)
               results = [api._serialize_product(p) for p in products
                          if p.exists()]

               pagination = {
                   'total': total,
                   'limit': limit,
                   'offset': offset,
                   'has_next': (offset + limit) < total,
                   'has_prev': offset > 0,
                   'pages': (total + limit - 1) // limit if limit else 0,
                   'current_page': (offset // limit) + 1 if limit else 1,
               }

               # Cache results (30 min)
               cache_data = {'data': results, 'pagination': pagination}
               self._set_to_cache(cache_key, cache_data,
                                  expiry=CACHE_TTL['search_results'])

               # Track search
               self._track_search(query, len(results))

               return self._json_response(
                   data=results, pagination=pagination,
                   message='Search results retrieved')
           except Exception as e:
               _logger.error(f"Search error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/search/autocomplete', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def autocomplete(self, **kwargs):
           """
           GET /api/v1/search/autocomplete - Autocomplete suggestions.
           Returns up to 8 product name suggestions for dropdown.

           Query params:
             - q: partial search query (min 1 char)
           """
           try:
               query = kwargs.get('q', '').strip()
               if len(query) < 1:
                   return self._json_response(data=[])

               cache_key = self._get_cache_key('search:autocomplete',
                   query.lower()[:20], get_locale())
               cached = self._get_from_cache(cache_key)
               if cached:
                   return self._json_response(data=cached)

               locale = get_locale()
               cr = request.env.cr

               # Fast autocomplete using ILIKE prefix match
               try:
                   sql = """
                       SELECT DISTINCT
                           pt.id, pt.name, pt.name_bn, pt.list_price,
                           pt.default_code
                       FROM product_template pt
                       WHERE pt.is_published = true
                         AND (
                             pt.name ILIKE %s
                             OR COALESCE(pt.name_bn, '') ILIKE %s
                             OR COALESCE(pt.default_code, '') ILIKE %s
                         )
                       ORDER BY pt.name ASC
                       LIMIT 8
                   """
                   prefix = f'{query}%'
                   like = f'%{query}%'
                   cr.execute(sql, [prefix, prefix, like])
                   rows = cr.fetchall()
               except Exception:
                   rows = []

               suggestions = []
               for row in rows:
                   pid, name, name_bn, price, sku = row
                   display_name = name_bn if locale == 'bn' and name_bn else name
                   suggestions.append({
                       'id': pid,
                       'name': display_name,
                       'name_en': name,
                       'sku': sku or '',
                       'price': price,
                       'image_url': f'/web/image/product.template/{pid}/image_128',
                   })

               self._set_to_cache(cache_key, suggestions,
                                  expiry=CACHE_TTL['search_autocomplete'])

               return self._json_response(data=suggestions)
           except Exception as e:
               _logger.error(f"Autocomplete error: {str(e)}")
               return self._error_response('INTERNAL_ERROR', str(e), 500)

       @http.route('/api/v1/search/popular', type='http', auth='public',
                   methods=['GET'], csrf=False, cors='*')
       @rate_limit()
       def popular_searches(self, **kwargs):
           """GET /api/v1/search/popular - Get top search terms"""
           try:
               limit = min(int(kwargs.get('limit', 10)), 20)
               redis_client = self._get_redis_client(db=1)
               if not redis_client:
                   return self._json_response(data=[])

               terms = redis_client.zrevrange(
                   'search:popular_terms', 0, limit - 1, withscores=True)

               data = [{'term': t[0], 'count': int(t[1])} for t in terms]
               return self._json_response(data=data,
                   message='Popular searches retrieved')
           except Exception as e:
               return self._error_response('INTERNAL_ERROR', str(e), 500)
   ```

3. Test search and autocomplete

   ```bash
   # Full-text fuzzy search
   curl -s "http://localhost:8069/api/v1/search?q=rice&limit=5" | jq '.data | length'

   # Fuzzy search (misspelling should still match via pg_trgm)
   curl -s "http://localhost:8069/api/v1/search?q=ric&limit=5" | jq '.data[0].name'

   # Bangla search
   curl -s "http://localhost:8069/api/v1/search?q=চাল" \
     -H "Accept-Language: bn" | jq '.data[0].name'

   # Autocomplete dropdown
   curl -s "http://localhost:8069/api/v1/search/autocomplete?q=mus" | jq '.data'

   # Search with price filter
   curl -s "http://localhost:8069/api/v1/search?q=oil&min_price=100&max_price=200" | jq .

   # Popular searches
   curl -s "http://localhost:8069/api/v1/search/popular" | jq '.data'

   # Performance test (<500ms target)
   time curl -s "http://localhost:8069/api/v1/search?q=rice" > /dev/null
   ```

4. Verify pg_trgm index usage

   ```sql
   -- Check if index is being used
   EXPLAIN ANALYZE
   SELECT id, name, similarity(name, 'rice') AS score
   FROM product_template
   WHERE is_published = true
     AND similarity(name, 'rice') > 0.1
   ORDER BY score DESC
   LIMIT 20;
   ```

**Technologies Used:**

- PostgreSQL pg_trgm extension for trigram-based fuzzy matching
- GIN indexes on name, name_bn, default_code, description_sale
- Redis DB1 caching for search results (30-min TTL) and autocomplete
- Redis sorted sets for popular search term tracking
- Raw SQL for performance-critical search queries

**Dependencies:**

- Milestone 3.1-3.2 completed (product serialization)
- PostgreSQL pg_trgm extension enabled
- Trigram GIN indexes created on product_template

**Success Criteria:**

- GET /api/v1/search returns fuzzy-matched results ranked by relevance
- Misspellings partially matched (e.g., "ric" matches "Rice")
- Bangla search works (searching in name_bn field)
- Autocomplete returns up to 8 suggestions in <200ms
- Search results cached in Redis DB1 with 30-min TTL
- Popular search terms tracked and queryable
- Response time under 500ms for typical queries
- Pagination works correctly on search results

**Validation Steps:**

```bash
# Verify pg_trgm extension
psql -d smart_distribution -c "SELECT * FROM pg_extension WHERE extname='pg_trgm';"

# Verify indexes exist
psql -d smart_distribution -c "SELECT indexname FROM pg_indexes WHERE tablename='product_template' AND indexname LIKE '%trgm%';"

# Performance benchmark
for i in rice oil dal sugar spice; do
  echo -n "Search '$i': "
  time curl -s "http://localhost:8069/api/v1/search?q=$i" > /dev/null
done
```

**Troubleshooting Tips:**

- If pg_trgm not available, run `CREATE EXTENSION pg_trgm;` as PostgreSQL superuser
- If fuzzy search not matching, check similarity threshold (0.1 may be too high for short queries)
- If autocomplete slow, verify GIN indexes are created and ANALYZE has been run
- If Bangla search fails, ensure name_bn column has trigram index
- If search results stale, check 30-min cache TTL in cache_keys.py
- If popular terms not updating, verify Redis DB1 is writable

---

### Milestone 3.10: API Documentation & Testing

**Objective:** Create comprehensive OpenAPI/Swagger specification, Postman collection with all endpoint examples, document all error codes, and implement security and rate limit testing.

**Time Estimate:** 2 hours

**Tasks:**

1. Create OpenAPI 3.0 specification

   ```yaml
   # docs/openapi.yaml
   openapi: 3.0.3
   info:
     title: Smart Distribution E-Commerce API
     version: '1.0.0'
     description: |
       RESTful API for Smart Distribution e-commerce platform.
       Built on Odoo 19 CE with Redis caching and PostgreSQL pg_trgm search.

       ## Authentication
       - **JWT Bearer Token**: `Authorization: Bearer <token>`
       - **API Key**: `X-API-Key: <key>`
       - **Phone OTP**: POST /api/v1/auth/phone-otp

       ## Rate Limiting
       All endpoints are rate-limited. Check response headers:
       - `X-RateLimit-Limit`: Max requests per window
       - `X-RateLimit-Remaining`: Requests remaining
       - `X-RateLimit-Reset`: Window reset timestamp

       ## Language Support
       Send `Accept-Language: bn` header for Bangla responses.

       ## CSRF Protection
       State-changing requests (POST/PUT/DELETE) require CSRF token:
       1. GET /api/v1/auth/csrf-token
       2. Include token in `X-CSRF-Token` header
     contact:
       name: Smart Distribution Dev Team
       email: dev@smartdistribution.com.bd
     license:
       name: Proprietary

   servers:
     - url: http://localhost:8069/api/v1
       description: Development
     - url: https://api.smartdistribution.com.bd/api/v1
       description: Production

   tags:
     - name: Auth
       description: Authentication and authorization
     - name: Products
       description: Product catalog
     - name: Categories
       description: Product categories and brands
     - name: Cart
       description: Shopping cart operations
     - name: Checkout
       description: Order placement
     - name: Customer
       description: Customer account management
     - name: Orders
       description: Order tracking
     - name: Search
       description: Search and autocomplete

   paths:
     /auth/login:
       post:
         tags: [Auth]
         summary: Login with email/password
         requestBody:
           required: true
           content:
             application/json:
               schema:
                 type: object
                 required: [email, password]
                 properties:
                   email: {type: string, example: "user@example.com"}
                   password: {type: string, example: "secret"}
         responses:
           '200': {description: Login successful}
           '401': {description: Invalid credentials}
           '429': {description: Rate limited}

     /auth/phone-otp:
       post:
         tags: [Auth]
         summary: Request OTP via SMS (SSL Wireless)
         requestBody:
           content:
             application/json:
               schema:
                 type: object
                 required: [phone]
                 properties:
                   phone: {type: string, example: "+8801712345678"}
         responses:
           '200': {description: OTP sent}
           '422': {description: Invalid phone number}

     /auth/phone-otp/verify:
       post:
         tags: [Auth]
         summary: Verify phone OTP
         requestBody:
           content:
             application/json:
               schema:
                 type: object
                 required: [phone, otp]
                 properties:
                   phone: {type: string, example: "+8801712345678"}
                   otp: {type: string, example: "123456"}
         responses:
           '200': {description: Authentication successful}
           '401': {description: Invalid OTP}

     /products:
       get:
         tags: [Products]
         summary: List products with filtering and pagination
         parameters:
           - {name: limit, in: query, schema: {type: integer, default: 20}}
           - {name: offset, in: query, schema: {type: integer, default: 0}}
           - {name: search, in: query, schema: {type: string}}
           - {name: category_id, in: query, schema: {type: integer}}
           - {name: brand_id, in: query, schema: {type: integer}}
           - {name: featured, in: query, schema: {type: boolean}}
           - {name: min_price, in: query, schema: {type: number}}
           - {name: max_price, in: query, schema: {type: number}}
           - {name: sort, in: query, schema: {type: string,
               enum: [name_asc, name_desc, price_asc, price_desc, newest, rating]}}
         responses:
           '200': {description: Products retrieved}

     /products/{slug}:
       get:
         tags: [Products]
         summary: Get product by slug or ID
         parameters:
           - {name: slug, in: path, required: true, schema: {type: string}}
         responses:
           '200': {description: Product retrieved}
           '404': {description: Product not found}

     /categories/tree:
       get:
         tags: [Categories]
         summary: Get hierarchical category tree
         responses:
           '200': {description: Category tree retrieved}

     /brands:
       get:
         tags: [Categories]
         summary: List all brands
         responses:
           '200': {description: Brands retrieved}

     /cart:
       get:
         tags: [Cart]
         summary: Get current cart
         responses:
           '200': {description: Cart retrieved}
       post:
         tags: [Cart]
         summary: Add product to cart
         requestBody:
           content:
             application/json:
               schema:
                 type: object
                 required: [product_id]
                 properties:
                   product_id: {type: integer}
                   quantity: {type: number, default: 1}
         responses:
           '200': {description: Product added}
           '422': {description: Insufficient stock}

     /checkout:
       post:
         tags: [Checkout]
         summary: Place order from cart
         security: [{bearerAuth: []}]
         requestBody:
           content:
             application/json:
               schema:
                 type: object
                 required: [shipping_address, payment_method]
                 properties:
                   shipping_address:
                     type: object
                     properties:
                       name: {type: string}
                       phone: {type: string}
                       street: {type: string}
                       city: {type: string}
                       district: {type: string}
                   payment_method: {type: string,
                       enum: [cod, bkash, nagad, card]}
                   coupon_code: {type: string}
         responses:
           '201': {description: Order placed}
           '422': {description: Validation error}

     /customer/profile:
       get:
         tags: [Customer]
         summary: Get customer profile
         security: [{bearerAuth: []}]
         responses:
           '200': {description: Profile retrieved}
           '401': {description: Unauthorized}

     /orders/{order_id}:
       get:
         tags: [Orders]
         summary: Get order with tracking
         security: [{bearerAuth: []}]
         parameters:
           - {name: order_id, in: path, required: true, schema: {type: integer}}
         responses:
           '200': {description: Order retrieved}
           '404': {description: Order not found}

     /search:
       get:
         tags: [Search]
         summary: Fuzzy search products (pg_trgm)
         parameters:
           - {name: q, in: query, required: true, schema: {type: string, minLength: 2}}
           - {name: limit, in: query, schema: {type: integer, default: 20}}
           - {name: offset, in: query, schema: {type: integer, default: 0}}
         responses:
           '200': {description: Search results}
           '422': {description: Query too short}

     /search/autocomplete:
       get:
         tags: [Search]
         summary: Autocomplete suggestions
         parameters:
           - {name: q, in: query, required: true, schema: {type: string}}
         responses:
           '200': {description: Suggestions returned}

   components:
     securitySchemes:
       bearerAuth:
         type: http
         scheme: bearer
         bearerFormat: JWT
       apiKeyAuth:
         type: apiKey
         in: header
         name: X-API-Key
   ```

2. Create comprehensive Postman collection

   ```json
   {
     "info": {
       "name": "Smart Distribution E-Commerce API v1",
       "description": "Complete Postman collection for all API endpoints",
       "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
     },
     "variable": [
       {"key": "base_url", "value": "http://localhost:8069/api/v1"},
       {"key": "token", "value": ""},
       {"key": "csrf_token", "value": ""}
     ],
     "item": [
       {
         "name": "Auth",
         "item": [
           {"name": "Get CSRF Token", "request": {"method": "GET", "url": "{{base_url}}/auth/csrf-token"}},
           {"name": "Login", "request": {"method": "POST", "url": "{{base_url}}/auth/login",
             "body": {"mode": "raw", "raw": "{\"email\":\"admin@example.com\",\"password\":\"admin\"}"}}},
           {"name": "Register", "request": {"method": "POST", "url": "{{base_url}}/auth/register",
             "body": {"mode": "raw", "raw": "{\"name\":\"Test\",\"email\":\"test@test.com\",\"password\":\"test123\"}"}}},
           {"name": "Request Phone OTP", "request": {"method": "POST", "url": "{{base_url}}/auth/phone-otp",
             "body": {"mode": "raw", "raw": "{\"phone\":\"+8801712345678\"}"}}},
           {"name": "Verify Phone OTP", "request": {"method": "POST", "url": "{{base_url}}/auth/phone-otp/verify",
             "body": {"mode": "raw", "raw": "{\"phone\":\"+8801712345678\",\"otp\":\"123456\"}"}}},
           {"name": "Refresh Token", "request": {"method": "POST", "url": "{{base_url}}/auth/refresh",
             "body": {"mode": "raw", "raw": "{\"refresh_token\":\"{{refresh_token}}\"}"}}}
         ]
       },
       {
         "name": "Products",
         "item": [
           {"name": "List Products", "request": {"method": "GET", "url": "{{base_url}}/products?limit=10&offset=0"}},
           {"name": "Search Products", "request": {"method": "GET", "url": "{{base_url}}/products?search=rice&sort=price_asc"}},
           {"name": "Product Detail", "request": {"method": "GET", "url": "{{base_url}}/products/1"}},
           {"name": "Featured Products", "request": {"method": "GET", "url": "{{base_url}}/products/featured?limit=8"}},
           {"name": "New Arrivals", "request": {"method": "GET", "url": "{{base_url}}/products/new-arrivals"}},
           {"name": "Bestsellers", "request": {"method": "GET", "url": "{{base_url}}/products/bestsellers"}},
           {"name": "Products (Bangla)", "request": {"method": "GET", "url": "{{base_url}}/products?limit=5",
             "header": [{"key": "Accept-Language", "value": "bn"}]}}
         ]
       },
       {
         "name": "Categories & Brands",
         "item": [
           {"name": "Category List", "request": {"method": "GET", "url": "{{base_url}}/categories"}},
           {"name": "Category Tree", "request": {"method": "GET", "url": "{{base_url}}/categories/tree"}},
           {"name": "Category Detail", "request": {"method": "GET", "url": "{{base_url}}/categories/1"}},
           {"name": "Category Products", "request": {"method": "GET", "url": "{{base_url}}/categories/1/products?limit=10"}},
           {"name": "Brands List", "request": {"method": "GET", "url": "{{base_url}}/brands"}}
         ]
       },
       {
         "name": "Cart",
         "item": [
           {"name": "Get Cart", "request": {"method": "GET", "url": "{{base_url}}/cart"}},
           {"name": "Add to Cart", "request": {"method": "POST", "url": "{{base_url}}/cart",
             "body": {"mode": "raw", "raw": "{\"product_id\":1,\"quantity\":2}"}}},
           {"name": "Update Cart", "request": {"method": "PUT", "url": "{{base_url}}/cart",
             "body": {"mode": "raw", "raw": "{\"line_id\":1,\"quantity\":5}"}}},
           {"name": "Remove from Cart", "request": {"method": "DELETE", "url": "{{base_url}}/cart",
             "body": {"mode": "raw", "raw": "{\"line_id\":1}"}}},
           {"name": "Clear Cart", "request": {"method": "DELETE", "url": "{{base_url}}/cart",
             "body": {"mode": "raw", "raw": "{\"clear\":true}"}}}
         ]
       },
       {
         "name": "Checkout",
         "item": [
           {"name": "Delivery Zones", "request": {"method": "GET", "url": "{{base_url}}/checkout/delivery-zones"}},
           {"name": "Calculate Totals", "request": {"method": "POST", "url": "{{base_url}}/checkout/calculate",
             "body": {"mode": "raw", "raw": "{\"district\":\"Dhaka\",\"coupon_code\":\"\"}"}}},
           {"name": "Validate Coupon", "request": {"method": "POST", "url": "{{base_url}}/checkout/validate-coupon",
             "body": {"mode": "raw", "raw": "{\"coupon_code\":\"SAVE10\",\"subtotal\":500}"}}},
           {"name": "Place Order", "request": {"method": "POST", "url": "{{base_url}}/checkout",
             "body": {"mode": "raw", "raw": "{\"shipping_address\":{\"name\":\"Test\",\"phone\":\"+8801712345678\",\"street\":\"123 Rd\",\"city\":\"Dhaka\",\"district\":\"Dhaka\"},\"payment_method\":\"cod\"}"}}}
         ]
       },
       {
         "name": "Customer",
         "item": [
           {"name": "Get Profile", "request": {"method": "GET", "url": "{{base_url}}/customer/profile",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}},
           {"name": "Update Profile", "request": {"method": "PUT", "url": "{{base_url}}/customer/profile",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}],
             "body": {"mode": "raw", "raw": "{\"name\":\"Updated Name\"}"}}},
           {"name": "Order History", "request": {"method": "GET", "url": "{{base_url}}/customer/orders?limit=10",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}},
           {"name": "Saved Addresses", "request": {"method": "GET", "url": "{{base_url}}/customer/addresses",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}},
           {"name": "Wishlist", "request": {"method": "GET", "url": "{{base_url}}/customer/wishlist",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}}
         ]
       },
       {
         "name": "Orders",
         "item": [
           {"name": "Order Detail", "request": {"method": "GET", "url": "{{base_url}}/orders/1",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}},
           {"name": "Track Order", "request": {"method": "GET", "url": "{{base_url}}/orders/1/track",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}}
         ]
       },
       {
         "name": "Search",
         "item": [
           {"name": "Search Products", "request": {"method": "GET", "url": "{{base_url}}/search?q=rice&limit=10"}},
           {"name": "Autocomplete", "request": {"method": "GET", "url": "{{base_url}}/search/autocomplete?q=mus"}},
           {"name": "Popular Searches", "request": {"method": "GET", "url": "{{base_url}}/search/popular"}}
         ]
       },
       {
         "name": "Admin",
         "item": [
           {"name": "Health Check", "request": {"method": "GET", "url": "http://localhost:8069/api/health"}},
           {"name": "API Info", "request": {"method": "GET", "url": "{{base_url}}"}},
           {"name": "Cache Info", "request": {"method": "GET", "url": "{{base_url}}/cache/info",
             "header": [{"key": "Authorization", "value": "Bearer {{token}}"}]}}
         ]
       }
     ]
   }
   ```

3. Create API endpoint test script

   ```bash
   #!/bin/bash
   # scripts/test_all_endpoints.sh
   # Smoke test all API endpoints

   BASE="http://localhost:8069/api/v1"
   PASS=0
   FAIL=0

   test_endpoint() {
       local method=$1 url=$2 expected=$3 desc=$4
       status=$(curl -s -o /dev/null -w "%{http_code}" -X "$method" "$url")
       if [ "$status" = "$expected" ]; then
           echo "  PASS: $desc ($status)"
           ((PASS++))
       else
           echo "  FAIL: $desc (expected $expected, got $status)"
           ((FAIL++))
       fi
   }

   echo "=== Smart Distribution API Endpoint Tests ==="
   echo ""

   echo "--- Public Endpoints ---"
   test_endpoint GET "$BASE/../health" 200 "Health check"
   test_endpoint GET "$BASE" 200 "API info"
   test_endpoint GET "$BASE/products?limit=5" 200 "Product list"
   test_endpoint GET "$BASE/products/featured" 200 "Featured products"
   test_endpoint GET "$BASE/products/new-arrivals" 200 "New arrivals"
   test_endpoint GET "$BASE/products/bestsellers" 200 "Bestsellers"
   test_endpoint GET "$BASE/categories" 200 "Categories"
   test_endpoint GET "$BASE/categories/tree" 200 "Category tree"
   test_endpoint GET "$BASE/brands" 200 "Brands"
   test_endpoint GET "$BASE/cart" 200 "Cart (guest)"
   test_endpoint GET "$BASE/search?q=rice" 200 "Search"
   test_endpoint GET "$BASE/search/autocomplete?q=ri" 200 "Autocomplete"
   test_endpoint GET "$BASE/search/popular" 200 "Popular searches"
   test_endpoint GET "$BASE/checkout/delivery-zones" 200 "Delivery zones"
   test_endpoint GET "$BASE/auth/csrf-token" 200 "CSRF token"

   echo ""
   echo "--- Auth-Required Endpoints (expect 401) ---"
   test_endpoint GET "$BASE/customer/profile" 401 "Profile (no auth)"
   test_endpoint GET "$BASE/customer/orders" 401 "Orders (no auth)"
   test_endpoint GET "$BASE/customer/wishlist" 401 "Wishlist (no auth)"
   test_endpoint GET "$BASE/orders/1" 401 "Order detail (no auth)"

   echo ""
   echo "--- Validation Endpoints (expect 422) ---"
   test_endpoint GET "$BASE/search?q=a" 422 "Search too short"

   echo ""
   echo "=== Results: $PASS passed, $FAIL failed ==="
   ```

4. Create rate limit test script

   ```bash
   #!/bin/bash
   # scripts/test_rate_limits.sh
   # Test rate limiting on critical endpoints

   BASE="http://localhost:8069/api/v1"
   echo "=== Rate Limit Tests ==="

   echo ""
   echo "--- Login endpoint (limit: 10/min) ---"
   for i in $(seq 1 12); do
       status=$(curl -s -o /dev/null -w "%{http_code}" \
           -X POST "$BASE/auth/login" \
           -H "Content-Type: application/json" \
           -d '{"jsonrpc":"2.0","params":{"email":"t","password":"t"}}')
       echo "  Request $i: HTTP $status"
   done
   echo "  (Requests 11-12 should return 429)"

   echo ""
   echo "--- OTP endpoint (limit: 3/min) ---"
   for i in $(seq 1 5); do
       status=$(curl -s -o /dev/null -w "%{http_code}" \
           -X POST "$BASE/auth/phone-otp" \
           -H "Content-Type: application/json" \
           -d '{"jsonrpc":"2.0","params":{"phone":"+8801700000000"}}')
       echo "  Request $i: HTTP $status"
   done
   echo "  (Requests 4-5 should return 429)"

   echo ""
   echo "--- Check rate limit Redis keys ---"
   redis-cli -n 3 KEYS "ratelimit:*" | head -5
   ```

5. Create security test checklist

   ```bash
   #!/bin/bash
   # scripts/test_security.sh
   # Security validation tests

   BASE="http://localhost:8069/api/v1"
   echo "=== Security Tests ==="

   echo ""
   echo "1. JWT validation"
   curl -s "$BASE/customer/profile" \
     -H "Authorization: Bearer invalid_token" | jq '.error.code'
   # Expected: UNAUTHORIZED

   echo ""
   echo "2. Expired token"
   # Use a pre-generated expired token for testing
   curl -s "$BASE/customer/profile" \
     -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2MDAwMDAwMDB9.invalid" \
     | jq '.error.code'
   # Expected: UNAUTHORIZED

   echo ""
   echo "3. CSRF validation on POST"
   curl -s -X POST "$BASE/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","params":{"name":"t","email":"t@t.com","password":"t"}}' \
     | jq '.error.code'
   # Expected: CSRF_VALIDATION_FAILED (if csrf_protect enabled)

   echo ""
   echo "4. Order access control"
   # Try accessing another user's order
   curl -s "$BASE/orders/99999" \
     -H "Authorization: Bearer $TOKEN" | jq '.error.code'
   # Expected: NOT_FOUND or FORBIDDEN

   echo ""
   echo "5. SQL injection attempt"
   curl -s "$BASE/search?q=';DROP TABLE product_template;--" | jq '.success'
   # Expected: true (parameterized queries prevent injection)

   echo ""
   echo "6. Rate limit headers present"
   curl -sI "$BASE/products?limit=1" | grep -i "x-ratelimit"
   # Expected: X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset
   ```

**Technologies Used:**

- OpenAPI 3.0 specification (Swagger)
- Postman collection v2.1 format
- Bash test scripts for endpoint smoke testing
- Redis DB3 rate limit verification
- Security testing (JWT, CSRF, SQL injection, access control)

**Dependencies:**

- All milestones 3.1-3.9 completed
- All endpoints functional and tested individually

**Success Criteria:**

- OpenAPI spec covers all endpoints with request/response examples
- Postman collection importable and all requests work
- Endpoint smoke test script passes 100% on public endpoints
- Rate limit tests confirm enforcement on login (10/min) and OTP (3/min)
- Security tests verify JWT validation, CSRF protection, and access control
- No SQL injection possible via search parameters
- X-RateLimit headers present on all responses

**Validation Steps:**

```bash
# Run full endpoint smoke test
chmod +x scripts/test_all_endpoints.sh
./scripts/test_all_endpoints.sh

# Run rate limit tests
chmod +x scripts/test_rate_limits.sh
./scripts/test_rate_limits.sh

# Run security tests
chmod +x scripts/test_security.sh
./scripts/test_security.sh

# Import Postman collection and run
# File: docs/smart_distribution_api_v1.postman_collection.json

# Verify OpenAPI spec loads in Swagger UI
# Copy docs/openapi.yaml to https://editor.swagger.io
```

**Troubleshooting Tips:**

- If Postman requests fail, verify base_url variable matches Odoo server address
- If OpenAPI spec has errors, validate at https://editor.swagger.io
- If rate limit tests pass unexpectedly, flush Redis DB3: `redis-cli -n 3 FLUSHDB`
- If security tests show unexpected access, verify decorator stacking order on endpoints
- If test scripts fail on Windows, use Git Bash or WSL to run bash scripts

---

## Phase Completion Checklist

### All 10 Milestones Summary

| # | Milestone | Hours | Status |
|---|-----------|-------|--------|
| 3.1 | API Architecture & Standards Setup | 6h | [ ] |
| 3.2 | Product Catalog API | 5h | [ ] |
| 3.3 | Product API Caching with Redis | 4h | [ ] |
| 3.4 | Category & Brand API | 3h | [ ] |
| 3.5 | Shopping Cart API | 5h | [ ] |
| 3.6 | Checkout & Order Creation API | 5h | [ ] |
| 3.7 | Customer Account API | 4h | [ ] |
| 3.8 | Order Tracking API | 3h | [ ] |
| 3.9 | Search & Autocomplete API | 3h | [ ] |
| 3.10 | API Documentation & Testing | 2h | [ ] |
| | **Total** | **40h** | |

### Final Verification Checklist

**Architecture & Standards:**

- [ ] All endpoints return standard JSON response format (success/error/timestamp/request_id)
- [ ] API versioning at /api/v1/ with X-API-Version header
- [ ] Standard error codes used consistently (BAD_REQUEST, UNAUTHORIZED, NOT_FOUND, etc.)
- [ ] CORS headers present for configured origins
- [ ] Content-Language header reflects Accept-Language request

**Authentication & Security:**

- [ ] JWT login with access + refresh tokens working
- [ ] Phone OTP via SSL Wireless SMS sends and verifies correctly
- [ ] API Key authentication via X-API-Key header functional
- [ ] CSRF token issued and validated on state-changing requests
- [ ] Rate limiting enforced per endpoint via Redis DB3
- [ ] X-RateLimit-Limit/Remaining/Reset headers present on all responses

**Caching:**

- [ ] Redis DB1 caching with 1h TTL for products, 24h for categories
- [ ] Cache key naming convention followed (product:detail:42:en)
- [ ] Cache invalidation fires on model create/update/delete
- [ ] Cache hit rate above 90% after warming
- [ ] Cached responses return in <200ms

**Product API:**

- [ ] Product listing with limit/offset pagination
- [ ] Search by name, SKU, description
- [ ] Category, brand, price, featured/new/bestseller filters
- [ ] Product detail by slug with variants, SEO data, related products
- [ ] Bangla product names via Accept-Language: bn

**Cart & Checkout:**

- [ ] Guest cart sessions in Redis DB5 (7-day TTL)
- [ ] Stock validation on add/update
- [ ] Cart merge on guest-to-user conversion
- [ ] Delivery zone calculation (Inside Dhaka BDT 60, Outside BDT 120)
- [ ] Coupon code application and validation
- [ ] VAT/AIT calculation
- [ ] Duplicate order detection (5-min window)
- [ ] Odoo sale.order created from cart

**Customer & Orders:**

- [ ] Profile CRUD with JWT authentication
- [ ] Order history with pagination
- [ ] Address management (add/delete delivery addresses)
- [ ] Wishlist management with duplicate prevention
- [ ] Order tracking with courier integration (Pathao/Redx)
- [ ] Order timeline with Bangla labels

**Search:**

- [ ] PostgreSQL pg_trgm fuzzy search functional
- [ ] Autocomplete returns suggestions in <200ms
- [ ] Bangla search support
- [ ] Search history tracking in Redis
- [ ] Search results cached (30-min TTL)

**Documentation & Testing:**

- [ ] OpenAPI/Swagger spec complete at docs/openapi.yaml
- [ ] Postman collection with all endpoints importable
- [ ] Endpoint smoke tests pass 100%
- [ ] Rate limit tests confirm enforcement
- [ ] Security tests pass (JWT, CSRF, access control, SQL injection)

---

## Next Steps

### Phase 4: Next.js Frontend Development

After completing Phase 3 API development, the next phase focuses on building the Next.js 14+ frontend that consumes these APIs:

1. **Next.js Project Setup** - App Router, TypeScript, Tailwind CSS, project structure
2. **API Client Layer** - Axios/fetch wrapper with JWT handling, CSRF token management, error interceptors
3. **Product Pages** - Product listing with filters, product detail with variants, image gallery
4. **Shopping Cart** - Cart sidebar/page with real-time updates, guest session handling
5. **Checkout Flow** - Multi-step checkout, address form, delivery zone selection, coupon application
6. **Customer Account** - Login/register, Phone OTP flow, profile management, order history
7. **Search** - Search bar with autocomplete dropdown, search results page with filters
8. **Bangla Localization** - next-intl integration, Accept-Language header, RTL-aware layouts
9. **Performance** - ISR/SSG for product pages, Redis cache integration, image optimization
10. **Deployment** - Vercel/Docker deployment, environment configuration, CI/CD pipeline

### Key Integration Points with Phase 3 APIs

- All Next.js API calls target `/api/v1/*` endpoints built in this phase
- CSRF token obtained on app mount and attached to all mutations
- JWT tokens stored in httpOnly cookies with refresh token rotation
- Accept-Language header sent based on user locale preference
- Cart session token passed via X-Cart-Session header for guest carts
- Real-time rate limit feedback from X-RateLimit-Remaining header

---

**Phase 3 Complete.**
**Document Version:** 2.0
**Last Updated:** February 9, 2026
**Total Estimated Hours:** 40 hours (5 days)
