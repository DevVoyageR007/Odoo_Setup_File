# API Authentication Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Classification:** Internal Use

---

## Table of Contents

1. [Overview](#overview)
2. [Authentication Methods](#authentication-methods)
3. [OAuth 2.0 Implementation](#oauth-20-implementation)
4. [API Key Authentication](#api-key-authentication)
5. [Phone OTP Authentication](#phone-otp-authentication)
6. [JWT Token Structure](#jwt-token-structure)
7. [Token Management](#token-management)
8. [Security Best Practices](#security-best-practices)
9. [Implementation Examples](#implementation-examples)
10. [Troubleshooting](#troubleshooting)

---

## Overview

The Smart Distribution E-Commerce API supports multiple authentication methods to accommodate different use cases:

| Method | Use Case | Security Level |
|--------|----------|----------------|
| **OAuth 2.0** | Customer authentication, web/mobile apps | High |
| **API Key** | Server-to-server integration, webhooks | High |
| **Phone OTP** | Mobile-first customer authentication (Bangladesh) | High |

---

## Authentication Methods

### Method Selection Guide

```
┌─────────────────────────────────────────────────────────────────┐
│                    AUTHENTICATION FLOW                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Customer Login                    Server Integration            │
│  ┌──────────────┐                  ┌──────────────┐             │
│  │ Web/Mobile   │                  │ Backend/API  │             │
│  │   App        │                  │ Integration  │             │
│  └──────┬───────┘                  └──────┬───────┘             │
│         │                                 │                      │
│         ▼                                 ▼                      │
│  ┌──────────────┐                  ┌──────────────┐             │
│  │  OAuth 2.0   │                  │  API Key     │             │
│  │  + JWT       │                  │  Auth        │             │
│  └──────┬───────┘                  └──────┬───────┘             │
│         │                                 │                      │
│         │         Mobile First            │                      │
│         └────────┬────────────────────────┘                      │
│                  ▼                                               │
│          ┌──────────────┐                                       │
│          │ Phone OTP    │                                       │
│          │ (Bangladesh) │                                       │
│          └──────────────┘                                       │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## OAuth 2.0 Implementation

### OAuth 2.0 Flow (Authorization Code with PKCE)

```
┌─────────┐                                    ┌─────────────────┐
│  Client │                                    │  Authorization  │
│   App   │                                    │    Server       │
└────┬────┘                                    └────────┬────────┘
     │                                                  │
     │ 1. Authorization Request + code_challenge        │
     │─────────────────────────────────────────────────>│
     │                                                  │
     │ 2. Authorization Code                            │
     │<─────────────────────────────────────────────────│
     │                                                  │
     │ 3. Token Request + code_verifier                 │
     │─────────────────────────────────────────────────>│
     │                                                  │
     │ 4. Access Token + Refresh Token                  │
     │<─────────────────────────────────────────────────│
     │                                                  │
     │ 5. API Request with Access Token                 │
     │─────────────────────────────────────────────────>│
     │                                                  │
     │ 6. Protected Resource                            │
     │<─────────────────────────────────────────────────│
```

### Token Endpoint

**URL:** `POST /oauth/token`

**Request Headers:**
```
Content-Type: application/json
```

**Request Body (Password Grant):**
```json
{
  "grant_type": "password",
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "username": "customer@example.com",
  "password": "secure_password",
  "scope": "read write orders"
}
```

**Request Body (Refresh Token):**
```json
{
  "grant_type": "refresh_token",
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "refresh_token": "def50200a4c8d3b2e9f1..."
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

**Error Response:**
```json
{
  "error": "invalid_grant",
  "error_description": "The provided authorization grant is invalid"
}
```

### Using Access Tokens

Include the access token in the Authorization header:

```
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Scopes

| Scope | Description | Access Level |
|-------|-------------|--------------|
| `read` | Read-only access to public data | Customer |
| `write` | Create and modify orders, profile | Customer |
| `orders` | Full order management | Customer |
| `admin` | Administrative access | Admin |
| `webhook` | Webhook management | Admin |

---

## API Key Authentication

### API Key Types

| Type | Prefix | Format | Usage |
|------|--------|--------|-------|
| Live | `sd_live_` | `sd_live_{40_chars}` | Production |
| Test | `sd_test_` | `sd_test_{40_chars}` | Development |
| Webhook | `sd_wh_` | `sd_wh_{40_chars}` | Webhook verification |

### Generating API Keys

**Endpoint:** `POST /admin/api-keys`

**Request:**
```json
{
  "name": "Production Integration",
  "type": "live",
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
    "type": "live",
    "key": "sd_live_a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0",
    "scopes": ["read", "write"],
    "created_at": "2026-02-08T12:00:00Z",
    "expires_at": "2027-02-08T00:00:00Z"
  }
}
```

**⚠️ IMPORTANT:** The API key is only shown once. Store it securely.

### Using API Keys

**Header Method (Recommended):**
```
X-API-Key: sd_live_a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0
```

**Query Parameter (Alternative):**
```
GET /api/v1/orders?api_key=sd_live_a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0
```

### API Key Security

```python
# Python - Secure API Key Storage
import os
from functools import wraps

API_KEY = os.environ.get('SD_API_KEY')  # Never hardcode

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or not validate_api_key(api_key):
            return {'error': 'Invalid API key'}, 401
        return f(*args, **kwargs)
    return decorated_function
```

---

## Phone OTP Authentication

### Overview

Phone OTP authentication is optimized for the Bangladesh market where mobile-first access is prevalent.

### OTP Flow

```
┌─────────┐         ┌──────────────┐         ┌─────────────┐
│  User   │         │  API Server  │         │ SMS Gateway │
└────┬────┘         └──────┬───────┘         └──────┬──────┘
     │                     │                        │
     │ 1. Request OTP      │                        │
     │────────────────────>│                        │
     │                     │                        │
     │                     │ 2. Generate OTP        │
     │                     │ 3. Store in Redis      │
     │                     │                        │
     │                     │ 4. Send SMS            │
     │                     │───────────────────────>│
     │                     │                        │
     │ 5. Receive SMS      │                        │
     │<─────────────────────────────────────────────│
     │                     │                        │
     │ 6. Submit OTP       │                        │
     │────────────────────>│                        │
     │                     │                        │
     │                     │ 7. Verify OTP          │
     │                     │ 8. Generate Tokens     │
     │                     │                        │
     │ 9. Auth Response    │                        │
     │<────────────────────│                        │
```

### Request OTP

**Endpoint:** `POST /auth/phone-otp`

**Request:**
```json
{
  "phone": "+8801712345678",
  "device_id": "unique_device_identifier",
  "purpose": "login"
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

**Rate Limits:**
- Max 3 OTP requests per phone number per hour
- Max 5 OTP requests per IP per hour
- OTP expires after 5 minutes
- 60-second cooldown between requests

### Verify OTP

**Endpoint:** `POST /auth/verify-otp`

**Request:**
```json
{
  "phone": "+8801712345678",
  "otp": "123456",
  "device_id": "unique_device_identifier"
}
```

**Success Response:**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": 123,
      "name": "John Doe",
      "phone": "+8801712345678",
      "is_new_user": false
    },
    "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "Bearer",
    "expires_in": 3600,
    "refresh_token": "def50200a4c8d3b2e9f1..."
  }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": {
    "code": "INVALID_OTP",
    "message": "The OTP is invalid or has expired",
    "remaining_attempts": 2
  }
}
```

---

## JWT Token Structure

### Access Token Payload

```json
{
  "sub": "123",                    // Subject (User ID)
  "iss": "smart-distribution-api", // Issuer
  "aud": "smart-distribution-app", // Audience
  "iat": 1707402000,               // Issued At
  "exp": 1707405600,               // Expiration
  "jti": "unique-token-id",        // JWT ID
  "scope": "read write orders",    // Scopes
  "type": "access",
  "customer": {
    "id": 123,
    "email": "customer@example.com",
    "phone": "+8801712345678",
    "role": "customer"
  }
}
```

### Token Verification

```python
import jwt
from cryptography.hazmat.primitives import serialization

# Load public key
with open('public_key.pem', 'rb') as f:
    public_key = serialization.load_pem_public_key(f.read())

def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            public_key,
            algorithms=['RS256'],
            audience='smart-distribution-app',
            issuer='smart-distribution-api'
        )
        return {'valid': True, 'payload': payload}
    except jwt.ExpiredSignatureError:
        return {'valid': False, 'error': 'Token expired'}
    except jwt.InvalidTokenError as e:
        return {'valid': False, 'error': str(e)}
```

---

## Token Management

### Token Lifecycle

| Token Type | Lifetime | Refreshable | Storage |
|------------|----------|-------------|---------|
| Access Token | 1 hour | No | Memory only |
| Refresh Token | 30 days | Yes | Secure cookie |
| API Key | 1 year | No | Environment variable |

### Refresh Token Rotation

```python
# Refresh token endpoint
def refresh_access_token(refresh_token: str):
    # Validate refresh token
    token_data = validate_refresh_token(refresh_token)
    
    if not token_data:
        raise AuthenticationError("Invalid refresh token")
    
    # Generate new token pair
    new_access_token = generate_access_token(token_data['user_id'])
    new_refresh_token = generate_refresh_token(token_data['user_id'])
    
    # Revoke old refresh token
    revoke_refresh_token(refresh_token)
    
    return {
        'access_token': new_access_token,
        'refresh_token': new_refresh_token,
        'expires_in': 3600
    }
```

### Token Revocation

**Logout Endpoint:**
```
POST /auth/logout
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "all_devices": false
}
```

---

## Security Best Practices

### 1. HTTPS Only

All authentication requests must use HTTPS. Requests over HTTP will be rejected.

### 2. Secure Token Storage

```javascript
// Browser - Store tokens securely
// Access token in memory (not localStorage)
let accessToken = null;

// Refresh token in httpOnly cookie (set by server)

// React example
const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [accessToken, setAccessToken] = useState(null);
  
  const login = async (credentials) => {
    const response = await fetch('/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials)
    });
    const data = await response.json();
    setAccessToken(data.access_token);
    return data;
  };
  
  return (
    <AuthContext.Provider value={{ accessToken, login }}>
      {children}
    </AuthContext.Provider>
  );
}
```

### 3. Rate Limiting

| Endpoint | Limit | Window |
|----------|-------|--------|
| `/auth/login` | 5 | 15 minutes |
| `/auth/phone-otp` | 3 | 1 hour |
| `/auth/verify-otp` | 5 | 15 minutes |
| `/auth/register` | 3 | 1 hour |

### 4. CORS Configuration

```python
# Allowed origins
ALLOWED_ORIGINS = [
    'https://shop.smartdistributionbd.com',
    'https://admin.smartdistributionbd.com',
    'https://app.smartdistributionbd.com'
]
```

### 5. API Key Rotation

```python
# Rotate API keys every 90 days
async def rotate_api_key(old_key_id: str):
    # Generate new key
    new_key = await create_api_key()
    
    # Update integrations to use new key
    await notify_integrations(new_key)
    
    # Grace period - old key valid for 24 hours
    await schedule_key_revocation(old_key_id, delay_hours=24)
    
    return new_key
```

---

## Implementation Examples

### React/Next.js Authentication

```typescript
// hooks/useAuth.ts
import { createContext, useContext, useState, useEffect } from 'react';

interface AuthContextType {
  user: User | null;
  login: (email: string, password: string) => Promise<void>;
  loginWithPhone: (phone: string, otp: string) => Promise<void>;
  logout: () => Promise<void>;
  isLoading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // Token refresh mechanism
  useEffect(() => {
    const refreshToken = async () => {
      try {
        const response = await fetch('/api/auth/refresh', {
          method: 'POST',
          credentials: 'include' // Send cookies
        });
        
        if (response.ok) {
          const data = await response.json();
          setUser(data.user);
        }
      } catch (error) {
        console.error('Token refresh failed:', error);
      } finally {
        setIsLoading(false);
      }
    };

    refreshToken();
    
    // Refresh token every 50 minutes
    const interval = setInterval(refreshToken, 50 * 60 * 1000);
    return () => clearInterval(interval);
  }, []);

  const login = async (email: string, password: string) => {
    const response = await fetch('/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
      credentials: 'include'
    });

    if (!response.ok) {
      throw new Error('Login failed');
    }

    const data = await response.json();
    setUser(data.user);
  };

  const logout = async () => {
    await fetch('/api/auth/logout', {
      method: 'POST',
      credentials: 'include'
    });
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, login, logout, isLoading }}>
      {children}
    </AuthContext.Provider>
  );
}

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used within AuthProvider');
  return context;
};
```

### Python API Client

```python
# client/sd_api_client.py
import requests
from typing import Optional, Dict, Any

