# CSRF Protection Implementation

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-CSRF-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Understanding CSRF](#understanding-csrf)
3. [CSRF Token Implementation](#csrf-token-implementation)
4. [Double Submit Cookie Pattern](#double-submit-cookie-pattern)
5. [SameSite Cookies](#samesite-cookies)
6. [Framework Implementation](#framework-implementation)
7. [API CSRF Protection](#api-csrf-protection)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines Cross-Site Request Forgery (CSRF) protection mechanisms for the Smart Distribution E-Commerce Platform.

### 1.2 Protection Layers

| Layer | Mechanism | Coverage |
|-------|-----------|----------|
| Primary | CSRF Tokens | Form submissions |
| Secondary | SameSite Cookies | All requests |
| Tertiary | Referrer Validation | Sensitive operations |

---

## 2. Understanding CSRF

### 2.1 Attack Scenario

```
Attacker's Site (evil.com)          User's Browser              Smart Distribution
        |                                 |                          |
        │ 1. User visits evil.com         │                          │
        │◀────────────────────────────────│                          │
        │                                 │                          │
        │ 2. Page contains hidden form    │                          │
        │    <form action="https://      │                          │
        │     shop.smartdistributionbd   │                          │
        │     .com/account/delete"       │                          │
        │     method="POST">             │                          │
        │      <input type="hidden"      │                          │
        │       name="confirm"           │                          │
        │       value="yes">             │                          │
        │    </form>                     │                          │
        │    <script>document.forms[0]   │                          │
        │     .submit();</script>        │                          │
        │                                 │                          │
        │                                 │ 3. Auto-submit form      │
        │                                 │ with user's cookies      │
        │                                 │─────────────────────────▶│
        │                                 │                          │
        │                                 │                          │ 4. Process request
        │                                 │                          │    (if no CSRF protection)
```

---

## 3. CSRF Token Implementation

### 3.1 Token Generation & Validation

```python
import secrets
import hashlib
import hmac
from datetime import datetime, timedelta

class CSRFProtection:
    """CSRF token protection"""
    
    TOKEN_LENGTH = 32
    TOKEN_TTL = 3600  # 1 hour
    
    def __init__(self, secret_key):
        self.secret_key = secret_key
    
    def generate_token(self, session_id: str) -> str:
        """
        Generate CSRF token bound to session.
        """
        # Create token with timestamp
        timestamp = int(datetime.utcnow().timestamp())
        nonce = secrets.token_hex(16)
        
        # Create HMAC
        data = f"{session_id}:{timestamp}:{nonce}"
        signature = hmac.new(
            self.secret_key.encode(),
            data.encode(),
            hashlib.sha256
        ).hexdigest()[:16]
        
        token = f"{timestamp}:{nonce}:{signature}"
        
        # Base64 encode for transport
        import base64
        return base64.b64encode(token.encode()).decode()
    
    def validate_token(self, token: str, session_id: str) -> bool:
        """
        Validate CSRF token.
        """
        try:
            import base64
            decoded = base64.b64decode(token.encode()).decode()
            timestamp_str, nonce, signature = decoded.rsplit(':', 2)
            timestamp = int(timestamp_str)
            
            # Check expiration
            if datetime.utcnow().timestamp() - timestamp > self.TOKEN_TTL:
                return False
            
            # Verify HMAC
            data = f"{session_id}:{timestamp}:{nonce}"
            expected_sig = hmac.new(
                self.secret_key.encode(),
                data.encode(),
                hashlib.sha256
            ).hexdigest()[:16]
            
            return hmac.compare_digest(signature, expected_sig)
            
        except Exception:
            return False
```

### 3.2 Odoo CSRF Integration

```python
# controllers/csrf_mixin.py
from odoo import http
from odoo.http import request

class CSRFProtectedController(http.Controller):
    """Mixin for CSRF-protected controllers"""
    
    def _get_csrf_token(self):
        """Get or generate CSRF token for current session"""
        session = request.session
        
        if not session.get('csrf_token'):
            csrf = CSRFProtection(request.env['ir.config_parameter']
                                 .sudo().get_param('sd.csrf_secret'))
            session['csrf_token'] = csrf.generate_token(session.sid)
        
        return session['csrf_token']
    
    def _validate_csrf(self, token=None):
        """Validate CSRF token from request"""
        if request.httprequest.method not in ('POST', 'PUT', 'DELETE', 'PATCH'):
            return True
        
        # Get token from request
        if token is None:
            token = request.httprequest.headers.get('X-CSRF-Token') or \
                   request.params.get('csrf_token')
        
        if not token:
            raise http.AuthenticationError('CSRF token missing')
        
        # Validate
        csrf = CSRFProtection(request.env['ir.config_parameter']
                             .sudo().get_param('sd.csrf_secret'))
        
        if not csrf.validate_token(token, request.session.sid):
            raise http.AuthenticationError('Invalid CSRF token')
        
        return True


# Usage in controller
class OrderController(CSRFProtectedController):
    
    @http.route('/shop/order', type='http', auth='user', methods=['GET'])
    def order_form(self, **kwargs):
        """Render order form with CSRF token"""
        return request.render('sd_ecommerce.order_form', {
            'csrf_token': self._get_csrf_token()
        })
    
    @http.route('/shop/order/submit', type='http', auth='user', methods=['POST'])
    def submit_order(self, **kwargs):
        """Process order submission"""
        # Validate CSRF
        self._validate_csrf()
        
        # Process order
        order = request.env['sale.order'].create({
            'partner_id': request.env.user.partner_id.id,
            # ... order data
        })
        
        return request.redirect(f'/shop/order/confirmation/{order.id}')
```

---

## 4. Double Submit Cookie Pattern

### 4.1 Implementation

```python
class DoubleSubmitCookieCSRF:
    """
    Double Submit Cookie pattern for stateless CSRF protection.
    Used for API endpoints.
    """
    
    def __init__(self, cookie_name='csrf_token'):
        self.cookie_name = cookie_name
    
    def generate_cookie_token(self):
        """Generate CSRF cookie token"""
        return secrets.token_urlsafe(32)
    
    def set_csrf_cookie(self, response, token):
        """Set CSRF token cookie"""
        response.set_cookie(
            self.cookie_name,
            token,
            secure=True,
            httponly=False,  # Must be accessible by JavaScript
            samesite='Strict',
            max_age=3600
        )
        return response
    
    def validate_request(self, request):
        """
        Validate CSRF token.
        Cookie token must match header token.
        """
        cookie_token = request.cookies.get(self.cookie_name)
        header_token = request.headers.get('X-CSRF-Token')
        
        if not cookie_token or not header_token:
            return False
        
        return secrets.compare_digest(cookie_token, header_token)
```

---

## 5. SameSite Cookies

### 5.1 Cookie Configuration

```python
# Flask/Django-style cookie settings
def set_secure_cookie(response, name, value):
    """Set cookie with CSRF protection"""
    response.set_cookie(
        name,
        value,
        secure=True,        # HTTPS only
        httponly=True,      # Not accessible via JavaScript
        samesite='Strict',  # No cross-site sending
        max_age=3600
    )
    return response


def set_csrf_cookie(response, token):
    """Set CSRF token cookie (not HttpOnly)"""
    response.set_cookie(
        'csrf_token',
        token,
        secure=True,
        httponly=False,     # JavaScript needs to read this
        samesite='Strict',
        max_age=3600
    )
    return response
```

### 5.2 Nginx SameSite Configuration

```nginx
# Set SameSite attribute for all cookies
proxy_cookie_path / "/; secure; HttpOnly; SameSite=Strict";
```

---

## 6. Framework Implementation

### 6.1 Next.js CSRF

```typescript
// lib/csrf.ts
import { NextRequest, NextResponse } from 'next/server';
import { cookies } from 'next/headers';

export class CSRFProtection {
  private static readonly TOKEN_NAME = 'csrf_token';
  private static readonly HEADER_NAME = 'X-CSRF-Token';
  
  static generateToken(): string {
    return crypto.randomUUID();
  }
  
  static setCSRFCookie(response: NextResponse, token: string): NextResponse {
    response.cookies.set({
      name: this.TOKEN_NAME,
      value: token,
      httpOnly: false, // JavaScript accessible
      secure: process.env.NODE_ENV === 'production',
      sameSite: 'strict',
      maxAge: 3600,
    });
    return response;
  }
  
  static validateRequest(request: NextRequest): boolean {
    const cookieToken = request.cookies.get(this.TOKEN_NAME)?.value;
    const headerToken = request.headers.get(this.HEADER_NAME);
    
    if (!cookieToken || !headerToken) {
      return false;
    }
    
    return cookieToken === headerToken;
  }
}

// Usage in API route
export async function POST(request: NextRequest) {
  // Validate CSRF
  if (!CSRFProtection.validateRequest(request)) {
    return NextResponse.json(
      { error: 'Invalid CSRF token' },
      { status: 403 }
    );
  }
  
  // Process request
  // ...
}
```

### 6.2 React CSRF Hook

```typescript
// hooks/useCSRF.ts
import { useState, useEffect } from 'react';

export function useCSRF() {
  const [csrfToken, setCsrfToken] = useState<string>('');
  
  useEffect(() => {
    // Get token from cookie
    const token = document.cookie
      .split('; ')
      .find(row => row.startsWith('csrf_token='))
      ?.split('=')[1];
    
    if (token) {
      setCsrfToken(token);
    } else {
      // Fetch new token if not present
      fetch('/api/csrf-token')
        .then(res => res.json())
        .then(data => setCsrfToken(data.token));
    }
  }, []);
  
  return csrfToken;
}

// Usage in form component
function OrderForm() {
  const csrfToken = useCSRF();
  
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    const response = await fetch('/api/orders', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRF-Token': csrfToken,
      },
      body: JSON.stringify(formData),
    });
    
    // Handle response
  };
  
  return (
    <form onSubmit={handleSubmit}>
      <input type="hidden" name="csrf_token" value={csrfToken} />
      {/* Form fields */}
    </form>
  );
}
```

---

## 7. API CSRF Protection

### 7.1 API-Specific Protection

```python
class APICSRFProtection:
    """
    CSRF protection for stateless APIs.
    Uses combination of:
    1. SameSite=Strict cookies
    2. Custom headers (cannot be set cross-origin)
    3. Origin validation
    """
    
    ALLOWED_ORIGINS = [
        'https://shop.smartdistributionbd.com',
        'https://admin.smartdistributionbd.com',
    ]
    
    @classmethod
    def protect_api(cls, request):
        """
        Apply CSRF protection to API request.
        For AJAX/fetch requests with proper headers.
        """
        # Method check
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True
        
        # Origin validation
        origin = request.headers.get('Origin')
        if origin and origin not in cls.ALLOWED_ORIGINS:
            return False
        
        # Custom header check (simple request cannot set custom headers)
        if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
            return False
        
        # Content-Type validation
        content_type = request.headers.get('Content-Type', '')
        allowed_types = ['application/json', 'application/x-www-form-urlencoded']
        if not any(ct in content_type for ct in allowed_types):
            return False
        
        return True
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
