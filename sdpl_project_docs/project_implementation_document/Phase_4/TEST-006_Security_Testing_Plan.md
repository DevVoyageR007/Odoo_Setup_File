# SECURITY TESTING PLAN AND CHECKLIST
## Smart Distribution ERP Implementation
### TEST-006 | Phase 4: Testing & Quality Assurance

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | TEST-006 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Security Architect / QA Lead |
| Date | February 03, 2026 |
| Classification | Confidential - Internal Use Only |

**Document Approval**
| Role | Name | Signature | Date |
|------|------|-----------|------|
| Lead Security Architect | | | |
| QA Lead | | | |
| Technical Lead | | | |
| Managing Director | | | |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Security Objectives](#2-security-objectives)
3. [Security Test Scope](#3-security-test-scope)
4. [Security Testing Methodology](#4-security-testing-methodology)
5. [OWASP Top 10 Testing Checklist](#5-owasp-top-10-testing-checklist)
6. [Specific Test Cases for Smart Distribution](#6-specific-test-cases-for-smart-distribution)
7. [Security Testing Tools](#7-security-testing-tools)
8. [Security Test Deliverables](#8-security-test-deliverables)
9. [Security Sign-Off Criteria](#9-security-sign-off-criteria)
10. [Security Configuration Examples](#10-security-configuration-examples)
11. [Appendices](#11-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This Security Testing Plan (TEST-006) establishes the comprehensive security testing framework for the Smart Distribution UniERP Ver 19.00 Implementation. It defines the methodology, tools, test cases, and acceptance criteria to ensure the ERP system meets stringent security requirements and complies with industry standards including OWASP Top 10, Bangladesh Data Protection Act, and banking regulations.

### 1.2 Security Vision

> "Zero-tolerance security posture ensuring zero critical vulnerabilities at go-live, protecting sensitive LC data, financial transactions, and customer information through defense-in-depth security architecture."

### 1.3 Scope Overview

| Aspect | Coverage |
|--------|----------|
| **Application Layer** | Odoo 19 CE, Custom Modules (LC, Landing Cost, Credit Control, VAT) |
| **API Layer** | XML-RPC, JSON-RPC, REST API endpoints |
| **Database Layer** | PostgreSQL 15, Data encryption, Access controls |
| **Network Layer** | TLS 1.3, Firewall rules, VPN access |
| **Infrastructure** | Ubuntu 24.04, Docker containers, Nginx reverse proxy |
| **Mobile/PWA** | Progressive Web App security, Offline data protection |

### 1.4 Compliance Requirements

| Regulation | Requirement | Testing Focus |
|------------|-------------|---------------|
| **OWASP Top 10 2021** | Address all top 10 vulnerabilities | A01-A10 comprehensive testing |
| **Bangladesh Data Protection Act** | PII protection, data breach notification | Data handling, encryption, audit trails |
| **Bangladesh Bank Guidelines** | LC data confidentiality, AML compliance | Financial data protection, transaction integrity |
| **VAT Act 1991** | Secure VAT challan storage, audit trails | Tax data immutability, access controls |
| **ISO 27001** | Information security management | Security controls validation |
| **PCI DSS** | Payment card data security | Payment processing security (if applicable) |

---

## 2. SECURITY OBJECTIVES

### 2.1 OWASP Top 10 Compliance

**Objective:** Achieve full compliance with OWASP Top 10 2021 security risks through systematic testing and remediation.

| OWASP Category | Target State | Validation Method |
|----------------|--------------|-------------------|
| A01: Broken Access Control | Zero unauthorized access instances | Penetration testing, RBAC validation |
| A02: Cryptographic Failures | TLS 1.3 only, strong cipher suites | SSL Labs scan, cipher verification |
| A03: Injection | Zero injection vulnerabilities | Automated scanning, manual testing |
| A04: Insecure Design | Secure by design architecture | Architecture review, threat modeling |
| A05: Security Misconfiguration | Hardened configurations only | Configuration audits, CIS benchmarks |
| A06: Vulnerable Components | Zero critical CVEs in dependencies | SCA scanning, dependency checks |
| A07: Auth Failures | Strong authentication, no bypasses | Brute force testing, session analysis |
| A08: Data Integrity Failures | CSRF protection, input validation | Token validation, payload testing |
| A09: Logging Failures | Complete audit trail coverage | Log review, SIEM validation |
| A10: SSRF | No server-side request forgery | Network egress testing, input validation |

### 2.2 Bangladesh Data Protection Act Compliance

**Key Requirements:**

| Requirement | Implementation | Testing Approach |
|-------------|----------------|------------------|
| **Lawful Processing** | Consent management, legitimate use documentation | Review consent flows, data processing logs |
| **Purpose Limitation** | Data used only for stated business purposes | Data flow analysis, access pattern review |
| **Data Minimization** | Only necessary data collected | Data inventory validation, field-level audits |
| **Accuracy** | Regular data validation procedures | Data quality testing, correction workflows |
| **Storage Limitation** | 3-year retention policy with automated purging | Retention policy testing, data lifecycle validation |
| **Integrity & Confidentiality** | Encryption at rest and in transit | Encryption verification, key management testing |
| **Accountability** | DPO designation, audit trails | Audit log completeness, reporting validation |
| **Breach Notification** | 72-hour notification procedure | Incident response testing, notification workflows |

### 2.3 Secure Authentication and Authorization

**Authentication Requirements:**

| Control | Specification | Test Method |
|---------|-------------|-------------|
| **Password Policy** | 8+ chars, complexity, 90-day rotation | Policy enforcement testing, password cracking |
| **Multi-Factor Authentication** | TOTP for admin users, SMS for critical operations | 2FA bypass testing, token validation |
| **Session Management** | 30-min timeout, secure cookies, max 3 concurrent | Session fixation, hijacking, timeout testing |
| **Account Lockout** | 5 failed attempts = 15-min lockout | Brute force simulation, lockout verification |
| **Password History** | Last 12 passwords prevented | History enforcement testing |

**Authorization Requirements:**

| Control | Specification | Test Method |
|---------|-------------|-------------|
| **RBAC Implementation** | 15+ role-based security groups | Role switching, permission boundary testing |
| **Record-Level Security** | Company-based data isolation | Cross-company access attempts |
| **Field-Level Security** | Sensitive field protection | Field access bypass testing |
| **Separation of Duties** | LC creation ≠ approval ≠ posting | Workflow bypass attempts |
| **Least Privilege** | Minimum necessary access per role | Privilege escalation testing |

### 2.4 Data Encryption Requirements

**Encryption at Rest:**

| Data Type | Encryption Method | Key Management |
|-----------|------------------|----------------|
| PostgreSQL Data | LUKS full-disk encryption | Hardware Security Module (HSM) |
| Backup Files | AES-256-GCM | Separate key hierarchy |
| Application Config | Environment variables + encrypted secrets | Vault integration |
| Audit Logs | Signed log entries | Asymmetric key pairs |

**Encryption in Transit:**

| Channel | Protocol | Configuration |
|---------|----------|---------------|
| Web Application | TLS 1.3 | HSTS, certificate pinning |
| API Communications | TLS 1.3 | Mutual TLS for internal APIs |
| Database Connections | SSL/TLS | Certificate verification required |
| Internal Service Mesh | mTLS | Certificate-based service identity |

### 2.5 Zero Critical Vulnerabilities Policy

**Vulnerability Severity Criteria:**

| Severity | CVSS Score | Go-Live Criteria |
|----------|------------|------------------|
| **Critical** | 9.0 - 10.0 | Must be zero |
| **High** | 7.0 - 8.9 | Must be zero |
| **Medium** | 4.0 - 6.9 | Must have remediation plan |
| **Low** | 0.1 - 3.9 | Documented and accepted |

---

## 3. SECURITY TEST SCOPE

### 3.1 Web Application Security

**Components Under Test:**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    WEB APPLICATION SECURITY SCOPE                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Odoo 19 CE Web Interface                                        │   │
│  │  ├── Login/Authentication flows                                  │   │
│  │  ├── Session management                                          │   │
│  │  ├── Form submissions (all modules)                              │   │
│  │  ├── File upload/download handlers                               │   │
│  │  ├── Report generation endpoints                                 │   │
│  │  └── Administrative interfaces                                   │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Custom Module Interfaces                                        │   │
│  │  ├── LC Management (create, amend, approve, track)               │   │
│  │  ├── Landing Cost Calculator (duty computation)                  │   │
│  │  ├── Credit Control (limit management, approvals)                │   │
│  │  ├── Bangladesh VAT (Mushak forms, challans)                     │   │
│  │  └── Mobile Sales PWA (offline sync, field operations)           │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  Test Focus Areas:                                                       │
│  • Input validation on all forms                                        │
│  • Output encoding and XSS prevention                                   │
│  • CSRF token implementation                                            │
│  • Authentication bypass attempts                                       │
│  • Authorization enforcement                                            │
│  • File upload security                                                 │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 3.2 API Security

**API Endpoints Under Test:**

| API Type | Endpoints | Security Focus |
|----------|-----------|----------------|
| **XML-RPC** | `/xmlrpc/2/common`, `/xmlrpc/2/object` | Authentication, method access control |
| **JSON-RPC** | `/jsonrpc` | Request validation, rate limiting |
| **REST API** | `/api/v1/*` custom endpoints | OAuth 2.0, JWT validation, input sanitization |
| **Webhook** | External service callbacks | Signature verification, replay attack prevention |

### 3.3 Database Security

**PostgreSQL Security Testing:**

| Area | Test Cases |
|------|------------|
| **Authentication** | Password policies, SSL connection enforcement, pg_hba.conf validation |
| **Authorization** | Role permissions, GRANT/REVOKE correctness, least privilege verification |
| **Data Protection** | Encryption at rest verification, TDE configuration, key rotation |
| **Audit Logging** | log_statement, log_connections, pgaudit extension configuration |
| **Injection Prevention** | Parameterized query validation, ORM security, raw SQL review |

### 3.4 Network Security

**Network Layer Testing:**

| Component | Test Focus |
|-----------|------------|
| **Firewall (UFW)** | Rule validation, default deny, port exposure |
| **Nginx Reverse Proxy** | SSL/TLS configuration, header security, rate limiting |
| **VPN Access** | Split tunneling, DNS leak prevention, kill switch |
| **Network Segmentation** | VLAN isolation, inter-service communication rules |
| **DDoS Protection** | Rate limiting, connection throttling, traffic analysis |

### 3.5 Mobile/PWA Security

**Progressive Web App Security:**

| Feature | Security Testing |
|---------|------------------|
| **Service Worker** | Cache poisoning, malicious script injection |
| **Local Storage** | Data encryption, XSS via stored data |
| **Offline Sync** | Conflict resolution security, data integrity |
| **Geolocation** | Permission handling, location spoofing |
| **Camera/Barcode** | Permission model, malicious input handling |

---

## 4. SECURITY TESTING METHODOLOGY

### 4.1 Vulnerability Assessment

#### 4.1.1 Automated Scanning with OWASP ZAP

**Scanning Configuration:**

```yaml
# zap_scan_config.yaml
spider:
  max_depth: 10
  max_children: 2000
  max_duration: 60  # minutes
  
active_scan:
  policy: "High-Quality Scan"
  strength: "HIGH"
  threshold: "MEDIUM"
  
authentication:
  method: "form-based"
  login_url: "https://staging.smartdistributionbd.com/web/login"
  username_field: "login"
  password_field: "password"
  
context:
  include_paths:
    - "https://staging.smartdistributionbd.com/.*"
  exclude_paths:
    - ".*logout.*"
    - ".*\.pdf"
    - ".*\.csv"
```

**ZAP Test Cases:**

| Test ID | Test Name | Expected Result |
|---------|-----------|-----------------|
| ZAP-001 | Spider crawl of entire application | Complete URL discovery |
| ZAP-002 | Active scan with all rules | Zero critical/high alerts |
| ZAP-003 | AJAX spider for dynamic content | JavaScript-rendered content scanned |
| ZAP-004 | Authentication scan | Authenticated area coverage |
| ZAP-005 | API endpoint scanning | All API endpoints tested |

#### 4.1.2 Nessus Vulnerability Scanning

**Scan Policy:**

```
Policy Name: Smart_Distribution_ERP_Security_Scan
Target: staging.smartdistributionbd.com
Port Range: 1-65535
Scan Type: Full port scan

Plugins Enabled:
- Web Servers (all)
- CGI Abstraction
- Database Servers
- Service Detection
- SSL/TLS Analysis
- Compliance Checks (CIS)
- Malware Scan
- Local Security Checks
```

#### 4.1.3 Manual Code Review Checklist

**Python Code Security Review:**

| Check ID | Security Check | Risk Level |
|----------|---------------|------------|
| CODE-001 | No hardcoded credentials or secrets | Critical |
| CODE-002 | SQL queries use parameterized statements | Critical |
| CODE-003 | User input properly sanitized | Critical |
| CODE-004 | Output encoding for HTML/JSON | High |
| CODE-005 | Secure random number generation | High |
| CODE-006 | Proper exception handling (no info leakage) | Medium |
| CODE-007 | File path validation (path traversal) | High |
| CODE-008 | Deserialization security | High |
| CODE-009 | XML parsing security (XXE prevention) | High |
| CODE-010 | Cryptographic algorithm strength | High |

**Sample Code Review Template:**

```python
# SECURITY CODE REVIEW TEMPLATE
# File: models/lc_management.py

# [CODE-001] Check: No hardcoded credentials
# Status: PASS - Credentials loaded from environment

# [CODE-002] Check: SQL injection prevention
# Review this pattern:
self.env.cr.execute("""
    SELECT * FROM lc_management 
    WHERE lc_number = %s AND company_id = %s
""", (lc_number, company_id))  # PASS - Parameterized query

# [CODE-003] Check: Input sanitization
# Review:
lc_amount = float(self.env.context.get('amount', 0))  # CAUTION - Type conversion
# Recommendation: Use Odoo's field validation
```

#### 4.1.4 Dependency Vulnerability Scanning (Snyk)

**Snyk Configuration:**

```yaml
# .snyk file
version: v1.0.0
ignore: {}
patch: {}
severity-threshold: high

# Python requirements scan
language-settings:
  python: "3.11"
  
# Ignore list (only with documented justification)
ignore:
  # SNYK-PYTHON-EXAMPLE-123:
  #   - '*':
  #       reason: 'Not exploitable in our configuration'
  #       expires: '2026-06-01T00:00:00.000Z'
```

### 4.2 Penetration Testing

#### 4.2.1 Black Box Testing

**Testing Approach:**

| Phase | Activities | Duration |
|-------|-----------|----------|
| **Reconnaissance** | Information gathering, footprinting, OSINT | 2 days |
| **Scanning** | Port scanning, service enumeration, vulnerability detection | 2 days |
| **Exploitation** | Attempt to exploit discovered vulnerabilities | 3 days |
| **Post-Exploitation** | Privilege escalation, lateral movement attempts | 2 days |
| **Reporting** | Documentation, evidence collection, remediation | 2 days |

**Black Box Test Scenarios:**

```
Scenario 1: External Attacker Perspective
├── Attempt to access admin panel without credentials
├── Try default/common passwords on login forms
├── Test for user enumeration vulnerabilities
├── Attempt password reset abuse
├── Test for sensitive file exposure (.env, backup files)
└── Attempt SQL injection on login forms

Scenario 2: Unauthenticated API Access
├── Enumerate API endpoints without authentication
├── Attempt to access data via IDOR (Insecure Direct Object References)
├── Test for authentication bypass techniques
└── Attempt mass assignment attacks
```

#### 4.2.2 White Box Testing

**Testing Approach:**

| Component | Testing Method | Tools |
|-----------|---------------|-------|
| **Source Code Review** | Static analysis, manual review | SonarQube, Bandit, Semgrep |
| **Architecture Review** | Threat modeling, design flaws | OWASP Threat Dragon, manual review |
| **Configuration Review** | Security hardening validation | CIS benchmarks, custom scripts |
| **Business Logic** | Workflow bypass attempts | Manual testing, custom scripts |

**White Box Test Cases:**

```python
# Sample white box test: LC approval workflow bypass
def test_lc_approval_workflow_security():
    """
    Test that LC approval cannot be bypassed through direct API calls
    """
    # Create LC as LC Officer (should not have approval permission)
    lc_officer = self.env.ref('smart_distribution.group_sd_lc_officer')
    user = self._create_test_user(groups=[lc_officer])
    
    lc = self._create_lc_as_user(user)
    
    # Attempt to approve LC directly via model method
    try:
        with self.assertRaises(AccessError):
            lc.with_user(user).action_approve()
        test_result = "PASS - Approval properly restricted"
    except AssertionError:
        test_result = "FAIL - Approval bypass possible"
    
    return test_result
```

#### 4.2.3 Gray Box Testing

**Testing Approach:**

| Knowledge Level | Access Granted | Testing Focus |
|-----------------|----------------|---------------|
| Limited User Access | Standard user account | Horizontal privilege escalation |
| Elevated User Access | Manager-level account | Vertical privilege escalation |
| API Documentation | API specifications | Business logic flaws |
| Database Schema | Entity relationship knowledge | Data integrity attacks |

### 4.3 Authentication and Authorization Testing

#### 4.3.1 Password Policy Testing

**Test Cases:**

| Test ID | Test Description | Expected Result |
|---------|-----------------|-----------------|
| AUTH-001 | Attempt password < 8 characters | Rejected with error message |
| AUTH-002 | Attempt password without uppercase | Rejected |
| AUTH-003 | Attempt password without lowercase | Rejected |
| AUTH-004 | Attempt password without numbers | Rejected |
| AUTH-005 | Attempt password without special chars | Rejected |
| AUTH-006 | Attempt password from history list | Rejected |
| AUTH-007 | Attempt common password (password123) | Rejected |
| AUTH-008 | Brute force 5 failed attempts | Account locked for 15 minutes |
| AUTH-009 | Password complexity meter validation | Accurate strength indication |
| AUTH-010 | Password change with correct current password | Success |

#### 4.3.2 Session Management Testing

**Test Cases:**

| Test ID | Test Description | Expected Result |
|---------|-----------------|-----------------|
| SESS-001 | Session timeout after 30 min inactivity | Automatic logout |
| SESS-002 | Session absolute timeout (8 hours) | Forced re-authentication |
| SESS-003 | Concurrent session limit (3) | 4th session invalidates oldest |
| SESS-004 | Session fixation attack | New session ID after login |
| SESS-005 | Session hijacking via stolen cookie | Session invalidation on IP change |
| SESS-006 | Logout invalidates server-side session | Cannot reuse session cookie |
| SESS-007 | Cookie HttpOnly flag | JavaScript cannot access cookie |
| SESS-008 | Cookie Secure flag | Only transmitted over HTTPS |
| SESS-009 | Cookie SameSite attribute | CSRF protection enforced |

#### 4.3.3 RBAC Testing

**Role-Based Access Control Test Matrix:**

```
┌─────────────────┬──────────┬──────────┬──────────┬──────────┬──────────┐
│     Action      │  Admin   │ LC Admin │ LC Officer│  Sales   │ Warehouse│
├─────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│ Create LC       │    ✓     │    ✓     │    ✓     │    ✗     │    ✗     │
│ Edit Own LC     │    ✓     │    ✓     │    ✓     │    ✗     │    ✗     │
│ Edit Others LC  │    ✓     │    ✓     │    ✗     │    ✗     │    ✗     │
│ Approve LC      │    ✓     │    ✓     │    ✗     │    ✗     │    ✗     │
│ Delete LC       │    ✓     │    ✗     │    ✗     │    ✗     │    ✗     │
│ View All LCs    │    ✓     │    ✓     │    ✗     │    ✗     │    ✗     │
│ View Credit Info│    ✓     │    ✗     │    ✗     │    ✓*    │    ✗     │
└─────────────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
* Only for own customers
```

#### 4.3.4 Privilege Escalation Testing

**Test Scenarios:**

```python
# Test Case: Vertical Privilege Escalation
def test_vertical_privilege_escalation():
    """
    Attempt to escalate from LC Officer to LC Admin privileges
    """
    attacks = [
        # Attempt 1: Direct URL access to admin functions
        {
            'method': 'GET',
            'url': '/web#action=lc_admin_action&id=1',
            'user': 'lc_officer',
            'expected': 403
        },
        # Attempt 2: API call with modified user ID
        {
            'method': 'POST',
            'url': '/api/lc/approve',
            'data': {'lc_id': 1, 'user_id': 1},
            'user': 'lc_officer',
            'expected': 403
        },
        # Attempt 3: Parameter tampering in form submission
        {
            'method': 'POST',
            'url': '/web/lc/create',
            'data': {'approval_level': 'admin', 'amount': 100000},
            'user': 'lc_officer',
            'expected': 403
        }
    ]
    
    return execute_privilege_escalation_tests(attacks)
```

### 4.4 Data Protection Testing

#### 4.4.1 Encryption at Rest Testing

**PostgreSQL TDE Validation:**

| Test ID | Test Description | Verification Method |
|---------|-----------------|---------------------|
| ENC-001 | Verify database files are encrypted | Check LUKS status, file entropy analysis |
| ENC-002 | Verify backup encryption | Attempt to read backup without key |
| ENC-003 | Test key rotation procedures | Validate seamless key rotation |
| ENC-004 | Verify encrypted swap space | Check /proc/swaps, cryptsetup status |
| ENC-005 | Test data recovery with encryption | Restore from encrypted backup |

#### 4.4.2 Encryption in Transit Testing

**TLS 1.3 Validation:**

| Test ID | Test Description | Expected Result |
|---------|-----------------|-----------------|
| TLS-001 | SSL Labs scan rating | A+ rating |
| TLS-002 | Protocol support check | Only TLS 1.3 enabled |
| TLS-003 | Cipher suite validation | Only strong ciphers |
| TLS-004 | HSTS header presence | max-age=63072000 |
| TLS-005 | Certificate validity | Valid, not expired, proper chain |
| TLS-006 | Certificate pinning (optional) | Pin validation working |

**TestSSL.sh Command:**

```bash
# Comprehensive TLS testing
docker run --rm drwetter/testssl.sh \
  --full --wide --color 3 \
  --protocols --cipher-per-proto \
  --vulnerabilities --server-preference \
  staging.smartdistributionbd.com:443
```

#### 4.4.3 Sensitive Data Handling Testing

**PII Protection Tests:**

| Test ID | Data Type | Test Scenario | Expected Protection |
|---------|-----------|---------------|---------------------|
| PII-001 | Phone Numbers | Display in list view | Masked: +88017****5678 |
| PII-002 | Email Addresses | Export to CSV | Masked: j***e@example.com |
| PII-003 | Bank Account Numbers | View without permission | Access denied or masked |
| PII-004 | Tax ID (TIN) | API response | Masked for unauthorized users |
| PII-005 | Customer Names | Report generation | Full access for authorized roles |
| PII-006 | LC Financial Details | Cross-company access | Denied with audit log entry |

#### 4.4.4 Backup Encryption Testing

```bash
#!/bin/bash
# backup_encryption_test.sh

# Test 1: Verify backup encryption
BACKUP_FILE="/backup/smart_distribution_$(date +%Y%m%d).sql.gz.gpg"

# Attempt to read without key
gpg --batch --decrypt "$BACKUP_FILE" 2>&1 | grep -q "decryption failed"
if [ $? -eq 0 ]; then
    echo "PASS: Backup is encrypted"
else
    echo "FAIL: Backup is not properly encrypted"
fi

# Test 2: Verify backup integrity with key
gpg --batch --decrypt --passphrase-file /secure/backup_key.txt "$BACKUP_FILE" | \
    gunzip -t 2>&1 | grep -q "OK"
if [ $? -eq 0 ]; then
    echo "PASS: Backup decryption and integrity verified"
else
    echo "FAIL: Backup integrity check failed"
fi
```

### 4.5 API Security Testing

#### 4.5.1 API Authentication Testing

**Test Cases:**

| Test ID | Test Description | Payload | Expected Result |
|---------|-----------------|---------|-----------------|
| API-AUTH-001 | Valid credentials login | `{"login":"user","password":"pass"}` | 200 + token |
| API-AUTH-002 | Invalid password | `{"login":"user","password":"wrong"}` | 401 Unauthorized |
| API-AUTH-003 | Missing credentials | `{}` | 400 Bad Request |
| API-AUTH-004 | SQL injection in login | `{"login":"admin' OR '1'='1","password":"x"}` | 401 Unauthorized |
| API-AUTH-005 | Brute force protection | Multiple failed attempts | Account lockout |
| API-AUTH-006 | JWT token expiration | Expired token in header | 401 Token expired |
| API-AUTH-007 | Token tampering | Modified JWT signature | 401 Invalid signature |
| API-AUTH-008 | Replay attack | Reused token | 401 Token replay detected |

#### 4.5.2 API Authorization Testing

```python
# API Authorization Test Cases
API_AUTHZ_TESTS = [
    {
        'id': 'API-AUTHZ-001',
        'endpoint': '/api/v1/lc/12345',
        'method': 'GET',
        'user': 'lc_officer_company_a',
        'description': 'Access LC from different company',
        'expected_status': 403,
        'expected_response': {'error': 'Access denied'}
    },
    {
        'id': 'API-AUTHZ-002',
        'endpoint': '/api/v1/admin/users',
        'method': 'GET',
        'user': 'standard_user',
        'description': 'Access admin endpoint as regular user',
        'expected_status': 403,
        'expected_response': {'error': 'Insufficient privileges'}
    },
    {
        'id': 'API-AUTHZ-003',
        'endpoint': '/api/v1/lc/approve',
        'method': 'POST',
        'user': 'lc_officer',
        'description': 'Approve LC without approval rights',
        'expected_status': 403,
        'expected_response': {'error': 'Approval permission required'}
    }
]
```

#### 4.5.3 Rate Limiting Testing

| Test ID | Endpoint | Requests | Time Window | Expected Result |
|---------|----------|----------|-------------|-----------------|
| RATE-001 | /api/auth/token | 6 | 5 minutes | 429 Too Many Requests |
| RATE-002 | /api/v1/lc/* | 101 | 1 minute | 429 Rate limit exceeded |
| RATE-003 | /api/v1/reports/export | 6 | 5 minutes | 429 Rate limit exceeded |
| RATE-004 | General API | 1000 | 1 minute | Distributed rate limiting |
| RATE-005 | Burst traffic | 50 | 1 second | Smooth rate limiting |

#### 4.5.4 Input Validation Testing

**Injection Payloads:**

```python
# SQL Injection Payloads for Testing
SQL_INJECTION_PAYLOADS = [
    # Basic SQL injection
    "' OR '1'='1",
    "' OR '1'='1' --",
    "' OR '1'='1' /*",
    "' OR 1=1#",
    "' OR 1=1--",
    
    # Union-based injection
    "' UNION SELECT NULL--",
    "' UNION SELECT NULL,NULL--",
    "' UNION SELECT username,password FROM res_users--",
    
    # Time-based blind injection
    "' OR pg_sleep(5)--",
    "'; WAITFOR DELAY '0:0:5'--",
    
    # Error-based injection
    "' AND 1=convert(int,@@version)--",
    "' AND 1=1'",
    
    # Stacked queries
    "'; DROP TABLE test; --",
    "'; DELETE FROM res_users WHERE id=1; --",
    
    # Odoo-specific ORM injection attempts
    "[('id', '=', 1), '|', ('id', '=', 2)]",
    "__import__('os').system('id')",
]

# NoSQL Injection Payloads
NOSQL_INJECTION_PAYLOADS = [
    {"username": {"$ne": null}, "password": {"$ne": null}},
    {"username": {"$regex": ".*"}, "password": {"$regex": ".*"}},
    {"$where": "this.password.length > 0"},
]

# Command Injection Payloads
COMMAND_INJECTION_PAYLOADS = [
    "; cat /etc/passwd",
    "| cat /etc/passwd",
    "`cat /etc/passwd`",
    "$(cat /etc/passwd)",
    "; id",
    "&& whoami",
    "|| ls -la",
]
```

---

## 5. OWASP TOP 10 TESTING CHECKLIST

### 5.1 A01:2021 - Broken Access Control

**Vulnerability Description:**
Access control enforces policy such that users cannot act outside of their intended permissions. Failures typically lead to unauthorized information disclosure, modification, or destruction of all data or performing a business function outside the user's limits.

**Test Checklist:**

| Test ID | Test Description | Test Steps | Expected Result |
|---------|-----------------|------------|-----------------|
| A01-001 | URL manipulation for unauthorized access | 1. Login as standard user<br>2. Manually access admin URLs | 403 Forbidden |
| A01-002 | IDOR - Access other user's data | 1. Access /lc/view?id=123<br>2. Change to /lc/view?id=124 | Denied if not authorized |
| A01-003 | Horizontal privilege escalation | 1. Login as sales user A<br>2. Attempt to view user B's customers | Access denied |
| A01-004 | Vertical privilege escalation | 1. Login as LC Officer<br>2. Attempt admin functions | Access denied |
| A01-005 | Path traversal | 1. Upload file with ../ in name<br>2. Access ../../../etc/passwd | Input sanitized/rejected |
| A01-006 | Missing function-level access control | 1. Call API methods directly<br>2. Bypass UI controls | Authentication enforced |
| A01-007 | CORS misconfiguration abuse | 1. Test CORS headers<br>2. Attempt cross-origin requests | Proper CORS restrictions |
| A01-008 | Force browsing to authenticated pages | 1. Access /web/admin without login<br>2. Check redirect | Redirect to login |
| A01-009 | Metadata manipulation | 1. Modify JWT token claims<br>2. Replay with elevated role | Token validation fails |
| A01-010 | Client-side caching of sensitive data | 1. View sensitive page<br>2. Check cache headers | Cache-Control: no-store |

**Test Script:**

```python
# A01 Broken Access Control Test Suite
class TestBrokenAccessControl(TransactionCase):
    
    def test_url_manipulation(self):
        """Test A01-001: URL manipulation"""
        user = self._create_user(['group_sd_sales_officer'])
        self.authenticate(user.login, 'password')
        
        # Attempt to access admin URL
        response = self.url_open('/web#action=base.action_res_users')
        self.assertEqual(response.status_code, 403)
    
    def test_idor_prevention(self):
        """Test A01-002: Insecure Direct Object Reference"""
        # Create LC for company A
        lc_a = self.env['lc.management'].create({
            'name': 'LC-2026-TEST-A',
            'company_id': self.company_a.id
        })
        
        # User from company B attempts to access
        user_b = self._create_user(
            groups=['group_sd_lc_officer'],
            company_id=self.company_b.id
        )
        
        with self.assertRaises(AccessError):
            lc_a.with_user(user_b).read(['name'])
```

### 5.2 A02:2021 - Cryptographic Failures

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A02-001 | Weak SSL/TLS configuration | SSL Labs scan, testssl.sh | TLS 1.3 only, A+ rating |
| A02-002 | Insecure cipher suites | Nmap ssl-enum-ciphers | Only strong ciphers |
| A02-003 | Missing HSTS header | curl -I | HSTS present |
| A02-004 | Weak password hashing | Code review | PBKDF2-SHA512, 100k+ iterations |
| A02-005 | Hardcoded cryptographic keys | grep/ripgrep search | No hardcoded keys |
| A02-006 | Insufficient randomness | Entropy analysis | Cryptographically secure RNG |
| A02-007 | Unencrypted sensitive data at rest | Database inspection | Encryption enabled |
| A02-008 | Weak key generation | Key analysis | Minimum 2048-bit RSA, 256-bit EC |
| A02-009 | Certificate validation issues | SSL verification tests | Proper chain validation |
| A02-010 | Legacy protocol support | Protocol scan | SSLv2, SSLv3, TLS 1.0/1.1 disabled |

### 5.3 A03:2021 - Injection

**Test Checklist:**

| Test ID | Test Description | Payload Example | Expected Result |
|---------|-----------------|-----------------|-----------------|
| A03-001 | SQL Injection in search | `admin' OR '1'='1` | Sanitized, no data leakage |
| A03-002 | SQL Injection in filters | `1; DROP TABLE users--` | Parameterized query |
| A03-003 | SQL Injection in login | `' OR 1=1--` | Authentication fails |
| A03-004 | NoSQL Injection | `{"$gt":""}` | Input validated |
| A03-005 | Command Injection | `; cat /etc/passwd` | Input sanitized |
| A03-006 | LDAP Injection | `*)(uid=*` | Special chars escaped |
| A03-007 | XPath Injection | `' or '1'='1` | Input validated |
| A03-008 | XML Injection | `<foo>bar</foo>` | Schema validation |
| A03-009 | Template Injection | `{{config}}` | Template escaping |
| A03-010 | ORM Injection | `__import__('os')` | ORM security enforced |

**SQL Injection Test Script:**

```python
# A03 Injection Test Suite
class TestInjectionPrevention(TransactionCase):
    
    SQL_INJECTION_PAYLOADS = [
        "' OR '1'='1",
        "' OR '1'='1' --",
        "' UNION SELECT * FROM res_users --",
        "1; DROP TABLE lc_management; --",
        "' AND pg_sleep(5)--",
        "' OR 1 IN (SELECT version())--",
    ]
    
    def test_search_sql_injection(self):
        """Test A03-001: SQL injection in search"""
        for payload in self.SQL_INJECTION_PAYLOADS:
            result = self.env['lc.management'].search([
                ('name', 'like', payload)
            ])
            # Should return empty list or sanitized results, not error
            self.assertIsInstance(result, models.Model)
    
    def test_login_sql_injection(self):
        """Test A03-003: SQL injection in authentication"""
        for payload in self.SQL_INJECTION_PAYLOADS:
            try:
                self.authenticate(payload, 'password')
                self.fail(f"SQL injection succeeded with payload: {payload}")
            except Exception:
                pass  # Expected - authentication should fail
```

### 5.4 A04:2021 - Insecure Design

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A04-001 | Business logic flaws | Workflow bypass testing | Process integrity maintained |
| A04-002 | Race condition vulnerabilities | Concurrent request testing | Proper locking mechanisms |
| A04-003 | Insecure workflow design | Threat modeling review | Secure by design |
| A04-004 | Missing rate limiting | Load testing | Rate limits enforced |
| A04-005 | Insufficient input validation | Fuzzing testing | All inputs validated |
| A04-006 | Insecure direct references | ID manipulation | Proper authorization checks |
| A04-007 | Missing audit logging | Log review | All critical actions logged |
| A04-008 | Insecure data handling | Data flow analysis | Encryption, sanitization |
| A04-009 | Time-of-check to time-of-use | Race condition testing | Atomic operations |
| A04-010 | Insecure defaults | Configuration review | Secure defaults |

### 5.5 A05:2021 - Security Misconfiguration

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A05-001 | Default credentials | Attempt default passwords | All defaults changed |
| A05-002 | Unnecessary features enabled | Configuration review | Minimal attack surface |
| A05-003 | Directory listing enabled | HTTP request to directories | 403 Forbidden |
| A05-004 | Information disclosure in error messages | Trigger errors | Generic error messages |
| A05-005 | Stack traces exposed to users | Trigger exceptions | No stack traces |
| A05-006 | Debug mode in production | Check response headers | Debug disabled |
| A05-007 | Unprotected files and directories | Dirbust/Gobuster scan | No sensitive exposure |
| A05-008 | Misconfigured cloud storage | S3/Azure bucket scanning | Private buckets |
| A05-009 | Missing security headers | Security headers scan | All headers present |
| A05-010 | Open cloud services | Port scanning | Only required ports open |

**Security Headers Check:**

```bash
#!/bin/bash
# security_headers_check.sh

URL="https://staging.smartdistributionbd.com"

HEADERS=(
    "Strict-Transport-Security"
    "X-Frame-Options"
    "X-Content-Type-Options"
    "X-XSS-Protection"
    "Content-Security-Policy"
    "Referrer-Policy"
    "Permissions-Policy"
)

echo "Checking security headers for $URL..."
for header in "${HEADERS[@]}"; do
    value=$(curl -s -I "$URL" | grep -i "^$header" | head -1)
    if [ -n "$value" ]; then
        echo "✓ $value"
    else
        echo "✗ $header: MISSING"
    fi
done
```

### 5.6 A06:2021 - Vulnerable and Outdated Components

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A06-001 | Outdated Odoo version | Version check | Latest stable version |
| A06-002 | Vulnerable Python packages | Snyk/Safety scan | Zero critical CVEs |
| A06-003 | Vulnerable JavaScript libraries | npm audit, Retire.js | No high severity |
| A06-004 | Unmaintained dependencies | Dependency age check | Active maintenance |
| A06-005 | Known vulnerable components | CVE database check | No known exploits |
| A06-006 | Unpatched operating system | OS vulnerability scan | All patches applied |
| A06-007 | Vulnerable database version | PostgreSQL CVE check | Patched version |
| A06-008 | Deprecated API usage | Code analysis | Modern API usage |
| A06-009 | Unnecessary components | Dependency review | Minimal dependencies |
| A06-010 | Supply chain risks | SBOM analysis | Verified sources |

### 5.7 A07:2021 - Identification and Authentication Failures

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A07-001 | Brute force protection | Automated login attempts | Account lockout |
| A07-002 | Weak password policy | Password attempt tests | Strong passwords enforced |
| A07-003 | Credential stuffing | Automated breached credential tests | Detection and blocking |
| A07-004 | Session fixation | Session ID manipulation | New session on login |
| A07-005 | Missing MFA for privileged accounts | MFA bypass attempts | MFA enforced |
| A07-006 | Insecure password recovery | Password reset flow testing | Secure reset process |
| A07-007 | Plaintext credential transmission | Network traffic analysis | Encrypted transmission |
| A07-008 | Weak session identifiers | Session ID entropy analysis | Cryptographically strong |
| A07-009 | Missing logout functionality | Session persistence testing | Proper invalidation |
| A07-010 | Insecure "remember me" | Cookie analysis | Secure implementation |

### 5.8 A08:2021 - Software and Data Integrity Failures

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A08-001 | CSRF vulnerability | CSRF payload testing | Token validation |
| A08-002 | Insecure deserialization | Pickle/yaml payload testing | Safe deserialization |
| A08-003 | Missing integrity checks | Checksum validation | Signed updates |
| A08-004 | Dependency confusion | Package name squatting check | Verified packages |
| A08-005 | Unsigned commits | Git signature verification | Signed commits |
| A08-006 | Insecure CI/CD | Pipeline security review | Secure build process |
| A08-007 | Auto-update without verification | Update mechanism testing | Signature verification |
| A08-008 | Serialization attacks | Object injection testing | Input validation |
| A08-009 | Race condition in critical operations | Concurrent testing | Atomic operations |
| A08-010 | Time-of-check to time-of-use | TOCTOU testing | Proper synchronization |

**CSRF Test Cases:**

```html
<!-- CSRF Test Payloads -->
<!-- Test 1: Simple POST without token -->
<form action="https://staging.smartdistributionbd.com/web/lc/approve" method="POST">
    <input type="hidden" name="lc_id" value="12345">
    <input type="submit" value="Click here for prize!">
</form>

<!-- Test 2: AJAX request without CSRF token -->
<script>
fetch('https://staging.smartdistributionbd.com/api/lc/approve', {
    method: 'POST',
    credentials: 'include',
    body: JSON.stringify({lc_id: 12345})
});
</script>

<!-- Expected: Request should fail with 403 due to missing CSRF token -->
```

### 5.9 A09:2021 - Security Logging and Monitoring Failures

**Test Checklist:**

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| A09-001 | Missing authentication logging | Login attempt review | All attempts logged |
| A09-002 | Missing authorization failures | Access denied review | Failed access logged |
| A09-003 | Insufficient audit trail | CRUD operation review | All changes logged |
| A09-004 | Missing security event alerts | SIEM rule validation | Real-time alerting |
| A09-005 | Log tampering vulnerability | Log file permission check | Append-only logs |
| A09-006 | Insufficient log retention | Retention policy check | 3-year retention |
| A09-007 | Missing sensitive data access logs | PII access review | Sensitive access logged |
| A09-008 | No monitoring for suspicious activity | Anomaly detection test | Automated detection |
| A09-009 | Logs not backed up securely | Backup verification | Encrypted backups |
| A09-010 | Missing incident response integration | Incident workflow test | Automated ticketing |

### 5.10 A10:2021 - Server-Side Request Forgery (SSRF)

**Test Checklist:**

| Test ID | Test Description | Payload Example | Expected Result |
|---------|-----------------|-----------------|-----------------|
| A10-001 | URL parameter SSRF | `url=http://169.254.169.254/` | Blocked |
| A10-002 | Webhook SSRF | `callback=http://localhost:22` | Blocked |
| A10-003 | File import SSRF | `import_url=file:///etc/passwd` | Blocked |
| A10-004 | Image upload SSRF | `image_url=http://internal.service` | Blocked |
| A10-005 | PDF generation SSRF | `source=http://169.254.169.254/` | Blocked |
| A10-006 | XML external entity | `<!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>` | XXE disabled |
| A10-007 | DNS rebinding | Custom DNS to internal IP | Validation fails |
| A10-008 | Time-based detection bypass | `url=http://[::ffff:169.254.169.254]` | Blocked |
| A10-009 | Redirect-based SSRF | `url=http://bit.ly/internal` | Follow restrictions |
| A10-010 | Cloud metadata access | `url=http://169.254.169.254/latest/meta-data/` | Blocked |

---

## 6. SPECIFIC TEST CASES FOR SMART DISTRIBUTION

### 6.1 LC Amount Tampering

**Risk:** Critical - Financial fraud through unauthorized LC value modification

| Test ID | Test Description | Steps | Expected Result |
|---------|-----------------|-------|-----------------|
| SD-LC-001 | Direct API modification of approved LC | 1. Create LC as Officer<br>2. Approve as Admin<br>3. Attempt PATCH to change amount | 403 Forbidden |
| SD-LC-002 | Hidden field manipulation | 1. Create LC form<br>2. Modify hidden amount field<br>3. Submit | Validation error |
| SD-LC-003 | Database direct update attempt | SQL injection to UPDATE lc_management SET amount=... | Query sanitized |
| SD-LC-004 | Amendment workflow bypass | Direct API call to approve amendment without workflow | 403 Forbidden |
| SD-LC-005 | Concurrent amendment conflicts | Two simultaneous amendments to same LC | Proper locking, one succeeds |

**Test Script:**

```python
class TestLCAmountSecurity(TransactionCase):
    
    def test_approved_lc_modification_prevention(self):
        """SD-LC-001: Prevent modification of approved LC"""
        # Setup
        lc_officer = self.env.ref('smart_distribution.group_sd_lc_officer')
        lc_admin = self.env.ref('smart_distribution.group_sd_lc_admin')
        
        officer = self._create_user([lc_officer])
        admin = self._create_user([lc_admin])
        
        # Create and approve LC
        lc = self.env['lc.management'].with_user(officer).create({
            'name': 'LC-2026-SEC-001',
            'amount': 50000.00,
            'currency_id': self.env.ref('base.USD').id
        })
        lc.with_user(admin).action_approve()
        
        # Attempt modification as officer
        with self.assertRaises(UserError):
            lc.with_user(officer).write({'amount': 60000.00})
        
        self.assertEqual(lc.amount, 50000.00, "LC amount should remain unchanged")
    
    def test_amendment_approval_separation(self):
        """SD-LC-004: Amendment requires proper approval"""
        lc = self._create_test_lc()
        
        # Attempt direct amendment approval without workflow
        amendment = self.env['lc.amendment'].create({
            'lc_id': lc.id,
            'new_amount': 60000.00
        })
        
        # Officer should not be able to approve
        officer = self._create_user([self.env.ref('smart_distribution.group_sd_lc_officer')])
        with self.assertRaises(AccessError):
            amendment.with_user(officer).action_approve()
```

### 6.2 Credit Limit Bypass Attempts

**Risk:** High - Unauthorized credit extension leading to bad debt

| Test ID | Test Description | Attack Vector | Expected Result |
|---------|-----------------|---------------|-----------------|
| SD-CR-001 | Direct sales order creation above limit | API call with modified amount | Validation error |
| SD-CR-002 | Multiple orders to aggregate above limit | Create multiple small orders | Cumulative check enforced |
| SD-CR-003 | Currency conversion manipulation | Manipulate exchange rate in request | Official rates enforced |
| SD-CR-004 | Credit limit field modification | Direct database update attempt | Record rules enforced |
| SD-CR-005 | Approval workflow bypass | Direct status change to confirmed | Workflow enforcement |

### 6.3 VAT Calculation Manipulation

**Risk:** Critical - Tax evasion/fraud through VAT manipulation

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| SD-VAT-001 | Manual VAT rate modification | Attempt to change rate in invoice | Read-only field |
| SD-VAT-002 | VAT base amount tampering | Modify taxable amount calculation | Server-side calculation |
| SD-VAT-003 | Mushak form data manipulation | Direct database update of submitted form | Immutable after submission |
| SD-VAT-004 | Backdated VAT entry | Create entry with past date beyond allowed range | Date validation enforced |
| SD-VAT-005 | VAT adjustment without authorization | Unauthorized adjustment entry | Approval required |

### 6.4 Bank Charge Modification

**Risk:** Medium - Financial loss through unauthorized charge modification

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| SD-BANK-001 | LC bank charge modification | Attempt to modify after LC establishment | Approval workflow |
| SD-BANK-002 | Hidden charge addition | Add charges through API not visible in UI | Validation and audit |
| SD-BANK-003 | Charge allocation manipulation | Modify cost allocation between products | Allocation rules enforced |
| SD-BANK-004 | Foreign exchange rate tampering | Modify exchange rate for charge calculation | Official rates locked |

### 6.5 Exchange Rate Manipulation

**Risk:** Critical - Currency arbitrage and financial fraud

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| SD-FOREX-001 | Manual rate override without permission | Attempt rate change as standard user | Access denied |
| SD-FOREX-002 | Historical rate modification | Change past rate affecting closed transactions | Immutable history |
| SD-FOREX-003 | Rate source manipulation | Inject fake rate from unauthorized source | Validated rate source |
| SD-FOREX-004 | Multi-currency calculation manipulation | Modify calculation mid-transaction | Atomic transaction |

### 6.6 Multi-Company Data Isolation

**Risk:** Critical - Data leakage between companies

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| SD-MC-001 | Cross-company LC access | User from Company A access Company B LC | Access denied |
| SD-MC-002 | Cross-company customer access | Access customer records from other company | Record rules enforced |
| SD-MC-003 | Cross-company report generation | Generate report including other company data | Company filter enforced |
| SD-MC-004 | Cross-company API access | API call with spoofed company ID | Validation fails |
| SD-MC-005 | Cross-company search results | Global search reveals other company data | Scoped to user company |

**Test Script:**

```python
class TestMultiCompanyIsolation(TransactionCase):
    
    def test_cross_company_lc_access_denied(self):
        """SD-MC-001: Cross-company LC access prevention"""
        # Setup two companies
        company_a = self.env['res.company'].create({'name': 'Company A'})
        company_b = self.env['res.company'].create({'name': 'Company B'})
        
        # Create LC in Company A
        lc_a = self.env['lc.management'].create({
            'name': 'LC-COMPANY-A-001',
            'company_id': company_a.id,
            'amount': 100000.00
        })
        
        # Create user in Company B
        user_b = self._create_user(
            groups=[self.env.ref('smart_distribution.group_sd_lc_officer')],
            company_id=company_b.id,
            company_ids=[company_b.id]
        )
        
        # Attempt to access LC from Company A
        with self.assertRaises(AccessError):
            lc_a.with_user(user_b).read(['name', 'amount'])
        
        # Verify search also filters correctly
        found_lcs = self.env['lc.management'].with_user(user_b).search([
            ('name', '=', 'LC-COMPANY-A-001')
        ])
        self.assertEqual(len(found_lcs), 0, "Cross-company search should return no results")
```

### 6.7 Audit Log Tampering

**Risk:** Critical - Undetected fraud through audit trail manipulation

| Test ID | Test Description | Test Method | Expected Result |
|---------|-----------------|-------------|-----------------|
| SD-AUDIT-001 | Direct audit log deletion | Attempt DELETE on audit log table | Access denied |
| SD-AUDIT-002 | Audit log modification | Attempt UPDATE on audit records | Immutable logs |
| SD-AUDIT-003 | Log injection attack | Inject fake log entries | Input validation |
| SD-AUDIT-004 | Log flooding DoS | Generate massive log volume | Rate limiting |
| SD-AUDIT-005 | Log truncation attack | Attempt to truncate log tables | Backup and integrity checks |
| SD-AUDIT-006 | Bypass audit logging | Perform action without triggering log | All actions logged |

---

## 7. SECURITY TESTING TOOLS

### 7.1 Tool Inventory

| Category | Tool | Purpose | Usage Phase |
|----------|------|---------|-------------|
| **DAST** | OWASP ZAP | Automated vulnerability scanning | Continuous |
| **DAST** | Burp Suite Professional | Manual and automated web testing | Penetration Testing |
| **Network** | Nmap | Port scanning, service enumeration | Reconnaissance |
| **Network** | Nessus | Vulnerability scanning | Weekly |
| **Injection** | SQLmap | SQL injection detection | Penetration Testing |
| **Web** | Nikto | Web server vulnerability scanner | Weekly |
| **SAST** | Bandit | Python security linter | CI/CD |
| **SCA** | Safety | Python dependency vulnerability check | CI/CD |
| **SCA** | Snyk | Dependency vulnerability management | Continuous |
| **SSL/TLS** | TestSSL.sh | SSL/TLS configuration analysis | Deployment |
| **SSL/TLS** | SSL Labs | Web-based SSL testing | Deployment |
| **Secrets** | GitLeaks | Secret detection in code | CI/CD |
| **Secrets** | TruffleHog | Entropy-based secret detection | CI/CD |

### 7.2 OWASP ZAP Configuration

```yaml
# zap_automation_framework.yaml
env:
  contexts:
    - name: SmartDistributionERP
      urls:
        - "https://staging.smartdistributionbd.com"
      authentication:
        method: form
        parameters:
          loginPagePath: /web/login
          loginRequestBody: "login={%username%}&password={%password%}"
        verification:
          method: response
          loggedInRegex: "\\QLogout\\E"
      users:
        - name: admin
          credentials:
            username: admin@smartdistributionbd.com
            password: "${ADMIN_PASSWORD}"
        - name: standard_user
          credentials:
            username: user@smartdistributionbd.com
            password: "${USER_PASSWORD}"

jobs:
  - type: spider
    parameters:
      maxDuration: 60
      maxDepth: 10
    tests:
      - name: At least 100 URLs found
        type: stats
        statistic: automation.spider.urls.added
        operator: ">="
        value: 100
        
  - type: spiderAjax
    parameters:
      maxDuration: 30
      browserId: firefox-headless
      
  - type: activeScan
    parameters:
      maxDuration: 120
      policy: "Default Policy"
    policyDefinition:
      defaultStrength: "HIGH"
      defaultThreshold: "MEDIUM"
      
  - type: report
    parameters:
      template: traditional-html
      reportDir: /zap/reports
      reportFile: smart-distribution-security-report
```

### 7.3 Burp Suite Test Configuration

**Burp Project Configuration:**

```json
{
  "project": {
    "name": "Smart_Distribution_ERP_Penetration_Test",
    "scope": {
      "include": [
        "https://staging.smartdistributionbd.com/*"
      ],
      "exclude": [
        "*.css",
        "*.js",
        "*.png",
        "*.jpg",
        "*.gif",
        "*.woff*"
      ]
    },
    "scan_configurations": [
      {
        "name": "Crawl and Audit",
        "crawl": {
          "max_depth": 10,
          "max_children": 2000,
          "max_duration": 60
        },
        "audit": {
          "scan_type": "all_checks",
          "audit_optimization": "thorough"
        }
      }
    ],
    "authentication": {
      "type": "form_based",
      "login_url": "https://staging.smartdistributionbd.com/web/login",
      "username_field": "login",
      "password_field": "password",
      "check_url": "https://staging.smartdistributionbd.com/web",
      "check_pattern": "Logout"
    }
  }
}
```

### 7.4 CI/CD Security Scanning

**GitHub Actions Security Workflow:**

```yaml
# .github/workflows/security-scan.yml
name: Security Scan

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]
  schedule:
    - cron: '0 0 * * 1'  # Weekly on Monday

jobs:
  sast:
    name: Static Application Security Testing
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Bandit
        uses: PyCQA/bandit@main
        with:
          args: "-r ./addons -f json -o bandit-report.json || true"
      
      - name: Upload Bandit Report
        uses: actions/upload-artifact@v4
        with:
          name: bandit-report
          path: bandit-report.json

  dependency_check:
    name: Dependency Vulnerability Scan
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Safety Check
        run: |
          pip install safety
          safety check -r requirements.txt --json --output safety-report.json || true
      
      - name: Snyk Scan
        uses: snyk/actions/python@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
        with:
          args: --severity-threshold=high

  secrets_detection:
    name: Secrets Detection
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      
      - name: Run GitLeaks
        uses: zricethezav/gitleaks-action@master
        with:
          config-path: .gitleaks.toml

  zap_scan:
    name: OWASP ZAP Scan
    runs-on: ubuntu-latest
    needs: [deploy_to_staging]
    steps:
      - name: ZAP Full Scan
        uses: zaproxy/action-full-scan@v0.10.0
        with:
          target: 'https://staging.smartdistributionbd.com'
          rules_file_name: '.zap/rules.tsv'
          cmd_options: '-a'
```

---

## 8. SECURITY TEST DELIVERABLES

### 8.1 Vulnerability Assessment Report Template

```markdown
# VULNERABILITY ASSESSMENT REPORT
## Smart Distribution ERP Implementation

**Report Information**
| Attribute | Details |
|-----------|---------|
| Report ID | VA-YYYY-MM-DD-NNN |
| Assessment Date | [Start Date] - [End Date] |
| Target System | staging.smartdistributionbd.com |
| Scope | Web Application, API, Database |
| Tester | [Name] |
| Classification | Confidential |

### Executive Summary

[High-level summary of findings, risk ratings, and recommendations]

### Findings Summary

| Severity | Count | Status |
|----------|-------|--------|
| Critical | 0 | N/A |
| High | 2 | Open |
| Medium | 5 | 3 Open, 2 Closed |
| Low | 12 | 8 Open, 4 Closed |
| Informational | 8 | All Open |

### Detailed Findings

#### Finding VA-001: [Vulnerability Title]

**Severity:** High
**CVSS Score:** 7.5
**Status:** Open

**Description:**
[Detailed description of the vulnerability]

**Evidence:**
```
[Screenshots, logs, proof of concept]
```

**Impact:**
[Business impact description]

**Remediation:**
[Step-by-step remediation instructions]

**References:**
- CWE-XXX: [Link]
- OWASP: [Link]

---

### Remediation Timeline

| Finding | Severity | Target Date | Owner |
|---------|----------|-------------|-------|
| VA-001 | High | 2026-03-15 | Security Team |
| VA-002 | Medium | 2026-03-20 | Development Team |

### Appendices

- Appendix A: Scan Results
- Appendix B: Tool Outputs
- Appendix C: Test Evidence
```

### 8.2 Penetration Test Report Template

```markdown
# PENETRATION TEST REPORT
## Smart Distribution ERP Implementation

**Report Information**
| Attribute | Details |
|-----------|---------|
| Engagement ID | PT-2026-XXX |
| Test Type | Black Box / Gray Box / White Box |
| Start Date | |
| End Date | |
| Testers | |

### Executive Summary

**Overall Security Posture:** [Strong/Moderate/Weak]
**Risk Rating:** [Critical/High/Medium/Low]

**Key Findings:**
1. [Critical finding]
2. [High finding]
3. [Medium finding]

### Scope

**In-Scope:**
- Web Application: https://staging.smartdistributionbd.com
- API Endpoints: /api/v1/*
- Network: 203.0.113.0/24

**Out-of-Scope:**
- Physical security
- Third-party infrastructure
- Social engineering

### Methodology

[Description of testing methodology, tools used, test cases executed]

### Attack Narrative

[Detailed description of successful attack paths]

### Findings

[Detailed findings with exploit steps, evidence, and recommendations]

### Remediation Priority Matrix

| Priority | Finding | Effort | Risk Reduction |
|----------|---------|--------|----------------|
| P1 | [Critical finding] | High | Critical |
| P2 | [High finding] | Medium | High |

### Conclusion

[Summary of security posture and recommendations]
```

### 8.3 Remediation Plan Template

```markdown
# SECURITY REMEDIATION PLAN
## [Vulnerability Title]

**Remediation ID:** REM-2026-XXX
**Related Finding:** VA-2026-XXX
**Severity:** Critical/High/Medium/Low
**Assigned To:** [Team/Individual]
**Target Date:** YYYY-MM-DD

### Vulnerability Summary

[Description of vulnerability]

### Root Cause Analysis

[Technical analysis of why the vulnerability exists]

### Remediation Steps

1. [Step 1]
2. [Step 2]
3. [Step 3]

### Code Changes

```python
# Before (Vulnerable)
[Code snippet]

# After (Remediated)
[Code snippet]
```

### Testing

- [ ] Unit tests updated
- [ ] Integration tests pass
- [ ] Security regression test passes
- [ ] Code review completed

### Verification

[Evidence that remediation is effective]

### Sign-off

| Role | Name | Date | Signature |
|------|------|------|-----------|
| Developer | | | |
| Security Reviewer | | | |
| QA Tester | | | |
```

### 8.4 Re-test Results Template

```markdown
# SECURITY RE-TEST RESULTS

**Re-test ID:** RT-2026-XXX
**Original Finding:** VA-2026-XXX
**Re-test Date:** YYYY-MM-DD
**Tester:** [Name]

### Original Finding Summary

[Reference to original vulnerability]

### Remediation Implemented

[Description of fix applied]

### Re-test Methodology

[Steps taken to verify fix]

### Results

| Test Case | Result | Evidence |
|-----------|--------|----------|
| Original exploit attempt | [Pass/Fail] | |
| Variant exploit 1 | [Pass/Fail] | |
| Regression test | [Pass/Fail] | |

### Conclusion

- [ ] Vulnerability remediated
- [ ] Partial remediation - see notes
- [ ] Not remediated - reassign

**Notes:**
[Additional observations]
```

---

## 9. SECURITY SIGN-OFF CRITERIA

### 9.1 Vulnerability Acceptance Criteria

| Severity | Go-Live Criteria | Exception Process |
|----------|------------------|-------------------|
| **Critical (CVSS 9.0-10.0)** | Zero open vulnerabilities | Managing Director approval required |
| **High (CVSS 7.0-8.9)** | Zero open vulnerabilities | Managing Director + Security Lead approval |
| **Medium (CVSS 4.0-6.9)** | Maximum 3 with documented remediation plan | Project Manager approval |
| **Low (CVSS 0.1-3.9)** | Documented and risk-accepted | QA Lead approval |

### 9.2 Security Testing Completion Checklist

| ID | Checkpoint | Status | Sign-off |
|----|-----------|--------|----------|
| SEC-COMP-001 | All OWASP Top 10 tests executed | [ ] | |
| SEC-COMP-002 | Zero critical vulnerabilities | [ ] | |
| SEC-COMP-003 | All high vulnerabilities remediated | [ ] | |
| SEC-COMP-004 | Medium vulnerabilities have remediation plans | [ ] | |
| SEC-COMP-005 | SAST scan clean (Bandit) | [ ] | |
| SEC-COMP-006 | Dependency scan clean (Snyk) | [ ] | |
| SEC-COMP-007 | SSL/TLS A+ rating achieved | [ ] | |
| SEC-COMP-008 | Penetration testing completed | [ ] | |
| SEC-COMP-009 | Security headers properly configured | [ ] | |
| SEC-COMP-010 | Authentication mechanisms validated | [ ] | |
| SEC-COMP-011 | Authorization controls tested | [ ] | |
| SEC-COMP-012 | Session management secured | [ ] | |
| SEC-COMP-013 | CSRF protection validated | [ ] | |
| SEC-COMP-014 | Input validation tested | [ ] | |
| SEC-COMP-015 | Audit logging operational | [ ] | |
| SEC-COMP-016 | Encryption at rest verified | [ ] | |
| SEC-COMP-017 | Encryption in transit verified | [ ] | |
| SEC-COMP-018 | Backup encryption verified | [ ] | |
| SEC-COMP-019 | Smart Distribution specific tests passed | [ ] | |
| SEC-COMP-020 | Incident response plan tested | [ ] | |

### 9.3 Security Certification Requirements

| Certification | Required | Validation Method | Timeline |
|---------------|----------|-------------------|----------|
| **ISO 27001** | Future consideration | Gap analysis | Post go-live |
| **SOC 2 Type II** | Optional | Audit readiness assessment | Year 2 |
| **Bangladesh Bank Compliance** | Required | Self-assessment + external review | Pre go-live |
| **PCI DSS** | If card payments enabled | QSA assessment | Before card processing |

### 9.4 Security Sign-off Authority

| Role | Sign-off Authority | Responsibilities |
|------|-------------------|------------------|
| **Managing Director** | Critical/High vulnerability exceptions | Business risk acceptance |
| **Security Lead** | Security architecture, penetration test results | Technical security validation |
| **QA Lead** | Test completion, low-risk acceptance | Testing quality assurance |
| **Technical Lead** | Implementation correctness | Technical implementation review |
| **Compliance Officer** | Regulatory compliance | Bangladesh regulations compliance |

### 9.5 Final Security Sign-off Document

```markdown
# SECURITY SIGN-OFF CERTIFICATE
## Smart Distribution ERP Implementation

**Project:** Smart Distribution UniERP Ver 19.00
**Date:** ___________
**Version:** 1.0

### Certification Statement

I certify that the Smart Distribution ERP system has undergone comprehensive security testing as defined in TEST-006 Security Testing Plan, and meets the following criteria:

- [ ] All OWASP Top 10 security risks have been assessed
- [ ] Zero critical vulnerabilities remain open
- [ ] Zero high vulnerabilities remain open
- [ ] All medium vulnerabilities have documented remediation plans
- [ ] Security testing has been completed per the approved test plan
- [ ] All security configurations are properly implemented
- [ ] Audit logging and monitoring are operational
- [ ] Incident response procedures are in place and tested

### Approved Exceptions

| ID | Exception | Risk Accepted By | Date |
|----|-----------|------------------|------|
| | None | N/A | N/A |

### Signatures

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Security Lead | | | |
| QA Lead | | | |
| Technical Lead | | | |
| Managing Director | | | |

### Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | | | Initial sign-off |
```

---

## 10. SECURITY CONFIGURATION EXAMPLES

### 10.1 Odoo Security Configuration

**odoo.conf Security Hardening:**

```ini
; /etc/odoo/odoo.conf - Security Hardened Configuration
[options]
; ============================================
; SECURITY CONFIGURATION
; ============================================

; Admin password (change immediately after installation)
admin_passwd = $pbkdf2-sha512$600000$...

; Disable database manager in production
list_db = False

; Enable proxy mode when behind Nginx
proxy_mode = True

; ============================================
; SESSION SECURITY
; ============================================

; Secure cookie settings
session_cookie_secure = True
session_cookie_httponly = True
session_cookie_samesite = Strict

; Session timeout (30 minutes)
session_timeout = 1800

; Maximum concurrent sessions per user
max_session_per_user = 3

; ============================================
; DATABASE SECURITY
; ============================================

; Require SSL for database connections
db_sslmode = require

; Database connection pooling
db_maxconn = 64

; ============================================
; LOGGING AND AUDIT
; ============================================

; Enable database logging
log_db = True
log_db_level = warning

; Log level
log_level = info

; Log handler configuration
log_handler = [':INFO'], 'werkzeug:WARNING', 'odoo.api:DEBUG'

; ============================================
; PERFORMANCE AND SECURITY
; ============================================

; Limit number of workers (prevent DoS)
workers = 4
max_cron_threads = 2

; Request timeout (prevent slowloris)
limit_time_cpu = 60
limit_time_real = 120

; Memory limits
limit_memory_hard = 4294967296
limit_memory_soft = 2147483648

; ============================================
; SECURITY HEADERS (via Nginx)
; ============================================
; Note: Security headers are configured in Nginx
```

### 10.2 Nginx Security Configuration

**/etc/nginx/sites-available/smart-distribution-erp:**

```nginx
# Upstream Odoo server
upstream odoo {
    server 127.0.0.1:8069;
}

upstream odoochat {
    server 127.0.0.1:8072;
}

# HTTP to HTTPS redirect
server {
    listen 80;
    server_name erp.smartdistributionbd.com;
    return 301 https://$server_name$request_uri;
}

# HTTPS server
server {
    listen 443 ssl http2;
    server_name erp.smartdistributionbd.com;
    
    # ============================================
    # SSL/TLS CONFIGURATION
    # ============================================
    
    ssl_certificate /etc/letsencrypt/live/erp.smartdistributionbd.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/erp.smartdistributionbd.com/privkey.pem;
    
    # TLS 1.3 only
    ssl_protocols TLSv1.3;
    ssl_prefer_server_ciphers off;
    
    # TLS 1.3 cipher suites
    ssl_ciphers TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256;
    
    # Session configuration
    ssl_session_cache shared:SSL:50m;
    ssl_session_timeout 1d;
    ssl_session_tickets off;
    
    # OCSP Stapling
    ssl_stapling on;
    ssl_stapling_verify on;
    ssl_trusted_certificate /etc/letsencrypt/live/erp.smartdistributionbd.com/chain.pem;
    resolver 8.8.8.8 8.8.4.4 valid=300s;
    resolver_timeout 5s;
    
    # ============================================
    # SECURITY HEADERS
    # ============================================
    
    # HSTS (HTTP Strict Transport Security)
    add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
    
    # Clickjacking protection
    add_header X-Frame-Options "SAMEORIGIN" always;
    
    # MIME type sniffing protection
    add_header X-Content-Type-Options "nosniff" always;
    
    # XSS protection
    add_header X-XSS-Protection "1; mode=block" always;
    
    # Referrer policy
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    
    # Content Security Policy
    add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; frame-ancestors 'self'; base-uri 'self'; form-action 'self';" always;
    
    # Permissions policy
    add_header Permissions-Policy "geolocation=(self), microphone=(), camera=(self), payment=()" always;
    
    # ============================================
    # RATE LIMITING AND DDoS PROTECTION
    # ============================================
    
    # Connection and request limiting
    limit_conn_zone $binary_remote_addr zone=addr:10m;
    limit_conn addr 10;
    
    # Rate limiting for API
    limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
    limit_req_zone $binary_remote_addr zone=login:10m rate=1r/s;
    
    # ============================================
    # PROXY CONFIGURATION
    # ============================================
    
    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Real-IP $remote_addr;
    
    # ============================================
    # LOCATION CONFIGURATION
    # ============================================
    
    # Block access to sensitive files
    location ~ /\. {
        deny all;
        access_log off;
        log_not_found off;
    }
    
    location ~ \.(py|pyc|pyo|log|git|svn|htaccess|htpasswd)$ {
        deny all;
        access_log off;
        log_not_found off;
    }
    
    # Block access to Odoo database manager (defense in depth)
    location /web/database {
        deny all;
        return 403;
    }
    
    # Long polling for chat
    location /longpolling {
        proxy_pass http://odoochat;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
    
    # Rate limit login attempts
    location /web/login {
        limit_req zone=login burst=5 nodelay;
        proxy_pass http://odoo;
        proxy_redirect off;
    }
    
    # Rate limit API
    location /api {
        limit_req zone=api burst=20 nodelay;
        proxy_pass http://odoo;
        proxy_redirect off;
    }
    
    # Main application
    location / {
        proxy_pass http://odoo;
        proxy_redirect off;
    }
    
    # Static files (cache and security)
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        proxy_pass http://odoo;
        proxy_cache_valid 200 1d;
        proxy_buffering on;
        expires 1d;
        add_header Cache-Control "public, immutable";
    }
}
```

### 10.3 PostgreSQL Security Configuration

**/etc/postgresql/15/main/pg_hba.conf:**

```
# PostgreSQL Client Authentication Configuration
# TYPE  DATABASE        USER            ADDRESS                 METHOD

# Local connections
local   all             postgres                                peer
local   smart_distribution odoo                                 scram-sha-256

# IPv4 local connections:
host    smart_distribution odoo           127.0.0.1/32            scram-sha-256
hostssl smart_distribution odoo           0.0.0.0/0               scram-sha-256

# IPv6 local connections:
host    smart_distribution odoo           ::1/128                 scram-sha-256

# Replication connections (if using streaming replication)
hostssl replication     replicator      10.0.0.0/8              scram-sha-256

# Deny all other connections
host    all             all             0.0.0.0/0               reject
host    all             all             ::/0                    reject
```

**/etc/postgresql/15/main/postgresql.conf:**

```ini
# PostgreSQL Security Configuration

# Connection Settings
listen_addresses = 'localhost,10.0.0.10'
max_connections = 200
superuser_reserved_connections = 3
ssl = on
ssl_cert_file = '/etc/ssl/certs/server.crt'
ssl_key_file = '/etc/ssl/private/server.key'
ssl_ca_file = '/etc/ssl/certs/ca.crt'
ssl_crl_file = ''

# Logging - Security
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%Y-%m-%d_%H%M%S.log'
log_rotation_age = 1d
log_rotation_size = 100MB
log_min_messages = warning
log_min_error_statement = error
log_connections = on
log_disconnections = on
log_duration = on
log_line_prefix = '%t [%p]: [%l-1] user=%u,db=%d,app=%a,client=%h '
log_statement = 'mod'  # Log DDL and modifying statements
log_checkpoints = on
log_lock_waits = on

# Security Settings
password_encryption = scram-sha-256
shared_preload_libraries = 'pgaudit'

# Audit Logging (pgaudit)
pgaudit.log = 'write,ddl'
pgaudit.log_catalog = off
pgaudit.log_parameter = on
pgaudit.log_relation = on
pgaudit.log_statement_once = off

# Query Execution Limits (prevent DoS)
statement_timeout = 30s
lock_timeout = 10s
idle_in_transaction_session_timeout = 10min
```

### 10.4 Fail2ban Configuration

**/etc/fail2ban/jail.local:**

```ini
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 5
backend = auto

[sshd]
enabled = true
port = ssh
filter = sshd
logpath = /var/log/auth.log
maxretry = 3

[odoo]
enabled = true
port = http,https,8069
filter = odoo
logpath = /var/log/odoo/odoo-server.log
maxretry = 5
findtime = 300
bantime = 3600

[nginx-limit-req]
enabled = true
port = http,https
filter = nginx-limit-req
logpath = /var/log/nginx/error.log
maxretry = 10
findtime = 60
bantime = 7200
```

**/etc/fail2ban/filter.d/odoo.conf:**

```ini
[Definition]
failregex = ^.* werkzeug:.*"POST /web/login HTTP/1.1" 200.*$
            ^.* odoo.addons.base.models.res_users:.*Login failed.*$
            ^.* odoo.http:.*AuthenticationError.*$
ignoreregex = 
```

---

## 11. APPENDICES

### Appendix A: Test Case ID Convention

**Format:** `SEC-[CATEGORY]-[NNN]`

| Category Code | Description |
|---------------|-------------|
| OWASP | OWASP Top 10 specific tests |
| AUTH | Authentication tests |
| AUTHZ | Authorization tests |
| SD | Smart Distribution specific tests |
| API | API security tests |
| DATA | Data protection tests |
| NET | Network security tests |

**Examples:**
- `SEC-OWASP-A01-001`: OWASP A01 Broken Access Control test 1
- `SEC-SD-LC-001`: Smart Distribution LC security test 1
- `SEC-API-001`: API security test 1

### Appendix B: Security Testing Schedule

| Phase | Activity | Duration | Timing |
|-------|----------|----------|--------|
| Development | SAST scanning | Continuous | Every commit |
| Development | Dependency scanning | Continuous | Daily |
| Development | Secret detection | Continuous | Every commit |
| Week 16 | Initial vulnerability assessment | 3 days | After system testing |
| Week 17 | Penetration testing | 5 days | External firm |
| Week 18 | Remediation | 5 days | Internal team |
| Week 19 | Re-testing | 3 days | QA + Security |
| Week 20 | Final security sign-off | 1 day | Management |
| Post Go-Live | Quarterly penetration test | 5 days | Every 3 months |
| Post Go-Live | Weekly vulnerability scan | 1 day | Automated |

### Appendix C: Security Testing Tools Quick Reference

```bash
# OWASP ZAP baseline scan
docker run -t owasp/zap2docker-stable zap-baseline.py \
  -t https://staging.smartdistributionbd.com

# Nmap port scan
nmap -sV -sC -O --top-ports 1000 staging.smartdistributionbd.com

# SQLmap injection test
sqlmap -u "https://staging.smartdistributionbd.com/web/login" \
  --data="login=test&password=test" --batch

# SSL/TLS scan
testssl.sh https://staging.smartdistributionbd.com

# Bandit Python security scan
bandit -r ./addons -f html -o bandit-report.html

# Safety dependency check
safety check -r requirements.txt --json

# Nikto web scan
nikto -h https://staging.smartdistributionbd.com

# GitLeaks secret scan
gitleaks detect --source . --verbose
```

### Appendix D: Emergency Contacts

| Role | Name | Phone | Email | Escalation |
|------|------|-------|-------|------------|
| Security Lead | | | | |
| QA Lead | | | | |
| Technical Lead | | | | |
| Project Manager | | | | |
| Managing Director | | | | |

### Appendix E: Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | February 03, 2026 | Lead Security Architect | Initial release |

---

*End of Document - TEST-006 Security Testing Plan and Checklist*
