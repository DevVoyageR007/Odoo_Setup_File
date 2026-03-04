# TEST-004: User Acceptance Test (UAT) Plan and Scripts

## Smart Distribution ERP Implementation

---

**Document Information**

| Field | Value |
|-------|-------|
| **Document ID** | TEST-004 |
| **Project Name** | Smart Distribution UniERP Ver 19.00 Implementation |
| **Client** | Smart Distribution (Pvt.) Ltd |
| **Version** | 1.0 |
| **Date** | February 2026 |
| **Status** | Draft |
| **Prepared By** | Unisoft Solutions - QA Team |
| **Reviewed By** | Project Manager |
| **Approved By** | Client Steering Committee |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [UAT Overview](#2-uat-overview)
3. [UAT Scope](#3-uat-scope)
4. [UAT Participants](#4-uat-participants)
5. [UAT Schedule](#5-uat-schedule)
6. [UAT Environment Setup](#6-uat-environment-setup)
7. [UAT Test Scripts](#7-uat-test-scripts)
8. [UAT Acceptance Criteria](#8-uat-acceptance-criteria)
9. [UAT Deliverables](#9-uat-deliverables)
10. [Issue Severity Classification](#10-issue-severity-classification)
11. [UAT Support Structure](#11-uat-support-structure)
12. [Appendices](#12-appendices)

---

## 1. Executive Summary

### 1.1 Purpose

The User Acceptance Testing (UAT) phase represents the final validation stage before the Smart Distribution ERP system goes live. This comprehensive testing process ensures that the implemented solution meets all business requirements, operates correctly in real-world scenarios, and delivers the expected value to the organization.

### 1.2 Business Value

Successful UAT completion provides the following business value:

| Benefit | Description |
|---------|-------------|
| **Risk Mitigation** | Identifies and resolves issues before go-live, preventing business disruption |
| **User Confidence** | Ensures end-users are comfortable with the new system through hands-on experience |
| **Requirement Validation** | Confirms all business requirements from BRD/URD are met |
| **Process Optimization** | Validates improved workflows and identifies further optimization opportunities |
| **Training Validation** | Confirms training effectiveness and identifies knowledge gaps |
| **Go-Live Readiness** | Provides management with confidence to authorize production deployment |

### 1.3 Key Statistics

- **Total Test Scripts:** 350+
- **Departments Covered:** 8
- **UAT Duration:** 3 weeks
- **Expected User Participation:** 25 users
- **Target Success Rate:** 95%+ user satisfaction
- **Critical Issue Threshold:** <5 issues

---

## 2. UAT Overview

### 2.1 UAT Objectives

The primary objectives of UAT are:

1. **Validate Business Requirements:** Confirm that all requirements documented in the BRD and URD are implemented correctly
2. **Verify Business Processes:** Ensure end-to-end business processes work as expected
3. **Confirm User Experience:** Validate that the system is user-friendly and intuitive
4. **Test Data Integrity:** Verify that migrated data is accurate and complete
5. **Validate Reports:** Ensure all reports provide accurate and timely information
6. **Confirm Integration:** Validate integration with external systems (if applicable)
7. **Obtain User Sign-off:** Secure formal acceptance from business users

### 2.2 Success Criteria

| Criterion | Target | Measurement Method |
|-----------|--------|-------------------|
| User Satisfaction Rating | ≥95% | Post-UAT survey (1-5 scale) |
| Critical Issues | <5 | Issue tracking system |
| Major Issues | <10 | Issue tracking system |
| Test Script Pass Rate | ≥90% | Test execution tracking |
| User Participation | 100% | Attendance tracking |
| Training Effectiveness | ≥85% | Pre/post UAT assessment |

### 2.3 UAT vs System Testing

| Aspect | System Testing | User Acceptance Testing |
|--------|---------------|------------------------|
| **Performed By** | Technical team (developers, QA) | Business users |
| **Focus** | Technical correctness, bug detection | Business fit, usability |
| **Environment** | Test environment | Staging (production-like) |
| **Data** | Synthetic test data | Anonymized production data |
| **Approach** | Test cases based on specifications | Test scripts based on business scenarios |
| **Pass Criteria** | All tests pass | Business users satisfied |
| **Sign-off** | Technical lead | Business stakeholders |

---

## 3. UAT Scope

### 3.1 In-Scope

The following components are included in UAT:

#### Core Modules (All Features)
- Sales & CRM Management
- Purchase & Procurement
- Inventory & Warehouse Management
- Manufacturing (MRP)
- Accounting & Finance
- Human Resources & Payroll
- LC Management (Custom)
- Landing Cost Calculator (Custom)
- Credit Control Workflow (Custom)
- Bangladesh VAT/AIT Compliance (Custom)

#### Business Processes
- End-to-end order-to-cash cycle
- Procure-to-pay cycle
- Import-to-inventory cycle (LC)
- Production planning and execution
- Financial closing processes
- HR and payroll operations

#### Reports & Dashboards
- All operational reports
- Management dashboards
- Financial statements
- Regulatory reports (Mushak forms)

### 3.2 Out-of-Scope

The following are NOT included in UAT:

| Item | Reason | Testing Method |
|------|--------|----------------|
| System administration functions | Technical only | System testing completed |
| Database maintenance | Technical only | System testing completed |
| Backup/restore procedures | IT responsibility | IT validation separate |
| Server configuration | Infrastructure | Infrastructure testing |
| Security penetration testing | Specialized testing | Completed in security phase |
| Performance load testing | Technical testing | Completed in system testing |
| Code review | Development activity | Completed before UAT |

### 3.3 UAT Boundaries

```
┌─────────────────────────────────────────────────────────────┐
│                      UAT SCOPE                               │
├─────────────────────────────────────────────────────────────┤
│  ✓ Business process workflows                               │
│  ✓ User interface and navigation                            │
│  ✓ Data entry and validation                                │
│  ✓ Report generation and accuracy                           │
│  ✓ Approval workflows                                       │
│  ✓ Integration touchpoints (user-visible)                   │
│  ✓ Mobile/tablet responsiveness                             │
├─────────────────────────────────────────────────────────────┤
│  ✗ Backend system administration                            │
│  ✗ Database queries and optimization                        │
│  ✗ Server performance under extreme load                    │
│  ✗ Security vulnerability scanning                          │
│  ✗ Source code review                                       │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. UAT Participants

### 4.1 Participant Overview

Total Participants: **25 Users** across **8 Teams**

| Team | Users | Roles | Test Scripts |
|------|-------|-------|--------------|
| Sales Team | 5 | Sales Officers, Sales Manager | 50 |
| Purchase/Import Team | 3 | Import Manager, Procurement Officers | 40 |
| Import Team - LC | 3 | Import Manager, LC Officers | 60 |
| Warehouse Team | 5 | Warehouse Managers, Storekeepers | 50 |
| Manufacturing Team | 3 | Production Manager, Supervisors | 40 |
| Accounts Team | 4 | Accountants, Finance Manager | 60 |
| HR Team | 2 | HR Manager, HR Officer | 30 |
| Management | 3 | MD, Directors | 20 |
| **Total** | **25** | | **350** |

### 4.2 Participant Details

#### Sales Team (5 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Sales Manager | Approval, reports, team management | UAT-SAL-001 to UAT-SAL-050 |
| [User 2] | Senior Sales Officer | Quotations, orders, key accounts | UAT-SAL-001 to UAT-SAL-050 |
| [User 3] | Sales Officer | Daily sales operations | UAT-SAL-001 to UAT-SAL-050 |
| [User 4] | Sales Officer | Daily sales operations | UAT-SAL-001 to UAT-SAL-050 |
| [User 5] | Sales Officer | Daily sales operations | UAT-SAL-001 to UAT-SAL-050 |

#### Purchase/Import Team (3 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Import Manager | Approval, vendor management, LC | UAT-PUR-001 to UAT-PUR-040 |
| [User 2] | Procurement Officer | RFQ, PO creation, vendor communication | UAT-PUR-001 to UAT-PUR-040 |
| [User 3] | Procurement Officer | Local purchase, GRN processing | UAT-PUR-001 to UAT-PUR-040 |

#### Import Team - LC Management (3 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Import Manager | LC approval, bank liaison | UAT-LC-001 to UAT-LC-060 |
| [User 2] | LC Officer | LC application, documentation | UAT-LC-001 to UAT-LC-060 |
| [User 3] | LC Officer | Shipment tracking, settlement | UAT-LC-001 to UAT-LC-060 |

#### Warehouse Team (5 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Warehouse Manager | Overall warehouse operations | UAT-WH-001 to UAT-WH-050 |
| [User 2] | Assistant Warehouse Manager | Inventory control, reports | UAT-WH-001 to UAT-WH-050 |
| [User 3] | Storekeeper | Goods receipt, put-away | UAT-WH-001 to UAT-WH-050 |
| [User 4] | Storekeeper | Picking, dispatch | UAT-WH-001 to UAT-WH-050 |
| [User 5] | Storekeeper | Cycle count, adjustments | UAT-WH-001 to UAT-WH-050 |

#### Manufacturing Team (3 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Production Manager | Production planning, approvals | UAT-MFG-001 to UAT-MFG-040 |
| [User 2] | Production Supervisor | Work order execution | UAT-MFG-001 to UAT-MFG-040 |
| [User 3] | Production Supervisor | Material issuance, FG receipt | UAT-MFG-001 to UAT-MFG-040 |

#### Accounts Team (4 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Finance Manager | Approval, financial reports | UAT-ACC-001 to UAT-ACC-060 |
| [User 2] | Senior Accountant | Journal entries, reconciliation | UAT-ACC-001 to UAT-ACC-060 |
| [User 3] | Accountant | AP, vendor payments | UAT-ACC-001 to UAT-ACC-060 |
| [User 4] | Accountant | AR, customer receipts | UAT-ACC-001 to UAT-ACC-060 |

#### HR Team (2 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | HR Manager | Approvals, payroll, reports | UAT-HR-001 to UAT-HR-030 |
| [User 2] | HR Officer | Attendance, leave, onboarding | UAT-HR-001 to UAT-HR-030 |

#### Management (3 Users)
| Name | Role | Responsibilities | Scripts |
|------|------|------------------|---------|
| [User 1] | Managing Director | Executive dashboard, approvals | UAT-MGT-001 to UAT-MGT-020 |
| [User 2] | Director | Department reviews, reports | UAT-MGT-001 to UAT-MGT-020 |
| [User 3] | Director | Department reviews, reports | UAT-MGT-001 to UAT-MGT-020 |

### 4.3 Participant Prerequisites

All UAT participants must complete the following before testing:

- [ ] Attend departmental training sessions (completed)
- [ ] Receive UAT credentials and login instructions
- [ ] Review relevant process documentation
- [ ] Complete pre-UAT assessment (pass rate ≥70%)
- [ ] Sign UAT participation agreement

---

## 5. UAT Schedule

### 5.1 Overall Timeline

**UAT Duration:** 3 Weeks (15 Business Days)
**Start Date:** [To be scheduled after training completion]
**End Date:** [3 weeks from start date]

### 5.2 Weekly Schedule

#### Week 1: Sales, Purchase, Import (Days 1-5)

| Day | Morning Session (9:00 AM - 1:00 PM) | Afternoon Session (2:00 PM - 6:00 PM) |
|-----|-------------------------------------|--------------------------------------|
| Day 1 (Mon) | Sales Team - Quotations & Orders | Sales Team - Credit & Delivery |
| Day 2 (Tue) | Sales Team - Invoicing & Returns | Sales Team - Reports & Dashboard |
| Day 3 (Wed) | Purchase Team - RFQ & PO Creation | Purchase Team - Vendor Management |
| Day 4 (Thu) | Import Team - LC Creation & Amendment | Import Team - LC Tracking |
| Day 5 (Fri) | Import Team - LC Settlement | Week 1 Review & Issue Triage |

#### Week 2: Warehouse, Manufacturing, HR (Days 6-10)

| Day | Morning Session (9:00 AM - 1:00 PM) | Afternoon Session (2:00 PM - 6:00 PM) |
|-----|-------------------------------------|--------------------------------------|
| Day 6 (Mon) | Warehouse - Goods Receipt & QC | Warehouse - Put-away & Storage |
| Day 7 (Tue) | Warehouse - Picking & Dispatch | Warehouse - Transfers & Adjustments |
| Day 8 (Wed) | Manufacturing - BOM & MO Creation | Manufacturing - Work Orders |
| Day 9 (Thu) | Manufacturing - Material Issue & FG | Manufacturing - Costing & Reports |
| Day 10 (Fri) | HR Team - All Scripts | Week 2 Review & Issue Triage |

#### Week 3: Accounts, Management, Reports, Sign-off (Days 11-15)

| Day | Morning Session (9:00 AM - 1:00 PM) | Afternoon Session (2:00 PM - 6:00 PM) |
|-----|-------------------------------------|--------------------------------------|
| Day 11 (Mon) | Accounts - Journals & Reconciliation | Accounts - AP & Vendor Payments |
| Day 12 (Tue) | Accounts - AR & Customer Receipts | Accounts - VAT & Regulatory |
| Day 13 (Wed) | Accounts - Financial Reports | Accounts - Month-end Closing |
| Day 14 (Thu) | Management - Dashboards & KPIs | Management - Approvals & Audit |
| Day 15 (Fri) | Final Issue Resolution | UAT Sign-off Ceremony |

### 5.3 Daily Schedule Template

```
09:00 - 09:30  : Daily Standup Meeting
09:30 - 10:00  : Review previous day's issues
10:00 - 13:00  : Morning Testing Session
13:00 - 14:00  : Lunch Break
14:00 - 17:30  : Afternoon Testing Session
17:30 - 18:00  : Daily Wrap-up & Issue Logging
```

### 5.4 Key Milestones

| Milestone | Date | Deliverable |
|-----------|------|-------------|
| UAT Kickoff | Day 1 | UAT environment ready, users onboarded |
| Week 1 Complete | Day 5 | Sales, Purchase, Import scripts executed |
| Week 2 Complete | Day 10 | Warehouse, Mfg, HR scripts executed |
| Testing Complete | Day 14 | All test scripts executed |
| Issue Resolution | Day 15 AM | Critical/major issues resolved |
| UAT Sign-off | Day 15 PM | Formal acceptance document signed |

---

## 6. UAT Environment Setup

### 6.1 Staging Server Configuration

#### Hardware Specifications

| Component | Specification |
|-----------|--------------|
| Server Type | Virtual Machine (Production-like) |
| CPU | 8 Cores (matching production) |
| RAM | 32 GB |
| Storage | 500 GB SSD |
| Network | 1 Gbps LAN |
| OS | Ubuntu Server 24.04 LTS |

#### Software Stack

| Component | Version | Purpose |
|-----------|---------|---------|
| Odoo CE | 19.0 | ERP Application |
| PostgreSQL | 15 | Database |
| Nginx | Latest | Reverse Proxy |
| Redis | Latest | Caching & Sessions |
| Python | 3.11+ | Runtime |

#### Odoo Configuration

```ini
[options]
admin_passwd = [SECURE_ADMIN_PASSWORD]
db_host = localhost
db_port = 5432
db_user = odoo
db_password = [SECURE_DB_PASSWORD]
addons_path = /opt/odoo/addons,/opt/odoo/custom_addons
logfile = /var/log/odoo/odoo-server.log
log_level = info
proxy_mode = True
workers = 4
max_cron_threads = 2
limit_memory_hard = 2684354560
limit_memory_soft = 2147483648
```

### 6.2 Test Data Preparation

#### Data Sources

| Data Type | Source | Volume | Preparation |
|-----------|--------|--------|-------------|
| Products | Production (anonymized) | 500+ SKUs | Anonymize names, keep categories |
| Customers | Production (anonymized) | 2,000+ | Mask contact info, keep structure |
| Vendors | Production (anonymized) | 150+ | Mask contact info, keep structure |
| Chart of Accounts | Production | Full COA | No changes needed |
| Employees | Test data | 70+ | Synthetic data |
| Historical Transactions | Production (last 6 months) | ~50,000 | Anonymize sensitive data |

#### Anonymization Rules

- Customer/Company names: Replace with "Customer-001", "Vendor-001" format
- Contact phone numbers: Replace with dummy numbers (01XXX-XXXXXX)
- Email addresses: Replace with test@smarttest.local
- Bank account numbers: Replace with dummy numbers
- Sensitive remarks: Replace with "[ANONYMIZED]"

### 6.3 User Account Provisioning

#### Account Structure

| User Type | Count | Naming Convention | Password Policy |
|-----------|-------|-------------------|-----------------|
| Sales Users | 5 | uat_sales_01 to uat_sales_05 | Temp123!@# |
| Purchase Users | 3 | uat_pur_01 to uat_pur_03 | Temp123!@# |
| Import Users | 3 | uat_imp_01 to uat_imp_03 | Temp123!@# |
| Warehouse Users | 5 | uat_wh_01 to uat_wh_05 | Temp123!@# |
| Manufacturing Users | 3 | uat_mfg_01 to uat_mfg_03 | Temp123!@# |
| Accounts Users | 4 | uat_acc_01 to uat_acc_04 | Temp123!@# |
| HR Users | 2 | uat_hr_01 to uat_hr_02 | Temp123!@# |
| Management Users | 3 | uat_mgt_01 to uat_mgt_03 | Temp123!@# |

**Note:** All users must change password on first login.

### 6.4 Access URLs

| Environment | URL | Access |
|-------------|-----|--------|
| UAT Staging | https://uat.smartdistributionbd.com | UAT participants only |
| Login Page | https://uat.smartdistributionbd.com/web/login | All users |
| Database Manager | https://uat.smartdistributionbd.com/web/database/manager | Admin only |

### 6.5 Backup and Reset Procedures

#### Daily Backup Schedule

| Time | Action | Retention |
|------|--------|-----------|
| 11:00 PM | Automated database backup | 7 days |
| 11:30 PM | Filestore backup | 7 days |
| Before UAT | Full environment snapshot | Until UAT complete |

#### Reset Procedures

**Scenario 1: End of Day Reset (if needed)**
```bash
# Restore to morning state
sudo systemctl stop odoo
sudo -u postgres pg_restore -d uat_db /backup/uat_morning.dump
sudo systemctl start odoo
```

**Scenario 2: Complete Environment Reset**
```bash
# Full reset from baseline
sudo systemctl stop odoo
sudo -u postgres dropdb uat_db
sudo -u postgres createdb uat_db
sudo -u postgres pg_restore -d uat_db /backup/uat_baseline.dump
sudo systemctl start odoo
```

#### UAT Support Contact

| Role | Name | Contact | Responsibility |
|------|------|---------|----------------|
| UAT Coordinator | [Name] | [Phone/Email] | Overall coordination |
| Technical Support | [Name] | [Phone/Email] | Technical issues, resets |
| Functional Support | [Name] | [Phone/Email] | Process questions |

---

## 7. UAT Test Scripts

### 7.1 Test Script Format Guide

Each UAT test script follows this standardized format:

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-[DEPT]-###                            │
│ Department      : [Department Name]                         │
│ User Role       : [Role of tester]                          │
│ Business Process: [High-level process name]                 │
│ Test Date       : [DD/MM/YYYY]                              │
│ Tester Name     : [Name of person executing test]           │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • List of prerequisites that must be met before testing     │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Sample values to use during testing                       │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│ 1. Step-by-step instructions                                │
│ 2. Written in business-friendly language                    │
│ 3. Include specific field names and button labels           │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Clear description of what should happen                   │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT (To be filled by tester)                      │
│ • What actually happened during test                        │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ • Ease of use rating (1-5)                                  │
│ • Comments and suggestions                                  │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│ • Any problems encountered                                  │
│ • Screenshots if applicable                                 │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### 7.2 Legend and Symbols

| Symbol | Meaning |
|--------|---------|
| → | Navigate to/Click on |
| [Field] | Form field or input box |
| "Text" | Exact text to enter or button label |
| (Note) | Additional guidance |
| ⏱ | Wait for system response |
| 📎 | Document to attach |

---

## SALES TEAM TEST SCRIPTS (50 Scripts)

### Script UAT-SAL-001: Create Quotation with Price List

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-001                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Create Customer Quotation                 │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • User has Sales Officer role access                        │
│ • Customer records exist in system                          │
│ • Price list is configured for products                     │
│ • Product catalog is loaded                                 │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Customer: Demo Customer (or any existing customer)        │
│ • Product: SmartCare Wet Wipes 80s                          │
│ • Quantity: 100 units                                       │
│ • Price List: Distributor Price List                        │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Login to the system with your credentials                │
│                                                             │
│ 2. From the main menu, click on "Sales" → "Quotations"     │
│                                                             │
│ 3. Click the "New" button (top-left corner)                │
│                                                             │
│ 4. In the [Customer] field, start typing the customer name  │
│    (e.g., "Demo Customer")                                  │
│    → Select the customer from the dropdown list             │
│                                                             │
│ 5. Verify that customer details auto-populate:              │
│    • Address                                                │
│    • Contact person                                         │
│    • Credit limit information                               │
│                                                             │
│ 6. In the [Pricelist] field, select "Distributor Price List"│
│                                                             │
│ 7. In the [Order Lines] section, click "Add a line"         │
│                                                             │
│ 8. In the product column, search for "SmartCare Wet Wipes"  │
│    → Select the product                                     │
│                                                             │
│ 9. Enter [Quantity]: 100                                    │
│                                                             │
│ 10. Press Tab or click outside the field                    │
│     ⏱ Wait for the system to auto-calculate:               │
│       • Unit Price (from price list)                        │
│       • Taxes (VAT as applicable)                           │
│       • Subtotal                                          │
│                                                             │
│ 11. Verify the [Expiration] date is set (default 30 days)   │
│                                                             │
│ 12. Click "Save" button (top-left)                          │
│                                                             │
│ 13. Verify the quotation number is auto-generated           │
│     Format: SO/2026/XXXXX                                   │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Quotation is created successfully                         │
│ • Quotation number is assigned (SO/2026/XXXXX)              │
│ • Unit price auto-populates from price list                 │
│ • Taxes calculate correctly (VAT 15% if applicable)         │
│ • Total amount calculates correctly                         │
│ • Status shows as "Quotation"                               │
│ • Customer information is correct                           │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-002: Convert Quotation to Sales Order

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-002                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Convert Quotation to Sales Order          │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • UAT-SAL-001 completed successfully                        │
│ • Quotation exists in "Quotation" status                    │
│ • Customer is not blocked                                   │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Use quotation created in UAT-SAL-001                      │
│ • Or any existing quotation with "Quotation" status         │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Sales → Quotations                          │
│                                                             │
│ 2. Find the quotation created in previous test              │
│    (Use search if needed)                                   │
│                                                             │
│ 3. Click on the quotation to open it                        │
│                                                             │
│ 4. Review the quotation details:                            │
│    • Customer name                                          │
│    • Products and quantities                                │
│    • Pricing and totals                                     │
│                                                             │
│ 5. Click the "Confirm" button (top of the form)            │
│                                                             │
│ 6. When confirmation dialog appears, click "Confirm" again  │
│                                                             │
│ 7. Wait for system processing                               │
│                                                             │
│ 8. Observe the status change at the top of the form         │
│                                                             │
│ 9. Verify new buttons appear:                              │
│    • "Create Invoice"                                       │
│    • "Delivery" (if applicable)                             │
│                                                             │
│ 10. Check the document title changes to "Sales Order"       │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Status changes from "Quotation" to "Sales Order"          │
│ • Document title updates to show "Sales Order"              │
│ • New action buttons appear (Create Invoice, Delivery)      │
│ • Order number remains the same                             │
│ • No error messages displayed                               │
│ • System displays success message (green notification)      │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-003: Credit Limit Validation - Within Limit

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-003                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Credit Limit Validation                   │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Customer with defined credit limit exists                 │
│ • Customer has existing outstanding balance                 │
│ • User has Sales Officer role                               │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Customer: Select customer with:                           │
│   - Credit Limit: BDT 500,000                              │
│   - Current Balance: BDT 100,000                           │
│ • New Order Amount: BDT 200,000 (within remaining limit)    │
│ • Product: Any product                                      │
│ • Quantity: Sufficient to create BDT 200,000 order          │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Sales → Quotations                          │
│                                                             │
│ 2. Click "New" to create new quotation                      │
│                                                             │
│ 3. Select the test customer in [Customer] field             │
│                                                             │
│ 4. Add products to create an order worth BDT 200,000        │
│                                                             │
│ 5. Save the quotation                                       │
│                                                             │
│ 6. Note any warning messages about credit limit             │
│                                                             │
│ 7. Click "Confirm" to convert to Sales Order                │
│                                                             │
│ 8. Observe system response                                  │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • No credit limit warning appears (within limit)            │
│ • Order confirms successfully                               │
│ • System allows proceeding without approval                 │
│ • Available credit shown correctly (BDT 200,000 remaining)  │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-004: Credit Limit Validation - Exceeds Limit

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-004                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer / Sales Manager             │
│ Business Process: Credit Limit Exceeds - Approval Required  │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Customer with defined credit limit exists                 │
│ • Customer has existing outstanding balance                 │
│ • Sales Manager is available for approval                   │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Customer: Select customer with:                           │
│   - Credit Limit: BDT 500,000                              │
│   - Current Balance: BDT 400,000                           │
│ • New Order Amount: BDT 200,000 (exceeds limit)             │
│   - Remaining credit: BDT 100,000                          │
│   - New order exceeds by: BDT 100,000                      │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Login as Sales Officer                                   │
│                                                             │
│ 2. Create new quotation for test customer                   │
│                                                             │
│ 3. Add products worth BDT 200,000                          │
│                                                             │
│ 4. Save the quotation                                       │
│                                                             │
│ 5. Observe credit limit warning:                           │
│    → Check for warning banner/message                       │
│    → Message should indicate exceeded limit                 │
│                                                             │
│ 6. Attempt to confirm the order                             │
│                                                             │
│ 7. Verify system blocks confirmation                        │
│                                                             │
│ 8. Check for "Request Approval" or similar button          │
│                                                             │
│ 9. Click "Request Approval" button                          │
│                                                             │
│ 10. Add comments in the approval request                    │
│                                                             │
│ 11. Submit approval request                                 │
│                                                             │
│ 12. Login as Sales Manager                                  │
│                                                             │
│ 13. Navigate to approval inbox/notifications                │
│                                                             │
│ 14. Review the approval request                             │
│                                                             │
│ 15. Approve the order                                       │
│                                                             │
│ 16. Login back as Sales Officer                             │
│                                                             │
│ 17. Verify order status changed to "Approved"               │
│                                                             │
│ 18. Confirm the order                                       │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Warning displayed when credit limit exceeded              │
│ • Sales Officer cannot confirm without approval             │
│ • Approval workflow triggered automatically                 │
│ • Sales Manager receives notification                       │
│ • Manager can approve/reject with comments                  │
│ • After approval, Sales Officer can confirm                 │
│ • Audit trail records approval history                      │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-005: Create Delivery Order from Sales Order

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-005                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Create Delivery Order                     │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Confirmed sales order exists                              │
│ • Products have sufficient stock in warehouse               │
│ • User has delivery creation permission                     │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Sales Order: Use order from UAT-SAL-002                   │
│ • Warehouse: Main Warehouse                                 │
│ • Products: Must have available stock                       │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Open the confirmed sales order                           │
│                                                             │
│ 2. Verify status shows "Sales Order"                        │
│                                                             │
│ 3. Click "Delivery" smart button or tab                     │
│                                                             │
│ 4. Review delivery order details:                          │
│    • Source Document (linked to SO)                         │
│    • Customer information                                   │
│    • Products and quantities                                │
│    • Source Location (warehouse)                            │
│    • Destination Location (customer)                        │
│                                                             │
│ 5. Verify [Scheduled Date] is populated                     │
│                                                             │
│ 6. Verify [Responsible] field (warehouse person)            │
│                                                             │
│ 7. If needed, update quantities (partial delivery)          │
│                                                             │
│ 8. Click "Mark as Todo" button                              │
│                                                             │
│ 9. Verify status changes to "Waiting Availability"          │
│                                                             │
│ 10. Check "Check Availability" button is visible            │
│                                                             │
│ 11. Click "Check Availability"                              │
│                                                             │
│ 12. Verify status changes to "Ready"                        │
│                                                             │
│ 13. Click "Validate" button                                 │
│                                                             │
│ 14. Confirm the validation in the dialog                    │
│                                                             │
│ 15. Verify status changes to "Done"                         │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Delivery order is created automatically                   │
│ • All SO line items appear in DO                            │
│ • Stock reservation occurs when available                   │
│ • DO status progresses correctly:                          │
│   Draft → Waiting → Ready → Done                            │
│ • Stock levels reduced after validation                     │
│ • Serial/lot numbers assigned if tracked                    │
│ • DO number assigned (WH/OUT/XXXXX)                         │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```


### Script UAT-SAL-006: Create Customer Invoice from Sales Order

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-006                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Create Customer Invoice                   │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Confirmed sales order exists                              │
│ • Products delivered (optional for invoicing policy)        │
│ • User has invoicing permission                             │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Sales Order: Use order from UAT-SAL-002                   │
│ • Invoice Type: Regular Invoice                             │
│ • Currency: BDT                                             │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Open the confirmed sales order                           │
│                                                             │
│ 2. Click "Create Invoice" button                            │
│                                                             │
│ 3. In the Create Invoice dialog, select:                   │
│    • "Regular Invoice" option                               │
│                                                             │
│ 4. Click "Create and View Invoice"                          │
│                                                             │
│ 5. Review the invoice details:                             │
│    • Customer name and address                              │
│    • Invoice date (today's date in Bangla format)           │
│    • Due date calculation                                   │
│    • Source document (SO number)                            │
│    • Product lines with:                                    │
│      - Description                                          │
│      - Quantity                                             │
│      - Unit price                                           │
│      - Taxes (VAT)                                          │
│      - Amount                                               │
│                                                             │
│ 6. Verify invoice total calculation                         │
│                                                             │
│ 7. Verify VAT calculation (15% if applicable)               │
│                                                             │
│ 8. Add any additional notes if needed                       │
│                                                             │
│ 9. Click "Confirm" button                                   │
│                                                             │
│ 10. Verify status changes to "Posted"                       │
│                                                             │
│ 11. Note the Invoice Number (INV/2026/XXXXX)                │
│                                                             │
│ 12. Verify "Print Invoice" button is available              │
│                                                             │
│ 13. Click "Print Invoice" to preview                        │
│                                                             │
│ 14. Review printed invoice format:                         │
│     • Company letterhead                                    │
│     • Customer details                                      │
│     • Product table                                         │
│     • Tax details                                           │
│     • Total in words (Bangla/Taka format)                   │
│     • Authorized signature area                             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Invoice created with all line items from SO               │
│ • Invoice number auto-generated                             │
│ • Taxes calculated correctly (VAT 15%)                      │
│ • Invoice total = Subtotal + VAT                            │
│ • Status changes to "Posted" after confirm                  │
│ • Print format shows professional layout                    │
│ • All amounts in BDT currency                               │
│ • Bangla date format displayed                              │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-007: Apply Customer Payment

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-007                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer / Accountant                │
│ Business Process: Record Customer Payment                   │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Customer invoice exists (from UAT-SAL-006)                │
│ • Customer has outstanding balance                          │
│ • Bank/cash account configured                              │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Customer: Same as invoice customer                        │
│ • Invoice: INV/2026/XXXXX                                   │
│ • Payment Amount: Partial or full payment                   │
│ • Payment Method: Bank or Cash                              │
│ • Payment Date: Today (Bangla date format)                  │
│ • Reference: Check number or deposit slip                   │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Accounting → Customers → Payments            │
│                                                             │
│ 2. Click "New" button                                       │
│                                                             │
│ 3. Select [Customer] from dropdown                          │
│                                                             │
│ 4. Verify customer outstanding amount shows                 │
│                                                             │
│ 5. In [Payment Type], select "Receive Money"                │
│                                                             │
│ 6. Select [Payment Method]: Bank or Cash                    │
│                                                             │
│ 7. Select specific bank/cash journal                        │
│                                                             │
│ 8. Enter [Amount] of payment                                │
│    (e.g., full invoice amount or partial)                   │
│                                                             │
│ 9. Verify [Currency] is BDT                                 │
│                                                             │
│ 10. [Payment Date] should be today (DD/MM/YYYY BD)          │
│                                                             │
│ 11. Enter [Memo/Reference]:                                 │
│     "Payment against INV/2026/XXXXX"                        │
│                                                             │
│ 12. If partial payment, click "Add" to allocate             │
│                                                             │
│ 13. Select invoice to apply payment to                      │
│                                                             │
│ 14. Enter allocation amount                                 │
│                                                             │
│ 15. Click "Confirm" button                                  │
│                                                             │
│ 16. Verify payment is posted                                │
│                                                             │
│ 17. Verify payment number assigned                          │
│                                                             │
│ 18. Go back to customer invoice                             │
│                                                             │
│ 19. Verify payment appears in invoice                       │
│                                                             │
│ 20. Check outstanding amount reduced                        │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Payment recorded successfully                             │
│ • Payment number generated (PAY/2026/XXXXX)                 │
│ • Journal entry created in accounting                       │
│ • Customer balance updated                                  │
│ • Invoice shows payment applied                             │
│ • Outstanding amount reduced correctly                      │
│ • If full payment, invoice shows "Paid"                     │
│ • Bank/cash balance updated                                 │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-008: Process Sales Return

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-008                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Sales Return Processing                   │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Delivered sales order exists                              │
│ • Products were delivered to customer                       │
│ • Return reason documented                                  │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Original SO: Use delivered order                          │
│ • Return Product: One or more products from SO              │
│ • Return Quantity: Partial or full quantity                 │
│ • Return Reason: Damaged goods / Wrong item                 │
│ • Warehouse: Same as original delivery                      │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Sales → Orders → Sales Orders               │
│                                                             │
│ 2. Find and open the delivered sales order                  │
│                                                             │
│ 3. Click "Return" button                                    │
│                                                             │
│ 4. In the Return dialog:                                   │
│    • Verify products listed                                 │
│    • Modify quantities for partial return                   │
│    • Select return reason                                   │
│                                                             │
│ 5. Click "Return" to create return order                    │
│                                                             │
│ 6. Review the Return Order:                                │
│    • Original Delivery Order reference                      │
│    • Product lines with return quantities                   │
│    • Return location (warehouse)                            │
│                                                             │
│ 7. Click "Validate" when goods received back                │
│                                                             │
│ 8. Verify stock is returned to warehouse                    │
│                                                             │
│ 9. Go back to original SO                                   │
│                                                             │
│ 10. Click "Create Invoice" for credit note                  │
│                                                             │
│ 11. Select "Credit Note" option                             │
│                                                             │
│ 12. Verify credit note created with:                       │
│     • Negative amounts                                      │
│     • Return reference                                      │
│     • Original invoice link                                 │
│                                                             │
│ 13. Confirm the credit note                                 │
│                                                             │
│ 14. Verify customer balance adjusted                        │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Return order created from delivery                        │
│ • Stock returned to warehouse                               │
│ • Credit note generated automatically                       │
│ • Credit note reduces customer balance                      │
│ • Original SO shows return reference                        │
│ • Stock levels updated correctly                            │
│ • Audit trail maintained                                    │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-009: Create Sales Commitment

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-009                               │
│ Department      : Sales                                     │
│ User Role       : Sales Officer                             │
│ Business Process: Sales Commitment/Booking                  │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Customer record exists                                    │
│ • Products available in catalog                             │
│ • User has commitment creation permission                   │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Customer: Regular customer                                │
│ • Commitment Date: Future date                              │
│ • Products: Multiple products with quantities               │
│ • Expected Delivery: Date range                             │
│ • Notes: Special instructions                               │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Sales → Commitments                         │
│                                                             │
│ 2. Click "New" button                                       │
│                                                             │
│ 3. Select [Customer]                                        │
│                                                             │
│ 4. Enter [Commitment Date]                                  │
│                                                             │
│ 5. Enter [Expected Delivery Date]                           │
│                                                             │
│ 6. In commitment lines, add products:                      │
│    • Click "Add a line"                                     │
│    • Select product                                         │
│    • Enter committed quantity                               │
│    • Enter expected price                                   │
│    • Repeat for all products                                │
│                                                             │
│ 7. Add [Notes] if any special instructions                  │
│                                                             │
│ 8. Select [Salesperson] responsible                         │
│                                                             │
│ 9. Click "Save"                                             │
│                                                             │
│ 10. Verify commitment number generated                      │
│                                                             │
│ 11. Verify status is "Draft"                                │
│                                                             │
│ 12. Click "Confirm" to activate commitment                  │
│                                                             │
│ 13. Verify status changes to "Confirmed"                    │
│                                                             │
│ 14. Check commitment appears in tracking report             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Commitment created with unique number                     │
│ • All products and quantities recorded                      │
│ • Status tracks commitment lifecycle                        │
│ • Commitment visible in reports                             │
│ • Can convert to quotation later                            │
│ • Alerts for expiring commitments                           │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-010: Generate Product-wise Sales Report

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-SAL-010                               │
│ Department      : Sales                                     │
│ User Role       : Sales Manager                             │
│ Business Process: Sales Reporting - Product-wise            │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Sales transactions exist in system                        │
│ • User has report access permission                         │
│ • Date range with data selected                             │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Date Range: Last month                                    │
│ • Group By: Product                                         │
│ • Filters: None or specific category                        │
│ • Output: PDF/Excel                                         │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Sales → Reporting → Sales Analysis           │
│                                                             │
│ 2. Click "Product-wise Sales Report"                        │
│                                                             │
│ 3. In the report wizard:                                   │
│    • Select [Start Date] (e.g., 01/01/2026 BD)              │
│    • Select [End Date] (e.g., 31/01/2026 BD)                │
│    • Select [Product Category] (optional)                   │
│    • Choose [Output Format]: PDF or Excel                   │
│                                                             │
│ 4. Click "Generate Report"                                  │
│                                                             │
│ 5. Wait for report generation                               │
│                                                             │
│ 6. Review report content:                                  │
│    • Report title and date range                            │
│    • Product names                                          │
│    • Quantity sold                                          │
│    • Unit price (average)                                   │
│    • Total sales value                                      │
│    • VAT amount                                             │
│    • Grand total                                            │
│                                                             │
│ 7. Verify products grouped correctly                        │
│                                                             │
│ 8. Check totals calculate correctly                         │
│                                                             │
│ 9. Export to PDF and verify formatting                      │
│                                                             │
│ 10. Export to Excel and verify data integrity               │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Report generated successfully                             │
│ • All products within date range included                   │
│ • Quantities and values accurate                            │
│ • Totals calculate correctly                                │
│ • PDF format professional layout                            │
│ • Excel format allows data manipulation                     │
│ • All amounts in BDT                                        │
│ • Date format in Bangla (DD/MM/YYYY)                        │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-SAL-011 to UAT-SAL-020: Additional Sales Scripts Summary

Due to document size, the following sales scripts are summarized with key test points. Full detailed scripts follow the same format as above.

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-SAL-011 | Brand-wise Sales Report | Filter by brand, export options, comparative analysis |
| UAT-SAL-012 | Area-wise Sales Report | Territory grouping, map visualization, performance metrics |
| UAT-SAL-013 | Customer-wise Sales Report | Top customers, aging analysis, payment history |
| UAT-SAL-014 | Salesperson Performance Report | Individual targets, achievement %, commission calc |
| UAT-SAL-015 | Create Customer with Credit Limit | Customer master, credit terms, payment terms setup |
| UAT-SAL-016 | Update Customer Information | Edit customer, address change, contact update |
| UAT-SAL-017 | Price List Management | Create price list, assign to customer, volume discounts |
| UAT-SAL-018 | Sales Target Setting | Monthly targets, product-wise targets, assign salesperson |
| UAT-SAL-019 | Quotation Revision | Revise quotation, version tracking, approval flow |
| UAT-SAL-020 | Sales Order Cancellation | Cancel order, reason capture, stock release |

### Script UAT-SAL-021 to UAT-SAL-030: Sales Scripts Continued

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-SAL-021 | Partial Delivery | Ship partial quantity, backorder creation |
| UAT-SAL-022 | Partial Invoice | Invoice delivered quantity only |
| UAT-SAL-023 | Multiple Delivery from Single SO | Split shipment, tracking |
| UAT-SAL-024 | Customer Advance Payment | Record advance, apply to SO |
| UAT-SAL-025 | Customer Deposit Management | Deposit tracking, application |
| UAT-SAL-026 | Sales Promotion Application | Discount codes, promo pricing |
| UAT-SAL-027 | Volume Discount Calculation | Tier pricing, auto-calculation |
| UAT-SAL-028 | Early Payment Discount | Terms setup, discount application |
| UAT-SAL-029 | Customer Statement Generation | Monthly statement, open items |
| UAT-SAL-030 | Customer Aging Report | 30/60/90 day buckets |

### Script UAT-SAL-031 to UAT-SAL-040: Sales Scripts Continued

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-SAL-031 | Duplicate Customer Check | System alert, merge process |
| UAT-SAL-032 | Customer Classification | Segment, category, tags |
| UAT-SAL-033 | Route Planning for Delivery | Territory assignment, sequence |
| UAT-SAL-034 | Sales Forecasting | Predictive analysis, trends |
| UAT-SAL-035 | Lost Order Analysis | Reason capture, reporting |
| UAT-SAL-036 | Competitor Tracking | Competitor info, win/loss |
| UAT-SAL-037 | Sales Pipeline Management | Stage tracking, probability |
| UAT-SAL-038 | Lead Conversion to Customer | CRM flow, opportunity tracking |
| UAT-SAL-039 | Customer Visit Recording | Visit log, outcomes, follow-up |
| UAT-SAL-040 | Sales Call Recording | Call log, notes, reminders |

### Script UAT-SAL-041 to UAT-SAL-050: Sales Scripts Final Set

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-SAL-041 | Daily Sales Summary | Day-end report, reconciliation |
| UAT-SAL-042 | Monthly Sales Closing | Month-end process, accruals |
| UAT-SAL-043 | Sales Budget vs Actual | Variance analysis, drill-down |
| UAT-SAL-044 | Product Profitability | Margin analysis by product |
| UAT-SAL-045 | Customer Profitability | Margin by customer |
| UAT-SAL-046 | Sales Return Analysis | Return reasons, trends |
| UAT-SAL-047 | Outstanding Collection Report | Due amounts, follow-up list |
| UAT-SAL-048 | Sales Commission Calculation | Commission rules, payout |
| UAT-SAL-049 | Multi-Currency Quotation | USD/EUR pricing, conversion |
| UAT-SAL-050 | Sales Dashboard Review | KPI widgets, drill-down |

---

## PURCHASE/IMPORT TEAM TEST SCRIPTS (40 Scripts)

### Script UAT-PUR-001: Create Request for Quotation (RFQ)

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-001                               │
│ Department      : Purchase                                  │
│ User Role       : Procurement Officer                       │
│ Business Process: Create RFQ for Procurement                │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Product records exist in system                           │
│ • Vendor records exist                                      │
│ • User has purchase user access                             │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Product: Raw material or trading product                  │
│ • Quantity: 1000 units                                      │
│ • Target Price: BDT 50/unit (estimated)                     │
│ • Required Date: 30 days from today                         │
│ • Vendors: 3 potential suppliers                            │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Purchase → Orders → Requests for Quotation   │
│                                                             │
│ 2. Click "New" button                                       │
│                                                             │
│ 3. System auto-generates RFQ number (P00XXX)                │
│                                                             │
│ 4. In [Vendor] field, start typing vendor name              │
│    → Select vendor from dropdown                            │
│    (Note: For RFQ, vendor may be left blank initially)      │
│                                                             │
│ 5. Select [Currency]: BDT (or USD for import)               │
│                                                             │
│ 6. Enter [Order Deadline] - date when quotes due            │
│                                                             │
│ 7. In [Products] tab, click "Add a line"                    │
│                                                             │
│ 8. Select product from catalog                              │
│                                                             │
│ 9. Enter [Quantity]: 1000                                   │
│                                                             │
│ 10. [Unit of Measure] auto-populates                        │
│                                                             │
│ 11. Enter [Estimated Unit Price]: 50.00                     │
│                                                             │
│ 12. Add more products if needed                             │
│                                                             │
│ 13. In [Other Information] tab:                            │
│     • Select [Deliver To]: Warehouse                        │
│     • Enter [Expected Arrival]                              │
│                                                             │
│ 14. Click "Save"                                            │
│                                                             │
│ 15. Verify RFQ number assigned                              │
│                                                             │
│ 16. Click "Print RFQ" to preview                            │
│                                                             │
│ 17. Click "Send by Email" to send to vendors                │
│                                                             │
│ 18. Select email template                                   │
│                                                             │
│ 19. Add multiple vendor emails                              │
│                                                             │
│ 20. Click "Send"                                            │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • RFQ created with unique number                            │
│ • Product details captured correctly                        │
│ • Email sent to multiple vendors                            │
│ • Status shows as "RFQ"                                     │
│ • RFQ appears in vendor portal (if configured)              │
│ • Email copy saved in chatter                               │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-002: Vendor Comparison and Selection

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-002                               │
│ Department      : Purchase                                  │
│ User Role       : Procurement Officer / Import Manager      │
│ Business Process: Compare Vendor Quotations                 │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • RFQ sent to multiple vendors                              │
│ • Vendor quotations received                                │
│ • Prices entered in system                                  │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • RFQ: Use RFQ from UAT-PUR-001                             │
│ • Vendor A Quote: BDT 45,000 (1000 units @ 45)              │
│ • Vendor B Quote: BDT 48,000 (1000 units @ 48)              │
│ • Vendor C Quote: BDT 44,000 (1000 units @ 44)              │
│ • Selection Criteria: Price, Delivery, Quality              │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Purchase → Orders → Requests for Quotation   │
│                                                             │
│ 2. Find and open the RFQ                                    │
│                                                             │
│ 3. Review status should be "RFQ Sent"                       │
│                                                             │
│ 4. Click "Compare Product Lines" button                     │
│                                                             │
│ 5. Alternative: Click "Alternative Quotations" smart button │
│                                                             │
│ 6. Review comparison table showing:                        │
│    • Vendor names                                           │
│    • Product names                                          │
│    • Quantities                                             │
│    • Unit prices                                            │
│    • Totals                                                 │
│    • Delivery dates                                         │
│    • Terms                                                  │
│                                                             │
│ 7. Analyze vendor offers:                                  │
│    • Compare prices                                         │
│    • Review delivery schedules                              │
│    • Check payment terms                                    │
│    • Consider quality ratings                               │
│                                                             │
│ 8. Select the best vendor (Vendor C - lowest price)         │
│                                                             │
│ 9. Click "Choose" or "Select" for preferred vendor          │
│                                                             │
│ 10. Other vendor quotations are marked as cancelled         │
│                                                             │
│ 11. Return to main RFQ                                      │
│                                                             │
│ 12. Update selected vendor's price if needed                │
│                                                             │
│ 13. Click "Confirm Order" to create PO                      │
│                                                             │
│ 14. Verify RFQ converts to Purchase Order                   │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Comparison view shows all vendor quotes                   │
│ • Prices clearly displayed for comparison                   │
│ • Vendor selection updates RFQ status                       │
│ • Non-selected vendors get cancelled RFQs                   │
│ • Selected vendor price used in PO                          │
│ • Audit trail of selection maintained                       │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-003: Convert RFQ to Purchase Order

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-003                               │
│ Department      : Purchase                                  │
│ User Role       : Procurement Officer                       │
│ Business Process: Create Purchase Order from RFQ            │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • RFQ exists with vendor selected                           │
│ • Prices and terms finalized                                │
│ • Approval obtained if needed                               │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • RFQ: From UAT-PUR-002                                     │
│ • Vendor: Selected vendor (Vendor C)                        │
│ • Total Amount: BDT 44,000                                  │
│ • Payment Terms: 30 days credit                             │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Open the RFQ with selected vendor                        │
│                                                             │
│ 2. Review all details:                                     │
│    • Vendor information                                     │
│    • Product lines                                          │
│    • Quantities                                             │
│    • Unit prices                                            │
│    • Totals                                                 │
│    • Delivery date                                          │
│                                                             │
│ 3. Click "Confirm Order" button                             │
│                                                             │
│ 4. System processes the conversion                          │
│                                                             │
│ 5. Observe status change:                                  │
│    • From "RFQ" to "Purchase Order"                         │
│                                                             │
│ 6. Verify new buttons appear:                              │
│    • "Receive Products"                                     │
│    • "Create Bill"                                          │
│    • "Print PO"                                             │
│                                                             │
│ 7. Note the Purchase Order number                           │
│    Format: P0XXXXX                                          │
│                                                             │
│ 8. Click "Print PO" button                                  │
│                                                             │
│ 9. Review printed PO format:                               │
│    • Company letterhead                                     │
│    • PO number and date                                     │
│    • Vendor details                                         │
│    • Product table                                          │
│    • Terms and conditions                                   │
│    • Authorized signature                                   │
│                                                             │
│ 10. Click "Send by Email" to send PO to vendor              │
│                                                             │
│ 11. Verify email sent confirmation                          │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • RFQ converts to PO successfully                           │
│ • PO number assigned                                        │
│ • Status shows "Purchase Order"                             │
│ • New action buttons available                              │
│ • PO document generated                                     │
│ • Email sent to vendor                                      │
│ • Commitment recorded in accounting                         │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-004: Create Import PO with LC Linkage

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-004                               │
│ Department      : Purchase/Import                           │
│ User Role       : Import Manager                            │
│ Business Process: Create Import Purchase Order              │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Overseas vendor configured                                │
│ • Import products exist in catalog                          │
│ • LC terms defined                                          │
│ • User has import purchase permission                       │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Vendor: Overseas Supplier (e.g., Turkey/Cyprus)           │
│ • Currency: USD                                             │
│ • Product: Imported FMCG product                            │
│ • Quantity: 5000 units                                      │
│ • Unit Price: USD 2.50                                      │
│ • LC Required: Yes                                          │
│ • Payment Terms: LC at Sight                                │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Purchase → Orders → Purchase Orders          │
│                                                             │
│ 2. Click "New" button                                       │
│                                                             │
│ 3. Select [Vendor]: Overseas supplier                       │
│                                                             │
│ 4. System auto-fills vendor details:                       │
│    • Address                                                │
│    • Currency (USD)                                         │
│    • Payment terms                                          │
│                                                             │
│ 5. Verify [Currency] is set to USD                          │
│                                                             │
│ 6. In [Products] tab, click "Add a line"                    │
│                                                             │
│ 7. Select imported product                                  │
│                                                             │
│ 8. Enter [Quantity]: 5000                                   │
│                                                             │
│ 9. Enter [Unit Price]: 2.50                                 │
│    (Price in USD as per vendor quote)                       │
│                                                             │
│ 10. [Taxes] field - select import duty if applicable        │
│                                                             │
│ 11. System calculates line total in USD                     │
│                                                             │
│ 12. In [Other Information] tab:                            │
│     • [Deliver To]: Import Warehouse                        │
│     • [Expected Arrival]: 60 days                           │
│     • [Incoterms]: CIF Chittagong                           │
│     • [LC Required]: Check this box                         │
│                                                             │
│ 13. Click "Save"                                            │
│                                                             │
│ 14. Verify PO total shows in USD                            │
│                                                             │
│ 15. Equivalent BDT shows for reference                      │
│                                                             │
│ 16. Click "Confirm Order"                                   │
│                                                             │
│ 17. Verify status changes to "Purchase Order"               │
│                                                             │
│ 18. Check for "Create LC" button or smart button            │
│                                                             │
│ 19. Click "Create LC" to initiate LC process                │
│                                                             │
│ 20. Verify LC creation screen opens with PO reference       │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Import PO created with USD currency                       │
│ • LC required flag set                                      │
│ • Exchange rate applied for BDT reference                   │
│ • "Create LC" button available after confirmation           │
│ • LC creation screen pre-populated with PO data             │
│ • Import duty/tax fields available                          │
│ • Incoterms properly recorded                               │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-005: Goods Receipt (GRN) with Lot Numbers

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-005                               │
│ Department      : Purchase/Warehouse                        │
│ User Role       : Procurement Officer / Storekeeper         │
│ Business Process: Goods Receipt with Batch Tracking         │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Purchase Order confirmed                                  │
│ • Physical goods received at warehouse                      │
│ • Products are lot-tracked (expiry date)                    │
│ • User has receipt permission                               │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • PO: Confirmed purchase order                              │
│ • Received Quantity: 950 (50 short from PO 1000)            │
│ • Lot Numbers: LOT-2026-A001, LOT-2026-A002                 │
│ • Expiry Dates: 31/12/2026, 30/06/2027                      │
│ • Quality Status: Accepted/Rejected                         │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Purchase → Orders → Purchase Orders          │
│                                                             │
│ 2. Find and open the confirmed PO                           │
│                                                             │
│ 3. Click "Receive Products" button                          │
│                                                             │
│ 4. Receipt form opens with PO details                       │
│                                                             │
│ 5. Verify [Source Document] shows PO number                 │
│                                                             │
│ 6. In [Operations] tab, review product lines:              │
│    • Product name                                           │
│    • Ordered quantity                                       │
│    • [Done] quantity (default = ordered)                    │
│                                                             │
│ 7. Update [Done] quantity if partial receipt:              │
│    Change from 1000 to 950                                  │
│                                                             │
│ 8. Click on product line to expand details                  │
│                                                             │
│ 9. Click "Add lot" or lot icon                              │
│                                                             │
│ 10. In lot assignment screen:                              │
│     • Click "Add a line"                                    │
│     • Enter [Lot/Serial Number]: LOT-2026-A001              │
│     • Enter [Quantity]: 500                                 │
│     • Enter [Expiry Date]: 31/12/2026                       │
│     • Click "Add a line" again                              │
│     • Enter [Lot/Serial Number]: LOT-2026-A002              │
│     • Enter [Quantity]: 450                                 │
│     • Enter [Expiry Date]: 30/06/2027                       │
│                                                             │
│ 11. Verify total lots = received quantity (950)             │
│                                                             │
│ 12. Add [Quality Check] notes if applicable                 │
│                                                             │
│ 13. Click "Validate" button                                 │
│                                                             │
│ 14. If backorder needed for short quantity:                │
│     • System asks about backorder                           │
│     • Select "Create Backorder"                             │
│                                                             │
│ 15. Verify receipt status changes to "Done"                 │
│                                                             │
│ 16. Note the Receipt Number (WH/IN/XXXXX)                   │
│                                                             │
│ 17. Verify stock updated in warehouse                       │
│                                                             │
│ 18. Check lot numbers recorded in inventory                 │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Receipt created and validated                             │
│ • Lot numbers assigned to quantities                        │
│ • Expiry dates recorded                                     │
│ • Stock updated in warehouse                                │
│ • Backorder created for pending quantity (if partial)       │
│ • Receipt number generated                                  │
│ • PO shows receipt reference                                │
│ • Inventory valuation updated                               │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-006: Vendor Bill with VAT/AIT Challan

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-006                               │
│ Department      : Purchase/Accounts                         │
│ User Role       : Accountant / Procurement Officer          │
│ Business Process: Create Vendor Bill with VAT/AIT           │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Goods received (GRN completed)                            │
│ • Vendor invoice received                                   │
│ • VAT/AIT challan information available                     │
│ • User has vendor bill creation permission                  │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • PO/Receipt: From UAT-PUR-005                              │
│ • Vendor Invoice No: INV-VEND-2026-001                      │
│ • Invoice Date: Today                                       │
│ • Amount: BDT 44,000                                        │
│ • VAT Amount: BDT 6,600 (15% of 44,000)                     │
│ • AIT Amount: BDT 440 (1% of 44,000)                        │
│ • VAT Challan No: VAT-2026-XXXXX                            │
│ • AIT Challan No: AIT-2026-XXXXX                            │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Purchase → Orders → Purchase Orders          │
│                                                             │
│ 2. Open the PO with completed receipt                       │
│                                                             │
│ 3. Click "Create Bill" button                               │
│                                                             │
│ 4. Vendor bill form opens with PO details                   │
│                                                             │
│ 5. Verify [Vendor] is pre-filled                            │
│                                                             │
│ 6. Enter [Bill Date]: Today's date                          │
│                                                             │
│ 7. Enter [Vendor Bill Reference]: INV-VEND-2026-001         │
│                                                             │
│ 8. In [Invoice Lines] tab, review:                         │
│    • Products from PO                                       │
│    • Quantities (should match receipt)                      │
│    • Unit prices                                            │
│                                                             │
│ 9. Verify amounts match vendor invoice                      │
│                                                             │
│ 10. Add VAT/AIT information:                               │
│     • Scroll to tax section                                 │
│     • Verify VAT 15% calculated                             │
│     • Verify AIT 1% calculated (if applicable)              │
│                                                             │
│ 11. Click "Add VAT Challan" button or field                 │
│                                                             │
│ 12. Enter [VAT Challan Number]: VAT-2026-XXXXX              │
│                                                             │
│ 13. Enter [VAT Challan Date]: Date of payment               │
│                                                             │
│ 14. Enter [AIT Challan Number]: AIT-2026-XXXXX              │
│                                                             │
│ 15. Enter [AIT Challan Date]: Date of payment               │
│                                                             │
│ 16. Upload scanned challan images (optional)                │
│                                                             │
│ 17. Verify [Untaxed Amount]: BDT 44,000                     │
│                                                             │
│ 18. Verify [Tax]: BDT 6,600 (VAT)                           │
│                                                             │
│ 19. Verify [Total]: BDT 50,600                              │
│                                                             │
│ 20. Click "Confirm" button                                  │
│                                                             │
│ 21. Verify status changes to "Posted"                       │
│                                                             │
│ 22. Note the Vendor Bill number                             │
│     Format: BILL/2026/XXXXX                                 │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Vendor bill created with PO reference                     │
│ • VAT calculated at 15%                                     │
│ • AIT calculated at 1% (if applicable)                      │
│ • Challan numbers recorded                                  │
│ • Bill posted to accounting                                 │
│ • AP liability created                                      │
│ • VAT input tax recorded                                    │
│ • Three-way match validated                                 │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-007: Three-Way Matching Verification

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-007                               │
│ Department      : Purchase/Accounts                         │
│ User Role       : Accountant                                │
│ Business Process: Three-Way Matching (PO-GRN-Bill)          │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • PO created and confirmed                                  │
│ • Goods received (GRN)                                      │
│ • Vendor bill received                                      │
│ • All documents exist in system                             │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • PO: P00001 - 1000 units @ BDT 50                          │
│ • GRN: 950 units received                                   │
│ • Bill: 950 units @ BDT 50 = BDT 47,500                     │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Purchase → Orders → Purchase Orders          │
│                                                             │
│ 2. Open a PO with complete cycle                            │
│                                                             │
│ 3. Review smart buttons at top:                            │
│    • Receipts (1)                                           │
│    • Bills (1)                                              │
│                                                             │
│ 4. Click "Receipts" smart button                            │
│                                                             │
│ 5. Verify receipt details match PO                          │
│                                                             │
│ 6. Return to PO                                             │
│                                                             │
│ 7. Click "Bills" smart button                               │
│                                                             │
│ 8. Verify bill details:                                    │
│    • Quantities match receipt                               │
│    • Prices match PO                                        │
│    • Totals calculate correctly                             │
│                                                             │
│ 9. Click "Three-Way Match" report or view                   │
│                                                             │
│ 10. Review matching status:                                │
│     • PO Quantity: 1000                                     │
│     • Received Quantity: 950                                │
│     • Billed Quantity: 950                                  │
│     • Match Status: Matched (with variance note)            │
│                                                             │
│ 11. Verify discrepancy flagged if any:                     │
│     • Price variance                                        │
│     • Quantity variance                                     │
│                                                             │
│ 12. If variance exists, check approval required             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • All three documents linked                                │
│ • Quantities match across documents                         │
│ • Prices match between PO and Bill                          │
│ • Variances highlighted                                     │
│ • Match status visible                                      │
│ • Discrepancies require approval                            │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-PUR-008: Landing Cost Calculation

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-PUR-008                               │
│ Department      : Purchase/Import                           │
│ User Role       : Import Manager / Accountant               │
│ Business Process: Calculate Landed Cost for Import          │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Import PO exists                                          │
│ • Goods received                                            │
│ • Import costs documented (freight, insurance, duty)        │
│ • Landing cost module configured                            │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • PO Value: USD 12,500 (CIF)                                │
│ • Exchange Rate: BDT 110 per USD                            │
│ • CIF Value BDT: 1,375,000                                  │
│ • Customs Duty: 25% = BDT 343,750                           │
│ • Regulatory Duty: 3% = BDT 41,250                          │
│ • Supplementary Duty: 20% = BDT 275,000                     │
│ • VAT: 15% on (CIF + Duties)                                │
│ • AIT: 5% on CIF                                            │
│ • Port Charges: BDT 25,000                                  │
│ • Clearing Agent: BDT 15,000                                │
│ • Transport: BDT 30,000                                     │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Inventory → Operations → Landed Costs        │
│                                                             │
│ 2. Click "New" button                                       │
│                                                             │
│ 3. Enter [Date]: Today                                      │
│                                                             │
│ 4. In [Target Moves] tab, click "Add a line"                │
│                                                             │
│ 5. Select the receipt (GRN) for import shipment             │
│                                                             │
│ 6. In [Cost Lines] tab, add each cost component:           │
│                                                             │
│    Click "Add a line" for each:                            │
│                                                             │
│    a) [Product]: Customs Duty                               │
│       [Cost]: 343750                                        │
│       [Split Method]: By Quantity                           │
│                                                             │
│    b) [Product]: Regulatory Duty                            │
│       [Cost]: 41250                                         │
│       [Split Method]: By Quantity                           │
│                                                             │
│    c) [Product]: Supplementary Duty                         │
│       [Cost]: 275000                                        │
│       [Split Method]: By Quantity                           │
│                                                             │
│    d) [Product]: VAT on Import                              │
│       [Cost]: (Auto-calculate)                              │
│       [Split Method]: By Quantity                           │
│                                                             │
│    e) [Product]: AIT                                        │
│       [Cost]: 68750 (5% of CIF)                             │
│       [Split Method]: By Quantity                           │
│                                                             │
│    f) [Product]: Port Charges                               │
│       [Cost]: 25000                                         │
│       [Split Method]: Equal                                 │
│                                                             │
│    g) [Product]: Clearing Agent Fee                         │
│       [Cost]: 15000                                         │
│       [Split Method]: Equal                                 │
│                                                             │
│    h) [Product]: Transport                                  │
│       [Cost]: 30000                                         │
│       [Split Method]: By Weight                             │
│                                                             │
│ 7. Verify [Total] cost calculated                           │
│                                                             │
│ 8. Click "Compute" button                                   │
│                                                             │
│ 9. System calculates landed cost per unit                   │
│                                                             │
│ 10. In [Valuation Adjustments] tab, review:                │
│     • Original product cost                                 │
│     • Additional landed cost per unit                       │
│     • New total cost per unit                               │
│                                                             │
│ 11. Verify calculations:                                   │
│     • Total landed cost / quantity = per unit cost          │
│                                                             │
│ 12. Click "Validate" button                                 │
│                                                             │
│ 13. Verify journal entry created                            │
│                                                             │
│ 14. Verify stock valuation updated                          │
│                                                             │
│ 15. Generate landed cost report                             │
│                                                             │
│ 16. Review cost breakdown by product                        │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • All cost components entered                               │
│ • VAT calculated correctly on (CIF + Duties)                │
│ • Split methods applied correctly                           │
│ • Per-unit landed cost calculated                           │
│ • Stock valuation updated with landed cost                  │
│ • Journal entries created for each cost                     │
│ • Report shows cost breakdown                               │
│ • Total landed cost = Sum of all components                 │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```


### Script UAT-PUR-009 to UAT-PUR-040: Purchase Scripts Summary

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-PUR-009 | Vendor Master Creation | Create vendor, payment terms, bank details |
| UAT-PUR-010 | Vendor Evaluation | Rating, performance tracking |
| UAT-PUR-011 | Purchase Requisition | Internal request, approval flow |
| UAT-PUR-012 | Blanket PO Creation | Framework agreement, release orders |
| UAT-PUR-013 | PO Amendment | Change quantity, price, delivery date |
| UAT-PUR-014 | PO Cancellation | Cancel with reason, notification |
| UAT-PUR-015 | Vendor Price List | Maintain vendor-specific prices |
| UAT-PUR-016 | Reorder Point Setup | Automatic PO suggestions |
| UAT-PUR-017 | Multi-Warehouse PO | Deliver to different warehouses |
| UAT-PUR-018 | Consignment Purchase | Consignment stock handling |
| UAT-PUR-019 | Drop Shipment | Direct delivery to customer |
| UAT-PUR-020 | Vendor Advance Payment | Record advance, apply to bill |
| UAT-PUR-021 | Vendor Debit Note | Price discrepancy, quality issue |
| UAT-PUR-022 | Purchase Return | Return to vendor, credit note |
| UAT-PUR-023 | Import LC Opening Request | Initiate LC through bank |
| UAT-PUR-024 | Purchase Budget Check | Budget validation, warning |
| UAT-PUR-025 | Purchase Analytics | Spend analysis by vendor/product |
| UAT-PUR-026 | Vendor Statement | Open items, aging report |
| UAT-PUR-027 | Vendor Payment Scheduling | Payment due list, planning |
| UAT-PUR-028 | Purchase Order Report | Open POs, aging analysis |
| UAT-PUR-029 | Receipt Pending Report | GRN pending, follow-up list |
| UAT-PUR-030 | Vendor Performance Dashboard | Delivery performance, quality |
| UAT-PUR-031 | Purchase Approval Workflow | Multi-level approval |
| UAT-PUR-032 | Emergency Purchase | Expedited approval process |
| UAT-PUR-033 | Framework Agreement | Long-term contract, call-offs |
| UAT-PUR-034 | Purchase Negotiation Log | Quote history, negotiation |
| UAT-PUR-035 | Vendor Portal Access | Self-service for vendors |
| UAT-PUR-036 | Purchase Contract Management | Contract terms, renewals |
| UAT-PUR-037 | Procurement Planning | MRP, requirement planning |
| UAT-PUR-038 | Vendor Classification | Strategic, tactical, operational |
| UAT-PUR-039 | Purchase KPI Dashboard | Metrics, trends |
| UAT-PUR-040 | Year-End Purchase Closing | Accruals, reconciliation |

---

## IMPORT TEAM - LC MANAGEMENT TEST SCRIPTS (60 Scripts)

### Script UAT-LC-001: LC Application Creation

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-LC-001                               │
│ Department      : Import                                     │
│ User Role       : LC Officer                                 │
│ Business Process: Create Letter of Credit Application       │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Import PO exists and confirmed                            │
│ • Vendor bank details available                             │
│ • LC terms agreed with vendor                               │
│ • User has LC module access                                 │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • PO: Import PO with USD 12,500 value                       │
│ • LC Type: Irrevocable at Sight                             │
│ • LC Currency: USD                                          │
│ • LC Amount: USD 12,500                                     │
│ • Tolerance: +/- 10%                                        │
│ • Beneficiary: Overseas Vendor                              │
│ • Advising Bank: Vendor's bank                              │
│ • Issuing Bank: Local bank (UCB/BRAC/etc)                   │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Import → LC Management → LC Applications     │
│                                                             │
│ 2. Click "New" button                                       │
│                                                             │
│ 3. System auto-generates LC Application number              │
│    Format: LC-APP/2026/XXXX                                 │
│                                                             │
│ 4. Select [Import PO] from dropdown                         │
│                                                             │
│ 5. System auto-populates:                                  │
│    • Vendor name                                            │
│    • Product details                                        │
│    • Amount (USD 12,500)                                    │
│    • Currency (USD)                                         │
│                                                             │
│ 6. Select [LC Type]: Irrevocable at Sight                   │
│                                                             │
│ 7. Select [Issuing Bank]: Choose local bank                 │
│                                                             │
│ 8. Enter [Advising Bank] details:                          │
│    • Bank Name                                              │
│    • Swift Code                                             │
│    • Address                                                │
│                                                             │
│ 9. Enter [Beneficiary] details (auto from vendor):         │
│    • Name                                                   │
│    • Address                                                │
│    • Account Number                                         │
│                                                             │
│ 10. Set [LC Validity Date]:                                 │
│     • Issue Date: Today                                     │
│     • Expiry Date: 90 days from issue                       │
│     • Last Shipment Date: 75 days from issue                │
│                                                             │
│ 11. Enter [Amount Tolerance]: +/- 10%                       │
│                                                             │
│ 12. In [Documents Required] section, select:               │
│     • Commercial Invoice                                    │
│     • Packing List                                          │
│     • Bill of Lading (Full Set)                             │
│     • Certificate of Origin                                 │
│     • Insurance Certificate                                 │
│     • Inspection Certificate                                │
│                                                             │
│ 13. In [Shipment Terms] section:                           │
│     • [Partial Shipment]: Allowed/Not Allowed               │
│     • [Transhipment]: Allowed/Not Allowed                   │
│     • [Port of Loading]: [e.g., Istanbul]                   │
│     • [Port of Discharge]: Chittagong/Mongla                │
│                                                             │
│ 14. Add [Special Instructions] if any                       │
│                                                             │
│ 15. Upload supporting documents (scanned PO, etc.)          │
│                                                             │
│ 16. Click "Save"                                            │
│                                                             │
│ 17. Verify all data saved correctly                         │
│                                                             │
│ 18. Click "Submit for Approval"                             │
│                                                             │
│ 19. Verify status changes to "Pending Approval"             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • LC Application created with unique number                 │
│ • PO details auto-populated                                 │
│ • All LC terms captured                                     │
│ • Document requirements listed                              │
│ • Shipment terms recorded                                   │
│ • Status tracks application progress                        │
│ • Approval workflow initiated                               │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-LC-002: LC Amendment

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-LC-002                               │
│ Department      : Import                                     │
│ User Role       : LC Officer / Import Manager               │
│ Business Process: Amend Letter of Credit                    │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • LC exists in "Opened" or "Amended" status                 │
│ • Amendment reason documented                               │
│ • Vendor agrees to amendment                                │
│ • Bank charges acceptable                                   │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • LC Number: LC/2026/XXXX                                   │
│ • Amendment Type: Extend expiry date                        │
│ • Current Expiry: 30/04/2026                                │
│ • New Expiry: 30/06/2026                                    │
│ • Reason: Shipment delay from vendor                        │
│ • Amendment Fee: USD 150                                    │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Import → LC Management → LC Records          │
│                                                             │
│ 2. Find and open the LC to amend                            │
│                                                             │
│ 3. Verify current LC status is "Opened"                     │
│                                                             │
│ 4. Click "Amend LC" button                                  │
│                                                             │
│ 5. LC Amendment form opens                                  │
│                                                             │
│ 6. System shows current LC details                         │
│                                                             │
│ 7. In [Amendment Details] section:                         │
│    • [Amendment Number]: Auto (Amendment-1)                 │
│    • [Amendment Date]: Today                                │
│    • [Reason]: Shipment delay - vendor request              │
│                                                             │
│ 8. Select fields to amend:                                 │
│    • Check [Expiry Date] checkbox                           │
│    • Enter [New Expiry Date]: 30/06/2026                    │
│                                                             │
│ 9. If amending amount:                                     │
│    • Check [LC Amount]                                      │
│    • Enter new amount                                       │
│                                                             │
│ 10. If amending other terms:                               │
│     • Check relevant fields                                 │
│     • Enter new values                                      │
│                                                             │
│ 11. Enter [Bank Charges]: USD 150                           │
│                                                             │
│ 12. Upload vendor amendment request letter                  │
│                                                             │
│ 13. Click "Save"                                            │
│                                                             │
│ 14. Click "Submit for Approval"                             │
│                                                             │
│ 15. Login as Import Manager                                 │
│                                                             │
│ 16. Review amendment request                                │
│                                                             │
│ 17. Approve amendment                                       │
│                                                             │
│ 18. Login back as LC Officer                                │
│                                                             │
│ 19. Click "Send to Bank"                                    │
│                                                             │
│ 20. Generate amendment letter to bank                       │
│                                                             │
│ 21. Print and sign amendment application                    │
│                                                             │
│ 22. Submit to bank physically or electronically             │
│                                                             │
│ 23. Update status to "Amendment Sent to Bank"               │
│                                                             │
│ 24. When bank confirms, update to "Amended"                 │
│                                                             │
│ 25. Record amendment charges paid                           │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Amendment record created                                  │
│ • Original LC terms preserved                               │
│ • Amendment history maintained                              │
│ • Approval workflow completed                               │
│ • Bank letter generated                                     │
│ • Charges recorded                                          │
│ • LC updated with new terms                                 │
│ • Amendment count tracked                                   │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-LC-003: LC Document Upload and Tracking

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-LC-003                               │
│ Department      : Import                                     │
│ User Role       : LC Officer                                 │
│ Business Process: Track LC Documents                        │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • LC opened with bank                                       │
│ • Vendor shipped goods                                      │
│ • Documents received from vendor/bank                       │
│ • User has document upload permission                       │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • LC Number: LC/2026/XXXX                                   │
│ • Documents: Invoice, Packing List, B/L, CO, Insurance      │
│ • Document Date: Shipment date                              │
│ • Shipment Date: 15/03/2026                                 │
│ • Expected Arrival: 30/03/2026                              │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Import → LC Management → LC Records          │
│                                                             │
│ 2. Open the active LC                                       │
│                                                             │
│ 3. Go to [Documents] tab                                    │
│                                                             │
│ 4. Click "Add Document"                                     │
│                                                             │
│ 5. For each document, upload:                              │
│                                                             │
│    a) Commercial Invoice:                                  │
│       • [Document Type]: Commercial Invoice                 │
│       • [Document Number]: INV-VEND-001                     │
│       • [Date]: 15/03/2026                                  │
│       • [Amount]: USD 12,500                                │
│       • [Upload]: Select PDF file                           │
│       • Click "Save"                                        │
│                                                             │
│    b) Packing List:                                        │
│       • [Document Type]: Packing List                       │
│       • [Details]: 100 cartons                              │
│       • [Upload]: Select file                               │
│                                                             │
│    c) Bill of Lading:                                      │
│       • [Document Type]: Bill of Lading                     │
│       • [B/L Number]: MAEU1234567                           │
│       • [Vessel Name]: MSC Dubai                            │
│       • [Port of Loading]: Istanbul                         │
│       • [Port of Discharge]: Chittagong                     │
│       • [ETD]: 15/03/2026                                   │
│       • [ETA]: 30/03/2026                                   │
│       • [Upload]: Select B/L PDF                            │
│                                                             │
│    d) Certificate of Origin:                               │
│       • [Document Type]: Certificate of Origin              │
│       • [Origin Country]: Turkey                            │
│       • [Upload]: Select file                               │
│                                                             │
│    e) Insurance Certificate:                               │
│       • [Document Type]: Insurance Certificate              │
│       • [Insurance Amount]: USD 13,750 (110%)               │
│       • [Upload]: Select file                               │
│                                                             │
│ 6. Verify all documents uploaded                            │
│                                                             │
│ 7. Check document checklist:                               │
│    • Shows green check for uploaded documents               │
│    • Shows red cross for pending documents                  │
│                                                             │
│ 8. Update [Shipment Status]: "Shipped"                      │
│                                                             │
│ 9. Update LC status to "Documents Received"                 │
│                                                             │
│ 10. Set reminder for ETA date                               │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • All documents uploaded and linked to LC                   │
│ • Document checklist shows completion status                │
│ • Files stored securely with access control                 │
│ • Shipment tracking updated                                 │
│ • ETA reminder set                                          │
│ • Documents viewable/printable                              │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-LC-004: Bank Charge Calculation

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-LC-004                               │
│ Department      : Import/Accounts                            │
│ User Role       : LC Officer / Accountant                   │
│ Business Process: Calculate and Record Bank Charges         │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • LC opened with bank                                       │
│ • Bank charge structure defined                             │
│ • User has accounting access                                │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • LC Amount: USD 12,500                                     │
│ • Exchange Rate: BDT 110/USD                                │
│ • LC Value BDT: 1,375,000                                   │
│ • Commission: 0.125% per quarter (min BDT 500)              │
│ • Swift Charges: BDT 3,000                                  │
│ • Stamp Duty: BDT 1,500                                     │
│ • VAT on Charges: 15%                                       │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Import → LC Management → LC Records          │
│                                                             │
│ 2. Open the LC                                              │
│                                                             │
│ 3. Go to [Bank Charges] tab                                 │
│                                                             │
│ 4. Click "Calculate Charges"                                │
│                                                             │
│ 5. System shows charge breakdown:                          │
│                                                             │
│    [LC Commission]                                         │
│    • Rate: 0.125% per quarter                               │
│    • LC Value: BDT 1,375,000                                │
│    • Commission: BDT 1,718.75                               │
│    • Minimum: BDT 500                                       │
│    • Calculated: BDT 1,719                                  │
│                                                             │
│    [Swift/Message Charges]                                 │
│    • Opening: BDT 3,000                                     │
│    • Amendment (if any): BDT 1,500                          │
│                                                             │
│    [Stamp Duty]                                            │
│    • LC Opening: BDT 1,500                                  │
│                                                             │
│    [Acceptance/Negotiation]                                │
│    • 0.10% of bill amount                                   │
│                                                             │
│    [Courier/Postage]                                       │
│    • As actual                                              │
│                                                             │
│ 6. Verify VAT calculated at 15% on charges                  │
│                                                             │
│ 7. Review total charges                                     │
│                                                             │
│ 8. Click "Record Payment" for each charge                  │
│                                                             │
│ 9. Enter [Payment Date]                                     │
│                                                             │
│ 10. Select [Bank Account]                                   │
│                                                             │
│ 11. Enter [Voucher/Reference] number                        │
│                                                             │
│ 12. Upload bank debit advice                                │
│                                                             │
│ 13. Click "Post to Accounting"                              │
│                                                             │
│ 14. Verify journal entry created:                          │
│     • Debit: LC Commission Expense                          │
│     • Debit: VAT Input                                      │
│     • Credit: Bank                                          │
│                                                             │
│ 15. Review charge history                                   │
│                                                             │
│ 16. Generate bank charge report                             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Charges calculated correctly per tariff                   │
│ • Minimum charges applied where applicable                  │
│ • VAT calculated on charge amount                           │
│ • Journal entries created automatically                     │
│ • Payment recorded with reference                           │
│ • Charge history maintained                                 │
│ • Report shows cost breakdown                               │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-LC-005: LC Settlement/Payment

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-LC-005                               │
│ Department      : Import/Accounts                            │
│ User Role       : LC Officer / Accountant                   │
│ Business Process: Settle LC Payment upon Maturity           │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Documents presented by vendor                             │
│ • Bank has advised documents received                       │
│ • Documents verified and accepted                           │
│ • Funds available for payment                               │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • LC Number: LC/2026/XXXX                                   │
│ • Bill Amount: USD 12,500                                   │
│ • Exchange Rate: BDT 110.50 (spot rate)                     │
│ • BDT Equivalent: BDT 1,381,250                             │
│ • Acceptance Commission: BDT 1,381                          │
│ • VAT: BDT 207                                              │
│ • Total Payment: BDT 1,382,838                              │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Import → LC Management → LC Records          │
│                                                             │
│ 2. Open LC with documents accepted                          │
│                                                             │
│ 3. Status should be "Documents Accepted"                    │
│                                                             │
│ 4. Click "Process Settlement"                               │
│                                                             │
│ 5. Settlement form opens with details:                     │
│    • LC Number                                              │
│    • Beneficiary                                            │
│    • Bill Amount (USD)                                      │
│    • Exchange Rate (spot)                                   │
│    • BDT Equivalent                                         │
│                                                             │
│ 6. Verify exchange rate with current market rate            │
│                                                             │
│ 7. Review acceptance charges:                              │
│    • Commission                                             │
│    • SWIFT charges                                          │
│    • Postage                                                │
│    • VAT                                                    │
│                                                             │
│ 8. Enter [Settlement Date]                                  │
│                                                             │
│ 9. Select [Bank Account] for debit                          │
│                                                             │
│ 10. Enter [Bank Reference]: Debit advice number             │
│                                                             │
│ 11. Upload bank debit advice copy                           │
│                                                             │
│ 12. Verify [Total Settlement Amount]                        │
│                                                             │
│ 13. Click "Confirm Settlement"                              │
│                                                             │
│ 14. System creates accounting entries:                     │
│     • Debit: Vendor/Creditor Control                        │
│     • Debit: Bank Charges                                   │
│     • Credit: Bank                                          │
│                                                             │
│ 15. Verify LC status changes to "Settled"                   │
│                                                             │
│ 16. Verify PO status updated                                │
│                                                             │
│ 17. Record settlement in LC history                         │
│                                                             │
│ 18. Generate settlement certificate                         │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Settlement processed successfully                         │
│ • Exchange rate recorded                                    │
│ • Bank charges calculated and posted                        │
│ • Accounting entries created                                │
│ • Bank account debited                                      │
│ • LC liability cleared                                      │
│ • Status updated to "Settled"                               │
│ • Settlement document generated                             │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-LC-006 to UAT-LC-060: LC Management Scripts Summary

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-LC-006 | LC Closure | Final settlement, document archive |
| UAT-LC-007 | LC Cancellation | Cancel with bank, charges, reason |
| UAT-LC-008 | Shipment Tracking | Vessel tracking, ETA updates |
| UAT-LC-009 | Discrepancy Handling | Document discrepancies, waiver |
| UAT-LC-010 | LC Liability Report | Outstanding LC, exposure |
| UAT-LC-011 | LC Aging Report | Days since opened, expiry tracking |
| UAT-LC-012 | Bank-wise LC Summary | By issuing bank, outstanding |
| UAT-LC-013 | Vendor-wise LC History | All LCs by vendor, performance |
| UAT-LC-014 | LC Cost Analysis | Total cost per LC, benchmarking |
| UAT-LC-015 | Usance LC Processing | Deferred payment LC, acceptance |
| UAT-LC-016 | Back-to-Back LC | Local LC against export LC |
| UAT-LC-017 | Transferable LC | Transfer to second beneficiary |
| UAT-LC-018 | LC Reimbursement | Claim from reimbursing bank |
| UAT-LC-019 | Import License Tracking | Bangladesh import license |
| UAT-LC-020 | PSI Certificate Upload | Pre-shipment inspection |
| UAT-LC-021 | Certificate of Analysis | Quality certificate tracking |
| UAT-LC-022 | Fumigation Certificate | Pest control certificate |
| UAT-LC-023 | Weight Certificate | Weighbridge certificate |
| UAT-LC-024 | Quality Inspection | QC check, acceptance/rejection |
| UAT-LC-025 | Document Checklist Management | Required docs per LC type |
| UAT-LC-026 | LC Renewal/Extension | Time extension processing |
| UAT-LC-027 | Increase LC Amount | Value amendment upward |
| UAT-LC-028 | Decrease LC Amount | Value amendment downward |
| UAT-LC-029 | Change Beneficiary | Vendor change, assignment |
| UAT-LC-030 | Port/Destination Change | Shipping route amendment |
| UAT-LC-031 | Partial Shipment Management | Track multiple shipments |
| UAT-LC-032 | Transshipment Handling | Port change mid-voyage |
| UAT-LC-033 | Insurance Claim | Claim for damaged goods |
| UAT-LC-034 | Short Shipment Claim | Claim for quantity shortage |
| UAT-LC-035 | Demurrage Calculation | Port storage charges |
| UAT-LC-036 | Container Tracking | Container number tracking |
| UAT-LC-037 | Customs Bill of Entry | Bangladesh customs entry |
| UAT-LC-038 | Import Duty Payment | Customs duty challan |
| UAT-LC-039 | Port Release Order | Delivery from port |
| UAT-LC-040 | Forwarder Management | Clearing agent tracking |
| UAT-LC-041 | Shipping Line Selection | Carrier comparison |
| UAT-LC-042 | Freight Negotiation | Freight rate management |
| UAT-LC-043 | Shipping Schedule | Vessel schedule tracking |
| UAT-LC-044 | Container Loading Supervision | Load check, photos |
| UAT-LC-045 | Pre-shipment Inspection | Quality check at origin |
| UAT-LC-046 | Origin Document Verification | Authenticity check |
| UAT-LC-047 | LC Margin Money | Margin deposit tracking |
| UAT-LC-048 | Foreign Currency Booking | Forward contract, hedging |
| UAT-LC-049 | Exchange Rate Gain/Loss | Forex impact calculation |
| UAT-LC-050 | LC Interest Calculation | Interest on usance bills |
| UAT-LC-051 | Acceptance Commission Calc | Bank charges on acceptance |
| UAT-LC-052 | Deferred Payment Scheduling | Payment installment plan |
| UAT-LC-053 | Trust Receipt Processing | Release goods before payment |
| UAT-LC-054 | LC Status Dashboard | Visual status tracker |
| UAT-LC-055 | Import Cost Sheet | Total landed cost worksheet |
| UAT-LC-056 | LC Calendar View | Timeline visualization |
| UAT-LC-057 | Automated LC Alerts | Expiry, shipment reminders |
| UAT-LC-058 | LC Document Templates | Standard letter templates |
| UAT-LC-059 | LC Audit Trail | Complete history log |
| UAT-LC-060 | LC Performance Metrics | Processing time, cost/kpi |

---

## WAREHOUSE TEAM TEST SCRIPTS (50 Scripts)

### Script UAT-WH-001: Goods Receipt with Batch/Expiry

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-WH-001                               │
│ Department      : Warehouse                                  │
│ User Role       : Storekeeper                                │
│ Business Process: Receive Goods with Batch Tracking         │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Purchase Order confirmed                                  │
│ • Physical goods arrived at warehouse                       │
│ • GRN document from vendor available                        │
│ • User has receipt permission                               │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • PO: P00001                                                │
│ • Product: SmartCare Wet Wipes 80s                          │
│ • Ordered Qty: 1000                                         │
│ • Received Qty: 1000                                        │
│ • Batch 1: 600 units, Exp: 31/12/2026                       │
│ • Batch 2: 400 units, Exp: 30/06/2027                       │
│ • Mfg Date: 01/01/2026                                      │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Login to system                                          │
│                                                             │
│ 2. Navigate to Inventory → Operations → Receipts            │
│                                                             │
│ 3. Find receipt created from PO                             │
│    (Can search by PO number or vendor)                      │
│                                                             │
│ 4. Open the receipt                                         │
│                                                             │
│ 5. Verify receipt details:                                 │
│    • Source Document (PO number)                            │
│    • Vendor name                                            │
│    • Scheduled Date                                         │
│                                                             │
│ 6. Click "Edit" if needed to update quantities              │
│                                                             │
│ 7. In [Operations] tab, verify product lines                │
│                                                             │
│ 8. For each product with batch tracking:                   │
│                                                             │
│    a) Click on the product line                             │
│                                                             │
│    b) Click lot icon or "Manage Lots"                       │
│                                                             │
│    c) Click "Add a line" for first batch                   │
│                                                             │
│    d) Enter [Lot/Serial Number]:                           │
│       SWW80S-202601-001 (use format: Product-MfgDate-Seq)   │
│                                                             │
│    e) Enter [Quantity]: 600                                 │
│                                                             │
│    f) Enter [Manufacturing Date]: 01/01/2026                │
│                                                             │
│    g) Enter [Expiration Date]: 31/12/2026                   │
│                                                             │
│    h) Add internal notes if needed                          │
│                                                             │
│    i) Click "Add a line" for second batch                  │
│                                                             │
│    j) Enter [Lot/Serial Number]: SWW80S-202601-002         │
│                                                             │
│    k) Enter [Quantity]: 400                                 │
│                                                             │
│    l) Enter [Expiration Date]: 30/06/2027                   │
│                                                             │
│    m) Save lot details                                      │
│                                                             │
│ 9. Verify total quantity = received quantity (1000)         │
│                                                             │
│ 10. Click "Validate" to complete receipt                    │
│                                                             │
│ 11. If prompted for quality check, confirm                  │
│                                                             │
│ 12. Verify status changes to "Done"                         │
│                                                             │
│ 13. Note the Receipt Number: WH/IN/XXXXX                    │
│                                                             │
│ 14. Print receipt document for physical records             │
│                                                             │
│ 15. Verify stock updated in real-time                       │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Receipt completed with status "Done"                      │
│ • Batch numbers assigned correctly                          │
│ • Expiry dates recorded for each batch                      │
│ • Stock updated by batch in correct location                │
│ • Receipt number generated                                  │
│ • PO shows receipt completion                               │
│ • Accounting entry created (Dr Inventory, Cr GRNI)          │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-WH-002: Quality Inspection

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-WH-002                               │
│ Department      : Warehouse/QC                               │
│ User Role       : QC Inspector / Storekeeper                │
│ Business Process: Quality Check on Receipt                  │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Goods received in system                                  │
│ • Physical inspection completed                             │
│ • QC parameters defined for product                         │
│ • User has QC permission                                    │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Receipt: WH/IN/XXXXX                                      │
│ • Product: SmartCare Wet Wipes 80s                          │
│ • Batch: SWW80S-202601-001                                  │
│ • Inspection Type: Receiving Inspection                     │
│ • Sample Size: 5% (50 units from 1000)                      │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Inventory → Quality → Quality Checks         │
│                                                             │
│ 2. Find quality check created automatically                 │
│    (Linked to receipt)                                      │
│                                                             │
│ 3. Open the quality check                                   │
│                                                             │
│ 4. Review quality check details:                           │
│    • Product                                                │
│    • Lot/Serial Number                                      │
│    • Inspection Type                                        │
│    • Control Points                                         │
│                                                             │
│ 5. Click "Start Inspection"                                 │
│                                                             │
│ 6. For each control point, record result:                  │
│                                                             │
│    a) Packaging Condition:                                 │
│       • [Check]: Pass/Fail                                  │
│       • [Notes]: Cartons intact, no damage                  │
│                                                             │
│    b) Label Verification:                                  │
│       • [Check]: Pass/Fail                                  │
│       • [Notes]: Labels as per spec, expiry clear           │
│                                                             │
│    c) Quantity Check:                                      │
│       • [Check]: Pass/Fail                                  │
│       • [Notes]: 1000 units counted, correct                │
│                                                             │
│    d) Visual Inspection:                                   │
│       • [Check]: Pass/Fail                                  │
│       • [Notes]: No visible defects                         │
│                                                             │
│    e) Expiry Date Check:                                   │
│       • [Check]: Pass/Fail                                  │
│       • [Notes]: Expiry 31/12/2026, acceptable              │
│                                                             │
│ 7. Upload inspection photos if required                     │
│                                                             │
│ 8. Enter overall inspection notes                           │
│                                                             │
│ 9. Select final quality result:                            │
│    • [Quality Result]: Pass / Fail / Partial               │
│                                                             │
│ 10. If Fail:                                               │
│     • Enter rejection reason                                │
│     • Specify action: Return / Scrap / Rework               │
│     • Enter rejected quantity                               │
│                                                             │
│ 11. Click "Validate"                                        │
│                                                             │
│ 12. Quality check status changes to "Done"                  │
│                                                             │
│ 13. If passed: Stock becomes available                      │
│                                                             │
│ 14. If failed: Stock moved to quarantine/scrap              │
│                                                             │
│ 15. Print QC report for records                             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Quality check recorded for all control points             │
│ • Pass/Fail status determined                               │
│ • Rejected quantity tracked separately                      │
│ • Stock released only after QC pass                         │
│ • QC certificate generated                                  │
│ • Failed stock segregated                                   │
│ • Alert sent if quality issues detected                     │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-WH-003: Put-Away Process

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-WH-003                               │
│ Department      : Warehouse                                  │
│ User Role       : Storekeeper                                │
│ Business Process: Put Away Received Goods                   │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • Goods received and quality approved                       │
│ • Put-away rules configured                                 │
│ • Storage locations defined                                 │
│ • User has put-away permission                              │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • Product: SmartCare Wet Wipes 80s                          │
│ • Batch: SWW80S-202601-001                                  │
│ • Quantity: 600                                             │
│ • Suggested Location: WH01/A-01-05 (Aisle-Rack-Bin)         │
│ • FEFO Strategy (First Expiry First Out)                    │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Navigate to Inventory → Operations → Internal Transfers  │
│                                                             │
│ 2. Find put-away transfer created automatically             │
│                                                             │
│ 3. Open the put-away transfer                               │
│                                                             │
│ 4. Review source location:                                 │
│    • [Source Location]: Input/Receipt Zone                  │
│                                                             │
│ 5. Review destination location suggestions:                │
│    • System suggests based on put-away rules               │
│    • [Suggested Location]: WH01/A-01-05                     │
│                                                             │
│ 6. Review product details:                                 │
│    • Product name                                           │
│    • Lot/Serial number                                      │
│    • Quantity to move                                       │
│                                                             │
│ 7. If suggested location acceptable:                       │
│    • Keep as is                                             │
│                                                             │
│ 8. If different location needed:                           │
│    • Click on line                                          │
│    • Change [Destination Location]                          │
│    • Add reason for change                                  │
│                                                             │
│ 9. Print put-away list for physical movement                │
│                                                             │
│ 10. Physically move goods to storage location               │
│                                                             │
│ 11. Click "Validate" to confirm put-away                    │
│                                                             │
│ 12. Verify status changes to "Done"                         │
│                                                             │
│ 13. Check stock location updated:                          │
│    • Go to Inventory → Products                             │
│    • Find product                                           │
│    • Verify stock shown in correct location                 │
│                                                             │
│ 14. Verify batch tracked to specific location               │
│                                                             │
│ 15. Print put-away confirmation                             │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • Put-away transfer created automatically                   │
│ • Location suggested based on rules                         │
│ • Stock moved from receipt zone to storage                  │
│ • Batch tracked to final location                           │
│ • Inventory records updated                                 │
│ • Warehouse layout optimized                                │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ USER FEEDBACK                                               │
│ Ease of Use (1-5): _____                                    │
│                                                             │
│ Comments:                                                   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ ISSUES/COMMENTS                                             │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```


### Script UAT-MGT-002: KPI Monitoring

```
┌─────────────────────────────────────────────────────────────┐
│ UAT SCRIPT HEADER                                           │
├─────────────────────────────────────────────────────────────┤
│ Script ID       : UAT-MGT-002                               │
│ Department      : Management                                 │
│ User Role       : Director                                   │
│ Business Process: Monitor Key Performance Indicators        │
│ Test Date       : ___/___/______                           │
│ Tester Name     : _________________________                 │
├─────────────────────────────────────────────────────────────┤
│ PRE-CONDITIONS                                              │
│ • KPIs configured in system                                 │
│ • Baseline data available                                   │
│ • User has dashboard access                                 │
├─────────────────────────────────────────────────────────────┤
│ TEST DATA                                                   │
│ • KPI Period: Current month                                 │
│ • Comparison: Previous month, Budget                        │
├─────────────────────────────────────────────────────────────┤
│ TEST STEPS                                                  │
│                                                             │
│ 1. Login to Executive Dashboard                             │
│                                                             │
│ 2. Review KPI widgets:                                     │
│    • Revenue Growth                                         │
│    • Gross Margin %                                         │
│    • Net Margin %                                           │
│    • Inventory Turnover                                     │
│    • Days Sales Outstanding                                 │
│    • Employee Productivity                                  │
│                                                             │
│ 3. Click each KPI for trend view                           │
│                                                             │
│ 4. Verify trend charts display                             │
│                                                             │
│ 5. Export KPI report to PDF                                 │
│                                                             │
│ 6. Set alert thresholds for critical KPIs                  │
│                                                             │
│ 7. Verify alerts trigger when thresholds crossed           │
├─────────────────────────────────────────────────────────────┤
│ EXPECTED RESULT                                             │
│ • All KPIs displayed with current values                    │
│ • Trends visible over time                                  │
│ • Comparisons shown                                         │
│ • Exportable reports                                        │
│ • Alerts configured and working                             │
├─────────────────────────────────────────────────────────────┤
│ ACTUAL RESULT                                               │
│                                                             │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│ STATUS: [ ] Pass  [ ] Fail  [ ] Partial                     │
├─────────────────────────────────────────────────────────────┤
│ SIGN-OFF                                                    │
│ Tester Signature: _________________ Date: _________         │
│ Reviewer Signature: _______________ Date: _________         │
└─────────────────────────────────────────────────────────────┘
```

### Script UAT-MGT-003 to UAT-MGT-020: Management Scripts Summary

| Script ID | Script Name | Key Test Points |
|-----------|-------------|-----------------|
| UAT-MGT-003 | Sales Performance Analysis | Region, product trends |
| UAT-MGT-004 | Financial Performance Review | P&L, BS, cash flow analysis |
| UAT-MGT-005 | Budget Variance Analysis | Dept-wise budget comparison |
| UAT-MGT-006 | Credit Limit Approval | Override workflow testing |
| UAT-MGT-007 | PO Approval | High value approval flow |
| UAT-MGT-008 | LC Approval | LC application approval |
| UAT-MGT-009 | Discount Approval | Special discount auth |
| UAT-MGT-010 | Payment Approval | Large payment approval |
| UAT-MGT-011 | Journal Voucher Approval | JV approval workflow |
| UAT-MGT-012 | Employee Final Settlement | Exit approval process |
| UAT-MGT-013 | Audit Trail Review | User activity monitoring |
| UAT-MGT-014 | Document Verification | Attachment verification |
| UAT-MGT-015 | Exception Report Review | Anomaly detection |
| UAT-MGT-016 | Comparative Analysis | Period comparison reports |
| UAT-MGT-017 | Trend Analysis | Historical data trends |
| UAT-MGT-018 | Forecast Review | Sales and financial forecast |
| UAT-MGT-019 | Management Reports | Board presentation reports |
| UAT-MGT-020 | System Configuration Review | Settings and master data |

---

## 8. UAT Acceptance Criteria

### 8.1 Formal Acceptance Criteria

The UAT will be considered successful when ALL of the following criteria are met:

| Criterion | Target | Measurement Method | Owner |
|-----------|--------|-------------------|-------|
| **User Satisfaction Rating** | >=95% | Post-UAT survey (1-5 scale) | Project Manager |
| **Critical Issues** | <5 | Issue tracking system | QA Lead |
| **Major Issues** | <10 | Issue tracking system | QA Lead |
| **Test Script Pass Rate** | >=90% | Test execution tracking | QA Lead |
| **Core Workflow Functionality** | 100% | Workflow validation checklist | Business Analyst |
| **Management Approval** | Signed | UAT Sign-off document | Managing Director |
| **Training Effectiveness** | >=85% | Pre/post training assessment | Training Lead |
| **User Participation** | 100% | Attendance register | UAT Coordinator |

### 8.2 Go/No-Go Decision Matrix

| Scenario | Critical Issues | Major Issues | User Satisfaction | Decision |
|----------|----------------|--------------|-------------------|----------|
| Ideal | 0 | 0-2 | >=95% | GO |
| Acceptable | 1-2 | 3-5 | 90-94% | GO with conditions |
| Conditional | 3-4 | 6-8 | 85-89% | GO with mandatory fixes |
| Not Ready | >=5 | >=9 | <85% | NO-GO |

### 8.3 Conditional Go Requirements

If UAT results in "Go with conditions" or "Go with mandatory fixes":

1. **Issue Resolution Timeline:**
   - Critical issues: 24-48 hours
   - Major issues: 3-5 days
   - Minor issues: Post go-live

2. **Re-Testing Requirements:**
   - All critical issues must be re-tested
   - Affected workflows must be re-validated
   - Sign-off required after fixes

3. **Risk Acceptance:**
   - Remaining issues must have documented workarounds
   - Business must accept residual risks
   - Contingency plans defined

---

## 9. UAT Deliverables

### 9.1 Required UAT Deliverables

| Deliverable | Description | Owner | Due Date |
|-------------|-------------|-------|----------|
| **UAT Execution Report** | Summary of all test executions, pass/fail rates | QA Lead | Day 15 |
| **User Feedback Summary** | Aggregated feedback from all participants | UAT Coordinator | Day 15 |
| **Issue Log with Resolutions** | Complete list of issues and their status | QA Lead | Day 15 |
| **UAT Sign-off Document** | Formal acceptance signed by stakeholders | Project Manager | Day 15 |
| **Training Effectiveness Report** | Assessment results and recommendations | Training Lead | Day 14 |
| **Process Validation Report** | Workflow validation results | Business Analyst | Day 14 |
| **Data Quality Report** | Migration data accuracy assessment | Data Migration Lead | Day 12 |
| **Performance Benchmark Report** | System performance during UAT | Technical Lead | Day 14 |

---

## 10. Issue Severity Classification

### 10.1 Severity Definitions

| Severity | Definition | Examples | Resolution Target |
|----------|------------|----------|-------------------|
| **Showstopper** | Issue prevents go-live. No workaround exists. Business cannot operate. | Data corruption, module failure, security breach, calculation error | 24 hours |
| **Major** | Significant impact on business. Workaround exists but is difficult. | Critical report not working, approval workflow broken, performance issues | 3-5 days |
| **Minor** | Low impact. Workaround exists and is easy. Cosmetic issues. | UI alignment, label errors, report formatting, tooltips | Post go-live |

### 10.2 Issue Logging Template

Each issue must be logged with:
- Issue ID
- Date/Time
- Reported By
- Department
- Test Script Reference
- Severity Level
- Description
- Steps to Reproduce
- Expected Result
- Actual Result
- Screenshots
- Assigned To
- Status
- Resolution

---

## 11. UAT Support Structure

### 11.1 UAT Support Team

| Role | Name | Contact | Responsibilities |
|------|------|---------|------------------|
| **UAT Coordinator** | TBD | TBD | Overall coordination, scheduling, issue tracking |
| **Technical Lead** | TBD | TBD | Technical issues, environment support |
| **Functional Lead** | TBD | TBD | Business process questions, functional clarifications |
| **QA Lead** | TBD | TBD | Test script support, defect management |
| **Training Lead** | TBD | TBD | Training refreshers, user guidance |
| **Data Lead** | TBD | TBD | Data issues, reset requests |

### 11.2 Help Desk During UAT

**Location:** Conference Room / UAT Support Desk
**Hours:** 8:30 AM - 6:30 PM (UAT Days)
**Contact:** TBD

**Services:**
- Password reset
- Login issues
- Navigation guidance
- Process clarification
- Issue logging
- Escalation handling

### 11.3 Issue Escalation Process

Level 1: UAT Support Desk (Immediate)
   -> Level 2: Functional/Technical Lead (Same Day, if not resolved in 30 min)
   -> Level 3: Project Manager (Within 24 hours, if not resolved in 4 hours)
   -> Level 4: Steering Committee (Immediate, if business impact critical)

### 11.4 Daily Standup Meetings

**Time:** 9:00 AM - 9:30 AM
**Duration:** 30 minutes
**Attendees:** UAT Coordinator, Department Test Leads, Technical Lead, Functional Lead, Project Manager

**Agenda:**
1. Previous day accomplishments (5 min)
2. Issues encountered (10 min)
3. Support needs (5 min)
4. Day's plan (5 min)
5. Risks and blockers (5 min)

---

## 12. Appendices

### Appendix A: UAT Sign-off Form

```
UAT SIGN-OFF CERTIFICATE
Smart Distribution ERP Implementation

This certifies that the User Acceptance Testing (UAT) for
Smart Distribution UniERP Ver 19.00 has been completed.

UAT PERIOD: [Start Date] to [End Date]

TEST RESULTS SUMMARY:
- Total Test Scripts Executed: 350
- Pass Rate: XX%
- Critical Issues Open: X
- Major Issues Open: X
- User Satisfaction Rating: X.X/5

RECOMMENDATION:
[ ] APPROVED FOR GO-LIVE
[ ] APPROVED WITH CONDITIONS
[ ] NOT APPROVED - requires additional work

CONDITIONS (if applicable):
[List any conditions or outstanding items]

SIGNATURES

For Smart Distribution (Pvt.) Ltd:
Managing Director: _____________________ Date: _________
Finance Director: ______________________ Date: _________
Operations Director: ___________________ Date: _________

For Unisoft Solutions:
Project Manager: _______________________ Date: _________
Technical Lead: ________________________ Date: _________
```

### Appendix B: User Satisfaction Survey

```
UAT USER SATISFACTION SURVEY
Smart Distribution ERP Implementation

Name: _________________________ (Optional)
Department: ___________________
Role: ________________________
Date: ________________________

RATE THE FOLLOWING (1=Poor, 5=Excellent)

1. Ease of Use          1  2  3  4  5
2. System Speed         1  2  3  4  5
3. Report Quality       1  2  3  4  5
4. Process Flow         1  2  3  4  5
5. Screen Layout        1  2  3  4  5
6. Data Accuracy        1  2  3  4  5
7. Overall Satisfaction 1  2  3  4  5

ADDITIONAL QUESTIONS

8. Were your business requirements met?
   [ ] Fully  [ ] Mostly  [ ] Partially  [ ] Not at all

9. Is the system ready for go-live?
   [ ] Yes  [ ] Yes with minor fixes  [ ] No

10. Would you recommend this system?
    [ ] Definitely  [ ] Probably  [ ] Not sure  [ ] No

COMMENTS AND SUGGESTIONS

What did you like most?
________________________________________________

What needs improvement?
________________________________________________

Additional comments:
________________________________________________
```

### Appendix C: Bangladesh-Specific Test Scenarios

| Scenario | Description | Test Case |
|----------|-------------|-----------|
| **Bangla Date Format** | All dates display as DD/MM/YYYY | Verify throughout system |
| **BDT Currency** | All amounts in Bangladesh Taka | Verify currency symbol |
| **VAT 15%** | Standard VAT rate applied | Verify tax calculation |
| **AIT/TDS** | Advance Income Tax deduction | Verify withholding tax |
| **Mushak Forms** | NBR prescribed VAT formats | Generate and verify |
| **Local Bank Integration** | Bangladesh bank statements | Test bank reconciliation |
| **Chittagong Port** | Import via Chittagong | Track shipments |
| **Bangladesh Holidays** | Public holidays in calendar | System calendar |
| **Ramadan Timing** | Adjusted work hours | Attendance rules |
| **Bangla Language Support** | Bangla text where applicable | UI verification |

### Appendix D: Test Script Count Summary

| Department | Script Count | Priority |
|------------|--------------|----------|
| Sales Team | 50 | High |
| Purchase/Import Team | 40 | High |
| Import Team - LC Management | 60 | Critical |
| Warehouse Team | 50 | High |
| Manufacturing Team | 40 | Medium |
| Accounts Team | 60 | Critical |
| HR Team | 30 | Medium |
| Management Team | 20 | High |
| **TOTAL** | **350** | - |

### Appendix E: UAT Entry and Exit Criteria

**Entry Criteria (UAT Can Begin):**
- [ ] System testing completed
- [ ] Critical defects resolved
- [ ] UAT environment ready
- [ ] Test data prepared
- [ ] User accounts created
- [ ] Training completed
- [ ] UAT scripts reviewed and approved
- [ ] Support team ready

**Exit Criteria (UAT Can End):**
- [ ] All test scripts executed
- [ ] Acceptance criteria met
- [ ] Critical issues resolved
- [ ] Major issues documented with workarounds
- [ ] User feedback collected
- [ ] UAT report prepared
- [ ] Sign-off obtained
- [ ] Go/No-go decision made

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | February 2026 | Unisoft QA Team | Initial version - Complete UAT Plan with 350+ test scripts |

---

**End of Document TEST-004**

*This document is confidential and proprietary to Smart Distribution (Pvt.) Ltd and Unisoft Solutions.*

*Document Prepared By: Unisoft Solutions - QA Team*
*Reviewed By: Project Manager*
*Approved By: Client Steering Committee*

---

**For queries contact:**
- UAT Coordinator: [Contact Details]
- Technical Support: [Contact Details]
- Functional Support: [Contact Details]
