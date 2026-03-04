# API DESIGN AND DOCUMENTATION STANDARDS
## Smart Distribution ERP Implementation
### DEV-005 | Phase 3: Development Standards & Database

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | DEV-005 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Enterprise Architect |
| Date | February 03, 2026 |
| Classification | Internal - Technical Standard |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [RESTful API Design Principles](#2-restful-api-design-principles)
3. [Odoo XML-RPC/JSON-RPC APIs](#3-odoo-xml-rpcjson-rpc-apis)
4. [Custom RESTful API Design](#4-custom-restful-api-design)
5. [API Security Standards](#5-api-security-standards)
6. [API Documentation Standards](#6-api-documentation-standards)
7. [API Testing Standards](#7-api-testing-standards)
8. [External Integration APIs](#8-external-integration-apis)
9. [Appendices](#9-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document establishes the API design principles, standards, and documentation requirements for the Smart Distribution ERP Implementation project. All APIs MUST adhere to these standards to ensure consistency, security, and maintainability.

### 1.2 API Types

| API Type | Purpose | Authentication |
|----------|---------|----------------|
| Odoo XML-RPC | Backend operations | Session-based |
| Odoo JSON-RPC | Web client communication | Session-based |
| Custom REST API | External integrations | API Key + OAuth 2.0 |
| Webhooks | Event notifications | HMAC signature |

### 1.3 API Standards Compliance

| Standard | Compliance Level |
|----------|-----------------|
| REST architectural constraints | Full |
| OpenAPI 3.0 specification | Full |
| JSON:API specification | Partial |
| OAuth 2.0 security | Full |

---

## 2. RESTFUL API DESIGN PRINCIPLES

### 2.1 Resource-Based URLs

**STRUCTURE:** `/api/v{version}/{resource}/{id}/{sub-resource}`

```
# CORRECT
/api/v1/lcs                    # List all LCs
/api/v1/lcs/123               # Specific LC
/api/v1/lcs/123/amendments    # Amendments of specific LC
/api/v1/lcs/123/documents     # Documents of specific LC

# INCORRECT
/api/v1/getLCs                # Action in URL
/api/v1/lc/get                # Action in URL
/api/v1/fetchLCData           # Action in URL
```

### 2.2 HTTP Methods

| Method | Usage | Idempotent |
|--------|-------|------------|
| `GET` | Retrieve resources | Yes |
| `POST` | Create new resource | No |
| `PUT` | Full update of resource | Yes |
| `PATCH` | Partial update of resource | No |
| `DELETE` | Remove resource | Yes |

```python
# API Controller Implementation
from odoo import http
from odoo.http import request, Response

class LCAPI(http.Controller):
    
    @http.route('/api/v1/lcs', methods=['GET'], type='json', auth='api_key')
    def list_lcs(self, **kwargs):
        """GET /api/v1/lcs - List all LCs."""
        pass
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['GET'], type='json', auth='api_key')
    def get_lc(self, lc_id, **kwargs):
        """GET /api/v1/lcs/123 - Get specific LC."""
        pass
    
    @http.route('/api/v1/lcs', methods=['POST'], type='json', auth='api_key')
    def create_lc(self, **kwargs):
        """POST /api/v1/lcs - Create new LC."""
        pass
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['PUT'], type='json', auth='api_key')
    def update_lc(self, lc_id, **kwargs):
        """PUT /api/v1/lcs/123 - Full update of LC."""
        pass
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['PATCH'], type='json', auth='api_key')
    def patch_lc(self, lc_id, **kwargs):
        """PATCH /api/v1/lcs/123 - Partial update of LC."""
        pass
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['DELETE'], type='json', auth='api_key')
    def delete_lc(self, lc_id, **kwargs):
        """DELETE /api/v1/lcs/123 - Delete LC."""
        pass
```

### 2.3 HTTP Status Codes

| Code | Meaning | Usage |
|------|---------|-------|
| `200 OK` | Success | GET, PUT, PATCH success |
| `201 Created` | Resource created | POST success |
| `204 No Content` | Success, no body | DELETE success |
| `400 Bad Request` | Invalid request | Validation errors |
| `401 Unauthorized` | Authentication failed | Invalid credentials |
| `403 Forbidden` | Authorization failed | Insufficient permissions |
| `404 Not Found` | Resource not found | Invalid ID |
| `409 Conflict` | Resource conflict | Duplicate, state conflict |
| `422 Unprocessable Entity` | Semantic errors | Business logic errors |
| `429 Too Many Requests` | Rate limit exceeded | Throttling |
| `500 Internal Server Error` | Server error | Unexpected errors |

### 2.4 Request/Response Format

**Request Headers:**
```http
GET /api/v1/lcs/123 HTTP/1.1
Host: erp.smartdistributionbd.com
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json
Accept: application/json
X-API-Version: v1
X-Request-ID: uuid-v4-request-identifier
```

**Success Response (200):**
```json
{
    "success": true,
    "data": {
        "id": 123,
        "name": "LC-2026-001",
        "lc_type": "sight",
        "state": "opened",
        "lc_value": 50000.00,
        "currency_id": 2,
        "currency": {
            "id": 2,
            "name": "USD"
        },
        "partner_id": 45,
        "partner": {
            "id": 45,
            "name": "ABC Suppliers Ltd"
        },
        "expiry_date": "2026-12-31",
        "create_date": "2026-01-15T10:30:00Z",
        "links": {
            "self": "/api/v1/lcs/123",
            "amendments": "/api/v1/lcs/123/amendments",
            "documents": "/api/v1/lcs/123/documents"
        }
    },
    "meta": {
        "request_id": "uuid-v4-request-identifier",
        "timestamp": "2026-01-15T10:35:00Z"
    }
}
```

**Error Response (400):**
```json
{
    "success": false,
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "Validation failed for LC creation",
        "details": [
            {
                "field": "lc_value",
                "code": "INVALID_AMOUNT",
                "message": "LC amount must be greater than 0"
            },
            {
                "field": "expiry_date",
                "code": "PAST_DATE",
                "message": "Expiry date must be in the future"
            }
        ]
    },
    "meta": {
        "request_id": "uuid-v4-request-identifier",
        "timestamp": "2026-01-15T10:35:00Z"
    }
}
```

### 2.5 Pagination

**Request:**
```http
GET /api/v1/lcs?page=2&per_page=50&sort=-create_date HTTP/1.1
```

**Response:**
```json
{
    "success": true,
    "data": [
        {"id": 51, "name": "LC-2026-051", ...},
        {"id": 52, "name": "LC-2026-052", ...}
    ],
    "pagination": {
        "current_page": 2,
        "per_page": 50,
        "total_pages": 10,
        "total_count": 498,
        "has_next": true,
        "has_previous": true,
        "links": {
            "first": "/api/v1/lcs?page=1&per_page=50",
            "previous": "/api/v1/lcs?page=1&per_page=50",
            "next": "/api/v1/lcs?page=3&per_page=50",
            "last": "/api/v1/lcs?page=10&per_page=50"
        }
    }
}
```

### 2.6 Filtering and Sorting

**Filtering:**
```http
GET /api/v1/lcs?filter[state]=opened&filter[expiry_date][gt]=2026-06-01 HTTP/1.1
```

**Operators:**
| Operator | Description | Example |
|----------|-------------|---------|
| `eq` | Equal | `filter[state][eq]=opened` |
| `ne` | Not equal | `filter[state][ne]=draft` |
| `gt` | Greater than | `filter[lc_value][gt]=10000` |
| `gte` | Greater than or equal | `filter[lc_value][gte]=10000` |
| `lt` | Less than | `filter[expiry_date][lt]=2026-12-31` |
| `lte` | Less than or equal | `filter[expiry_date][lte]=2026-12-31` |
| `in` | In array | `filter[state][in]=opened,submitted` |
| `like` | Pattern match | `filter[name][like]=LC-2026%` |

**Sorting:**
```http
GET /api/v1/lcs?sort=-create_date,name HTTP/1.1
```
- `-` prefix for descending order
- Multiple fields separated by comma

---

## 3. ODOO XML-RPC/JSON-RPC APIs

### 3.1 XML-RPC Endpoints

**Endpoint:** `/xmlrpc/2/{service}`

**Services:**
- `common` - Authentication and version info
- `object` - ORM operations
- `report` - Report generation

**Python Client Example:**
```python
import xmlrpc.client

url = 'https://erp.smartdistributionbd.com'
db = 'smart_distribution_prod'
username = 'api_user'
password = 'api_password'

# Authentication
common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
uid = common.authenticate(db, username, password, {})

# ORM Operations
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Search and read
lc_ids = models.execute_kw(db, uid, password,
    'lc.management', 'search',
    [[['state', '=', 'opened']]],
    {'limit': 100}
)

lcs = models.execute_kw(db, uid, password,
    'lc.management', 'read',
    [lc_ids],
    {'fields': ['name', 'lc_value', 'state', 'partner_id']}
)

# Create
new_lc_id = models.execute_kw(db, uid, password,
    'lc.management', 'create',
    [{
        'partner_id': 45,
        'lc_value': 50000.0,
        'currency_id': 2,
        'expiry_date': '2026-12-31',
    }]
)

# Write (Update)
models.execute_kw(db, uid, password,
    'lc.management', 'write',
    [[new_lc_id], {'state': 'submitted'}]
)

# Unlink (Delete)
models.execute_kw(db, uid, password,
    'lc.management', 'unlink',
    [[new_lc_id]]
)

# Call method
result = models.execute_kw(db, uid, password,
    'lc.management', 'action_submit_to_bank',
    [[new_lc_id]]
)
```

### 3.2 JSON-RPC Endpoints

**Endpoint:** `/jsonrpc`

**Request Format:**
```json
{
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "service": "object",
        "method": "execute_kw",
        "args": [
            "smart_distribution_prod",
            2,
            "password",
            "lc.management",
            "search_read",
            [[["state", "=", "opened"]]],
            {"fields": ["name", "lc_value"], "limit": 80}
        ]
    },
    "id": 1
}
```

### 3.3 Odoo API Best Practices

```python
# 1. Use search_read instead of search + read
# CORRECT - Single call
records = models.execute_kw(db, uid, password,
    'lc.management', 'search_read',
    [[['state', '=', 'opened']]],
    {'fields': ['name', 'lc_value'], 'limit': 80}
)

# INCORRECT - Two calls
ids = models.execute_kw(db, uid, password,
    'lc.management', 'search',
    [[['state', '=', 'opened']]],
    {'limit': 80}
)
records = models.execute_kw(db, uid, password,
    'lc.management', 'read',
    [ids],
    {'fields': ['name', 'lc_value']}
)

# 2. Use context for timezone and language
records = models.execute_kw(db, uid, password,
    'lc.management', 'search_read',
    [[]],
    {
        'context': {
            'tz': 'Asia/Dhaka',
            'lang': 'en_US',
        }
    }
)

# 3. Batch operations
# Create multiple records in one call
new_ids = models.execute_kw(db, uid, password,
    'lc.management', 'create',
    [[
        {'partner_id': 1, 'lc_value': 10000},
        {'partner_id': 2, 'lc_value': 20000},
        {'partner_id': 3, 'lc_value': 30000},
    ]]
)
```

---

## 4. CUSTOM RESTFUL API DESIGN

### 4.1 API Controller Implementation

```python
# controllers/lc_api.py
from odoo import http
from odoo.http import request, Response
import json
import logging

_logger = logging.getLogger(__name__)

class LCAPIController(http.Controller):
    """RESTful API for LC Management."""
    
    # ====================
    # LC Resource Endpoints
    # ====================
    
    @http.route('/api/v1/lcs', methods=['GET'], type='http', 
                auth='api_key', csrf=False)
    def list_lcs(self, **kwargs):
        """List LCs with filtering and pagination.
        
        Query Parameters:
            page (int): Page number (default: 1)
            per_page (int): Items per page (default: 50, max: 1000)
            sort (str): Sort field(s), prefix with - for descending
            filter[state] (str): Filter by state
            filter[partner_id] (int): Filter by partner
            
        Returns:
            JSON response with LC list and pagination info.
        """
        try:
            # Parse pagination
            page = int(kwargs.get('page', 1))
            per_page = min(int(kwargs.get('per_page', 50)), 1000)
            offset = (page - 1) * per_page
            
            # Build domain from filters
            domain = self._build_domain(kwargs)
            
            # Parse sort
            sort = kwargs.get('sort', '-create_date')
            order = self._parse_sort(sort)
            
            # Execute query
            LC = request.env['lc.management'].sudo()
            total_count = LC.search_count(domain)
            records = LC.search(domain, limit=per_page, offset=offset, order=order)
            
            # Serialize response
            data = [self._serialize_lc(lc) for lc in records]
            
            return self._success_response(data, {
                'pagination': {
                    'current_page': page,
                    'per_page': per_page,
                    'total_pages': (total_count + per_page - 1) // per_page,
                    'total_count': total_count,
                }
            })
            
        except Exception as e:
            _logger.exception('Error listing LCs')
            return self._error_response('INTERNAL_ERROR', str(e), 500)
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['GET'], type='http',
                auth='api_key', csrf=False)
    def get_lc(self, lc_id, **kwargs):
        """Get specific LC by ID."""
        try:
            lc = request.env['lc.management'].sudo().browse(lc_id)
            if not lc.exists():
                return self._error_response('NOT_FOUND', 
                    f'LC with id {lc_id} not found', 404)
            
            # Include related data if requested
            include = kwargs.get('include', '').split(',')
            data = self._serialize_lc(lc, include=include)
            
            return self._success_response(data)
            
        except Exception as e:
            _logger.exception('Error getting LC %s', lc_id)
            return self._error_response('INTERNAL_ERROR', str(e), 500)
    
    @http.route('/api/v1/lcs', methods=['POST'], type='http',
                auth='api_key', csrf=False)
    def create_lc(self, **kwargs):
        """Create new LC."""
        try:
            # Parse request body
            body = request.httprequest.get_json()
            if not body:
                return self._error_response('BAD_REQUEST', 
                    'Request body required', 400)
            
            # Validate required fields
            required = ['partner_id', 'lc_value', 'currency_id', 'expiry_date']
            missing = [f for f in required if f not in body]
            if missing:
                return self._error_response('VALIDATION_ERROR',
                    f'Missing required fields: {", ".join(missing)}', 400)
            
            # Create LC
            LC = request.env['lc.management'].sudo()
            values = self._prepare_create_values(body)
            lc = LC.create(values)
            
            return self._success_response(
                self._serialize_lc(lc),
                status_code=201
            )
            
        except Exception as e:
            _logger.exception('Error creating LC')
            return self._error_response('INTERNAL_ERROR', str(e), 500)
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['PUT'], type='http',
                auth='api_key', csrf=False)
    def update_lc(self, lc_id, **kwargs):
        """Full update of LC."""
        try:
            lc = request.env['lc.management'].sudo().browse(lc_id)
            if not lc.exists():
                return self._error_response('NOT_FOUND', 
                    f'LC with id {lc_id} not found', 404)
            
            body = request.httprequest.get_json()
            if not body:
                return self._error_response('BAD_REQUEST',
                    'Request body required', 400)
            
            values = self._prepare_update_values(body)
            lc.write(values)
            
            return self._success_response(self._serialize_lc(lc))
            
        except Exception as e:
            _logger.exception('Error updating LC %s', lc_id)
            return self._error_response('INTERNAL_ERROR', str(e), 500)
    
    @http.route('/api/v1/lcs/<int:lc_id>', methods=['DELETE'], type='http',
                auth='api_key', csrf=False)
    def delete_lc(self, lc_id, **kwargs):
        """Delete LC."""
        try:
            lc = request.env['lc.management'].sudo().browse(lc_id)
            if not lc.exists():
                return self._error_response('NOT_FOUND',
                    f'LC with id {lc_id} not found', 404)
            
            lc.unlink()
            
            return self._success_response(None, status_code=204)
            
        except Exception as e:
            _logger.exception('Error deleting LC %s', lc_id)
            return self._error_response('INTERNAL_ERROR', str(e), 500)
    
    # ====================
    # Helper Methods
    # ====================
    
    def _build_domain(self, params):
        """Build Odoo domain from query parameters."""
        domain = []
        
        # State filter
        if params.get('filter[state]'):
            domain.append(('state', '=', params['filter[state]']))
        
        # Partner filter
        if params.get('filter[partner_id]'):
            domain.append(('partner_id', '=', int(params['filter[partner_id]'])))
        
        # Date range filters
        if params.get('filter[expiry_date][gte]'):
            domain.append(('expiry_date', '>=', params['filter[expiry_date][gte]']))
        if params.get('filter[expiry_date][lte]'):
            domain.append(('expiry_date', '<=', params['filter[expiry_date][lte]']))
        
        return domain
    
    def _parse_sort(self, sort):
        """Parse sort parameter to Odoo order string."""
        fields = []
        for field in sort.split(','):
            if field.startswith('-'):
                fields.append(f'{field[1:]} DESC')
            else:
                fields.append(f'{field} ASC')
        return ', '.join(fields)
    
    def _serialize_lc(self, lc, include=None):
        """Serialize LC record to dictionary."""
        include = include or []
        
        data = {
            'id': lc.id,
            'name': lc.name,
            'lc_type': lc.lc_type,
            'state': lc.state,
            'lc_value': float(lc.lc_value) if lc.lc_value else None,
            'lc_value_bdt': float(lc.lc_value_bdt) if lc.lc_value_bdt else None,
            'currency_id': lc.currency_id.id if lc.currency_id else None,
            'partner_id': lc.partner_id.id if lc.partner_id else None,
            'expiry_date': str(lc.expiry_date) if lc.expiry_date else None,
            'opening_date': str(lc.opening_date) if lc.opening_date else None,
            'create_date': lc.create_date.isoformat() if lc.create_date else None,
            'write_date': lc.write_date.isoformat() if lc.write_date else None,
            'links': {
                'self': f'/api/v1/lcs/{lc.id}',
            }
        }
        
        # Include related data
        if 'partner' in include and lc.partner_id:
            data['partner'] = {
                'id': lc.partner_id.id,
                'name': lc.partner_id.name,
            }
        
        if 'currency' in include and lc.currency_id:
            data['currency'] = {
                'id': lc.currency_id.id,
                'name': lc.currency_id.name,
                'symbol': lc.currency_id.symbol,
            }
        
        return data
    
    def _prepare_create_values(self, data):
        """Prepare values dict for create."""
        return {
            'partner_id': data.get('partner_id'),
            'lc_value': data.get('lc_value'),
            'currency_id': data.get('currency_id'),
            'expiry_date': data.get('expiry_date'),
            'issuing_bank_id': data.get('issuing_bank_id'),
            'advising_bank_id': data.get('advising_bank_id'),
            'incoterm': data.get('incoterm'),
            'port_of_loading': data.get('port_of_loading'),
            'port_of_discharge': data.get('port_of_discharge'),
        }
    
    def _prepare_update_values(self, data):
        """Prepare values dict for update."""
        # Same as create but only include allowed fields
        allowed_fields = [
            'expiry_date', 'latest_shipment_date', 'incoterm',
            'port_of_loading', 'port_of_discharge'
        ]
        return {k: v for k, v in data.items() if k in allowed_fields}
    
    def _success_response(self, data, meta=None, status_code=200):
        """Build success response."""
        response = {
            'success': True,
            'data': data,
            'meta': {
                'request_id': request.context.get('request_id'),
                'timestamp': fields.Datetime.now().isoformat(),
                **(meta or {})
            }
        }
        return Response(
            json.dumps(response),
            status=status_code,
            content_type='application/json'
        )
    
    def _error_response(self, code, message, status_code=400, details=None):
        """Build error response."""
        response = {
            'success': False,
            'error': {
                'code': code,
                'message': message,
            },
            'meta': {
                'request_id': request.context.get('request_id'),
                'timestamp': fields.Datetime.now().isoformat(),
            }
        }
        if details:
            response['error']['details'] = details
        
        return Response(
            json.dumps(response),
            status=status_code,
            content_type='application/json'
        )
```

---

## 5. API SECURITY STANDARDS

### 5.1 Authentication

**API Key Authentication:**
```python
# models/api_key.py
class APIKey(models.Model):
    _name = 'api.key'
    _description = 'API Key for External Access'
    
    name = fields.Char(string='Name', required=True)
    key = fields.Char(string='API Key', required=True, readonly=True, copy=False)
    user_id = fields.Many2one('res.users', string='Associated User', required=True)
    active = fields.Boolean(string='Active', default=True)
    last_used_at = fields.Datetime(string='Last Used')
    expires_at = fields.Datetime(string='Expires At')
    
    @api.model
    def generate_key(self):
        """Generate secure API key."""
        return secrets.token_urlsafe(32)
    
    def is_valid(self):
        """Check if key is valid."""
        if not self.active:
            return False
        if self.expires_at and self.expires_at < fields.Datetime.now():
            return False
        return True

# auth/api_key_auth.py
class APIKeyAuth(http.Controller):
    """API Key Authentication handler."""
    
    @http.route('/api/v1/auth/token', methods=['POST'], type='json')
    def get_token(self, **kwargs):
        """Exchange API key for JWT token."""
        auth_header = request.httprequest.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('ApiKey '):
            return {'error': 'Invalid authorization header'}, 401
        
        api_key = auth_header[7:]  # Remove 'ApiKey ' prefix
        
        # Validate API key
        key_record = request.env['api.key'].sudo().search([
            ('key', '=', api_key),
            ('active', '=', True),
        ], limit=1)
        
        if not key_record or not key_record.is_valid():
            return {'error': 'Invalid or expired API key'}, 401
        
        # Generate JWT token
        token = jwt.encode(
            {
                'sub': key_record.user_id.id,
                'iat': datetime.utcnow(),
                'exp': datetime.utcnow() + timedelta(hours=1),
            },
            SECRET_KEY,
            algorithm='HS256'
        )
        
        # Update last used
        key_record.sudo().write({'last_used_at': fields.Datetime.now()})
        
        return {
            'access_token': token,
            'token_type': 'Bearer',
            'expires_in': 3600,
        }
```

### 5.2 Rate Limiting

```python
# middleware/rate_limit.py
class RateLimitMiddleware:
    """Rate limiting middleware."""
    
    RATE_LIMITS = {
        'default': {'requests': 100, 'window': 60},  # 100 req/min
        'authenticated': {'requests': 1000, 'window': 60},  # 1000 req/min
    }
    
    def process_request(self, request):
        client_id = self._get_client_id(request)
        endpoint = request.endpoint
        
        # Check rate limit
        key = f'rate_limit:{client_id}:{endpoint}'
        current = redis.incr(key)
        
        if current == 1:
            redis.expire(key, self.RATE_LIMITS['default']['window'])
        
        if current > self.RATE_LIMITS['default']['requests']:
            return Response(
                json.dumps({'error': 'Rate limit exceeded'}),
                status=429,
                headers={'Retry-After': '60'}
            )
        
        return None
```

### 5.3 Input Validation

```python
def validate_lc_create(data):
    """Validate LC creation data."""
    errors = []
    
    # Required fields
    required = ['partner_id', 'lc_value', 'currency_id', 'expiry_date']
    for field in required:
        if field not in data:
            errors.append({
                'field': field,
                'code': 'REQUIRED',
                'message': f'{field} is required'
            })
    
    # Type validation
    if 'lc_value' in data:
        try:
            value = float(data['lc_value'])
            if value <= 0:
                errors.append({
                    'field': 'lc_value',
                    'code': 'INVALID_AMOUNT',
                    'message': 'LC value must be positive'
                })
        except (TypeError, ValueError):
            errors.append({
                'field': 'lc_value',
                'code': 'INVALID_TYPE',
                'message': 'LC value must be a number'
            })
    
    # Date validation
    if 'expiry_date' in data:
        try:
            expiry = datetime.strptime(data['expiry_date'], '%Y-%m-%d').date()
            if expiry < date.today():
                errors.append({
                    'field': 'expiry_date',
                    'code': 'PAST_DATE',
                    'message': 'Expiry date must be in the future'
                })
        except ValueError:
            errors.append({
                'field': 'expiry_date',
                'code': 'INVALID_FORMAT',
                'message': 'Date must be in YYYY-MM-DD format'
            })
    
    return errors
```

---

## 6. API DOCUMENTATION STANDARDS

### 6.1 OpenAPI Specification

```yaml
# openapi.yaml
openapi: 3.0.3
info:
  title: Smart Distribution ERP API
  description: |
    RESTful API for Smart Distribution ERP system.
    
    ## Authentication
    This API uses API Key authentication. Include your API key in the
    Authorization header:
    
    ```
    Authorization: Bearer {your-api-key}
    ```
  version: 1.0.0
  contact:
    name: Unisoft Solutions
    email: support@unisoftbd.com

servers:
  - url: https://erp.smartdistributionbd.com/api/v1
    description: Production server
  - url: https://staging.smartdistributionbd.com/api/v1
    description: Staging server

security:
  - BearerAuth: []

paths:
  /lcs:
    get:
      summary: List Letters of Credit
      description: Retrieve a paginated list of LCs with optional filtering
      tags:
        - LC Management
      parameters:
        - name: page
          in: query
          description: Page number
          schema:
            type: integer
            default: 1
        - name: per_page
          in: query
          description: Items per page
          schema:
            type: integer
            default: 50
            maximum: 1000
        - name: sort
          in: query
          description: Sort field(s)
          schema:
            type: string
            default: '-create_date'
        - name: filter[state]
          in: query
          description: Filter by state
          schema:
            type: string
            enum: [draft, submitted, opened, closed]
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LCListResponse'
        '401':
          $ref: '#/components/responses/Unauthorized'
        '429':
          $ref: '#/components/responses/RateLimited'
    
    post:
      summary: Create LC
      description: Create a new Letter of Credit
      tags:
        - LC Management
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LCCreateRequest'
      responses:
        '201':
          description: LC created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/LCResponse'
        '400':
          $ref: '#/components/responses/BadRequest'
        '401':
          $ref: '#/components/responses/Unauthorized'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  
  schemas:
    LC:
      type: object
      properties:
        id:
          type: integer
          example: 123
        name:
          type: string
          example: "LC-2026-001"
        lc_type:
          type: string
          enum: [sight, usance, deferred]
          example: "sight"
        state:
          type: string
          enum: [draft, submitted, opened, closed]
          example: "opened"
        lc_value:
          type: number
          format: float
          example: 50000.00
        currency_id:
          type: integer
          example: 2
        partner_id:
          type: integer
          example: 45
        expiry_date:
          type: string
          format: date
          example: "2026-12-31"
      required:
        - id
        - name
        - lc_type
        - state
    
    LCCreateRequest:
      type: object
      properties:
        partner_id:
          type: integer
          example: 45
        lc_value:
          type: number
          format: float
          example: 50000.00
        currency_id:
          type: integer
          example: 2
        expiry_date:
          type: string
          format: date
          example: "2026-12-31"
      required:
        - partner_id
        - lc_value
        - currency_id
        - expiry_date
    
    LCResponse:
      type: object
      properties:
        success:
          type: boolean
          example: true
        data:
          $ref: '#/components/schemas/LC'
        meta:
          type: object
          properties:
            request_id:
              type: string
            timestamp:
              type: string
              format: date-time
    
    Error:
      type: object
      properties:
        success:
          type: boolean
          example: false
        error:
          type: object
          properties:
            code:
              type: string
              example: "VALIDATION_ERROR"
            message:
              type: string
              example: "Validation failed"
            details:
              type: array
              items:
                type: object
                properties:
                  field:
                    type: string
                  code:
                    type: string
                  message:
                    type: string
  
  responses:
    BadRequest:
      description: Invalid request
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Error'
    
    Unauthorized:
      description: Authentication required
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Error'
    
    RateLimited:
      description: Too many requests
      headers:
        Retry-After:
          description: Seconds to wait before retry
          schema:
            type: integer
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Error'
```

---

## 7. API TESTING STANDARDS

### 7.1 Unit Testing APIs

```python
# tests/test_lc_api.py
from odoo.tests.common import HttpCase
import json

class TestLCAPI(HttpCase):
    """Test cases for LC API endpoints."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLCAPI, cls).setUpClass()
        cls.api_key = cls.env['api.key'].create({
            'name': 'Test API Key',
            'user_id': cls.env.ref('base.user_admin').id,
        })
        cls.partner = cls.env.ref('base.res_partner_1')
        cls.currency = cls.env.ref('base.USD')
    
    def test_list_lcs_success(self):
        """Test successful LC listing."""
        response = self.url_open(
            '/api/v1/lcs',
            headers={'Authorization': f'Bearer {self.api_key.key}'}
        )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertTrue(data['success'])
        self.assertIn('data', data)
        self.assertIn('pagination', data)
    
    def test_list_lcs_unauthorized(self):
        """Test LC listing without authentication."""
        response = self.url_open('/api/v1/lcs')
        
        self.assertEqual(response.status_code, 401)
    
    def test_create_lc_success(self):
        """Test successful LC creation."""
        payload = {
            'partner_id': self.partner.id,
            'lc_value': 50000.0,
            'currency_id': self.currency.id,
            'expiry_date': '2026-12-31',
        }
        
        response = self.url_open(
            '/api/v1/lcs',
            data=json.dumps(payload),
            headers={
                'Authorization': f'Bearer {self.api_key.key}',
                'Content-Type': 'application/json',
            },
            method='POST'
        )
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.content)
        self.assertTrue(data['success'])
        self.assertEqual(data['data']['lc_value'], 50000.0)
    
    def test_create_lc_validation_error(self):
        """Test LC creation with invalid data."""
        payload = {
            'partner_id': self.partner.id,
            'lc_value': -1000,  # Invalid negative value
            'currency_id': self.currency.id,
            'expiry_date': '2026-12-31',
        }
        
        response = self.url_open(
            '/api/v1/lcs',
            data=json.dumps(payload),
            headers={
                'Authorization': f'Bearer {self.api_key.key}',
                'Content-Type': 'application/json',
            },
            method='POST'
        )
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertFalse(data['success'])
        self.assertEqual(data['error']['code'], 'VALIDATION_ERROR')
```

### 7.2 Postman Collection

```json
{
  "info": {
    "name": "Smart Distribution ERP API",
    "description": "API collection for testing",
    "version": "1.0.0"
  },
  "item": [
    {
      "name": "LC Management",
      "item": [
        {
          "name": "List LCs",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{api_key}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/v1/lcs?page=1&per_page=50",
              "host": ["{{base_url}}"],
              "path": ["api", "v1", "lcs"],
              "query": [
                {"key": "page", "value": "1"},
                {"key": "per_page", "value": "50"}
              ]
            }
          }
        },
        {
          "name": "Create LC",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{api_key}}"
              },
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"partner_id\": 45,\n  \"lc_value\": 50000,\n  \"currency_id\": 2,\n  \"expiry_date\": \"2026-12-31\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/v1/lcs",
              "host": ["{{base_url}}"],
              "path": ["api", "v1", "lcs"]
            }
          }
        }
      ]
    }
  ],
  "variable": [
    {
      "key": "base_url",
      "value": "https://erp.smartdistributionbd.com"
    },
    {
      "key": "api_key",
      "value": "your-api-key-here"
    }
  ]
}
```

---

## 8. EXTERNAL INTEGRATION APIS

### 8.1 Bangladesh Bank Exchange Rate API

```python
class BangladeshBankConnector(models.Model):
    _name = 'bangladesh.bank.connector'
    _description = 'Bangladesh Bank API Connector'
    
    api_url = fields.Char(string='API URL', required=True,
        default='https://www.bb.org.bd/econdata/exchangerate.php')
    last_sync = fields.Datetime(string='Last Sync')
    
    def sync_exchange_rates(self):
        """Fetch exchange rates from Bangladesh Bank."""
        try:
            response = requests.get(
                self.api_url,
                timeout=30,
                headers={'Accept': 'application/xml'}
            )
            response.raise_for_status()
            
            # Parse XML response
            root = ET.fromstring(response.content)
            
            for currency_node in root.findall('.//currency'):
                code = currency_node.find('iso_code').text
                rate = float(currency_node.find('rate').text)
                date_str = currency_node.find('date').text
                
                currency = self.env['res.currency'].search([
                    ('name', '=', code)
                ], limit=1)
                
                if currency:
                    self.env['res.currency.rate'].create({
                        'currency_id': currency.id,
                        'name': fields.Date.today(),
                        'rate': 1.0 / rate,  # Convert to Odoo format
                        'company_id': self.env.company.id,
                    })
            
            self.last_sync = fields.Datetime.now()
            
        except requests.exceptions.RequestException as e:
            _logger.error('Failed to sync exchange rates: %s', e)
            raise UserError(_('Failed to connect to Bangladesh Bank API'))
```

### 8.2 E-commerce Platform Integration

```python
class EcommerceConnector(models.Model):
    _name = 'ecommerce.connector'
    _description = 'E-commerce Platform Connector'
    
    name = fields.Char(string='Name', required=True)
    platform = fields.Selection([
        ('daraz', 'Daraz'),
        ('evaly', 'Evaly'),
        ('chaldal', 'Chaldal'),
    ], required=True)
    api_base_url = fields.Char(string='API Base URL', required=True)
    api_key = fields.Char(string='API Key', required=True)
    webhook_secret = fields.Char(string='Webhook Secret')
    active = fields.Boolean(default=True)
    
    def fetch_orders(self, since_date=None):
        """Fetch orders from e-commerce platform."""
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json',
        }
        
        params = {}
        if since_date:
            params['since'] = since_date.isoformat()
        
        response = requests.get(
            f'{self.api_base_url}/orders',
            headers=headers,
            params=params,
            timeout=30
        )
        response.raise_for_status()
        
        return response.json()['orders']
    
    def process_webhook(self, payload, signature):
        """Process incoming webhook from e-commerce platform."""
        # Verify signature
        expected_signature = hmac.new(
            self.webhook_secret.encode(),
            payload,
            hashlib.sha256
        ).hexdigest()
        
        if not hmac.compare_digest(signature, expected_signature):
            raise ValidationError(_('Invalid webhook signature'))
        
        data = json.loads(payload)
        event_type = data.get('event')
        
        if event_type == 'order.created':
            self._handle_order_created(data['order'])
        elif event_type == 'order.updated':
            self._handle_order_updated(data['order'])
        
        return True
```

---

## 9. APPENDICES

### Appendix A: API Versioning Strategy

```
/api/v1/lcs           # Current stable version
/api/v2/lcs           # Next major version (breaking changes)

Deprecation headers:
Deprecation: true
Sunset: Sat, 31 Dec 2026 23:59:59 GMT
Link: </api/v2/lcs>; rel="successor-version"
```

### Appendix B: Error Code Reference

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_REQUEST` | 400 | Malformed request |
| `VALIDATION_ERROR` | 400 | Validation failed |
| `UNAUTHORIZED` | 401 | Authentication required |
| `FORBIDDEN` | 403 | Insufficient permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `CONFLICT` | 409 | Resource conflict |
| `RATE_LIMITED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Server error |

---

**End of Document - DEV-005 API Design and Documentation Standards**
