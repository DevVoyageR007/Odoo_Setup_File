# API Gateway Design Document

**Document ID:** SD-005  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Executive Summary

This API Gateway Design Document defines the architecture, configuration, and operational guidelines for the API Gateway serving the Smart Distribution E-Commerce platform. The gateway acts as a single entry point for all client requests, handling authentication, rate limiting, request routing, caching, and protocol translation between the Next.js frontend and Odoo 19 CE backend.

## 2. Purpose and Scope

### 2.1 Purpose
- Provide a unified API entry point
- Implement cross-cutting concerns (auth, logging, rate limiting)
- Enable API versioning and backward compatibility
- Optimize performance through caching and load balancing
- Ensure security and compliance

### 2.2 Scope
**In Scope:**
- Gateway architecture and topology
- Routing and load balancing rules
- Authentication and authorization
- Rate limiting and throttling
- Caching strategy
- Monitoring and logging
- Error handling

**Out of Scope:**
- Business logic implementation
- Database design
- Frontend development

## 3. Gateway Architecture

### 3.1 Architectural Pattern

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              API GATEWAY ARCHITECTURE                                   │
└─────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT REQUESTS                                            │
│  (Web Browser, Mobile App, Third-party Systems)                                        │
└─────────────────────────────────┬───────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              EDGE LAYER (CDN)                                           │
│  • DDoS Protection (Cloudflare/AWS Shield)                                             │
│  • Edge Caching                                                                        │
│  • SSL/TLS Termination                                                                 │
└─────────────────────────────────┬───────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                           LOAD BALANCER (Nginx/HAProxy)                                │
│  • SSL Passthrough/Termination                                                         │
│  • Health Checks                                                                       │
│  • Session Persistence                                                                 │
└─────────────────────────────────┬───────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                              API GATEWAY CLUSTER                                        │
│                                                                                        │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                         REQUEST PROCESSING PIPELINE                              │   │
│  │                                                                                  │   │
│  │  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐     │   │
│  │  │  Parse   │──▶│  Auth    │──▶│  Rate    │──▶│  Route   │──▶│Transform │     │   │
│  │  │ Request  │   │ Verify   │   │  Limit   │   │Request   │   │Response  │     │   │
│  │  └──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘     │   │
│  │                                                                                  │   │
│  │  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐     │   │
│  │  │  Cache   │   │  Log     │   │Circuit   │   │Transform│   │  Return │     │   │
│  │  │  Check   │   │Request   │   │ Breaker │   │ Request │   │Response │     │   │
│  │  └──────────┘   └──────────┘   └──────────┘   └──────────┘   └──────────┘     │   │
│  │                                                                                  │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                        │
│  ┌─────────────────────────────────────────────────────────────────────────────────┐   │
│  │                         BACKEND ROUTING                                          │   │
│  │                                                                                  │   │
│  │  /api/v1/products/*    ──▶  Next.js API Routes                                  │   │
│  │  /api/v1/orders/*      ──▶  Odoo REST Controllers                               │   │
│  │  /api/v1/payment/*     ──▶  Payment Gateway Controllers                         │   │
│  │  /api/v1/webhooks/*    ──▶  Webhook Handlers                                    │   │
│  │  /api/v1/admin/*       ──▶  Admin Controllers (Restricted)                      │   │
│  │                                                                                  │   │
│  └─────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                        │
└─────────────────────────────────┬───────────────────────────────────────────────────────┘
                                  │
              ┌───────────────────┼───────────────────┐
              │                   │                   │
              ▼                   ▼                   ▼
┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐
│  Next.js Frontend │ │  Odoo 19 Backend  │ │  Payment Services │
└───────────────────┘ └───────────────────┘ └───────────────────┘
```

## 4. Gateway Configuration

### 4.1 Nginx Configuration

```nginx
# /etc/nginx/conf.d/api-gateway.conf

# Upstream definitions
upstream nextjs_frontend {
    least_conn;
    server 10.0.1.10:3000 weight=5;
    server 10.0.1.11:3000 weight=5;
    keepalive 32;
}

upstream odoo_backend {
    least_conn;
    server 10.0.1.20:8069 weight=5;
    server 10.0.1.21:8069 weight=5;
    keepalive 32;
}

# Rate limit zones
limit_req_zone $binary_remote_addr zone=api_general:10m rate=100r/m;
limit_req_zone $binary_remote_addr zone=api_auth:10m rate=10r/m;
limit_req_zone $binary_remote_addr zone=api_payment:10m rate=30r/m;

# Rate limit for specific user tiers
map $http_x_api_key $api_tier {
    default "free";
    "~^premium_" "premium";
    "~^enterprise_" "enterprise";
}

limit_req_zone $api_tier zone=api_tier:10m rate=$api_rate;

map $api_tier $api_rate {
    "free" 100r/m;
    "premium" 1000r/m;
    "enterprise" 10000r/m;
}

# Main server block
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name api.smartdistributionbd.com;

    # SSL Configuration
    ssl_certificate /etc/ssl/certs/smartdistributionbd.com.crt;
    ssl_certificate_key /etc/ssl/private/smartdistributionbd.com.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Security Headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self'; connect-src 'self' https://api.smartdistributionbd.com;" always;

    # Logging
    access_log /var/log/nginx/api-access.log api_json;
    error_log /var/log/nginx/api-error.log warn;

    # Global timeouts
    proxy_connect_timeout 30s;
    proxy_send_timeout 30s;
    proxy_read_timeout 30s;

    # === API ROUTES ===

    # Health Check Endpoint (Public)
    location /health {
        access_log off;
        return 200 "healthy\n";
        add_header Content-Type text/plain;
    }

    # Webhook Endpoints (Public, but signature verified)
    location /api/v1/webhooks/ {
        # Skip auth for webhooks (verified by application)
        limit_req zone=api_general burst=20 nodelay;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Webhook specific: preserve raw body for signature verification
        proxy_pass_request_headers on;
        proxy_pass_request_body on;
    }

    # Payment Endpoints (High security)
    location /api/v1/payment/ {
        limit_req zone=api_payment burst=10 nodelay;
        
        # Additional security for payment endpoints
        if ($request_method !~ ^(POST|GET)$ ) {
            return 405;
        }
        
        auth_request /auth/verify;
        auth_request_set $auth_user $upstream_http_x_user_id;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-User-ID $auth_user;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Auth Endpoints (Rate limited)
    location /api/v1/auth/ {
        limit_req zone=api_auth burst=5 nodelay;
        
        proxy_pass http://nextjs_frontend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Product Catalog (Public with caching)
    location /api/v1/products {
        limit_req zone=api_general burst=50 nodelay;
        
        # Cache configuration
        proxy_cache api_cache;
        proxy_cache_valid 200 5m;
        proxy_cache_valid 404 1m;
        proxy_cache_use_stale error timeout updating http_500 http_502 http_503 http_504;
        proxy_cache_key "$scheme$request_method$host$request_uri";
        
        # Add cache status header for debugging
        add_header X-Cache-Status $upstream_cache_status;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Category Endpoints (Cached)
    location /api/v1/categories {
        limit_req zone=api_general burst=50 nodelay;
        
        proxy_cache api_cache;
        proxy_cache_valid 200 30m;
        proxy_cache_key "$scheme$request_method$host$request_uri";
        add_header X-Cache-Status $upstream_cache_status;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Order Endpoints (Authenticated)
    location /api/v1/orders {
        limit_req zone=api_general burst=20 nodelay;
        
        auth_request /auth/verify;
        auth_request_set $auth_user $upstream_http_x_user_id;
        auth_request_set $auth_token $upstream_http_x_auth_token;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-User-ID $auth_user;
        proxy_set_header X-Auth-Token $auth_token;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Cart Endpoints (Authenticated)
    location /api/v1/cart {
        limit_req zone=api_general burst=30 nodelay;
        
        auth_request /auth/verify;
        auth_request_set $auth_user $upstream_http_x_user_id;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-User-ID $auth_user;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Admin Endpoints (Restricted IP + Auth)
    location /api/v1/admin/ {
        # IP Whitelist for admin
        allow 10.0.0.0/8;
        allow 172.16.0.0/12;
        allow 192.168.0.0/16;
        deny all;
        
        auth_request /auth/verify-admin;
        
        proxy_pass http://odoo_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Next.js API Routes (Frontend)
    location /api/ {
        limit_req zone=api_general burst=50 nodelay;
        
        proxy_pass http://nextjs_frontend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket support for Next.js
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    # Default route
    location / {
        return 404;
    }
}

# Auth verification endpoint (internal)
location = /auth/verify {
    internal;
    proxy_pass http://nextjs_frontend/api/auth/verify;
    proxy_pass_request_body off;
    proxy_set_header Content-Length "";
    proxy_set_header X-Original-URI $request_uri;
    proxy_set_header Authorization $http_authorization;
}

# Admin auth verification (internal)
location = /auth/verify-admin {
    internal;
    proxy_pass http://nextjs_frontend/api/auth/verify-admin;
    proxy_pass_request_body off;
    proxy_set_header Content-Length "";
    proxy_set_header X-Original-URI $request_uri;
    proxy_set_header Authorization $http_authorization;
}

# Custom log format
log_format api_json '{"timestamp":"$time_iso8601",'
                    '"remote_addr":"$remote_addr",'
                    '"request":"$request",'
                    '"status":$status,'
                    '"body_bytes_sent":$body_bytes_sent,'
                    '"request_time":$request_time,'
                    '"upstream_response_time":"$upstream_response_time",'
                    '"http_referer":"$http_referer",'
                    '"http_user_agent":"$http_user_agent",'
                    '"http_x_forwarded_for":"$http_x_forwarded_for",'
                    '"cache_status":"$upstream_cache_status"}';

# Proxy cache configuration
proxy_cache_path /var/cache/nginx/api levels=1:2 keys_zone=api_cache:100m max_size=1g inactive=60m use_temp_path=off;
```

## 5. Authentication Flow

### 5.1 JWT Authentication

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                           JWT AUTHENTICATION FLOW                                       │
└─────────────────────────────────────────────────────────────────────────────────────────┘

    Client                              API Gateway                        Auth Service
      │                                      │                                    │
      │  1. POST /api/v1/auth/login          │                                    │
      │  {email, password}                   │                                    │
      │─────────────────────────────────────▶│                                    │
      │                                      │                                    │
      │                                      │  2. Validate credentials           │
      │                                      │───────────────────────────────────▶│
      │                                      │                                    │
      │                                      │  3. Return user info               │
      │                                      │◀───────────────────────────────────│
      │                                      │                                    │
      │  4. Return JWT tokens                │                                    │
      │  {access_token, refresh_token}       │                                    │
      │◀─────────────────────────────────────│                                    │
      │                                      │                                    │
      │                                      │                                    │
      │  5. API Request with                 │                                    │
      │     Authorization: Bearer <token>    │                                    │
      │─────────────────────────────────────▶│                                    │
      │                                      │                                    │
      │                                      │  6. Validate token                 │
      │                                      │  (signature, expiry)               │
      │                                      │                                    │
      │                                      │  7. Route to backend               │
      │                                      │  with X-User-ID header             │
      │                                      │──────────────▶                     │
      │                                      │              │                     │
      │  8. Return response                  │              │                     │
      │◀─────────────────────────────────────│◀─────────────┘                     │
```

### 5.2 Token Management

| Token Type | Expiry | Storage | Usage |
|------------|--------|---------|-------|
| Access Token | 15 minutes | HttpOnly Cookie | API authentication |
| Refresh Token | 7 days | HttpOnly Cookie | Token refresh |
| API Key | Never | Secure storage | Server-to-server |

## 6. Rate Limiting

### 6.1 Rate Limit Tiers

| Tier | Requests/Min | Burst | Use Case |
|------|--------------|-------|----------|
| Public (Unauthenticated) | 30 | 10 | Product browsing |
| Free User | 100 | 20 | Authenticated users |
| Premium User | 1000 | 100 | VIP customers |
| Enterprise | 10000 | 500 | B2B partners |
| Webhook | 60 | 20 | Third-party callbacks |

### 6.2 Rate Limit Headers

```http
HTTP/1.1 200 OK
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 87
X-RateLimit-Reset: 1643723400
X-RateLimit-Retry-After: 45
```

### 6.3 Rate Limit Error Response

```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "API rate limit exceeded. Please retry after 45 seconds.",
    "retry_after": 45,
    "limit": 100,
    "window": "1 minute"
  }
}
```

## 7. Caching Strategy

### 7.1 Cache Configuration

| Endpoint | TTL | Cache Key | Invalidation |
|----------|-----|-----------|--------------|
| /api/v1/products | 5 min | URL + query params | Product update webhook |
| /api/v1/products/{id} | 10 min | Product ID | Product update |
| /api/v1/categories | 30 min | URL | Category change |
| /api/v1/orders (user) | 0 | - | Never cached |
| /api/v1/cart | 0 | - | Never cached |

### 7.2 Cache Headers

```http
# Cached Response
HTTP/1.1 200 OK
Cache-Control: public, max-age=300
ETag: "abc123"
X-Cache-Status: HIT

# Non-cached Response
HTTP/1.1 200 OK
Cache-Control: no-store, no-cache, must-revalidate
X-Cache-Status: BYPASS
```

## 8. Security Configuration

### 8.1 IP Whitelisting

```nginx
# Allow specific IPs for admin endpoints
allow 10.0.0.0/8;      # Internal network
allow 172.16.0.0/12;   # VPN range
allow 192.168.0.0/16;  # Office network
deny all;              # Deny others
```

### 8.2 CORS Configuration

```nginx
# CORS headers for browser clients
map $http_origin $cors_origin {
    default "";
    "https://smartdistributionbd.com" $http_origin;
    "https://www.smartdistributionbd.com" $http_origin;
    "https://admin.smartdistributionbd.com" $http_origin;
}

server {
    location /api/ {
        if ($cors_origin = "") {
            return 403;
        }
        
        add_header Access-Control-Allow-Origin $cors_origin always;
        add_header Access-Control-Allow-Methods "GET, POST, PUT, DELETE, OPTIONS" always;
        add_header Access-Control-Allow-Headers "Authorization, Content-Type, X-Requested-With" always;
        add_header Access-Control-Allow-Credentials "true" always;
        add_header Access-Control-Max-Age "86400" always;
        
        if ($request_method = OPTIONS) {
            return 204;
        }
        
        # ... proxy config
    }
}
```

## 9. Monitoring and Logging

### 9.1 Metrics Collection

| Metric | Source | Alert Threshold |
|--------|--------|-----------------|
| Request Rate | Nginx access log | > 1000 req/s |
| Error Rate | Nginx error log | > 1% |
| Latency (p95) | Nginx upstream time | > 500ms |
| Cache Hit Rate | Nginx cache status | < 80% |
| Active Connections | Nginx stub_status | > 10000 |

### 9.2 Log Format

```json
{
  "timestamp": "2026-02-08T14:30:00+06:00",
  "remote_addr": "203.0.113.42",
  "request_id": "abc123def456",
  "method": "GET",
  "path": "/api/v1/products",
  "query": "category=1&page=1",
  "status": 200,
  "response_size": 15234,
  "request_time": 0.125,
  "upstream_time": 0.089,
  "user_agent": "Mozilla/5.0...",
  "referer": "https://smartdistributionbd.com",
  "cache_status": "HIT",
  "user_id": "12345"
}
```

## 10. API Versioning

### 10.1 Version Strategy

| Version | Status | Sunset Date |
|---------|--------|-------------|
| v1 | Current | TBD |
| v2 | Development | - |

### 10.2 Version Routing

```nginx
# Version-based routing
location /api/v1/ {
    proxy_pass http://backend_v1/;
}

location /api/v2/ {
    proxy_pass http://backend_v2/;
}

# Default to v1
location /api/ {
    rewrite ^/api/(.*)$ /api/v1/$1 break;
    proxy_pass http://backend_v1/;
}
```

## 11. Appendix

### 11.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of API Gateway Design Document*
