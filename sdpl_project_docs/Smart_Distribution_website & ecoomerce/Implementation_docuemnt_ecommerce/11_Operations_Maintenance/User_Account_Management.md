# User Account Management
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-010-UAM |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Operations Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Ops Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Ops Lead | Complete procedures | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Account Types](#2-account-types)
3. [Account Lifecycle](#3-account-lifecycle)
4. [Access Control](#4-access-control)
5. [Password Management](#5-password-management)
6. [Account Review](#6-account-review)
7. [Offboarding Procedures](#7-offboarding-procedures)
8. [Audit and Compliance](#8-audit-and-compliance)

---

## 1. Introduction

### 1.1 Purpose

This document establishes the procedures for managing user accounts across all systems in the Smart Distribution E-Commerce Platform, ensuring secure and compliant access control.

### 1.2 Scope

Covered systems:
- Odoo ERP (primary business system)
- E-Commerce Admin Panel
- Infrastructure (servers, databases)
- Monitoring systems (Grafana, etc.)
- Third-party integrations

### 1.3 Roles and Responsibilities

| Role | Responsibility |
|------|---------------|
| HR | Employee lifecycle notifications |
| System Administrator | Account provisioning/deprovisioning |
| Department Manager | Access approval |
| Security Officer | Access reviews and compliance |
| User | Password security, reporting issues |

---

## 2. Account Types

### 2.1 User Categories

| Category | Description | Examples |
|----------|-------------|----------|
| **Employees** | Internal staff | Sales, Warehouse, Finance |
| **Contractors** | External consultants | Developers, Integrators |
| **Partners** | Business partners | Suppliers, Distributors |
| **Customers** | External users | Registered customers |
| **System** | Service accounts | Backup, Monitoring |

### 2.2 Access Levels

#### Odoo Access Levels

| Level | Modules | Users | Approval |
|-------|---------|-------|----------|
| **Admin** | All + Settings | IT only | CTO |
| **Manager** | Department modules | Department heads | Department Head |
| **User** | Assigned modules | Regular staff | Manager |
| **Portal** | Limited external | Partners/Customers | Auto |

#### System Access Levels

| Level | Access | Approval |
|-------|--------|----------|
| **Root/Administrator** | Full system | CTO |
| **Privileged** | Specific elevated | Operations Manager |
| **Standard** | Normal operations | Department Manager |
| **Read-Only** | View only | Manager |

---

## 3. Account Lifecycle

### 3.1 Account Creation Process

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────────┐
│ HR Creates  │───▶│ Manager      │───▶│ SysAdmin    │───▶│ Account      │
│ Ticket      │    │ Approves     │    │ Provisions  │    │ Activated    │
└─────────────┘    └──────────────┘    └─────────────┘    └──────────────┘
                                              │
                                              ▼
                                       ┌──────────────┐
                                       │ User Receives│
                                       │ Credentials  │
                                       └──────────────┘
```

#### Step-by-Step Procedure

**Step 1: Request Submission**

| Field | Required | Description |
|-------|----------|-------------|
| Employee Name | Yes | Full legal name |
| Employee ID | Yes | Company ID number |
| Department | Yes | Department name |
| Role/Title | Yes | Job title |
| Manager | Yes | Direct supervisor |
| Start Date | Yes | Employment start |
| Access Required | Yes | System and level |
| Justification | Yes | Business need |

**Step 2: Approval Workflow**

| Step | Approver | Timeline | Action |
|------|----------|----------|--------|
| 1 | Direct Manager | 1 day | Verify need |
| 2 | Department Head | 1 day | Approve access |
| 3 | Security (if privileged) | 2 days | Risk assessment |
| 4 | System Owner | 1 day | Final approval |

**Step 3: Account Provisioning**

For Odoo accounts:
```
1. Login to Odoo as admin
2. Navigate to Settings → Users & Companies → Users
3. Click Create
4. Fill required information:
   - Name
   - Email
   - Phone
   - Company
5. Set Access Rights:
   - User Type: Internal User
   - Module Access: Per role matrix
6. Save and invite
7. Document in User Access Register
```

For system accounts:
```bash
#!/bin/bash
# create_user.sh
USERNAME="$1"
FULLNAME="$2"
ROLE="$3"

# Create Linux user
sudo useradd -m -c "$FULLNAME" -s /bin/bash $USERNAME

# Set temporary password
TEMP_PASS=$(openssl rand -base64 12)
echo "$USERNAME:$TEMP_PASS" | sudo chpasswd

# Add to appropriate groups
case $ROLE in
    "admin")
        sudo usermod -aG sudo,odoo,docker $USERNAME
        ;;
    "developer")
        sudo usermod -aG odoo,docker $USERNAME
        ;;
    "analyst")
        sudo usermod -aG odoo $USERNAME
        ;;
esac

# Force password change
sudo chage -d 0 $USERNAME

echo "User created: $USERNAME"
echo "Temporary password: $TEMP_PASS"
```

### 3.2 Account Modification

#### Role Change Procedure

| Trigger | Action | Timeline |
|---------|--------|----------|
| Promotion | Update permissions | Same day |
| Department transfer | Revoke old, grant new | Same day |
| Additional responsibilities | Add permissions | 1 day |
| Temporary project access | Time-bound access | Per project |

#### Permission Modification Checklist

- [ ] Document change reason
- [ ] Obtain manager approval
- [ ] Update access rights
- [ ] Verify new access works
- [ ] Update User Access Register
- [ ] Notify user of changes

---

## 4. Access Control

### 4.1 Role-Based Access Control (RBAC)

#### Predefined Roles

**Sales Role:**
```
Modules:
- Sales: Read, Write
- CRM: Read, Write
- Products: Read
- Customers: Read, Write
- Orders: Read, Write
- Invoicing: Read

Reports:
- Sales reports
- Customer reports
- Product availability
```

**Warehouse Role:**
```
Modules:
- Inventory: Read, Write
- Sales: Read (orders only)
- Delivery: Read, Write
- Products: Read

Reports:
- Inventory reports
- Delivery reports
- Stock levels
```

**Finance Role:**
```
Modules:
- Accounting: Full Access
- Invoicing: Full Access
- Sales: Read
- Purchase: Read
- Expenses: Full Access

Reports:
- Financial reports
- Tax reports
- Audit reports
```

### 4.2 Access Matrix

| Function | Admin | Manager | User | Read-Only |
|----------|-------|---------|------|-----------|
| Create Orders | ✓ | ✓ | ✓ | ✗ |
| Cancel Orders | ✓ | ✓ | ✗ | ✗ |
| Modify Pricing | ✓ | ✓ | ✗ | ✗ |
| View Reports | ✓ | ✓ | ✓ | ✓ |
| Export Data | ✓ | ✓ | ✓ | ✗ |
| Configure System | ✓ | ✗ | ✗ | ✗ |
| Manage Users | ✓ | ✗ | ✗ | ✗ |
| Delete Records | ✓ | ✗ | ✗ | ✗ |

---

## 5. Password Management

### 5.1 Password Policy

| Requirement | Setting | Rationale |
|-------------|---------|-----------|
| Minimum Length | 12 characters | Resist brute force |
| Complexity | Upper, lower, number, special | Increase entropy |
| History | Last 5 passwords | Prevent reuse |
| Expiration | 90 days | Regular refresh |
| Lockout | 5 failed attempts | Prevent guessing |
| Lockout Duration | 30 minutes | Temporary block |

### 5.2 Password Reset Procedures

#### Self-Service Reset

```
1. User clicks "Forgot Password"
2. System sends email with reset link
3. User clicks link (valid 1 hour)
4. User enters new password
5. System validates password policy
6. Password updated, user notified
```

#### Admin-Assisted Reset

| Step | Action | Verification |
|------|--------|--------------|
| 1 | Receive reset request | Verify user identity |
| 2 | Confirm with manager | For privileged accounts |
| 3 | Generate temporary password | Secure random |
| 4 | Communicate password | Out-of-band (phone) |
| 5 | Force change on login | System setting |
| 6 | Document reset | Security log |

#### Password Reset Commands

```bash
# Odoo password reset
sudo -u odoo psql -d smart_dist -c "
UPDATE res_users 
SET password = 'TempPass123!' 
WHERE login = 'user@example.com';"

# Linux password reset
sudo passwd username
sudo chage -d 0 username  # Force change

# Database user password
sudo -u postgres psql -c "ALTER USER username WITH PASSWORD 'newpassword';"
```

### 5.3 Multi-Factor Authentication (MFA)

#### MFA Enrollment

| Step | Action | Notes |
|------|--------|-------|
| 1 | User logs in with password | First factor |
| 2 | System prompts MFA setup | First-time only |
| 3 | User scans QR code | Using authenticator app |
| 4 | User enters verification code | Confirms setup |
| 5 | Backup codes generated | Store securely |
| 6 | MFA enabled | Required going forward |

#### MFA Recovery

```
If user loses MFA device:
1. User contacts IT helpdesk
2. Identity verification (manager confirmation)
3. Admin disables MFA temporarily
4. User logs in with password only
5. User re-enrolls MFA
6. New backup codes generated
```

---

## 6. Account Review

### 6.1 Access Review Schedule

| Review Type | Frequency | Scope | Responsible |
|-------------|-----------|-------|-------------|
| Privileged Access | Monthly | Admin accounts | Security |
| Standard Access | Quarterly | All users | Managers |
| Contractor Access | Monthly | External users | Security |
| Service Accounts | Quarterly | System accounts | Operations |
| Customer Accounts | Annually | Portal users | Customer Service |

### 6.2 Access Review Procedure

#### Manager Review Process

```
Step 1: Generate access report
  → System generates user list by department
  → Sent to department manager

Step 2: Manager review
  → Verify each user's access is appropriate
  → Identify users who changed roles
  → Flag accounts for modification/removal

Step 3: Update access
  → Submit changes via ticket
  → System administrator implements
  → Document changes

Step 4: Certification
  → Manager signs off on accuracy
  → Archive for compliance
```

#### Access Review Template

| User | Role | Current Access | Required Access | Action | Approved |
|------|------|----------------|-----------------|--------|----------|
| John Doe | Sales | Sales, CRM, Accounting | Sales, CRM | Remove Accounting | ☐ |
| Jane Smith | Warehouse | Inventory, Delivery | Inventory, Delivery, Picking | Add Picking | ☐ |

### 6.3 Recertification

| Account Type | Recertification Period | Process |
|--------------|------------------------|---------|
| Privileged | 90 days | Full re-approval |
| Standard | 180 days | Manager confirmation |
| Contractor | 30 days before expiry | Renewal or disable |
| Service | Annual | Technical review |

---

## 7. Offboarding Procedures

### 7.1 Employee Termination

#### Immediate Actions (Within 1 hour)

| System | Action | Command/Procedure |
|--------|--------|-------------------|
| Odoo | Disable account | Settings → Users → Uncheck Active |
| Email | Disable/forward | Admin console |
| VPN | Revoke access | Remove from VPN group |
| Servers | Revoke SSH | Remove from authorized_keys |
| Database | Revoke access | DROP USER or REVOKE |
| Applications | Disable accounts | Per application |

#### Same-Day Actions

- [ ] Collect company devices
- [ ] Archive user data
- [ ] Transfer open tasks
- [ ] Disable badge/access card
- [ ] Remove from distribution lists
- [ ] Update organization charts

#### Offboarding Script

```bash
#!/bin/bash
# offboard_user.sh
USERNAME="$1"
USER_EMAIL="$2"

echo "Offboarding user: $USERNAME"

# Disable Odoo account
sudo -u odoo psql -d smart_dist -c "
UPDATE res_users 
SET active = false, 
    password = null 
WHERE login = '$USER_EMAIL';"

# Revoke Linux access
sudo passwd -l $USERNAME
sudo usermod --expiredate 1 $USERNAME

# Kill active sessions
sudo pkill -u $USERNAME

# Archive home directory
sudo tar -czf /archive/users/${USERNAME}_$(date +%Y%m%d).tar.gz /home/$USERNAME

# Remove from groups
for group in sudo odoo docker; do
    sudo gpasswd -d $USERNAME $group 2>/dev/null
done

echo "Offboarding complete for $USERNAME"
```

### 7.2 Leave of Absence

| Duration | Action |
|----------|--------|
| < 1 week | No action |
| 1-4 weeks | Disable access, enable on return |
| > 1 month | Disable account, re-provision on return |
| Indefinite | Full offboarding |

---

## 8. Audit and Compliance

### 8.1 Audit Logging

#### Logged Events

| Event Type | Details Retained | Retention |
|------------|------------------|-----------|
| Login attempts | User, time, IP, success/failure | 1 year |
| Password changes | User, time, method | 1 year |
| Permission changes | Who, what, when, old/new | 3 years |
| Account creation | Requestor, approver, date | 3 years |
| Account disable | Reason, who, date | 3 years |
| Failed access attempts | User, resource, time | 90 days |

#### Audit Queries

```sql
-- Login history
SELECT login_date, login, ip_address, result
FROM res_users_log
WHERE login_date > NOW() - INTERVAL '30 days'
ORDER BY login_date DESC;

-- Failed login attempts
SELECT COUNT(*) as attempts, login, ip_address
FROM res_users_log
WHERE result = 'failure'
AND login_date > NOW() - INTERVAL '24 hours'
GROUP BY login, ip_address
HAVING COUNT(*) > 5;

-- Permission changes
-- From Odoo audit logs or custom logging
```

### 8.2 Compliance Reporting

| Report | Frequency | Recipient |
|--------|-----------|-----------|
| Active Users | Monthly | Management |
| Privileged Access | Monthly | Security |
| Failed Logins | Weekly | Security |
| Access Reviews | Quarterly | Compliance |
| Termination Verification | Monthly | HR |

### 8.3 Access Request Forms

#### New User Access Request

```
SMART DISTRIBUTION - USER ACCESS REQUEST FORM
=============================================

Request Date: _______________
Employee Name: _______________
Employee ID: _______________
Department: _______________
Job Title: _______________
Manager: _______________
Start Date: _______________

ACCESS REQUESTED:
□ Odoo ERP (specify modules: _______________)
□ Admin Panel (specify level: _______________)
□ Database Access (specify: _______________)
□ Server Access (specify servers: _______________)
□ Other: _______________

BUSINESS JUSTIFICATION:
_____________________________________________
_____________________________________________

APPROVALS:
Manager: _______________ Date: _______________
Department Head: _______________ Date: _______________
IT Security: _______________ Date: _______________
System Owner: _______________ Date: _______________

FOR IT USE ONLY:
Account Created: _______________ By: _______________
Access Granted: _______________
User Notified: _______________
```

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026

---
*End of User Account Management*
