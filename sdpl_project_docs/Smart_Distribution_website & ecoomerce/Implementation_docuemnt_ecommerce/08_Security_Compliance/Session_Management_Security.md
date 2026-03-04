# Session Management Security

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-SESS-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Session Architecture](#session-architecture)
3. [Session Lifecycle](#session-lifecycle)
4. [Secure Session Configuration](#secure-session-configuration)
5. [Session Storage](#session-storage)
6. [Session Security Controls](#session-security-controls)
7. [Implementation](#implementation)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines secure session management practices for the Smart Distribution E-Commerce Platform to prevent session hijacking, fixation, and related attacks.

### 1.2 Session Configuration

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Session TTL | 1 hour idle | Balance security and usability |
| Absolute TTL | 8 hours | Force re-authentication |
| Concurrent Sessions | 3 per user | Prevent sharing |
| Secure Cookie | True | HTTPS only |
| HttpOnly | True | Prevent XSS theft |
| SameSite | Strict | CSRF protection |

---

## 2. Session Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      SESSION ARCHITECTURE                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    SESSION CREATION FLOW                             │   │
│  │                                                                      │   │
│  │  1. Successful Authentication                                        │   │
│  │           │                                                          │   │
│  │           ▼                                                          │   │
│  │  2. Generate Session ID (Cryptographically Secure)                   │   │
│  │     - 128-bit entropy                                                │   │
│  │     - CSPRNG (secrets.token_urlsafe)                                 │   │
│  │           │                                                          │   │
│  │           ▼                                                          │   │
│  │  3. Create Session Record                                            │   │
│  │     {                                                                │   │
│  │       session_id: "abc123...",                                       │   │
│  │       user_id: 12345,                                                │   │
│  │       created_at: "2026-02-08T10:00:00Z",                            │   │
│  │       expires_at: "2026-02-08T11:00:00Z",                            │   │
│  │       ip_address: "203.112.76.x",                                    │   │
│  │       user_agent: "Mozilla/5.0...",                                  │   │
│  │       device_fingerprint: "fp_abc..."                                │   │
│  │     }                                                                │   │
│  │           │                                                          │   │
│  │           ▼                                                          │   │
│  │  4. Store in Redis                                                   │   │
│  │     - Encrypted session data                                         │   │
│  │     - TTL enforced                                                   │   │
│  │           │                                                          │   │
│  │           ▼                                                          │   │
│  │  5. Set Secure Cookie                                                │   │
│  │     Set-Cookie: session_id=abc123...;                                │   │
│  │       HttpOnly; Secure; SameSite=Strict;                             │   │
│  │       Max-Age=3600; Path=/; Domain=.smartdistributionbd.com          │   │
│  │                                                                      │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Session Lifecycle

### 3.1 Session States

```python
from enum import Enum
from datetime import datetime, timedelta
import redis
import secrets

class SessionStatus(Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
    SUSPICIOUS = "suspicious"

class SecureSessionManager:
    """Secure session management for E-Commerce platform"""
    
    # Configuration
    SESSION_ID_LENGTH = 32
    IDLE_TIMEOUT = 3600  # 1 hour
    ABSOLUTE_TIMEOUT = 28800  # 8 hours
    MAX_CONCURRENT_SESSIONS = 3
    
    def __init__(self, redis_client=None):
        self.redis = redis_client or redis.Redis(host='localhost', port=6379, db=2)
        self.encryption_key = settings.SESSION_ENCRYPTION_KEY
    
    def create_session(self, user_id: int, request_context: dict) -> dict:
        """
        Create new secure session after authentication.
        """
        # Generate cryptographically secure session ID
        session_id = secrets.token_urlsafe(self.SESSION_ID_LENGTH)
        
        # Check concurrent session limit
        existing_sessions = self._get_user_sessions(user_id)
        if len(existing_sessions) >= self.MAX_CONCURRENT_SESSIONS:
            # Remove oldest session
            oldest = min(existing_sessions, key=lambda s: s['created_at'])
            self.destroy_session(oldest['session_id'])
            self._log_security_event('session_limit_exceeded', user_id, {
                'dropped_session': oldest['session_id']
            })
        
        # Create session data
        now = datetime.utcnow()
        session_data = {
            'session_id': session_id,
            'user_id': user_id,
            'status': SessionStatus.ACTIVE.value,
            'created_at': now.isoformat(),
            'last_activity': now.isoformat(),
            'expires_at': (now + timedelta(seconds=self.IDLE_TIMEOUT)).isoformat(),
            'absolute_expires_at': (now + timedelta(seconds=self.ABSOLUTE_TIMEOUT)).isoformat(),
            'ip_address': request_context.get('ip_address'),
            'user_agent': request_context.get('user_agent'),
            'device_fingerprint': self._generate_device_fingerprint(request_context),
            'auth_method': request_context.get('auth_method', 'password'),
            'mfa_verified': request_context.get('mfa_verified', False),
        }
        
        # Store encrypted session in Redis
        encrypted_data = self._encrypt_session_data(session_data)
        self.redis.setex(
            f'session:{session_id}',
            self.ABSOLUTE_TIMEOUT,
            encrypted_data
        )
        
        # Add to user's session index
        self.redis.sadd(f'user_sessions:{user_id}', session_id)
        
        # Log session creation
        self._log_security_event('session_created', user_id, {
            'session_id': session_id[:8] + '...',
            'ip_address': session_data['ip_address']
        })
        
        return {
            'session_id': session_id,
            'expires_at': session_data['expires_at'],
            'cookie_config': self._get_cookie_config()
        }
    
    def validate_session(self, session_id: str, request_context: dict) -> dict:
        """
        Validate session on each request.
        Returns session data if valid, raises exception if invalid.
        """
        # Retrieve session
        encrypted_data = self.redis.get(f'session:{session_id}')
        if not encrypted_data:
            raise SessionError('Session not found', 'SESSION_NOT_FOUND')
        
        session_data = self._decrypt_session_data(encrypted_data)
        
        # Check if revoked
        if session_data['status'] == SessionStatus.REVOKED.value:
            raise SessionError('Session has been revoked', 'SESSION_REVOKED')
        
        # Check absolute timeout
        absolute_expires = datetime.fromisoformat(session_data['absolute_expires_at'])
        if datetime.utcnow() > absolute_expires:
            self.destroy_session(session_id)
            raise SessionError('Session expired', 'SESSION_EXPIRED')
        
        # Check idle timeout
        expires_at = datetime.fromisoformat(session_data['expires_at'])
        if datetime.utcnow() > expires_at:
            self.destroy_session(session_id)
            raise SessionError('Session idle timeout', 'SESSION_IDLE_TIMEOUT')
        
        # Validate device fingerprint
        current_fingerprint = self._generate_device_fingerprint(request_context)
        if current_fingerprint != session_data.get('device_fingerprint'):
            # Possible session hijacking
            self._handle_suspicious_activity(session_id, session_data, request_context)
        
        # Validate IP address (optional, can be strict or lenient)
        if not self._validate_ip_change(
            session_data.get('ip_address'),
            request_context.get('ip_address')
        ):
            self._handle_suspicious_activity(session_id, session_data, request_context)
        
        # Update last activity and extend session
        session_data['last_activity'] = datetime.utcnow().isoformat()
        session_data['expires_at'] = (datetime.utcnow() + timedelta(
            seconds=self.IDLE_TIMEOUT
        )).isoformat()
        
        # Save updated session
        self.redis.setex(
            f'session:{session_id}',
            self.ABSOLUTE_TIMEOUT,
            self._encrypt_session_data(session_data)
        )
        
        return session_data
    
    def destroy_session(self, session_id: str, reason: str = 'logout'):
        """
        Destroy session (logout).
        """
        # Get session data before deletion
        encrypted_data = self.redis.get(f'session:{session_id}')
        if encrypted_data:
            session_data = self._decrypt_session_data(encrypted_data)
            user_id = session_data.get('user_id')
            
            # Remove from user's session index
            self.redis.srem(f'user_sessions:{user_id}', session_id)
            
            # Log logout
            self._log_security_event('session_destroyed', user_id, {
                'session_id': session_id[:8] + '...',
                'reason': reason
            })
        
        # Delete session
        self.redis.delete(f'session:{session_id}')
    
    def revoke_all_user_sessions(self, user_id: int, except_session_id: str = None):
        """
        Revoke all sessions for a user (useful for password change, security breach).
        """
        session_ids = self.redis.smembers(f'user_sessions:{user_id}')
        
        for session_id_bytes in session_ids:
            session_id = session_id_bytes.decode()
            
            if except_session_id and session_id == except_session_id:
                continue
            
            # Mark as revoked (don't delete immediately for audit)
            encrypted_data = self.redis.get(f'session:{session_id}')
            if encrypted_data:
                session_data = self._decrypt_session_data(encrypted_data)
                session_data['status'] = SessionStatus.REVOKED.value
                session_data['revoked_at'] = datetime.utcnow().isoformat()
                session_data['revoke_reason'] = 'bulk_revoke'
                
                # Short TTL for revoked sessions (audit trail)
                self.redis.setex(
                    f'session:{session_id}',
                    86400,  # 24 hours
                    self._encrypt_session_data(session_data)
                )
        
        self._log_security_event('all_sessions_revoked', user_id, {
            'session_count': len(session_ids),
            'except_session': except_session_id[:8] + '...' if except_session_id else None
        })
    
    def _generate_device_fingerprint(self, request_context: dict) -> str:
        """
        Generate device fingerprint for session binding.
        """
        components = [
            request_context.get('user_agent', ''),
            request_context.get('accept_language', ''),
            request_context.get('screen_resolution', ''),
        ]
        
        fingerprint_data = '|'.join(components)
        return hashlib.sha256(fingerprint_data.encode()).hexdigest()[:32]
    
    def _validate_ip_change(self, original_ip: str, current_ip: str) -> bool:
        """
        Validate IP address change.
        Allow changes within same /24 subnet.
        """
        if not original_ip or not current_ip:
            return True
        
        # Extract /24 subnet
        def get_subnet(ip):
            return '.'.join(ip.split('.')[:3])
        
        return get_subnet(original_ip) == get_subnet(current_ip)
    
    def _handle_suspicious_activity(self, session_id: str, session_data: dict, 
                                     request_context: dict):
        """
        Handle potentially suspicious session activity.
        """
        # Log warning
        self._log_security_event('suspicious_session_activity', 
                                 session_data.get('user_id'), {
            'session_id': session_id[:8] + '...',
            'original_ip': session_data.get('ip_address'),
            'current_ip': request_context.get('ip_address'),
            'original_fingerprint': session_data.get('device_fingerprint'),
            'current_fingerprint': self._generate_device_fingerprint(request_context)
        })
        
        # Option 1: Require re-authentication
        session_data['requires_reauth'] = True
        
        # Option 2: Destroy session (more aggressive)
        # self.destroy_session(session_id, 'suspicious_activity')
        
        # Save updated session
        self.redis.setex(
            f'session:{session_id}',
            self.ABSOLUTE_TIMEOUT,
            self._encrypt_session_data(session_data)
        )
    
    def _get_cookie_config(self) -> dict:
        """
        Get secure cookie configuration.
        """
        return {
            'name': 'session_id',
            'secure': True,  # HTTPS only
            'http_only': True,  # Not accessible via JavaScript
            'same_site': 'Strict',  # CSRF protection
            'max_age': self.IDLE_TIMEOUT,
            'path': '/',
            'domain': '.smartdistributionbd.com'
        }
    
    def _encrypt_session_data(self, data: dict) -> bytes:
        """Encrypt session data before storage"""
        from cryptography.fernet import Fernet
        f = Fernet(self.encryption_key)
        return f.encrypt(json.dumps(data).encode())
    
    def _decrypt_session_data(self, encrypted_data: bytes) -> dict:
        """Decrypt session data from storage"""
        from cryptography.fernet import Fernet
        f = Fernet(self.encryption_key)
        return json.loads(f.decrypt(encrypted_data).decode())
    
    def _get_user_sessions(self, user_id: int) -> list:
        """Get all active sessions for a user"""
        session_ids = self.redis.smembers(f'user_sessions:{user_id}')
        sessions = []
        
        for session_id_bytes in session_ids:
            session_id = session_id_bytes.decode()
            encrypted_data = self.redis.get(f'session:{session_id}')
            if encrypted_data:
                session_data = self._decrypt_session_data(encrypted_data)
                if session_data['status'] == SessionStatus.ACTIVE.value:
                    sessions.append(session_data)
        
        return sessions
    
    def _log_security_event(self, event_type: str, user_id: int, details: dict):
        """Log security events"""
        logger.warning(f"Security Event: {event_type}", extra={
            'user_id': user_id,
            'event_type': event_type,
            'details': details,
            'timestamp': datetime.utcnow().isoformat()
        })


class SessionError(Exception):
    """Session-related errors"""
    def __init__(self, message: str, code: str):
        self.message = message
        self.code = code
        super().__init__(self.message)
```

---

## 4. Secure Session Configuration

### 4.1 Nginx Cookie Configuration

```nginx
# Secure session cookie settings
location / {
    # Add security headers
    add_header Set-Cookie "HttpOnly; Secure; SameSite=Strict" always;
    
    proxy_pass http://odoo_backend;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

### 4.2 Next.js Session Configuration

```typescript
// lib/session/config.ts
import { SessionOptions } from 'iron-session';

export const sessionConfig: SessionOptions = {
  password: process.env.SESSION_SECRET!, // 32+ character secret
  cookieName: 'sd_session',
  cookieOptions: {
    secure: process.env.NODE_ENV === 'production',
    httpOnly: true,
    sameSite: 'strict',
    maxAge: 60 * 60 * 8, // 8 hours
    path: '/',
  },
  ttl: 60 * 60 * 8, // 8 hours
};

// types/session.ts
export interface UserSession {
  userId: number;
  email: string;
  role: string;
  isLoggedIn: boolean;
  mfaVerified: boolean;
  sessionId: string;
}

// lib/session/index.ts
import { getIronSession } from 'iron-session';
import { sessionConfig } from './config';
import { UserSession } from './types';

export async function getSession(req: Request, res: Response) {
  const session = await getIronSession<UserSession>(req, res, sessionConfig);
  return session;
}

export async function createSession(
  req: Request, 
  res: Response, 
  userData: UserSession
) {
  const session = await getSession(req, res);
  
  session.userId = userData.userId;
  session.email = userData.email;
  session.role = userData.role;
  session.isLoggedIn = true;
  session.mfaVerified = userData.mfaVerified;
  session.sessionId = generateSessionId();
  
  await session.save();
  return session;
}

export async function destroySession(req: Request, res: Response) {
  const session = await getSession(req, res);
  session.destroy();
}
```

---

## 5. Session Storage

### 5.1 Redis Session Store

```python
# config/redis_session.py

import redis
from redis.sentinel import Sentinel

class RedisSessionStore:
    """Redis-based session store with high availability"""
    
    def __init__(self):
        if settings.REDIS_SENTINEL_HOSTS:
            # High availability with Sentinel
            sentinel = Sentinel(
                settings.REDIS_SENTINEL_HOSTS,
                socket_timeout=0.1
            )
            self.redis = sentinel.master_for('mymaster')
        else:
            # Single Redis instance
            self.redis = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                db=2,  # Session database
                password=settings.REDIS_PASSWORD,
                ssl=settings.REDIS_SSL,
                decode_responses=False
            )
    
    def get(self, key: str) -> bytes:
        """Get session data"""
        return self.redis.get(key)
    
    def setex(self, key: str, ttl: int, value: bytes):
        """Set session with TTL"""
        self.redis.setex(key, ttl, value)
    
    def delete(self, key: str):
        """Delete session"""
        self.redis.delete(key)
    
    def touch(self, key: str, ttl: int):
        """Update session TTL"""
        self.redis.expire(key, ttl)
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