class SmartDistributionClient:
    def __init__(self, api_key: Optional[str] = None, base_url: str = None):
        self.base_url = base_url or "https://api.smartdistributionbd.com/v1"
        self.api_key = api_key
        self.access_token: Optional[str] = None
        self.session = requests.Session()
        
    def _get_headers(self) -> Dict[str, str]:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        elif self.api_key:
            headers["X-API-Key"] = self.api_key
            
        return headers
    
    def authenticate(self, email: str, password: str) -> Dict[str, Any]:
        """Authenticate and store access token"""
        response = self.session.post(
            f"{self.base_url}/auth/login",
            json={"email": email, "password": password},
            headers={"Content-Type": "application/json"}
        )
        response.raise_for_status()
        
        data = response.json()
        self.access_token = data["data"]["access_token"]
        return data
    
    def request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        """Make authenticated API request"""
        url = f"{self.base_url}{endpoint}"
        headers = {**self._get_headers(), **kwargs.pop("headers", {})}
        
        response = self.session.request(method, url, headers=headers, **kwargs)
        
        if response.status_code == 401:
            # Token expired - refresh and retry
            raise AuthenticationError("Token expired")
            
        response.raise_for_status()
        return response.json()
    
    def get_products(self, **params) -> Dict[str, Any]:
        return self.request("GET", "/products", params=params)
    
    def create_order(self, order_data: Dict) -> Dict[str, Any]:
        return self.request("POST", "/orders", json=order_data)

