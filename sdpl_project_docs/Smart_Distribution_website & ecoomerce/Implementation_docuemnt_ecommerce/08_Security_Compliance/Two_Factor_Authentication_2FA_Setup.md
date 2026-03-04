# Two-Factor Authentication (2FA) Setup Guide

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-2FA-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [2FA Architecture](#2fa-architecture)
3. [TOTP Implementation](#totp-implementation)
4. [SMS OTP Implementation](#sms-otp-implementation)
5. [Backup Codes](#backup-codes)
6. [User Enrollment](#user-enrollment)
7. [API Integration](#api-integration)
8. [Security Considerations](#security-considerations)

---

## 1. Executive Summary

### 1.1 Purpose

This document provides comprehensive implementation guidelines for Two-Factor Authentication (2FA) across the Smart Distribution E-Commerce Platform.

### 1.2 2FA Methods Supported

| Method | Priority | Use Case |
|--------|----------|----------|
| TOTP (Authenticator Apps) | High | Primary method for all users |
| SMS OTP | High | Fallback method for Bangladesh |
| Email OTP | Medium | Secondary fallback |
| Backup Codes | Critical | Account recovery |

### 1.3 Enforcement Policy

| User Role | 2FA Status |
|-----------|------------|
| Super Admin | Mandatory |
| E-Commerce Admin | Mandatory |
| E-Commerce Manager | Mandatory |
| Customer Service | Recommended |
| Warehouse Staff | Optional |
| Customers | Optional |

---

## 2. 2FA Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      2FA ARCHITECTURE                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                        AUTHENTICATION FLOW                           │   │
│  │                                                                      │   │
│  │  Step 1: Primary Authentication                                      │   │
│  │  ┌─────────┐    ┌─────────────┐    ┌─────────────┐                 │   │
│  │  │  User   │───▶│  Username   │───▶│  Password   │                 │   │
│  │  │         │    │  + Password │    │  Validation │                 │   │
│  │  └─────────┘    └─────────────┘    └──────┬──────┘                 │   │
│  │                                           │                        │   │
│  │                                           ▼                        │   │
│  │                              ┌─────────────────────┐              │   │
│  │                              │  Check 2FA Enabled  │              │   │
│  │                              └──────────┬──────────┘              │   │
│  │                                         │                          │   │
│  │                    No 2FA │            │ 2FA Required              │   │
│  │                              ┌──────────┴──────────┐              │   │
│  │                              ▼                     ▼              │   │
│  │                    ┌──────────────┐    ┌─────────────────────┐   │   │
│  │                    │  Grant       │    │  Step 2: 2FA        │   │   │
│  │                    │  Access      │    │  Verification       │   │   │
│  │                    └──────────────┘    └─────────────────────┘   │   │
│  │                                                        │          │   │
│  │                              ┌─────────────────────────┼─────┐   │   │
│  │                              ▼                         ▼     ▼   │   │
│  │                    ┌──────────────┐  ┌────────────┐  ┌──────────┐│   │
│  │                    │  TOTP        │  │  SMS OTP   │  │  Backup  ││   │
│  │                    │  (App)       │  │  (Phone)   │  │  Code    ││   │
│  │                    └──────────────┘  └────────────┘  └──────────┘│   │
│  │                              │             │              │       │   │
│  │                              └─────────────┴──────────────┘       │   │
│  │                                            │                       │   │
│  │                                            ▼                       │   │
│  │                              ┌─────────────────────┐              │   │
│  │                              │  Validate Code      │              │   │
│  │                              └──────────┬──────────┘              │   │
│  │                                         │                          │   │
│  │                    Invalid │           │ Valid                     │   │
│  │                              ┌──────────┴──────────┐              │   │
│  │                              ▼                     ▼              │   │
│  │                    ┌──────────────┐    ┌─────────────────────┐   │   │
│  │                    │  Reject      │    │  Grant Access +     │   │   │
│  │                    │  (Retry)     │    │  Issue JWT Token    │   │   │
│  │                    └──────────────┘    └─────────────────────┘   │   │
│  │                                                                      │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. TOTP Implementation

### 3.1 TOTP Service

```python
import pyotp
import qrcode
import qrcode.image.svg
from io import BytesIO
import base64
from cryptography.fernet import Fernet

class TOTPService:
    """Time-based One-Time Password service"""
    
    TOTP_ISSUER = "Smart Distribution"
    TOTP_ALGORITHM = "SHA1"  # Standard for compatibility
    TOTP_DIGITS = 6
    TOTP_INTERVAL = 30  # 30-second window
    
    def __init__(self):
        self.fernet = Fernet(settings.TOTP_ENCRYPTION_KEY)
    
    def generate_secret(self) -> str:
        """Generate new TOTP secret"""
        return pyotp.random_base32()
    
    def encrypt_secret(self, secret: str) -> str:
        """Encrypt TOTP secret for storage"""
        return self.fernet.encrypt(secret.encode()).decode()
    
    def decrypt_secret(self, encrypted_secret: str) -> str:
        """Decrypt TOTP secret"""
        return self.fernet.decrypt(encrypted_secret.encode()).decode()
    
    def generate_provisioning_uri(self, user_email: str, secret: str) -> str:
        """Generate QR code provisioning URI"""
        totp = pyotp.TOTP(
            secret,
            digits=self.TOTP_DIGITS,
            interval=self.TOTP_INTERVAL
        )
        
        return totp.provisioning_uri(
            name=user_email,
            issuer_name=self.TOTP_ISSUER
        )
    
    def generate_qr_code(self, provisioning_uri: str) -> str:
        """Generate QR code as base64 SVG"""
        factory = qrcode.image.svg.SvgImage
        qr = qrcode.make(provisioning_uri, image_factory=factory)
        
        buffer = BytesIO()
        qr.save(buffer)
        
        return base64.b64encode(buffer.getvalue()).decode()
    
    def verify_code(self, secret: str, code: str, window: int = 1) -> bool:
        """
        Verify TOTP code.
        Window allows for time drift (±window intervals).
        """
        totp = pyotp.TOTP(
            secret,
            digits=self.TOTP_DIGITS,
            interval=self.TOTP_INTERVAL
        )
        
        return totp.verify(code, valid_window=window)
    
    def get_current_code(self, secret: str) -> str:
        """Get current TOTP code (for testing)"""
        totp = pyotp.TOTP(
            secret,
            digits=self.TOTP_DIGITS,
            interval=self.TOTP_INTERVAL
        )
        return totp.now()


# Odoo Model for TOTP
class UserTOTP(models.Model):
    """User TOTP 2FA configuration"""
    
    _name = 'sd.user.totp'
    _description = 'User TOTP Configuration'
    
    user_id = fields.Many2one('res.users', required=True, ondelete='cascade')
    secret_encrypted = fields.Char(string='Encrypted Secret')
    is_enabled = fields.Boolean(default=False)
    confirmed_at = fields.Datetime(string 'Confirmed At')
    last_used_at = fields.Datetime(string='Last Used At')
    
    def get_secret(self):
        """Decrypt and return secret"""
        service = TOTPService()
        return service.decrypt_secret(self.secret_encrypted)
    
    def verify(self, code: str) -> bool:
        """Verify TOTP code"""
        service = TOTPService()
        secret = self.get_secret()
        
        if service.verify_code(secret, code):
            self.last_used_at = fields.Datetime.now()
            return True
        
        return False
```

### 3.2 TOTP Enrollment Flow

```python
class TOTPEnrollmentController(http.Controller):
    """Handle TOTP enrollment"""
    
    @http.route('/api/v1/2fa/totp/setup', type='json', auth='user', methods=['POST'])
    def setup_totp(self, **kwargs):
        """Initiate TOTP setup for user"""
        user = request.env.user
        
        # Check if TOTP already enabled
        existing = request.env['sd.user.totp'].search([
            ('user_id', '=', user.id),
            ('is_enabled', '=', True)
        ], limit=1)
        
        if existing:
            return {'error': 'TOTP already enabled. Disable first to reconfigure.'}
        
        # Generate new secret
        service = TOTPService()
        secret = service.generate_secret()
        
        # Create temporary record (not confirmed yet)
        totp_record = request.env['sd.user.totp'].create({
            'user_id': user.id,
            'secret_encrypted': service.encrypt_secret(secret),
            'is_enabled': False
        })
        
        # Generate QR code
        provisioning_uri = service.generate_provisioning_uri(user.login, secret)
        qr_code = service.generate_qr_code(provisioning_uri)
        
        # Show backup codes (one-time only)
        backup_codes = self._generate_backup_codes(user.id)
        
        return {
            'totp_id': totp_record.id,
            'qr_code': qr_code,  # Base64 SVG
            'secret': secret,  # For manual entry
            'backup_codes': backup_codes,  # Show once
            'provisioning_uri': provisioning_uri
        }
    
    @http.route('/api/v1/2fa/totp/confirm', type='json', auth='user', methods=['POST'])
    def confirm_totp(self, **kwargs):
        """Confirm TOTP setup with verification code"""
        data = request.jsonrequest
        totp_id = data.get('totp_id')
        code = data.get('code')
        
        totp_record = request.env['sd.user.totp'].browse(totp_id)
        
        if not totp_record or totp_record.user_id != request.env.user:
            return {'error': 'Invalid TOTP configuration'}
        
        # Verify code
        if totp_record.verify(code):
            totp_record.is_enabled = True
            totp_record.confirmed_at = fields.Datetime.now()
            
            return {
                'success': True,
                'message': 'Two-factor authentication enabled successfully'
            }
        
        return {'error': 'Invalid verification code. Please try again.'}
```

---

## 4. SMS OTP Implementation

### 4.1 SMS OTP Service

```python
import secrets
import redis
from datetime import datetime, timedelta

class SMSOTPService:
    """SMS-based One-Time Password service"""
    
    CODE_LENGTH = 6
    CODE_TTL_SECONDS = 300  # 5 minutes
    MAX_ATTEMPTS = 3
    RATE_LIMIT_PER_HOUR = 5
    
    def __init__(self):
        self.redis = redis.Redis(host='localhost', port=6379, db=1)
    
    def generate_code(self) -> str:
        """Generate random 6-digit code"""
        return str(secrets.randbelow(900000) + 100000)
    
    def send_otp(self, phone_number: str, purpose: str = 'login') -> Dict:
        """
        Generate and send OTP via SMS.
        Uses SSL Wireless SMS gateway for Bangladesh.
        """
        # Rate limiting check
        rate_key = f'sms_otp:rate:{phone_number}'
        current_count = self.redis.incr(rate_key)
        
        if current_count == 1:
            self.redis.expire(rate_key, 3600)  # 1 hour window
        
        if current_count > self.RATE_LIMIT_PER_HOUR:
            return {
                'success': False,
                'error': 'Rate limit exceeded. Please try again later.',
                'retry_after': self.redis.ttl(rate_key)
            }
        
        # Generate code
        code = self.generate_code()
        
        # Store in Redis
        otp_key = f'sms_otp:{purpose}:{phone_number}'
        self.redis.setex(
            otp_key,
            self.CODE_TTL_SECONDS,
            json.dumps({
                'code': code,
                'attempts': 0,
                'created_at': datetime.now().isoformat()
            })
        )
        
        # Send SMS via SSL Wireless
        message = f'Your Smart Distribution verification code is: {code}. Valid for 5 minutes. Do not share this code with anyone.'
        
        sms_result = self._send_sms_sslwireless(phone_number, message)
        
        if sms_result['success']:
            return {
                'success': True,
                'message': 'OTP sent successfully',
                'expires_in': self.CODE_TTL_SECONDS,
                'masked_phone': self._mask_phone(phone_number)
            }
        else:
            return {
                'success': False,
                'error': 'Failed to send SMS. Please try again.'
            }
    
    def verify_otp(self, phone_number: str, code: str, purpose: str = 'login') -> Dict:
        """Verify SMS OTP"""
        otp_key = f'sms_otp:{purpose}:{phone_number}'
        otp_data = self.redis.get(otp_key)
        
        if not otp_data:
            return {
                'valid': False,
                'error': 'OTP expired or not found. Please request a new code.'
            }
        
        otp_info = json.loads(otp_data)
        
        # Check max attempts
        if otp_info['attempts'] >= self.MAX_ATTEMPTS:
            self.redis.delete(otp_key)
            return {
                'valid': False,
                'error': 'Too many failed attempts. Please request a new code.'
            }
        
        # Verify code
        if otp_info['code'] == code:
            self.redis.delete(otp_key)  # One-time use
            return {'valid': True}
        
        # Increment attempts
        otp_info['attempts'] += 1
        self.redis.setex(otp_key, self.CODE_TTL_SECONDS, json.dumps(otp_info))
        
        remaining_attempts = self.MAX_ATTEMPTS - otp_info['attempts']
        
        return {
            'valid': False,
            'error': f'Invalid code. {remaining_attempts} attempts remaining.',
            'remaining_attempts': remaining_attempts
        }
    
    def _send_sms_sslwireless(self, phone: str, message: str) -> Dict:
        """Send SMS via SSL Wireless API"""
        import requests
        
        api_url = 'https://sms.sslwireless.com/pushapi/dynamic/server.php'
        
        params = {
            'user': config['SSLWIRELESS_USER'],
            'pass': config['SSLWIRELESS_PASS'],
            'sid': config['SSLWIRELESS_SID'],
            'sms': message,
            'msisdn': phone,
            'csms_id': secrets.token_hex(8)
        }
        
        try:
            response = requests.get(api_url, params=params, timeout=10)
            result = response.json()
            
            return {'success': result.get('status') == 'SUCCESS'}
        except Exception as e:
            logger.error(f'SMS sending failed: {str(e)}')
            return {'success': False, 'error': str(e)}
    
    def _mask_phone(self, phone: str) -> str:
        """Mask phone number for display"""
        return phone[:4] + '****' + phone[-3:]
```

---

## 5. Backup Codes

### 5.1 Backup Code Generation

```python
class BackupCodeService:
    """Generate and manage backup codes for 2FA recovery"""
    
    CODE_COUNT = 10
    CODE_LENGTH = 8
    
    def generate_codes(self, user_id: int) -> List[str]:
        """Generate new set of backup codes"""
        codes = []
        hashed_codes = []
        
        for _ in range(self.CODE_COUNT):
            # Generate random code
            code = ''.join(
                secrets.choice('ABCDEFGHJKLMNPQRSTUVWXYZ23456789')
                for _ in range(self.CODE_LENGTH)
            )
            
            codes.append(code)
            # Store hash only
            hashed_codes.append(self._hash_code(code))
        
        # Save to database
        self._save_codes(user_id, hashed_codes)
        
        return codes  # Return plain codes (show once)
    
    def verify_code(self, user_id: int, code: str) -> bool:
        """Verify backup code and mark as used"""
        code_hash = self._hash_code(code)
        
        backup_record = self.env['sd.2fa.backup'].search([
            ('user_id', '=', user_id),
            ('code_hash', '=', code_hash),
            ('used_at', '=', False)
        ], limit=1)
        
        if backup_record:
            backup_record.used_at = fields.Datetime.now()
            return True
        
        return False
    
    def _hash_code(self, code: str) -> str:
        """Hash backup code for storage"""
        return hashlib.sha256(code.encode()).hexdigest()
    
    def _save_codes(self, user_id: int, hashed_codes: List[str]):
        """Save hashed codes to database"""
        # Invalidate old codes
        self.env['sd.2fa.backup'].search([
            ('user_id', '=', user_id)
        ]).unlink()
        
        # Create new codes
        for code_hash in hashed_codes:
            self.env['sd.2fa.backup'].create({
                'user_id': user_id,
                'code_hash': code_hash,
                'created_at': fields.Datetime.now()
            })
```

---

## 6. User Enrollment

### 6.1 2FA Settings Model

```python
class User2FASettings(models.Model):
    """User 2FA settings"""
    
    _name = 'sd.user.2fa.settings'
    _description = 'User 2FA Settings'
    
    user_id = fields.Many2one('res.users', required=True, ondelete='cascade')
    
    # 2FA status
    is_2fa_enabled = fields.Boolean(compute='_compute_2fa_status', store=True)
    required_by_policy = fields.Boolean(compute='_compute_required_by_policy')
    
    # Methods
    totp_enabled = fields.Boolean(related='totp_id.is_enabled', readonly=True)
    totp_id = fields.Many2one('sd.user.totp', string='TOTP Configuration')
    
    sms_enabled = fields.Boolean(default=False)
    sms_phone = fields.Char(string='SMS Phone Number')
    sms_verified = fields.Boolean(default=False)
    
    # Settings
    preferred_method = fields.Selection([
        ('totp', 'Authenticator App'),
        ('sms', 'SMS'),
    ], default='totp')
    
    # Backup codes status
    backup_codes_generated = fields.Boolean(default=False)
    backup_codes_remaining = fields.Integer(compute='_compute_backup_codes')
    
    @api.depends('totp_id.is_enabled', 'sms_enabled')
    def _compute_2fa_status(self):
        for record in self:
            record.is_2fa_enabled = record.totp_enabled or record.sms_enabled
    
    @api.depends('user_id.role')
    def _compute_required_by_policy(self):
        mandatory_roles = ['super_admin', 'ecommerce_admin', 'ecommerce_manager']
        for record in self:
            record.required_by_policy = record.user_id.role in mandatory_roles
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
