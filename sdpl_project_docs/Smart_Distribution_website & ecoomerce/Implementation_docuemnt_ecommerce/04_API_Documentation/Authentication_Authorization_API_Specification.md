# Authentication/Authorization API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Authentication Flows](#authentication-flows)
3. [OAuth 2.0 Endpoints](#oauth-20-endpoints)
4. [Phone OTP Authentication](#phone-otp-authentication)
5. [Social Authentication](#social-authentication)
6. [Token Management](#token-management)
7. [API Key Management](#api-key-management)
8. [Authorization & Permissions](#authorization--permissions)
9. [Security Features](#security-features)
10. [Code Examples](#code-examples)

---

## Overview

The Authentication/Authorization API provides secure identity verification and access control for the Smart Distribution E-Commerce platform.

### Authentication Methods

| Method | Use Case | Flow |
|--------|----------|------|
| **OAuth 2.0** | Web/Mobile apps | Authorization Code + PKCE |
| **Phone OTP** | Mobile-first users | SMS verification |
| **Social Login** | Quick registration | Google, Facebook |
| **API Keys** | Server-to-server | Header-based |

---

## Authentication Flows

### OAuth 2.0 Authorization Code Flow

```
┌─────────┐                                    ┌─────────────────┐
│  Client │                                    │  Authorization  │
│   App   │                                    │    Server       │
└────┬────┘                                    └────────┬────────┘
     │                                                   │
     │ 1. Authorization Request + code_challenge         │
     │──────────────────────────────────────────────────>│
     │                                                   │
     │ 2. Login & Consent                                │
     │<──────────────────────────────────────────────────│
     │                                                   │
     │ 3. Authorization Code                             │
     │──────────────────────────────────────────────────>│
     │                                                   │
     │ 4. Token Request + code_verifier                  │
     │──────────────────────────────────────────────────>│
     │                                                   │
     │ 5. Access Token + Refresh Token                   │
     │<──────────────────────────────────────────────────│
     │                                                   │
     │ 6. API Request with Access Token                  │
     │──────────────────────────────────────────────────>│
     │                                                   │
     │ 7. Protected Resource                             │
     │<──────────────────────────────────────────────────│
```

---

## OAuth 2.0 Endpoints

### Authorize

**Endpoint:** `GET /oauth/authorize`

**Query Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `response_type` | Yes | `code` |
| `client_id` | Yes | Application client ID |
| `redirect_uri` | Yes | Redirect URI |
| `scope` | No | Requested scopes |
| `state` | Yes | CSRF protection |
| `code_challenge` | Yes | PKCE code challenge |
| `code_challenge_method` | Yes | `S256` |

### Token

**Endpoint:** `POST /oauth/token`

**Grant Types:**

**1. Authorization Code:**
```json
{
  "grant_type": "authorization_code",
  "client_id": "client_123",
  "client_secret": "secret_xxx",
  "code": "auth_code_xxx",
  "redirect_uri": "https://app.example.com/callback",
  "code_verifier": "pkce_verifier_xxx"
}
```

**2. Refresh Token:**
```json
{
  "grant_type": "refresh_token",
  "client_id": "client_123",
  "client_secret": "secret_xxx",
  "refresh_token": "refresh_token_xxx"
}
```

**3. Password (Legacy):**
```json
{
  "grant_type": "password",
  "client_id": "client_123",
  "client_secret": "secret_xxx",
  "username": "user@example.com",
  "password": "password",
  "scope": "read write"
}
```

**Success Response:**
```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "refresh_token": "def50200a4c8d3b2e9f1...",
  "scope": "read write orders"
}
```

### Revoke Token

**Endpoint:** `POST /oauth/revoke`

---

## Phone OTP Authentication

### Request OTP

**Endpoint:** `POST /auth/phone-otp`

**Request Body:**
```json
{
  "phone": "+8801712345678",
  "purpose": "login",
  "device_id": "device_uuid_xxx"
}
```

**Response:**
```json
{
  "success": true,
  "message": "OTP sent successfully",
  "data": {
    "expires_in": 300,
    "retry_after": 60
  }
}
```

### Verify OTP

**Endpoint:** `POST /auth/verify-otp`

**Request Body:**
```json
{
  "phone": "+8801712345678",
  "otp": "123456",
  "device_id": "device_uuid_xxx"
}
```

**Success Response:**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": 123,
      "name": "Sarah Khan",
      "phone": "+8801712345678",
      "is_new_user": false
    },
    "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "Bearer",
    "expires_in": 3600,
    "refresh_token": "def50200..."
  }
}
```

---

## Social Authentication

### Social Login

**Endpoint:** `POST /auth/social/{provider}`

**Providers:** `google`, `facebook`

**Request Body:**
```json
{
  "access_token": "google_oauth_access_token",
  "device_id": "device_uuid_xxx"
}
```

---

## Token Management

### Token Structure

**Access Token Payload:**
```json
{
  "sub": "123",
  "iss": "smart-distribution-api",
  "aud": "smart-distribution-app",
  "iat": 1707402000,
  "exp": 1707405600,
  "scope": "read write orders",
  "type": "access",
  "customer": {
    "id": 123,
    "email": "sarah@example.com",
    "role": "customer"
  }
}
```

### Refresh Token

**Endpoint:** `POST /auth/refresh`

---

## API Key Management

### Generate API Key

**Endpoint:** `POST /admin/api-keys`

**Request Body:**
```json
{
  "name": "Production Integration",
  "scopes": ["read", "write"],
  "expires_at": "2027-02-08T00:00:00Z"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "key_abc123",
    "name": "Production Integration",
    "key": "sd_live_a1b2c3d4...",
    "scopes": ["read", "write"],
    "created_at": "2026-02-08T12:00:00Z",
    "expires_at": "2027-02-08T00:00:00Z"
  }
}
```

---

## Authorization & Permissions

### Scopes

| Scope | Description | Access |
|-------|-------------|--------|
| `read` | Read public data | Products, Categories |
| `write` | Create orders | Cart, Orders |
| `orders` | Order management | Order history, Tracking |
| `account` | Account management | Profile, Addresses |
| `admin` | Administrative access | All admin functions |
| `webhook` | Webhook management | Register webhooks |

### Role-Based Access

| Role | Permissions |
|------|-------------|
| `customer` | Own data, orders, cart |
| `admin` | All data, configuration |
| `ecommerce_manager` | Orders, products, reports |
| `warehouse_staff` | Inventory, shipping |

---

## Security Features

### Rate Limiting

| Endpoint | Limit | Window |
|----------|-------|--------|
| `/auth/login` | 5 | 15 minutes |
| `/auth/phone-otp` | 3 | 1 hour |
| `/auth/verify-otp` | 5 | 15 minutes |

### Security Headers

```
X-Frame-Options: DENY
X-Content-Type-Options: nosniff
Strict-Transport-Security: max-age=31536000
Content-Security-Policy: default-src 'self'
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
