# Security Testing Checklist
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-015-STC |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Security Specialist / QA Lead |
| **Status** | Draft |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Authentication & Authorization](#2-authentication--authorization)
3. [Input Validation](#3-input-validation)
4. [Session Management](#4-session-management)
5. [Data Protection](#5-data-protection)
6. [API Security](#6-api-security)
7. [Payment Security](#7-payment-security)
8. [Infrastructure Security](#8-infrastructure-security)
9. [Tools & Scanning](#9-tools--scanning)

---

## 1. Introduction

### 1.1 Purpose

This checklist ensures comprehensive security testing of the Smart Distribution E-Commerce platform following OWASP guidelines.

### 1.2 Security Standards

- OWASP Top 10 2021
- PCI DSS (for payment handling)
- Bangladesh Data Protection Act compliance

---

## 2. Authentication & Authorization

### 2.1 Authentication Testing

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-AUTH-001 | Brute force protection | Try 10+ failed logins | Account locked/temporarily blocked | ⬜ |
| SEC-AUTH-002 | Password complexity | Test weak passwords | Rejected with clear message | ⬜ |
| SEC-AUTH-003 | Password hashing | Check database | Passwords hashed (bcrypt/Argon2) | ⬜ |
| SEC-AUTH-004 | OTP rate limiting | Request multiple OTPs | Rate limited after 3 attempts | ⬜ |
| SEC-AUTH-005 | OTP expiration | Use expired OTP | Rejected as invalid | ⬜ |
| SEC-AUTH-006 | JWT token security | Decode token | No sensitive data in payload | ⬜ |
| SEC-AUTH-007 | Token expiration | Use expired token | 401 Unauthorized | ⬜ |
| SEC-AUTH-008 | Token refresh | Refresh with valid token | New token issued | ⬜ |
| SEC-AUTH-009 | Logout invalidation | Logout, use old token | Token rejected | ⬜ |

### 2.2 Authorization Testing

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-AUTHZ-001 | Horizontal access control | Access other user's order | 403 Forbidden | ⬜ |
| SEC-AUTHZ-002 | Vertical access control | User access admin API | 403 Forbidden | ⬜ |
| SEC-AUTHZ-003 | Admin functionality | Non-admin access admin features | Denied | ⬜ |
| SEC-AUTHZ-004 | Role-based access | Test role permissions | Proper restrictions enforced | ⬜ |

---

## 3. Input Validation

### 3.1 Injection Testing

| ID | Test Case | Payload | Expected Result | Status |
|----|-----------|---------|-----------------|--------|
| SEC-INJ-001 | SQL Injection - Product Search | `' OR '1'='1` | No SQL error, no data leak | ⬜ |
| SEC-INJ-002 | SQL Injection - Login | `admin'--` | Login fails safely | ⬜ |
| SEC-INJ-003 | SQL Injection - Order ID | `1; DROP TABLE orders--` | Sanitized input | ⬜ |
| SEC-INJ-004 | NoSQL Injection | `{"$gt":""}` | Proper validation | ⬜ |
| SEC-INJ-005 | Command Injection | `; cat /etc/passwd` | No command execution | ⬜ |
| SEC-INJ-006 | LDAP Injection | `*)(uid=*))(&(uid=*` | Escaped properly | ⬜ |

### 3.2 XSS Testing

| ID | Test Case | Payload | Expected Result | Status |
|----|-----------|---------|-----------------|--------|
| SEC-XSS-001 | Reflected XSS - Search | `<script>alert(1)</script>` | HTML escaped | ⬜ |
| SEC-XSS-002 | Stored XSS - Review | `<img src=x onerror=alert(1)>` | Sanitized before storage | ⬜ |
| SEC-XSS-003 | DOM XSS | `#<img src=x onerror=alert(1)>` | URL sanitized | ⬜ |
| SEC-XSS-004 | XSS in URL params | `?redirect=javascript:alert(1)` | Rejected/escaped | ⬜ |
| SEC-XSS-005 | XSS in headers | `User-Agent: <script>alert(1)</script>` | Headers sanitized | ⬜ |

### 3.3 Input Validation

| ID | Test Case | Input | Expected Result | Status |
|----|-----------|-------|-----------------|--------|
| SEC-VAL-001 | Phone validation | `abc123` | Rejected | ⬜ |
| SEC-VAL-002 | Email validation | `invalid@` | Rejected | ⬜ |
| SEC-VAL-003 | Price manipulation | Negative price | Rejected | ⬜ |
| SEC-VAL-004 | Quantity validation | `999999` | Capped at max | ⬜ |
| SEC-VAL-005 | File upload type | `.exe` file | Rejected | ⬜ |
| SEC-VAL-006 | File upload size | 100MB image | Rejected | ⬜ |

---

## 4. Session Management

### 4.1 Session Security

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-SESS-001 | Session ID randomness | Analyze session IDs | High entropy, unpredictable | ⬜ |
| SEC-SESS-002 | Session fixation | Fix session ID, login | New session ID issued | ⬜ |
| SEC-SESS-003 | Session timeout | Idle for 30 min | Session expires | ⬜ |
| SEC-SESS-004 | Concurrent sessions | Login from 2 devices | Both valid or configurable | ⬜ |
| SEC-SESS-005 | Session invalidation | Logout | Session destroyed server-side | ⬜ |
| SEC-SESS-006 | Cookie flags | Inspect cookies | HttpOnly, Secure, SameSite | ⬜ |

---

## 5. Data Protection

### 5.1 Sensitive Data

| ID | Test Case | Check | Expected Result | Status |
|----|-----------|-------|-----------------|--------|
| SEC-DATA-001 | Password storage | Database check | Hashed, never plain text | ⬜ |
| SEC-DATA-002 | Phone encryption | API response | Masked in logs | ⬜ |
| SEC-DATA-003 | PII in URLs | URL structure | No PII in URL parameters | ⬜ |
| SEC-DATA-004 | Credit card data | Storage audit | No card data stored (PCI) | ⬜ |
| SEC-DATA-005 | API keys | Source code scan | Not hardcoded | ⬜ |
| SEC-DATA-006 | Error messages | Trigger errors | No stack traces or sensitive info | ⬜ |

### 5.2 Encryption

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-ENC-001 | TLS version | SSL Labs scan | TLS 1.2+ only | ⬜ |
| SEC-ENC-002 | Cipher suites | SSL Labs scan | Strong ciphers only | ⬜ |
| SEC-ENC-003 | HSTS header | Header check | HSTS enabled | ⬜ |
| SEC-ENC-004 | Database encryption | Config check | Sensitive fields encrypted | ⬜ |
| SEC-ENC-005 | Backup encryption | Backup audit | Backups encrypted | ⬜ |

---

## 6. API Security

### 6.1 API Protection

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-API-001 | Rate limiting | 1000 requests/min | 429 Too Many Requests | ⬜ |
| SEC-API-002 | API authentication | No token request | 401 Unauthorized | ⬜ |
| SEC-API-003 | CORS policy | Cross-origin request | Properly restricted | ⬜ |
| SEC-API-004 | Content-Type validation | Wrong Content-Type | 400 Bad Request | ⬜ |
| SEC-API-005 | Mass assignment | Extra fields in POST | Ignored/sanitized | ⬜ |
| SEC-API-006 | IDOR prevention | Sequential ID access | 403 Forbidden | ⬜ |

### 6.2 Webhook Security

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-WEB-001 | Webhook signature | Invalid signature | 401 Unauthorized | ⬜ |
| SEC-WEB-002 | Webhook replay | Reuse old webhook | Rejected (timestamp check) | ⬜ |
| SEC-WEB-003 | Webhook payload | Malformed JSON | 400 Bad Request | ⬜ |

---

## 7. Payment Security

### 7.1 Payment Gateway

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-PAY-001 | Payment data handling | Network capture | No card data in transit | ⬜ |
| SEC-PAY-002 | CSRF protection | Payment without token | Rejected | ⬜ |
| SEC-PAY-003 | Amount tampering | Modify amount in request | Detected and rejected | ⬜ |
| SEC-PAY-004 | Duplicate transaction | Replay payment request | Idempotent - single charge | ⬜ |
| SEC-PAY-005 | Refund authorization | Unauthorized refund | Rejected | ⬜ |
| SEC-PAY-006 | Webhook validation | Fake payment webhook | Signature validation fails | ⬜ |

---

## 8. Infrastructure Security

### 8.1 Server Security

| ID | Test Case | Method | Expected Result | Status |
|----|-----------|--------|-----------------|--------|
| SEC-INF-001 | Open ports | Port scan | Only required ports open | ⬜ |
| SEC-INF-002 | Server headers | Header analysis | Minimal info disclosure | ⬜ |
| SEC-INF-003 | Directory listing | Path traversal attempt | 403 Forbidden | ⬜ |
| SEC-INF-004 | Default credentials | Login attempts | Default creds don't work | ⬜ |
| SEC-INF-005 | Security headers | Header check | X-Frame-Options, CSP, etc. | ⬜ |
| SEC-INF-006 | File permissions | Permission audit | Proper file permissions | ⬜ |

### 8.2 Security Headers Checklist

| Header | Required | Expected Value | Status |
|--------|----------|----------------|--------|
| Strict-Transport-Security | Yes | max-age=31536000 | ⬜ |
| Content-Security-Policy | Yes | Defined policy | ⬜ |
| X-Frame-Options | Yes | DENY or SAMEORIGIN | ⬜ |
| X-Content-Type-Options | Yes | nosniff | ⬜ |
| X-XSS-Protection | Yes | 1; mode=block | ⬜ |
| Referrer-Policy | Yes | strict-origin | ⬜ |
| Permissions-Policy | Yes | Minimal permissions | ⬜ |

---

## 9. Tools & Scanning

### 9.1 Automated Security Testing

| Tool | Purpose | Frequency | Status |
|------|---------|-----------|--------|
| OWASP ZAP | DAST scan | Weekly | ⬜ |
| Snyk | Dependency scan | Per commit | ⬜ |
| Bandit | Python SAST | Per commit | ⬜ |
| ESLint Security | JS SAST | Per commit | ⬜ |
| Trivy | Container scan | Per build | ⬜ |
| SonarQube | Code quality | Daily | ⬜ |

### 9.2 Manual Security Testing

| Activity | Frequency | Responsible | Status |
|----------|-----------|-------------|--------|
| Penetration test | Pre-release | External vendor | ⬜ |
| Code review (security) | Per PR | Security champion | ⬜ |
| Access control audit | Quarterly | Security team | ⬜ |
| Compliance review | Quarterly | Compliance team | ⬜ |

---

**End of Security Testing Checklist Document**
