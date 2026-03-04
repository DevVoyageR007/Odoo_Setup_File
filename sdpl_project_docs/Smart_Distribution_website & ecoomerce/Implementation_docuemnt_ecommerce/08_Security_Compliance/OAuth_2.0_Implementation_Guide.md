# OAuth 2.0 Implementation Guide

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-OAUTH-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [OAuth 2.0 Overview](#oauth-20-overview)
3. [Architecture & Flows](#architecture--flows)
4. [Implementation Details](#implementation-details)
5. [Token Management](#token-management)
6. [Security Best Practices](#security-best-practices)
7. [Client Integration](#client-integration)
8. [Testing & Validation](#testing--validation)
9. [Troubleshooting](#troubleshooting)

---

## 1. Executive Summary

### 1.1 Purpose

This guide provides comprehensive implementation details for OAuth 2.0 authentication in the Smart Distribution E-Commerce Platform, enabling secure delegated access for web applications, mobile apps, and third-party integrations.

### 1.2 OAuth 2.0 Grant Types Supported

| Grant Type | Use Case | Security Level |
|------------|----------|----------------|
| **Authorization Code** | Web applications, mobile apps | High (with PKCE) |
| **Client Credentials** | Server-to-server API calls | High |
| **Refresh Token** | Token renewal | High |
| **Device Code** | Input-constrained devices | Medium |

### 1.3 Endpoints

| Endpoint | URL | Description |
|----------|-----|-------------|
| Authorization | `/oauth/authorize` | Initiate OAuth flow |
| Token | `/oauth/token` | Exchange code for tokens |
| Refresh | `/oauth/token` | Refresh access token |
| Revoke | `/oauth/revoke` | Revoke tokens |
| Introspect | `/oauth/introspect` | Token validation |

---

## 2. OAuth 2.0 Overview

### 2.1 Core Concepts

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         OAUTH 2.0 ACTORS                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────┐          ┌─────────────────┐          ┌─────────────┐ │
│  │   Resource      │◀────────▶│   Resource      │◀────────▶│   Client    │ │
│  │   Owner         │          │   Server        │          │ Application │ │
│  │   (User)        │          │   (Odoo)        │          │             │ │
│  └─────────────────┘          └─────────────────┘          └─────────────┘ │
│          │                            ▲                            │       │
│          │                            │                            │       │
│          │     Authorizes access      │                            │       │
│          └────────────────────────────┘                            │       │
│                                                                    │       │
│                              Requests access token                  │       │
│                              on behalf of user                     │       │
│                              (with authorization grant)            │       │
│                                                                    │       │
│                              Returns access token                  │       │
│                              (and optionally refresh token)        │       │
│                                                                    ▼       │
│                                                          ┌─────────────┐   │
│                                                          │  Access     │   │
│                                                          │  Token      │   │
│                                                          └─────────────┘   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Token Types

| Token Type | Purpose | Lifetime | Storage |
|------------|---------|----------|---------|
| **Access Token** | API access authorization | 15 minutes | Client memory |
| **Refresh Token** | Obtain new access tokens | 7 days | Secure storage |
| **ID Token** | User identity claims | 15 minutes | Client memory |

---

## 3. Architecture & Flows

### 3.1 Authorization Code Flow with PKCE

```
┌─────────┐                                            ┌─────────────────┐
│  Client │                                            │  Authorization  │
│         │                                            │     Server      │
└────┬────┘                                            └────────┬────────┘
     │                                                          │
     │  1. Authorization Request + PKCE                         │
     │     GET /oauth/authorize?                                │
     │       response_type=code&                                │
     │       client_id=CLIENT_ID&                               │
     │       redirect_uri=REDIRECT_URI&                         │
     │       scope=read write&                                  │
     │       state=STATE&                                       │
     │       code_challenge=CODE_CHALLENGE&                     │
     │       code_challenge_method=S256                         │
     │─────────────────────────────────────────────────────────▶│
     │                                                          │
     │  2. User Authentication & Consent                        │
     │◀─────────────────────────────────────────────────────────│
     │                                                          │
     │  3. Authorization Code Redirect                          │
     │     HTTP/1.1 302 Found                                   │
     │     Location: REDIRECT_URI?                              │
     │       code=AUTHORIZATION_CODE&                           │
     │       state=STATE                                        │
     │◀─────────────────────────────────────────────────────────│
     │                                                          │
     │  4. Token Request                                        │
     │     POST /oauth/token                                    │
     │     Content-Type: application/x-www-form-urlencoded      │
     │     grant_type=authorization_code&                       │
     │     code=AUTHORIZATION_CODE&                             │
     │     redirect_uri=REDIRECT_URI&                           │
     │     client_id=CLIENT_ID&                                 │
     │     code_verifier=CODE_VERIFIER                          │
     │─────────────────────────────────────────────────────────▶│
     │                                                          │
     │  5. Token Response                                       │
     │     HTTP/1.1 200 OK                                      │
     │     Content-Type: application/json                       │
     │     {                                                    │
     │       "access_token": "eyJhbG...",                       │
     │       "token_type": "Bearer",                            │
     │       "expires_in": 900,                                 │
     │       "refresh_token": "dGhpcyB...",                     │
     │       "scope": "read write"                              │
     │     }                                                    │
     │◀─────────────────────────────────────────────────────────│
     │                                                          │
     │  6. API Request with Access Token                        │
     │     GET /api/v1/user/profile                             │
     │     Authorization: Bearer eyJhbG...                      │
     │─────────────────────────────────────────────────────────▶│
     │                                                          │
     │  7. Protected Resource Response                          │
     │◀─────────────────────────────────────────────────────────│
     │                                                          │
```

### 3.2 Client Credentials Flow

```
┌─────────────────┐                                  ┌─────────────────┐
│  Client App     │                                  │  Token Endpoint │
│  (Server)       │                                  │                 │
└────────┬────────┘                                  └────────┬────────┘
         │                                                    │
         │  1. Token Request                                  │
         │     POST /oauth/token                              │
         │     Authorization: Basic BASE64(client_id:secret)  │
         │     Content-Type: application/x-www-form-urlencoded│
         │     grant_type=client_credentials&                 │
         │     scope=api:read api:write                       │
         │───────────────────────────────────────────────────▶│
         │                                                    │
         │  2. Token Response                                 │
         │     {                                              │
         │       "access_token": "eyJhbG...",                 │
         │       "token_type": "Bearer",                      │
         │       "expires_in": 3600                           │
         │     }                                              │
         │◀───────────────────────────────────────────────────│
```

---

## 4. Implementation Details

### 4.1 Odoo OAuth Provider Configuration

```python
# models/oauth_provider.py
from odoo import models, fields, api
import secrets
import hashlib
import base64

class OAuthClient(models.Model):
    """OAuth 2.0 Client Registration"""
    
    _name = 'sd.oauth.client'
    _description = 'OAuth 2.0 Client'
    
    name = fields.Char(string='Client Name', required=True)
    client_id = fields.Char(string='Client ID', readonly=True)
    client_secret = fields.Char(string='Client Secret', readonly=True)
    client_type = fields.Selection([
        ('public', 'Public (SPA, Mobile)'),
        ('confidential', 'Confidential (Web Server)')
    ], default='confidential', required=True)
    
    redirect_uris = fields.Json(string='Redirect URIs')
    allowed_scopes = fields.Json(string='Allowed Scopes', default=['read', 'write'])
    default_scopes = fields.Json(string='Default Scopes', default=['read'])
    
    is_active = fields.Boolean(default=True)
    created_at = fields.Datetime(default=lambda self: fields.Datetime.now())
    
    # Security settings
    require_pkce = fields.Boolean(string='Require PKCE', default=True)
    allow_refresh_token = fields.Boolean(default=True)
    access_token_ttl = fields.Integer(string='Access Token TTL (seconds)', default=900)
    refresh_token_ttl = fields.Integer(string='Refresh Token TTL (seconds)', default=604800)
    
    @api.model
    def create(self, vals):
        """Generate client credentials on creation"""
        vals['client_id'] = f'client_{secrets.token_urlsafe(16)}'
        if vals.get('client_type') == 'confidential':
            raw_secret = secrets.token_urlsafe(32)
            vals['client_secret'] = hashlib.sha256(raw_secret.encode()).hexdigest()
            # Return raw secret only once (in context)
            self.env.context['raw_client_secret'] = raw_secret
        return super().create(vals)


class OAuthAuthorizationCode(models.Model):
    """OAuth 2.0 Authorization Code"""
    
    _name = 'sd.oauth.code'
    _description = 'OAuth Authorization Code'
    
    code = fields.Char(string='Authorization Code', required=True, index=True)
    client_id = fields.Many2one('sd.oauth.client', required=True)
    user_id = fields.Many2one('res.users', required=True)
    redirect_uri = fields.Char(string='Redirect URI', required=True)
    scope = fields.Char(string='Scope')
    
    code_challenge = fields.Char(string='PKCE Code Challenge')
    code_challenge_method = fields.Char(string='PKCE Method', default='S256')
    
    expires_at = fields.Datetime(string 'Expires At', required=True)
    used = fields.Boolean(default=False)
    
    def is_valid(self):
        """Check if authorization code is valid"""
        return (
            not self.used and
            self.expires_at > fields.Datetime.now()
        )


class OAuthToken(models.Model):
    """OAuth 2.0 Access and Refresh Tokens"""
    
    _name = 'sd.oauth.token'
    _description = 'OAuth Token'
    
    token_type = fields.Selection([
        ('access', 'Access Token'),
        ('refresh', 'Refresh Token')
    ], required=True)
    
    token_hash = fields.Char(string='Token Hash', required=True, index=True)
    client_id = fields.Many2one('sd.oauth.client', required=True)
    user_id = fields.Many2one('res.users')
    scope = fields.Char(string='Scope')
    
    expires_at = fields.Datetime(string='Expires At')
    revoked_at = fields.Datetime(string='Revoked At')
    
    # Token metadata
    ip_address = fields.Char(string 'IP Address')
    user_agent = fields.Char(string='User Agent')
    
    def is_valid(self):
        """Check if token is valid"""
        return (
            not self.revoked_at and
            (not self.expires_at or self.expires_at > fields.Datetime.now())
        )
```

### 4.2 PKCE Implementation

```python
class PKCEHelper:
    """PKCE (Proof Key for Code Exchange) implementation"""
    
    @staticmethod
    def generate_code_verifier():
        """Generate PKCE code verifier"""
        # 128 characters random string
        return base64.urlsafe_b64encode(
            secrets.token_bytes(96)
        ).decode('utf-8').rstrip('=')
    
    @staticmethod
    def generate_code_challenge(verifier, method='S256'):
        """Generate PKCE code challenge from verifier"""
        if method == 'S256':
            digest = hashlib.sha256(verifier.encode()).digest()
            return base64.urlsafe_b64encode(digest).decode('utf-8').rstrip('=')
        elif method == 'plain':
            return verifier
        else:
            raise ValueError(f'Unsupported PKCE method: {method}')
    
    @staticmethod
    def verify_code_challenge(verifier, challenge, method='S256'):
        """Verify PKCE code challenge"""
        computed = PKCEHelper.generate_code_challenge(verifier, method)
        return secrets.compare_digest(computed, challenge)
```

### 4.3 OAuth Controllers

```python
# controllers/oauth_controller.py
from odoo import http
from odoo.http import request
import json
import secrets

class OAuthController(http.Controller):
    
    @http.route('/oauth/authorize', type='http', auth='user', methods=['GET'])
    def authorize(self, **kwargs):
        """OAuth 2.0 Authorization Endpoint"""
        client_id = kwargs.get('client_id')
        response_type = kwargs.get('response_type')
        redirect_uri = kwargs.get('redirect_uri')
        scope = kwargs.get('scope', '')
        state = kwargs.get('state')
        code_challenge = kwargs.get('code_challenge')
        code_challenge_method = kwargs.get('code_challenge_method', 'S256')
        
        # Validate parameters
        if response_type != 'code':
            return self._error_redirect(redirect_uri, 'unsupported_response_type', state)
        
        # Validate client
        client = request.env['sd.oauth.client'].sudo().search([
            ('client_id', '=', client_id),
            ('is_active', '=', True)
        ], limit=1)
        
        if not client:
            return self._error_redirect(redirect_uri, 'invalid_client', state)
        
        # Validate redirect URI
        if redirect_uri not in client.redirect_uris:
            return self._error_redirect(redirect_uri, 'invalid_redirect_uri', state)
        
        # Check PKCE requirement
        if client.require_pkce and not code_challenge:
            return self._error_redirect(redirect_uri, 'invalid_request', state)
        
        # Store authorization request in session
        auth_request = {
            'client_id': client.id,
            'redirect_uri': redirect_uri,
            'scope': scope,
            'state': state,
            'code_challenge': code_challenge,
            'code_challenge_method': code_challenge_method,
        }
        request.session['oauth_auth_request'] = auth_request
        
        # Render consent page
        return request.render('sd_ecommerce_website.oauth_consent', {
            'client_name': client.name,
            'scopes': scope.split(),
            'user': request.env.user,
        })
    
    @http.route('/oauth/authorize/approve', type='http', auth='user', methods=['POST'])
    def authorize_approve(self, **kwargs):
        """Handle user approval of authorization"""
        auth_request = request.session.get('oauth_auth_request')
        if not auth_request:
            return request.redirect('/error?message=invalid_session')
        
        # Generate authorization code
        code = secrets.token_urlsafe(32)
        
        # Store authorization code
        request.env['sd.oauth.code'].sudo().create({
            'code': code,
            'client_id': auth_request['client_id'],
            'user_id': request.env.user.id,
            'redirect_uri': auth_request['redirect_uri'],
            'scope': auth_request['scope'],
            'code_challenge': auth_request.get('code_challenge'),
            'code_challenge_method': auth_request.get('code_challenge_method'),
            'expires_at': fields.Datetime.now() + timedelta(minutes=10),
        })
        
        # Redirect with authorization code
        redirect_url = f"{auth_request['redirect_uri']}?code={code}"
        if auth_request.get('state'):
            redirect_url += f"&state={auth_request['state']}"
        
        return request.redirect(redirect_url)
    
    @http.route('/oauth/token', type='json', auth='none', methods=['POST'], csrf=False)
    def token(self, **kwargs):
        """OAuth 2.0 Token Endpoint"""
        data = request.jsonrequest
        grant_type = data.get('grant_type')
        
        if grant_type == 'authorization_code':
            return self._handle_authorization_code_grant(data)
        elif grant_type == 'refresh_token':
            return self._handle_refresh_token_grant(data)
        elif grant_type == 'client_credentials':
            return self._handle_client_credentials_grant(data)
        else:
            return self._error_response('unsupported_grant_type')
    
    def _handle_authorization_code_grant(self, data):
        """Handle authorization code exchange"""
        code = data.get('code')
        redirect_uri = data.get('redirect_uri')
        client_id = data.get('client_id')
        code_verifier = data.get('code_verifier')
        
        # Find authorization code
        auth_code = request.env['sd.oauth.code'].sudo().search([
            ('code', '=', code),
            ('used', '=', False)
        ], limit=1)
        
        if not auth_code or not auth_code.is_valid():
            return self._error_response('invalid_grant')
        
        # Validate client
        if auth_code.client_id.client_id != client_id:
            return self._error_response('invalid_client')
        
        # Validate redirect URI
        if auth_code.redirect_uri != redirect_uri:
            return self._error_response('invalid_grant')
        
        # Verify PKCE
        if auth_code.code_challenge:
            if not code_verifier:
                return self._error_response('invalid_request')
            if not PKCEHelper.verify_code_challenge(
                code_verifier,
                auth_code.code_challenge,
                auth_code.code_challenge_method
            ):
                return self._error_response('invalid_grant')
        
        # Mark code as used
        auth_code.used = True
        
        # Generate tokens
        return self._generate_token_response(
            auth_code.client_id,
            auth_code.user_id,
            auth_code.scope
        )
    
    def _generate_token_response(self, client, user, scope):
        """Generate access and refresh tokens"""
        # Generate access token
        access_token = secrets.token_urlsafe(32)
        access_token_hash = hashlib.sha256(access_token.encode()).hexdigest()
        
        request.env['sd.oauth.token'].sudo().create({
            'token_type': 'access',
            'token_hash': access_token_hash,
            'client_id': client.id,
            'user_id': user.id if user else False,
            'scope': scope,
            'expires_at': fields.Datetime.now() + timedelta(seconds=client.access_token_ttl),
        })
        
        response = {
            'access_token': access_token,
            'token_type': 'Bearer',
            'expires_in': client.access_token_ttl,
            'scope': scope,
        }
        
        # Generate refresh token if allowed
        if client.allow_refresh_token:
            refresh_token = secrets.token_urlsafe(32)
            refresh_token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
            
            request.env['sd.oauth.token'].sudo().create({
                'token_type': 'refresh',
                'token_hash': refresh_token_hash,
                'client_id': client.id,
                'user_id': user.id if user else False,
                'scope': scope,
                'expires_at': fields.Datetime.now() + timedelta(seconds=client.refresh_token_ttl),
            })
            
            response['refresh_token'] = refresh_token
        
        return response
    
    def _error_response(self, error, error_description=None):
        """Return OAuth error response"""
        response = {'error': error}
        if error_description:
            response['error_description'] = error_description
        return response
```

---

## 5. Token Management

### 5.1 JWT Token Structure

```python
import jwt
from datetime import datetime, timedelta

class JWTManager:
    """JWT Token Manager for OAuth 2.0"""
    
    def __init__(self):
        self.private_key = open('/etc/ssl/private/oauth.key').read()
        self.public_key = open('/etc/ssl/certs/oauth.pub').read()
        self.algorithm = 'RS256'
    
    def create_access_token(self, user_id, client_id, scope, claims=None):
        """Create JWT access token"""
        payload = {
            'iss': 'https://auth.smartdistributionbd.com',
            'sub': str(user_id),
            'aud': 'https://api.smartdistributionbd.com',
            'azp': client_id,
            'scope': scope,
            'iat': datetime.utcnow(),
            'exp': datetime.utcnow() + timedelta(minutes=15),
            'jti': secrets.token_urlsafe(16),  # Unique token ID
        }
        
        if claims:
            payload.update(claims)
        
        return jwt.encode(payload, self.private_key, algorithm=self.algorithm)
    
    def validate_access_token(self, token):
        """Validate JWT access token"""
        try:
            payload = jwt.decode(
                token,
                self.public_key,
                algorithms=[self.algorithm],
                audience='https://api.smartdistributionbd.com',
                issuer='https://auth.smartdistributionbd.com'
            )
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
```

### 5.2 Token Introspection

```python
@http.route('/oauth/introspect', type='json', auth='none', methods=['POST'], csrf=False)
def introspect_token(self, **kwargs):
    """OAuth 2.0 Token Introspection (RFC 7662)"""
    data = request.jsonrequest
    token = data.get('token')
    token_type_hint = data.get('token_type_hint', 'access_token')
    
    # Authenticate client
    client_id, client_secret = self._extract_client_credentials(request)
    client = self._authenticate_client(client_id, client_secret)
    
    if not client:
        return {'active': False}
    
    # Find token
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    token_record = request.env['sd.oauth.token'].sudo().search([
        ('token_hash', '=', token_hash)
    ], limit=1)
    
    if not token_record or not token_record.is_valid():
        return {'active': False}
    
    # Return token metadata
    return {
        'active': True,
        'scope': token_record.scope,
        'client_id': token_record.client_id.client_id,
        'username': token_record.user_id.login if token_record.user_id else None,
        'token_type': token_record.token_type,
        'exp': int(token_record.expires_at.timestamp()) if token_record.expires_at else None,
        'iat': int(token_record.create_date.timestamp()),
        'sub': str(token_record.user_id.id) if token_record.user_id else None,
    }
```

---

## 6. Security Best Practices

### 6.1 Security Checklist

| Check | Implementation | Verification |
|-------|---------------|------------|
| ✓ HTTPS Only | TLS 1.3 required | SSL Labs A+ rating |
| ✓ PKCE Required | For all public clients | Code verification |
| ✓ Short-lived tokens | 15 min access, 7 day refresh | Token TTL |
| ✓ Secure storage | Hash tokens in database | Database inspection |
| ✓ State parameter | CSRF protection | Request validation |
| ✓ Scope validation | Enforce least privilege | API testing |
| ✓ Rate limiting | Prevent brute force | Load testing |
| ✓ Token rotation | New refresh on each use | Token flow test |

### 6.2 Threat Mitigation

| Threat | Mitigation |
|--------|------------|
| Authorization Code Interception | PKCE required for all clients |
| Token Theft | Short-lived tokens + HTTPS only |
| CSRF Attacks | State parameter validation |
| Replay Attacks | Token binding + one-time use codes |
| Client Impersonation | Client authentication for confidential clients |

---

## 7. Client Integration

### 7.1 Next.js Integration Example

```typescript
// lib/auth/oauth.ts
import crypto from 'crypto';

export class OAuthClient {
  private clientId: string;
  private redirectUri: string;
  private authorizationEndpoint: string;
  private tokenEndpoint: string;
  
  constructor(config: OAuthConfig) {
    this.clientId = config.clientId;
    this.redirectUri = config.redirectUri;
    this.authorizationEndpoint = config.authorizationEndpoint;
    this.tokenEndpoint = config.tokenEndpoint;
  }
  
  // Generate PKCE parameters
  generatePKCE() {
    const verifier = this.base64URLEncode(crypto.randomBytes(32));
    const challenge = this.base64URLEncode(
      crypto.createHash('sha256').update(verifier).digest()
    );
    return {
      code_verifier: verifier,
      code_challenge: challenge,
      code_challenge_method: 'S256'
    };
  }
  
  private base64URLEncode(buffer: Buffer): string {
    return buffer.toString('base64')
      .replace(/\+/g, '-')
      .replace(/\//g, '_')
      .replace(/=/g, '');
  }
  
  // Build authorization URL
  getAuthorizationUrl(scopes: string[], state?: string): { url: string; codeVerifier: string } {
    const pkce = this.generatePKCE();
    const params = new URLSearchParams({
      response_type: 'code',
      client_id: this.clientId,
      redirect_uri: this.redirectUri,
      scope: scopes.join(' '),
      code_challenge: pkce.code_challenge,
      code_challenge_method: pkce.code_challenge_method,
    });
    
    if (state) {
      params.append('state', state);
    }
    
    return {
      url: `${this.authorizationEndpoint}?${params.toString()}`,
      codeVerifier: pkce.code_verifier
    };
  }
  
  // Exchange code for tokens
  async exchangeCode(code: string, codeVerifier: string): Promise<TokenResponse> {
    const response = await fetch(this.tokenEndpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams({
        grant_type: 'authorization_code',
        code,
        redirect_uri: this.redirectUri,
        client_id: this.clientId,
        code_verifier: codeVerifier,
      }),
    });
    
    if (!response.ok) {
      throw new Error('Token exchange failed');
    }
    
    return response.json();
  }
  
  // Refresh access token
  async refreshToken(refreshToken: string): Promise<TokenResponse> {
    const response = await fetch(this.tokenEndpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams({
        grant_type: 'refresh_token',
        refresh_token: refreshToken,
        client_id: this.clientId,
      }),
    });
    
    if (!response.ok) {
      throw new Error('Token refresh failed');
    }
    
    return response.json();
  }
}
```

---

## 8. Testing & Validation

### 8.1 OAuth Flow Testing

```python
# tests/test_oauth.py
import unittest
from odoo.tests.common import HttpCase

class TestOAuthFlows(HttpCase):
    
    def test_authorization_code_flow(self):
        """Test complete authorization code flow"""
        # Create test client
        client = self.env['sd.oauth.client'].create({
            'name': 'Test Client',
            'redirect_uris': ['https://test.example.com/callback'],
            'client_type': 'confidential',
        })
        
        # Step 1: Get authorization URL
        pkce = PKCEHelper()
        code_verifier = pkce.generate_code_verifier()
        code_challenge = pkce.generate_code_challenge(code_verifier)
        
        # Step 2: Simulate authorization
        auth_response = self.url_open(
            f'/oauth/authorize?response_type=code&client_id={client.client_id}'
            f'&redirect_uri=https://test.example.com/callback&scope=read'
            f'&code_challenge={code_challenge}&code_challenge_method=S256'
        )
        
        # Step 3: Exchange code for token
        token_response = self.url_open(
            '/oauth/token',
            data={
                'grant_type': 'authorization_code',
                'code': auth_code,
                'redirect_uri': 'https://test.example.com/callback',
                'client_id': client.client_id,
                'code_verifier': code_verifier,
            }
        )
        
        self.assertIn('access_token', token_response.json())
```

---

## 9. Troubleshooting

### 9.1 Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `invalid_client` | Client ID not found | Verify client registration |
| `invalid_redirect_uri` | URI not in allowed list | Add URI to client config |
| `invalid_grant` | Code expired or used | Request new authorization code |
| `invalid_request` | Missing required parameter | Check request parameters |
| `unsupported_grant_type` | Invalid grant_type | Use supported grant type |
| `access_denied` | User denied consent | Re-initiate authorization |

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
