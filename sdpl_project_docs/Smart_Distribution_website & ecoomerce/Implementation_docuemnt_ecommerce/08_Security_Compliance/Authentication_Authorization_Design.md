# Authentication & Authorization Design Document

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-AUTH-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Authentication Architecture](#authentication-architecture)
3. [Authorization Model](#authorization-model)
4. [User Identity Management](#user-identity-management)
5. [Multi-Factor Authentication](#multi-factor-authentication)
6. [Session Management](#session-management)
7. [API Authentication](#api-authentication)
8. [Social Authentication](#social-authentication)
9. [Password Management](#password-management)
10. [Implementation Guide](#implementation-guide)
11. [Security Considerations](#security-considerations)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines the authentication and authorization architecture for the Smart Distribution E-Commerce Platform, implementing a secure, scalable identity management system using OAuth 2.0, JWT tokens, and Role-Based Access Control (RBAC).

### 1.2 Authentication Methods

| Method | Use Case | Priority |
|--------|----------|----------|
| **OAuth 2.0 + JWT** | Primary authentication for web/mobile | High |
| **Phone OTP** | Passwordless login (Bangladesh preference) | High |
| **Social Login** | Google, Facebook for convenience | Medium |
| **API Keys** | Service-to-service authentication | High |
| **MFA** | Admin and sensitive operations | Critical |

---

## 2. Authentication Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     AUTHENTICATION ARCHITECTURE                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐        │
│  │   Client Apps   │    │   API Gateway   │    │  Auth Service   │        │
│  │                 │    │                 │    │   (Odoo)        │        │
│  │ • Next.js Web   │◀──▶│ • Rate Limiting │◀──▶│ • OAuth 2.0     │        │
│  │ • Mobile Apps   │    │ • JWT Validation│    │ • User Mgmt     │        │
│  │ • Admin Portal  │    │ • Request Routing│   │ • Token Mgmt    │        │
│  └─────────────────┘    └─────────────────┘    └─────────────────┘        │
│           │                      │                      │                   │
│           │                      │                      │                   │
│           ▼                      ▼                      ▼                   │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐        │
│  │  Social IdPs    │    │   Redis Cache   │    │   PostgreSQL    │        │
│  │                 │    │                 │    │                 │        │
│  │ • Google        │    │ • Sessions      │    │ • Users         │        │
│  │ • Facebook      │    │ • Tokens        │    │ • Credentials   │        │
│  │ • bKash         │    │ • Rate Limits   │    │ • Audit Logs    │        │
│  └─────────────────┘    └─────────────────┘    └─────────────────┘        │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Authentication Flow

```
┌─────────┐                                      ┌─────────┐
│  User   │                                      │  Server │
└────┬────┘                                      └────┬────┘
     │                                                │
     │ 1. POST /auth/login                            │
     │    {phone/email, password}                     │
     │───────────────────────────────────────────────▶│
     │                                                │
     │ 2. Validate credentials                        │
     │    Check password hash (Argon2)                │
     │    Verify account status                       │
     │                                                │
     │ 3. Check MFA requirement                       │
     │    If MFA enabled → Request MFA                │
     │◀───────────────────────────────────────────────│
     │                                                │
     │ 4. POST /auth/mfa/verify                       │
     │    {otp_code}                                  │
     │───────────────────────────────────────────────▶│
     │                                                │
     │ 5. Generate tokens                             │
     │    Access Token (JWT, 15 min)                  │
     │    Refresh Token (opaque, 7 days)              │
     │◀───────────────────────────────────────────────│
     │                                                │
     │ 6. Store refresh token (Redis)                 │
     │                                                │
     │ 7. Return tokens                               │
     │    {access_token, refresh_token, expires_in}   │
     │◀───────────────────────────────────────────────│
     │                                                │
     │ 8. API requests with Bearer token              │
     │    Authorization: Bearer <access_token>        │
     │───────────────────────────────────────────────▶│
     │                                                │
     │ 9. Validate JWT signature                      │
     │    Check expiration                            │
     │    Verify claims                               │
     │                                                │
     │ 10. Return protected resource                  │
     │◀───────────────────────────────────────────────│
     │                                                │
```

---

## 3. Authorization Model

### 3.1 Role-Based Access Control (RBAC)

```python
# RBAC Implementation in Odoo
from odoo import models, fields, api
from odoo.exceptions import AccessDenied

class RBACPolicy(models.Model):
    """Role-Based Access Control for E-Commerce"""
    
    _name = 'sd.rbac.policy'
    _description = 'RBAC Policy Definition'
    
    # Role Hierarchy
    ROLES = {
        'super_admin': {
            'level': 0,
            'inherits': [],
            'permissions': ['*'],  # All permissions
            'description': 'System super administrator'
        },
        'ecommerce_admin': {
            'level': 1,
            'inherits': [],
            'permissions': [
                'user:*', 'product:*', 'order:*', 'inventory:*',
                'report:*', 'setting:*', 'customer:read'
            ],
            'description': 'E-commerce platform administrator'
        },
        'ecommerce_manager': {
            'level': 2,
            'inherits': [],
            'permissions': [
                'product:*', 'order:*', 'inventory:read',
                'report:*', 'customer:read', 'promotion:*'
            ],
            'description': 'E-commerce operations manager'
        },
        'customer_service': {
            'level': 3,
            'inherits': [],
            'permissions': [
                'order:read', 'order:update:status',
                'customer:read', 'customer:update:support',
                'ticket:*'
            ],
            'description': 'Customer support representative'
        },
        'warehouse_staff': {
            'level': 4,
            'inherits': [],
            'permissions': [
                'order:read', 'order:update:fulfillment',
                'inventory:read', 'inventory:update:stock'
            ],
            'description': 'Warehouse operations staff'
        },
        'customer': {
            'level': 5,
            'inherits': [],
            'permissions': [
                'profile:read:self', 'profile:update:self',
                'order:create:self', 'order:read:self',
                'wishlist:*:self', 'address:*:self'
            ],
            'description': 'Registered customer'
        },
        'guest': {
            'level': 6,
            'inherits': [],
            'permissions': [
                'product:read', 'category:read',
                'cart:*', 'order:create:guest'
            ],
            'description': 'Unauthenticated visitor'
        }
    }
    
    def check_permission(self, user, permission_required):
        """Check if user has required permission"""
        user_role = user.role or 'guest'
        role_def = self.ROLES.get(user_role, self.ROLES['guest'])
        
        # Check explicit permissions
        permissions = role_def.get('permissions', [])
        
        # Wildcard permission
        if '*' in permissions:
            return True
        
        # Exact match
        if permission_required in permissions:
            return True
        
        # Pattern match (e.g., 'order:read:self' matches 'order:read:*')
        perm_parts = permission_required.split(':')
        for perm in permissions:
            perm_pattern = perm.split(':')
            if self._match_permission_pattern(perm_parts, perm_pattern):
                return True
        
        return False
    
    def _match_permission_pattern(self, required, pattern):
        """Match permission against pattern with wildcards"""
        if len(required) != len(pattern):
            return False
        
        for req_part, pat_part in zip(required, pattern):
            if pat_part != '*' and pat_part != req_part:
                return False
        
        return True
```

### 3.2 Permission Matrix

| Role | Product | Order | Customer | Inventory | Reports | Settings |
|------|---------|-------|----------|-----------|---------|----------|
| Super Admin | CRUD | CRUD | CRUD | CRUD | CRUD | CRUD |
| E-Commerce Admin | CRUD | CRUD | R | CRUD | CRUD | CRUD |
| E-Commerce Manager | CRUD | CRUD | R | R | CRUD | - |
| Customer Service | R | RU | RU | - | R | - |
| Warehouse Staff | R | RU | - | RU | - | - |
| Customer | R | CR (self) | RU (self) | - | - | - |
| Guest | R | C | - | - | - | - |

*C=Create, R=Read, U=Update, D=Delete*

---

## 4. User Identity Management

### 4.1 User Model

```python
# Extended Odoo User Model
class ResPartnerEcommerce(models.Model):
    _inherit = 'res.partner'
    
    # Authentication Fields
    phone = fields.Char(string='Phone Number', required=True, index=True)
    phone_verified = fields.Boolean(string='Phone Verified', default=False)
    email_verified = fields.Boolean(string='Email Verified', default=False)
    
    # Role & Status
    role = fields.Selection([
        ('guest', 'Guest'),
        ('customer', 'Customer'),
        ('warehouse_staff', 'Warehouse Staff'),
        ('customer_service', 'Customer Service'),
        ('ecommerce_manager', 'E-Commerce Manager'),
        ('ecommerce_admin', 'E-Commerce Admin'),
        ('super_admin', 'Super Admin'),
    ], string='User Role', default='guest')
    
    account_status = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended'),
        ('pending_verification', 'Pending Verification'),
        ('banned', 'Banned'),
    ], string='Account Status', default='pending_verification')
    
    # Security Fields
    failed_login_attempts = fields.Integer(string='Failed Login Attempts', default=0)
    last_failed_login = fields.Datetime(string='Last Failed Login')
    password_changed_at = fields.Datetime(string='Password Changed At')
    mfa_enabled = fields.Boolean(string='MFA Enabled', default=False)
    mfa_secret = fields.Char(string='MFA Secret', encrypted=True)
    
    # Audit Fields
    last_login_at = fields.Datetime(string='Last Login At')
    last_login_ip = fields.Char(string='Last Login IP')
    login_count = fields.Integer(string='Total Login Count', default=0)
    
    def authenticate(self, password):
        """Authenticate user with password"""
        # Check account status
        if self.account_status != 'active':
            raise AccessDenied('Account is not active')
        
        # Check for lockout
        if self.failed_login_attempts >= 5:
            lockout_time = self.last_failed_login + timedelta(minutes=30)
            if datetime.now() < lockout_time:
                raise AccessDenied('Account locked. Try again later.')
            self.failed_login_attempts = 0
        
        # Verify password
        if not self._verify_password(password):
            self.failed_login_attempts += 1
            self.last_failed_login = datetime.now()
            self.save()
            raise AccessDenied('Invalid credentials')
        
        # Successful login
        self.failed_login_attempts = 0
        self.last_login_at = datetime.now()
        self.login_count += 1
        self.save()
        
        return True
```

### 4.2 Identity Verification

```python
class IdentityVerification(models.Model):
    """Identity verification for KYC compliance"""
    
    _name = 'sd.identity.verification'
    _description = 'Customer Identity Verification'
    
    partner_id = fields.Many2one('res.partner', required=True)
    verification_type = fields.Selection([
        ('phone', 'Phone Number'),
        ('email', 'Email Address'),
        ('nid', 'National ID Card'),
        ('passport', 'Passport'),
        ('driving_license', 'Driving License'),
    ])
    
    verification_status = fields.Selection([
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
        ('expired', 'Expired'),
    ], default='pending')
    
    verification_data = fields.Encrypted(string='Verification Data')
    verified_at = fields.Datetime(string='Verified At')
    verified_by = fields.Many2one('res.users', string='Verified By')
    expires_at = fields.Datetime(string 'Expires At')
    
    def verify_phone_otp(self, otp_code):
        """Verify phone number with OTP"""
        # Validate OTP
        stored_otp = self.env['sd.otp.verification'].get_valid_otp(
            self.partner_id.phone
        )
        
        if stored_otp and stored_otp.code == otp_code:
            self.verification_status = 'verified'
            self.verified_at = datetime.now()
            self.partner_id.phone_verified = True
            self.partner_id.account_status = 'active'
            return True
        
        return False
```

---

## 5. Multi-Factor Authentication

### 5.1 MFA Implementation

```python
class MultiFactorAuth(models.Model):
    """Multi-Factor Authentication for Odoo"""
    
    _name = 'sd.mfa'
    _description = 'Multi-Factor Authentication'
    
    MFA_METHODS = [
        ('totp', 'TOTP Authenticator App'),
        ('sms', 'SMS OTP'),
        ('email', 'Email OTP'),
        ('backup_codes', 'Backup Codes'),
    ]
    
    partner_id = fields.Many2one('res.partner', required=True)
    method = fields.Selection(MFA_METHODS, required=True)
    secret = fields.Encrypted(string='MFA Secret')
    is_active = fields.Boolean(default=False)
    backup_codes = fields.Encrypted(string='Backup Codes')
    
    def generate_totp_secret(self):
        """Generate TOTP secret for authenticator apps"""
        import pyotp
        secret = pyotp.random_base32()
        self.secret = secret
        
        # Generate QR code URI
        totp = pyotp.TOTP(secret)
        provisioning_uri = totp.provisioning_uri(
            name=self.partner_id.email or self.partner_id.phone,
            issuer_name='Smart Distribution'
        )
        
        return {
            'secret': secret,
            'qr_uri': provisioning_uri
        }
    
    def verify_totp(self, code):
        """Verify TOTP code"""
        import pyotp
        totp = pyotp.TOTP(self.secret)
        return totp.verify(code, valid_window=1)
    
    def send_sms_otp(self):
        """Send OTP via SMS"""
        import secrets
        otp = secrets.randbelow(900000) + 100000  # 6-digit
        
        # Store in Redis with 5-minute expiry
        redis_client.setex(
            f'mfa:otp:{self.partner_id.phone}',
            300,
            otp
        )
        
        # Send SMS via SSL Wireless
        self.env['sms.gateway'].send_sms(
            self.partner_id.phone,
            f'Your Smart Distribution verification code is: {otp}. Valid for 5 minutes.'
        )
        
        return True
```

### 5.2 MFA Enforcement Policy

| User Role | MFA Requirement | Methods Allowed |
|-----------|-----------------|-----------------|
| Super Admin | Mandatory | TOTP + Backup Codes |
| E-Commerce Admin | Mandatory | TOTP or SMS |
| E-Commerce Manager | Recommended | Any |
| Customer Service | Recommended | SMS or Email |
| Warehouse Staff | Optional | SMS |
| Customer | Optional | SMS or Email |

---

## 6. Session Management

### 6.1 Session Architecture

```python
class SessionManager:
    """Secure session management"""
    
    SESSION_CONFIG = {
        'access_token_ttl': 900,  # 15 minutes
        'refresh_token_ttl': 604800,  # 7 days
        'session_ttl': 3600,  # 1 hour idle timeout
        'max_concurrent_sessions': 3,
    }
    
    def __init__(self):
        self.redis = redis.Redis(host='localhost', port=6379, db=0)
    
    def create_session(self, user_id, device_info):
        """Create new session for user"""
        session_id = secrets.token_urlsafe(32)
        
        # Check concurrent session limit
        existing_sessions = self.get_user_sessions(user_id)
        if len(existing_sessions) >= self.SESSION_CONFIG['max_concurrent_sessions']:
            # Remove oldest session
            oldest = min(existing_sessions, key=lambda s: s['created_at'])
            self.destroy_session(oldest['session_id'])
        
        session_data = {
            'user_id': user_id,
            'device_info': device_info,
            'created_at': datetime.utcnow().isoformat(),
            'last_activity': datetime.utcnow().isoformat(),
            'ip_address': device_info.get('ip'),
        }
        
        # Store in Redis
        self.redis.setex(
            f'session:{session_id}',
            self.SESSION_CONFIG['session_ttl'],
            json.dumps(session_data)
        )
        
        return session_id
    
    def validate_session(self, session_id):
        """Validate and refresh session"""
        session_data = self.redis.get(f'session:{session_id}')
        
        if not session_data:
            return None
        
        session = json.loads(session_data)
        
        # Update last activity
        session['last_activity'] = datetime.utcnow().isoformat()
        self.redis.setex(
            f'session:{session_id}',
            self.SESSION_CONFIG['session_ttl'],
            json.dumps(session)
        )
        
        return session
    
    def destroy_session(self, session_id):
        """Destroy session (logout)"""
        self.redis.delete(f'session:{session_id}')
        
        # Log security event
        self.env['sd.security.log'].log_event(
            event_type='session_destroyed',
            session_id=session_id
        )
```

---

## 7. API Authentication

### 7.1 JWT Token Implementation

```python
import jwt
from datetime import datetime, timedelta

class JWTManager:
    """JWT token management for API authentication"""
    
    def __init__(self):
        self.secret_key = os.environ.get('JWT_SECRET_KEY')
        self.algorithm = 'RS256'  # Asymmetric encryption
        self.access_token_expiry = timedelta(minutes=15)
        self.refresh_token_expiry = timedelta(days=7)
    
    def generate_access_token(self, user_id, role, permissions):
        """Generate JWT access token"""
        payload = {
            'iss': 'smart-distribution-ecommerce',
            'sub': str(user_id),
            'aud': 'ecommerce-api',
            'iat': datetime.utcnow(),
            'exp': datetime.utcnow() + self.access_token_expiry,
            'role': role,
            'permissions': permissions,
            'type': 'access'
        }
        
        return jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
    
    def generate_refresh_token(self, user_id):
        """Generate opaque refresh token"""
        refresh_token = secrets.token_urlsafe(64)
        
        # Store in Redis
        redis_client.setex(
            f'refresh_token:{refresh_token}',
            self.refresh_token_expiry,
            json.dumps({
                'user_id': user_id,
                'created_at': datetime.utcnow().isoformat()
            })
        )
        
        return refresh_token
    
    def verify_token(self, token):
        """Verify and decode JWT token"""
        try:
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[self.algorithm],
                audience='ecommerce-api',
                issuer='smart-distribution-ecommerce'
            )
            return payload
        except jwt.ExpiredSignatureError:
            raise AuthenticationError('Token has expired')
        except jwt.InvalidTokenError:
            raise AuthenticationError('Invalid token')
```

### 7.2 API Key Authentication

```python
class APIKeyAuth(models.Model):
    """API Key authentication for service integration"""
    
    _name = 'sd.api.key'
    _description = 'API Key Management'
    
    name = fields.Char(string='Key Name', required=True)
    partner_id = fields.Many2one('res.partner', string='Owner')
    key_hash = fields.Char(string='Key Hash', readonly=True)
    scopes = fields.Json(string='Scopes')
    is_active = fields.Boolean(default=True)
    last_used_at = fields.Datetime(string='Last Used')
    expires_at = fields.Datetime(string 'Expires At')
    rate_limit = fields.Integer(string='Rate Limit (req/min)', default=100)
    
    @api.model
    def generate_api_key(self, name, scopes):
        """Generate new API key"""
        # Generate key
        api_key = f'sd_live_{secrets.token_urlsafe(32)}'
        
        # Hash for storage
        key_hash = hashlib.sha256(api_key.encode()).hexdigest()
        
        # Create record
        record = self.create({
            'name': name,
            'key_hash': key_hash,
            'scopes': scopes,
            'expires_at': datetime.now() + timedelta(days=365)
        })
        
        return {
            'id': record.id,
            'api_key': api_key,  # Show only once
            'scopes': scopes
        }
    
    def verify_api_key(self, api_key):
        """Verify API key"""
        key_hash = hashlib.sha256(api_key.encode()).hexdigest()
        
        record = self.search([
            ('key_hash', '=', key_hash),
            ('is_active', '=', True)
        ], limit=1)
        
        if not record:
            return None
        
        if record.expires_at and record.expires_at < datetime.now():
            return None
        
        # Update last used
        record.last_used_at = datetime.now()
        
        return record
```

---

## 8. Social Authentication

### 8.1 OAuth 2.0 Integration

```python
class SocialAuthProvider(models.Model):
    """Social authentication providers"""
    
    _name = 'sd.social.auth.provider'
    _description = 'Social Authentication Provider'
    
    PROVIDERS = [
        ('google', 'Google'),
        ('facebook', 'Facebook'),
        ('bkash', 'bKash'),
    ]
    
    name = fields.Selection(PROVIDERS, required=True)
    client_id = fields.Encrypted(string='Client ID')
    client_secret = fields.Encrypted(string='Client Secret')
    redirect_uri = fields.Char(string='Redirect URI')
    authorization_url = fields.Char(string='Authorization URL')
    token_url = fields.Char(string='Token URL')
    user_info_url = fields.Char(string='User Info URL')
    scopes = fields.Char(string='Scopes')
    is_active = fields.Boolean(default=True)


class SocialAuthHandler:
    """Handle OAuth 2.0 authentication flow"""
    
    def initiate_auth(self, provider_name, redirect_uri):
        """Initiate OAuth 2.0 flow"""
        provider = self.env['sd.social.auth.provider'].search([
            ('name', '=', provider_name),
            ('is_active', '=', True)
        ], limit=1)
        
        if not provider:
            raise ValueError('Provider not found')
        
        state = secrets.token_urlsafe(32)
        
        # Store state in session
        self.env['sd.oauth.state'].create({
            'state': state,
            'provider': provider_name,
            'redirect_uri': redirect_uri,
            'expires_at': datetime.now() + timedelta(minutes=10)
        })
        
        # Build authorization URL
        auth_url = f"{provider.authorization_url}?" + urlencode({
            'client_id': provider.client_id,
            'redirect_uri': provider.redirect_uri,
            'response_type': 'code',
            'scope': provider.scopes,
            'state': state
        })
        
        return {'auth_url': auth_url, 'state': state}
    
    def handle_callback(self, code, state):
        """Handle OAuth callback"""
        # Verify state
        state_record = self.env['sd.oauth.state'].search([
            ('state', '=', state),
            ('expires_at', '>', datetime.now())
        ], limit=1)
        
        if not state_record:
            raise AuthenticationError('Invalid or expired state')
        
        provider = self.env['sd.social.auth.provider'].search([
            ('name', '=', state_record.provider)
        ], limit=1)
        
        # Exchange code for token
        token_response = requests.post(provider.token_url, data={
            'grant_type': 'authorization_code',
            'client_id': provider.client_id,
            'client_secret': provider.client_secret,
            'code': code,
            'redirect_uri': provider.redirect_uri
        })
        
        tokens = token_response.json()
        
        # Get user info
        user_response = requests.get(
            provider.user_info_url,
            headers={'Authorization': f'Bearer {tokens["access_token"]}'}
        )
        
        user_info = user_response.json()
        
        # Find or create user
        return self._find_or_create_user(provider.name, user_info)
```

---

## 9. Password Management

### 9.1 Password Policy

```python
class PasswordPolicy(models.Model):
    """Password policy enforcement"""
    
    _name = 'sd.password.policy'
    _description = 'Password Policy'
    
    min_length = fields.Integer(default=12)
    require_uppercase = fields.Boolean(default=True)
    require_lowercase = fields.Boolean(default=True)
    require_digits = fields.Boolean(default=True)
    require_special = fields.Boolean(default=True)
    prevent_common_passwords = fields.Boolean(default=True)
    password_history_count = fields.Integer(default=5)
    max_age_days = fields.Integer(default=90)
    
    def validate_password(self, password, user=None):
        """Validate password against policy"""
        errors = []
        
        if len(password) < self.min_length:
            errors.append(f'Password must be at least {self.min_length} characters')
        
        if self.require_uppercase and not re.search(r'[A-Z]', password):
            errors.append('Password must contain at least one uppercase letter')
        
        if self.require_lowercase and not re.search(r'[a-z]', password):
            errors.append('Password must contain at least one lowercase letter')
        
        if self.require_digits and not re.search(r'\d', password):
            errors.append('Password must contain at least one digit')
        
        if self.require_special and not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            errors.append('Password must contain at least one special character')
        
        if self.prevent_common_passwords:
            common_passwords = self._load_common_passwords()
            if password.lower() in common_passwords:
                errors.append('Password is too common')
        
        if user and self.password_history_count > 0:
            if self._is_password_in_history(user, password):
                errors.append('Cannot reuse recent passwords')
        
        return errors
    
    def hash_password(self, password):
        """Hash password using Argon2"""
        import argon2
        ph = argon2.PasswordHasher(
            time_cost=3,
            memory_cost=65536,
            parallelism=4,
            hash_len=32,
            salt_len=16
        )
        return ph.hash(password)
```

---

## 10. Implementation Guide

### 10.1 Odoo Controller Implementation

```python
# controllers/auth_controller.py
from odoo import http
from odoo.http import request

class AuthController(http.Controller):
    
    @http.route('/api/v1/auth/login', type='json', auth='none', methods=['POST'])
    def login(self, **kwargs):
        """Handle user login"""
        data = request.jsonrequest
        login = data.get('login')
        password = data.get('password')
        
        # Find user by phone or email
        user = request.env['res.partner'].sudo().search([
            '|',
            ('phone', '=', login),
            ('email', '=', login),
            ('account_status', '=', 'active')
        ], limit=1)
        
        if not user:
            return {'success': False, 'error': 'Invalid credentials'}
        
        # Authenticate
        try:
            user.authenticate(password)
        except AccessDenied as e:
            return {'success': False, 'error': str(e)}
        
        # Check MFA
        if user.mfa_enabled:
            return {
                'success': True,
                'mfa_required': True,
                'mfa_methods': ['totp', 'sms'],
                'temp_token': self._generate_temp_token(user.id)
            }
        
        # Generate tokens
        tokens = self._generate_tokens(user)
        
        return {
            'success': True,
            'access_token': tokens['access_token'],
            'refresh_token': tokens['refresh_token'],
            'expires_in': 900,
            'user': self._serialize_user(user)
        }
    
    @http.route('/api/v1/auth/refresh', type='json', auth='none', methods=['POST'])
    def refresh_token(self, **kwargs):
        """Refresh access token"""
        data = request.jsonrequest
        refresh_token = data.get('refresh_token')
        
        jwt_manager = JWTManager()
        token_data = jwt_manager.verify_refresh_token(refresh_token)
        
        if not token_data:
            return {'success': False, 'error': 'Invalid refresh token'}
        
        user = request.env['res.partner'].sudo().browse(token_data['user_id'])
        
        # Generate new tokens
        tokens = self._generate_tokens(user)
        
        # Revoke old refresh token
        jwt_manager.revoke_refresh_token(refresh_token)
        
        return {
            'success': True,
            'access_token': tokens['access_token'],
            'refresh_token': tokens['refresh_token'],
            'expires_in': 900
        }
```

---

## 11. Security Considerations

### 11.1 Security Checklist

| Category | Requirement | Status |
|----------|-------------|--------|
| Authentication | Strong password policy enforced | ✓ |
| Authentication | MFA for admin accounts | ✓ |
| Authentication | Account lockout after 5 failed attempts | ✓ |
| Authentication | Secure password hashing (Argon2) | ✓ |
| Session | Secure, httpOnly cookies | ✓ |
| Session | Session timeout after 1 hour idle | ✓ |
| Session | Concurrent session limit | ✓ |
| Authorization | RBAC implemented | ✓ |
| Authorization | Principle of least privilege | ✓ |
| API | Rate limiting per user/IP | ✓ |
| API | JWT with short expiry | ✓ |
| Audit | All auth events logged | ✓ |

### 11.2 Threat Mitigation

| Threat | Mitigation |
|--------|------------|
| Brute Force | Rate limiting + Account lockout |
| Credential Stuffing | Breached password detection |
| Session Hijacking | Secure cookies + IP binding |
| Token Theft | Short-lived tokens + Refresh rotation |
| Privilege Escalation | RBAC + Input validation |
| OAuth CSRF | State parameter validation |

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