# Usage
client = SmartDistributionClient(api_key="sd_live_...")
# Or authenticate as customer
client.authenticate("user@example.com", "password")
products = client.get_products(category="baby-care")
```

---

## Troubleshooting

### Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `invalid_grant` | Wrong credentials | Check email/password |
| `invalid_client` | Invalid client ID/secret | Verify client credentials |
| `unauthorized` | Missing/invalid token | Refresh or re-authenticate |
| `token_expired` | Token expired | Use refresh token |
| `insufficient_scope` | Missing permissions | Request additional scopes |
| `rate_limit_exceeded` | Too many requests | Wait before retrying |
| `invalid_api_key` | Wrong API key | Check key format and validity |

### Debug Authentication

```bash
# Test OAuth token
curl -X POST https://api.smartdistributionbd.com/v1/oauth/token \
  -H "Content-Type: application/json" \
  -d '{
    "grant_type": "password",
    "client_id": "test_client",
    "client_secret": "test_secret",
    "username": "test@example.com",
    "password": "test_password"
  }' | jq .

# Test API key
curl -X GET https://api.smartdistributionbd.com/v1/products \
  -H "X-API-Key: sd_test_your_key_here" | jq .

# Decode JWT token (requires jwt-cli)
echo "YOUR_TOKEN" | jwt decode -
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial draft |
| 1.0 | Feb 8, 2026 | Technical Team | Complete guide |

---

## Related Documents

- RESTful API Specification Document
- API Endpoint Catalog
- API Security Best Practices
