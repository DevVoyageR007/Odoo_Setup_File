# API Error Codes and Messages

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Error Response Format](#error-response-format)
2. [Error Code Structure](#error-code-structure)
3. [Authentication Errors](#authentication-errors)
4. [Validation Errors](#validation-errors)
5. [Resource Errors](#resource-errors)
6. [Payment Errors](#payment-errors)
7. [Inventory Errors](#inventory-errors)
8. [External Service Errors](#external-service-errors)
9. [Rate Limit Errors](#rate-limit-errors)
10. [System Errors](#system-errors)
11. [Error Handling Best Practices](#error-handling-best-practices)

---

## Error Response Format

All API errors follow a consistent format:

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {
      // Additional error-specific details
    },
    "help_url": "https://docs.smartdistributionbd.com/errors/ERROR_CODE"
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

---

## Error Code Structure

### Code Format

```
[CATEGORY]_[SPECIFIC_ERROR]
```

### Categories

| Prefix | Category | Example |
|--------|----------|---------|
| `AUTH` | Authentication | `AUTH_INVALID_CREDENTIALS` |
| `VAL` | Validation | `VAL_REQUIRED_FIELD` |
| `RES` | Resource | `RES_NOT_FOUND` |
| `PAY` | Payment | `PAY_INSUFFICIENT_FUNDS` |
| `INV` | Inventory | `INV_OUT_OF_STOCK` |
| `EXT` | External Service | `EXT_GATEWAY_TIMEOUT` |
| `RATE` | Rate Limiting | `RATE_LIMIT_EXCEEDED` |
| `SYS` | System | `SYS_INTERNAL_ERROR` |

---

## Authentication Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `AUTH_INVALID_CREDENTIALS` | 401 | Invalid email or password | Check credentials and retry |
| `AUTH_TOKEN_EXPIRED` | 401 | Access token has expired | Refresh token or re-authenticate |
| `AUTH_TOKEN_INVALID` | 401 | Invalid or malformed token | Check token format |
| `AUTH_TOKEN_REVOKED` | 401 | Token has been revoked | Re-authenticate |
| `AUTH_INSUFFICIENT_SCOPE` | 403 | Insufficient permissions | Request additional scopes |
| `AUTH_ACCOUNT_DISABLED` | 403 | Account has been disabled | Contact support |
| `AUTH_ACCOUNT_NOT_VERIFIED` | 403 | Account not verified | Complete verification |
| `AUTH_MFA_REQUIRED` | 403 | Multi-factor authentication required | Complete MFA challenge |
| `AUTH_OAUTH_ERROR` | 400 | OAuth authentication failed | Check OAuth configuration |
| `AUTH_API_KEY_INVALID` | 401 | Invalid API key | Verify API key |
| `AUTH_API_KEY_EXPIRED` | 401 | API key has expired | Generate new API key |
| `AUTH_OTP_INVALID` | 400 | Invalid or expired OTP | Request new OTP |
| `AUTH_OTP_MAX_ATTEMPTS` | 429 | Maximum OTP attempts exceeded | Wait before retrying |

### Authentication Error Examples

**Invalid Credentials:**
```json
{
  "success": false,
  "error": {
    "code": "AUTH_INVALID_CREDENTIALS",
    "message": "The email or password you entered is incorrect",
    "details": {
      "field": "credentials",
      "attempts_remaining": 3
    }
  }
}
```

**Token Expired:**
```json
{
  "success": false,
  "error": {
    "code": "AUTH_TOKEN_EXPIRED",
    "message": "Your session has expired. Please log in again.",
    "details": {
      "expired_at": "2026-02-08T11:30:00Z",
      "refreshable": true
    }
  }
}
```

---

## Validation Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `VAL_INVALID_INPUT` | 400 | Invalid input data | Check request format |
| `VAL_REQUIRED_FIELD` | 422 | Required field missing | Provide required field |
| `VAL_INVALID_FORMAT` | 422 | Invalid field format | Check field format |
| `VAL_INVALID_TYPE` | 422 | Invalid data type | Use correct data type |
| `VAL_OUT_OF_RANGE` | 422 | Value out of allowed range | Adjust value |
| `VAL_INVALID_EMAIL` | 422 | Invalid email format | Provide valid email |
| `VAL_INVALID_PHONE` | 422 | Invalid phone number | Use valid Bangladesh format |
| `VAL_PASSWORD_WEAK` | 422 | Password does not meet requirements | Use stronger password |
| `VAL_DUPLICATE_VALUE` | 409 | Value already exists | Use unique value |
| `VAL_INVALID_JSON` | 400 | Invalid JSON in request body | Fix JSON syntax |
| `VAL_ARRAY_TOO_LONG` | 422 | Array exceeds maximum length | Reduce array size |
| `VAL_STRING_TOO_LONG` | 422 | String exceeds maximum length | Shorten string |
| `VAL_INVALID_DATE` | 422 | Invalid date format | Use ISO 8601 format |
| `VAL_INVALID_ENUM` | 422 | Invalid enum value | Use allowed values |

### Validation Error Examples

**Required Field Missing:**
```json
{
  "success": false,
  "error": {
    "code": "VAL_REQUIRED_FIELD",
    "message": "One or more required fields are missing",
    "details": {
      "fields": [
        {
          "field": "shipping_address.name",
          "message": "Recipient name is required"
        },
        {
          "field": "shipping_address.phone",
          "message": "Phone number is required"
        }
      ]
    }
  }
}
```

**Invalid Phone Number:**
```json
{
  "success": false,
  "error": {
    "code": "VAL_INVALID_PHONE",
    "message": "Invalid phone number format",
    "details": {
      "field": "phone",
      "provided": "0171234567",
      "expected_format": "+8801XXXXXXXXX",
      "example": "+8801712345678"
    }
  }
}
```

---

## Resource Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `RES_NOT_FOUND` | 404 | Resource not found | Verify resource ID |
| `RES_ALREADY_EXISTS` | 409 | Resource already exists | Use different identifier |
| `RES_GONE` | 410 | Resource permanently removed | Use alternative resource |
| `RES_CONFLICT` | 409 | Resource conflict detected | Resolve conflict |
| `RES_FORBIDDEN` | 403 | Access to resource forbidden | Check permissions |
| `RES_DELETED` | 404 | Resource has been deleted | Cannot access deleted resource |
| `RES_LOCKED` | 423 | Resource is locked | Wait and retry |
| `RES_DEPENDENCY_MISSING` | 424 | Required dependency not found | Create dependency first |

### Resource Error Examples

**Product Not Found:**
```json
{
  "success": false,
  "error": {
    "code": "RES_NOT_FOUND",
    "message": "Product not found",
    "details": {
      "resource_type": "product",
      "resource_id": "12345",
      "suggestion": "Check the product ID or browse available products"
    }
  }
}
```

**Order Already Exists:**
```json
{
  "success": false,
  "error": {
    "code": "RES_ALREADY_EXISTS",
    "message": "An order with this external reference already exists",
    "details": {
      "resource_type": "order",
      "external_id": "FP-2026-001",
      "existing_order_id": "SO-2026-000123"
    }
  }
}
```

---

## Payment Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `PAY_INSUFFICIENT_FUNDS` | 422 | Insufficient funds | Use different payment method |
| `PAY_CARD_DECLINED` | 422 | Card was declined | Contact bank or use different card |
| `PAY_INVALID_CARD` | 422 | Invalid card details | Check card information |
| `PAY_EXPIRED_CARD` | 422 | Card has expired | Use valid card |
| `PAY_CVV_INVALID` | 422 | Invalid security code | Check CVV |
| `PAY_PROCESSING_ERROR` | 502 | Payment processing error | Retry or contact support |
| `PAY_TIMEOUT` | 504 | Payment gateway timeout | Retry payment |
| `PAY_ALREADY_PROCESSED` | 409 | Payment already processed | Check payment status |
| `PAY_CANCELLED` | 422 | Payment was cancelled | Initiate new payment |
| `PAY_REFUND_FAILED` | 422 | Refund could not be processed | Contact support |
| `PAY_INVALID_AMOUNT` | 422 | Invalid payment amount | Check amount |
| `PAY_CURRENCY_MISMATCH` | 422 | Currency not supported | Use supported currency |
| `PAY_BKASH_ERROR` | 502 | bKash payment error | Check bKash account |
| `PAY_NAGAD_ERROR` | 502 | Nagad payment error | Check Nagad account |
| `PAY_SSLCOMMERZ_ERROR` | 502 | SSLCommerz gateway error | Retry or use alternative |

### Payment Error Examples

**Insufficient Funds:**
```json
{
  "success": false,
  "error": {
    "code": "PAY_INSUFFICIENT_FUNDS",
    "message": "Your bKash account does not have sufficient balance",
    "details": {
      "payment_method": "bkash",
      "amount": 1250.00,
      "currency": "BDT",
      "suggestion": "Add funds to your bKash account or use a different payment method"
    }
  }
}
```

**Payment Gateway Error:**
```json
{
  "success": false,
  "error": {
    "code": "PAY_SSLCOMMERZ_ERROR",
    "message": "Payment gateway temporarily unavailable",
    "details": {
      "gateway": "sslcommerz",
      "error_code": "GATEWAY_503",
      "retryable": true,
      "retry_after": 30
    }
  }
}
```

---

## Inventory Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `INV_OUT_OF_STOCK` | 422 | Product is out of stock | Check availability later |
| `INV_INSUFFICIENT_STOCK` | 422 | Insufficient stock for order | Reduce quantity |
| `INV_RESERVATION_FAILED` | 422 | Could not reserve inventory | Retry or contact support |
| `INV_RESERVATION_EXPIRED` | 422 | Stock reservation expired | Retry reservation |
| `INV_INVALID_QUANTITY` | 422 | Invalid quantity requested | Check quantity |
| `INV_PRODUCT_UNAVAILABLE` | 404 | Product not available | Product may be discontinued |
| `INV_WAREHOUSE_NOT_FOUND` | 404 | Warehouse not found | Check warehouse ID |
| `INV_BATCH_EXPIRED` | 422 | Product batch has expired | Use different batch |
| `INV_BATCH_NOT_FOUND` | 404 | Product batch not found | Check batch number |
| `INV_TRANSFER_FAILED` | 502 | Inventory transfer failed | Retry transfer |

### Inventory Error Examples

**Out of Stock:**
```json
{
  "success": false,
  "error": {
    "code": "INV_OUT_OF_STOCK",
    "message": "This product is currently out of stock",
    "details": {
      "product_id": 12345,
      "product_name": "Nannys Baby Diapers Size 4",
      "requested_quantity": 5,
      "available_quantity": 0,
      "restock_expected": "2026-02-15",
      "notify_url": "/products/12345/notify"
    }
  }
}
```

**Insufficient Stock:**
```json
{
  "success": false,
  "error": {
    "code": "INV_INSUFFICIENT_STOCK",
    "message": "Not enough stock available for your order",
    "details": {
      "product_id": 12345,
      "requested_quantity": 10,
      "available_quantity": 3,
      "suggestion": "Maximum available quantity is 3"
    }
  }
}
```

---

## External Service Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `EXT_GATEWAY_TIMEOUT` | 504 | External gateway timeout | Retry request |
| `EXT_GATEWAY_ERROR` | 502 | External gateway error | Retry or contact support |
| `EXT_SERVICE_UNAVAILABLE` | 503 | External service unavailable | Retry later |
| `EXT_INVALID_RESPONSE` | 502 | Invalid response from external service | Contact support |
| `EXT_AUTHENTICATION_FAILED` | 502 | External service authentication failed | Contact support |
| `EXT_RATE_LIMITED` | 429 | External service rate limit hit | Retry after delay |
| `EXT_MAINTENANCE` | 503 | External service under maintenance | Try again later |
| `EXT_INVALID_CONFIG` | 500 | External service configuration error | Contact support |
| `EXT_FOODPANDA_ERROR` | 502 | Foodpanda API error | Check Foodpanda status |
| `EXT_ROKOMARI_ERROR` | 502 | Rokomari API error | Check Rokomari status |
| `EXT_PATHAO_ERROR` | 502 | Pathao API error | Check Pathao status |
| `EXT_REDX_ERROR` | 502 | Redx API error | Check Redx status |

### External Service Error Examples

**Courier Service Error:**
```json
{
  "success": false,
  "error": {
    "code": "EXT_PATHAO_ERROR",
    "message": "Pathao courier service is temporarily unavailable",
    "details": {
      "service": "pathao",
      "error_type": "SERVICE_UNAVAILABLE",
      "estimated_recovery": "2026-02-08T14:00:00Z",
      "alternative_services": ["redx"],
      "retryable": true
    }
  }
}
```

---

## Rate Limit Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `RATE_LIMIT_EXCEEDED` | 429 | Rate limit exceeded | Wait before retrying |
| `RATE_BURST_EXCEEDED` | 429 | Burst limit exceeded | Slow down requests |
| `RATE_CONCURRENT_EXCEEDED` | 429 | Concurrent request limit exceeded | Wait for requests to complete |
| `RATE_QUOTA_EXCEEDED` | 429 | Daily quota exceeded | Wait for quota reset |

### Rate Limit Error Examples

```json
{
  "success": false,
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "API rate limit exceeded. Please slow down your requests.",
    "details": {
      "limit": 100,
      "window": 60,
      "retry_after": 45,
      "retry_at": "2026-02-08T12:45:00+06:00"
    }
  }
}
```

---

## System Errors

| Code | HTTP | Message | Resolution |
|------|------|---------|------------|
| `SYS_INTERNAL_ERROR` | 500 | Internal server error | Contact support with request ID |
| `SYS_DATABASE_ERROR` | 500 | Database error | Retry request |
| `SYS_CACHE_ERROR` | 500 | Cache service error | Retry request |
| `SYS_QUEUE_ERROR` | 500 | Message queue error | Retry request |
| `SYS_MAINTENANCE` | 503 | System under maintenance | Try again later |
| `SYS_CONFIG_ERROR` | 500 | Configuration error | Contact support |
| `SYS_DEPENDENCY_ERROR` | 500 | Required service unavailable | Retry request |

### System Error Examples

```json
{
  "success": false,
  "error": {
    "code": "SYS_INTERNAL_ERROR",
    "message": "An unexpected error occurred. Our team has been notified.",
    "details": {
      "request_id": "req_abc123xyz",
      "support_reference": "REF-20260208-001",
      "contact": "tech-support@smartdistributionbd.com"
    }
  }
}
```

---

## Error Handling Best Practices

### Client-Side Error Handling

```javascript
// JavaScript/TypeScript error handler
class APIError extends Error {
  constructor(code, message, details, status) {
    super(message);
    this.code = code;
    this.details = details;
    this.status = status;
  }
}

async function apiRequest(url, options = {}) {
  try {
    const response = await fetch(url, options);
    const data = await response.json();
    
    if (!data.success) {
      const error = data.error;
      throw new APIError(error.code, error.message, error.details, response.status);
    }
    
    return data;
  } catch (error) {
    if (error instanceof APIError) {
      // Handle known API errors
      switch (error.code) {
        case 'AUTH_TOKEN_EXPIRED':
          // Refresh token and retry
          await refreshToken();
          return apiRequest(url, options);
          
        case 'RATE_LIMIT_EXCEEDED':
          // Wait and retry
          const retryAfter = error.details.retry_after || 60;
          await sleep(retryAfter * 1000);
          return apiRequest(url, options);
          
        case 'INV_OUT_OF_STOCK':
          // Show user-friendly message
          showNotification('Product out of stock', 'error');
          break;
          
        case 'PAY_INSUFFICIENT_FUNDS':
          // Redirect to add funds
          redirectToPaymentMethod();
          break;
          
        default:
          // Log and show generic error
          console.error('API Error:', error);
          showNotification(error.message, 'error');
      }
    } else {
      // Network or other errors
      console.error('Request failed:', error);
      showNotification('Network error. Please try again.', 'error');
    }
    
    throw error;
  }
}
```

### Python Error Handler

```python
from enum import Enum

class ErrorCode(Enum):
    AUTH_INVALID_CREDENTIALS = "AUTH_INVALID_CREDENTIALS"
    RES_NOT_FOUND = "RES_NOT_FOUND"
    INV_OUT_OF_STOCK = "INV_OUT_OF_STOCK"
    PAY_INSUFFICIENT_FUNDS = "PAY_INSUFFICIENT_FUNDS"
    RATE_LIMIT_EXCEEDED = "RATE_LIMIT_EXCEEDED"

def handle_api_error(response):
    data = response.json()
    error = data.get('error', {})
    code = error.get('code')
    
    error_handlers = {
        ErrorCode.AUTH_INVALID_CREDENTIALS.value: handle_auth_error,
        ErrorCode.RES_NOT_FOUND.value: handle_not_found_error,
        ErrorCode.INV_OUT_OF_STOCK.value: handle_inventory_error,
        ErrorCode.PAY_INSUFFICIENT_FUNDS.value: handle_payment_error,
        ErrorCode.RATE_LIMIT_EXCEEDED.value: handle_rate_limit_error,
    }
    
    handler = error_handlers.get(code, handle_generic_error)
    return handler(error)

def handle_rate_limit_error(error):
    retry_after = error['details'].get('retry_after', 60)
    time.sleep(retry_after)
    return {'action': 'retry'}

def handle_inventory_error(error):
    return {
        'action': 'notify_user',
        'message': error['message'],
        'details': error['details']
    }
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial error codes |
| 1.0 | Feb 8, 2026 | Technical Team | Complete error reference |

---

## Related Documents

- RESTful API Specification Document
- API Response Format Standards
