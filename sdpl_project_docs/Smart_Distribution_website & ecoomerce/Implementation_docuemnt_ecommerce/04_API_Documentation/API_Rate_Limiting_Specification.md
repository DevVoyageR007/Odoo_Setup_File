# API Rate Limiting Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Rate Limiting Strategy](#rate-limiting-strategy)
3. [Rate Limits by Endpoint](#rate-limits-by-endpoint)
4. [Rate Limit Headers](#rate-limit-headers)
5. [Rate Limit Responses](#rate-limit-responses)
6. [Implementation Details](#implementation-details)
7. [Best Practices for Clients](#best-practices-for-clients)
8. [Monitoring and Alerting](#monitoring-and-alerting)

---

## Overview

Rate limiting is implemented to ensure fair usage, prevent abuse, and maintain API availability for all consumers. This document defines the rate limiting policies for the Smart Distribution E-Commerce API.

### Rate Limiting Objectives

- **Fair Usage:** Prevent single consumers from monopolizing resources
- **System Protection:** Protect against DDoS and brute force attacks
- **Quality of Service:** Ensure consistent performance for all users
- **Cost Control:** Manage infrastructure costs and capacity

---

## Rate Limiting Strategy

### Limiting Algorithms

| Algorithm | Use Case | Description |
|-----------|----------|-------------|
| **Token Bucket** | General API | Burst capacity with steady rate refill |
| **Sliding Window** | Authentication | Precise window-based counting |
| **Fixed Window** | Webhooks | Simple hourly/daily limits |

### Limiting Dimensions

```
┌─────────────────────────────────────────────────────────────────┐
│                  RATE LIMITING DIMENSIONS                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   API Key    │  │   IP Address │  │   User ID    │          │
│  │   Client     │  │   Geographic │  │   Session    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                  │
│  Primary: API Key / User ID                                      │
│  Secondary: IP Address (for unauthenticated requests)            │
│  Tertiary: Combination (for enhanced protection)                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Rate Limits by Endpoint

### Public Endpoints (No Authentication)

| Endpoint | Limit | Window | Burst |
|----------|-------|--------|-------|
| `GET /products` | 100 | per minute | 150 |
| `GET /products/{id}` | 200 | per minute | 300 |
| `GET /categories` | 60 | per minute | 100 |
| `GET /search` | 30 | per minute | 50 |
| `GET /shipping/calculate` | 60 | per minute | 100 |
| `GET /shipping/track/{id}` | 60 | per minute | 100 |
| `GET /payments/methods` | 60 | per minute | 100 |

### Authenticated Endpoints (Customer)

| Endpoint Category | Limit | Window | Burst |
|-------------------|-------|--------|-------|
| **Read Operations** | | | |
| `GET /account/*` | 300 | per minute | 500 |
| `GET /orders` | 120 | per minute | 200 |
| `GET /orders/{id}` | 120 | per minute | 200 |
| `GET /cart` | 120 | per minute | 200 |
| **Write Operations** | | | |
| `POST /orders` | 10 | per minute | 15 |
| `PUT /orders/{id}` | 30 | per minute | 50 |
| `POST /orders/{id}/cancel` | 10 | per minute | 15 |
| `POST /cart/items` | 60 | per minute | 100 |
| `PUT /cart/items/{id}` | 60 | per minute | 100 |
| `POST /account/addresses` | 30 | per minute | 50 |
| **Payment Operations** | | | |
| `POST /payments/initiate` | 10 | per minute | 15 |
| `POST /payments/verify` | 20 | per minute | 30 |
| `GET /payments/{id}/status` | 60 | per minute | 100 |

### Admin Endpoints

| Endpoint Category | Limit | Window | Burst |
|-------------------|-------|--------|-------|
| **Read Operations** | 600 | per minute | 1000 |
| **Write Operations** | 120 | per minute | 200 |
| **Bulk Operations** | 30 | per minute | 50 |
| **Reports** | 30 | per minute | 50 |

### Authentication Endpoints

| Endpoint | Limit | Window | Notes |
|----------|-------|--------|-------|
| `POST /auth/login` | 5 | per 15 minutes | Per IP + Email |
| `POST /auth/register` | 3 | per hour | Per IP |
| `POST /auth/phone-otp` | 3 | per hour | Per phone number |
| `POST /auth/verify-otp` | 5 | per 15 minutes | Per phone number |
| `POST /auth/forgot-password` | 3 | per hour | Per email |
| `POST /auth/refresh` | 60 | per minute | Per refresh token |

### Webhook Endpoints

| Source | Limit | Window | Notes |
|--------|-------|--------|-------|
| Foodpanda | 1000 | per minute | Burstable |
| Rokomari | 500 | per minute | | 
| Othoba | 500 | per minute | |
| Chaldal | 500 | per minute | |
| bKash | 200 | per minute | |
| Nagad | 200 | per minute | |
| SSLCommerz | 200 | per minute | |
| Pathao | 300 | per minute | |
| Redx | 300 | per minute | |

### Rate Limit Summary Table

```
┌─────────────────────┬─────────┬──────────┬────────┬─────────────┐
│ Endpoint Type       │ Limit   │ Window   │ Burst  │ Priority    │
├─────────────────────┼─────────┼──────────┼────────┼─────────────┤
│ Public Read         │ 100-200 │ 1 min    │ 150-300│ Standard    │
│ Authenticated Read  │ 120-300 │ 1 min    │ 200-500│ Standard    │
│ Authenticated Write │ 10-60   │ 1 min    │ 15-100 │ High        │
│ Payment Operations  │ 10-60   │ 1 min    │ 15-100 │ Critical    │
│ Admin Read          │ 600     │ 1 min    │ 1000   │ High        │
│ Admin Write         │ 30-120  │ 1 min    │ 50-200 │ High        │
│ Authentication      │ 3-5     │ 15m-1h   │ -      │ Protected   │
│ Webhooks            │ 200-1000│ 1 min    │ -      │ High        │
└─────────────────────┴─────────┴──────────┴────────┴─────────────┘
```

---

## Rate Limit Headers

All API responses include rate limit headers to inform clients of their current status.

### Response Headers

| Header | Description | Example |
|--------|-------------|---------|
| `X-RateLimit-Limit` | Request limit per window | `100` |
| `X-RateLimit-Remaining` | Requests remaining in current window | `75` |
| `X-RateLimit-Reset` | Unix timestamp when limit resets | `1707405600` |
| `X-RateLimit-Window` | Time window in seconds | `60` |
| `X-RateLimit-Policy` | Applied rate limit policy | `authenticated:read` |

### Header Examples

**Normal Request:**
```http
HTTP/1.1 200 OK
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 75
X-RateLimit-Reset: 1707405600
X-RateLimit-Window: 60
X-RateLimit-Policy: public:read
Content-Type: application/json
```

**Last Request Before Limit:**
```http
HTTP/1.1 200 OK
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1707405600
X-RateLimit-Window: 60
X-RateLimit-Policy: public:read
Content-Type: application/json
```

---

## Rate Limit Responses

### 429 Too Many Requests

When a rate limit is exceeded, the API returns a 429 status code with detailed error information.

**Response Body:**
```json
{
  "success": false,
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Rate limit exceeded. Please wait before retrying.",
    "details": {
      "limit": 100,
      "window": 60,
      "retry_after": 45,
      "retry_at": "2026-02-08T12:45:00+06:00"
    }
  },
  "meta": {
    "request_id": "req_abc123xyz",
    "timestamp": "2026-02-08T12:30:45+06:00"
  }
}
```

**Response Headers:**
```http
HTTP/1.1 429 Too Many Requests
Content-Type: application/json
Retry-After: 45
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1707405600
```

### Different Rate Limit Types

**Hard Limit:**
```json
{
  "success": false,
  "error": {
    "code": "RATE_LIMIT_EXCEEDED_HARD",
    "message": "Hard rate limit exceeded. Please try again later.",
    "details": {
      "limit_type": "hard",
      "retry_after": 3600,
      "contact_support": true
    }
  }
}
```

**Burst Limit:**
```json
{
  "success": false,
  "error": {
    "code": "BURST_LIMIT_EXCEEDED",
    "message": "Burst limit exceeded. Request rate too high.",
    "details": {
      "limit_type": "burst",
      "retry_after": 1,
      "suggested_rate": "1 request per second"
    }
  }
}
```

---

## Implementation Details

### Redis-Based Rate Limiting

```python
# rate_limiter.py
import time
from typing import Optional, Tuple
import redis

class RateLimiter:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        
    def check_rate_limit(
        self,
        key: str,
        limit: int,
        window: int,
        burst: Optional[int] = None
    ) -> Tuple[bool, dict]:
        """
        Check if request is within rate limit
        
        Returns: (allowed, rate_limit_info)
        """
        burst = burst or limit
        current_time = time.time()
        window_start = int(current_time) // window * window
        
        # Use Redis pipeline for atomic operations
        pipe = self.redis.pipeline()
        
        # Token bucket algorithm
        bucket_key = f"rate_limit:{key}:{window_start}"
        
        # Get current tokens
        pipe.get(bucket_key)
        pipe.ttl(bucket_key)
        
        result = pipe.execute()
        tokens = int(result[0]) if result[0] else burst
        ttl = result[1]
        
        if ttl == -1 or ttl == -2:
            # Key doesn't exist or has no expiry
            tokens = burst
        
        if tokens > 0:
            # Consume token
            pipe.multi()
            pipe.decr(bucket_key)
            pipe.expire(bucket_key, window)
            pipe.execute()
            
            return True, {
                "limit": limit,
                "remaining": tokens - 1,
                "reset": window_start + window,
                "window": window
            }
        else:
            # Rate limit exceeded
            return False, {
                "limit": limit,
                "remaining": 0,
                "reset": window_start + window,
                "window": window,
                "retry_after": window_start + window - int(current_time)
            }

# Usage in middleware
async def rate_limit_middleware(request, call_next):
    # Determine rate limit key
    api_key = request.headers.get("X-API-Key")
    auth_header = request.headers.get("Authorization")
    client_ip = request.client.host
    
    if api_key:
        key = f"api_key:{api_key}"
        limit = 1000
        window = 60
    elif auth_header:
        # Extract user from JWT
        user_id = get_user_id_from_token(auth_header)
        key = f"user:{user_id}"
        limit = 300
        window = 60
    else:
        key = f"ip:{client_ip}"
        limit = 60
        window = 60
    
    limiter = RateLimiter(redis_client)
    allowed, info = limiter.check_rate_limit(key, limit, window)
    
    # Add rate limit headers
    response = await call_next(request)
    response.headers["X-RateLimit-Limit"] = str(info["limit"])
    response.headers["X-RateLimit-Remaining"] = str(info["remaining"])
    response.headers["X-RateLimit-Reset"] = str(info["reset"])
    response.headers["X-RateLimit-Window"] = str(info["window"])
    
    if not allowed:
        return JSONResponse(
            status_code=429,
            content={
                "success": False,
                "error": {
                    "code": "RATE_LIMIT_EXCEEDED",
                    "message": "Rate limit exceeded",
                    "details": {
                        "retry_after": info["retry_after"]
                    }
                }
            },
            headers={"Retry-After": str(info["retry_after"])}
        )
    
    return response
```

### Sliding Window Implementation

```python
class SlidingWindowRateLimiter:
    """More precise rate limiting using sliding window"""
    
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
    
    def is_allowed(self, key: str, limit: int, window: int) -> Tuple[bool, dict]:
        current_time = time.time()
        window_start = current_time - window
        
        redis_key = f"sliding_window:{key}"
        
        # Remove old entries
        pipe = self.redis.pipeline()
        pipe.zremrangebyscore(redis_key, 0, window_start)
        pipe.zcard(redis_key)
        
        # Count current requests
        results = pipe.execute()
        current_count = results[1]
        
        if current_count < limit:
            # Add current request
            pipe.zadd(redis_key, {str(current_time): current_time})
            pipe.expire(redis_key, window)
            pipe.execute()
            
            # Get oldest request in window
            oldest = self.redis.zrange(redis_key, 0, 0, withscores=True)
            reset_time = int(oldest[0][1]) + window if oldest else int(current_time) + window
            
            return True, {
                "limit": limit,
                "remaining": limit - current_count - 1,
                "reset": reset_time,
                "window": window
            }
        else:
            # Get oldest request to calculate retry_after
            oldest = self.redis.zrange(redis_key, 0, 0, withscores=True)
            retry_after = int(oldest[0][1] + window - current_time) if oldest else window
            
            return False, {
                "limit": limit,
                "remaining": 0,
                "reset": int(current_time) + window,
                "window": window,
                "retry_after": max(1, retry_after)
            }
```

---

## Best Practices for Clients

### 1. Exponential Backoff

```python
import time
import random

def api_request_with_retry(url, max_retries=5):
    for attempt in range(max_retries):
        response = make_request(url)
        
        if response.status_code == 200:
            return response
        
        if response.status_code == 429:
            # Get retry_after from header or use exponential backoff
            retry_after = int(response.headers.get('Retry-After', 0))
            
            if retry_after:
                wait_time = retry_after
            else:
                # Exponential backoff with jitter
                wait_time = (2 ** attempt) + random.uniform(0, 1)
            
            print(f"Rate limited. Retrying in {wait_time:.2f} seconds...")
            time.sleep(wait_time)
        else:
            response.raise_for_status()
    
    raise Exception("Max retries exceeded")
```

### 2. Rate Limit Monitoring

```javascript
// Client-side rate limit tracking
class RateLimitMonitor {
  constructor() {
    this.limits = new Map();
  }

  updateFromHeaders(headers) {
    const endpoint = headers.get('X-RateLimit-Policy');
    this.limits.set(endpoint, {
      limit: parseInt(headers.get('X-RateLimit-Limit')),
      remaining: parseInt(headers.get('X-RateLimit-Remaining')),
      reset: parseInt(headers.get('X-RateLimit-Reset')),
      window: parseInt(headers.get('X-RateLimit-Window'))
    });
  }

  shouldThrottle(endpoint) {
    const limit = this.limits.get(endpoint);
    if (!limit) return false;
    
    // Throttle when below 10% remaining
    return limit.remaining / limit.limit < 0.1;
  }

  getWaitTime(endpoint) {
    const limit = this.limits.get(endpoint);
    if (!limit) return 0;
    
    const now = Math.floor(Date.now() / 1000);
    return Math.max(0, limit.reset - now);
  }
}
```

### 3. Request Queue Management

```python
import asyncio
from asyncio import Queue

class RateLimitedClient:
    def __init__(self, requests_per_second: float = 1.0):
        self.rate = requests_per_second
        self.min_interval = 1.0 / requests_per_second
        self.last_request_time = 0
        self.lock = asyncio.Lock()
    
    async def request(self, url, **kwargs):
        async with self.lock:
            # Calculate wait time
            now = asyncio.get_event_loop().time()
            time_since_last = now - self.last_request_time
            
            if time_since_last < self.min_interval:
                wait_time = self.min_interval - time_since_last
                await asyncio.sleep(wait_time)
            
            self.last_request_time = asyncio.get_event_loop().time()
        
        # Make the actual request
        return await aiohttp.request('GET', url, **kwargs)
```

---

## Monitoring and Alerting

### Metrics to Monitor

| Metric | Threshold | Alert |
|--------|-----------|-------|
| Rate limit hits per minute | > 100 | Warning |
| Rate limit hits per minute | > 500 | Critical |
| % of 429 responses | > 5% | Warning |
| % of 429 responses | > 10% | Critical |
| Average retry_after time | > 30s | Warning |

### Dashboard Queries

```promql
# Rate limit hit rate
rate(rate_limit_hits_total[5m])

# 429 response rate
rate(http_responses_total{status="429"}[5m])

# Remaining capacity per client
rate_limit_remaining / rate_limit_total

# Top rate limited clients
topk(10, rate(rate_limit_hits_total[1h]))
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial specification |
| 1.0 | Feb 8, 2026 | Technical Team | Complete rate limiting guide |

---

## Related Documents

- RESTful API Specification Document
- API Endpoint Catalog
- API Security Best Practices
