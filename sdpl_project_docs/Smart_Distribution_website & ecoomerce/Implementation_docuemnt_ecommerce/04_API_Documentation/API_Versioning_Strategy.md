# API Versioning Strategy

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Versioning Principles](#versioning-principles)
3. [Versioning Scheme](#versioning-scheme)
4. [URL Versioning](#url-versioning)
5. [Breaking vs Non-Breaking Changes](#breaking-vs-non-breaking-changes)
6. [Version Lifecycle](#version-lifecycle)
7. [Deprecation Policy](#deprecation-policy)
8. [Migration Guide](#migration-guide)
9. [Implementation](#implementation)
10. [Communication Plan](#communication-plan)

---

## Overview

This document defines the API versioning strategy for the Smart Distribution E-Commerce platform to ensure backward compatibility while enabling continuous evolution of the API.

### Versioning Goals

- **Stability:** Existing integrations continue to work
- **Evolution:** New features can be added without disruption
- **Clarity:** Clear communication of changes
- **Planning:** Sufficient notice for migrations

---

## Versioning Principles

### 1. Semantic Versioning for API

The API follows semantic versioning principles:

```
MAJOR.MINOR.PATCH

MAJOR - Breaking changes (new URL version)
MINOR - New features, backward compatible
PATCH - Bug fixes, backward compatible
```

### 2. Breaking Change Definition

A change is considered **breaking** if it:
- Removes or renames an endpoint
- Removes or renames a field in request/response
- Changes field data types
- Changes authentication requirements
- Modifies default behaviors
- Removes enum values
- Changes error response format

A change is **non-breaking** if it:
- Adds new endpoints
- Adds optional request parameters
- Adds new fields to responses
- Adds new enum values
- Expands request payload acceptance

---

## Versioning Scheme

### Current Versions

| Version | Status | Base URL | Support Until |
|---------|--------|----------|---------------|
| v1 | Current | `/v1` | TBD (minimum 24 months) |
| v2 | Planned | `/v2` | - |

### Version URL Structure

```
https://api.smartdistributionbd.com/v1/products
                      │    │
                      │    └── Version path segment
                      └─────── Base domain
```

### Version Discovery

**Endpoint:** `GET /versions`

**Response:**
```json
{
  "success": true,
  "data": {
    "current_version": "v1",
    "versions": [
      {
        "version": "v1",
        "status": "current",
        "base_url": "https://api.smartdistributionbd.com/v1",
        "documentation_url": "https://docs.smartdistributionbd.com/v1",
        "supported_until": "2028-02-08",
        "deprecated": false
      }
    ],
    "changelog_url": "https://docs.smartdistributionbd.com/changelog"
  }
}
```

---

## URL Versioning

### Why URL Versioning?

URL versioning is chosen over header-based versioning for:
- **Visibility:** Version is clear in the URL
- **Caching:** CDN and proxy caching works correctly
- **Debugging:** Easy to identify API version in logs
- **Developer Experience:** Explicit in code and documentation

### Alternative Approaches (Not Used)

| Approach | Pros | Cons | Status |
|----------|------|------|--------|
| Header (`Accept: v1+json`) | Clean URLs | Harder to debug | Not used |
| Query Param (`?v=1`) | Simple | Pollutes caching | Not used |
| Content Negotiation | RESTful | Complex | Not used |

---

## Breaking vs Non-Breaking Changes

### Breaking Changes (Requires New Version)

```python
# BREAKING: Removing a field
# v1 Response
{
  "id": 123,
  "name": "Product",
  "old_field": "value"  # Removed in v2
}

# v2 Response
{
  "id": 123,
  "name": "Product"
}
```

```python
# BREAKING: Changing field type
# v1
{
  "price": "99.99"  # String
}

# v2
{
  "price": 99.99  # Number - BREAKING
}
```

```python
# BREAKING: Renaming endpoint
# v1: GET /products/{id}
# v2: GET /items/{id}  # Endpoint renamed
```

### Non-Breaking Changes (Same Version)

```python
# NON-BREAKING: Adding new field
# v1.0 Response
{
  "id": 123,
  "name": "Product"
}

# v1.1 Response (adds optional field)
{
  "id": 123,
  "name": "Product",
  "new_field": "value"  # New field added
}
```

```python
# NON-BREAKING: Adding new endpoint
# v1.0: GET /products
# v1.1: GET /products + GET /products/new-endpoint
```

```python
# NON-BREAKING: Adding optional parameter
# v1.0: GET /products
# v1.1: GET /products?new_param=value (optional)
```

---

## Version Lifecycle

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   DRAFT     │───>│   BETA      │───>│   CURRENT   │───>│ DEPRECATED  │
│  (Internal) │    │  (Limited)  │    │  (Stable)   │    │  (Sunset)   │
└─────────────┘    └─────────────┘    └─────────────┘    └──────┬──────┘
                                                                  │
                                                                  ▼
                                                           ┌─────────────┐
                                                           │  RETIRED    │
                                                           │  (Removed)  │
                                                           └─────────────┘
```

### Status Definitions

| Status | Description | SLA | Documentation |
|--------|-------------|-----|---------------|
| **Draft** | Internal development only | None | Internal only |
| **Beta** | Available for testing | Best effort | Beta docs |
| **Current** | Production ready | Full SLA | Full docs |
| **Deprecated** | Maintenance mode only | Critical fixes only | Deprecation notice |
| **Retired** | No longer available | None | Migration guide only |

### Version Timeline

```
Timeline:
───────────────────────────────────────────────────────────────────>

v1.0 (Launch)
    │
    ├── v1.1 (New features)
    │
    ├── v1.2 (New features)
    │
    │   v2.0 Beta
    │     │
    │     ├── v2.0 RC
    │     │
v1.3    │   v2.0 (Current)
  │      │     │
  │      │     ├── v2.1
  │      │     │
  │      │   v1 Deprecated
  │      │     │
  │      │     ▼
  │    v1 Retired
  │      │
  │    v2.2
  │
  ▼
```

---

## Deprecation Policy

### Deprecation Timeline

| Phase | Duration | Actions |
|-------|----------|---------|
| **Announcement** | Month 0 | Deprecation notice, migration guide published |
| **Warning Period** | Months 1-6 | Warning headers in responses, documentation updates |
| **Grace Period** | Months 7-12 | Continued support, increased warnings |
| **Sunset** | Month 12 | API version retired |

### Deprecation Headers

**Warning Header (6 months before sunset):**
```http
Deprecation: true
Sunset: Sat, 08 Feb 2027 00:00:00 GMT
Link: </v2/products>; rel="successor-version"
Warning: 299 - "API version v1 is deprecated. Migrate to v2 by 2027-02-08."
```

**Response Body:**
```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "api_version": "v1",
    "deprecation": {
      "deprecated": true,
      "sunset_date": "2027-02-08",
      "migration_guide": "https://docs.smartdistributionbd.com/migration/v1-to-v2",
      "successor_version": "v2"
    }
  }
}
```

---

## Migration Guide

### v1 to v2 Migration Guide (Template)

#### Breaking Changes

| Change | v1 | v2 | Migration |
|--------|-----|-----|-----------|
| Product ID type | Integer | String | Update parsing |
| Price field | String | Number | Remove parsing |
| Order status values | `pending` | `order_pending` | Update comparisons |
| Date format | ISO 8601 | Unix timestamp | Add conversion |

#### Migration Checklist

- [ ] Update API base URL from `/v1` to `/v2`
- [ ] Review all API calls for breaking changes
- [ ] Update data type parsing
- [ ] Test in staging environment
- [ ] Deploy to production
- [ ] Monitor for errors

### SDK Version Compatibility

| SDK Version | API Version | Status |
|-------------|-------------|--------|
| sd-python 1.x | v1 | Current |
| sd-python 2.x | v2 | Planned |
| sd-js 1.x | v1 | Current |
| sd-js 2.x | v2 | Planned |

---

## Implementation

### Flask/FastAPI Version Routing

```python
from fastapi import FastAPI, APIRouter
from fastapi_versioning import VersionedFastAPI, version

app = FastAPI()

# v1 routes
v1_router = APIRouter(prefix="/v1")

@v1_router.get("/products")
@version(1)
async def get_products_v1():
    return {"version": "v1", "products": []}

# v2 routes  
v2_router = APIRouter(prefix="/v2")

@v2_router.get("/products")
@version(2)
async def get_products_v2():
    return {"version": "v2", "products": [], "new_field": "value"}

# Register routes
app.include_router(v1_router)
app.include_router(v2_router)

# Versioned API
app = VersionedFastAPI(app, version_format="{major}", prefix_format="/v{major}")
```

### Odoo Controller Versioning

```python
from odoo import http
from odoo.http import request

class ProductAPIController(http.Controller):
    
    @http.route('/api/v1/products', type='json', auth='public', methods=['GET'])
    def get_products_v1(self, **kwargs):
        """v1 API - Legacy format"""
        products = request.env['product.template'].sudo().search([])
        return {
            'success': True,
            'data': [{
                'id': p.id,
                'name': p.name,
                'price': str(p.list_price),  # String in v1
            } for p in products]
        }
    
    @http.route('/api/v2/products', type='json', auth='public', methods=['GET'])
    def get_products_v2(self, **kwargs):
        """v2 API - New format"""
        products = request.env['product.template'].sudo().search([])
        return {
            'success': True,
            'data': [{
                'id': str(p.id),  # String in v2
                'name': p.name,
                'price': p.list_price,  # Number in v2
                'currency': 'BDT',
                'updated_at': p.write_date.isoformat(),
            } for p in products],
            'meta': {
                'api_version': 'v2'
            }
        }
```

### Version Middleware

```python
class VersionMiddleware:
    def __init__(self, app):
        self.app = app
    
    async def __call__(self, scope, receive, send):
        # Extract version from path
        path = scope.get('path', '')
        version = None
        
        if path.startswith('/v1/'):
            version = 'v1'
        elif path.startswith('/v2/'):
            version = 'v2'
        
        # Add version to scope for downstream use
        scope['api_version'] = version
        
        # Check deprecation
        if version == 'v1':
            original_send = send
            
            async def deprecation_send(message):
                if message['type'] == 'http.response.start':
                    headers = message.get('headers', [])
                    headers.append((b'deprecation', b'true'))
                    headers.append((b'sunset', b'Sat, 08 Feb 2027 00:00:00 GMT'))
                    message['headers'] = headers
                await original_send(message)
            
            send = deprecation_send
        
        await self.app(scope, receive, send)
```

---

## Communication Plan

### Announcement Channels

| Channel | Purpose | Timing |
|---------|---------|--------|
| Developer Newsletter | Major version announcements | 6 months before |
| API Documentation | Deprecation notices | Ongoing |
| Response Headers | Real-time deprecation status | Real-time |
| Status Page | API status and versions | Always |
| SDK Releases | Migration support | With new versions |

### Notification Template

```
Subject: [ACTION REQUIRED] Smart Distribution API v2 Coming Soon

Dear Developer,

We're excited to announce Smart Distribution API v2, launching on March 1, 2026.

What's New:
- Improved performance (2x faster response times)
- New product search capabilities
- Enhanced order management features
- Better error messages

Timeline:
- Feb 1: v2 Beta available for testing
- Mar 1: v2 General Availability
- Mar 1: v1 Deprecation begins
- Mar 1, 2027: v1 Retirement

Migration Guide: https://docs.smartdistributionbd.com/migration/v1-to-v2
Support: tech-support@smartdistributionbd.com

Best regards,
Smart Distribution Technical Team
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial strategy |
| 1.0 | Feb 8, 2026 | Technical Team | Complete versioning guide |

---

## Related Documents

- RESTful API Specification Document
- API Endpoint Catalog
- API Deprecation Policy
