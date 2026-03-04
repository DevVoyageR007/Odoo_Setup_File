# Password Policy Management

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-PASS-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Password Policy Requirements](#password-policy-requirements)
3. [Password Storage](#password-storage)
4. [Password Validation](#password-validation)
5. [Password Lifecycle](#password-lifecycle)
6. [Implementation](#implementation)
7. [Common Password List](#common-password-list)
8. [User Guidelines](#user-guidelines)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines comprehensive password policies and management procedures for the Smart Distribution E-Commerce Platform, ensuring strong authentication security aligned with industry best practices.

### 1.2 Policy Summary

| Policy | Requirement | Standard |
|--------|-------------|----------|
| Minimum Length | 12 characters | NIST 800-63B |
| Hash Algorithm | Argon2id | OWASP |
| Rotation | 90 days for admins | Internal Policy |
| History | Last 12 passwords | Internal Policy |
| MFA | Required for admins | Security Baseline |

---

## 2. Password Policy Requirements

### 2.1 Password Complexity

```python
# Password policy configuration
PASSWORD_POLICY = {
    'min_length': 12,
    'max_length': 128,
    'require_uppercase': True,
    'require_lowercase': True,
    'require_digits': True,
    'require_special': True,
    'special_characters': '!@#$%^&*()_+-=[]{}|;:,.<>?',
    'prevent_common': True,
    'prevent_username': True,
    'prevent_repeated_chars': True,
    'max_repeated_chars': 3,
}

# Role-based password policies
ROLE_POLICIES = {
    'super_admin': {
        'min_length': 16,
        'require_mfa': True,
        'max_age_days': 60,
        'history_count': 24,
    },
    'ecommerce_admin': {
        'min_length': 14,
        'require_mfa': True,
        'max_age_days': 90,
        'history_count': 12,
    },
    'ecommerce_manager': {
        'min_length': 12,
        'require_mfa': True,
        'max_age_days': 90,
        'history_count': 12,
    },
    'customer': {
        'min_length': 8,
        'require_mfa': False,
        'max_age_days': 365,
        'history_count': 5,
    }
}
```

### 2.2 Password Validation Rules

```python
import re
from typing import List, Dict

class PasswordValidator:
    """Comprehensive password validation"""
    
    # Common passwords list (top 10000)
    COMMON_PASSWORDS = set([
        'password', '123456', '12345678', 'qwerty', 'abc123',
        'password123', 'admin', 'welcome', 'letmein', 'monkey',
        # ... (full list in implementation)
    ])
    
    def __init__(self, policy: Dict = None):
        self.policy = policy or PASSWORD_POLICY
    
    def validate(self, password: str, username: str = None, 
                 user_info: Dict = None) -> List[str]:
        """
        Validate password against all policy rules.
        Returns list of validation errors (empty if valid).
        """
        errors = []
        
        # Length checks
        if len(password) < self.policy['min_length']:
            errors.append(
                f"Password must be at least {self.policy['min_length']} characters long"
            )
        
        if len(password) > self.policy['max_length']:
            errors.append(
                f"Password must not exceed {self.policy['max_length']} characters"
            )
        
        # Character type checks
        if self.policy['require_uppercase'] and not re.search(r'[A-Z]', password):
            errors.append("Password must contain at least one uppercase letter (A-Z)")
        
        if self.policy['require_lowercase'] and not re.search(r'[a-z]', password):
            errors.append("Password must contain at least one lowercase letter (a-z)")
        
        if self.policy['require_digits'] and not re.search(r'\d', password):
            errors.append("Password must contain at least one digit (0-9)")
        
        if self.policy['require_special']:
            special_pattern = f'[{re.escape(self.policy["special_characters"])}]'
            if not re.search(special_pattern, password):
                errors.append(
                    f"Password must contain at least one special character ({self.policy['special_characters']})"
                )
        
        # Check for repeated characters
        if self.policy.get('prevent_repeated_chars'):
            max_repeated = self.policy.get('max_repeated_chars', 3)
            for char in set(password):
                if password.count(char) > max_repeated:
                    errors.append(
                        f"Password must not contain any character repeated more than {max_repeated} times"
                    )
                    break
        
        # Check for common passwords
        if self.policy.get('prevent_common'):
            if password.lower() in self.COMMON_PASSWORDS:
                errors.append("Password is too common. Please choose a more unique password.")
        
        # Check for username in password
        if self.policy.get('prevent_username') and username:
            if username.lower() in password.lower():
                errors.append("Password must not contain your username")
        
        # Check for personal information
        if user_info:
            if self._contains_personal_info(password, user_info):
                errors.append("Password must not contain personal information (name, birthdate, etc.)")
        
        # Check for sequential characters
        if self._has_sequential_chars(password):
            errors.append("Password must not contain sequential characters (abc, 123, etc.)")
        
        # Check for keyboard patterns
        if self._has_keyboard_pattern(password):
            errors.append("Password must not contain keyboard patterns (qwerty, asdf, etc.)")
        
        return errors
    
    def _contains_personal_info(self, password: str, user_info: Dict) -> bool:
        """Check if password contains user's personal information"""
        password_lower = password.lower()
        
        sensitive_fields = [
            user_info.get('name', ''),
            user_info.get('first_name', ''),
            user_info.get('last_name', ''),
            user_info.get('email', '').split('@')[0],
            user_info.get('phone', '')[-4:],  # Last 4 digits
            user_info.get('birthdate', '').replace('-', ''),
            user_info.get('company', ''),
        ]
        
        for field in sensitive_fields:
            if field and len(field) >= 3 and field.lower() in password_lower:
                return True
        
        return False
    
    def _has_sequential_chars(self, password: str) -> bool:
        """Check for sequential characters (abc, 123, etc.)"""
        sequences = [
            'abcdefghijklmnopqrstuvwxyz',
            'zyxwvutsrqponmlkjihgfedcba',
            '0123456789',
            '9876543210',
        ]
        
        password_lower = password.lower()
        for seq in sequences:
            for i in range(len(seq) - 2):
                if seq[i:i+3] in password_lower:
                    return True
        
        return False
    
    def _has_keyboard_pattern(self, password: str) -> bool:
        """Check for common keyboard patterns"""
        patterns = [
            'qwerty', 'asdfgh', 'zxcvbn',
            'qazwsx', 'wsxedc', 'edcrfv',
            '123qwe', 'qwe123', '1qaz2wsx',
        ]
        
        password_lower = password.lower()
        return any(pattern in password_lower for pattern in patterns)
    
    def calculate_strength(self, password: str) -> Dict:
        """Calculate password strength score"""
        score = 0
        feedback = []
        
        # Length scoring
        length = len(password)
        if length >= 16:
            score += 3
        elif length >= 12:
            score += 2
        elif length >= 8:
            score += 1
        else:
            feedback.append("Use at least 12 characters")
        
        # Character variety scoring
        if re.search(r'[A-Z]', password):
            score += 1
        else:
            feedback.append("Add uppercase letters")
        
        if re.search(r'[a-z]', password):
            score += 1
        else:
            feedback.append("Add lowercase letters")
        
        if re.search(r'\d', password):
            score += 1
        else:
            feedback.append("Add numbers")
        
        if re.search(r'[^A-Za-z0-9]', password):
            score += 2
        else:
            feedback.append("Add special characters")
        
        # Entropy estimation
        charset_size = 0
        if re.search(r'[a-z]', password): charset_size += 26
        if re.search(r'[A-Z]', password): charset_size += 26
        if re.search(r'\d', password): charset_size += 10
        if re.search(r'[^A-Za-z0-9]', password): charset_size += 32
        
        entropy = length * (charset_size.bit_length())
        
        # Determine strength level
        if score >= 8 and entropy >= 80:
            strength = 'very_strong'
            label = 'Very Strong'
        elif score >= 6 and entropy >= 60:
            strength = 'strong'
            label = 'Strong'
        elif score >= 4:
            strength = 'medium'
            label = 'Medium'
        elif score >= 2:
            strength = 'weak'
            label = 'Weak'
        else:
            strength = 'very_weak'
            label = 'Very Weak'
        
        return {
            'score': min(score, 10),
            'max_score': 10,
            'strength': strength,
            'label': label,
            'entropy': entropy,
            'feedback': feedback if feedback else ['Good password!'],
            'crack_time_estimate': self._estimate_crack_time(entropy)
        }
    
    def _estimate_crack_time(self, entropy: int) -> str:
        """Estimate time to crack password"""
        # Assume 100 billion guesses per second (distributed attack)
        guesses_per_second = 100_000_000_000
        combinations = 2 ** entropy
        seconds = combinations / guesses_per_second
        
        if seconds < 1:
            return "Instant"
        elif seconds < 60:
            return f"{int(seconds)} seconds"
        elif seconds < 3600:
            return f"{int(seconds / 60)} minutes"
        elif seconds < 86400:
            return f"{int(seconds / 3600)} hours"
        elif seconds < 31536000:
            return f"{int(seconds / 86400)} days"
        elif seconds < 3153600000:
            return f"{int(seconds / 31536000)} years"
        else:
            return "Centuries"
```

---

## 3. Password Storage

### 3.1 Argon2 Hashing

```python
import argon2
from argon2 import PasswordHasher
import secrets
import hashlib

class PasswordHasher:
    """Secure password hashing using Argon2id"""
    
    def __init__(self):
        # Argon2id configuration (OWASP recommended)
        self.ph = PasswordHasher(
            time_cost=3,        # 3 iterations
            memory_cost=65536,  # 64 MB
            parallelism=4,      # 4 parallel threads
            hash_len=32,        # 256-bit hash
            salt_len=16,        # 128-bit salt
            type=argon2.Type.ID  # Argon2id (resistant to side-channel and GPU attacks)
        )
    
    def hash_password(self, password: str) -> str:
        """
        Hash a password using Argon2id.
        Returns the encoded hash string.
        """
        # Pre-hash long passwords to prevent DoS
        if len(password) > 72:
            password = hashlib.sha256(password.encode()).hexdigest()
        
        return self.ph.hash(password)
    
    def verify_password(self, password: str, hash_string: str) -> bool:
        """
        Verify a password against its hash.
        Returns True if valid, raises exception if not.
        """
        try:
            # Pre-hash if necessary (must match hash_password)
            if len(password) > 72:
                password = hashlib.sha256(password.encode()).hexdigest()
            
            self.ph.verify(hash_string, password)
            return True
        except argon2.exceptions.VerifyMismatchError:
            return False
    
    def check_needs_rehash(self, hash_string: str) -> bool:
        """
        Check if password needs to be rehashed with new parameters.
        Call this after successful verification and rehash if needed.
        """
        return self.ph.check_needs_rehash(hash_string)


# Usage example
def change_password(user, new_password: str):
    """Secure password change process"""
    hasher = PasswordHasher()
    
    # 1. Validate new password
    validator = PasswordValidator(ROLE_POLICIES.get(user.role, ROLE_POLICIES['customer']))
    errors = validator.validate(
        new_password,
        username=user.login,
        user_info={'name': user.name, 'email': user.email}
    )
    
    if errors:
        raise ValueError(f"Password validation failed: {'; '.join(errors)}")
    
    # 2. Check password history
    if user.password_history:
        for old_hash in user.password_history[-12:]:  # Check last 12
            if hasher.verify_password(new_password, old_hash):
                raise ValueError("Cannot reuse recent passwords")
    
    # 3. Hash and store
    password_hash = hasher.hash_password(new_password)
    
    # 4. Update history
    user.password_history = (user.password_history or []) + [password_hash]
    if len(user.password_history) > 24:
        user.password_history = user.password_history[-24:]
    
    # 5. Update user
    user.password = password_hash
    user.password_changed_at = datetime.now()
    user.failed_login_attempts = 0
    user.save()
```

---

## 4. Password Lifecycle

### 4.1 Password Expiration

```python
from datetime import datetime, timedelta

class PasswordLifecycleManager:
    """Manage password lifecycle including expiration"""
    
    def check_password_expiry(self, user) -> Dict:
        """Check password expiration status"""
        policy = ROLE_POLICIES.get(user.role, ROLE_POLICIES['customer'])
        max_age = timedelta(days=policy['max_age_days'])
        
        if not user.password_changed_at:
            return {
                'expired': True,
                'days_until_expiry': 0,
                'message': 'Password change required'
            }
        
        expiry_date = user.password_changed_at + max_age
        days_until_expiry = (expiry_date - datetime.now()).days
        
        if days_until_expiry < 0:
            return {
                'expired': True,
                'days_until_expiry': days_until_expiry,
                'message': f'Password expired {abs(days_until_expiry)} days ago'
            }
        elif days_until_expiry <= 7:
            return {
                'expired': False,
                'days_until_expiry': days_until_expiry,
                'message': f'Password expires in {days_until_expiry} days',
                'warning': True
            }
        else:
            return {
                'expired': False,
                'days_until_expiry': days_until_expiry,
                'message': f'Password valid for {days_until_expiry} more days'
            }
    
    def enforce_password_expiry(self, user) -> bool:
        """Check if user must change password before proceeding"""
        status = self.check_password_expiry(user)
        
        if status['expired']:
            # Force password change
            user.require_password_change = True
            user.save()
            return False
        
        return True
```

### 4.2 Account Lockout

```python
class AccountLockoutManager:
    """Manage account lockout after failed login attempts"""
    
    MAX_FAILED_ATTEMPTS = 5
    LOCKOUT_DURATION_MINUTES = 30
    
    def record_failed_attempt(self, user):
        """Record a failed login attempt"""
        user.failed_login_attempts = (user.failed_login_attempts or 0) + 1
        user.last_failed_login = datetime.now()
        
        if user.failed_login_attempts >= self.MAX_FAILED_ATTEMPTS:
            user.locked_until = datetime.now() + timedelta(
                minutes=self.LOCKOUT_DURATION_MINUTES
            )
            # Send notification
            self._send_lockout_notification(user)
        
        user.save()
    
    def is_account_locked(self, user) -> tuple:
        """Check if account is locked"""
        if user.locked_until and user.locked_until > datetime.now():
            remaining = (user.locked_until - datetime.now()).seconds // 60
            return True, f"Account locked. Try again in {remaining} minutes."
        
        # Clear expired lockout
        if user.locked_until and user.locked_until <= datetime.now():
            user.locked_until = None
            user.failed_login_attempts = 0
            user.save()
        
        return False, None
    
    def reset_lockout(self, user):
        """Reset lockout counter on successful login"""
        user.failed_login_attempts = 0
        user.last_failed_login = None
        user.locked_until = None
        user.save()
```

---

## 5. Implementation

### 5.1 Odoo Model Extension

```python
# models/res_users.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class ResUsers(models.Model):
    _inherit = 'res.users'
    
    # Additional security fields
    password_changed_at = fields.Datetime(string='Password Changed At')
    password_history = fields.Json(string='Password History')
    failed_login_attempts = fields.Integer(string='Failed Login Attempts', default=0)
    last_failed_login = fields.Datetime(string='Last Failed Login')
    locked_until = fields.Datetime(string='Locked Until')
    require_password_change = fields.Boolean(string='Require Password Change', default=False)
    
    @api.model_create_multi
    def create(self, vals_list):
        """Override create to hash passwords properly"""
        for vals in vals_list:
            if 'password' in vals:
                hasher = PasswordHasher()
                vals['password'] = hasher.hash_password(vals['password'])
                vals['password_changed_at'] = fields.Datetime.now()
                vals['password_history'] = [vals['password']]
        return super().create(vals_list)
    
    def write(self, vals):
        """Override write to handle password changes"""
        if 'password' in vals:
            # Validate new password
            validator = PasswordValidator()
            errors = validator.validate(
                vals['password'],
                username=self.login
            )
            if errors:
                raise ValidationError('\n'.join(errors))
            
            # Hash password
            hasher = PasswordHasher()
            vals['password'] = hasher.hash_password(vals['password'])
            vals['password_changed_at'] = fields.Datetime.now()
            vals['failed_login_attempts'] = 0
            vals['require_password_change'] = False
        
        return super().write(vals)
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
