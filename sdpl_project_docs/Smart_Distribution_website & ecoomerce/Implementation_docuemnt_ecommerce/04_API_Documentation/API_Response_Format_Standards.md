# API Response Format Standards

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Response Structure](#response-structure)
3. [Success Responses](#success-responses)
4. [Error Responses](#error-responses)
5. [Data Types and Formats](#data-types-and-formats)
6. [Pagination Format](#pagination-format)
7. [Metadata Standards](#metadata-standards)
8. [Field Naming Conventions](#field-naming-conventions)
9. [Null and Empty Values](#null-and-empty-values)
10. [Localization](#localization)
11. [Code Examples](#code-examples)

---

## Overview

This document defines the standard response formats for all API endpoints in the Smart Distribution E-Commerce platform. Consistent response formats ensure predictable integration experiences and easier client development.

### Design Principles

- **Consistency:** All responses follow the same structure
- **Completeness:** Include all necessary information
- **Clarity:** Clear and descriptive field names
- **Predictability:** Same fields present in similar contexts

---

## Response Structure

### Universal Response Wrapper

Every API response follows this structure:

```json
{
  "success": boolean,
  "data": object | array | null,
  "error": object | null,
  "meta": object
}
```

### Response Types

| Type | `success` | `data` | `error` |
|------|-----------|--------|---------|
| Success | `true` | Present | `null` |
| Error | `false` | `null` | Present |

---

## Success Responses

### Single Resource Response

```json
{
  "success": true,
  "data": {
    "id": 123,
    "name": "Nannys Baby Diapers Size 4",
    "created_at": "2026-01-15T10:30:00+06:00"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00",
    "api_version": "v1"
  }
}
```

### Collection Response

```json
{
  "success": true,
  "data": [
    {
      "id": 123,
      "name": "Product 1"
    },
    {
      "id": 124,
      "name": "Product 2"
    }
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
    "next": "/api/v1/products?page=2",
    "self": "/api/v1/products?page=1"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00",
    "api_version": "v1"
  }
}
```

### Empty Collection Response

```json
{
  "success": true,
  "data": [],
  "pagination": {
    "total": 0,
    "per_page": 20,
    "current_page": 1,
    "last_page": 1,
    "from": null,
    "to": null,
    "has_more": false
  },
  "links": {
    "first": "/api/v1/products?page=1",
    "last": "/api/v1/products?page=1",
    "prev": null,
    "next": null,
    "self": "/api/v1/products?page=1"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

### Operation Response (Create/Update/Delete)

```json
{
  "success": true,
  "data": {
    "id": "SO-2026-000123",
    "message": "Order created successfully",
    "resource": {
      "id": "SO-2026-000123",
      "status": "pending"
    }
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

---

## Error Responses

### Standard Error Format

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error description",
    "details": {
      // Error-specific details
    },
    "help_url": "https://docs.smartdistributionbd.com/errors/ERROR_CODE"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

### Validation Error Format

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "VAL_VALIDATION_ERROR",
    "message": "The request data is invalid",
    "details": {
      "fields": [
        {
          "field": "email",
          "code": "VAL_INVALID_EMAIL",
          "message": "Invalid email format",
          "value": "invalid-email"
        },
        {
          "field": "phone",
          "code": "VAL_REQUIRED_FIELD",
          "message": "Phone number is required"
        },
        {
          "field": "quantity",
          "code": "VAL_OUT_OF_RANGE",
          "message": "Quantity must be between 1 and 100",
          "value": 150,
          "constraints": {
            "min": 1,
            "max": 100
          }
        }
      ]
    },
    "help_url": "https://docs.smartdistributionbd.com/errors/VAL_VALIDATION_ERROR"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

### Multiple Errors Format

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "MULTIPLE_ERRORS",
    "message": "Multiple errors occurred",
    "details": {
      "errors": [
        {
          "code": "INV_OUT_OF_STOCK",
          "message": "Product A is out of stock",
          "product_id": 123
        },
        {
          "code": "INV_INSUFFICIENT_STOCK",
          "message": "Only 2 units available for Product B",
          "product_id": 124,
          "requested": 5,
          "available": 2
        }
      ]
    }
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

---

## Data Types and Formats

### Standard Data Types

| Type | Format | Example | Notes |
|------|--------|---------|-------|
| **string** | JSON string | `"Hello"` | UTF-8 encoded |
| **integer** | JSON number | `123` | No decimals |
| **number** | JSON number | `99.99` | Float/Decimal |
| **boolean** | JSON boolean | `true`, `false` | |
| **null** | JSON null | `null` | Explicitly nullable |
| **array** | JSON array | `[1, 2, 3]` | Homogeneous items |
| **object** | JSON object | `{"key": "value"}` | Key-value pairs |

### Special Formats

| Format | Pattern | Example |
|--------|---------|---------|
| **date** | ISO 8601 Date | `"2026-02-08"` |
| **datetime** | ISO 8601 DateTime | `"2026-02-08T12:30:45+06:00"` |
| **timestamp** | Unix timestamp | `1707402000` |
| **email** | RFC 5322 | `"user@example.com"` |
| **phone** | E.164 | `"+8801712345678"` |
| **currency** | Decimal with 2 places | `99.99` |
| **url** | RFC 3986 | `"https://example.com"` |
| **uuid** | RFC 4122 | `"550e8400-e29b-41d4-a716-446655440000"` |
| **id** | String identifier | `"SO-2026-000123"` |

### Currency Format

```json
{
  "amount": 1250.50,
  "currency": "BDT",
  "formatted": "৳1,250.50"
}
```

### Phone Number Format

```json
{
  "phone": "+8801712345678",
  "formatted": "+880 1712-345678",
  "national": "01712-345678",
  "country_code": "BD"
}
```

---

## Pagination Format

### Standard Pagination Object

```json
{
  "pagination": {
    "total": 150,
    "count": 20,
    "per_page": 20,
    "current_page": 1,
    "last_page": 8,
    "from": 1,
    "to": 20,
    "has_more": true,
    "has_less": false
  }
}
```

### Pagination Fields

| Field | Type | Description |
|-------|------|-------------|
| `total` | integer | Total items available |
| `count` | integer | Items in current response |
| `per_page` | integer | Items per page requested |
| `current_page` | integer | Current page number |
| `last_page` | integer | Last available page |
| `from` | integer | Index of first item (1-based) |
| `to` | integer | Index of last item |
| `has_more` | boolean | More pages available |
| `has_less` | boolean | Previous pages available |

### Link Relations

```json
{
  "links": {
    "self": "/api/v1/products?page=3&per_page=20",
    "first": "/api/v1/products?page=1&per_page=20",
    "last": "/api/v1/products?page=8&per_page=20",
    "prev": "/api/v1/products?page=2&per_page=20",
    "next": "/api/v1/products?page=4&per_page=20"
  }
}
```

### Cursor-Based Pagination (Alternative)

```json
{
  "data": [...],
  "pagination": {
    "has_more": true,
    "next_cursor": "eyJpZCI6MTIzfQ==",
    "prev_cursor": "eyJpZCI6NDU2fQ=="
  },
  "links": {
    "next": "/api/v1/products?cursor=eyJpZCI6MTIzfQ==",
    "prev": "/api/v1/products?cursor=eyJpZCI6NDU2fQ=="
  }
}
```

---

## Metadata Standards

### Meta Object

Every response includes a `meta` object with request metadata:

```json
{
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00",
    "api_version": "v1",
    "timezone": "Asia/Dhaka",
    "locale": "en",
    "execution_time_ms": 45
  }
}
```

### Meta Fields

| Field | Type | Description |
|-------|------|-------------|
| `request_id` | string | Unique request identifier |
| `timestamp` | datetime | Response timestamp (ISO 8601) |
| `api_version` | string | API version serving request |
| `timezone` | string | Server timezone |
| `locale` | string | Response locale |
| `execution_time_ms` | integer | Request processing time |

### Deprecation Metadata

```json
{
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00",
    "deprecation": {
      "deprecated": true,
      "sunset_date": "2027-02-08",
      "migration_guide": "https://docs.smartdistributionbd.com/migration/v1-to-v2"
    }
  }
}
```

---

## Field Naming Conventions

### Naming Rules

| Rule | Example | Notes |
|------|---------|-------|
| **snake_case** | `created_at`, `order_items` | All field names |
| **lowercase** | `id`, `name` | No uppercase |
| **no abbreviations** | `customer_id` not `cust_id` | Unless standard (ID, URL) |
| **singular for single** | `product` | Single resource |
| **plural for collection** | `products` | Array of resources |
| **verb for action** | `is_active`, `has_children` | Boolean fields |
| **timestamp suffix** | `_at` for timestamps | `created_at`, `updated_at` |

### Standard Field Names

| Field | Usage | Example |
|-------|-------|---------|
| `id` | Unique identifier | `"SO-2026-001"` |
| `name` | Display name | `"Nannys Diapers"` |
| `description` | Long description | `"Premium quality..."` |
| `status` | Current status | `"active"`, `"pending"` |
| `created_at` | Creation timestamp | `"2026-02-08T10:00:00Z"` |
| `updated_at` | Last update timestamp | `"2026-02-08T12:00:00Z"` |
| `deleted_at` | Deletion timestamp (soft delete) | `"2026-02-08T12:00:00Z"` or `null` |
| `metadata` | Additional unstructured data | `{}` |

---

## Null and Empty Values

### Handling Guidelines

| Scenario | Value | Example |
|----------|-------|---------|
| **Missing optional field** | `null` | `"middle_name": null` |
| **Empty string** | `""` | `"notes": ""` |
| **Empty array** | `[]` | `"tags": []` |
| **Empty object** | `{}` | `"metadata": {}` |
| **Zero value** | `0` or `0.00` | `"quantity": 0` |
| **False boolean** | `false` | `"is_active": false` |

### Field Presence Rules

```json
{
  "id": 123,
  "name": "Product",
  "description": null,        // Optional field, null when not set
  "optional_field_absent": null,  // Present with null value
  "empty_array": [],          // Present, empty array
  "empty_string": "",         // Present, empty string
  "false_boolean": false,     // Present, false value
  "zero_number": 0            // Present, zero value
}
```

---

## Localization

### Response Localization

**Request Header:**
```
Accept-Language: bn
```

**Localized Response:**
```json
{
  "success": true,
  "data": {
    "id": 123,
    "name": "ন্যানিস বেবি ডায়াপার",
    "description": "উচ্চমানের শিশু ডায়াপার"
  },
  "meta": {
    "locale": "bn",
    "timezone": "Asia/Dhaka"
  }
}
```

### Number Formatting

```json
{
  "amount": 1250.50,
  "formatted": {
    "en": "1,250.50",
    "bn": "১,২৫০.৫০"
  }
}
```

---

## Code Examples

### Python Response Builder

```python
from datetime import datetime
from typing import Any, Dict, List, Optional
import uuid

class APIResponseBuilder:
    def __init__(self):
        self.request_id = str(uuid.uuid4())
        self.timestamp = datetime.utcnow().isoformat() + "Z"
    
    def success(
        self,
        data: Any,
        pagination: Optional[Dict] = None,
        links: Optional[Dict] = None
    ) -> Dict:
        response = {
            "success": True,
            "data": data,
            "meta": {
                "request_id": self.request_id,
                "timestamp": self.timestamp,
                "api_version": "v1"
            }
        }
        
        if pagination:
            response["pagination"] = pagination
        
        if links:
            response["links"] = links
            
        return response
    
    def error(
        self,
        code: str,
        message: str,
        details: Optional[Dict] = None,
        status_code: int = 400
    ) -> Dict:
        return {
            "success": False,
            "data": None,
            "error": {
                "code": code,
                "message": message,
                "details": details or {},
                "help_url": f"https://docs.smartdistributionbd.com/errors/{code}"
            },
            "meta": {
                "request_id": self.request_id,
                "timestamp": self.timestamp
            }
        }
    
    def paginated(
        self,
        items: List,
        total: int,
        page: int,
        per_page: int,
        base_url: str
    ) -> Dict:
        last_page = (total + per_page - 1) // per_page
        from_idx = (page - 1) * per_page + 1
        to_idx = min(page * per_page, total)
        
        pagination = {
            "total": total,
            "count": len(items),
            "per_page": per_page,
            "current_page": page,
            "last_page": last_page,
            "from": from_idx if items else None,
            "to": to_idx if items else None,
            "has_more": page < last_page
        }
        
        links = {
            "self": f"{base_url}?page={page}&per_page={per_page}",
            "first": f"{base_url}?page=1&per_page={per_page}",
            "last": f"{base_url}?page={last_page}&per_page={per_page}",
            "prev": f"{base_url}?page={page-1}&per_page={per_page}" if page > 1 else None,
            "next": f"{base_url}?page={page+1}&per_page={per_page}" if page < last_page else None
        }
        
        return self.success(items, pagination, links)

# Usage
builder = APIResponseBuilder()

# Success response
response = builder.success({
    "id": 123,
    "name": "Product Name"
})

# Paginated response
products = [/* array of products */]
response = builder.paginated(
    items=products,
    total=150,
    page=1,
    per_page=20,
    base_url="/api/v1/products"
)

# Error response
response = builder.error(
    code="RES_NOT_FOUND",
    message="Product not found",
    details={"product_id": 999},
    status_code=404
)
```

### TypeScript Response Types

```typescript
// types/api.ts

export interface APIResponse<T> {
  success: boolean;
  data: T | null;
  error: APIError | null;
  meta: APIMeta;
  pagination?: PaginationInfo;
  links?: LinksInfo;
}

export interface APIError {
  code: string;
  message: string;
  details: Record<string, any>;
  help_url?: string;
}

export interface APIMeta {
  request_id: string;
  timestamp: string;
  api_version: string;
  timezone?: string;
  locale?: string;
  execution_time_ms?: number;
  deprecation?: DeprecationInfo;
}

export interface PaginationInfo {
  total: number;
  count: number;
  per_page: number;
  current_page: number;
  last_page: number;
  from: number | null;
  to: number | null;
  has_more: boolean;
  has_less: boolean;
}

export interface LinksInfo {
  self: string;
  first: string;
  last: string;
  prev: string | null;
  next: string | null;
}

export interface DeprecationInfo {
  deprecated: boolean;
  sunset_date: string;
  migration_guide: string;
}

// Generic API client
export async function apiRequest<T>(
  url: string,
  options?: RequestInit
): Promise<APIResponse<T>> {
  const response = await fetch(url, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers
    }
  });
  
  const data: APIResponse<T> = await response.json();
  
  if (!data.success) {
    throw new APIException(data.error!);
  }
  
  return data;
}

class APIException extends Error {
  constructor(public error: APIError) {
    super(error.message);
    this.name = 'APIException';
  }
}
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial standards |
| 1.0 | Feb 8, 2026 | Technical Team | Complete format specification |

---

## Related Documents

- RESTful API Specification Document
- API Error Codes and Messages
