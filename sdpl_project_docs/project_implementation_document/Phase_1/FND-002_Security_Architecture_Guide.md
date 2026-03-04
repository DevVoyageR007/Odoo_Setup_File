# SECURITY ARCHITECTURE AND IMPLEMENTATION GUIDE
## Smart Distribution ERP Implementation
### FND-002 | Phase 1: Foundation Documents

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | FND-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Security Architect |
| Date | February 03, 2026 |
| Reviewed By | Technical Lead, Project Manager |
| Approved By | Managing Director, Smart Distribution (Pvt.) Ltd |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Security Overview and Principles](#2-security-overview-and-principles)
3. [Authentication Mechanisms](#3-authentication-mechanisms)
4. [Authorization and Access Control](#4-authorization-and-access-control)
5. [Data Protection](#5-data-protection)
6. [API Security](#6-api-security)
7. [Security Audit Logging](#7-security-audit-logging)
8. [Penetration Testing Procedures](#8-penetration-testing-procedures)
9. [Security Incident Response Plan](#9-security-incident-response-plan)
10. [Compliance Framework](#10-compliance-framework)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Security Vision

Smart Distribution ERP implements a **Zero-Trust Security Architecture** that assumes no user, device, or network is inherently trustworthy. Every access request must be verified, authenticated, and authorized before granting access to critical business data. This approach is essential for protecting sensitive FMCG business operations including Letter of Credit (LC) management, financial transactions, customer data, and inventory information.

**Core Security Tenets:**
- **Never Trust, Always Verify:** Every access request is authenticated and authorized
- **Assume Breach:** Security controls designed assuming perimeter defenses may fail
- **Least Privilege Access:** Users receive minimum necessary permissions
- **Continuous Monitoring:** Real-time detection and response to security events

### 1.2 Threat Landscape

**Industry-Specific Threats for FMCG/Import Businesses in Bangladesh:**

| Threat Category | Description | Risk Level |
|-----------------|-------------|------------|
| **Financial Fraud** | Unauthorized LC modifications, fake payment approvals, invoice tampering | Critical |
| **Data Breach** | Customer PII exposure, vendor pricing leaks, competitor intelligence theft | High |
| **Insider Threats** | Disgruntled employees, privileged abuse, data exfiltration | High |
| **Ransomware** | Encryption of critical business data disrupting operations | Critical |
| **Supply Chain Attacks** | Compromised third-party integrations, vendor system exploitation | Medium |
| **Regulatory Non-Compliance** | VAT Act violations, Banking regulation breaches, Data Protection failures | High |
| **Credential Theft** | Password attacks, session hijacking, phishing campaigns | High |
| **API Abuse** | Unauthorized data scraping, rate limit violations, injection attacks | Medium |

### 1.3 Security Objectives

**CIA Triad Implementation:**

**Confidentiality:**
- Ensure only authorized personnel access sensitive LC and financial data
- Protect customer PII per Bangladesh Data Protection Act requirements
- Secure multi-currency transaction records (USD, EUR, BDT)

**Integrity:**
- Guarantee accuracy of import cost calculations and landed costs
- Maintain audit trail for all inventory movements
- Prevent unauthorized modification of VAT/AIT challan records

**Availability:**
- Ensure 99.5% system uptime for critical business operations
- Implement disaster recovery with 4-hour RTO (Recovery Time Objective)
- Maintain redundant database backups with 1-hour RPO (Recovery Point Objective)

---

## 2. SECURITY OVERVIEW AND PRINCIPLES

### 2.1 Defense in Depth

Smart Distribution ERP implements a multi-layered security architecture where each layer provides independent protection:

```
┌─────────────────────────────────────────────────────────────────┐
│ Layer 7: Application Security (Odoo, Custom Modules)           │
│ ├─ Input validation, Output encoding                           │
│ ├─ Session management, CSRF protection                         │
│ └─ Secure coding practices                                     │
├─────────────────────────────────────────────────────────────────┤
│ Layer 6: Database Security (PostgreSQL)                        │
│ ├─ Encryption at rest (TDE)                                    │
│ ├─ Row-level security                                          │
│ └─ Secure connection (SSL)                                     │
├─────────────────────────────────────────────────────────────────┤
│ Layer 5: API Security (XML-RPC, JSON-RPC, REST)                │
│ ├─ Authentication (OAuth 2.0, API Keys)                        │
│ ├─ Rate limiting                                               │
│ └─ Input validation                                            │
├─────────────────────────────────────────────────────────────────┤
│ Layer 4: Host Security (Ubuntu Server)                         │
│ ├─ OS hardening, Security patches                              │
│ ├─ File permissions, SELinux/AppArmor                          │
│ └─ Intrusion detection (Fail2ban)                              │
├─────────────────────────────────────────────────────────────────┤
│ Layer 3: Network Security                                      │
│ ├─ Firewall (UFW/iptables)                                     │
│ ├─ VPN access for remote users                                 │
│ └─ Network segmentation                                        │
├─────────────────────────────────────────────────────────────────┤
│ Layer 2: Transport Security                                    │
│ ├─ TLS 1.3 encryption                                          │
│ ├─ Certificate pinning                                         │
│ └─ HSTS implementation                                         │
├─────────────────────────────────────────────────────────────────┤
│ Layer 1: Physical Security                                     │
│ ├─ Data center security (AWS/DigitalOcean)                     │
│ ├─ Access controls, Environmental controls                     │
│ └─ Hardware security modules (HSM)                             │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Principle of Least Privilege (PoLP)

Every user, system component, and process receives only the minimum permissions necessary to perform their authorized functions:

**Implementation Strategy:**
1. **Default Deny:** All access is denied by default
2. **Explicit Allow:** Permissions granted explicitly based on job function
3. **Regular Review:** Quarterly access review and recertification
4. **Just-in-Time Access:** Temporary elevation for privileged operations
5. **Automatic Revocation:** Access removed upon role change or termination

### 2.3 Security by Design

Security requirements are integrated throughout the system development lifecycle:

**Requirements Phase:**
- Security requirements defined alongside functional requirements
- Threat modeling for all custom modules (LC, Landing Cost, Credit Control)

**Design Phase:**
- Secure architecture patterns selected
- Privacy impact assessments conducted

**Development Phase:**
- Secure coding standards enforced (OWASP Top 10 compliance)
- Static Application Security Testing (SAST) integrated

**Testing Phase:**
- Dynamic Application Security Testing (DAST)
- Penetration testing before production deployment

**Deployment Phase:**
- Security hardening checklists
- Configuration validation

**Operations Phase:**
- Continuous security monitoring
- Regular vulnerability assessments

### 2.4 Security Principles

**12 Core Security Principles:**

| Principle | Description | Implementation |
|-----------|-------------|----------------|
| **1. Zero Trust** | No implicit trust based on location or identity | All requests verified regardless of source |
| **2. Least Privilege** | Minimum necessary access | RBAC with granular permissions |
| **3. Defense in Depth** | Multiple security layers | 7-layer security architecture |
| **4. Fail Secure** | Systems fail to secure state | Deny access on authentication failure |
| **5. Separation of Duties** | Critical actions require multiple users | LC approval, Journal entry posting |
| **6. Complete Mediation** | Every access checked | No caching of authorization decisions |
| **7. Open Design** | Security not dependent on secrecy | Open-source Odoo with secure configuration |
| **8. Psychological Acceptability** | Security measures must be usable | Single sign-on, intuitive workflows |
| **9. Weakest Link** | Security only as strong as weakest point | All components equally hardened |
| **10. Compartmentalization** | Isolate security domains | Multi-company ready architecture |
| **11. Defense in Breadth** | Multiple types of controls | Technical + Administrative + Physical |
| **12. Continuous Improvement** | Security evolves with threats | Regular assessments and updates |

---

## 3. AUTHENTICATION MECHANISMS

### 3.1 Odoo Native Authentication

Odoo 19 Community Edition provides robust native authentication with extensible architecture:

**Authentication Flow:**
```
User Request → Nginx Reverse Proxy → Odoo Web Server → 
Authentication Check → Database Verification → Session Creation → 
Response with Session Cookie
```

**Native Authentication Components:**

```python
# Odoo Authentication Controller (simplified)
class Home(http.Controller):
    @http.route('/web/login', type='http', auth="none")
    def web_login(self, redirect=None, **kw):
        # CSRF token validation
        # Credential verification against res.users
        # Session creation and cookie setting
        # Redirect to original destination
```

**Password Hashing:**
- Algorithm: PBKDF2 with SHA-512
- Iterations: 100,000+ (configurable)
- Salt: Per-user random 16-byte salt
- Storage: `password_crypt` field in res.users

### 3.2 Password Policies

**Mandatory Password Requirements:**

| Requirement | Specification | Implementation |
|-------------|---------------|----------------|
| Minimum Length | 8 characters | Odoo `password_length` parameter |
| Character Types | Uppercase, Lowercase, Numbers, Special | Custom validation module |
| Password History | Last 12 passwords prevented | Custom password history table |
| Maximum Age | 90 days | Automated password expiry notification |
| Account Lockout | 5 failed attempts = 15-minute lockout | Fail2ban integration |
| Password Complexity Score | Minimum 3/4 strength categories | zxcvbn library integration |

**Password Policy Configuration:**

```xml
<!-- data/auth_password_policy_data.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="password_policy_smart_distribution" model="auth.password.policy">
        <field name="name">Smart Distribution Standard Policy</field>
        <field name="min_length">8</field>
        <field name="min_uppercase">1</field>
        <field name="min_lowercase">1</field>
        <field name="min_digits">1</field>
        <field name="min_special">1</field>
        <field name="special_characters">!@#$%^&*()_+-=[]{}|;:,.<>?</field>
        <field name="password_history">12</field>
        <field name="max_age_days">90</field>
        <field name="lockout_attempts">5</field>
        <field name="lockout_duration_minutes">15</field>
    </record>
</odoo>
```

### 3.3 Two-Factor Authentication (2FA)

**2FA Implementation for Administrator Users:**

All users with administrative privileges (System Administrators, LC Administrators, Finance Directors) must use 2FA.

**2FA Methods Supported:**
1. **TOTP (Time-based One-Time Password):** Google Authenticator, Authy, Microsoft Authenticator
2. **SMS OTP:** Bangladesh mobile numbers (+880)
3. **Hardware Tokens:** YubiKey (optional for high-security roles)

### 3.4 Session Management

**Session Security Configuration:**

| Parameter | Value | Purpose |
|-----------|-------|---------|
| Session Cookie | `HttpOnly`, `Secure`, `SameSite=Strict` | Prevent XSS, CSRF, cookie theft |
| Session Timeout | 30 minutes idle | Automatic logout on inactivity |
| Absolute Timeout | 8 hours maximum | Force re-authentication |
| Concurrent Sessions | 3 per user | Prevent session sharing |
| Session Invalidation | On password change, logout, suspicious activity | Immediate access termination |

**Odoo Configuration:**

```ini
# /etc/odoo/odoo.conf
[options]
; Session Management
session_cookie_secure = True
session_cookie_httponly = True
session_cookie_samesite = Strict
session_timeout = 1800  ; 30 minutes in seconds
max_session_per_user = 3

; Session persistence
session_store_db = True
session_gc_interval = 3600
```

### 3.5 Single Sign-On (SSO) Considerations

**Future LDAP/Active Directory Integration:**

For enterprise scalability, the architecture supports future SSO integration with LDAP or Active Directory for centralized authentication.

---

## 4. AUTHORIZATION AND ACCESS CONTROL

### 4.1 Role-Based Access Control (RBAC) Design

Smart Distribution ERP implements a hierarchical RBAC model aligned with organizational structure:

**RBAC Hierarchy:**
```
                    ┌─────────────────┐
                    │  System Admin   │ (Full Access)
                    └────────┬────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
   ┌────┴────┐          ┌────┴────┐         ┌────┴────┐
   │Finance  │          │  Sales  │         │Warehouse│
   │  Admin  │          │  Admin  │         │  Admin  │
   └────┬────┘          └────┬────┘         └────┬────┘
        │                    │                    │
   ┌────┴────┐          ┌────┴────┐         ┌────┴────┐
   │Accountant│         │Sales Mgr│         │Inventory│
   │  Manager │         │         │         │  Clerk  │
   └────┬────┘          └────┬────┘         └────┬────┘
        │                    │                    │
   ┌────┴────┐          ┌────┴────┐         ┌────┴────┐
   │ Junior  │          │Sales Rep│         │Warehouse│
   │Accountant│          │         │         │  Staff  │
   └─────────┘          └─────────┘         └─────────┘
```

### 4.2 Security Groups Definition

**Smart Distribution Specific Security Groups:**

| Group ID | Group Name | Module | Description |
|----------|------------|--------|-------------|
| `group_sd_admin` | Smart Distribution / Administrator | Base | Full system access, configuration |
| `group_sd_finance_director` | Smart Distribution / Finance Director | Accounting | Financial oversight, audit access |
| `group_sd_account_manager` | Smart Distribution / Accounts Manager | Accounting | GL management, report generation |
| `group_sd_accountant` | Smart Distribution / Accountant | Accounting | Journal entries, reconciliations |
| `group_sd_lc_admin` | Smart Distribution / LC Administrator | LC Management | LC creation, modification, approval |
| `group_sd_lc_officer` | Smart Distribution / LC Officer | LC Management | LC data entry, document upload |
| `group_sd_credit_manager` | Smart Distribution / Credit Control Manager | Credit Control | Credit limit approval, override |
| `group_sd_credit_officer` | Smart Distribution / Credit Control Officer | Credit Control | Credit checks, invoice approval |
| `group_sd_sales_manager` | Smart Distribution / Sales Manager | Sales | Team management, pricing override |
| `group_sd_sales_officer` | Smart Distribution / Sales Officer | Sales | Order creation, customer management |
| `group_sd_warehouse_manager` | Smart Distribution / Warehouse Manager | Inventory | Multi-warehouse control, transfers |
| `group_sd_warehouse_staff` | Smart Distribution / Warehouse Staff | Inventory | Receipt, dispatch, stock count |
| `group_sd_production_manager` | Smart Distribution / Production Manager | Manufacturing | BoM, work orders, QC |
| `group_sd_hr_manager` | Smart Distribution / HR Manager | HR | Employee data, payroll |
| `group_sd_hr_officer` | Smart Distribution / HR Officer | HR | Attendance, leave management |

### 4.3 Record-Level Security Rules

**Record Rules for Multi-Company and Data Isolation:**

```xml
<!-- smart_distribution_record_rules.xml -->
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data noupdate="0">
        <!-- LC Management: Users can only see LC records from their company -->
        <record id="lc_record_rule_company" model="ir.rule">
            <field name="name">LC: Multi-Company Rule</field>
            <field name="model_id" ref="model_letter_of_credit"/>
            <field name="domain_force">[
                '|',
                ('company_id', '=', False),
                ('company_id', 'in', company_ids)
            ]</field>
            <field name="groups" eval="[
                (4, ref('group_sd_lc_officer')),
                (4, ref('group_sd_lc_admin'))
            ]"/>
        </record>
        
        <!-- LC: Officers can only see their own LC records -->
        <record id="lc_record_rule_own_only" model="ir.rule">
            <field name="name">LC: Own Records Only</field>
            <field name="model_id" ref="model_letter_of_credit"/>
            <field name="domain_force">[
                ('create_uid', '=', user.id)
            ]</field>
            <field name="groups" eval="[
                (4, ref('group_sd_lc_officer'))
            ]"/>
        </record>
        
        <!-- LC: Administrators can see all LC records -->
        <record id="lc_record_rule_all" model="ir.rule">
            <field name="name">LC: All Records</field>
            <field name="model_id" ref="model_letter_of_credit"/>
            <field name="domain_force">[(1, '=', 1)]</field>
            <field name="groups" eval="[
                (4, ref('group_sd_lc_admin')),
                (4, ref('group_sd_admin'))
            ]"/>
        </record>
        
        <!-- Customer: Sales officers can only see customers in their assigned area -->
        <record id="customer_record_rule_area" model="ir.rule">
            <field name="name">Customer: Area-based Access</field>
            <field name="model_id" ref="model_res_partner"/>
            <field name="domain_force">[
                '|',
                ('sales_officer_id', '=', user.id),
                ('sales_officer_id', '=', False)
            ]</field>
            <field name="groups" eval="[
                (4, ref('group_sd_sales_officer'))
            ]"/>
        </record>
        
        <!-- Warehouse: Staff can only access assigned warehouse -->
        <record id="warehouse_record_rule_assigned" model="ir.rule">
            <field name="name">Warehouse: Assigned Only</field>
            <field name="model_id" ref="model_stock_warehouse"/>
            <field name="domain_force">[
                ('allowed_user_ids', 'in', [user.id])
            ]</field>
            <field name="groups" eval="[
                (4, ref('group_sd_warehouse_staff'))
            ]"/>
        </record>
    </data>
</odoo>
```

### 4.4 Field-Level Security

**Sensitive Field Protection:**

```python
# models/res_partner.py
from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    # Fields with restricted access
    credit_limit = fields.Monetary(
        string='Credit Limit',
        groups='smart_distribution.group_sd_credit_manager,smart_distribution.group_sd_finance_director'
    )
    
    bank_account_number = fields.Char(
        string='Bank Account Number',
        groups='smart_distribution.group_sd_account_manager,smart_distribution.group_sd_finance_director'
    )
    
    tax_id = fields.Char(
        string='Tax ID',
        groups='smart_distribution.group_sd_account_manager,smart_distribution.group_sd_finance_director'
    )
```

### 4.5 Module-Specific Access Control

**LC Management Module Security:**

```python
# models/lc_management_security.py
from odoo import models, api
from odoo.exceptions import AccessError

class LCManagementSecurity(models.AbstractModel):
    _name = 'lc.management.security'
    _description = 'LC Management Security Helper'
    
    @api.model
    def check_lc_approval_permission(self):
        """Verify user has permission to approve LC"""
        if not self.env.user.has_group('smart_distribution.group_sd_lc_admin'):
            raise AccessError(_("You don't have permission to approve Letters of Credit."))
        return True
```

**Credit Control Module Security:**

```python
# models/credit_control_security.py
from odoo import models, api, fields
from odoo.exceptions import AccessError

class CreditControlSecurity(models.Model):
    _name = 'credit.control.security'
    _description = 'Credit Control Security'
    
    @api.model
    def check_invoice_approval_permission(self, invoice):
        """Verify user can approve invoice for delivery"""
        user = self.env.user
        
        # Credit Manager can approve any invoice
        if user.has_group('smart_distribution.group_sd_credit_manager'):
            return True
        
        # Credit Officer can approve within limit
        if user.has_group('smart_distribution.group_sd_credit_officer'):
            approval_limit = user.approval_limit or 0
            if invoice.amount_total <= approval_limit:
                return True
            raise AccessError(
                _("Invoice amount exceeds your approval limit of %s") % approval_limit
            )
        
        raise AccessError(_("You don't have permission to approve invoices."))
```

---

## 5. DATA PROTECTION

### 5.1 Data Classification

**Smart Distribution Data Classification Scheme:**

| Classification | Description | Examples | Handling Requirements |
|---------------|-------------|----------|---------------------|
| **Public** | Information intended for public disclosure | Product catalogs, company website content | No restrictions |
| **Internal** | Business information for internal use | Internal procedures, non-sensitive reports | Access by all employees |
| **Confidential** | Sensitive business information | Customer lists, pricing data, vendor agreements | Need-to-know basis, encrypted storage |
| **Restricted** | Highly sensitive data requiring maximum protection | LC details, bank account numbers, VAT challans, PII | Encryption, audit logging, limited access |

### 5.2 Encryption at Rest

**PostgreSQL Transparent Data Encryption (TDE):**

```bash
#!/bin/bash
# PostgreSQL Encryption Setup Script

# Install pgcrypto extension
sudo -u postgres psql -d smart_distribution -c "CREATE EXTENSION IF NOT EXISTS pgcrypto;"

# Enable full database encryption (if using managed PostgreSQL with TDE)
# For self-hosted, use filesystem-level encryption

# LUKS Encryption for PostgreSQL data directory
sudo cryptsetup luksFormat /dev/sdb1
sudo cryptsetup luksOpen /dev/sdb1 pgdata_crypt
sudo mkfs.ext4 /dev/mapper/pgdata_crypt
sudo mount /dev/mapper/pgdata_crypt /var/lib/postgresql
```

### 5.3 Encryption in Transit

**SSL/TLS 1.3 Configuration for Nginx:**

```nginx
# /etc/nginx/sites-available/smart-distribution-erp
server {
    listen 443 ssl http2;
    server_name erp.smartdistributionbd.com;
    
    # SSL Certificate Configuration
    ssl_certificate /etc/letsencrypt/live/erp.smartdistributionbd.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/erp.smartdistributionbd.com/privkey.pem;
    
    # TLS 1.3 Only Configuration
    ssl_protocols TLSv1.3;
    ssl_prefer_server_ciphers off;
    
    # TLS 1.3 Cipher Suites
    ssl_ciphers TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_128_GCM_SHA256;
    
    # Security Headers
    add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    
    # OCSP Stapling
    ssl_stapling on;
    ssl_stapling_verify on;
    
    location / {
        proxy_pass http://127.0.0.1:8069;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

# HTTP to HTTPS redirect
server {
    listen 80;
    server_name erp.smartdistributionbd.com;
    return 301 https://$server_name$request_uri;
}
```

### 5.4 Sensitive Data Handling

**Personally Identifiable Information (PII) Protection:**

```python
# models/pii_protection.py
from odoo import models, fields, api
import re

class PIIProtectionMixin(models.AbstractModel):
    _name = 'pii.protection.mixin'
    _description = 'PII Protection Mixin'
    
    @api.model
    def mask_phone(self, phone):
        """Mask phone number: +8801712345678 → +88017****5678"""
        if not phone:
            return phone
        cleaned = re.sub(r'[^\d+]', '', phone)
        if len(cleaned) >= 10:
            return cleaned[:6] + '*' * 4 + cleaned[-4:]
        return cleaned
    
    @api.model
    def mask_email(self, email):
        """Mask email: john.doe@example.com → j***e@example.com"""
        if not email or '@' not in email:
            return email
        local, domain = email.split('@')
        if len(local) <= 2:
            return '*' * len(local) + '@' + domain
        return local[0] + '*' * (len(local) - 2) + local[-1] + '@' + domain
```

### 5.5 Bangladesh Data Protection Act Compliance

**Compliance Framework Mapping:**

| BD Data Protection Act Requirement | Smart Distribution Implementation |
|-----------------------------------|-----------------------------------|
| **Lawful Processing** | Consent obtained for data collection, legitimate business use documented |
| **Purpose Limitation** | Data used only for stated business purposes |
| **Data Minimization** | Only necessary data collected and retained |
| **Accuracy** | Regular data validation and correction procedures |
| **Storage Limitation** | Automated data retention policies, 3-year audit log retention |
| **Integrity & Confidentiality** | Encryption at rest and in transit, access controls |
| **Accountability** | Data Protection Officer designation, audit trails |

---

## 6. API SECURITY

### 6.1 API Authentication

**OAuth 2.0 Implementation:**

```python
# controllers/oauth_controller.py
from odoo import http, models, fields
from odoo.http import request
import jwt
import datetime
import secrets

class OAuthController(http.Controller):
    
    @http.route('/api/auth/token', type='json', auth='none', methods=['POST'], csrf=False)
    def get_token(self, **kwargs):
        """OAuth 2.0 Token Endpoint"""
        grant_type = kwargs.get('grant_type')
        
        if grant_type == 'password':
            return self._password_grant(kwargs)
        elif grant_type == 'refresh_token':
            return self._refresh_token_grant(kwargs)
        else:
            return {'error': 'unsupported_grant_type'}, 400
    
    def _generate_access_token(self, user_id, client):
        """Generate JWT access token"""
        secret = request.env['ir.config_parameter'].sudo().get_param('oauth.jwt_secret')
        
        payload = {
            'iss': 'smart-distribution-erp',
            'sub': str(user_id),
            'aud': client.client_id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1),
            'iat': datetime.datetime.utcnow(),
            'jti': secrets.token_urlsafe(32)
        }
        
        return jwt.encode(payload, secret, algorithm='HS256')
```

### 6.2 JWT Token Management

**Token Lifecycle:**
- Access Token: 1 hour validity
- Refresh Token: 30 days validity
- Secure storage of token hashes
- Automatic token revocation on password change

### 6.3 API Rate Limiting

**Rate Limits by Endpoint:**

| Endpoint Category | Rate Limit | Window |
|-------------------|------------|--------|
| Authentication | 5 requests | 5 minutes |
| General API | 100 requests | 1 minute |
| LC Operations | 10 requests | 1 minute |
| Export Operations | 5 requests | 5 minutes |

### 6.4 CORS Configuration

**Allowed Origins:**
- https://erp.smartdistributionbd.com
- https://www.smartdistributionbd.com
- https://admin.smartdistributionbd.com

### 6.5 API Security Best Practices

- Input validation on all endpoints
- Output encoding to prevent XSS
- Parameterized queries to prevent SQL injection
- Proper error handling without information leakage

---

## 7. SECURITY AUDIT LOGGING

### 7.1 Audit Trail Requirements

**Comprehensive Audit Logging Scope:**

| Category | Events to Log | Retention Period |
|----------|--------------|------------------|
| **Authentication** | Login success/failure, logout, password change, 2FA events | 3 years |
| **Authorization** | Permission changes, role assignments, access denials | 3 years |
| **Data Access** | Record view, export, download | 3 years |
| **Data Modification** | Create, update, delete operations | 3 years |
| **Administrative** | Configuration changes, user management | 3 years |
| **Security Events** | Failed access attempts, suspicious activity | 3 years |
| **API Activity** | API calls, rate limit violations | 3 years |

### 7.2 User Activity Tracking

**Audit Log Model:**

```python
# models/audit_log.py
from odoo import models, fields, api
from datetime import datetime
import json

class AuditLog(models.Model):
    _name = 'audit.log'
    _description = 'Security Audit Log'
    _order = 'create_date desc'
    
    event_type = fields.Selection([
        ('login_success', 'Login Success'),
        ('login_failure', 'Login Failure'),
        ('logout', 'Logout'),
        ('password_change', 'Password Change'),
        ('record_create', 'Record Create'),
        ('record_read', 'Record Read'),
        ('record_update', 'Record Update'),
        ('record_delete', 'Record Delete'),
        ('security_alert', 'Security Alert'),
    ], required=True, index=True)
    
    user_id = fields.Many2one('res.users', string='User', index=True)
    user_login = fields.Char(string='Username', index=True)
    ip_address = fields.Char(string='IP Address', index=True)
    user_agent = fields.Text(string='User Agent')
    model_name = fields.Char(string='Model', index=True)
    record_id = fields.Integer(string='Record ID', index=True)
    action_description = fields.Text(string='Description')
    old_values = fields.Text(string='Previous Values')
    new_values = fields.Text(string='New Values')
    severity = fields.Selection([
        ('info', 'Info'),
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical')
    ], default='info', index=True)
```

### 7.3 Data Access Logs

All access to sensitive models (LC, Accounting, Customers) is logged with:
- User identity
- Timestamp
- IP address
- Records accessed
- Action performed

### 7.4 Change History

**Field-Level Change Tracking:**

```python
# models/change_history.py
from odoo import models, fields, api

class FieldChangeHistory(models.Model):
    _name = 'field.change.history'
    _description = 'Field-Level Change History'
    
    model_name = fields.Char(required=True, index=True)
    record_id = fields.Integer(required=True, index=True)
    field_name = fields.Char(required=True, index=True)
    old_value = fields.Text()
    new_value = fields.Text()
    change_date = fields.Datetime(default=lambda self: fields.Datetime.now())
    user_id = fields.Many2one('res.users', required=True)
```

### 7.5 Security Event Monitoring

**Real-time Monitoring:**
- Brute force detection
- Unusual access pattern detection
- Privilege escalation attempts
- Off-hours access alerts

### 7.6 Log Analysis and Alerting

**SIEM Integration:**
- Export to external SIEM in CEF format
- Real-time alerting on critical events
- Automated incident creation

---

## 8. PENETRATION TESTING PROCEDURES

### 8.1 Testing Schedule

**Regular Security Testing Calendar:**

| Test Type | Frequency | Scope | Responsible Party |
|-----------|-----------|-------|-------------------|
| Vulnerability Scanning | Weekly | All servers, network | Automated (Nessus/OpenVAS) |
| Dependency Scanning | Continuous | All dependencies | Automated (Snyk/Dependabot) |
| Static Analysis | Per Commit | Custom code | Automated (SonarQube/Bandit) |
| Dynamic Analysis | Weekly | Running application | Automated (OWASP ZAP) |
| Penetration Testing | Quarterly | Full application | External Security Firm |
| Red Team Exercise | Annually | Full infrastructure | External Security Firm |

### 8.2 Testing Methodology

**OWASP Top 10 Testing Matrix:**

| OWASP Category | Test Method | Tools | Expected Result |
|---------------|-------------|-------|-----------------|
| A01: Broken Access Control | Role switching, privilege escalation tests | Burp Suite, Custom scripts | All unauthorized access attempts blocked |
| A02: Cryptographic Failures | SSL/TLS scanning, encryption validation | SSL Labs, testssl.sh | A+ rating, TLS 1.3 only |
| A03: Injection | SQL injection, XSS, command injection | SQLMap, XSStrike | No injection vulnerabilities |
| A04: Insecure Design | Business logic testing | Manual testing | All workflows secure |
| A05: Security Misconfiguration | Configuration scanning | Nmap, Nessus | No default credentials, services minimized |
| A06: Vulnerable Components | Dependency scanning | Snyk, OWASP Dependency-Check | No critical/high CVEs |
| A07: Auth Failures | Brute force, session testing | Hydra, Burp Suite | Account lockout working, secure session handling |
| A08: Data Integrity Failures | CSRF testing, serialization testing | Burp Suite | CSRF tokens validated |
| A09: Logging Failures | Log review, alert testing | Manual review | All security events logged |
| A10: SSRF | Server-side request forgery testing | Burp Suite Collaborator | No unauthorized external requests |

### 8.3 Vulnerability Assessment

**Vulnerability Severity and Response:**

| Severity | CVSS Score | Response Time | Actions |
|----------|------------|---------------|---------|
| Critical | 9.0-10.0 | 4 hours | Immediate patching, potential system shutdown |
| High | 7.0-8.9 | 24 hours | Emergency patching, temporary mitigations |
| Medium | 4.0-6.9 | 7 days | Scheduled patching during maintenance window |
| Low | 0.1-3.9 | 30 days | Address in regular update cycle |

### 8.4 Remediation Process

**Remediation Workflow:**
1. Vulnerability identified
2. Risk assessment and prioritization
3. Patch development/acquisition
4. Testing in staging environment
5. Production deployment
6. Verification of fix
7. Documentation update

---

## 9. SECURITY INCIDENT RESPONSE PLAN

### 9.1 Incident Classification

**Security Incident Severity Matrix:**

| Severity | Definition | Examples | Response Time |
|----------|-----------|----------|---------------|
| **P1 - Critical** | Active breach, data loss, system unavailable | Ransomware attack, data exfiltration, admin compromise | 15 minutes |
| **P2 - High** | Potential breach, unauthorized access attempt | Brute force success, suspicious data access | 1 hour |
| **P3 - Medium** | Security policy violation, misconfiguration | Weak password detected, unpatched vulnerability | 4 hours |
| **P4 - Low** | Minor security issue, informational | Failed login attempts, informational alert | 24 hours |

### 9.2 Response Procedures

**Incident Response Playbook:**

### Immediate Actions (0-15 minutes)
1. **Alert Reception**
   - Incident detected via monitoring or report
   - On-call security engineer notified
   - Incident ticket created

2. **Initial Assessment**
   - Verify incident validity (false positive check)
   - Determine scope and impact
   - Classify severity

3. **Containment**
   - Isolate affected systems
   - Block malicious IPs at firewall
   - Disable compromised accounts
   - Preserve evidence

### Short-term Actions (15-60 minutes)
4. **Team Assembly**
   - Activate incident response team
   - Notify stakeholders (Managing Director for all P1)

5. **Investigation**
   - Analyze logs for attack vector
   - Identify compromised data

6. **Eradication**
   - Remove malware/backdoors
   - Patch vulnerabilities
   - Reset credentials

### Long-term Actions (1-24 hours)
7. **Recovery**
   - Restore from clean backups
   - Verify system integrity
   - Gradual service restoration

8. **Documentation**
   - Complete incident timeline
   - Document all actions taken

### 9.3 Escalation Matrix

**Notification and Escalation:**

| Timeframe | P1 Critical | P2 High | P3 Medium | P4 Low |
|-----------|-------------|---------|-----------|--------|
| 0 min | On-call engineer | On-call engineer | Auto-ticket | Auto-ticket |
| 15 min | Security Lead + MD | Security Lead | - | - |
| 30 min | Board notification | MD notification | Security Lead | - |
| 1 hour | External response team | External consultant | - | - |

### 9.4 Post-Incident Review

**Post-Incident Review Requirements:**
- Timeline reconstruction
- Root cause analysis (5 Whys)
- Impact assessment
- Lessons learned
- Action items with owners and due dates
- Procedure updates

---

## 10. COMPLIANCE FRAMEWORK

### 10.1 Bangladesh VAT Act Compliance

**VAT Data Security Requirements:**

| Requirement | Implementation | Verification |
|-------------|---------------| ------------|
| Secure storage of VAT challans | Encrypted storage, access controls | Audit trail review |
| Immutable transaction records | Write-once audit logs | Log integrity checks |
| 5-year retention | Automated retention policy | Quarterly policy review |
| Authorized access only | Role-based permissions | Access review reports |
| Change tracking for VAT data | Field-level audit logging | Change history reports |

### 10.2 Banking Regulations

**LC Data Security Requirements:**

| Regulation | Requirement | Implementation |
|------------|-------------|----------------|
| Bangladesh Bank Guidelines | Confidentiality of LC data | Encryption, role-based access |
| AML Compliance | Suspicious transaction monitoring | Automated alerts for unusual LC amounts |
| Foreign Exchange | Accurate forex recording | Audit trail for all rate changes |
| Documentation | Immutable LC records | Version control, approval workflows |

### 10.3 Data Privacy Requirements

**Bangladesh Data Protection Act Implementation:**

- Data Protection Officer appointed
- Privacy policy published and current
- Data subject rights handling procedures
- Data breach notification procedures (72 hours)
- Cross-border data transfer controls

### 10.4 Audit Requirements

**External Audit Preparation:**

- User access review completed (quarterly)
- Audit trails available for 3 years
- Log integrity verified
- Security policies documented
- Training records available
- Risk assessment current

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Security Configuration Checklist

**Pre-Go-Live Security Checklist:**

### Phase 1: Foundation (Week 1-2)
- [ ] Security groups created and configured
- [ ] Password policy implemented
- [ ] SSL/TLS certificates installed
- [ ] Server hardening completed
- [ ] Database encryption enabled
- [ ] Backup encryption configured

### Phase 2: Authentication (Week 3-4)
- [ ] Native authentication tested
- [ ] 2FA configured for admin users
- [ ] Session timeout configured
- [ ] Account lockout tested
- [ ] Password history enabled

### Phase 3: Authorization (Week 5-6)
- [ ] RBAC roles assigned to users
- [ ] Record rules implemented
- [ ] Field-level security configured
- [ ] Module permissions tested
- [ ] Cross-role access verified

### Phase 4: Audit (Week 7-8)
- [ ] Audit logging enabled
- [ ] Log retention configured (3 years)
- [ ] SIEM integration completed
- [ ] Security monitoring active
- [ ] Alert thresholds configured

### Phase 5: API Security (Week 9-10)
- [ ] API authentication implemented
- [ ] Rate limiting configured
- [ ] CORS policies set
- [ ] Input validation tested
- [ ] API documentation secured

### Phase 6: Validation (Week 11-12)
- [ ] Penetration testing completed
- [ ] Vulnerability scan clean
- [ ] Security acceptance testing passed
- [ ] User security training completed
- [ ] Incident response tested

### 11.2 Security Testing Checklist

**Security Acceptance Testing:**

| Test ID | Test Description | Expected Result | Status |
|---------|-----------------|-----------------|--------|
| SEC-001 | Authentication required for protected endpoints | 403/302 response | [ ] |
| SEC-002 | Password policy enforcement | Weak passwords rejected | [ ] |
| SEC-003 | SQL injection prevention | No data leakage | [ ] |
| SEC-004 | XSS prevention | Scripts sanitized | [ ] |
| SEC-005 | CSRF protection | Token validation | [ ] |
| SEC-006 | Session security headers | HSTS, X-Frame-Options | [ ] |
| SEC-007 | File upload restrictions | Dangerous files rejected | [ ] |
| SEC-008 | Privilege escalation prevention | Access denied | [ ] |
| SEC-009 | Sensitive data masking | PII masked for unauthorized | [ ] |
| SEC-010 | API rate limiting | 429 response | [ ] |

### 11.3 Security Hardening Guide

**Server Hardening Script:**

```bash
#!/bin/bash
# server_hardening.sh - Ubuntu Server Hardening

# Update system
apt-get update && apt-get upgrade -y

# Configure firewall
ufw default deny incoming
ufw default allow outgoing
ufw allow ssh
ufw allow 80/tcp
ufw allow 443/tcp
ufw allow 8069/tcp
ufw enable

# Install and configure Fail2ban
apt-get install -y fail2ban
cat > /etc/fail2ban/jail.local << EOF
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 5

[sshd]
enabled = true

[odoo]
enabled = true
port = 8069
filter = odoo
logpath = /var/log/odoo/odoo-server.log
maxretry = 5
EOF
systemctl restart fail2ban

# Secure SSH
cat >> /etc/ssh/sshd_config << EOF
PermitRootLogin no
PasswordAuthentication no
MaxAuthTries 3
EOF
systemctl restart sshd

# Secure permissions
chmod 600 /etc/odoo/odoo.conf
chown -R odoo:odoo /var/lib/odoo
chmod 750 /var/lib/odoo

echo "Server hardening completed!"
```

**PostgreSQL Hardening:**

```sql
-- Remove default test database and user
DROP DATABASE IF EXISTS test;
DROP USER IF EXISTS test;

-- Create dedicated Odoo user
CREATE USER odoo_erp WITH PASSWORD 'strong_random_password';
GRANT CONNECT ON DATABASE smart_distribution TO odoo_erp;
GRANT USAGE ON SCHEMA public TO odoo_erp;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO odoo_erp;

-- Enable audit logging
ALTER SYSTEM SET log_connections = on;
ALTER SYSTEM SET log_disconnections = on;
SELECT pg_reload_conf();
```

**Odoo Hardening Configuration:**

```ini
# /etc/odoo/odoo.conf
[options]
admin_passwd = strong_hashed_password
list_db = False
proxy_mode = True
session_cookie_secure = True
session_cookie_httponly = True
session_cookie_samesite = Strict
session_timeout = 1800
max_session_per_user = 3
db_sslmode = require
log_level = info
log_db = True
```

### 11.4 User Security Training

**Security Awareness Training Program:**

### Module 1: Password Security (30 minutes)
- 8-character minimum with complexity requirements
- 90-day password rotation
- Password manager usage
- Social engineering awareness

### Module 2: Data Handling (45 minutes)
- LC data confidentiality
- Customer information protection
- Secure file sharing
- Data retention requirements

### Module 3: Access Control (30 minutes)
- Never share login credentials
- Lock workstation when away
- Report lost/stolen devices immediately
- Separate user accounts for different roles

### Module 4: Incident Response (30 minutes)
- Security incident definition
- Escalation contacts
- Evidence preservation
- Post-incident procedures

**Certification:** All users must complete training and pass assessment (80% minimum) before ERP access.

---

## 12. APPENDICES

### Appendix A: Security Group Definitions

**Complete Security Group Reference:**

| ID | Group Name | Parent Groups | Permissions |
|----|------------|---------------|-------------|
| group_sd_admin | Administrator | base.group_erp_manager | Full system access |
| group_sd_finance_director | Finance Director | account.group_account_manager | Financial oversight |
| group_sd_account_manager | Accounts Manager | account.group_account_user | GL management |
| group_sd_accountant | Accountant | account.group_account_invoice | Journal entries |
| group_sd_lc_admin | LC Administrator | purchase.group_purchase_manager | LC approval |
| group_sd_lc_officer | LC Officer | purchase.group_purchase_user | LC data entry |
| group_sd_credit_manager | Credit Control Manager | - | Credit approval |
| group_sd_credit_officer | Credit Control Officer | sales_team.group_sale_salesman | Credit checks |
| group_sd_sales_manager | Sales Manager | sales_team.group_sale_manager | Team management |
| group_sd_sales_officer | Sales Officer | sales_team.group_sale_salesman | Order creation |
| group_sd_warehouse_manager | Warehouse Manager | stock.group_stock_manager | Multi-warehouse |
| group_sd_warehouse_staff | Warehouse Staff | stock.group_stock_user | Stock operations |

### Appendix B: Password Policy Configuration

**Technical Implementation:**

```python
# Password validation rules
PASSWORD_RULES = {
    'min_length': 8,
    'min_uppercase': 1,
    'min_lowercase': 1,
    'min_digits': 1,
    'min_special': 1,
    'special_chars': '!@#$%^&*()_+-=[]{}|;:,.<>?',
    'history_count': 12,
    'max_age_days': 90,
    'lockout_attempts': 5,
    'lockout_duration': 15  # minutes
}
```

### Appendix C: SSL/TLS Configuration

**TLS 1.3 Configuration Summary:**

```nginx
# Minimum configuration for A+ SSL Labs rating
ssl_protocols TLSv1.3;
ssl_ciphers TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256;
ssl_prefer_server_ciphers off;
ssl_session_cache shared:SSL:50m;
ssl_session_timeout 1d;
ssl_session_tickets off;
```

### Appendix D: Security Incident Response Playbooks

**Playbook 1: Ransomware Incident**

1. Immediately disconnect affected systems from network
2. Notify Security Lead and Managing Director
3. Preserve evidence - do not power off systems
4. Activate backup restoration procedures
5. Report to Bangladesh Digital Security Authority
6. Engage external forensic specialists

**Playbook 2: Data Breach**

1. Identify scope of breached data
2. Contain the breach source
3. Notify affected individuals within 72 hours
4. Report to Bangladesh Digital Security Authority
5. Engage legal counsel
6. Document all actions for regulatory review

**Playbook 3: Insider Threat**

1. Suspend user access immediately
2. Preserve audit logs
3. Investigate data access history
4. Determine data exfiltration scope
5. Coordinate with HR and legal
6. Implement additional monitoring

---

## DOCUMENT APPROVAL

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Lead Security Architect | [Name] | _____________ | ___/___/2026 |
| Technical Lead | [Name] | _____________ | ___/___/2026 |
| Project Manager | [Name] | _____________ | ___/___/2026 |
| Managing Director | [Name] | _____________ | ___/___/2026 |

---

## DOCUMENT REVISION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | February 03, 2026 | Lead Security Architect | Initial release |

---

*End of Document*
