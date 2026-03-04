# ADMINISTRATOR MANUAL
## Smart Distribution ERP Implementation
### USER-002 | Phase 6: User Documentation

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | USER-002 |
| Version | 1.0 |
| Status | Final |
| Author | Senior System Administrator |
| Date | February 04, 2026 |
| Reviewed By | IT Manager |
| Approved By | Project Manager |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Senior System Administrator | Initial document creation |

---

**Distribution List**
- IT Administrators
- System Administrators
- Database Administrators
- Security Administrators
- DevOps Engineers
- Technical Support Team

---

## TABLE OF CONTENTS

1. [Administrator Overview](#1-administrator-overview)
2. [System Administration Basics](#2-system-administration-basics)
3. [User Management](#3-user-management)
4. [Security Administration](#4-security-administration)
5. [Module Management](#5-module-management)
6. [Database Management](#6-database-management)
7. [System Configuration](#7-system-configuration)
8. [Data Import/Export](#8-data-importexport)
9. [System Monitoring](#9-system-monitoring)
10. [Troubleshooting and Maintenance](#10-troubleshooting-and-maintenance)
11. [Backup and Recovery](#11-backup-and-recovery)
12. [Appendices](#12-appendices)

---

## 1. ADMINISTRATOR OVERVIEW

### 1.1 Purpose and Scope

The Administrator Manual provides comprehensive guidance for IT Administrators and System Administrators responsible for managing the Smart Distribution ERP system. This document covers all aspects of day-to-day administration, from user management to system maintenance, ensuring stable and secure operation of the Odoo 19 Community Edition platform.

**Scope of This Manual:**
- User and security management
- Module installation and configuration
- Database administration
- System monitoring and troubleshooting
- Backup and disaster recovery
- Bangladesh-specific configuration requirements

**Document Structure:**
This manual is organized into functional chapters that can be referenced independently. Each chapter contains procedures, commands, and best practices relevant to specific administrative tasks.

### 1.2 Administrator Responsibilities

As a Smart Distribution ERP Administrator, you are responsible for the following key areas:

| Responsibility Area | Description | Frequency |
|---------------------|-------------|-----------|
| **User Management** | Creating, modifying, and deactivating user accounts; managing access rights and permissions | Daily |
| **Security Management** | Configuring security groups, access rules, audit logging, and compliance monitoring | Daily |
| **System Monitoring** | Monitoring system performance, resource utilization, and user activity | Daily |
| **Module Management** | Installing, updating, and configuring Odoo modules and custom applications | Weekly |
| **Database Management** | Performing backups, maintenance tasks, and performance optimization | Weekly |
| **Troubleshooting** | Resolving user-reported issues, system errors, and performance problems | As needed |
| **Maintenance** | Applying patches, updates, and system upgrades | Monthly |
| **Documentation** | Maintaining system configuration documentation and procedures | Ongoing |

**Key Performance Indicators (KPIs):**
| KPI | Target | Measurement |
|-----|--------|-------------|
| System Uptime | 99.9% | Monitoring tools |
| User Issue Resolution Time | < 4 hours | Ticket system |
| Backup Success Rate | 100% | Backup logs |
| Security Incident Response | < 1 hour | Incident logs |
| Password Reset Response | < 30 minutes | Ticket system |

### 1.3 Required Skills and Knowledge

To effectively administer the Smart Distribution ERP system, administrators should possess the following skills:

**Technical Skills:**
| Skill Level | Required Skills |
|-------------|-----------------|
| **Essential** | Linux/Ubuntu system administration, PostgreSQL database management, Python basics |
| **Important** | Docker container management, Nginx web server configuration, Git version control |
| **Beneficial** | Odoo framework knowledge, JavaScript/OWL framework, Kubernetes orchestration |

**Knowledge Areas:**
1. **Operating Systems:** Ubuntu 24.04 LTS administration
2. **Database Systems:** PostgreSQL 15 administration and optimization
3. **Web Servers:** Nginx configuration and SSL/TLS management
4. **Networking:** TCP/IP, DNS, firewall configuration
5. **Security:** Authentication, authorization, encryption, audit logging
6. **Bangladesh Business Context:** VAT regulations, banking procedures, import documentation

**Certifications (Recommended):**
- Odoo Functional/Technical Certification
- Linux Professional Institute Certification (LPIC)
- PostgreSQL Certification
- CompTIA Security+

### 1.4 Accessing Admin Functions

The Smart Distribution ERP provides administrative access through multiple interfaces:

**1. Web Interface (Primary):**
- URL: `https://erp.smartdistributionbd.com/web/login`
- Login with administrator credentials
- Navigate to Settings app for system administration

**2. Command Line Interface (CLI):**
- SSH access to the server
- Odoo shell for advanced operations
- PostgreSQL psql for database operations

**3. Technical Menu (Debug Mode):**
- Access to advanced configuration options
- Direct database manipulation
- System parameter management

**Access Levels:**
| Access Level | Permissions | Typical Users |
|--------------|-------------|---------------|
| **System Administrator** | Full system access, all modules, technical features | IT Manager, Senior Admin |
| **Application Administrator** | Module configuration, user management, no server access | Department Heads |
| **Security Administrator** | User/groups management, access control configuration | Security Officer |
| **Database Administrator** | Database operations, backup/restore | DBA |

### 1.5 Safety and Security Warnings

**⚠️ CRITICAL WARNINGS:**

1. **Never modify production data without backup**
   - Always create a backup before making significant changes
   - Test changes in staging environment first
   - Document all modifications

2. **Never share administrator credentials**
   - Each administrator should have individual accounts
   - Use sudo privileges for elevated access
   - Enable audit logging for all admin actions

3. **Never disable security features**
   - Keep two-factor authentication enabled
   - Maintain IP restrictions for admin access
   - Regular security patches are mandatory

4. **Never expose database directly to internet**
   - Database should only be accessible via application server
   - Use VPN for remote database administration
   - Firewall rules must restrict database port access

5. **Never store passwords in plain text**
   - All passwords must be encrypted
   - Use environment variables for sensitive configuration
   - Rotate passwords every 90 days

**Safety Procedures:**
- Always verify backup integrity before major operations
- Use transaction rollback for database modifications
- Test disaster recovery procedures quarterly
- Maintain audit logs for compliance

---

## 2. SYSTEM ADMINISTRATION BASICS

### 2.1 Understanding Odoo Architecture

Odoo 19 Community Edition follows a multi-tier architecture that separates presentation, business logic, and data layers.

**Architecture Overview:**

The system consists of four main layers:
1. **Client Layer:** Web browsers, mobile apps, external systems
2. **Web Server Layer:** Nginx for SSL termination and static file serving
3. **Application Layer:** Odoo server with ORM, workflow, and report engines
4. **Data Layer:** PostgreSQL 15 database with tables, indexes, and functions

**Key Components:**
| Component | Technology | Purpose |
|-----------|------------|---------|
| Web Server | Nginx | Reverse proxy, SSL termination, static file serving |
| Application Server | Python 3.11 + Odoo 19 | Business logic, ORM, workflow |
| Database | PostgreSQL 15 | Data persistence, ACID compliance |
| Cache | Redis | Session storage, caching |
| Queue | Odoo Cron | Background job processing |

**Smart Distribution Module Architecture (v2.0 3-Tier Strategy):**

*Tier 1 — Odoo 19 CE Core:* Sales, Purchase, Inventory, MRP, Accounting, HR, CRM (configured, not customized)

*Tier 2 — OCA Community Modules:*
| Module | Purpose | Source |
|--------|---------|--------|
| account_credit_control | Credit control policies & dunning | OCA/credit-control |
| partner_credit_limit | Partner credit limit enforcement | OCA/credit-control |
| base_tier_validation | Multi-tier approval workflows | OCA/server-ux |
| OpenHRMS payroll modules | Bangladesh-compliant payroll | OCA/payroll |

*Tier 3 — Custom (sd_*) Modules:*
| Module | Purpose | Status |
|--------|---------|--------|
| sd_lc_management | Letter of Credit lifecycle | Custom |
| sd_landing_cost | Bangladesh customs calculations | Custom |
| sd_bangladesh_vat | VAT/AIT compliance | Custom |
| sd_mobile_sales | Field sales force automation | Custom |
| sd_reports_dashboard | Custom reports and KPI dashboards | Custom |

> **v2.0 Note:** Credit control is now provided by OCA `account_credit_control` + `partner_credit_limit` (replacing the former `sd_credit_control`). Approval workflows use OCA `base_tier_validation`. Expiry tracking uses native Odoo 19 `product_expiry`. See Technology Stack v2.0 for full mapping.

### 2.2 Admin User Privileges

Administrator users have elevated privileges that allow system-wide configuration and management.

**Standard Admin Group (base.group_system):**
- Access to Settings menu
- User and group management
- Module installation and updates
- System parameter configuration
- Technical features access

**Superuser (UID 1):**
- Bypass all access rights checks
- Direct database manipulation
- System-level configuration
- Cannot be deleted or deactivated

**Privilege Hierarchy:**
```
Superuser (UID 1)
    |
    ├── System Administrator (group_system)
    │       ├── User Management
    │       ├── Module Management
    │       ├── System Configuration
    │       └── Technical Features
    │
    ├── Application Administrator
    │       ├── Module-specific configuration
    │       ├── Business rules setup
    │       └── Report customization
    │
    └── Security Administrator
            ├── Access rights management
            ├── Record rules configuration
            └── Audit log review
```

**Checking Admin Status:**
```python
# Via Odoo Shell
env.user.has_group('base.group_system')  # Returns True for admins
env.user.id == 1  # Returns True for superuser
```

### 2.3 Developer Mode Activation

Developer mode (also called Debug mode) unlocks advanced administrative features necessary for system configuration and troubleshooting.

**Method 1: Via URL Parameter**
```
https://erp.smartdistributionbd.com/web?debug=1
```

**Method 2: Via Settings Menu**
1. Navigate to **Settings → General Settings**
2. Scroll to **Developer Tools** section
3. Click **Activate Developer Mode**

**Method 3: Via Command Palette**
1. Press `Ctrl + K` (or click the magnifying glass icon)
2. Type `debug`
3. Select **Activate Debug Mode**

**Developer Mode Indicators:**
- Debug menu appears in top navigation bar
- Technical menu items become visible
- Additional information in form views (external ID, model name)
- Access to fields_view_get and other technical functions

**⚠️ Security Warning:** Developer mode exposes sensitive system information. Always disable it in production for regular users.

### 2.4 System Settings Navigation

The Settings application is the central hub for system configuration.

**Main Settings Categories:**

| Category | Location | Purpose |
|----------|----------|---------|
| General Settings | Settings → General | Company info, multi-company, languages |
| Users & Companies | Settings → Users | User management, groups, companies |
| Technical | Settings → Technical | Advanced configuration (Debug mode) |
| Apps | Apps menu | Module management |
| Discuss | Discuss → Settings | Email, chat, notifications |

**Navigation Quick Reference:**
```
Settings
├── General Settings
│   ├── Company Information
│   ├── Multi-company
│   ├── Multi-currency
│   └── Languages
│
├── Users & Companies
│   ├── Users
│   ├── Groups
│   └── Companies
│
└── Technical (Debug Mode)
    ├── Database Structure
    ├── Automation
    ├── Email
    ├── System Parameters
    └── Scheduled Actions
```

**Keyboard Shortcuts:**
| Shortcut | Action |
|----------|--------|
| `Alt + S` | Save current record |
| `Alt + N` | Create new record |
| `Alt + D` | Discard changes |
| `Ctrl + K` | Open command palette |
| `Alt + B` | Go back to list view |

### 2.5 Technical Menu Access

The Technical menu becomes available in Developer mode and provides access to low-level system configuration.

**Technical Menu Structure:**
```
Technical
├── Database Structure
│   ├── Models          # View all database models
│   ├── Fields          # View all fields
│   ├── Views           # XML view definitions
│   └── Sequences       # ID sequences
│
├── Automation
│   ├── Scheduled Actions   # Cron jobs
│   ├── Automated Actions   # Server actions, rules
│   └── Server Actions      # Custom actions
│
├── Email
│   ├── Templates           # Email templates
│   ├── Servers             # SMTP server config
│   └── Alias Domains       # Email alias setup
│
├── User Interface
│   ├── Views               # All view definitions
│   ├── Actions             # Window actions
│   └── Menu Items          # Menu structure
│
├── System Parameters       # Key-value configuration
│
└── Security
    ├── Access Rights       # Model-level permissions
    ├── Record Rules        # Row-level security
    └── Access Control Lists # Field-level permissions
```

**Critical Technical Settings:**

| Parameter | Path | Purpose |
|-----------|------|---------|
| Web Base URL | System Parameters → web.base.url | Main application URL |
| Session Timeout | System Parameters → session.max_age | Session duration (seconds) |
| Attachment Storage | System Parameters → ir_attachment.location | File storage location |
| Debug Mode | System Parameters → debug_mode | Developer mode toggle |

### 2.6 Debug Mode Features

Debug mode provides powerful tools for system administration and troubleshooting.

**Available Debug Features:**

| Feature | Access Method | Purpose |
|---------|---------------|---------|
| **View Metadata** | Form view → Debug menu → View Metadata | See record metadata |
| **Manage Views** | Form view → Debug menu → Edit View: Form | Modify view XML |
| **Fields View Get** | Form view → Debug menu → Fields View Get | View raw view definition |
| **Set Defaults** | Field → Debug menu → Set Default | Set field defaults |
| **View Logs** | Debug menu → View Logs | System log access |
| **Become Superuser** | Debug menu → Become Superuser | Elevate privileges |
| **Open View** | List view → Debug menu → Open View | View technical details |

**Debug Mode Commands (Browser Console):**
```javascript
// Get current context
odoo.__DEBUG__.services['web.rpc']._rpc({
    route: '/web/dataset/call_kw',
    params: {
        model: 'res.users',
        method: 'read',
        args: [[odoo.session_info.uid], ['name', 'login']],
        kwargs: {}
    }
});

// Reload page with debug mode
window.location.href = window.location.href.replace('?', '?debug=1&');
```

**Performance Monitoring in Debug Mode:**
1. Access **Settings → Technical → Scheduled Actions** for cron jobs
2. Check **Settings → Technical → Automation → Automated Actions** for performance-heavy rules
3. Use PostgreSQL pgAdmin to monitor slow queries

---

## 3. USER MANAGEMENT

### 3.1 Creating New Users

User management is a critical administrative function in Smart Distribution ERP. This section covers complete user lifecycle management.

**User Creation Process:**

**Step 1: Navigate to Users Menu**
```
Settings → Users & Companies → Users
```

**Step 2: Create New User**
1. Click **Create** button
2. Fill in required information:

| Field | Description | Example |
|-------|-------------|---------|
| Name | Full name of user | Mohammad Rahman |
| Email | Login email address | m.rahman@smartdistributionbd.com |
| Phone | Contact number | +880 1712-345678 |
| Company | Primary company | Smart Distribution (Pvt.) Ltd |

**Step 3: Configure Access Rights**

Select appropriate user types based on role:

| User Type | Access Level | Typical Roles |
|-----------|--------------|---------------|
| **Internal User** | Standard access | Employees, Staff |
| **Portal** | Limited customer/supplier access | Vendors, Customers |
| **Public** | Website visitors | Public website users |

**Step 4: Assign Groups**

Smart Distribution User Groups:

| Department | Groups to Assign | Description |
|------------|------------------|-------------|
| **Sales** | Sales/User, CRM/User | Sales operations |
| **Procurement** | Purchase/User, Inventory/User | Buying, receiving |
| **Warehouse** | Inventory/User, Barcode/User | Stock management |
| **Finance** | Accounting/Adviser, Invoicing/Billing | Financial operations |
| **HR** | HR Officer, Employee/Manager | Human resources |
| **Management** | Administration/Settings, All Modules | Full access |

**Step 5: Set Preferences**

| Preference | Options | Default |
|------------|---------|---------|
| Language | English, Bengali (if installed) | English |
| Timezone | Asia/Dhaka | Asia/Dhaka |
| Notifications | By Email, By Odoo, None | By Odoo |
| Signature | Auto-populated from template | Company standard |

**Step 6: Save and Send Invitation**

```python
# Programmatic user creation via Odoo Shell
new_user = env['res.users'].create({
    'name': 'New Employee',
    'login': 'new.employee@smartdistributionbd.com',
    'password': 'TempPass123!',  # User should change on first login
    'company_id': env.ref('base.main_company').id,
    'company_ids': [(6, 0, [env.ref('base.main_company').id])],
    'groups_id': [(6, 0, [
        env.ref('base.group_user').id,
        env.ref('sales.group_sale_salesman').id,
    ])],
    'tz': 'Asia/Dhaka',
    'lang': 'en_US',
})
```

### 3.2 Assigning User Roles

Role-based access control (RBAC) ensures users have appropriate permissions for their job functions.

**Understanding Groups:**

Groups define what users can see and do in the system. Odoo uses a hierarchical permission model.

**Smart Distribution Role Matrix:**

| Role | Sales | Purchase | Inventory | Accounting | HR |
|------|-------|----------|-----------|------------|-----|
| **Sales Executive** | User | - | User | - | - |
| **Sales Manager** | Manager | - | User | - | - |
| **Procurement Officer** | - | User | User | - | - |
| **Warehouse Staff** | - | - | User | - | - |
| **Warehouse Manager** | - | - | Manager | - | - |
| **Accountant** | - | - | - | Billing | - |
| **Finance Manager** | - | - | - | Adviser | - |
| **HR Officer** | - | - | - | - | Officer |
| **System Admin** | Manager | Manager | Manager | Adviser | Manager |

**Assigning Groups to Users:**

1. Open user record
2. Go to **Access Rights** tab
3. Select appropriate groups for each application

```xml
<!-- Example group assignment via XML -->
<record id="user_sales_manager" model="res.users">
    <field name="groups_id" eval="[
        (4, ref('base.group_user')),
        (4, ref('sales.group_sale_manager')),
        (4, ref('stock.group_stock_user')),
        (4, ref('account.group_account_invoice')),
    ]"/>
</record>
```

**Creating Custom Roles:**

For Smart Distribution-specific roles, create custom groups:

```python
# Via Odoo Shell - Create custom group
env['res.groups'].create({
    'name': 'LC Management / Officer',
    'category_id': env.ref('base.module_category_hidden').id,
    'implied_ids': [(4, env.ref('base.group_user').id)],
    'comment': 'Can create and manage LCs, view reports',
})
```

### 3.3 Managing User Groups

Groups are the foundation of Odoo's security model. Understanding group management is essential for system security.

**Group Hierarchy:**
```
Parent Group
    └── Child Group (inherits parent permissions)
            └── Grandchild Group
```

**Key Group Properties:**

| Property | Description |
|----------|-------------|
| **Name** | Display name of the group |
| **Application** | Category for organizing groups |
| **Implied Groups** | Groups that are automatically included |
| **Users** | Direct members of this group |
| **Menus** | Menu items visible to group members |
| **Access Rights** | Model-level permissions |
| **Rules** | Record-level security filters |

**Viewing All Groups:**
```
Settings → Users & Companies → Groups
```

**Smart Distribution Custom Groups:**

| Group Name | Implied Groups | Purpose |
|------------|----------------|---------|
| LC / Officer | base.group_user | Create and manage LCs |
| LC / Manager | LC Officer + Purchase Manager | Approve LCs, view all |
| Landing Cost / User | Inventory User | Calculate landed costs |
| Credit Control / Officer | Accounting Billing | Manage credit limits |
| Mobile Sales / Field Rep | Sales User | Mobile app access |

**Creating a New Group:**

1. Navigate to **Settings → Users & Companies → Groups**
2. Click **Create**
3. Fill in details

```xml
<record id="group_lc_officer" model="res.groups">
    <field name="name">Officer</field>
    <field name="category_id" ref="module_category_lc_management"/>
    <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
    <field name="comment">LC Officers can create and manage Letters of Credit</field>
</record>
```

### 3.4 Setting Up Access Rights

Access rights define what operations users can perform on each model (database table).

**Access Right Levels:**

| Permission | Code | Description |
|------------|------|-------------|
| **Read** | perm_read | View records |
| **Write** | perm_write | Edit records |
| **Create** | perm_create | Create new records |
| **Delete** | perm_unlink | Delete records |

**Access Rights Configuration:**

Navigate to: **Settings → Technical → Security → Access Rights**

**Standard Access Rights Example:**

| Model | Group | Read | Write | Create | Delete |
|-------|-------|------|-------|--------|--------|
| res.partner | Sales / User | Yes | Yes | Yes | No |
| sale.order | Sales / User | Yes | Yes | Yes | No |
| sale.order | Sales / Manager | Yes | Yes | Yes | Yes |
| account.move | Accounting / Billing | Yes | Yes | Yes | No |
| account.move | Accounting / Adviser | Yes | Yes | Yes | Yes |

**Creating Access Rights via CSV:**

Create `ir.model.access.csv`:
```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_lc_management_user,LC Management User,model_lc_management,group_lc_user,1,1,1,0
access_lc_management_manager,LC Management Manager,model_lc_management,group_lc_manager,1,1,1,1
access_lc_line_user,LC Line User,model_lc_line,group_lc_user,1,1,1,0
access_lc_line_manager,LC Line Manager,model_lc_line,group_lc_manager,1,1,1,1
```

**Via Odoo Shell:**
```python
# Grant access rights programmatically
env['ir.model.access'].create({
    'name': 'LC Management User Access',
    'model_id': env.ref('sd_lc_management.model_lc_management').id,
    'group_id': env.ref('sd_lc_management.group_lc_user').id,
    'perm_read': True,
    'perm_write': True,
    'perm_create': True,
    'perm_unlink': False,
})
```

### 3.5 Password Policies

Strong password policies are essential for system security. Odoo provides built-in password policy configuration.

**Password Policy Settings:**

Navigate to: **Settings → General Settings → Password Policy**

| Setting | Default | Recommended |
|---------|---------|-------------|
| Minimum Password Length | 8 | 12 |
| Require Uppercase | Yes | Yes |
| Require Lowercase | Yes | Yes |
| Require Numbers | Yes | Yes |
| Require Special Characters | No | Yes |

**Configuring via System Parameters:**

| Parameter | Description | Value |
|-----------|-------------|-------|
| auth_password_policy.minlength | Minimum length | 12 |
| auth_password_policy.uppercase | Require uppercase | true |
| auth_password_policy.lowercase | Require lowercase | true |
| auth_password_policy.digits | Require numbers | true |
| auth_password_policy.special | Require special chars | true |

**Command Line Configuration:**
```python
# Via Odoo Shell
env['ir.config_parameter'].set_param('auth_password_policy.minlength', '12')
env['ir.config_parameter'].set_param('auth_password_policy.uppercase', 'true')
env['ir.config_parameter'].set_param('auth_password_policy.special', 'true')
```

### 3.6 Multi-Company User Setup

Smart Distribution may operate multiple companies or branches. Users can be configured to access multiple companies.

**Multi-Company Configuration:**

**Step 1: Enable Multi-Company**
```
Settings → General Settings → Multi-companies → Enable
```

**Step 2: Create Companies**
```
Settings → Users & Companies → Companies → Create
```

**Step 3: Configure User for Multi-Company**

1. Open user record
2. Set **Allowed Companies** (multi-select)
3. Set **Default Company**

```python
# Multi-company user via Odoo Shell
user = env['res.users'].browse(user_id)
user.write({
    'company_ids': [(6, 0, [
        env.ref('base.main_company').id,
        env.ref('sd_multi_company.company_branch_dhaka').id,
        env.ref('sd_multi_company.company_branch_chittagong').id,
    ])],
    'company_id': env.ref('base.main_company').id,
})
```

**Company Switching:**

Users can switch between allowed companies using the company switcher in the top navigation bar.

### 3.7 Deactivating Users

When employees leave the organization, their user accounts should be deactivated rather than deleted to preserve audit trails.

**Deactivation Process:**

**Step 1: Prepare for Deactivation**
1. Review user's open activities:
   - Active sales orders
   - Pending approvals
   - Assigned tasks
   - Open inventory operations

**Step 2: Reassign Work**
- Transfer ownership of records to manager
- Reassign open opportunities
- Update approval delegates

**Step 3: Deactivate User**

1. Navigate to **Settings → Users & Companies → Users**
2. Open user record
3. Uncheck **Active** checkbox
4. Save

```python
# Deactivate user via Odoo Shell
user = env['res.users'].search([('login', '=', 'user.to.deactivate@smartdistributionbd.com')])
user.write({'active': False})

# Verify deactivation
print(f"User {user.name} active status: {user.active}")
```

**⚠️ Important:** Never delete users who have created records in the system. Deactivation preserves referential integrity and audit history.

### 3.8 User Activity Monitoring

Monitoring user activity is essential for security, compliance, and performance analysis.

**Activity Monitoring Tools:**

**1. Login History:**
```python
# View recent logins via Odoo Shell
logins = env['res.users.log'].search([], order='create_date desc', limit=50)
for log in logins:
    print(f"{log.create_date}: {log.user_id.name} - {log.ip}")
```

**2. Audit Trail:**
Navigate to: **Settings → Technical → Audit → Audit Logs** (requires audit module)

**Monitoring Reports:**

| Report | Purpose | Access |
|--------|---------|--------|
| User Login History | Track system access | Technical → Audit |
| Record Changes | Track data modifications | Form view → View Log |
| Mail Statistics | Email sending tracking | Technical → Email |
| Scheduled Actions | Cron job execution | Technical → Automation |

### 3.9 Password Resets

Administrators can reset passwords for users who have forgotten their credentials.

**Password Reset Methods:**

**Method 1: Via User Interface**
1. Navigate to **Settings → Users & Companies → Users**
2. Open user record
3. Click **Action → Change Password**
4. Enter new password
5. Click **Change Password**

**Method 2: Via Odoo Shell**
```python
# Reset password for specific user
user = env['res.users'].search([('login', '=', 'user@smartdistributionbd.com')])
user.write({'password': 'NewTempPass123!'})

# Force password change on next login
user.write({'password_write_date': False})
```

**Method 3: Self-Service Password Reset**

Enable on login page:
```
Settings → General Settings → Password Reset → Allow Password Reset
```

### 3.10 Bulk User Import

For initial system setup or bulk employee onboarding, use the import functionality.

**Preparing Import File:**

Create CSV file with required columns:
```csv
name,login,email,company_id/id,groups_id/id,active,lang,tz
"Mohammad Rahman","m.rahman@smartdistributionbd.com","m.rahman@smartdistributionbd.com","base.main_company","base.group_user,sales.group_sale_salesman",1,"en_US","Asia/Dhaka"
"Fatima Begum","f.begum@smartdistributionbd.com","f.begum@smartdistributionbd.com","base.main_company","base.group_user,purchase.group_purchase_user",1,"en_US","Asia/Dhaka"
```

**Import Process:**

1. Navigate to **Settings → Users & Companies → Users**
2. Click **Favorites → Import records**
3. Upload CSV file
4. Map columns to Odoo fields
5. Click **Test** to validate
6. Click **Import** to complete

---

## 4. SECURITY ADMINISTRATION

### 4.1 Security Groups Configuration

Security groups are the foundation of access control in Odoo. Proper configuration ensures data security and compliance.

**Group Configuration Best Practices:**

1. **Principle of Least Privilege:** Grant minimum necessary permissions
2. **Role-Based Access:** Organize by job function
3. **Regular Review:** Audit group memberships quarterly
4. **Documentation:** Maintain group purpose documentation

**Smart Distribution Security Groups:**

| Category | Group | Purpose |
|----------|-------|---------|
| **Base** | Employee | Basic system access |
| **Sales** | Sales User | Create quotations and orders |
| **Sales** | Sales Manager | Full sales management |
| **Purchase** | Purchase User | Create RFQs and POs |
| **Purchase** | Purchase Manager | Approve purchases |
| **Inventory** | Inventory User | Stock operations |
| **Inventory** | Inventory Manager | Full warehouse control |
| **Accounting** | Billing | Create invoices |
| **Accounting** | Adviser | Full financial access |
| **Custom** | LC Officer | Letter of Credit management |
| **Custom** | Landing Cost User | Customs cost calculations |

**Creating Security Groups:**

```xml
<!-- Module: security/sd_security_groups.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Category -->
    <record id="module_category_smart_distribution" model="ir.module.category">
        <field name="name">Smart Distribution</field>
        <field name="description">Smart Distribution Custom Modules</field>
        <field name="sequence">50</field>
    </record>

    <!-- LC Management Groups -->
    <record id="group_lc_user" model="res.groups">
        <field name="name">User</field>
        <field name="category_id" ref="module_category_smart_distribution"/>
        <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
        <field name="comment">Can create and manage own LCs</field>
    </record>

    <record id="group_lc_manager" model="res.groups">
        <field name="name">Manager</field>
        <field name="category_id" ref="module_category_smart_distribution"/>
        <field name="implied_ids" eval="[(4, ref('group_lc_user'))]"/>
        <field name="users" eval="[(4, ref('base.user_admin'))]"/>
        <field name="comment">Can manage all LCs and approve amendments</field>
    </record>
</odoo>
```

### 4.2 Record-Level Security Rules

Record rules (also called domain rules) control which records users can see based on dynamic conditions.

**Understanding Record Rules:**

| Element | Description |
|---------|-------------|
| **Model** | The database table this rule applies to |
| **Domain** | Python expression filtering records |
| **Groups** | Which user groups this rule applies to |
| **Global** | If true, applies to all users |

**Standard Record Rules:**

| Model | Rule | Purpose |
|-------|------|---------|
| sale.order | `[('user_id', '=', user.id)]` | Users see only their orders |
| sale.order | `[('user_id', 'in', [user.id, False])]` | Users see own + unassigned |
| account.move | `[('company_id', 'in', company_ids)]` | Company isolation |

**Creating Record Rules:**

```xml
<!-- Sales: Users see only their own quotations -->
<record id="sale_order_user_rule" model="ir.rule">
    <field name="name">Sales Order: User sees own</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">[('user_id', '=', user.id)]</field>
    <field name="groups" eval="[(4, ref('sales.group_sale_salesman'))]"/>
    <field name="perm_read" eval="True"/>
    <field name="perm_write" eval="True"/>
    <field name="perm_create" eval="True"/>
    <field name="perm_unlink" eval="False"/>
</record>

<!-- Sales: Managers see all -->
<record id="sale_order_manager_rule" model="ir.rule">
    <field name="name">Sales Order: Manager sees all</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="domain_force">[(1, '=', 1)]</field>
    <field name="groups" eval="[(4, ref('sales.group_sale_manager'))]"/>
</record>
```

### 4.3 Field-Level Access Control

Field-level security controls visibility and editability of individual fields within records.

**Field Access Methods:**

1. **groups attribute on fields (XML/Python):**
```python
secret_field = fields.Char(
    string='Confidential Information',
    groups='base.group_system',
)
```

**Smart Distribution Field Security:**

| Model | Field | Groups | Access |
|-------|-------|--------|--------|
| res.partner | credit_limit | Accounting/Manager | Read/Write |
| res.partner | vat_number | All Users | Read |
| lc.management | bank_charges | LC/Manager | Read/Write |
| lc.management | supplier_cost | Purchase/Manager | Read/Write |
| hr.employee | private_address | HR/Manager | Read/Write |

### 4.4 Two-Factor Authentication Setup

Two-factor authentication (2FA) adds an additional layer of security for user authentication.

**Odoo CE Limitations:**

Standard Odoo 19 CE does not include built-in 2FA. Implement using:
1. Custom module with TOTP support
2. OAuth integration with 2FA-enabled provider
3. External authentication proxy

**OAuth with 2FA:**

Configure OAuth provider with 2FA:
```
Settings → Users & Companies → OAuth Providers
```

Supported providers with 2FA:
- Google Workspace
- Microsoft Azure AD
- Auth0
- Okta

### 4.5 Session Management

Session management controls user session behavior, timeouts, and concurrent login restrictions.

**Session Configuration:**

| Parameter | Description | Default | Recommended |
|-----------|-------------|---------|-------------|
| session.max_age | Session lifetime (seconds) | 86400 (24h) | 28800 (8h) |
| session.max_inactivity | Inactivity timeout | 3600 (1h) | 1800 (30min) |

**Setting Session Parameters:**

```python
# Via Odoo Shell
env['ir.config_parameter'].set_param('session.max_age', '28800')
env['ir.config_parameter'].set_param('session.max_inactivity', '1800')
```

### 4.6 IP Restriction

IP restriction limits system access to specific network addresses or ranges.

**Implementation via Nginx Configuration (Recommended):**
```nginx
# /etc/nginx/sites-available/erp.smartdistributionbd.com
server {
    listen 443 ssl;
    server_name erp.smartdistributionbd.com;
    
    # Allow office IPs
    allow 103.200.XX.XX/24;  # Office network
    allow 123.49.XX.XX;      # VPN IP
    
    # Deny all others
    deny all;
    
    location / {
        proxy_pass http://localhost:8069;
    }
}
```

### 4.7 Audit Logging Configuration

Audit logging tracks all changes to critical data for compliance and security purposes.

**Enabling Audit Logging:**

Install OCA auditlog module:
```bash
# Download OCA auditlog module
cd /opt/odoo/addons
git clone https://github.com/OCA/server-tools.git
```

**Configure Audit Rules:**
```python
# Create audit rule via Odoo Shell
env['auditlog.rule'].create({
    'name': 'LC Management Audit',
    'model_id': env.ref('sd_lc_management.model_lc_management').id,
    'log_create': True,
    'log_read': False,
    'log_write': True,
    'log_unlink': True,
    'log_type': 'full',
    'state': 'subscribed',
})
```

**Critical Models to Audit:**

| Model | Events | Reason |
|-------|--------|--------|
| res.partner | Create, Write, Unlink | Customer/Vendor changes |
| sale.order | Create, Write, Unlink | Sales transaction audit |
| purchase.order | Create, Write, Unlink | Purchase audit trail |
| account.move | Create, Write | Financial records |
| lc.management | All | Compliance requirement |
| res.users | Create, Write, Unlink | User management audit |

### 4.8 Security Best Practices

**Authentication Security:**

1. **Enforce Strong Passwords:**
   - Minimum 12 characters
   - Mix of uppercase, lowercase, numbers, symbols
   - Password expiration (90 days)

2. **Use HTTPS Only:**
```nginx
# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name erp.smartdistributionbd.com;
    return 301 https://$server_name$request_uri;
}
```

**Authorization Security:**

1. **Regular Access Reviews:**
   - Quarterly review of user groups
   - Monthly review of admin accounts
   - Immediate removal of terminated employees

2. **Segregation of Duties:**
   - No single user can create and approve same transaction
   - Financial approvers cannot be data entry clerks
   - Admin accounts separate from operational accounts

**Security Checklist:**

- [ ] HTTPS enforced with valid SSL certificate
- [ ] Password policy configured (min 12 chars, complexity)
- [ ] Session timeout set (30 min inactivity)
- [ ] IP restrictions configured for admin access
- [ ] 2FA enabled for admin accounts
- [ ] Audit logging enabled for critical models
- [ ] Database backups encrypted
- [ ] Security patches applied monthly
- [ ] User access reviewed quarterly
- [ ] Failed login monitoring enabled

---

## 5. MODULE MANAGEMENT

### 5.1 Installing Modules

Odoo modules extend system functionality. Proper installation procedures ensure system stability.

**Pre-Installation Checklist:**

- [ ] Create database backup
- [ ] Review module dependencies
- [ ] Check compatibility with current Odoo version
- [ ] Verify available disk space (minimum 1GB free)
- [ ] Review module documentation
- [ ] Test in staging environment

**Installation via Command Line:**

```bash
# Install module via Odoo CLI
sudo -u odoo /opt/odoo/odoo-bin \
    -c /etc/odoo/odoo.conf \
    -d smart_distribution_prod \
    -i module_name \
    --stop-after-init

# Install multiple modules
sudo -u odoo /opt/odoo/odoo-bin \
    -c /etc/odoo/odoo.conf \
    -d smart_distribution_prod \
    -i module1,module2,module3 \
    --stop-after-init
```

**Installing Custom Modules:**

1. Copy module to addons directory:
```bash
sudo cp -r /path/to/sd_custom_module /opt/odoo/addons/
sudo chown -R odoo:odoo /opt/odoo/addons/sd_custom_module
```

2. Update addons path in `odoo.conf`:
```ini
addons_path = /opt/odoo/addons,/opt/odoo/custom-addons
```

### 5.2 Updating Modules

Module updates apply bug fixes, security patches, and new features.

**Update Process:**

1. **Create Backup:**
```bash
# Database backup before update
sudo -u postgres pg_dump smart_distribution_prod > /backup/pre_update_$(date +%Y%m%d_%H%M%S).sql
```

2. **Update Module:**
```bash
# Update specific module
sudo -u odoo /opt/odoo/odoo-bin \
    -c /etc/odoo/odoo.conf \
    -d smart_distribution_prod \
    -u module_name \
    --stop-after-init
```

3. **Restart Odoo:**
```bash
sudo systemctl restart odoo
```

### 5.3 Uninstalling Modules

Module uninstallation removes functionality and associated data.

**⚠️ Warning:** Uninstalling modules may delete data. Always backup first.

**Uninstallation Process:**

1. **Backup Database:**
```bash
sudo -u postgres pg_dump smart_distribution_prod > /backup/pre_uninstall_$(date +%Y%m%d_%H%M%S).sql
```

2. **Uninstall via CLI:**
```bash
sudo -u odoo /opt/odoo/odoo-bin \
    -c /etc/odoo/odoo.conf \
    -d smart_distribution_prod \
    --uninstall module_name \
    --stop-after-init
```

### 5.4 Module Dependencies

Understanding module dependencies is crucial for stable system operation.

**Dependency Types:**

| Dependency | Description | Example |
|------------|-------------|---------|
| **depends** | Required for installation | `['base', 'sale']` |
| **data** | XML/CSV files to load | Views, data files |
| **demo** | Demo data files | Sample records |

**Viewing Dependencies:**

```python
# List module dependencies
module = env['ir.module.module'].search([('name', '=', 'sd_lc_management')])
print(f"Dependencies: {module.dependencies_id.mapped('name')}")
```

### 5.5 Custom Module Deployment

Deploying custom Smart Distribution modules requires careful procedures.

**Deployment Package Structure:**
```
sd_module_name/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── model_name.py
├── views/
│   └── view_name.xml
├── security/
│   ├── ir.model.access.csv
│   └── security_groups.xml
├── data/
│   └── data_file.xml
├── static/
│   └── description/
│       └── icon.png
└── i18n/
    └── bn.po
```

**Production Deployment:**
```bash
# Maintenance mode
sudo -u odoo /opt/odoo/odoo-bin shell -c /etc/odoo/odoo.conf -d smart_distribution_prod
>>> env['ir.config_parameter'].set_param('maintenance_mode', 'True')
>>> env.cr.commit()

# Deploy module
git pull origin main
sudo systemctl restart odoo

# Update module
sudo -u odoo /opt/odoo/odoo-bin -c /etc/odoo/odoo.conf -d smart_distribution_prod -u sd_module_name --stop-after-init

# Disable maintenance mode
sudo -u odoo /opt/odoo/odoo-bin shell -c /etc/odoo/odoo.conf -d smart_distribution_prod
>>> env['ir.config_parameter'].set_param('maintenance_mode', 'False')
>>> env.cr.commit()
```

### 5.6 Module Version Management

Version management tracks module updates and ensures compatibility.

**Version Numbering (Semantic Versioning):**
```
Version: MAJOR.MINOR.PATCH
Example: 1.2.3

MAJOR: Incompatible API changes
MINOR: Added functionality (backward compatible)
PATCH: Bug fixes (backward compatible)
```

**__manifest__.py Version:**
```python
{
    'name': 'Smart Distribution LC Management',
    'version': '19.0.1.2.3',
    'category': 'Custom',
    'author': 'Unisoft Solutions',
    'depends': ['base', 'purchase', 'account'],
    'data': [...],
    'installable': True,
    'application': True,
    'auto_install': False,
}
```

### 5.7 Third-Party Module Integration

Third-party modules extend functionality but require careful evaluation.

**Module Sources:**

| Source | Quality | Support |
|--------|---------|---------|
| OCA (Odoo Community Association) | High | Community |
| Odoo App Store | Varies | Vendor |
| GitHub | Varies | Varies |
| Custom Development | Controlled | Vendor |

**Evaluation Criteria:**

Before installing third-party modules:
- [ ] Compatible with Odoo 19
- [ ] Active maintenance (commits within 6 months)
- [ ] Good documentation
- [ ] Positive reviews/ratings
- [ ] Source code review passed
- [ ] Security audit completed

### 5.8 OCA Modules Installation

The Odoo Community Association provides high-quality, open-source modules.

**OCA Repositories for Smart Distribution:**

```bash
# Create OCA directory
mkdir -p /opt/odoo/oca-addons
cd /opt/odoo/oca-addons

# Clone relevant repositories
git clone https://github.com/OCA/server-tools.git
git clone https://github.com/OCA/web.git
git clone https://github.com/OCA/reporting-engine.git
git clone https://github.com/OCA/social.git
git clone https://github.com/OCA/server-ux.git

# Set ownership
sudo chown -R odoo:odoo /opt/odoo/oca-addons
```

**Recommended OCA Modules:**

| Module | Purpose | Status |
|--------|---------|--------|
| auditlog | Audit logging | Recommended |
| auto_backup | Automated backups | Recommended |
| base_technical_features | Technical menu access | Recommended |
| web_responsive | Mobile-friendly UI | Recommended |
| report_xlsx | Excel report generation | Recommended |

---

## 6. DATABASE MANAGEMENT

### 6.1 Database Backup (GUI and CLI)

Regular database backups are essential for disaster recovery.

**CLI Backup using pg_dump:**

```bash
# Basic backup
sudo -u postgres pg_dump smart_distribution_prod > /backup/sd_backup_$(date +%Y%m%d_%H%M%S).sql

# Compressed backup
sudo -u postgres pg_dump -Fc smart_distribution_prod > /backup/sd_backup_$(date +%Y%m%d_%H%M%S).dump

# Backup with verbose output
sudo -u postgres pg_dump -v -Fc smart_distribution_prod > /backup/sd_backup.dump 2> /backup/backup.log
```

**Complete Backup Script:**

```bash
#!/bin/bash
# /opt/odoo/scripts/backup.sh

BACKUP_DIR="/backup/odoo"
DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="smart_distribution_prod"
FILESTORE_DIR="/opt/odoo/data/filestore"
RETENTION_DAYS=30

# Create backup directory
mkdir -p $BACKUP_DIR

# Database backup
echo "Backing up database..."
sudo -u postgres pg_dump -Fc $DB_NAME > $BACKUP_DIR/${DB_NAME}_${DATE}.dump

# Filestore backup
echo "Backing up filestore..."
tar -czf $BACKUP_DIR/filestore_${DATE}.tar.gz -C $FILESTORE_DIR $DB_NAME

# Create combined backup
echo "Creating combined archive..."
tar -czf $BACKUP_DIR/complete_backup_${DATE}.tar.gz \
    -C $BACKUP_DIR \
    ${DB_NAME}_${DATE}.dump \
    filestore_${DATE}.tar.gz

# Clean up individual files
rm $BACKUP_DIR/${DB_NAME}_${DATE}.dump
rm $BACKUP_DIR/filestore_${DATE}.tar.gz

# Remove old backups
find $BACKUP_DIR -name "complete_backup_*.tar.gz" -mtime +$RETENTION_DAYS -delete

echo "Backup completed: complete_backup_${DATE}.tar.gz"
```

**Automated Backup:**

```bash
# Add to crontab
crontab -e

# Daily backup at 2 AM
0 2 * * * /opt/odoo/scripts/backup.sh >> /var/log/odoo/backup.log 2>&1
```

### 6.2 Database Restore

Restoring from backup recovers data after system failure or data corruption.

**Restore Process:**

1. **Stop Odoo:**
```bash
sudo systemctl stop odoo
```

2. **Create Empty Database:**
```bash
sudo -u postgres createdb -O odoo smart_distribution_restore
```

3. **Restore from SQL:**
```bash
# Plain SQL restore
sudo -u postgres psql smart_distribution_restore < /backup/sd_backup_20260204_020000.sql

# Custom format restore
sudo -u postgres pg_restore -d smart_distribution_restore /backup/sd_backup_20260204_020000.dump
```

4. **Restore Filestore:**
```bash
# Extract filestore
cd /opt/odoo/data/filestore
tar -xzf /backup/filestore_20260204_020000.tar.gz

# Set correct ownership
sudo chown -R odoo:odoo /opt/odoo/data/filestore
```

5. **Start Odoo:**
```bash
sudo systemctl start odoo
```

### 6.3 Database Duplication

Database duplication creates copies for testing, development, or reporting.

**Duplication via CLI:**

```bash
#!/bin/bash
# duplicate_db.sh - Source DB to Target DB

SOURCE_DB="smart_distribution_prod"
TARGET_DB="smart_distribution_test"

# Create target database
sudo -u postgres createdb -O odoo -T $SOURCE_DB $TARGET_DB

echo "Database duplicated: $SOURCE_DB -> $TARGET_DB"
```

### 6.4 Database Migration

Database migration moves data between servers or upgrades PostgreSQL versions.

**Cross-Server Migration:**

```bash
# On source server
sudo -u postgres pg_dump -Fc smart_distribution_prod | gzip > /tmp/sd_prod.dump.gz

# Transfer to target server
scp /tmp/sd_prod.dump.gz odoo@new-server:/tmp/

# On target server
gunzip < /tmp/sd_prod.dump.gz | sudo -u postgres pg_restore -d smart_distribution_prod
```

**PostgreSQL Upgrade (14 → 15):**

```bash
# Install new PostgreSQL version
sudo apt install postgresql-15

# Stop services
sudo systemctl stop odoo
sudo systemctl stop postgresql

# Upgrade using pg_upgrade
sudo -u postgres /usr/lib/postgresql/15/bin/pg_upgrade \
    --old-datadir=/var/lib/postgresql/14/main \
    --new-datadir=/var/lib/postgresql/15/main \
    --old-bindir=/usr/lib/postgresql/14/bin \
    --new-bindir=/usr/lib/postgresql/15/bin

# Update port configuration
sudo sed -i 's/port = 5433/port = 5432/' /etc/postgresql/15/main/postgresql.conf

# Start new cluster
sudo systemctl start postgresql@15-main
sudo systemctl start odoo
```

### 6.5 Scheduled Actions Management

Scheduled actions (cron jobs) run automated tasks at defined intervals.

**Key Scheduled Actions:**

| Action | Frequency | Purpose |
|--------|-----------|---------|
| Backup Scheduler | Daily | Automated database backup |
| Invoice Validation | Hourly | Auto-validate draft invoices |
| Fetchmail | 5 minutes | Receive emails |
| Currency Rate Update | Daily | Update exchange rates |
| Session Cleanup | Hourly | Clean expired sessions |

**Creating Scheduled Action:**

```xml
<record id="ir_cron_custom_action" model="ir.cron">
    <field name="name">Custom Scheduled Action</field>
    <field name="model_id" ref="model_res_partner"/>
    <field name="state">code</field>
    <field name="code">
# Python code to execute
env['res.partner'].search([('customer_rank', '>', 0)]).write({'category_id': [(4, env.ref('base.res_partner_category_customer').id)]})
    </field>
    <field name="interval_number">1</field>
    <field name="interval_type">days</field>
    <field name="numbercall">-1</field>
    <field name="active">True</field>
</record>
```

### 6.6 Database Maintenance

Regular database maintenance ensures optimal performance and prevents corruption.

**VACUUM Operations:**

```bash
# Full VACUUM (requires exclusive lock - schedule during downtime)
sudo -u postgres psql -d smart_distribution_prod -c "VACUUM FULL;"

# Standard VACUUM (can run during operation)
sudo -u postgres psql -d smart_distribution_prod -c "VACUUM;"

# VACUUM with ANALYZE (updates statistics)
sudo -u postgres psql -d smart_distribution_prod -c "VACUUM ANALYZE;"
```

**REINDEX:**

```bash
# Reindex specific table
sudo -u postgres psql -d smart_distribution_prod -c "REINDEX TABLE res_partner;"

# Reindex entire database
sudo -u postgres psql -d smart_distribution_prod -c "REINDEX DATABASE smart_distribution_prod;"
```

### 6.7 Query Optimization

Optimizing slow queries improves system responsiveness.

**Identifying Slow Queries:**

```sql
-- PostgreSQL slow query log configuration (postgresql.conf)
log_min_duration_statement = 1000  -- Log queries > 1 second

-- View slow queries
SELECT query, calls, mean_time, total_time
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;
```

**EXPLAIN ANALYZE:**

```sql
-- Analyze specific query
EXPLAIN ANALYZE
SELECT rp.name, so.name, so.amount_total
FROM sale_order so
JOIN res_partner rp ON so.partner_id = rp.id
WHERE so.state = 'sale'
ORDER BY so.date_order DESC
LIMIT 100;
```

### 6.8 Index Management

Proper indexing dramatically improves query performance.

**Creating Indexes:**

```sql
-- Standard B-tree index
CREATE INDEX idx_res_partner_name ON res_partner(name);

-- Composite index
CREATE INDEX idx_sale_order_partner_date ON sale_order(partner_id, date_order DESC);

-- Partial index
CREATE INDEX idx_res_partner_customer ON res_partner(name) WHERE customer_rank > 0;

-- Concurrent creation (no lock)
CREATE INDEX CONCURRENTLY idx_account_move_date ON account_move(date);
```

**Index Maintenance:**

```bash
# Check index usage
sudo -u postgres psql -d smart_distribution_prod -c "
SELECT schemaname, tablename, indexname, idx_scan, idx_tup_read
FROM pg_stat_user_indexes
ORDER BY idx_scan DESC
LIMIT 20;
"

# Find unused indexes
sudo -u postgres psql -d smart_distribution_prod -c "
SELECT schemaname, tablename, indexname
FROM pg_stat_user_indexes
WHERE idx_scan = 0
ORDER BY tablename, indexname;
"
```

---

## 7. SYSTEM CONFIGURATION

### 7.1 Company Configuration

Company settings define organizational details used throughout the system.

**Basic Company Settings:**

```
Settings → Users & Companies → Companies → [Your Company]
```

**Required Configuration:**

| Field | Description | Example Value |
|-------|-------------|---------------|
| Company Name | Legal entity name | Smart Distribution (Pvt.) Ltd |
| Address | Registered address | Dhaka, Bangladesh |
| Tax ID | Business identification | 12345678901 |
| Currency | Base currency | BDT (৳) |
| Phone | Company phone | +880 2-9XXXXXX |
| Email | Company email | info@smartdistributionbd.com |
| Website | Company website | www.smartdistributionbd.com |
| Logo | Company logo | logo.png |

**Fiscal Configuration:**

| Setting | Path | Bangladesh Value |
|---------|------|------------------|
| Fiscal Year Start | Accounting → Settings | July 1 |
| Fiscal Year End | Accounting → Settings | June 30 |
| Tax Calculation | Accounting → Settings | Round per line |
| Decimal Precision | Currency | 2 decimals |

### 7.2 Email Server Configuration

Email integration enables automated notifications and document sending.

**Outgoing Mail Server (SMTP):**

```
Settings → Technical → Email → Outgoing Mail Servers
```

**Gmail SMTP Configuration:**

| Field | Value |
|-------|-------|
| Description | Gmail SMTP |
| SMTP Server | smtp.gmail.com |
| SMTP Port | 587 |
| Connection Security | TLS (STARTTLS) |
| Username | your-email@gmail.com |
| Password | App-specific password |

**Office 365 Configuration:**

| Field | Value |
|-------|-------|
| Description | Office 365 SMTP |
| SMTP Server | smtp.office365.com |
| SMTP Port | 587 |
| Connection Security | TLS (STARTTLS) |
| Username | user@smartdistributionbd.com |
| Password | User password |

**Testing Email Configuration:**

```python
# Test SMTP connection
mail_server = env['ir.mail_server'].search([], limit=1)
mail_server.test_smtp_connection()

# Send test email
env['mail.mail'].create({
    'subject': 'Test Email from Odoo',
    'body_html': '<p>This is a test email from Smart Distribution ERP</p>',
    'email_to': 'admin@smartdistributionbd.com',
}).send()
```

### 7.3 SMS Gateway Setup

SMS integration enables mobile notifications for approvals and alerts.

**Bangladesh SMS Gateway Options:**

| Provider | API Type | Notes |
|----------|----------|-------|
| SSL Wireless | REST API | Local provider |
| Grameenphone | SMPP | Enterprise |
| Robi | REST API | Good coverage |
| Banglalink | REST API | Cost-effective |

### 7.4 Payment Gateway Configuration

Payment gateways enable online invoice payments.

**Supported Payment Providers:**

| Provider | Integration | Bangladesh Support |
|----------|-------------|-------------------|
| Stripe | Built-in | Limited |
| PayPal | Built-in | Yes |
| bKash | Custom module | Yes |
| Nagad | Custom module | Yes |
| SSLCommerz | Custom module | Yes |

### 7.5 Currency Configuration

Multi-currency support enables international transactions.

**Base Currency Setup:**

```
Settings → General Settings → Currencies
```

**Bangladesh Configuration:**

| Setting | Value |
|---------|-------|
| Base Currency | BDT (Bangladeshi Taka) |
| Currency Symbol | ৳ |
| Decimal Places | 2 |
| Position | Before amount |

**Exchange Rate Configuration:**

```python
# Manual rate entry
env['res.currency.rate'].create({
    'currency_id': env.ref('base.USD').id,
    'name': '2026-02-04',
    'rate': 0.0083,  # 1 BDT = 0.0083 USD
    'company_id': env.ref('base.main_company').id,
})

# Current rate: 1 USD ≈ 120 BDT
```

### 7.6 Language Settings

Language configuration supports international operations.

**Installing Bengali Language:**

```
Settings → Translations → Languages → Load a Translation
```

1. Select **Bengali / বাংলা (BD)**
2. Click **Add**
3. Select **Overwrite Existing Terms** (if updating)
4. Click **Load**

### 7.7 Time Zone Settings

Proper timezone configuration ensures correct datetime display.

**System Timezone:**

```bash
# Server timezone
sudo timedatectl set-timezone Asia/Dhaka

# Verify
timedatectl status
```

**User Timezone:**

```python
# Set default timezone
env['res.users'].search([]).write({'tz': 'Asia/Dhaka'})
```

**Available Bangladesh Timezones:**

| Timezone | Description | Offset |
|----------|-------------|--------|
| Asia/Dhaka | Bangladesh Standard Time | UTC+6 |

### 7.8 Document Template Configuration

Document templates define the appearance of printed reports.

**Letterhead Configuration:**

```
Settings → General Settings → Company → Configure Document Layout
```

**Layout Options:**

| Option | Description |
|--------|-------------|
| Layout | Striped, Boxed, Bold, Light |
| Font | Default, Arial, Courier, Verdana, Monaco |
| Logo | Company logo |
| Colors | Primary and secondary colors |
| Background | Paper format background |
| Tagline | Company slogan |
| Footer | Custom footer text |
| Phone | Display phone number |
| Email | Display email address |
| Website | Display website |
| Tax ID | Display VAT/Tax number |

### 7.9 Report Paper Format Setup

Paper formats define page sizes and margins for reports.

**Standard Paper Formats:**

| Format | Size | Use Case |
|--------|------|----------|
| A4 | 210 × 297 mm | Default documents |
| Letter | 8.5 × 11 in | US correspondence |
| A5 | 148 × 210 mm | Compact documents |
| Custom | Variable | Special forms |

**Bangladesh VAT Invoice Format:**

```xml
<record id="paperformat_vat_invoice" model="report.paperformat">
    <field name="name">Bangladesh VAT Invoice</field>
    <field name="default" eval="False"/>
    <field name="format">A4</field>
    <field name="page_height">0</field>
    <field name="page_width">0</field>
    <field name="orientation">Portrait</field>
    <field name="margin_top">15</field>
    <field name="margin_bottom">15</field>
    <field name="margin_left">10</field>
    <field name="margin_right">10</field>
    <field name="header_line" eval="False"/>
    <field name="header_spacing">10</field>
    <field name="dpi">90</field>
</record>
```

---

## 8. DATA IMPORT/EXPORT

### 8.1 CSV Import Templates

CSV import enables bulk data loading using standardized templates.

**Required Columns by Model:**

| Model | Required Columns | Optional Columns |
|-------|-----------------|------------------|
| res.partner | name | email, phone, mobile, street, city, country_id/id |
| product.template | name, default_code | list_price, standard_price, categ_id/id, type |
| res.users | name, login | email, groups_id/id, company_id/id |
| account.account | code, name, account_type | reconcile, currency_id/id |

**Template Example (Customers):**

```csv
name,email,phone,mobile,is_company,customer_rank,supplier_rank,street,city,country_id/id,zip
"ABC Trading Ltd",abc@example.com,+8801712345678,+8801812345678,True,1,0,"123 Gulshan Ave","Dhaka",base.bd,1212
"XYZ Enterprises",xyz@example.com,+8801712345679,+8801812345679,True,1,0,"456 Banani Road","Dhaka",base.bd,1213
```

### 8.2 Importing Master Data

Master data import includes customers, vendors, products, and chart of accounts.

**Customer Import Process:**

1. **Prepare Data:**
   - Clean spreadsheet data
   - Validate email addresses
   - Format phone numbers consistently

2. **Export Sample:**
   - Export existing customer to understand format
   - Use as template for new data

3. **Import:**
   - Navigate to **Contacts**
   - Click **Favorites → Import records**
   - Upload CSV file
   - Map columns to fields
   - Click **Test** to validate
   - Click **Import** if test passes

### 8.3 Exporting Data

Data export enables reporting, migration, and backup.

**Export Methods:**

**1. UI Export:**
- Select records in list view
- Click **Action → Export**
- Select fields to export
- Choose format (CSV or Excel)
- Click **Export**

**Export via Shell:**

```python
# Export all customers
customers = env['res.partner'].search([('customer_rank', '>', 0)])
export_data = customers.export_data(['name', 'email', 'phone', 'street', 'city'])

# Save to CSV
import csv
with open('/tmp/customers.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(export_data['headers'])
    writer.writerows(export_data['rows'])
```

### 8.4 Data Mapping

Data mapping ensures correct field correspondence during import.

**Field Mapping Types:**

| Source Type | Odoo Field | Example |
|-------------|------------|---------|
| Direct | Same name | name → name |
| Transformed | Modified | First+Last → name |
| Lookup | Relation | Country Name → country_id/id |
| Computed | Calculated | Qty × Price → amount |

### 8.5 Validation Rules

Import validation ensures data quality before commit.

**Built-in Validations:**

| Validation | Description |
|------------|-------------|
| Required Fields | Checks mandatory fields |
| Data Types | Validates format (date, number) |
| Relations | Verifies referenced records exist |
| Uniqueness | Checks unique constraints |

### 8.6 Import Error Handling

Error handling ensures failed imports don't corrupt data.

**Common Import Errors:**

| Error | Cause | Solution |
|-------|-------|----------|
| "No matching record found" | Invalid external ID | Verify ID exists |
| "Missing required value" | Empty required field | Fill mandatory fields |
| "Value must be unique" | Duplicate key | Remove duplicates |
| "Invalid date format" | Wrong date format | Use YYYY-MM-DD |
| "Float conversion error" | Non-numeric value | Check numeric fields |

### 8.7 Bulk Update Procedures

Bulk updates modify existing records efficiently.

**Mass Editing:**

1. Select records in list view
2. Click **Action → Mass Edit** (requires OCA module)
3. Select fields to modify
4. Enter new values
5. Click **Apply**

**Bulk Update via Export/Import:**

1. Export records with ID:
   - Include `id` or `External ID` column
   - Include fields to modify

2. Modify CSV:
   - Keep ID column
   - Update desired fields
   - Remove unchanged columns (optional)

3. Re-import:
   - Odoo updates existing records by ID
   - Does not create duplicates

### 8.8 Excel Integration

Excel integration provides familiar interface for data management.

**Import from Excel:**

Odoo natively supports CSV. For Excel:
1. Save Excel as CSV (File → Save As → CSV UTF-8)
2. Import CSV to Odoo

**XLSX Report Export:**

```python
# Using OCA report_xlsx module
class PartnerXlsx(models.AbstractModel):
    _name = 'report.sd_base.report_partner_xlsx'
    _inherit = 'report.report_xlsx.abstract'
    
    def generate_xlsx_report(self, workbook, data, partners):
        sheet = workbook.add_worksheet('Partners')
        
        # Header
        headers = ['Name', 'Email', 'Phone', 'Customer Rank']
        for col, header in enumerate(headers):
            sheet.write(0, col, header)
        
        # Data
        for row, partner in enumerate(partners, 1):
            sheet.write(row, 0, partner.name)
            sheet.write(row, 1, partner.email)
            sheet.write(row, 2, partner.phone)
            sheet.write(row, 3, partner.customer_rank)
```

---

## 9. SYSTEM MONITORING

### 9.1 System Parameters

System parameters store key-value configuration settings.

**Accessing System Parameters:**

```
Settings → Technical → Parameters → System Parameters
```

**Critical System Parameters:**

| Parameter | Description | Default |
|-----------|-------------|---------|
| web.base.url | Main application URL | http://localhost:8069 |
| web.base.url.freeze | Prevent auto-update | False |
| session.max_age | Session lifetime (seconds) | 604800 (7 days) |
| auth_password_policy.minlength | Min password length | 8 |
| ir_attachment.location | File storage location | file |
| mail.catchall.domain | Email catch-all domain | - |
| mail.default.from | Default sender email | - |

**Managing Parameters:**

```python
# Get parameter value
base_url = env['ir.config_parameter'].get_param('web.base.url')

# Set parameter
env['ir.config_parameter'].set_param('web.base.url', 'https://erp.smartdistributionbd.com')
```

**Custom Parameters for Smart Distribution:**

```python
# Bangladesh-specific settings
env['ir.config_parameter'].set_param('sd.bangladesh.vat_rate', '15')
env['ir.config_parameter'].set_param('sd.bangladesh.ait_rate', '5')
env['ir.config_parameter'].set_param('sd.bangladesh.default_bank', 'Sonali Bank')
env['ir.config_parameter'].set_param('sd.company.trade_license', 'TRADE-12345')
env['ir.config_parameter'].set_param('sd.company.vat_bin', '001234567-0101')
```

### 9.2 Viewing System Logs

Log analysis helps diagnose system issues.

**Odoo Log Files:**

| Log File | Location | Content |
|----------|----------|---------|
| Odoo Main Log | /var/log/odoo/odoo.log | Application logs |
| Odoo Error Log | /var/log/odoo/odoo.error.log | Error messages |
| PostgreSQL Log | /var/log/postgresql/ | Database logs |
| System Log | /var/log/syslog | System messages |

**Viewing Logs:**

```bash
# Real-time log monitoring
sudo tail -f /var/log/odoo/odoo.log

# Search for errors
sudo grep ERROR /var/log/odoo/odoo.log

# Last 100 lines
sudo tail -n 100 /var/log/odoo/odoo.log

# Filter by date
sudo grep "2026-02-04" /var/log/odoo/odoo.log
```

### 9.3 Scheduled Actions Monitoring

Monitoring scheduled actions ensures background tasks execute properly.

**Key Metrics:**

| Metric | Description | Target |
|--------|-------------|--------|
| Last Execution | When job last ran | Within interval |
| Next Execution | When job will run | As scheduled |
| Number of Calls | Times executed | Incrementing |
| Missed Calls | Failed executions | 0 |

**Monitoring via SQL:**

```sql
-- Check cron job status
SELECT 
    id,
    name,
    active,
    lastcall,
    nextcall,
    numbercall,
    interval_number,
    interval_type
FROM ir_cron
ORDER BY nextcall;
```

### 9.4 Email Queue Monitoring

Email queue monitoring ensures message delivery.

**Email Queue Status:**

```python
# Pending emails
pending = env['mail.mail'].search([('state', '=', 'outgoing')])
print(f"Pending emails: {len(pending)}")

# Failed emails
failed = env['mail.mail'].search([('state', '=', 'exception')])
print(f"Failed emails: {len(failed)}")

# Resend failed emails
for mail in failed:
    mail.send()
```

### 9.5 Attachment Storage Monitoring

Attachment storage management prevents disk space issues.

**Storage Locations:**

| Storage Type | Location | Use Case |
|--------------|----------|----------|
| Database | ir_attachment table | Small files |
| Filestore | /opt/odoo/data/filestore | Large files (default) |
| External | S3, NFS | Scalable storage |

**Monitoring Storage:**

```bash
# Check filestore size
du -sh /opt/odoo/data/filestore/

# Find largest files
find /opt/odoo/data/filestore/ -type f -exec ls -lh {} + | sort -k5 -rh | head -20

# Check disk space
df -h /opt/odoo/
```

### 9.6 Performance Metrics

Performance monitoring identifies bottlenecks and optimization opportunities.

**Key Performance Indicators:**

| Metric | Target | Measurement |
|--------|--------|-------------|
| Page Load Time | < 3 seconds | Browser dev tools |
| API Response Time | < 500ms | Odoo logs |
| Database Query Time | < 100ms | PostgreSQL logs |
| Concurrent Users | 70+ | User sessions |
| CPU Usage | < 70% | System monitoring |
| Memory Usage | < 80% | System monitoring |

**Performance Check Script:**

```bash
#!/bin/bash
# /opt/odoo/scripts/performance_check.sh

echo "=== Odoo Performance Report - $(date) ==="

# Database connections
echo "Active Database Connections:"
sudo -u postgres psql -d smart_distribution_prod -c "
SELECT count(*) as active_connections 
FROM pg_stat_activity 
WHERE state = 'active';
"

# Long-running queries
echo "Long Running Queries (> 5 seconds):"
sudo -u postgres psql -d smart_distribution_prod -c "
SELECT pid, query_start, state, query
FROM pg_stat_activity
WHERE query_start < NOW() - INTERVAL '5 seconds'
AND state = 'active';
"

# Table sizes
echo "Top 10 Largest Tables:"
sudo -u postgres psql -d smart_distribution_prod -c "
SELECT schemaname, tablename,
       pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) as size
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC
LIMIT 10;
"

# Disk usage
echo "Disk Usage:"
df -h /opt/odoo /var/lib/postgresql
```

### 9.7 User Activity Logs

User activity tracking supports compliance and security.

**Accessing Activity Logs:**

```
Settings → Technical → Audit → Audit Logs (requires auditlog module)
```

**Activity Analysis:**

```python
# Recent user logins
logins = env['res.users.log'].search([], order='create_date desc', limit=50)
for login in logins:
    print(f"{login.create_date}: {login.user_id.name} from {login.ip}")

# Most active users
from collections import Counter
user_activity = Counter(env['res.users.log'].read_group(
    [],
    ['user_id'],
    ['user_id']
))
```

---

## 10. TROUBLESHOOTING AND MAINTENANCE

### 10.1 Common System Issues

Quick reference for common Odoo issues and solutions.

**Issue Resolution Matrix:**

| Issue | Symptoms | Solution |
|-------|----------|----------|
| 500 Internal Error | Server error page | Check odoo.log for traceback |
| Slow Performance | Page load > 5s | Check queries, restart workers |
| Database Lock | Timeout errors | Identify blocking queries |
| Session Expired | Redirect to login | Check session timeout settings |
| Missing Menu | Can't find feature | Check user groups, refresh page |
| Translation Error | Mixed languages | Update translations, check lang |
| Report Error | PDF generation fails | Check wkhtmltopdf, fonts |

### 10.2 Log File Analysis

Systematic log analysis methodology.

**Log Analysis Workflow:**

```
1. Identify Time of Issue
   |
2. Extract Relevant Log Entries
   |
3. Identify Error Pattern
   |
4. Research Solution
   |
5. Implement Fix
   |
6. Verify Resolution
```

**Common Log Patterns:**

```
# Database connection error
ERROR odoo.sql_db: Connection to the database failed

# Missing module dependency
ERROR odoo.modules.registry: Failed to load registry

# Permission error
WARNING odoo.models: Access Denied

# Memory error
CRITICAL odoo.service.server: Out of memory
```

### 10.3 Performance Troubleshooting

Performance optimization decision tree.

**Performance Diagnosis:**

```
Slow Response
    |
    ├── Database Issue?
    │       ├── Slow Queries → Add indexes, optimize SQL
    │       ├── Connections maxed → Increase max_connections
    │       └── Locks → Kill blocking queries
    |
    ├── Memory Issue?
    │       ├── Swap usage → Increase RAM
    │       ├── OOM errors → Reduce workers
    │       └── Cache misses → Increase shared_buffers
    |
    └── Application Issue?
            ├── Long requests → Profile code
            ├── Static files slow → Check Nginx config
            └── Worker saturation → Add workers
```

**Performance Fixes:**

```bash
# Increase PostgreSQL shared memory
sudo nano /etc/postgresql/15/main/postgresql.conf
shared_buffers = 2GB
effective_cache_size = 6GB
work_mem = 20MB

# Increase Odoo workers
sudo nano /etc/odoo/odoo.conf
workers = 8
max_cron_threads = 2
limit_memory_hard = 4294967296
limit_memory_soft = 3435973836

# Restart services
sudo systemctl restart postgresql
sudo systemctl restart odoo
```

### 10.4 Database Connection Issues

Database connectivity troubleshooting.

**Connection Error Types:**

| Error | Cause | Solution |
|-------|-------|----------|
| Connection refused | PostgreSQL not running | Start service |
| Authentication failed | Wrong credentials | Check pg_hba.conf |
| Database does not exist | Wrong db name | Verify database name |
| Too many connections | Max connections reached | Increase limit or close idle |

**Connection Diagnostics:**

```bash
# Test PostgreSQL connection
sudo -u postgres psql -c "SELECT version();"

# Test Odoo database connection
sudo -u odoo /opt/odoo/odoo-bin shell -c /etc/odoo/odoo.conf -d smart_distribution_prod

# Check connection limits
sudo -u postgres psql -c "SHOW max_connections;"
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity;"
```

**pg_hba.conf Configuration:**

```
# /etc/postgresql/15/main/pg_hba.conf
# TYPE  DATABASE        USER            ADDRESS                 METHOD
local   all             postgres                                peer
local   all             odoo                                    md5
host    all             odoo            127.0.0.1/32            md5
host    all             odoo            ::1/128                 md5
```

### 10.5 Email Sending Problems

Email delivery troubleshooting.

**Email Error Diagnosis:**

```
Email Not Sending
    |
    ├── SMTP Configuration?
    │       ├── Wrong server/port → Verify settings
    │       ├── Authentication failed → Check credentials
    │       └── SSL/TLS mismatch → Try different security
    |
    ├── Email Content?
    │       ├── No recipient → Add email_to
    │       ├── Invalid address → Validate format
    │       └── Spam filter → Check spam folder
    |
    └── System Issue?
            ├── Queue blocked → Force send queue
            ├── Template error → Check QWeb syntax
            └── Attachment size → Reduce size
```

**Email Testing:**

```python
# Test SMTP connection
mail_server = env['ir.mail_server'].search([], limit=1)
mail_server.test_smtp_connection()

# Force send email queue
env['mail.mail'].process_email_queue()

# Check email status
emails = env['mail.mail'].search([], order='id desc', limit=10)
for email in emails:
    print(f"{email.id}: {email.state} - {email.failure_reason or 'OK'}")
```

### 10.6 Report Generation Issues

Report troubleshooting for PDF and other outputs.

**Report Dependencies:**

```bash
# Verify wkhtmltopdf installation
which wkhtmltopdf
wkhtmltopdf --version

# Install if missing
sudo apt install wkhtmltopdf

# Check fonts
fc-list | grep -i "bangla\|bengali"

# Install Bengali fonts
sudo apt install fonts-noto-bengali
```

### 10.7 Scheduled Action Failures

Cron job failure resolution.

**Cron Failure Causes:**

| Cause | Detection | Solution |
|-------|-----------|----------|
| Code error | Log traceback | Fix Python code |
| Timeout | Job takes too long | Optimize or split job |
| Locked | Previous run didn't finish | Kill stuck process |
| Disabled | Active=False | Enable scheduled action |

**Cron Recovery:**

```python
# Reset stuck cron job
env.cr.execute("""
    UPDATE ir_cron
    SET state = 'code'
    WHERE id = %s
""", (cron_id,))

# Manually trigger cron
env['ir.cron'].browse(cron_id).method_direct_trigger()
```

### 10.8 Disk Space Management

Preventing disk space issues.

**Space Monitoring:**

```bash
# Check disk usage
df -h

# Find large files
sudo find /opt/odoo -type f -size +100M -exec ls -lh {} \;

# Check directory sizes
sudo du -h /opt/odoo | sort -rh | head -20
```

**Cleanup Procedures:**

```bash
# Clear old logs
sudo find /var/log/odoo -name "*.log.*" -mtime +30 -delete

# Clear temporary files
sudo find /tmp -name "tmp*" -mtime +7 -delete

# Vacuum PostgreSQL
sudo -u postgres psql -d smart_distribution_prod -c "VACUUM FULL;"
```

### 10.9 Memory Optimization

Memory management for optimal performance.

**Memory Configuration:**

```ini
# /etc/odoo/odoo.conf
# Calculate based on available RAM
# Formula: (Total RAM - 2GB for OS) / (workers + 1)

workers = 4
limit_memory_soft = 2147483648  # 2GB
limit_memory_hard = 2684354560  # 2.5GB
limit_request = 8192
limit_time_cpu = 60
limit_time_real = 120
max_cron_threads = 1
```

**Memory Monitoring:**

```bash
# Odoo memory usage
ps aux | grep odoo | awk '{sum += $6} END {print "Total RSS: " sum/1024 " MB"}'

# PostgreSQL memory
ps aux | grep postgres | awk '{sum += $6} END {print "Total RSS: " sum/1024 " MB"}'
```

### 10.10 System Update Procedures

Safe update procedures for Odoo and dependencies.

**Update Checklist:**

- [ ] Create full database backup
- [ ] Create server snapshot (if VM)
- [ ] Review changelog for breaking changes
- [ ] Test update in staging environment
- [ ] Schedule maintenance window
- [ ] Notify users of downtime
- [ ] Stop Odoo service
- [ ] Update code
- [ ] Update Python dependencies
- [ ] Run database migrations
- [ ] Restart services
- [ ] Verify functionality
- [ ] Notify users of completion

**Update Commands:**

```bash
# Update Odoo source
cd /opt/odoo
sudo -u odoo git pull origin 19.0

# Update Python packages
sudo -u odoo pip install -r requirements.txt --upgrade

# Update database
sudo -u odoo /opt/odoo/odoo-bin -c /etc/odoo/odoo.conf \
    -d smart_distribution_prod \
    -u all \
    --stop-after-init

# Restart service
sudo systemctl restart odoo
```

---

## 11. BACKUP AND RECOVERY

### 11.1 Automated Backup Configuration

Automated backups ensure data protection without manual intervention.

**Backup Strategy:**

| Backup Type | Frequency | Retention | Method |
|-------------|-----------|-----------|--------|
| Full Database | Daily | 30 days | pg_dump |
| Filestore | Daily | 30 days | rsync/tar |
| Transaction Log | Continuous | 7 days | WAL archiving |
| Weekly Archive | Weekly | 12 weeks | Full snapshot |
| Monthly Archive | Monthly | 12 months | Offsite storage |

**Automated Backup Script:**

```bash
#!/bin/bash
# /opt/odoo/scripts/automated_backup.sh

set -e

# Configuration
DB_NAME="smart_distribution_prod"
BACKUP_DIR="/backup/odoo/automated"
FILESTORE_DIR="/opt/odoo/data/filestore/${DB_NAME}"
DATE=$(date +%Y%m%d_%H%M%S)
RETENTION_DAYS=30

# Create backup directories
mkdir -p ${BACKUP_DIR}/{daily,weekly,monthly}

# Function to send notification
send_notification() {
    local status=$1
    local message=$2
    echo "[$(date)] Backup ${status}: ${message}" | \
    mail -s "Odoo Backup ${status}" admin@smartdistributionbd.com
}

# Database backup
echo "Starting database backup..."
if sudo -u postgres pg_dump -Fc ${DB_NAME} > ${BACKUP_DIR}/daily/db_${DATE}.dump; then
    echo "Database backup successful"
else
    send_notification "FAILED" "Database backup failed"
    exit 1
fi

# Filestore backup
echo "Starting filestore backup..."
if tar -czf ${BACKUP_DIR}/daily/fs_${DATE}.tar.gz -C ${FILESTORE_DIR} .; then
    echo "Filestore backup successful"
else
    send_notification "FAILED" "Filestore backup failed"
    exit 1
fi

# Create combined archive
echo "Creating combined archive..."
tar -czf ${BACKUP_DIR}/daily/complete_${DATE}.tar.gz \
    -C ${BACKUP_DIR}/daily \
    db_${DATE}.dump \
    fs_${DATE}.tar.gz

# Clean up daily files
rm ${BACKUP_DIR}/daily/db_${DATE}.dump
rm ${BACKUP_DIR}/daily/fs_${DATE}.tar.gz

# Weekly backup (on Sundays)
if [ $(date +%u) -eq 7 ]; then
    cp ${BACKUP_DIR}/daily/complete_${DATE}.tar.gz ${BACKUP_DIR}/weekly/
fi

# Monthly backup (on 1st of month)
if [ $(date +%d) -eq 01 ]; then
    cp ${BACKUP_DIR}/daily/complete_${DATE}.tar.gz ${BACKUP_DIR}/monthly/
fi

# Clean old backups
find ${BACKUP_DIR}/daily -name "complete_*.tar.gz" -mtime +7 -delete
find ${BACKUP_DIR}/weekly -name "complete_*.tar.gz" -mtime +30 -delete
find ${BACKUP_DIR}/monthly -name "complete_*.tar.gz" -mtime +365 -delete

send_notification "SUCCESS" "Backup completed: complete_${DATE}.tar.gz"
echo "Backup completed successfully at $(date)"
```

### 11.2 Manual Backup Procedures

Manual backups before major changes.

**Pre-Change Backup:**

```bash
#!/bin/bash
# manual_backup.sh - Run before major changes

BACKUP_DIR="/backup/odoo/manual"
DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="smart_distribution_prod"
CHANGE_DESCRIPTION="$1"

mkdir -p ${BACKUP_DIR}

# Full database dump
echo "Creating database backup before: ${CHANGE_DESCRIPTION}"
sudo -u postgres pg_dump -Fc ${DB_NAME} > ${BACKUP_DIR}/before_${CHANGE_DESCRIPTION}_${DATE}.dump

# Filestore backup
tar -czf ${BACKUP_DIR}/filestore_${CHANGE_DESCRIPTION}_${DATE}.tar.gz \
    /opt/odoo/data/filestore/${DB_NAME}

# Configuration backup
tar -czf ${BACKUP_DIR}/config_${CHANGE_DESCRIPTION}_${DATE}.tar.gz \
    /etc/odoo/odoo.conf \
    /etc/nginx/sites-available/

echo "Backup complete. Proceed with: ${CHANGE_DESCRIPTION}"
echo "To restore: sudo -u postgres pg_restore -d ${DB_NAME} ${BACKUP_DIR}/before_${CHANGE_DESCRIPTION}_${DATE}.dump"
```

### 11.3 Restore Procedures

Step-by-step disaster recovery.

**Complete Restore Procedure:**

```bash
#!/bin/bash
# restore.sh - Complete restore procedure

BACKUP_FILE="$1"
DB_NAME="smart_distribution_prod"

if [ -z "$BACKUP_FILE" ]; then
    echo "Usage: $0 <backup_file.tar.gz>"
    exit 1
fi

# Step 1: Stop Odoo
echo "Step 1: Stopping Odoo..."
sudo systemctl stop odoo

# Step 2: Extract backup
echo "Step 2: Extracting backup..."
TEMP_DIR=$(mktemp -d)
tar -xzf ${BACKUP_FILE} -C ${TEMP_DIR}

# Step 3: Restore database
echo "Step 3: Restoring database..."
# Drop existing database (CAUTION!)
sudo -u postgres dropdb ${DB_NAME} || true
sudo -u postgres createdb -O odoo ${DB_NAME}

# Find and restore dump file
DUMP_FILE=$(find ${TEMP_DIR} -name "*.dump" | head -1)
if [ -n "$DUMP_FILE" ]; then
    sudo -u postgres pg_restore -d ${DB_NAME} ${DUMP_FILE}
else
    echo "ERROR: No database dump found"
    exit 1
fi

# Step 4: Restore filestore
echo "Step 4: Restoring filestore..."
rm -rf /opt/odoo/data/filestore/${DB_NAME}
mkdir -p /opt/odoo/data/filestore/${DB_NAME}

FS_FILE=$(find ${TEMP_DIR} -name "fs_*.tar.gz" -o -name "filestore_*.tar.gz" | head -1)
if [ -n "$FS_FILE" ]; then
    tar -xzf ${FS_FILE} -C /opt/odoo/data/filestore/${DB_NAME}
    sudo chown -R odoo:odoo /opt/odoo/data/filestore
fi

# Step 5: Cleanup
echo "Step 5: Cleanup..."
rm -rf ${TEMP_DIR}

# Step 6: Start Odoo
echo "Step 6: Starting Odoo..."
sudo systemctl start odoo

echo "Restore completed successfully!"
echo "Verify system functionality before announcing availability."
```

### 11.4 Disaster Recovery Steps

Emergency procedures for catastrophic failures.

**Disaster Recovery Plan:**

```
DISASTER TYPE: Hardware Failure
    |
    ├── 1. Assess Damage
    │       ├── Identify failed components
    │       └── Determine data integrity
    |
    ├── 2. Activate Standby (if available)
    │       ├── Switch to hot standby
    │       └── Update DNS if needed
    |
    ├── 3. Or: Provision New Server
    │       ├── Install Ubuntu 24.04
    │       ├── Install PostgreSQL 15
    │       ├── Install Odoo 19
    │       └── Configure networking
    |
    ├── 4. Restore from Backup
    │       ├── Restore latest backup
    │       └── Verify data integrity
    |
    └── 5. Verification
            ├── Test all modules
            ├── Verify user access
            └── Announce availability

DISASTER TYPE: Data Corruption
    |
    ├── 1. Stop Odoo Immediately
    │       └── Prevent further corruption
    |
    ├── 2. Identify Corruption Point
    │       ├── Check transaction logs
    │       └── Identify last known good
    |
    ├── 3. Restore to Point-in-Time
    │       └── Use WAL archiving if enabled
    |
    └── 4. Verify and Resume

DISASTER TYPE: Security Breach
    |
    ├── 1. Isolate System
    │       ├── Disconnect from network
    │       └── Preserve evidence
    |
    ├── 2. Change All Passwords
    │       ├── Database passwords
    │       ├── Admin accounts
    │       └── API keys
    |
    ├── 3. Analyze Breach
    │       └── Review audit logs
    |
    ├── 4. Clean and Restore
    │       ├── Remove malicious code
    │       └── Restore from clean backup
    |
    └── 5. Harden Security
            ├── Patch vulnerabilities
            └── Update security policies
```

**Recovery Time Objectives:**

| Disaster Type | RTO | RPO |
|---------------|-----|-----|
| Hardware Failure | 4 hours | 24 hours |
| Data Corruption | 2 hours | 1 hour (with WAL) |
| Security Breach | 8 hours | 24 hours |
| Database Failure | 1 hour | 0 (with replication) |

### 11.5 Backup Verification

Regular backup verification ensures recoverability.

**Verification Checklist:**

- [ ] Backup file exists and has size > 0
- [ ] Backup can be extracted without errors
- [ ] Database restore succeeds
- [ ] Filestore restore succeeds
- [ ] Application starts after restore
- [ ] Key data is accessible
- [ ] Recent transactions are present

**Automated Verification Script:**

```bash
#!/bin/bash
# verify_backup.sh

BACKUP_FILE="$1"
VERIFY_DB="verify_test_db"

# Extract and test restore
TEMP_DIR=$(mktemp -d)
tar -xzf ${BACKUP_FILE} -C ${TEMP_DIR}

# Test database restore
DUMP_FILE=$(find ${TEMP_DIR} -name "*.dump" | head -1)
if [ -n "$DUMP_FILE" ]; then
    sudo -u postgres dropdb ${VERIFY_DB} 2>/dev/null || true
    sudo -u postgres createdb -O odoo ${VERIFY_DB}
    
    if sudo -u postgres pg_restore -d ${VERIFY_DB} ${DUMP_FILE} > /dev/null 2>&1; then
        echo "Database restore: PASS"
        
        # Verify key tables
        USER_COUNT=$(sudo -u postgres psql -d ${VERIFY_DB} -t -c "SELECT COUNT(*) FROM res_users;")
        PARTNER_COUNT=$(sudo -u postgres psql -d ${VERIFY_DB} -t -c "SELECT COUNT(*) FROM res_partner;")
        
        echo "Users: ${USER_COUNT}"
        echo "Partners: ${PARTNER_COUNT}"
        
        if [ ${USER_COUNT} -gt 0 ] && [ ${PARTNER_COUNT} -gt 0 ]; then
            echo "Data verification: PASS"
        else
            echo "Data verification: FAIL"
        fi
        
        sudo -u postgres dropdb ${VERIFY_DB}
    else
        echo "Database restore: FAIL"
    fi
else
    echo "No database dump found: FAIL"
fi

# Cleanup
rm -rf ${TEMP_DIR}
```

---

## 12. APPENDICES

### Appendix A: Command Quick Reference

**Odoo CLI Commands:**

| Command | Purpose |
|---------|---------|
| `./odoo-bin -c odoo.conf` | Start Odoo server |
| `./odoo-bin shell -c odoo.conf -d db_name` | Open Odoo shell |
| `./odoo-bin -c odoo.conf -d db -i module` | Install module |
| `./odoo-bin -c odoo.conf -d db -u module` | Update module |
| `./odoo-bin -c odoo.conf --stop-after-init` | Run once and exit |

**PostgreSQL Commands:**

| Command | Purpose |
|---------|---------|
| `psql -d database` | Connect to database |
| `pg_dump database > file.sql` | Backup database |
| `pg_restore -d database file.dump` | Restore database |
| `createdb -O owner database` | Create database |
| `dropdb database` | Delete database |
| `VACUUM FULL;` | Reclaim storage |
| `REINDEX TABLE table;` | Rebuild indexes |

**Linux Commands:**

| Command | Purpose |
|---------|---------|
| `systemctl start/stop/restart odoo` | Control Odoo service |
| `tail -f /var/log/odoo/odoo.log` | Monitor logs |
| `df -h` | Check disk space |
| `ps aux \| grep odoo` | List Odoo processes |
| `chown -R odoo:odoo /path` | Fix permissions |

### Appendix B: Configuration File Templates

**odoo.conf:**

```ini
[options]
addons_path = /opt/odoo/addons,/opt/odoo/custom-addons
admin_passwd = $pbkdf2-sha512$...
csv_internal_sep = ,
data_dir = /opt/odoo/data
db_host = localhost
db_maxconn = 64
db_name = smart_distribution_prod
db_password = secure_password
db_port = 5432
db_sslmode = prefer
db_template = template0
db_user = odoo
dbfilter = ^smart_distribution.*$
demo = {}
email_from = False
from_filter = False
geoip_database = /usr/share/GeoIP/GeoLite2-City.mmdb
http_enable = True
http_interface = 
http_port = 8069
import_partial = 
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
limit_request = 65536
limit_time_cpu = 60
limit_time_real = 120
limit_time_real_cron = -1
list_db = False
log_db = False
log_db_level = warning
log_handler = :INFO
log_level = info
logfile = /var/log/odoo/odoo.log
max_cron_threads = 2
osv_memory_age_limit = False
osv_memory_count_limit = False
pg_path = 
pidfile = 
proxy_mode = True
reportgz = False
screencasts = 
screenshots = /tmp/odoo_tests
server_wide_modules = base,web
smtp_password = False
smtp_port = 25
smtp_server = localhost
smtp_ssl = False
smtp_ssl_certificate_filename = False
smtp_ssl_private_key_filename = False
smtp_user = False
test_enable = False
test_file = 
test_tags = None
translate_modules = ['all']
unaccent = False
upgrade_path = 
websocket_keep_alive_timeout = 3600
websocket_rate_limit_burst = 10
websocket_rate_limit_delay = 0.2
without_demo = False
workers = 4
```

**nginx.conf:**

```nginx
upstream odoo {
    server 127.0.0.1:8069;
}

upstream odoochat {
    server 127.0.0.1:8072;
}

server {
    listen 443 ssl http2;
    server_name erp.smartdistributionbd.com;

    ssl_certificate /etc/ssl/certs/erp.smartdistributionbd.com.crt;
    ssl_certificate_key /etc/ssl/private/erp.smartdistributionbd.com.key;
    ssl_session_timeout 30m;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    proxy_read_timeout 720s;
    proxy_connect_timeout 720s;
    proxy_send_timeout 720s;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Real-IP $remote_addr;

    location / {
        proxy_pass http://odoo;
    }

    location /longpolling {
        proxy_pass http://odoochat;
    }

    location ~* /web/static/ {
        proxy_cache_valid 200 90m;
        proxy_buffering on;
        expires 864000;
        proxy_pass http://odoo;
    }

    location ~* .(js|css|png|jpg|jpeg|gif|ico|svg)$ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}

server {
    listen 80;
    server_name erp.smartdistributionbd.com;
    return 301 https://$host$request_uri;
}
```

### Appendix C: Bangladesh-Specific Configuration

**VAT Configuration:**

```python
# Create VAT tax
vat_15 = env['account.tax'].create({
    'name': 'VAT 15%',
    'amount_type': 'percent',
    'amount': 15.0,
    'type_tax_use': 'sale',
    'tax_group_id': env.ref('account.tax_group_vat').id,
})

# Create AIT (Advance Income Tax)
ait_5 = env['account.tax'].create({
    'name': 'AIT 5%',
    'amount_type': 'percent',
    'amount': 5.0,
    'type_tax_use': 'purchase',
    'tax_group_id': env.ref('account.tax_group_taxes').id,
})
```

**Bangladesh Bank List (Common):**

| Bank Name | SWIFT Code |
|-----------|------------|
| Sonali Bank | BSONBDDH |
| Janata Bank | JANBBDDH |
| Agrani Bank | AGRBBDDH |
| Rupali Bank | RUPBBDDH |
| Pubali Bank | PUBBBDDH |
| Uttara Bank | UTBLBDDH |
| BRAC Bank | BRAKBDDH |
| Dutch-Bangla Bank | DBBLBDDH |
| Eastern Bank | EBLDBDDH |
| Standard Chartered | SCBLBDDX |

**Trade License Format:**

```python
# Trade license validation
import re

def validate_trade_license(license_number):
    """Validate Bangladesh Trade License format"""
    # Common formats: TRADE-12345, 12-345678, etc.
    pattern = r'^(TRADE-?)?\d{2,6}-?\d{4,6}$'
    return bool(re.match(pattern, license_number))
```

### Appendix D: Troubleshooting Decision Trees

**Login Issues:**
```
Cannot Login
    |
    ├── Wrong Password?
    │       └── Reset password via admin
    |
    ├── Account Locked?
    │       └── Check failed login attempts, unlock account
    |
    ├── User Inactive?
    │       └── Reactivate user account
    |
    ├── IP Restricted?
    │       └── Check IP whitelist configuration
    |
    └── Database Issue?
            └── Check database connection
```

**Performance Issues:**
```
Slow System
    |
    ├── Single User?
    │       ├── Clear browser cache
    │       └── Check user internet connection
    |
    └── All Users?
            ├── High CPU?
            │       └── Check background jobs, restart workers
            ├── High Memory?
            │       └── Restart Odoo, check for leaks
            ├── Database Slow?
            │       └── Check queries, run VACUUM
            └── Network Issue?
                    └── Check bandwidth, latency
```

### Appendix E: Emergency Contacts

| Role | Contact | Responsibility |
|------|---------|----------------|
| IT Manager | it.manager@smartdistributionbd.com | System administration decisions |
| Database Admin | dba@smartdistributionbd.com | Database issues |
| Network Admin | network@smartdistributionbd.com | Connectivity issues |
| Unisoft Support | support@unisoftsolutions.com | Vendor support |
| Odoo Support | https://www.odoo.com/help | Platform support |

### Appendix F: Document Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Senior System Administrator | Initial document creation |

---

*End of Administrator Manual (USER-002)*

---

**Document Control Information**

| | |
|---|---|
| Document ID | USER-002 |
| Version | 1.0 |
| Total Pages | ~90 pages |
| Classification | Internal Use |
| Next Review Date | 2026-08-04 |

**Related Documents:**
- FND-001: System Architecture Document
- FND-002: Security Architecture Guide
- FND-003: Development Environment Setup
- DEPLOY-004: Backup and Disaster Recovery Plan

**Feedback:**
For corrections or suggestions to this document, please contact:
- Email: documentation@smartdistributionbd.com
- Subject: USER-002 Feedback
