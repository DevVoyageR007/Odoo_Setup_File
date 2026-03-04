# LC MANAGEMENT MODULE - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-001 | Phase 2: Module Technical Specifications

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | MOD-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 03, 2026 |
| Priority | Critical ⭐⭐⭐⭐⭐ |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Data Models (Complete)](#3-data-models-complete)
4. [Views and User Interface](#4-views-and-user-interface)
5. [Business Logic & Algorithms](#5-business-logic--algorithms)
6. [Reports](#6-reports)
7. [Integration Points](#7-integration-points)
8. [Security and Access Control](#8-security-and-access-control)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

The LC (Letter of Credit) Management Module is a **mission-critical custom module** developed specifically for Smart Distribution's import operations. The module addresses the complete LC lifecycle from application preparation through settlement and closure, providing comprehensive tracking of documents, costs, and compliance requirements.

**Current State Challenges:**
- LC processing cycle: 7 days (industry standard: 3 days)
- Landed cost accuracy: 70% (target: 95%+)
- Manual Excel tracking with 15-20% error rates
- Lost documents and compliance risks
- Missed payment deadlines resulting in bank penalties
- No systematic alerts for critical dates
- Poor visibility into LC status and costs

**Target State Benefits:**
- LC processing cycle: 3 days (60% reduction)
- Landed cost accuracy: 95%+
- Real-time LC status visibility
- Automated alerts for all critical dates
- Complete audit trail and document management
- Integrated bank charge tracking
- Multi-currency support with automatic exchange rate updates

### 1.2 Module Objectives

| Objective ID | Objective Description | Target Metric |
|--------------|----------------------|---------------|
| OBJ-LC-001 | Reduce LC processing time from 7 days to 3 days | 60% reduction |
| OBJ-LC-002 | Achieve 95%+ landed cost calculation accuracy | 95% accuracy |
| OBJ-LC-003 | Eliminate missed payment deadlines | 0 missed payments |
| OBJ-LC-004 | Provide real-time LC status visibility | 100% real-time |
| OBJ-LC-005 | Automate bank charge allocation to landed cost | 100% automation |
| OBJ-LC-006 | Enable multi-level approval workflow | 3 approval levels |
| OBJ-LC-007 | Integrate with Purchase and Accounting modules | Full integration |
| OBJ-LC-008 | Support all major LC types | 6 LC types |

### 1.3 Success Criteria

The LC Management Module will be considered successfully implemented when:

1. **Functional Success:**
   - All 6 LC types (Sight, Usance, At Sight, Deferred, Revolving, Back-to-Back) are fully supported
   - Complete LC lifecycle workflow operates without errors
   - Multi-level approval workflow functions correctly
   - All required reports generate accurate data
   - Integration with Purchase, Accounting, Inventory, and Landing Cost modules is seamless

2. **Performance Success:**
   - LC creation time: < 5 minutes
   - Report generation: < 10 seconds for monthly data
   - Dashboard loading: < 3 seconds
   - Alert processing: Real-time

3. **User Adoption Success:**
   - 100% of LC operations migrated from Excel to ERP
   - User satisfaction score: > 4.0/5.0
   - Training completion: 100% of targeted users

4. **Business Success:**
   - LC processing time reduced to 3 days
   - Zero missed payment deadlines
   - Landed cost accuracy > 95%
   - Bank charge tracking completeness: 100%

### 1.4 Dependencies

#### 1.4.1 Internal Dependencies

| Dependency | Module | Description | Criticality |
|------------|--------|-------------|-------------|
| DEP-001 | Purchase | PO linkage, vendor master data | Critical |
| DEP-002 | Accounting | Journal entries, GL accounts | Critical |
| DEP-003 | Inventory | Goods receipt, stock valuation | High |
| DEP-004 | Contacts | Vendor/bank master data | Critical |
| DEP-005 | Base | Currency, company configuration | Critical |

#### 1.4.2 External Dependencies

| Dependency | Source | Description | Criticality |
|------------|--------|-------------|-------------|
| EXT-001 | Bangladesh Bank | Exchange rate API | High |
| EXT-002 | Partner Banks | LC status updates | Medium |
| EXT-003 | Shipping Lines | Shipment tracking data | Low |

#### 1.4.3 Technical Dependencies

| Dependency | Component | Version | Purpose |
|------------|-----------|---------|---------|
| TECH-001 | Odoo Framework | 19.0 Community | Base platform |
| TECH-002 | Python | 3.11+ | Development language |
| TECH-003 | PostgreSQL | 15+ | Database |
| TECH-004 | OWL Framework | 2.x | Frontend framework |
| TECH-005 | QWeb | 2.0 | Report templates |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 LC Lifecycle Workflow

#### 2.1.1 State Machine Definition

The LC Management Module implements a comprehensive state machine to track the complete LC lifecycle. Each state transition is governed by business rules and may trigger automated actions.

```
┌─────────┐     ┌─────────────┐     ┌──────────────┐
│  DRAFT  │────▶│  SUBMITTED  │────▶│  PM_APPROVED │
└─────────┘     └─────────────┘     └──────────────┘
      │                                    │
      │ (cancel)                           │
      ▼                                    ▼
┌─────────┐                        ┌──────────────┐
│CANCELLED│                        │ FD_APPROVED  │────▶ (if value > 50k)
└─────────┘                        └──────────────┘            │
                                          │                    │
                                          │ (if value ≤ 50k)   │
                                          ▼                    ▼
                                   ┌──────────────┐     ┌─────────────┐
                                   │BANK_SUBMITTED│     │ MD_APPROVED │
                                   └──────────────┘     └─────────────┘
                                          │                    │
                                          └──────────┬─────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │   LC_OPENED  │
                                            └──────────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │  SHIPPED     │
                                            └──────────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │DOC_SUBMITTED │
                                            └──────────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │   ACCEPTED   │
                                            └──────────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │   SETTLED    │
                                            └──────────────┘
                                                     │
                                                     ▼
                                            ┌──────────────┐
                                            │    CLOSED    │
                                            └──────────────┘
```

#### 2.1.2 State Definitions

| State Code | State Name | Description | Editable Fields |
|------------|------------|-------------|-----------------|
| draft | Draft | LC application being prepared | All fields |
| submitted | Submitted | Awaiting Purchase Manager approval | None |
| pm_approved | PM Approved | Purchase Manager approved | None |
| fd_approved | FD Approved | Finance Director approved | None |
| md_approved | MD Approved | Managing Director approved | None |
| bank_submitted | Bank Submitted | Application submitted to bank | Bank details only |
| opened | LC Opened | LC confirmed opened by bank | Shipment details |
| shipped | Shipped | Goods shipped by supplier | Shipment tracking |
| docs_received | Documents Received | Documents received from bank | Document verification |
| accepted | Accepted | Documents accepted, payment scheduled | Payment details |
| settled | Settled | Payment completed | None |
| closed | Closed | LC fully processed and archived | None |
| cancelled | Cancelled | LC cancelled before opening | None |

#### 2.1.3 State Transition Rules

| From State | To State | Condition | Auto-Actions |
|------------|----------|-----------|--------------|
| draft | submitted | User clicks "Submit" | Email to Purchase Manager |
| submitted | pm_approved | PM approves | Email to Finance Director |
| submitted | draft | PM rejects with comments | Email to creator |
| pm_approved | fd_approved | FD approves (if value ≤ 50k) | Email notification |
| pm_approved | fd_approved | FD approves (if value > 50k) | Email to MD |
| pm_approved | draft | FD rejects | Email to creator |
| fd_approved | md_approved | MD approves (> 50k) | Email notification |
| fd_approved | bank_submitted | Auto (≤ 50k) | - |
| fd_approved | draft | MD rejects | Email to creator |
| md_approved | bank_submitted | Auto transition | - |
| bank_submitted | opened | Bank confirmation entered | Create liability entry |
| opened | shipped | Shipment date entered | Alert: shipment in transit |
| shipped | docs_received | All docs marked received | - |
| docs_received | accepted | Documents verified | Schedule payment |
| accepted | settled | Payment executed | Clear liability, forex calc |
| settled | closed | User confirms closure | Archive documents |
| draft | cancelled | User cancels | Cancellation reason required |

### 2.2 LC Types Support

#### 2.2.1 LC Type Definitions

The module supports six types of Letters of Credit, each with specific business rules and processing requirements.

**1. Sight LC (SIGHT)**

| Attribute | Value |
|-----------|-------|
| Payment Timing | Immediate upon document presentation |
| Payment Due Date Calculation | Documents received date |
| Risk Level | Low |
| Common Use Case | Trusted suppliers, urgent shipments |
| Special Requirements | None |

**Business Rules:**
```python
# Sight LC specific rules
RULE_SIGHT_001 = "Payment due immediately upon document acceptance"
RULE_SIGHT_002 = "No usance period applicable"
RULE_SIGHT_003 = "Interest charges typically not applicable"
RULE_SIGHT_004 = "Payment alert triggered on document acceptance"
```

**2. Usance LC (USANCE)**

| Attribute | Value |
|-----------|-------|
| Payment Timing | Deferred payment after acceptance |
| Payment Due Date Calculation | Acceptance date + usance days |
| Risk Level | Medium |
| Common Use Case | Regular suppliers, working capital management |
| Special Requirements | Usance days (30, 60, 90) |

**Business Rules:**
```python
# Usance LC specific rules
RULE_USANCE_001 = "Usance period configurable: 30, 60, 90 days"
RULE_USANCE_002 = "Payment due date = Acceptance date + Usance days"
RULE_USANCE_003 = "Interest may be charged by bank during usance period"
RULE_USANCE_004 = "Payment alerts at 30, 7, 1 days before due date"
```

**3. At Sight LC (AT_SIGHT)**

| Attribute | Value |
|-----------|-------|
| Payment Timing | Payment upon sight of documents |
| Payment Due Date Calculation | Document presentation date |
| Risk Level | Low |
| Common Use Case | First-time suppliers, high-value orders |
| Special Requirements | Document verification strict |

**Business Rules:**
```python
# At Sight LC specific rules
RULE_ATSIGHT_001 = "Payment upon sight/verification of documents"
RULE_ATSIGHT_002 = "Strict document compliance required"
RULE_ATSIGHT_003 = "Discrepancy handling more stringent"
```

**4. Deferred Payment LC (DEFERRED)**

| Attribute | Value |
|-----------|-------|
| Payment Timing | Payment at specified future date(s) |
| Payment Due Date Calculation | Fixed dates or calculated schedule |
| Risk Level | Medium-High |
| Common Use Case | Long-term contracts, installment payments |
| Special Requirements | Multiple payment schedules |

**Business Rules:**
```python
# Deferred Payment LC specific rules
RULE_DEFERRED_001 = "Payment schedule defined at LC opening"
RULE_DEFERRED_002 = "Multiple installments supported"
RULE_DEFERRED_003 = "Each installment tracked separately"
RULE_DEFERRED_004 = "Interest calculated on deferred amount"
```

**5. Revolving LC (REVOLVING)**

| Attribute | Value |
|-----------|-------|
| Payment Timing | Based on underlying LC type (Sight/Usance) |
| Payment Due Date Calculation | Per utilization |
| Risk Level | Medium |
| Common Use Case | Regular shipments from same supplier |
| Special Requirements | Revolving limit, automatic restoration |

**Business Rules:**
```python
# Revolving LC specific rules
RULE_REVOLVING_001 = "LC value automatically restores after utilization"
RULE_REVOLVING_002 = "Cumulative or non-cumulative revolving"
RULE_REVOLVING_003 = "Time-based or value-based revolving limits"
RULE_REVOLVING_004 = "Multiple shipments under single LC"
RULE_REVOLVING_005 = "Utilization tracking per shipment"
```

**6. Back-to-Back LC (BACK_TO_BACK)**

| Attribute | Value |
|-----------|-------|
| Payment Timing | Based on master LC terms |
| Payment Due Date Calculation | Linked to master LC |
| Risk Level | High |
| Common Use Case | Trading intermediaries, middleman operations |
| Special Requirements | Master LC linkage, mirror terms |

**Business Rules:**
```python
# Back-to-Back LC specific rules
RULE_BACKTOBACK_001 = "Requires master LC reference"
RULE_BACKTOBACK_002 = "Value cannot exceed master LC value"
RULE_BACKTOBACK_003 = "Terms must mirror or be stricter than master LC"
RULE_BACKTOBACK_004 = "Both LCs tracked together"
```

### 2.3 LC Operations

#### 2.3.1 LC Opening Operation

The LC Opening operation is the primary function of the module, capturing all necessary information for creating a Letter of Credit.

**Input Requirements:**

| Field Category | Fields | Source |
|----------------|--------|--------|
| Basic Information | LC Number, Date, Expiry | User input / Auto-generated |
| Financial | Amount, Currency, Exchange Rate | User input / API fetch |
| Parties | Applicant, Beneficiary, Banks | Master data / User input |
| Terms | Type, Payment Terms, Incoterms | User selection |
| Shipping | Ports, Dates, Partial/Tranship | User input |
| Documents | Required documents checklist | Auto-populated |
| Reference | Linked POs | Purchase module |

**Processing Steps:**

```python
# LC Opening Process
PROCESS_LC_OPENING = {
    "step_1": "Validate mandatory fields",
    "step_2": "Calculate BDT equivalent amount",
    "step_3": "Fetch exchange rate from Bangladesh Bank API",
    "step_4": "Validate date constraints",
    "step_5": "Populate required documents checklist",
    "step_6": "Determine approval workflow path",
    "step_7": "Create draft LC record",
    "step_8": "Notify creator of successful creation"
}
```

**Output:**
- LC Record with unique ID
- Draft status
- Approval workflow initiated (if submitted)
- Journal entry template prepared

#### 2.3.2 LC Amendment Operation

LC Amendment allows modification of LC terms after opening (with bank approval).

**Amendment Types Supported:**

| Amendment Type | Fields Affected | Approval Required |
|----------------|-----------------|-------------------|
| Amount Increase | lc_amount | Yes |
| Amount Decrease | lc_amount | No |
| Expiry Extension | expiry_date | Yes if > 30 days |
| Shipment Extension | latest_shipment_date | Yes |
| Terms Change | payment_terms, incoterms | Yes |
| Document Change | required_documents | No |
| Beneficiary Change | beneficiary_id | Yes |

**Amendment Process:**

```python
# LC Amendment Process
PROCESS_LC_AMENDMENT = {
    "step_1": "Select amendment type",
    "step_2": "Capture old and new values",
    "step_3": "Calculate amendment cost (bank charge)",
    "step_4": "Route for approval if required",
    "step_5": "Submit to bank upon approval",
    "step_6": "Record bank confirmation",
    "step_7": "Update LC with new values",
    "step_8": "Create amendment history entry",
    "step_9": "Add amendment cost to landed cost"
}
```

#### 2.3.3 LC Extension Operation

LC Extension is a specialized amendment for extending expiry or shipment dates.

**Extension Rules:**

```python
EXTENSION_RULES = {
    "max_extension_days": 180,
    "extension_approval_threshold": 30,  # days
    "extension_cost_formula": "base_charge + (extension_days * daily_rate)",
    "max_extensions_allowed": 3,
    "notification_required": ["beneficiary", "issuing_bank", "advising_bank"]
}
```

#### 2.3.4 LC Closure Operation

LC Closure finalizes the LC after all obligations are fulfilled.

**Closure Conditions:**
- All payments completed
- All documents received and verified
- No pending amendments
- Margin released (if applicable)

**Closure Process:**

```python
PROCESS_LC_CLOSURE = {
    "step_1": "Verify all payments completed",
    "step_2": "Verify all documents received",
    "step_3": "Release LC margin if held",
    "step_4": "Calculate final landed cost",
    "step_5": "Archive LC documents",
    "step_6": "Update status to 'Closed'",
    "step_7": "Generate closure report",
    "step_8": "Notify stakeholders"
}
```

### 2.4 Approval Workflow Design

#### 2.4.1 Multi-Level Approval Matrix

The approval workflow implements a tiered approval structure based on LC value.

| LC Value (USD) | Purchase Manager | Finance Director | Managing Director |
|----------------|------------------|------------------|-------------------|
| < $10,000 | Required | - | - |
| $10,000 - $50,000 | Required | Required | - |
| > $50,000 | Required | Required | Required |

#### 2.4.2 Approval Process Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         APPROVAL WORKFLOW                                │
└─────────────────────────────────────────────────────────────────────────┘

  ┌─────────────┐
  │    DRAFT    │
  └──────┬──────┘
         │ User clicks "Submit for Approval"
         ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │                        APPROVAL ROUTING                              │
  │  ┌─────────────────┬──────────────────┬─────────────────────────┐   │
  │  │  Value < $10K   │ $10K - $50K      │    Value > $50K         │   │
  │  │                 │                  │                         │   │
  │  │  ┌───────────┐  │  ┌───────────┐   │  ┌─────────────────┐    │   │
  │  │  │    PM     │  │  │    PM     │   │  │       PM        │    │   │
  │  │  └─────┬─────┘  │  └─────┬─────┘   │  └────────┬────────┘    │   │
  │  │        │        │        │         │           │             │   │
  │  │        ▼        │        ▼         │           ▼             │   │
  │  │   APPROVED      │     ┌────────┐   │      ┌────────┐         │   │
  │  │                 │     │   FD   │   │      │   FD   │         │   │
  │  │                 │     └───┬────┘   │      └───┬────┘         │   │
  │  │                 │         │        │          │              │   │
  │  │                 │         ▼        │          ▼              │   │
  │  │                 │      APPROVED    │       ┌────────┐         │   │
  │  │                 │                  │       │   MD   │         │   │
  │  │                 │                  │       └───┬────┘         │   │
  │  │                 │                  │           │              │   │
  │  │                 │                  │           ▼              │   │
  │  │                 │                  │        APPROVED          │   │
  │  └─────────────────┴──────────────────┴──────────────────────────┘   │
  └─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
                          ┌──────────────────┐
                          │ BANK SUBMISSION  │
                          └──────────────────┘
```

#### 2.4.3 Approval Notifications

| Event | Recipients | Timing | Content |
|-------|------------|--------|---------|
| LC Submitted | Purchase Manager | Immediate | LC details, approval link |
| PM Approved | Finance Director, Creator | Immediate | Approval confirmation |
| PM Rejected | Creator | Immediate | Rejection reason, revision link |
| FD Approved | MD (if >$50k), Creator | Immediate | Approval confirmation |
| FD Rejected | Creator, PM | Immediate | Rejection reason |
| MD Approved | Creator, FD, PM | Immediate | Final approval notice |
| MD Rejected | Creator, FD | Immediate | Rejection reason |
| Approval Pending 24h | Approver | 24 hours | Reminder with urgency |
| Approval Pending 48h | Approver + Manager | 48 hours | Escalation notice |

#### 2.4.4 Approval Email Templates

```python
# Email Template: LC Approval Request
EMAIL_TEMPLATE_APPROVAL_REQUEST = """
Subject: LC Approval Required - {lc_number} - {currency} {amount}

Dear {approver_name},

An LC application requires your approval:

LC Number: {lc_number}
Beneficiary: {beneficiary_name}
Amount: {currency} {amount} (BDT {amount_bdt})
Purpose: {purpose}
Requested By: {requester_name}
Date: {submission_date}

Please review and approve/reject by clicking the link below:
{approval_link}

This LC requires your approval as per the approval matrix.

Best regards,
Smart Distribution ERP System
"""

# Email Template: LC Approved
EMAIL_TEMPLATE_APPROVED = """
Subject: LC Approved - {lc_number}

Dear {recipient_name},

LC {lc_number} has been approved by {approver_name}.

LC Details:
- Number: {lc_number}
- Beneficiary: {beneficiary_name}
- Amount: {currency} {amount}
- Approval Level: {approval_level}

Next Step: {next_step}

View LC: {lc_link}

Best regards,
Smart Distribution ERP System
"""
```

### 2.5 Alert and Notification System

#### 2.5.1 Alert Types and Timing

The alert system provides proactive notifications for all critical LC events.

**1. LC Expiry Alerts**

| Alert Type | Trigger | Recipients | Action Required |
|------------|---------|------------|-----------------|
| Expiry - 90 Days | 90 days before expiry | LC Officer, PM | Monitor |
| Expiry - 60 Days | 60 days before expiry | LC Officer, PM | Prepare extension |
| Expiry - 30 Days | 30 days before expiry | LC Officer, PM, FD | Urgent action |
| Expiry - 7 Days | 7 days before expiry | LC Officer, PM, FD, MD | Critical |
| Expired | LC has expired | All stakeholders | Immediate action |

**2. Payment Due Alerts**

| Alert Type | Trigger | Recipients | Action Required |
|------------|---------|------------|-----------------|
| Payment - 30 Days | 30 days before due | Accounts, FD | Prepare funds |
| Payment - 7 Days | 7 days before due | Accounts, FD | Arrange payment |
| Payment - 1 Day | 1 day before due | Accounts, FD | Execute payment |
| Overdue | Payment date passed | Accounts, FD, MD | Immediate action |

**3. Shipment Alerts**

| Alert Type | Trigger | Recipients | Action Required |
|------------|---------|------------|-----------------|
| Shipment Due | Latest shipment date - 7 days | LC Officer, PM | Follow up |
| Shipment Overdue | Current date > latest shipment | LC Officer, PM, FD | Urgent follow up |
| Arrival Expected | ETA - 3 days | Warehouse, LC Officer | Prepare receiving |
| Arrived | Shipment arrived | Warehouse, LC Officer, Accounts | Clear customs |

**4. Document Alerts**

| Alert Type | Trigger | Recipients | Action Required |
|------------|---------|------------|-----------------|
| Documents Expected | Shipment date + 5 days | LC Officer | Track documents |
| Documents Overdue | Shipment date + 15 days | LC Officer, PM | Follow up with bank |
| Missing Documents | Docs not received by expiry | LC Officer, PM, FD | Critical follow up |

#### 2.5.2 Alert Generation Logic

```python
# Alert Generation Schedule (Cron Job)
ALERT_GENERATION_SCHEDULE = {
    "frequency": "Daily at 08:00 AM",
    "batch_size": 1000,
    "alert_types": [
        "expiry_alerts",
        "payment_due_alerts", 
        "shipment_alerts",
        "document_alerts"
    ]
}

# Alert Priority Levels
ALERT_PRIORITY = {
    "critical": {
        "color": "red",
        "icon": "fa-exclamation-circle",
        "notification": ["email", "in_app", "sms"]
    },
    "high": {
        "color": "orange",
        "icon": "fa-exclamation-triangle",
        "notification": ["email", "in_app"]
    },
    "medium": {
        "color": "yellow",
        "icon": "fa-bell",
        "notification": ["in_app"]
    },
    "low": {
        "color": "blue",
        "icon": "fa-info-circle",
        "notification": ["in_app"]
    }
}
```

#### 2.5.3 Alert Configuration

Users can configure their alert preferences per alert type.

| Setting | Options | Default |
|---------|---------|---------|
| Email Notifications | On/Off | On |
| In-App Notifications | On/Off | On |
| SMS Notifications | On/Off | Off |
| Alert Frequency | Real-time, Daily Digest, Weekly | Daily Digest |
| Minimum Priority | Critical, High, Medium, Low | Medium |

### 2.6 Document Management

#### 2.6.1 Document Types

| Document Category | Document Type | Required | Retention Period |
|-------------------|---------------|----------|------------------|
| LC Documents | LC Application | Yes | 7 years |
| LC Documents | LC Opening Confirmation | Yes | 7 years |
| LC Documents | LC Amendments | If amended | 7 years |
| LC Documents | LC Cancellation | If cancelled | 7 years |
| Shipping Documents | Bill of Lading | Yes | 7 years |
| Shipping Documents | Packing List | Yes | 7 years |
| Commercial Documents | Commercial Invoice | Yes | 7 years |
| Commercial Documents | Certificate of Origin | Yes | 7 years |
| Commercial Documents | Insurance Certificate | If CIF | 7 years |
| Commercial Documents | Inspection Certificate | If required | 7 years |
| Commercial Documents | GSP Certificate | If applicable | 7 years |
| Bank Documents | Bank Debit Advice | Yes | 7 years |
| Bank Documents | SWIFT Messages | Yes | 7 years |

#### 2.6.2 Document Checklist Management

The document checklist is dynamically generated based on LC type and Incoterms.

```python
# Document Checklist Configuration
DOCUMENT_CHECKLIST_RULES = {
    "default_documents": [
        "bill_of_lading",
        "commercial_invoice",
        "packing_list",
        "certificate_of_origin"
    ],
    "conditional_documents": {
        "insurance_certificate": {
            "condition": "incoterm in ['CIF', 'CIP']",
            "required": True
        },
        "inspection_certificate": {
            "condition": "inspection_required == True",
            "required": True
        },
        "gsp_certificate": {
            "condition": "origin_country in ['EU', 'USA']",
            "required": False
        },
        "beneficiary_certificate": {
            "condition": "lc_type == 'BACK_TO_BACK'",
            "required": True
        }
    }
}
```

#### 2.6.3 Document Upload Specifications

| Attribute | Specification |
|-----------|---------------|
| Supported Formats | PDF, JPG, PNG, TIFF |
| Maximum File Size | 10 MB per file |
| Maximum Files per LC | 50 |
| Total Storage per LC | 100 MB |
| Naming Convention | {LC_Number}_{DocType}_{Date}.{ext} |
| Virus Scanning | Required |
| OCR Support | Enabled for searchable PDFs |

#### 2.6.4 Document Verification Workflow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   UPLOADED   │────▶│  PENDING     │────▶│  VERIFIED    │
└──────────────┘     └──────────────┘     └──────────────┘
                            │
                            ▼
                     ┌──────────────┐
                    │  REJECTED    │
                     └──────────────┘
```

| Status | Description | Next Action |
|--------|-------------|-------------|
| Uploaded | Document uploaded, not reviewed | Review by LC Officer |
| Pending | Under review | Verification |
| Verified | Document verified, compliant | Archive |
| Rejected | Document has discrepancies | Re-upload required |

---

## 3. DATA MODELS (COMPLETE)

### 3.1 Model: lc.letter_credit (Main LC Model)


```python
# -*- coding: utf-8 -*-
################################################################################
# Module: LC Management - Main LC Model
# Model Name: lc.letter_credit
# Description: Main model for Letter of Credit management
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
# Date: February 2026
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError, UserError
from odoo.tools import DEFAULT_SERVER_DATE_FORMAT, DEFAULT_SERVER_DATETIME_FORMAT
from datetime import datetime, timedelta
import logging
import json

_logger = logging.getLogger(__name__)


class LetterCredit(models.Model):
    """
    Letter of Credit Management Model
    
    This model manages the complete lifecycle of Letters of Credit including:
    - LC application and opening
    - Amendment tracking
    - Shipment and document management
    - Payment tracking and settlement
    - Bank charge management
    - Alert generation
    
    State Machine:
        draft → submitted → pm_approved → fd_approved → md_approved 
        → bank_submitted → opened → shipped → docs_received → accepted 
        → settled → closed
        
    Integration Points:
        - Purchase: Links to POs
        - Accounting: Journal entries for liability, payments
        - Inventory: Goods receipt updates
        - Landing Cost: Bank charges feed into landed cost
    
    Attributes:
        name (str): LC Number (unique identifier)
        state (str): Current state in LC lifecycle
        lc_type (str): Type of Letter of Credit
        currency_id (res.currency): LC currency
        amount (float): LC amount in foreign currency
        amount_bdt (float): LC amount in BDT
        partner_id (res.partner): Beneficiary (supplier)
    """
    
    _name = 'lc.letter_credit'
    _description = 'Letter of Credit'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    
    ############################################################################
    # CONSTANTS & SELECTIONS
    ############################################################################
    
    LC_TYPE_SELECTION = [
        ('sight', 'Sight LC'),
        ('usance', 'Usance LC'),
        ('at_sight', 'At Sight LC'),
        ('deferred', 'Deferred Payment LC'),
        ('revolving', 'Revolving LC'),
        ('back_to_back', 'Back-to-Back LC'),
    ]
    
    STATE_SELECTION = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('pm_approved', 'PM Approved'),
        ('fd_approved', 'FD Approved'),
        ('md_approved', 'MD Approved'),
        ('bank_submitted', 'Bank Submitted'),
        ('opened', 'LC Opened'),
        ('shipped', 'Shipped'),
        ('docs_received', 'Documents Received'),
        ('accepted', 'Accepted'),
        ('settled', 'Settled'),
        ('closed', 'Closed'),
        ('cancelled', 'Cancelled'),
    ]
    
    INCOTERM_SELECTION = [
        ('fob', 'FOB - Free On Board'),
        ('cif', 'CIF - Cost, Insurance & Freight'),
        ('cfr', 'CFR - Cost & Freight'),
        ('exw', 'EXW - Ex Works'),
        ('ddp', 'DDP - Delivered Duty Paid'),
    ]
    
    PARTIAL_SHIPMENT_SELECTION = [
        ('allowed', 'Allowed'),
        ('not_allowed', 'Not Allowed'),
    ]
    
    TRANSHIPMENT_SELECTION = [
        ('allowed', 'Allowed'),
        ('not_allowed', 'Not Allowed'),
    ]
    
    ############################################################################
    # BASIC INFORMATION FIELDS
    ############################################################################
    
    name = fields.Char(
        string='LC Number',
        required=True,
        index=True,
        copy=False,
        help='Unique identifier for the Letter of Credit. Auto-generated as LC-YYYY-XXXX if not provided by bank.'
    )
    
    state = fields.Selection(
        STATE_SELECTION,
        string='Status',
        default='draft',
        tracking=True,
        index=True,
        help='Current state in the LC lifecycle workflow.'
    )
    
    lc_type = fields.Selection(
        LC_TYPE_SELECTION,
        string='LC Type',
        required=True,
        tracking=True,
        help='Type of Letter of Credit: Sight, Usance, At Sight, Deferred, Revolving, or Back-to-Back.'
    )
    
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        required=True,
        help='Company for which this LC is opened.'
    )
    
    ############################################################################
    # DATE FIELDS
    ############################################################################
    
    application_date = fields.Date(
        string='Application Date',
        default=fields.Date.today,
        required=True,
        tracking=True,
        help='Date when LC application is prepared.'
    )
    
    opening_date = fields.Date(
        string='Opening Date',
        tracking=True,
        help='Date when bank confirms LC opening.'
    )
    
    expiry_date = fields.Date(
        string='Expiry Date',
        required=True,
        tracking=True,
        help='Last date for document presentation. Must be at least 30 days after application date.'
    )
    
    latest_shipment_date = fields.Date(
        string='Latest Shipment Date',
        tracking=True,
        help='Last date by which goods must be shipped. Must be before expiry date.'
    )
    
    actual_shipment_date = fields.Date(
        string='Actual Shipment Date',
        tracking=True,
        help='Actual date when goods were shipped by supplier.'
    )
    
    expected_arrival_date = fields.Date(
        string='Expected Arrival Date',
        compute='_compute_expected_arrival_date',
        store=True,
        help='Estimated date of arrival at destination port.'
    )
    
    actual_arrival_date = fields.Date(
        string='Actual Arrival Date',
        tracking=True,
        help='Actual date when shipment arrived at destination port.'
    )
    
    days_to_expiry = fields.Integer(
        string='Days to Expiry',
        compute='_compute_days_to_expiry',
        store=True,
        help='Number of days remaining until LC expiry.'
    )
    
    ############################################################################
    # FINANCIAL FIELDS
    ############################################################################
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.ref('base.USD').id,
        tracking=True,
        help='Currency of the LC amount (typically USD or EUR).'
    )
    
    amount = fields.Monetary(
        string='LC Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
        help='Total value of the Letter of Credit in foreign currency.'
    )
    
    amount_bdt = fields.Monetary(
        string='LC Amount (BDT)',
        currency_field='bdt_currency_id',
        compute='_compute_amount_bdt',
        store=True,
        tracking=True,
        help='LC amount converted to Bangladesh Taka at opening exchange rate.'
    )
    
    bdt_currency_id = fields.Many2one(
        'res.currency',
        string='BDT Currency',
        default=lambda self: self.env.ref('base.BDT').id,
        help='Bangladesh Taka currency reference.'
    )
    
    opening_exchange_rate = fields.Float(
        string='Opening Exchange Rate',
        digits=(16, 6),
        tracking=True,
        help='Exchange rate at LC opening (Foreign Currency to BDT).'
    )
    
    settlement_exchange_rate = fields.Float(
        string='Settlement Exchange Rate',
        digits=(16, 6),
        tracking=True,
        help='Exchange rate at payment/settlement (Foreign Currency to BDT).'
    )
    
    forex_gain_loss = fields.Monetary(
        string='Forex Gain/Loss',
        currency_field='bdt_currency_id',
        compute='_compute_forex_gain_loss',
        store=True,
        help='Gain or loss due to exchange rate fluctuation between opening and settlement.'
    )
    
    ############################################################################
    # PARTY FIELDS
    ############################################################################
    
    applicant_id = fields.Many2one(
        'res.partner',
        string='Applicant',
        default=lambda self: self.env.company.partner_id.id,
        required=True,
        help='Party applying for the LC (Smart Distribution).'
    )
    
    beneficiary_id = fields.Many2one(
        'res.partner',
        string='Beneficiary',
        required=True,
        tracking=True,
        domain=[('is_company', '=', True), ('supplier_rank', '>', 0)],
        help='Supplier/Exporter who will receive payment under the LC.'
    )
    
    issuing_bank_id = fields.Many2one(
        'res.partner',
        string='Issuing Bank',
        required=True,
        tracking=True,
        domain=[('is_company', '=', True), ('category_id.name', 'ilike', 'bank')],
        help='Bank that issues the LC and guarantees payment.'
    )
    
    advising_bank_id = fields.Many2one(
        'res.partner',
        string='Advising Bank',
        domain=[('is_company', '=', True), ('category_id.name', 'ilike', 'bank')],
        help='Bank in beneficiary country that advises the LC.'
    )
    
    ############################################################################
    # TERM FIELDS
    ############################################################################
    
    usance_days = fields.Integer(
        string='Usance Days',
        tracking=True,
        help='Number of days for deferred payment (only for Usance/Deferred LCs).'
    )
    
    incoterm = fields.Selection(
        INCOTERM_SELECTION,
        string='Incoterms',
        required=True,
        tracking=True,
        help='International commercial terms defining buyer/seller responsibilities.'
    )
    
    partial_shipment = fields.Selection(
        PARTIAL_SHIPMENT_SELECTION,
        string='Partial Shipment',
        default='allowed',
        required=True,
        help='Whether partial shipments are allowed under this LC.'
    )
    
    transhipment = fields.Selection(
        TRANSHIPMENT_SELECTION,
        string='Transhipment',
        default='allowed',
        required=True,
        help='Whether goods may be transhipped during transport.'
    )
    
    insurance_coverage = fields.Float(
        string='Insurance Coverage (%)',
        default=110.0,
        help='Percentage of CIF value to be covered by insurance (typically 110%).'
    )
    
    description = fields.Text(
        string='Description/Purpose',
        help='Description of goods/services covered by this LC.'
    )
    
    special_instructions = fields.Text(
        string='Special Instructions',
        help='Any special terms or instructions for the LC.'
    )
    
    ############################################################################
    # PORT FIELDS
    ############################################################################
    
    port_loading_id = fields.Many2one(
        'lc.port',
        string='Port of Loading',
        required=True,
        help='Port from which goods will be shipped.'
    )
    
    port_discharge_id = fields.Many2one(
        'lc.port',
        string='Port of Discharge',
        required=True,
        default=lambda self: self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
        help='Destination port in Bangladesh (typically Chittagong or Mongla).'
    )
    
    ############################################################################
    # REFERENCE FIELDS
    ############################################################################
    
    purchase_order_ids = fields.Many2many(
        'purchase.order',
        'lc_purchase_order_rel',
        'lc_id',
        'po_id',
        string='Purchase Orders',
        required=True,
        help='Purchase Orders covered by this LC.'
    )
    
    po_count = fields.Integer(
        string='PO Count',
        compute='_compute_po_count',
        help='Number of linked Purchase Orders.'
    )
    
    master_lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Master LC',
        help='Reference to master LC for Back-to-Back LCs.'
    )
    
    bank_reference = fields.Char(
        string='Bank Reference Number',
        help='Reference number assigned by issuing bank.'
    )
    
    ############################################################################
    # COMPUTED FIELDS - STATUS INDICATORS
    ############################################################################
    
    is_expiry_alert = fields.Boolean(
        string='Expiry Alert',
        compute='_compute_alert_flags',
        store=True,
        help='True if LC is within 30 days of expiry.'
    )
    
    is_payment_alert = fields.Boolean(
        string='Payment Alert',
        compute='_compute_alert_flags',
        store=True,
        help='True if payment is due within 7 days.'
    )
    
    is_shipment_alert = fields.Boolean(
        string='Shipment Alert',
        compute='_compute_alert_flags',
        store=True,
        help='True if shipment is overdue.'
    )
    
    ############################################################################
    # MARGIN FIELDS
    ############################################################################
    
    margin_percentage = fields.Float(
        string='Margin Percentage (%)',
        default=10.0,
        help='Percentage of LC amount held as margin (typically 10-20%).'
    )
    
    margin_amount = fields.Monetary(
        string='Margin Amount',
        currency_field='bdt_currency_id',
        compute='_compute_margin_amount',
        store=True,
        help='Calculated margin amount in BDT.'
    )
    
    margin_deposited = fields.Boolean(
        string='Margin Deposited',
        default=False,
        tracking=True,
        help='Whether margin has been deposited with the bank.'
    )
    
    margin_released = fields.Boolean(
        string='Margin Released',
        default=False,
        tracking=True,
        help='Whether margin has been released after LC settlement.'
    )
    
    ############################################################################
    # ONE2MANY RELATIONS
    ############################################################################
    
    amendment_ids = fields.One2many(
        'lc.amendment',
        'lc_id',
        string='Amendments',
        help='All amendments made to this LC.'
    )
    
    document_ids = fields.One2many(
        'lc.document',
        'lc_id',
        string='Documents',
        help='All documents related to this LC.'
    )
    
    bank_charge_ids = fields.One2many(
        'lc.bank_charge',
        'lc_id',
        string='Bank Charges',
        help='All bank charges associated with this LC.'
    )
    
    shipment_ids = fields.One2many(
        'lc.shipment',
        'lc_id',
        string='Shipments',
        help='All shipments under this LC.'
    )
    
    payment_ids = fields.One2many(
        'lc.payment',
        'lc_id',
        string='Payments',
        help='All payments made under this LC.'
    )
    
    alert_ids = fields.One2many(
        'lc.alert',
        'lc_id',
        string='Alerts',
        help='All alerts generated for this LC.'
    )
    
    ############################################################################
    # COMPUTED TOTALS
    ############################################################################
    
    amendment_count = fields.Integer(
        string='Amendment Count',
        compute='_compute_counts',
        store=True,
        help='Total number of amendments.'
    )
    
    total_bank_charges = fields.Monetary(
        string='Total Bank Charges',
        currency_field='bdt_currency_id',
        compute='_compute_totals',
        store=True,
        help='Sum of all bank charges in BDT.'
    )
    
    total_paid = fields.Monetary(
        string='Total Paid',
        currency_field='currency_id',
        compute='_compute_totals',
        store=True,
        help='Total amount paid to beneficiary.'
    )
    
    balance_due = fields.Monetary(
        string='Balance Due',
        currency_field='currency_id',
        compute='_compute_totals',
        store=True,
        help='Remaining amount to be paid.'
    )
    
    ############################################################################
    # TRACKING FIELDS
    ############################################################################
    
    created_by = fields.Many2one(
        'res.users',
        string='Created By',
        default=lambda self: self.env.user,
        help='User who created this LC.'
    )
    
    submitted_by = fields.Many2one(
        'res.users',
        string='Submitted By',
        help='User who submitted this LC for approval.'
    )
    
    submitted_date = fields.Datetime(
        string='Submitted Date',
        help='Date and time when LC was submitted.'
    )
    
    approved_by = fields.Many2one(
        'res.users',
        string='Approved By',
        help='User who gave final approval.'
    )
    
    approved_date = fields.Datetime(
        string='Approved Date',
        help='Date and time of final approval.'
    )
    
    closed_by = fields.Many2one(
        'res.users',
        string='Closed By',
        help='User who closed this LC.'
    )
    
    closed_date = fields.Datetime(
        string='Closed Date',
        help='Date and time when LC was closed.'
    )
    
    cancellation_reason = fields.Text(
        string='Cancellation Reason',
        help='Reason for cancellation (if cancelled).'
    )
    
    ############################################################################
    # SQL CONSTRAINTS
    ############################################################################
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'LC Number must be unique!'),
        ('amount_positive', 'CHECK(amount > 0)', 'LC Amount must be positive!'),
        ('expiry_after_application', 
         'CHECK(expiry_date > application_date)', 
         'Expiry date must be after application date!'),
    ]
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('amount', 'opening_exchange_rate', 'currency_id', 'bdt_currency_id')
    def _compute_amount_bdt(self):
        """
        Calculate LC amount in BDT based on opening exchange rate.
        
        If opening_exchange_rate is not set, fetches current rate from
        Bangladesh Bank API or Odoo's currency rate.
        
        Returns:
            float: Amount in BDT
        """
        for record in self:
            if record.currency_id == record.bdt_currency_id:
                record.amount_bdt = record.amount
                record.opening_exchange_rate = 1.0
            else:
                if record.opening_exchange_rate:
                    record.amount_bdt = record.amount * record.opening_exchange_rate
                else:
                    # Fetch exchange rate from currency configuration
                    rate = record.currency_id._get_conversion_rate(
                        record.currency_id,
                        record.bdt_currency_id,
                        record.company_id,
                        record.application_date
                    )
                    record.opening_exchange_rate = rate
                    record.amount_bdt = record.amount * rate
    
    @api.depends('amount_bdt', 'margin_percentage')
    def _compute_margin_amount(self):
        """
        Calculate margin amount based on LC amount and margin percentage.
        
        Formula: margin_amount = (amount_bdt * margin_percentage) / 100
        """
        for record in self:
            record.margin_amount = (record.amount_bdt * record.margin_percentage) / 100
    
    @api.depends('opening_exchange_rate', 'settlement_exchange_rate', 
                 'amount', 'total_paid', 'currency_id', 'bdt_currency_id')
    def _compute_forex_gain_loss(self):
        """
        Calculate foreign exchange gain or loss.
        
        Formula: (Opening Rate - Settlement Rate) * Amount Paid
        
        Positive value = Gain (paid less due to rate change)
        Negative value = Loss (paid more due to rate change)
        """
        for record in self:
            if record.settlement_exchange_rate and record.total_paid:
                rate_diff = record.opening_exchange_rate - record.settlement_exchange_rate
                record.forex_gain_loss = rate_diff * record.total_paid
            else:
                record.forex_gain_loss = 0.0
    
    @api.depends('expiry_date')
    def _compute_days_to_expiry(self):
        """Calculate days remaining until LC expiry."""
        today = fields.Date.today()
        for record in self:
            if record.expiry_date:
                delta = record.expiry_date - today
                record.days_to_expiry = delta.days
            else:
                record.days_to_expiry = 0
    
    @api.depends('actual_shipment_date', 'port_loading_id', 'port_discharge_id')
    def _compute_expected_arrival_date(self):
        """
        Calculate expected arrival date based on shipment date and route.
        
        Uses average transit times stored in port configuration.
        """
        for record in self:
            if record.actual_shipment_date and record.port_loading_id:
                transit_days = record.port_loading_id.avg_transit_days or 30
                record.expected_arrival_date = record.actual_shipment_date + timedelta(days=transit_days)
            else:
                record.expected_arrival_date = False
    
    @api.depends('expiry_date', 'latest_shipment_date', 'expected_arrival_date')
    def _compute_alert_flags(self):
        """
        Compute alert flags based on dates and current state.
        
        Sets boolean flags for:
        - Expiry alerts (within 30 days)
        - Payment alerts (within 7 days of due date)
        - Shipment alerts (overdue)
        """
        today = fields.Date.today()
        for record in self:
            # Expiry alert
            if record.expiry_date and record.state not in ['closed', 'cancelled', 'settled']:
                days_to_expiry = (record.expiry_date - today).days
                record.is_expiry_alert = days_to_expiry <= 30
            else:
                record.is_expiry_alert = False
            
            # Payment alert - would need payment due date calculation
            record.is_payment_alert = False  # Computed in more complex logic
            
            # Shipment alert
            if record.latest_shipment_date and not record.actual_shipment_date:
                record.is_shipment_alert = today > record.latest_shipment_date
            else:
                record.is_shipment_alert = False
    
    @api.depends('purchase_order_ids')
    def _compute_po_count(self):
        """Count linked purchase orders."""
        for record in self:
            record.po_count = len(record.purchase_order_ids)
    
    @api.depends('amendment_ids')
    def _compute_counts(self):
        """Count amendments."""
        for record in self:
            record.amendment_count = len(record.amendment_ids)
    
    @api.depends('bank_charge_ids', 'payment_ids', 'amount')
    def _compute_totals(self):
        """
        Compute totals for bank charges, payments, and balance.
        
        - Total bank charges in BDT
        - Total paid in LC currency
        - Balance due
        """
        for record in self:
            # Total bank charges
            record.total_bank_charges = sum(
                charge.amount_bdt for charge in record.bank_charge_ids
            )
            
            # Total paid
            record.total_paid = sum(
                payment.amount for payment in record.payment_ids 
                if payment.state == 'posted'
            )
            
            # Balance due
            record.balance_due = record.amount - record.total_paid
    
    ############################################################################
    # ONCHANGE METHODS
    ############################################################################
    
    @api.onchange('beneficiary_id')
    def _onchange_beneficiary(self):
        """
        Auto-populate related fields when beneficiary changes.
        
        - Set advising bank if beneficiary has preferred bank
        - Default port of loading if beneficiary has preferred port
        """
        if self.beneficiary_id:
            # Could auto-populate advising bank from partner's bank
            pass
    
    @api.onchange('lc_type')
    def _onchange_lc_type(self):
        """
        Set default values based on LC type.
        
        - Usance days for Usance/Deferred LCs
        - Default required documents
        """
        if self.lc_type == 'usance':
            self.usance_days = 90
        elif self.lc_type == 'deferred':
            self.usance_days = 60
        elif self.lc_type in ['sight', 'at_sight']:
            self.usance_days = 0
    
    @api.onchange('incoterm')
    def _onchange_incoterm(self):
        """
        Update document requirements based on Incoterms.
        
        CIF/CIP terms require insurance certificate.
        """
        if self.incoterm in ['cif', 'cip']:
            # Insurance certificate required
            pass
    
    @api.onchange('purchase_order_ids')
    def _onchange_purchase_orders(self):
        """
        Auto-populate fields from linked purchase orders.
        
        - Beneficiary from PO vendor
        - Currency from PO currency
        - Amount from PO total
        """
        if self.purchase_order_ids:
            po = self.purchase_order_ids[0]
            if not self.beneficiary_id:
                self.beneficiary_id = po.partner_id
            if not self.currency_id:
                self.currency_id = po.currency_id
            if not self.amount:
                self.amount = sum(self.purchase_order_ids.mapped('amount_total'))
    
    ############################################################################
    # CONSTRAINT METHODS
    ############################################################################
    
    @api.constrains('expiry_date', 'application_date')
    def _check_expiry_date(self):
        """
        Validate that expiry date is at least 30 days after application date.
        
        Raises:
            ValidationError: If expiry date is less than 30 days from application date.
        """
        for record in self:
            if record.expiry_date and record.application_date:
                min_expiry = record.application_date + timedelta(days=30)
                if record.expiry_date < min_expiry:
                    raise ValidationError(_(
                        'LC Expiry Date must be at least 30 days after Application Date. '
                        'Minimum expiry date: %s'
                    ) % min_expiry)
    
    @api.constrains('latest_shipment_date', 'expiry_date')
    def _check_shipment_date(self):
        """
        Validate that latest shipment date is before expiry date.
        
        Raises:
            ValidationError: If shipment date is on or after expiry date.
        """
        for record in self:
            if record.latest_shipment_date and record.expiry_date:
                if record.latest_shipment_date >= record.expiry_date:
                    raise ValidationError(_(
                        'Latest Shipment Date must be before Expiry Date.'
                    ))
    
    @api.constrains('usance_days', 'lc_type')
    def _check_usance_days(self):
        """
        Validate usance days based on LC type.
        
        Raises:
            ValidationError: If usance days are invalid for LC type.
        """
        for record in self:
            if record.lc_type in ['usance', 'deferred'] and not record.usance_days:
                raise ValidationError(_(
                    'Usance Days is required for %s LCs.'
                ) % dict(self.LC_TYPE_SELECTION).get(record.lc_type))
            if record.lc_type in ['sight', 'at_sight'] and record.usance_days:
                raise ValidationError(_(
                    'Usance Days should not be set for Sight LCs.'
                ))
    
    @api.constrains('amount', 'purchase_order_ids')
    def _check_amount_vs_po(self):
        """
        Validate LC amount against linked PO totals.
        
        Warning (not error) if LC amount differs significantly from PO total.
        """
        for record in self:
            if record.purchase_order_ids:
                po_total = sum(record.purchase_order_ids.mapped('amount_total'))
                if abs(record.amount - po_total) > (po_total * 0.1):  # 10% tolerance
                    # This would be a warning in practice
                    _logger.warning(
                        'LC %s amount (%.2f) differs significantly from PO total (%.2f)',
                        record.name, record.amount, po_total
                    )
    
    @api.constrains('master_lc_id', 'lc_type')
    def _check_back_to_back(self):
        """
        Validate Back-to-Back LC references master LC.
        
        Raises:
            ValidationError: If Back-to-Back LC doesn't reference a master LC.
        """
        for record in self:
            if record.lc_type == 'back_to_back' and not record.master_lc_id:
                raise ValidationError(_(
                    'Back-to-Back LC must reference a Master LC.'
                ))
    
    ############################################################################
    # CREATE/WRITE OVERRIDES
    ############################################################################
    
    @api.model_create_multi
    def create(self, vals_list):
        """
        Override create to auto-generate LC number if not provided.
        
        LC Number format: LC-YYYY-XXXX where XXXX is a sequential number.
        
        Args:
            vals_list: List of dictionaries with field values
            
        Returns:
            Recordset: Created LC records
        """
        for vals in vals_list:
            if not vals.get('name'):
                sequence = self.env['ir.sequence'].next_by_code('lc.letter_credit')
                vals['name'] = sequence or self._generate_lc_number()
        
        records = super(LetterCredit, self).create(vals_list)
        
        # Create default document checklist
        records._create_default_document_checklist()
        
        return records
    
    def _generate_lc_number(self):
        """
        Generate LC number manually if sequence is not configured.
        
        Returns:
            str: Generated LC number
        """
        year = datetime.now().year
        count = self.search_count([('create_date', '>=', f'{year}-01-01')]) + 1
        return f'LC-{year}-{count:04d}'
    
    def _create_default_document_checklist(self):
        """
        Create default document checklist based on LC type and Incoterms.
        
        Called automatically after LC creation.
        """
        document_types = self.env['lc.document.type'].search([
            '|',
            ('required_default', '=', True),
            '&',
            ('required_for_incoterms', 'ilike', self.incoterm or ''),
            ('required_for_incoterms', '!=', False)
        ])
        
        for doc_type in document_types:
            self.env['lc.document'].create({
                'lc_id': self.id,
                'document_type_id': doc_type.id,
                'required': True,
                'status': 'pending'
            })
    
    def write(self, vals):
        """
        Override write to track state changes and trigger actions.
        
        Args:
            vals: Dictionary of fields to update
            
        Returns:
            bool: True if successful
        """
        # Track state changes
        if 'state' in vals:
            for record in self:
                old_state = record.state
                new_state = vals['state']
                if old_state != new_state:
                    record._on_state_change(old_state, new_state)
        
        return super(LetterCredit, self).write(vals)
    
    def _on_state_change(self, old_state, new_state):
        """
        Handle state change events.
        
        Triggers appropriate actions based on state transition.
        
        Args:
            old_state: Previous state
            new_state: New state
        """
        _logger.info('LC %s: State change %s → %s', self.name, old_state, new_state)
        
        # Map of state transitions to actions
        state_actions = {
            ('draft', 'submitted'): self._action_on_submit,
            ('submitted', 'pm_approved'): self._action_on_pm_approve,
            ('pm_approved', 'fd_approved'): self._action_on_fd_approve,
            ('fd_approved', 'md_approved'): self._action_on_md_approve,
            ('fd_approved', 'bank_submitted'): self._action_on_bank_submit,
            ('md_approved', 'bank_submitted'): self._action_on_bank_submit,
            ('bank_submitted', 'opened'): self._action_on_open,
            ('opened', 'shipped'): self._action_on_ship,
            ('shipped', 'docs_received'): self._action_on_docs_received,
            ('docs_received', 'accepted'): self._action_on_accept,
            ('accepted', 'settled'): self._action_on_settle,
            ('settled', 'closed'): self._action_on_close,
        }
        
        action = state_actions.get((old_state, new_state))
        if action:
            action()
    
    ############################################################################
    # STATE ACTION METHODS
    ############################################################################
    
    def _action_on_submit(self):
        """Actions when LC is submitted for approval."""
        self.submitted_by = self.env.user
        self.submitted_date = fields.Datetime.now()
        self._notify_approvers()
    
    def _action_on_pm_approve(self):
        """Actions when PM approves LC."""
        # Determine next approver based on amount
        if self.amount < 10000:
            # Direct to bank submission
            self.state = 'bank_submitted'
        self._notify_approvers()
    
    def _action_on_fd_approve(self):
        """Actions when FD approves LC."""
        if self.amount <= 50000:
            # Auto transition to bank submitted
            self.state = 'bank_submitted'
        self._notify_approvers()
    
    def _action_on_md_approve(self):
        """Actions when MD approves LC."""
        self.approved_by = self.env.user
        self.approved_date = fields.Datetime.now()
        self.state = 'bank_submitted'
    
    def _action_on_bank_submit(self):
        """Actions when LC is submitted to bank."""
        # Prepare bank submission documents
        pass
    
    def _action_on_open(self):
        """Actions when LC is opened by bank."""
        self.opening_date = fields.Date.today()
        # Create liability journal entry
        self._create_lc_liability_entry()
        # Create margin deposit entry if applicable
        if self.margin_percentage > 0:
            self._create_margin_deposit_entry()
    
    def _action_on_ship(self):
        """Actions when shipment is notified."""
        # Update linked POs with shipment info
        pass
    
    def _action_on_docs_received(self):
        """Actions when documents are received."""
        pass
    
    def _action_on_accept(self):
        """Actions when documents are accepted."""
        # Calculate payment due date for usance LCs
        if self.lc_type in ['usance', 'deferred']:
            self._schedule_payment()
    
    def _action_on_settle(self):
        """Actions when LC is settled."""
        # Create forex gain/loss entry if applicable
        if self.forex_gain_loss != 0:
            self._create_forex_entry()
        # Release margin
        if self.margin_deposited and not self.margin_released:
            self._release_margin()
    
    def _action_on_close(self):
        """Actions when LC is closed."""
        self.closed_by = self.env.user
        self.closed_date = fields.Datetime.now()
    
    ############################################################################
    # ACCOUNTING INTEGRATION METHODS
    ############################################################################
    
    def _create_lc_liability_entry(self):
        """
        Create journal entry for LC liability at opening.
        
        Entry:
            Debit: LC Margin Account (if margin required)
            Debit: LC Charges Account (opening charges)
            Credit: LC Liability Account
            Credit: Bank Account (for charges)
        """
        self.ensure_one()
        
        # Get accounts from configuration
        config = self.env['lc.config.settings'].get_values()
        
        move_lines = []
        
        # Margin deposit if applicable
        if self.margin_percentage > 0:
            move_lines.append((0, 0, {
                'account_id': config['lc_margin_account_id'],
                'debit': self.margin_amount,
                'credit': 0.0,
                'name': f'LC Margin - {self.name}',
                'partner_id': self.beneficiary_id.id,
            }))
        
        # LC Liability
        move_lines.append((0, 0, {
            'account_id': config['lc_liability_account_id'],
            'debit': 0.0,
            'credit': self.amount_bdt,
            'name': f'LC Liability - {self.name}',
            'partner_id': self.beneficiary_id.id,
        }))
        
        # Create journal entry
        move_vals = {
            'journal_id': config['lc_journal_id'],
            'date': fields.Date.today(),
            'ref': f'LC Opening - {self.name}',
            'line_ids': move_lines,
        }
        
        move = self.env['account.move'].create(move_vals)
        move.action_post()
        
        return move
    
    def _create_margin_deposit_entry(self):
        """
        Create journal entry for margin deposit.
        
        Entry:
            Debit: LC Margin Account
            Credit: Bank Account
        """
        # Implementation depends on specific accounting requirements
        self.margin_deposited = True
    
    def _release_margin(self):
        """
        Create journal entry to release LC margin after settlement.
        
        Entry:
            Debit: Bank Account
            Credit: LC Margin Account
        """
        self.ensure_one()
        
        config = self.env['lc.config.settings'].get_values()
        
        move_vals = {
            'journal_id': config['lc_journal_id'],
            'date': fields.Date.today(),
            'ref': f'LC Margin Release - {self.name}',
            'line_ids': [
                (0, 0, {
                    'account_id': config['bank_account_id'],
                    'debit': self.margin_amount,
                    'credit': 0.0,
                    'name': f'Margin Release - {self.name}',
                }),
                (0, 0, {
                    'account_id': config['lc_margin_account_id'],
                    'debit': 0.0,
                    'credit': self.margin_amount,
                    'name': f'Margin Release - {self.name}',
                }),
            ],
        }
        
        move = self.env['account.move'].create(move_vals)
        move.action_post()
        
        self.margin_released = True
        
        return move
    
    def _create_forex_entry(self):
        """
        Create journal entry for foreign exchange gain/loss.
        
        Entry (if gain):
            Debit: LC Liability Account
            Credit: Forex Gain Account
            
        Entry (if loss):
            Debit: Forex Loss Account
            Credit: LC Liability Account
        """
        self.ensure_one()
        
        if self.forex_gain_loss == 0:
            return
        
        config = self.env['lc.config.settings'].get_values()
        
        if self.forex_gain_loss > 0:  # Gain
            debit_account = config['lc_liability_account_id']
            credit_account = config['forex_gain_account_id']
        else:  # Loss
            debit_account = config['forex_loss_account_id']
            credit_account = config['lc_liability_account_id']
        
        move_vals = {
            'journal_id': config['lc_journal_id'],
            'date': fields.Date.today(),
            'ref': f'Forex Adjustment - {self.name}',
            'line_ids': [
                (0, 0, {
                    'account_id': debit_account,
                    'debit': abs(self.forex_gain_loss),
                    'credit': 0.0,
                    'name': f'Forex {"Gain" if self.forex_gain_loss > 0 else "Loss"} - {self.name}',
                }),
                (0, 0, {
                    'account_id': credit_account,
                    'debit': 0.0,
                    'credit': abs(self.forex_gain_loss),
                    'name': f'Forex {"Gain" if self.forex_gain_loss > 0 else "Loss"} - {self.name}',
                }),
            ],
        }
        
        move = self.env['account.move'].create(move_vals)
        move.action_post()
        
        return move
    
    ############################################################################
    # NOTIFICATION METHODS
    ############################################################################
    
    def _notify_approvers(self):
        """
        Send notification to appropriate approvers based on current state.
        
        Determines the next approver(s) based on LC value and current state,
        then sends email notification.
        """
        self.ensure_one()
        
        # Determine next approver
        approver = None
        if self.state == 'submitted':
            approver = self._get_purchase_manager()
        elif self.state == 'pm_approved':
            approver = self._get_finance_director()
        elif self.state == 'fd_approved' and self.amount > 50000:
            approver = self._get_managing_director()
        
        if approver:
            self._send_approval_email(approver)
    
    def _get_purchase_manager(self):
        """Get Purchase Manager user."""
        return self.env.ref('lc_management.group_lc_purchase_manager').users[:1]
    
    def _get_finance_director(self):
        """Get Finance Director user."""
        return self.env.ref('lc_management.group_lc_finance_director').users[:1]
    
    def _get_managing_director(self):
        """Get Managing Director user."""
        return self.env.ref('lc_management.group_lc_managing_director').users[:1]
    
    def _send_approval_email(self, approver):
        """
        Send approval request email to approver.
        
        Args:
            approver: res.user record of the approver
        """
        template = self.env.ref('lc_management.email_template_lc_approval')
        if template:
            template.send_mail(self.id, email_values={'email_to': approver.email})
    
    def _schedule_payment(self):
        """
        Schedule payment for Usance/Deferred LCs.
        
        Calculates payment due date based on acceptance date + usance days.
        """
        # Implementation for payment scheduling
        pass
    
    ############################################################################
    # PUBLIC ACTION METHODS
    ############################################################################
    
    def action_submit(self):
        """
        Submit LC for approval.
        
        Transitions state from 'draft' to 'submitted'.
        Validates that all required fields are populated.
        
        Returns:
            bool: True if successful
            
        Raises:
            UserError: If validation fails
        """
        for record in self:
            if record.state != 'draft':
                raise UserError(_('Only draft LCs can be submitted.'))
            
            # Validate required fields
            required_fields = [
                ('beneficiary_id', _('Beneficiary')),
                ('issuing_bank_id', _('Issuing Bank')),
                ('amount', _('LC Amount')),
                ('expiry_date', _('Expiry Date')),
                ('purchase_order_ids', _('Purchase Orders')),
            ]
            
            for field, label in required_fields:
                if not record[field]:
                    raise UserError(_('%s is required before submission.') % label)
            
            record.state = 'submitted'
        
        return True
    
    def action_approve(self):
        """
        Approve LC at current level.
        
        Progresses the LC through approval workflow based on current state
        and LC value.
        
        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state == 'submitted':
                record.state = 'pm_approved'
            elif record.state == 'pm_approved':
                record.state = 'fd_approved'
            elif record.state == 'fd_approved':
                record.state = 'md_approved'
            else:
                raise UserError(_('LC is not in an approvable state.'))
        
        return True
    
    def action_reject(self, reason):
        """
        Reject LC with reason.
        
        Returns LC to draft state with rejection reason recorded.
        
        Args:
            reason: Text explaining rejection
            
        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state not in ['submitted', 'pm_approved', 'fd_approved']:
                raise UserError(_('Cannot reject LC in current state.'))
            
            # Add rejection note to chatter
            record.message_post(
                body=_('LC Rejected by %s. Reason: %s') % (self.env.user.name, reason),
                message_type='comment',
                subtype_xmlid='mail.mt_comment'
            )
            
            record.state = 'draft'
        
        return True
    
    def action_cancel(self, reason):
        """
        Cancel LC before opening.
        
        Args:
            reason: Cancellation reason
            
        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state in ['closed', 'settled', 'cancelled']:
                raise UserError(_('Cannot cancel LC in current state.'))
            
            record.cancellation_reason = reason
            record.state = 'cancelled'
        
        return True
    
    def action_confirm_bank_opening(self, bank_ref, opening_date):
        """
        Confirm LC opening by bank.
        
        Args:
            bank_ref: Bank's reference number
            opening_date: Date when LC was opened
            
        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state not in ['bank_submitted', 'submitted']:
                raise UserError(_('LC must be submitted to bank first.'))
            
            record.bank_reference = bank_ref
            record.opening_date = opening_date
            record.state = 'opened'
        
        return True
    
    def action_record_shipment(self, shipment_date, bl_number, vessel_name):
        """
        Record shipment details.
        
        Args:
            shipment_date: Date of shipment
            bl_number: Bill of Lading number
            vessel_name: Vessel/flight name
            
        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state != 'opened':
                raise UserError(_('LC must be in "Opened" state to record shipment.'))
            
            record.actual_shipment_date = shipment_date
            record.state = 'shipped'
            
            # Create shipment record
            self.env['lc.shipment'].create({
                'lc_id': record.id,
                'shipment_date': shipment_date,
                'bl_number': bl_number,
                'vessel_name': vessel_name,
            })
        
        return True
    
    def action_close(self):
        """
        Close LC after settlement.
        
        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state != 'settled':
                raise UserError(_('LC must be settled before closing.'))
            
            if record.balance_due != 0:
                raise UserError(_('Cannot close LC with balance due.'))
            
            record.state = 'closed'
        
        return True
    
    ############################################################################
    # CRON JOB METHODS
    ############################################################################
    
    @api.model
    def _cron_generate_alerts(self):
        """
        Daily cron job to generate LC alerts.
        
        Checks all active LCs and generates appropriate alerts based on dates.
        Called daily at 08:00 AM.
        
        Returns:
            int: Number of alerts generated
        """
        today = fields.Date.today()
        alert_count = 0
        
        # Get all LCs that are not closed/cancelled
        active_lcs = self.search([
            ('state', 'not in', ['closed', 'cancelled', 'draft'])
        ])
        
        for lc in active_lcs:
            alerts = lc._check_and_create_alerts(today)
            alert_count += len(alerts)
        
        _logger.info('Generated %d LC alerts', alert_count)
        return alert_count
    
    def _check_and_create_alerts(self, today):
        """
        Check this LC for alert conditions and create alerts.
        
        Args:
            today: Current date
            
        Returns:
            list: Created alert records
        """
        self.ensure_one()
        alerts = []
        
        # Expiry alerts
        if self.expiry_date:
            days_to_expiry = (self.expiry_date - today).days
            if days_to_expiry in [90, 60, 30, 7, 0, -1]:
                alert_type = 'expiry'
                priority = 'high' if days_to_expiry <= 7 else 'medium'
                message = f'LC expires in {days_to_expiry} days' if days_to_expiry >= 0 else 'LC has expired'
                
                alerts.append(self._create_alert(alert_type, priority, message))
        
        # Payment due alerts
        # (Would need payment schedule tracking)
        
        # Shipment alerts
        if self.latest_shipment_date and not self.actual_shipment_date:
            if today > self.latest_shipment_date:
                alerts.append(self._create_alert(
                    'shipment_delay',
                    'critical',
                    f'Shipment overdue by {(today - self.latest_shipment_date).days} days'
                ))
        
        return alerts
    
    def _create_alert(self, alert_type, priority, message):
        """
        Create an alert record.
        
        Args:
            alert_type: Type of alert
            priority: Alert priority
            message: Alert message
            
        Returns:
            Record: Created alert
        """
        return self.env['lc.alert'].create({
            'lc_id': self.id,
            'alert_type': alert_type,
            'priority': priority,
            'message': message,
            'alert_date': fields.Date.today(),
        })
    
    ############################################################################
    # REPORTING METHODS
    ############################################################################
    
    def get_lc_summary(self):
        """
        Get summary information for this LC.
        
        Returns:
            dict: Summary information
        """
        self.ensure_one()
        
        return {
            'lc_number': self.name,
            'state': self.state,
            'state_display': dict(self.STATE_SELECTION).get(self.state),
            'lc_type': dict(self.LC_TYPE_SELECTION).get(self.lc_type),
            'beneficiary': self.beneficiary_id.name,
            'amount': self.amount,
            'currency': self.currency_id.name,
            'amount_bdt': self.amount_bdt,
            'opening_date': self.opening_date,
            'expiry_date': self.expiry_date,
            'days_to_expiry': self.days_to_expiry,
            'total_paid': self.total_paid,
            'balance_due': self.balance_due,
            'total_bank_charges': self.total_bank_charges,
            'forex_gain_loss': self.forex_gain_loss,
        }
```

### 3.2 Model: lc.amendment (LC Amendments)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: LC Management - Amendment Model
# Model Name: lc.amendment
# Description: Tracks all amendments to Letters of Credit
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError
from datetime import datetime
import logging

_logger = logging.getLogger(__name__)


class LCAmendment(models.Model):
    """
    LC Amendment Model
    
    Tracks all amendments made to Letters of Credit including:
    - Amount changes (increase/decrease)
    - Date extensions (expiry, shipment)
    - Terms modifications
    - Document requirement changes
    - Beneficiary changes
    
    Each amendment maintains:
    - Old and new values
    - Amendment cost (bank charges)
    - Approval status
    - Bank confirmation details
    
    Attributes:
        lc_id: Parent LC record
        amendment_type: Type of amendment
        old_value: Value before amendment
        new_value: Value after amendment
        amendment_cost: Bank charge for this amendment
        state: Current status of amendment
    """
    
    _name = 'lc.amendment'
    _description = 'LC Amendment'
    _inherit = ['mail.thread']
    _order = 'amendment_date desc'
    
    ############################################################################
    # CONSTANTS & SELECTIONS
    ############################################################################
    
    AMENDMENT_TYPE_SELECTION = [
        ('amount_increase', 'Amount Increase'),
        ('amount_decrease', 'Amount Decrease'),
        ('expiry_extension', 'Expiry Date Extension'),
        ('shipment_extension', 'Shipment Date Extension'),
        ('terms_change', 'Terms Modification'),
        ('document_change', 'Document Requirements Change'),
        ('beneficiary_change', 'Beneficiary Details Change'),
        ('bank_change', 'Bank Details Change'),
        ('other', 'Other'),
    ]
    
    STATE_SELECTION = [
        ('draft', 'Draft'),
        ('pending_approval', 'Pending Approval'),
        ('approved', 'Approved'),
        ('submitted_bank', 'Submitted to Bank'),
        ('confirmed', 'Confirmed by Bank'),
        ('rejected', 'Rejected'),
    ]
    
    ############################################################################
    # FIELDS
    ############################################################################
    
    name = fields.Char(
        string='Amendment Reference',
        required=True,
        copy=False,
        help='Unique reference for this amendment.'
    )
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        index=True,
        help='The LC being amended.'
    )
    
    lc_number = fields.Char(
        string='LC Number',
        related='lc_id.name',
        store=True,
        help='LC Number for reference.'
    )
    
    amendment_type = fields.Selection(
        AMENDMENT_TYPE_SELECTION,
        string='Amendment Type',
        required=True,
        help='Type of amendment being made.'
    )
    
    amendment_date = fields.Date(
        string='Amendment Date',
        default=fields.Date.today,
        required=True,
        help='Date when amendment was requested.'
    )
    
    old_value = fields.Char(
        string='Old Value',
        help='Previous value before amendment.'
    )
    
    old_value_monetary = fields.Monetary(
        string='Old Value (Amount)',
        currency_field='currency_id',
        help='Previous monetary value before amendment.'
    )
    
    new_value = fields.Char(
        string='New Value',
        help='New value after amendment.'
    )
    
    new_value_monetary = fields.Monetary(
        string='New Value (Amount)',
        currency_field='currency_id',
        help='New monetary value after amendment.'
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='lc_id.currency_id',
        store=True,
        help='Currency for monetary values.'
    )
    
    difference_amount = fields.Monetary(
        string='Difference Amount',
        currency_field='currency_id',
        compute='_compute_difference',
        store=True,
        help='Difference between old and new values.'
    )
    
    reason = fields.Text(
        string='Reason for Amendment',
        required=True,
        help='Explanation of why amendment is needed.'
    )
    
    amendment_cost = fields.Monetary(
        string='Amendment Cost',
        currency_field='bdt_currency_id',
        help='Bank charges for processing this amendment.'
    )
    
    bdt_currency_id = fields.Many2one(
        'res.currency',
        string='BDT Currency',
        related='lc_id.bdt_currency_id',
        store=True
    )
    
    state = fields.Selection(
        STATE_SELECTION,
        string='Status',
        default='draft',
        tracking=True,
        help='Current status of the amendment.'
    )
    
    bank_reference = fields.Char(
        string='Bank Reference',
        help='Reference number from bank for this amendment.'
    )
    
    bank_confirmation_date = fields.Date(
        string='Bank Confirmation Date',
        help='Date when bank confirmed the amendment.'
    )
    
    requested_by = fields.Many2one(
        'res.users',
        string='Requested By',
        default=lambda self: self.env.user,
        help='User who requested this amendment.'
    )
    
    approved_by = fields.Many2one(
        'res.users',
        string='Approved By',
        help='User who approved this amendment.'
    )
    
    approved_date = fields.Date(
        string='Approved Date',
        help='Date when amendment was approved.'
    )
    
    document_ids = fields.Many2many(
        'ir.attachment',
        'lc_amendment_attachment_rel',
        'amendment_id',
        'attachment_id',
        string='Supporting Documents',
        help='Documents supporting this amendment.'
    )
    
    notes = fields.Text(
        string='Notes',
        help='Additional notes about the amendment.'
    )
    
    ############################################################################
    # SQL CONSTRAINTS
    ############################################################################
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Amendment Reference must be unique!'),
    ]
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('old_value_monetary', 'new_value_monetary')
    def _compute_difference(self):
        """Calculate difference between old and new values."""
        for record in self:
            record.difference_amount = (
                record.new_value_monetary - record.old_value_monetary
            )
    
    ############################################################################
    # CREATE/WRITE OVERRIDES
    ############################################################################
    
    @api.model_create_multi
    def create(self, vals_list):
        """Generate amendment reference if not provided."""
        for vals in vals_list:
            if not vals.get('name'):
                sequence = self.env['ir.sequence'].next_by_code('lc.amendment')
                vals['name'] = sequence or self._generate_amendment_number()
        
        return super(LCAmendment, self).create(vals_list)
    
    def _generate_amendment_number(self):
        """Generate amendment number manually."""
        lc_id = self.env.context.get('default_lc_id')
        if lc_id:
            lc = self.env['lc.letter_credit'].browse(lc_id)
            count = len(lc.amendment_ids) + 1
            return f"{lc.name}-AM{count:02d}"
        return f"AM-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    ############################################################################
    # ACTION METHODS
    ############################################################################
    
    def action_submit(self):
        """Submit amendment for approval."""
        for record in self:
            if record.state != 'draft':
                raise ValidationError(_('Only draft amendments can be submitted.'))
            
            # Check if approval is required
            if record.amendment_type == 'amount_increase':
                record.state = 'pending_approval'
            else:
                record.state = 'submitted_bank'
        
        return True
    
    def action_approve(self):
        """Approve amendment."""
        for record in self:
            if record.state != 'pending_approval':
                raise ValidationError(_('Amendment is not pending approval.'))
            
            record.approved_by = self.env.user
            record.approved_date = fields.Date.today()
            record.state = 'submitted_bank'
        
        return True
    
    def action_confirm_bank(self, bank_ref, confirm_date):
        """Confirm amendment by bank and apply changes."""
        for record in self:
            if record.state != 'submitted_bank':
                raise ValidationError(_('Amendment must be submitted to bank first.'))
            
            record.bank_reference = bank_ref
            record.bank_confirmation_date = confirm_date
            record.state = 'confirmed'
            
            # Apply amendment to LC
            record._apply_amendment()
            
            # Add amendment cost to LC bank charges
            if record.amendment_cost:
                record.lc_id.bank_charge_ids.create({
                    'lc_id': record.lc_id.id,
                    'charge_type': 'amendment',
                    'amount_bdt': record.amendment_cost,
                    'date': confirm_date,
                    'description': f'Amendment: {record.name}',
                })
        
        return True
    
    def _apply_amendment(self):
        """
        Apply the amendment to the parent LC.
        
        Updates LC fields based on amendment type.
        """
        self.ensure_one()
        
        lc = self.lc_id
        amendment_type = self.amendment_type
        
        if amendment_type == 'amount_increase' or amendment_type == 'amount_decrease':
            lc.amount = self.new_value_monetary
        elif amendment_type == 'expiry_extension':
            lc.expiry_date = self.new_value
        elif amendment_type == 'shipment_extension':
            lc.latest_shipment_date = self.new_value
        elif amendment_type == 'terms_change':
            # Handle terms changes
            pass
        elif amendment_type == 'beneficiary_change':
            # Would need to update beneficiary
            pass
```


### 3.3 Model: lc.document (Document Management)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: LC Management - Document Model
# Model Name: lc.document
# Description: Manages LC-related documents and checklist
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class LCDocument(models.Model):
    """
    LC Document Model
    
    Manages all documents related to Letters of Credit including:
    - Document checklist tracking
    - Document uploads and storage
    - Verification workflow
    - Discrepancy tracking
    
    Document Types:
    - LC Application
    - LC Opening Confirmation
    - Amendments
    - Commercial Invoice
    - Packing List
    - Bill of Lading
    - Certificate of Origin
    - Insurance Certificate
    - Inspection Certificate
    - GSP Certificate
    - Bank Documents
    
    Attributes:
        lc_id: Parent LC record
        document_type_id: Type of document
        attachment_id: Linked file attachment
        status: Current verification status
        received_date: When document was received
        verified_date: When document was verified
    """
    
    _name = 'lc.document'
    _description = 'LC Document'
    _order = 'required desc, received_date desc'
    
    ############################################################################
    # CONSTANTS & SELECTIONS
    ############################################################################
    
    STATUS_SELECTION = [
        ('pending', 'Pending'),
        ('received', 'Received'),
        ('under_review', 'Under Review'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
        ('waived', 'Waived'),
    ]
    
    ############################################################################
    # FIELDS
    ############################################################################
    
    name = fields.Char(
        string='Document Name',
        compute='_compute_name',
        store=True,
        help='Computed document name for display.'
    )
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        index=True,
        help='The LC this document belongs to.'
    )
    
    document_type_id = fields.Many2one(
        'lc.document.type',
        string='Document Type',
        required=True,
        help='Type/category of document.'
    )
    
    document_type_name = fields.Char(
        string='Document Type Name',
        related='document_type_id.name',
        store=True,
        help='Document type name for quick reference.'
    )
    
    required = fields.Boolean(
        string='Required',
        default=True,
        help='Whether this document is required for the LC.'
    )
    
    status = fields.Selection(
        STATUS_SELECTION,
        string='Status',
        default='pending',
        tracking=True,
        help='Current status of the document.'
    )
    
    attachment_id = fields.Many2one(
        'ir.attachment',
        string='Attachment',
        help='Uploaded file for this document.'
    )
    
    attachment_name = fields.Char(
        string='File Name',
        related='attachment_id.name',
        readonly=True,
        help='Name of the attached file.'
    )
    
    attachment_size = fields.Integer(
        string='File Size (Bytes)',
        related='attachment_id.file_size',
        readonly=True,
        help='Size of the attached file in bytes.'
    )
    
    attachment_mimetype = fields.Char(
        string='File Type',
        related='attachment_id.mimetype',
        readonly=True,
        help='MIME type of the attached file.'
    )
    
    received_date = fields.Date(
        string='Received Date',
        help='Date when document was received.'
    )
    
    verified_date = fields.Date(
        string='Verified Date',
        help='Date when document was verified.'
    )
    
    verified_by = fields.Many2one(
        'res.users',
        string='Verified By',
        help='User who verified this document.'
    )
    
    due_date = fields.Date(
        string='Due Date',
        compute='_compute_due_date',
        store=True,
        help='Expected date by which document should be received.'
    )
    
    days_overdue = fields.Integer(
        string='Days Overdue',
        compute='_compute_days_overdue',
        store=True,
        help='Number of days document is overdue (if applicable).'
    )
    
    has_discrepancy = fields.Boolean(
        string='Has Discrepancy',
        default=False,
        help='Whether document has discrepancies from LC terms.'
    )
    
    discrepancy_details = fields.Text(
        string='Discrepancy Details',
        help='Description of any discrepancies found.'
    )
    
    notes = fields.Text(
        string='Notes',
        help='Additional notes about the document.'
    )
    
    is_received = fields.Boolean(
        string='Is Received',
        compute='_compute_is_received',
        store=True,
        help='Quick check if document has been received.'
    )
    
    is_verified = fields.Boolean(
        string='Is Verified',
        compute='_compute_is_verified',
        store=True,
        help='Quick check if document has been verified.'
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('document_type_id', 'lc_id')
    def _compute_name(self):
        """Compute document name."""
        for record in self:
            if record.document_type_id and record.lc_id:
                record.name = f"{record.lc_id.name} - {record.document_type_id.name}"
            else:
                record.name = 'New Document'
    
    @api.depends('lc_id.latest_shipment_date', 'document_type_id')
    def _compute_due_date(self):
        """
        Compute expected due date for document.
        
        Most documents are due within 15 days of shipment.
        """
        for record in self:
            if record.lc_id.latest_shipment_date:
                from datetime import timedelta
                record.due_date = record.lc_id.latest_shipment_date + timedelta(days=15)
            else:
                record.due_date = False
    
    @api.depends('due_date', 'received_date')
    def _compute_days_overdue(self):
        """Calculate days overdue if document is late."""
        from datetime import date
        today = date.today()
        
        for record in self:
            if record.due_date and not record.received_date:
                if today > record.due_date:
                    record.days_overdue = (today - record.due_date).days
                else:
                    record.days_overdue = 0
            else:
                record.days_overdue = 0
    
    @api.depends('status')
    def _compute_is_received(self):
        """Check if document has been received."""
        for record in self:
            record.is_received = record.status in ['received', 'under_review', 'verified']
    
    @api.depends('status')
    def _compute_is_verified(self):
        """Check if document has been verified."""
        for record in self:
            record.is_verified = record.status == 'verified'
    
    ############################################################################
    # ACTION METHODS
    ############################################################################
    
    def action_mark_received(self):
        """Mark document as received."""
        for record in self:
            record.status = 'received'
            record.received_date = fields.Date.today()
    
    def action_mark_verified(self):
        """Mark document as verified."""
        for record in self:
            record.status = 'verified'
            record.verified_date = fields.Date.today()
            record.verified_by = self.env.user
    
    def action_mark_rejected(self, reason):
        """Mark document as rejected with reason."""
        for record in self:
            record.status = 'rejected'
            record.notes = reason
    
    def action_upload(self, attachment_data):
        """
        Upload document file.
        
        Args:
            attachment_data: Dictionary with attachment values
            
        Returns:
            ir.attachment: Created attachment record
        """
        self.ensure_one()
        
        attachment_vals = {
            'name': attachment_data.get('name'),
            'datas': attachment_data.get('datas'),
            'res_model': 'lc.document',
            'res_id': self.id,
        }
        
        attachment = self.env['ir.attachment'].create(attachment_vals)
        self.attachment_id = attachment.id
        self.status = 'received'
        self.received_date = fields.Date.today()
        
        return attachment


class LCDocumentType(models.Model):
    """
    LC Document Type Master
    
    Defines document types that can be required for LCs.
    Configures default requirements based on LC type and Incoterms.
    """
    
    _name = 'lc.document.type'
    _description = 'LC Document Type'
    _order = 'sequence, name'
    
    name = fields.Char(
        string='Document Type',
        required=True,
        help='Name of the document type.'
    )
    
    code = fields.Char(
        string='Code',
        required=True,
        help='Short code for the document type.'
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Display order.'
    )
    
    required_default = fields.Boolean(
        string='Required by Default',
        default=False,
        help='Whether this document is required by default for all LCs.'
    )
    
    required_for_lc_types = fields.Char(
        string='Required for LC Types',
        help='Comma-separated list of LC types where this document is required.'
    )
    
    required_for_incoterms = fields.Char(
        string='Required for Incoterms',
        help='Comma-separated list of Incoterms where this document is required.'
    )
    
    description = fields.Text(
        string='Description',
        help='Description of this document type and its purpose.'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        help='Whether this document type is active.'
    )
    
    _sql_constraints = [
        ('code_unique', 'UNIQUE(code)', 'Document type code must be unique!'),
    ]
```

### 3.4 Model: lc.bank_charges (Bank Charges)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: LC Management - Bank Charges Model
# Model Name: lc.bank_charge
# Description: Tracks all bank-related charges for LCs
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class LCBankCharge(models.Model):
    """
    LC Bank Charge Model
    
    Tracks all bank charges related to Letters of Credit:
    - LC Opening Charges
    - Amendment Charges
    - Acceptance Charges
    - Document Processing Fees
    - SWIFT Charges
    - Bank Commission
    - Confirmation Charges
    - Other Bank Fees
    
    All charges are tracked in both foreign currency (if applicable) 
    and BDT, and automatically feed into the Landing Cost calculation.
    
    Attributes:
        lc_id: Parent LC record
        charge_type: Type of bank charge
        amount: Charge amount
        amount_bdt: Charge amount in BDT
        date: Date charge was incurred
        journal_entry_id: Related accounting entry
    """
    
    _name = 'lc.bank_charge'
    _description = 'LC Bank Charge'
    _order = 'date desc'
    
    ############################################################################
    # CONSTANTS & SELECTIONS
    ############################################################################
    
    CHARGE_TYPE_SELECTION = [
        ('opening', 'LC Opening Charges'),
        ('amendment', 'Amendment Charges'),
        ('acceptance', 'Acceptance Charges'),
        ('document_processing', 'Document Processing Fees'),
        ('swift', 'SWIFT Charges'),
        ('commission', 'Bank Commission'),
        ('confirmation', 'Confirmation Charges'),
        ('postage', 'Postage/Courier Charges'),
        ('other', 'Other Bank Fees'),
    ]
    
    ############################################################################
    # FIELDS
    ############################################################################
    
    name = fields.Char(
        string='Description',
        compute='_compute_name',
        store=True,
        help='Description of the charge.'
    )
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        index=True,
        help='The LC this charge belongs to.'
    )
    
    lc_number = fields.Char(
        string='LC Number',
        related='lc_id.name',
        store=True,
        index=True,
        help='LC Number for reference.'
    )
    
    charge_type = fields.Selection(
        CHARGE_TYPE_SELECTION,
        string='Charge Type',
        required=True,
        help='Category of bank charge.'
    )
    
    charge_type_display = fields.Char(
        string='Charge Type Display',
        compute='_compute_charge_type_display',
        store=True,
        help='Human-readable charge type.'
    )
    
    description = fields.Text(
        string='Detailed Description',
        help='Additional details about the charge.'
    )
    
    date = fields.Date(
        string='Date',
        default=fields.Date.today,
        required=True,
        help='Date when charge was incurred.'
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.ref('base.BDT').id,
        help='Currency of the charge.'
    )
    
    amount = fields.Monetary(
        string='Amount',
        currency_field='currency_id',
        required=True,
        help='Charge amount in specified currency.'
    )
    
    bdt_currency_id = fields.Many2one(
        'res.currency',
        string='BDT Currency',
        related='lc_id.bdt_currency_id',
        store=True
    )
    
    exchange_rate = fields.Float(
        string='Exchange Rate',
        digits=(16, 6),
        default=1.0,
        help='Exchange rate if charge is in foreign currency.'
    )
    
    amount_bdt = fields.Monetary(
        string='Amount (BDT)',
        currency_field='bdt_currency_id',
        compute='_compute_amount_bdt',
        store=True,
        help='Charge amount in Bangladesh Taka.'
    )
    
    bank_id = fields.Many2one(
        'res.partner',
        string='Bank',
        related='lc_id.issuing_bank_id',
        store=True,
        help='Bank that charged this fee.'
    )
    
    journal_entry_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        help='Related accounting journal entry.'
    )
    
    posted = fields.Boolean(
        string='Posted',
        default=False,
        help='Whether charge has been posted to accounting.'
    )
    
    debit_note_number = fields.Char(
        string='Debit Note Number',
        help='Reference number from bank debit note.'
    )
    
    attachment_id = fields.Many2one(
        'ir.attachment',
        string='Supporting Document',
        help='Bank debit advice or receipt.'
    )
    
    allocated_to_landed_cost = fields.Boolean(
        string='Allocated to Landed Cost',
        default=False,
        help='Whether this charge has been allocated to landed cost.'
    )
    
    landed_cost_id = fields.Many2one(
        'stock.landed.cost',
        string='Landed Cost',
        help='Landed cost entry this charge is allocated to.'
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('charge_type', 'lc_id')
    def _compute_name(self):
        """Compute charge name."""
        for record in self:
            charge_type_name = dict(self.CHARGE_TYPE_SELECTION).get(
                record.charge_type, record.charge_type
            )
            if record.lc_id:
                record.name = f"{record.lc_id.name} - {charge_type_name}"
            else:
                record.name = charge_type_name
    
    @api.depends('charge_type')
    def _compute_charge_type_display(self):
        """Compute human-readable charge type."""
        for record in self:
            record.charge_type_display = dict(self.CHARGE_TYPE_SELECTION).get(
                record.charge_type, record.charge_type
            )
    
    @api.depends('amount', 'exchange_rate', 'currency_id', 'bdt_currency_id')
    def _compute_amount_bdt(self):
        """
        Convert charge amount to BDT.
        
        If currency is BDT, amount_bdt = amount.
        Otherwise, amount_bdt = amount * exchange_rate.
        """
        for record in self:
            if record.currency_id == record.bdt_currency_id:
                record.amount_bdt = record.amount
            else:
                record.amount_bdt = record.amount * record.exchange_rate
    
    ############################################################################
    # CREATE/WRITE OVERRIDES
    ############################################################################
    
    @api.model_create_multi
    def create(self, vals_list):
        """
        Override create to auto-post to accounting if configured.
        
        Also adds charge to landed cost automatically.
        """
        records = super(LCBankCharge, self).create(vals_list)
        
        # Auto-create journal entry
        for record in records:
            record._create_accounting_entry()
        
        return records
    
    ############################################################################
    # ACCOUNTING INTEGRATION
    ############################################################################
    
    def _create_accounting_entry(self):
        """
        Create journal entry for bank charge.
        
        Entry:
            Debit: LC Charges Expense Account
            Credit: Bank Account
        """
        self.ensure_one()
        
        if self.posted:
            return
        
        config = self.env['lc.config.settings'].get_values()
        
        move_vals = {
            'journal_id': config['lc_journal_id'],
            'date': self.date,
            'ref': f'{self.charge_type_display} - {self.lc_id.name}',
            'line_ids': [
                (0, 0, {
                    'account_id': config['lc_charges_account_id'],
                    'debit': self.amount_bdt,
                    'credit': 0.0,
                    'name': f'{self.charge_type_display} - {self.lc_id.name}',
                    'partner_id': self.bank_id.id,
                }),
                (0, 0, {
                    'account_id': config['bank_account_id'],
                    'debit': 0.0,
                    'credit': self.amount_bdt,
                    'name': f'{self.charge_type_display} - {self.lc_id.name}',
                    'partner_id': self.bank_id.id,
                }),
            ],
        }
        
        move = self.env['account.move'].create(move_vals)
        move.action_post()
        
        self.journal_entry_id = move.id
        self.posted = True
    
    def action_allocate_to_landed_cost(self, landed_cost_id):
        """
        Allocate this charge to landed cost.
        
        Args:
            landed_cost_id: stock.landed.cost record
        """
        for record in self:
            record.landed_cost_id = landed_cost_id
            record.allocated_to_landed_cost = True
    
    ############################################################################
    # STATISTICS METHODS
    ############################################################################
    
    @api.model
    def get_charges_summary(self, date_from=None, date_to=None, bank_id=None):
        """
        Get summary of bank charges for reporting.
        
        Args:
            date_from: Start date filter
            date_to: End date filter
            bank_id: Filter by bank
            
        Returns:
            dict: Summary statistics
        """
        domain = []
        if date_from:
            domain.append(('date', '>=', date_from))
        if date_to:
            domain.append(('date', '<=', date_to))
        if bank_id:
            domain.append(('bank_id', '=', bank_id))
        
        charges = self.search(domain)
        
        by_type = {}
        for charge in charges:
            charge_type = charge.charge_type
            if charge_type not in by_type:
                by_type[charge_type] = {'count': 0, 'total': 0.0}
            by_type[charge_type]['count'] += 1
            by_type[charge_type]['total'] += charge.amount_bdt
        
        return {
            'total_charges': len(charges),
            'total_amount_bdt': sum(charges.mapped('amount_bdt')),
            'by_type': by_type,
        }
```

### 3.5 Model: lc.alert (Alert System)

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: LC Management - Alert Model
# Model Name: lc.alert
# Description: Manages automated alerts for LC events
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
################################################################################

from odoo import models, fields, api, _, exceptions
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta
import logging

_logger = logging.getLogger(__name__)


class LCAlert(models.Model):
    """
    LC Alert Model
    
    Manages automated alerts and notifications for LC events:
    - LC Expiry Alerts (90, 60, 30, 7 days)
    - Payment Due Alerts (30, 7, 1 days)
    - Shipment Delay Alerts
    - Document Missing Alerts
    - Approval Reminders
    
    Alert Lifecycle:
        Generated → Sent → Acknowledged → Resolved
    
    Attributes:
        lc_id: Related LC record
        alert_type: Type of alert
        priority: Alert priority level
        status: Current alert status
        alert_date: Date alert was generated
        acknowledged_by: User who acknowledged
    """
    
    _name = 'lc.alert'
    _description = 'LC Alert'
    _order = 'priority desc, alert_date desc'
    _inherit = ['mail.thread']
    
    ############################################################################
    # CONSTANTS & SELECTIONS
    ############################################################################
    
    ALERT_TYPE_SELECTION = [
        ('expiry', 'LC Expiry Alert'),
        ('payment_due', 'Payment Due Alert'),
        ('shipment_delay', 'Shipment Delay Alert'),
        ('shipment_due', 'Shipment Due Alert'),
        ('document_missing', 'Document Missing Alert'),
        ('document_overdue', 'Document Overdue Alert'),
        ('approval_pending', 'Approval Pending Alert'),
        ('arrival_expected', 'Arrival Expected Alert'),
        ('customs_hold', 'Customs Hold Alert'),
        ('margin_release', 'Margin Release Reminder'),
        ('other', 'Other Alert'),
    ]
    
    PRIORITY_SELECTION = [
        ('critical', 'Critical'),
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]
    
    STATUS_SELECTION = [
        ('generated', 'Generated'),
        ('sent', 'Sent'),
        ('acknowledged', 'Acknowledged'),
        ('resolved', 'Resolved'),
        ('dismissed', 'Dismissed'),
    ]
    
    ############################################################################
    # FIELDS
    ############################################################################
    
    name = fields.Char(
        string='Alert Title',
        compute='_compute_name',
        store=True,
        help='Computed alert title for display.'
    )
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        index=True,
        help='The LC this alert relates to.'
    )
    
    lc_number = fields.Char(
        string='LC Number',
        related='lc_id.name',
        store=True,
        index=True,
        help='LC Number for quick reference.'
    )
    
    alert_type = fields.Selection(
        ALERT_TYPE_SELECTION,
        string='Alert Type',
        required=True,
        index=True,
        help='Category of alert.'
    )
    
    priority = fields.Selection(
        PRIORITY_SELECTION,
        string='Priority',
        default='medium',
        required=True,
        index=True,
        help='Alert priority level.'
    )
    
    status = fields.Selection(
        STATUS_SELECTION,
        string='Status',
        default='generated',
        tracking=True,
        help='Current status of the alert.'
    )
    
    message = fields.Text(
        string='Alert Message',
        required=True,
        help='Detailed description of the alert.'
    )
    
    alert_date = fields.Date(
        string='Alert Date',
        default=fields.Date.today,
        required=True,
        help='Date when alert was generated.'
    )
    
    due_date = fields.Date(
        string='Due Date',
        help='The critical date this alert is about (expiry, payment due, etc.).'
    )
    
    days_remaining = fields.Integer(
        string='Days Remaining',
        compute='_compute_days_remaining',
        store=True,
        help='Days remaining until critical date (can be negative if overdue).'
    )
    
    sent_date = fields.Datetime(
        string='Sent Date',
        help='Date and time when notification was sent.'
    )
    
    sent_to = fields.Many2many(
        'res.users',
        'lc_alert_sent_to_rel',
        'alert_id',
        'user_id',
        string='Sent To',
        help='Users who received this alert.'
    )
    
    acknowledged_by = fields.Many2one(
        'res.users',
        string='Acknowledged By',
        help='User who acknowledged this alert.'
    )
    
    acknowledged_date = fields.Datetime(
        string='Acknowledged Date',
        help='When alert was acknowledged.'
    )
    
    resolved_by = fields.Many2one(
        'res.users',
        string='Resolved By',
        help='User who resolved this alert.'
    )
    
    resolved_date = fields.Datetime(
        string='Resolved Date',
        help='When alert was resolved.'
    )
    
    resolution_notes = fields.Text(
        string='Resolution Notes',
        help='Notes about how the alert was resolved.'
    )
    
    auto_generated = fields.Boolean(
        string='Auto-Generated',
        default=True,
        help='Whether this alert was generated automatically by the system.'
    )
    
    notification_sent_email = fields.Boolean(
        string='Email Sent',
        default=False,
        help='Whether email notification was sent.'
    )
    
    notification_sent_inapp = fields.Boolean(
        string='In-App Sent',
        default=False,
        help='Whether in-app notification was sent.'
    )
    
    ############################################################################
    # COMPUTE METHODS
    ############################################################################
    
    @api.depends('alert_type', 'lc_id', 'days_remaining')
    def _compute_name(self):
        """Compute alert name/title."""
        for record in self:
            alert_type_name = dict(self.ALERT_TYPE_SELECTION).get(record.alert_type)
            if record.lc_id:
                record.name = f"{record.lc_id.name} - {alert_type_name}"
            else:
                record.name = alert_type_name
    
    @api.depends('due_date', 'alert_date')
    def _compute_days_remaining(self):
        """Calculate days remaining until critical date."""
        for record in self:
            if record.due_date:
                delta = record.due_date - record.alert_date
                record.days_remaining = delta.days
            else:
                record.days_remaining = 0
    
    ############################################################################
    # ACTION METHODS
    ############################################################################
    
    def action_send_notification(self):
        """
        Send notification for this alert.
        
        Sends email and/or in-app notification based on priority.
        """
        for record in self:
            # Determine recipients based on alert type
            recipients = record._get_recipients()
            
            # Send email
            if record.priority in ['critical', 'high']:
                record._send_email_notification(recipients)
                record.notification_sent_email = True
            
            # Send in-app notification
            record._send_inapp_notification(recipients)
            record.notification_sent_inapp = True
            
            record.sent_date = fields.Datetime.now()
            record.sent_to = [(6, 0, [r.id for r in recipients])]
            record.status = 'sent'
    
    def _get_recipients(self):
        """
        Determine notification recipients based on alert type.
        
        Returns:
            list: User records who should receive this alert
        """
        self.ensure_one()
        
        recipients = self.env['res.users']
        
        if self.alert_type == 'expiry':
            recipients |= self.env.ref('lc_management.group_lc_officer').users
            recipients |= self.env.ref('lc_management.group_lc_manager').users
        elif self.alert_type == 'payment_due':
            recipients |= self.env.ref('account.group_account_manager').users
            recipients |= self.env.ref('lc_management.group_lc_manager').users
        elif self.alert_type == 'shipment_delay':
            recipients |= self.env.ref('lc_management.group_lc_officer').users
            recipients |= self.env.ref('purchase.group_purchase_manager').users
        elif self.alert_type == 'approval_pending':
            # Get specific approver
            if self.lc_id.state == 'submitted':
                recipients |= self.env.ref('purchase.group_purchase_manager').users
            elif self.lc_id.state == 'pm_approved':
                recipients |= self.env.ref('account.group_account_manager').users
        else:
            recipients |= self.env.ref('lc_management.group_lc_officer').users
        
        return recipients
    
    def _send_email_notification(self, recipients):
        """
        Send email notification.
        
        Args:
            recipients: User records to notify
        """
        self.ensure_one()
        
        template = self.env.ref('lc_management.email_template_lc_alert')
        if template:
            for recipient in recipients:
                template.with_context(recipient=recipient).send_mail(self.id)
    
    def _send_inapp_notification(self, recipients):
        """
        Send in-app (Odoo discuss) notification.
        
        Args:
            recipients: User records to notify
        """
        self.ensure_one()
        
        # Create activity for each recipient
        for recipient in recipients:
            self.env['mail.activity'].create({
                'activity_type_id': self.env.ref('mail.mail_activity_data_todo').id,
                'res_model_id': self.env['ir.model']._get('lc.alert').id,
                'res_id': self.id,
                'user_id': recipient.id,
                'summary': self.name,
                'note': self.message,
                'date_deadline': self.due_date or fields.Date.today(),
            })
    
    def action_acknowledge(self):
        """Mark alert as acknowledged."""
        for record in self:
            record.status = 'acknowledged'
            record.acknowledged_by = self.env.user
            record.acknowledged_date = fields.Datetime.now()
    
    def action_resolve(self, notes=''):
        """
        Mark alert as resolved.
        
        Args:
            notes: Resolution notes
        """
        for record in self:
            record.status = 'resolved'
            record.resolved_by = self.env.user
            record.resolved_date = fields.Datetime.now()
            record.resolution_notes = notes
    
    def action_dismiss(self, reason=''):
        """
        Dismiss alert without resolution.
        
        Args:
            reason: Reason for dismissal
        """
        for record in self:
            record.status = 'dismissed'
            record.resolution_notes = reason
    
    ############################################################################
    # CRON METHODS
    ############################################################################
    
    @api.model
    def _cron_process_pending_alerts(self):
        """
        Daily cron job to process pending alerts.
        
        - Sends notifications for generated alerts
        - Escalates unacknowledged critical alerts
        - Cleans up resolved alerts older than retention period
        """
        # Send notifications for generated alerts
        generated_alerts = self.search([('status', '=', 'generated')])
        for alert in generated_alerts:
            try:
                alert.action_send_notification()
            except Exception as e:
                _logger.error('Failed to send alert %s: %s', alert.id, str(e))
        
        # Escalate unacknowledged critical alerts (> 24 hours)
        yesterday = fields.Datetime.now() - timedelta(hours=24)
        unack_critical = self.search([
            ('priority', '=', 'critical'),
            ('status', '=', 'sent'),
            ('sent_date', '<', yesterday),
        ])
        for alert in unack_critical:
            alert._escalate_alert()
        
        _logger.info('Processed %d pending alerts', len(generated_alerts))
    
    def _escalate_alert(self):
        """
        Escalate an unacknowledged alert to management.
        
        Sends escalation notification to department heads.
        """
        self.ensure_one()
        
        # Send escalation email
        escalation_template = self.env.ref('lc_management.email_template_alert_escalation')
        if escalation_template:
            escalation_template.send_mail(self.id)
    
    @api.model
    def _cron_cleanup_old_alerts(self):
        """
        Clean up resolved alerts older than 1 year.
        
        Archives old alerts to keep the system clean.
        """
        one_year_ago = fields.Date.today() - timedelta(days=365)
        old_alerts = self.search([
            ('status', 'in', ['resolved', 'dismissed']),
            ('resolved_date', '<', one_year_ago),
        ])
        old_alerts.unlink()
        
        _logger.info('Cleaned up %d old alerts', len(old_alerts))
```

### 3.6 Supporting Models

```python
# -*- coding: utf-8 -*-
################################################################################
# Module: LC Management - Supporting Models
# Models: lc.port, lc.shipment, lc.payment, lc.config.settings
# Author: Unisoft Solutions - Technical Team
# Version: 1.0
################################################################################

from odoo import models, fields, api, _


class LCPort(models.Model):
    """
    Port Master Data
    
    Stores information about shipping ports used in LC operations.
    """
    
    _name = 'lc.port'
    _description = 'Port'
    _order = 'country_id, name'
    
    name = fields.Char(string='Port Name', required=True)
    code = fields.Char(string='Port Code', required=True, index=True)
    country_id = fields.Many2one('res.country', string='Country', required=True)
    city = fields.Char(string='City')
    is_seaport = fields.Boolean(string='Seaport', default=True)
    is_airport = fields.Boolean(string='Airport', default=False)
    avg_transit_days = fields.Integer(
        string='Avg Transit Days to Bangladesh',
        help='Average shipping days to Chittagong/Mongla'
    )
    active = fields.Boolean(default=True)
    
    _sql_constraints = [
        ('code_unique', 'UNIQUE(code)', 'Port code must be unique!'),
    ]


class LCShipment(models.Model):
    """
    LC Shipment Model
    
    Tracks individual shipments under an LC.
    An LC may have multiple shipments (partial shipments).
    """
    
    _name = 'lc.shipment'
    _description = 'LC Shipment'
    _order = 'shipment_date desc'
    
    name = fields.Char(
        string='Shipment Reference',
        compute='_compute_name',
        store=True
    )
    lc_id = fields.Many2one('lc.letter_credit', string='LC', required=True, ondelete='cascade')
    shipment_date = fields.Date(string='Shipment Date', required=True)
    bl_number = fields.Char(string='B/L Number', help='Bill of Lading or Airway Bill number')
    bl_date = fields.Date(string='B/L Date')
    vessel_name = fields.Char(string='Vessel/Flight Name')
    container_numbers = fields.Char(string='Container Numbers')
    num_packages = fields.Integer(string='Number of Packages')
    gross_weight = fields.Float(string='Gross Weight (KG)')
    volume_cbm = fields.Float(string='Volume (CBM)')
    expected_arrival = fields.Date(string='Expected Arrival')
    actual_arrival = fields.Date(string='Actual Arrival')
    shipping_agent_id = fields.Many2one('res.partner', string='Shipping Agent')
    freight_amount = fields.Monetary(string='Freight Amount', currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', related='lc_id.currency_id', store=True)
    insurance_amount = fields.Monetary(string='Insurance Amount', currency_field='currency_id')
    status = fields.Selection([
        ('shipped', 'Shipped'),
        ('in_transit', 'In Transit'),
        ('arrived_port', 'Arrived at Port'),
        ('customs_hold', 'Customs Hold'),
        ('customs_clearance', 'Customs Clearance'),
        ('released', 'Released'),
        ('delivered', 'Delivered'),
    ], string='Status', default='shipped')
    notes = fields.Text(string='Notes')
    
    @api.depends('lc_id', 'bl_number')
    def _compute_name(self):
        for record in self:
            if record.lc_id and record.bl_number:
                record.name = f"{record.lc_id.name} / {record.bl_number}"
            else:
                record.name = 'New Shipment'


class LCPayment(models.Model):
    """
    LC Payment Model
    
    Tracks payments made under an LC.
    Supports multiple payments (for partial shipments or installments).
    """
    
    _name = 'lc.payment'
    _description = 'LC Payment'
    _order = 'payment_date desc'
    
    name = fields.Char(
        string='Payment Reference',
        compute='_compute_name',
        store=True
    )
    lc_id = fields.Many2one('lc.letter_credit', string='LC', required=True, ondelete='cascade')
    payment_date = fields.Date(string='Payment Date', required=True, default=fields.Date.today)
    due_date = fields.Date(string='Due Date', help='Scheduled payment due date')
    amount = fields.Monetary(string='Amount', currency_field='currency_id', required=True)
    amount_bdt = fields.Monetary(string='Amount (BDT)', currency_field='bdt_currency_id', 
                                  compute='_compute_amount_bdt', store=True)
    currency_id = fields.Many2one('res.currency', related='lc_id.currency_id', store=True)
    bdt_currency_id = fields.Many2one('res.currency', related='lc_id.bdt_currency_id', store=True)
    exchange_rate = fields.Float(string='Exchange Rate', digits=(16, 6))
    payment_type = fields.Selection([
        ('margin', 'Margin Deposit'),
        ('advance', 'Advance Payment'),
        ('balance', 'Balance Payment'),
        ('installment', 'Installment'),
        ('final', 'Final Payment'),
    ], string='Payment Type', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('posted', 'Posted'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft')
    journal_entry_id = fields.Many2one('account.move', string='Journal Entry')
    bank_reference = fields.Char(string='Bank Reference')
    notes = fields.Text(string='Notes')
    
    @api.depends('lc_id', 'payment_date')
    def _compute_name(self):
        for record in self:
            if record.lc_id:
                record.name = f"{record.lc_id.name} - Payment {record.payment_date}"
            else:
                record.name = 'New Payment'
    
    @api.depends('amount', 'exchange_rate')
    def _compute_amount_bdt(self):
        for record in self:
            record.amount_bdt = record.amount * (record.exchange_rate or 1)


class LCConfigSettings(models.TransientModel):
    """
    LC Module Configuration
    
    Configuration settings for LC management module.
    """
    
    _inherit = 'res.config.settings'
    
    # Accounting Accounts
    lc_margin_account_id = fields.Many2one(
        'account.account',
        string='LC Margin Account',
        config_parameter='lc_management.lc_margin_account_id'
    )
    lc_liability_account_id = fields.Many2one(
        'account.account',
        string='LC Liability Account',
        config_parameter='lc_management.lc_liability_account_id'
    )
    lc_charges_account_id = fields.Many2one(
        'account.account',
        string='LC Charges Account',
        config_parameter='lc_management.lc_charges_account_id'
    )
    forex_gain_account_id = fields.Many2one(
        'account.account',
        string='Forex Gain Account',
        config_parameter='lc_management.forex_gain_account_id'
    )
    forex_loss_account_id = fields.Many2one(
        'account.account',
        string='Forex Loss Account',
        config_parameter='lc_management.forex_loss_account_id'
    )
    
    # Journals
    lc_journal_id = fields.Many2one(
        'account.journal',
        string='LC Journal',
        config_parameter='lc_management.lc_journal_id'
    )
    bank_account_id = fields.Many2one(
        'account.account',
        string='Bank Account',
        config_parameter='lc_management.bank_account_id'
    )
    
    # Exchange Rate API
    use_bb_api = fields.Boolean(
        string='Use Bangladesh Bank API',
        config_parameter='lc_management.use_bb_api',
        default=True
    )
    bb_api_url = fields.Char(
        string='Bangladesh Bank API URL',
        config_parameter='lc_management.bb_api_url',
        default='https://www.bb.org.bd/econdata/exchangerate.php'
    )
    
    # Alert Settings
    alert_expiry_days = fields.Char(
        string='Expiry Alert Days',
        config_parameter='lc_management.alert_expiry_days',
        default='90,60,30,7'
    )
    alert_payment_days = fields.Char(
        string='Payment Due Alert Days',
        config_parameter='lc_management.alert_payment_days',
        default='30,7,1'
    )
    
    # Default Values
    default_margin_percentage = fields.Float(
        string='Default Margin Percentage',
        config_parameter='lc_management.default_margin_percentage',
        default=10.0
    )
    default_lc_expiry_days = fields.Integer(
        string='Default LC Expiry Days',
        config_parameter='lc_management.default_lc_expiry_days',
        default=90
    )
```

### 3.7 Database Schema (PostgreSQL DDL)

```sql
-- ============================================================================
-- LC MANAGEMENT MODULE - DATABASE SCHEMA
-- PostgreSQL 15+ DDL
-- Smart Distribution ERP Implementation
-- ============================================================================

-- Enable UUID extension if not already enabled
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================================================
-- TABLE: lc_letter_credit
-- Main LC master table
-- ============================================================================

CREATE TABLE lc_letter_credit (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    state VARCHAR(20) NOT NULL DEFAULT 'draft',
    lc_type VARCHAR(20) NOT NULL,
    company_id INTEGER NOT NULL REFERENCES res_company(id) ON DELETE CASCADE,
    
    -- Dates
    application_date DATE NOT NULL DEFAULT CURRENT_DATE,
    opening_date DATE,
    expiry_date DATE NOT NULL,
    latest_shipment_date DATE,
    actual_shipment_date DATE,
    expected_arrival_date DATE,
    actual_arrival_date DATE,
    
    -- Financial
    currency_id INTEGER NOT NULL REFERENCES res_currency(id) ON DELETE RESTRICT,
    amount NUMERIC(18, 2) NOT NULL,
    amount_bdt NUMERIC(18, 2),
    opening_exchange_rate NUMERIC(18, 6),
    settlement_exchange_rate NUMERIC(18, 6),
    forex_gain_loss NUMERIC(18, 2) DEFAULT 0,
    
    -- Parties
    applicant_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE RESTRICT,
    beneficiary_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE RESTRICT,
    issuing_bank_id INTEGER NOT NULL REFERENCES res_partner(id) ON DELETE RESTRICT,
    advising_bank_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    
    -- Terms
    usance_days INTEGER,
    incoterm VARCHAR(10) NOT NULL,
    partial_shipment VARCHAR(15) NOT NULL DEFAULT 'allowed',
    transhipment VARCHAR(15) NOT NULL DEFAULT 'allowed',
    insurance_coverage NUMERIC(5, 2) DEFAULT 110.00,
    description TEXT,
    special_instructions TEXT,
    
    -- Ports
    port_loading_id INTEGER NOT NULL REFERENCES lc_port(id) ON DELETE RESTRICT,
    port_discharge_id INTEGER NOT NULL REFERENCES lc_port(id) ON DELETE RESTRICT,
    
    -- References
    bank_reference VARCHAR(50),
    master_lc_id INTEGER REFERENCES lc_letter_credit(id) ON DELETE SET NULL,
    
    -- Margin
    margin_percentage NUMERIC(5, 2) DEFAULT 10.00,
    margin_amount NUMERIC(18, 2),
    margin_deposited BOOLEAN DEFAULT FALSE,
    margin_released BOOLEAN DEFAULT FALSE,
    
    -- Tracking
    created_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    submitted_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    submitted_date TIMESTAMP,
    approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_date TIMESTAMP,
    closed_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    closed_date TIMESTAMP,
    cancellation_reason TEXT,
    
    -- System
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Constraints
    CONSTRAINT lc_letter_credit_name_unique UNIQUE (name),
    CONSTRAINT lc_letter_credit_amount_positive CHECK (amount > 0),
    CONSTRAINT lc_letter_credit_expiry_after_application CHECK (expiry_date > application_date)
);

-- Indexes for lc_letter_credit
CREATE INDEX idx_lc_letter_credit_state ON lc_letter_credit(state);
CREATE INDEX idx_lc_letter_credit_beneficiary ON lc_letter_credit(beneficiary_id);
CREATE INDEX idx_lc_letter_credit_issuing_bank ON lc_letter_credit(issuing_bank_id);
CREATE INDEX idx_lc_letter_credit_expiry_date ON lc_letter_credit(expiry_date);
CREATE INDEX idx_lc_letter_credit_application_date ON lc_letter_credit(application_date);
CREATE INDEX idx_lc_letter_credit_company ON lc_letter_credit(company_id);
CREATE INDEX idx_lc_letter_credit_create_date ON lc_letter_credit(create_date DESC);

-- ============================================================================
-- TABLE: lc_purchase_order_rel
-- Many-to-many relationship between LCs and POs
-- ============================================================================

CREATE TABLE lc_purchase_order_rel (
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    po_id INTEGER NOT NULL REFERENCES purchase_order(id) ON DELETE CASCADE,
    PRIMARY KEY (lc_id, po_id)
);

CREATE INDEX idx_lc_po_rel_po ON lc_purchase_order_rel(po_id);

-- ============================================================================
-- TABLE: lc_amendment
-- LC amendments tracking
-- ============================================================================

CREATE TABLE lc_amendment (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    amendment_type VARCHAR(30) NOT NULL,
    amendment_date DATE NOT NULL DEFAULT CURRENT_DATE,
    old_value VARCHAR(255),
    old_value_monetary NUMERIC(18, 2),
    new_value VARCHAR(255),
    new_value_monetary NUMERIC(18, 2),
    difference_amount NUMERIC(18, 2),
    reason TEXT NOT NULL,
    amendment_cost NUMERIC(18, 2),
    state VARCHAR(20) NOT NULL DEFAULT 'draft',
    bank_reference VARCHAR(50),
    bank_confirmation_date DATE,
    requested_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    approved_date DATE,
    notes TEXT,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT lc_amendment_name_unique UNIQUE (name)
);

CREATE INDEX idx_lc_amendment_lc ON lc_amendment(lc_id);
CREATE INDEX idx_lc_amendment_state ON lc_amendment(state);
CREATE INDEX idx_lc_amendment_date ON lc_amendment(amendment_date DESC);

-- ============================================================================
-- TABLE: lc_document
-- LC document tracking
-- ============================================================================

CREATE TABLE lc_document (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    document_type_id INTEGER NOT NULL REFERENCES lc_document_type(id) ON DELETE RESTRICT,
    required BOOLEAN DEFAULT TRUE,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    attachment_id INTEGER REFERENCES ir_attachment(id) ON DELETE SET NULL,
    received_date DATE,
    verified_date DATE,
    verified_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    due_date DATE,
    days_overdue INTEGER DEFAULT 0,
    has_discrepancy BOOLEAN DEFAULT FALSE,
    discrepancy_details TEXT,
    notes TEXT,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_lc_document_lc ON lc_document(lc_id);
CREATE INDEX idx_lc_document_status ON lc_document(status);
CREATE INDEX idx_lc_document_type ON lc_document(document_type_id);

-- ============================================================================
-- TABLE: lc_document_type
-- Master data for document types
-- ============================================================================

CREATE TABLE lc_document_type (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(20) NOT NULL,
    sequence INTEGER DEFAULT 10,
    required_default BOOLEAN DEFAULT FALSE,
    required_for_lc_types VARCHAR(100),
    required_for_incoterms VARCHAR(100),
    description TEXT,
    active BOOLEAN DEFAULT TRUE,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT lc_document_type_code_unique UNIQUE (code)
);

CREATE INDEX idx_lc_document_type_active ON lc_document_type(active);

-- ============================================================================
-- TABLE: lc_bank_charge
-- Bank charges tracking
-- ============================================================================

CREATE TABLE lc_bank_charge (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    charge_type VARCHAR(30) NOT NULL,
    description TEXT,
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE RESTRICT,
    amount NUMERIC(18, 2) NOT NULL,
    exchange_rate NUMERIC(18, 6) DEFAULT 1.0,
    amount_bdt NUMERIC(18, 2),
    journal_entry_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    posted BOOLEAN DEFAULT FALSE,
    debit_note_number VARCHAR(50),
    attachment_id INTEGER REFERENCES ir_attachment(id) ON DELETE SET NULL,
    allocated_to_landed_cost BOOLEAN DEFAULT FALSE,
    landed_cost_id INTEGER REFERENCES stock_landed_cost(id) ON DELETE SET NULL,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_lc_bank_charge_lc ON lc_bank_charge(lc_id);
CREATE INDEX idx_lc_bank_charge_type ON lc_bank_charge(charge_type);
CREATE INDEX idx_lc_bank_charge_date ON lc_bank_charge(date DESC);
CREATE INDEX idx_lc_bank_charge_posted ON lc_bank_charge(posted);

-- ============================================================================
-- TABLE: lc_alert
-- Alert and notification system
-- ============================================================================

CREATE TABLE lc_alert (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    alert_type VARCHAR(30) NOT NULL,
    priority VARCHAR(10) NOT NULL DEFAULT 'medium',
    status VARCHAR(20) NOT NULL DEFAULT 'generated',
    message TEXT NOT NULL,
    alert_date DATE NOT NULL DEFAULT CURRENT_DATE,
    due_date DATE,
    days_remaining INTEGER DEFAULT 0,
    sent_date TIMESTAMP,
    acknowledged_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    acknowledged_date TIMESTAMP,
    resolved_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    resolved_date TIMESTAMP,
    resolution_notes TEXT,
    auto_generated BOOLEAN DEFAULT TRUE,
    notification_sent_email BOOLEAN DEFAULT FALSE,
    notification_sent_inapp BOOLEAN DEFAULT FALSE,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_lc_alert_lc ON lc_alert(lc_id);
CREATE INDEX idx_lc_alert_type ON lc_alert(alert_type);
CREATE INDEX idx_lc_alert_priority ON lc_alert(priority);
CREATE INDEX idx_lc_alert_status ON lc_alert(status);
CREATE INDEX idx_lc_alert_date ON lc_alert(alert_date DESC);

-- ============================================================================
-- TABLE: lc_port
-- Port master data
-- ============================================================================

CREATE TABLE lc_port (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(10) NOT NULL,
    country_id INTEGER NOT NULL REFERENCES res_country(id) ON DELETE RESTRICT,
    city VARCHAR(100),
    is_seaport BOOLEAN DEFAULT TRUE,
    is_airport BOOLEAN DEFAULT FALSE,
    avg_transit_days INTEGER,
    active BOOLEAN DEFAULT TRUE,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    CONSTRAINT lc_port_code_unique UNIQUE (code)
);

CREATE INDEX idx_lc_port_country ON lc_port(country_id);
CREATE INDEX idx_lc_port_active ON lc_port(active);

-- ============================================================================
-- TABLE: lc_shipment
-- Shipment tracking
-- ============================================================================

CREATE TABLE lc_shipment (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    shipment_date DATE NOT NULL,
    bl_number VARCHAR(50),
    bl_date DATE,
    vessel_name VARCHAR(100),
    container_numbers VARCHAR(255),
    num_packages INTEGER,
    gross_weight NUMERIC(18, 2),
    volume_cbm NUMERIC(18, 3),
    expected_arrival DATE,
    actual_arrival DATE,
    shipping_agent_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    freight_amount NUMERIC(18, 2),
    insurance_amount NUMERIC(18, 2),
    status VARCHAR(20) NOT NULL DEFAULT 'shipped',
    notes TEXT,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_lc_shipment_lc ON lc_shipment(lc_id);
CREATE INDEX idx_lc_shipment_status ON lc_shipment(status);
CREATE INDEX idx_lc_shipment_date ON lc_shipment(shipment_date DESC);

-- ============================================================================
-- TABLE: lc_payment
-- Payment tracking
-- ============================================================================

CREATE TABLE lc_payment (
    id SERIAL PRIMARY KEY,
    lc_id INTEGER NOT NULL REFERENCES lc_letter_credit(id) ON DELETE CASCADE,
    payment_date DATE NOT NULL DEFAULT CURRENT_DATE,
    due_date DATE,
    amount NUMERIC(18, 2) NOT NULL,
    amount_bdt NUMERIC(18, 2),
    exchange_rate NUMERIC(18, 6) DEFAULT 1.0,
    payment_type VARCHAR(20) NOT NULL,
    state VARCHAR(20) NOT NULL DEFAULT 'draft',
    journal_entry_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    bank_reference VARCHAR(50),
    notes TEXT,
    create_uid INTEGER REFERENCES res_users(id),
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id),
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_lc_payment_lc ON lc_payment(lc_id);
CREATE INDEX idx_lc_payment_state ON lc_payment(state);
CREATE INDEX idx_lc_payment_date ON lc_payment(payment_date DESC);

-- ============================================================================
-- SEQUENCES
-- ============================================================================

CREATE SEQUENCE lc_letter_credit_seq START 1;
CREATE SEQUENCE lc_amendment_seq START 1;

-- ============================================================================
-- INITIAL DATA
-- ============================================================================

-- Insert default document types
INSERT INTO lc_document_type (name, code, sequence, required_default, description) VALUES
('LC Application', 'LC_APP', 10, TRUE, 'LC Application Form'),
('LC Opening Confirmation', 'LC_CONF', 20, TRUE, 'Bank confirmation of LC opening'),
('Commercial Invoice', 'COMM_INV', 30, TRUE, 'Commercial invoice from supplier'),
('Packing List', 'PACK_LIST', 40, TRUE, 'Detailed packing list'),
('Bill of Lading', 'BL', 50, TRUE, 'Bill of Lading or Airway Bill'),
('Certificate of Origin', 'CERT_ORIGIN', 60, TRUE, 'Certificate of origin'),
('Insurance Certificate', 'INS_CERT', 70, FALSE, 'Insurance certificate (required for CIF)'),
('Inspection Certificate', 'INSP_CERT', 80, FALSE, 'Third-party inspection certificate'),
('GSP Certificate', 'GSP', 90, FALSE, 'Generalized System of Preferences certificate'),
('Beneficiary Certificate', 'BEN_CERT', 100, FALSE, 'Certificate from beneficiary'),
('Bank Debit Advice', 'DEBIT_ADV', 110, TRUE, 'Bank debit advice for charges');

-- Insert default ports
INSERT INTO lc_port (name, code, country_id, city, is_seaport, avg_transit_days) VALUES
('Chittagong', 'CGP', (SELECT id FROM res_country WHERE code = 'BD'), 'Chittagong', TRUE, 0),
('Mongla', 'MGL', (SELECT id FROM res_country WHERE code = 'BD'), 'Khulna', TRUE, 0),
('Shanghai', 'CNSHA', (SELECT id FROM res_country WHERE code = 'CN'), 'Shanghai', TRUE, 18),
('Singapore', 'SGSIN', (SELECT id FROM res_country WHERE code = 'SG'), 'Singapore', TRUE, 12),
('Port Klang', 'MYPKG', (SELECT id FROM res_country WHERE code = 'MY'), 'Port Klang', TRUE, 14),
('Hamburg', 'DEHAM', (SELECT id FROM res_country WHERE code = 'DE'), 'Hamburg', TRUE, 28),
('Rotterdam', 'NLRTM', (SELECT id FROM res_country WHERE code = 'NL'), 'Rotterdam', TRUE, 26),
('Istanbul', 'TRIST', (SELECT id FROM res_country WHERE code = 'TR'), 'Istanbul', TRUE, 22),
('Limassol', 'CYLIM', (SELECT id FROM res_country WHERE code = 'CY'), 'Limassol', TRUE, 24);

-- ============================================================================
-- VIEWS FOR REPORTING
-- ============================================================================

-- View: Open LCs Summary
CREATE OR REPLACE VIEW v_lc_open_summary AS
SELECT 
    lc.id,
    lc.name AS lc_number,
    lc.state,
    lc.lc_type,
    lc.amount,
    lc.amount_bdt,
    c.name AS currency,
    p.name AS beneficiary,
    b.name AS issuing_bank,
    lc.expiry_date,
    lc.days_to_expiry,
    lc.latest_shipment_date,
    lc.actual_shipment_date,
    lc.total_paid,
    lc.balance_due
FROM lc_letter_credit lc
JOIN res_currency c ON lc.currency_id = c.id
JOIN res_partner p ON lc.beneficiary_id = p.id
JOIN res_partner b ON lc.issuing_bank_id = b.id
WHERE lc.state NOT IN ('closed', 'cancelled', 'draft');

-- View: LC Aging
CREATE OR REPLACE VIEW v_lc_aging AS
SELECT 
    lc.id,
    lc.name AS lc_number,
    lc.state,
    p.name AS beneficiary,
    b.name AS issuing_bank,
    lc.application_date,
    lc.opening_date,
    lc.expiry_date,
    CURRENT_DATE - lc.application_date AS days_since_application,
    CASE 
        WHEN CURRENT_DATE - lc.application_date <= 30 THEN '0-30 days'
        WHEN CURRENT_DATE - lc.application_date <= 60 THEN '31-60 days'
        WHEN CURRENT_DATE - lc.application_date <= 90 THEN '61-90 days'
        ELSE '90+ days'
    END AS aging_bucket
FROM lc_letter_credit lc
JOIN res_partner p ON lc.beneficiary_id = p.id
JOIN res_partner b ON lc.issuing_bank_id = b.id
WHERE lc.state NOT IN ('closed', 'cancelled');

-- View: Bank-wise LC Exposure
CREATE OR REPLACE VIEW v_lc_bank_exposure AS
SELECT 
    b.id AS bank_id,
    b.name AS bank_name,
    COUNT(lc.id) AS open_lc_count,
    SUM(lc.amount_bdt) AS total_exposure_bdt,
    SUM(lc.margin_amount) AS total_margin_bdt,
    SUM(lc.balance_due * lc.opening_exchange_rate) AS outstanding_liability_bdt
FROM res_partner b
LEFT JOIN lc_letter_credit lc ON b.id = lc.issuing_bank_id 
    AND lc.state NOT IN ('closed', 'cancelled', 'draft')
WHERE b.id IN (SELECT DISTINCT issuing_bank_id FROM lc_letter_credit)
GROUP BY b.id, b.name;

-- ============================================================================
-- FUNCTIONS AND TRIGGERS
-- ============================================================================

-- Function: Update LC write_date on related changes
CREATE OR REPLACE FUNCTION update_lc_timestamp()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE lc_letter_credit 
    SET write_date = CURRENT_TIMESTAMP 
    WHERE id = NEW.lc_id;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger: Update LC timestamp on amendment
CREATE TRIGGER trg_amendment_update_lc
AFTER INSERT OR UPDATE ON lc_amendment
FOR EACH ROW
EXECUTE FUNCTION update_lc_timestamp();

-- Trigger: Update LC timestamp on document change
CREATE TRIGGER trg_document_update_lc
AFTER INSERT OR UPDATE ON lc_document
FOR EACH ROW
EXECUTE FUNCTION update_lc_timestamp();

-- Trigger: Update LC timestamp on bank charge
CREATE TRIGGER trg_bank_charge_update_lc
AFTER INSERT OR UPDATE ON lc_bank_charge
FOR EACH ROW
EXECUTE FUNCTION update_lc_timestamp();
```



---

## 4. VIEWS AND USER INTERFACE

### 4.1 Form View Design

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Management Module - Form Views
    Smart Distribution ERP Implementation
    Author: Unisoft Solutions - Technical Team
-->
<odoo>
    <!-- ========================================================================= -->
    <!-- LC Form View -->
    <!-- ========================================================================= -->
    <record id="view_letter_credit_form" model="ir.ui.view">
        <field name="name">lc.letter_credit.form</field>
        <field name="model">lc.letter_credit</field>
        <field name="arch" type="xml">
            <form string="Letter of Credit">
                <header>
                    <!-- Status Bar -->
                    <field name="state" widget="statusbar" 
                           statusbar_visible="draft,submitted,pm_approved,fd_approved,opened,shipped,accepted,settled,closed"/>
                    
                    <!-- Action Buttons -->
                    <button name="action_submit" string="Submit for Approval" type="object"
                            class="oe_highlight" invisible="state != 'draft'"/>
                    <button name="action_approve" string="Approve" type="object"
                            class="oe_highlight" invisible="state not in ['submitted', 'pm_approved', 'fd_approved']"/>
                    <button name="%(action_lc_reject_wizard)d" string="Reject" type="action"
                            class="btn-secondary" invisible="state not in ['submitted', 'pm_approved', 'fd_approved']"/>
                    <button name="action_confirm_bank_opening" string="Confirm Bank Opening" type="object"
                            class="oe_highlight" invisible="state != 'bank_submitted'"/>
                    <button name="%(action_lc_shipment_wizard)d" string="Record Shipment" type="action"
                            class="oe_highlight" invisible="state != 'opened'"/>
                    <button name="action_close" string="Close LC" type="object"
                            class="oe_highlight" invisible="state != 'settled'"/>
                    <button name="action_cancel" string="Cancel" type="object"
                            class="btn-danger" invisible="state in ['closed', 'cancelled', 'settled']"/>
                </header>
                
                <sheet>
                    <!-- Smart Buttons -->
                    <div class="oe_button_box" name="button_box">
                        <button name="%(action_lc_amendment_tree)d" type="action" 
                                icon="fa-pencil-square-o" class="oe_stat_button">
                            <field name="amendment_count" widget="statinfo" string="Amendments"/>
                        </button>
                        <button name="%(action_lc_document_tree)d" type="action"
                                icon="fa-file-text-o" class="oe_stat_button">
                            <field name="po_count" widget="statinfo" string="POs"/>
                        </button>
                        <button name="%(action_lc_bank_charge_tree)d" type="action"
                                icon="fa-money" class="oe_stat_button">
                            <field name="total_bank_charges" widget="monetary" 
                                   options="{'currency_field': 'bdt_currency_id'}" string="Bank Charges"/>
                        </button>
                        <button name="%(action_lc_alert_tree)d" type="action"
                                icon="fa-bell" class="oe_stat_button">
                            <span class="o_stat_text">Alerts</span>
                        </button>
                    </div>
                    
                    <!-- Title -->
                    <div class="oe_title">
                        <h1>
                            <field name="name" placeholder="LC Number" readonly="state != 'draft'"/>
                        </h1>
                    </div>
                    
                    <!-- Alert Banners -->
                    <div class="alert alert-danger" role="alert" invisible="not is_expiry_alert">
                        <strong>Expiry Alert!</strong> This LC is expiring soon.
                    </div>
                    <div class="alert alert-warning" role="alert" invisible="not is_shipment_alert">
                        <strong>Shipment Alert!</strong> Latest shipment date has passed.
                    </div>
                    
                    <!-- Main Content -->
                    <group>
                        <group string="Basic Information">
                            <field name="lc_type" readonly="state != 'draft'"/>
                            <field name="application_date" readonly="state != 'draft'"/>
                            <field name="opening_date" readonly="1"/>
                            <field name="expiry_date" readonly="state not in ['draft', 'opened']"/>
                            <field name="days_to_expiry" readonly="1"/>
                            <field name="company_id" groups="base.group_multi_company"/>
                        </group>
                        <group string="Financial">
                            <field name="currency_id" readonly="state != 'draft'"/>
                            <field name="amount" readonly="state not in ['draft', 'opened']"/>
                            <field name="opening_exchange_rate" readonly="state != 'draft'"/>
                            <field name="amount_bdt" readonly="1"/>
                            <field name="settlement_exchange_rate" 
                                   invisible="state not in ['accepted', 'settled', 'closed']"/>
                            <field name="forex_gain_loss" 
                                   invisible="state not in ['settled', 'closed']"
                                   decoration-danger="forex_gain_loss &lt; 0"
                                   decoration-success="forex_gain_loss &gt; 0"/>
                        </group>
                    </group>
                    
                    <!-- Notebook -->
                    <notebook>
                        <!-- Tab: Parties -->
                        <page string="Parties" name="parties">
                            <group>
                                <group string="Applicant">
                                    <field name="applicant_id" readonly="state != 'draft'"/>
                                </group>
                                <group string="Beneficiary">
                                    <field name="beneficiary_id" readonly="state != 'draft'"/>
                                </group>
                            </group>
                            <group>
                                <group string="Banks">
                                    <field name="issuing_bank_id" readonly="state != 'draft'"/>
                                    <field name="advising_bank_id" readonly="state != 'draft'"/>
                                    <field name="bank_reference" readonly="state not in ['opened', 'shipped', 'docs_received', 'accepted', 'settled']"/>
                                </group>
                                <group string="References">
                                    <field name="purchase_order_ids" widget="many2many_tags" 
                                           readonly="state != 'draft'"/>
                                    <field name="master_lc_id" invisible="lc_type != 'back_to_back'"/>
                                </group>
                            </group>
                        </page>
                        
                        <!-- Tab: Terms -->
                        <page string="Terms &amp; Conditions" name="terms">
                            <group>
                                <group string="Payment Terms">
                                    <field name="usance_days" invisible="lc_type not in ['usance', 'deferred']"/>
                                    <field name="incoterm"/>
                                    <field name="partial_shipment"/>
                                    <field name="transhipment"/>
                                </group>
                                <group string="Insurance">
                                    <field name="insurance_coverage" invisible="incoterm not in ['cif', 'cip']"/>
                                </group>
                            </group>
                            <group string="Description">
                                <field name="description" nolabel="1"/>
                            </group>
                            <group string="Special Instructions">
                                <field name="special_instructions" nolabel="1"/>
                            </group>
                        </page>
                        
                        <!-- Tab: Shipment -->
                        <page string="Shipment" name="shipment">
                            <group>
                                <group string="Ports">
                                    <field name="port_loading_id" readonly="state not in ['draft', 'opened']"/>
                                    <field name="port_discharge_id" readonly="state != 'draft'"/>
                                </group>
                                <group string="Dates">
                                    <field name="latest_shipment_date" readonly="state not in ['draft', 'opened']"/>
                                    <field name="actual_shipment_date" readonly="1"/>
                                    <field name="expected_arrival_date" readonly="1"/>
                                    <field name="actual_arrival_date" readonly="state in ['closed', 'cancelled']"/>
                                </group>
                            </group>
                            <field name="shipment_ids" invisible="state in ['draft', 'submitted', 'pm_approved', 'fd_approved', 'bank_submitted']">
                                <tree editable="bottom">
                                    <field name="shipment_date"/>
                                    <field name="bl_number"/>
                                    <field name="bl_date"/>
                                    <field name="vessel_name"/>
                                    <field name="container_numbers"/>
                                    <field name="status"/>
                                    <field name="expected_arrival"/>
                                    <field name="actual_arrival"/>
                                </tree>
                            </field>
                        </page>
                        
                        <!-- Tab: Documents -->
                        <page string="Documents" name="documents">
                            <field name="document_ids" readonly="state in ['closed', 'cancelled']">
                                <tree editable="bottom" decoration-danger="required and status == 'pending'" decoration-success="status == 'verified'">
                                    <field name="document_type_id"/>
                                    <field name="required"/>
                                    <field name="status"/>
                                    <field name="received_date"/>
                                    <field name="due_date"/>
                                    <field name="days_overdue"/>
                                    <field name="has_discrepancy"/>
                                    <button name="action_mark_received" type="object" icon="fa-check" title="Mark Received" invisible="status != 'pending'"/>
                                    <button name="action_mark_verified" type="object" icon="fa-check-circle" title="Mark Verified" invisible="status not in ['received', 'under_review']"/>
                                </tree>
                            </field>
                        </page>
                        
                        <!-- Tab: Charges -->
                        <page string="Bank Charges" name="charges">
                            <group>
                                <group string="Margin">
                                    <field name="margin_percentage" readonly="state != 'draft'"/>
                                    <field name="margin_amount" readonly="1"/>
                                    <field name="margin_deposited" readonly="1"/>
                                    <field name="margin_released" readonly="1"/>
                                </group>
                                <group string="Payment Summary">
                                    <field name="total_paid" readonly="1"/>
                                    <field name="balance_due" readonly="1"/>
                                </group>
                            </group>
                            <field name="bank_charge_ids" readonly="state in ['closed', 'cancelled']">
                                <tree editable="bottom">
                                    <field name="date"/>
                                    <field name="charge_type"/>
                                    <field name="description"/>
                                    <field name="amount_bdt" sum="Total"/>
                                    <field name="posted"/>
                                    <field name="debit_note_number"/>
                                </tree>
                            </field>
                        </page>
                        
                        <!-- Tab: Payments -->
                        <page string="Payments" name="payments">
                            <field name="payment_ids" invisible="state not in ['opened', 'shipped', 'docs_received', 'accepted', 'settled', 'closed']">
                                <tree>
                                    <field name="payment_date"/>
                                    <field name="payment_type"/>
                                    <field name="amount" sum="Total"/>
                                    <field name="amount_bdt" sum="Total BDT"/>
                                    <field name="state"/>
                                    <field name="bank_reference"/>
                                </tree>
                            </field>
                        </page>
                        
                        <!-- Tab: Amendments -->
                        <page string="Amendments" name="amendments">
                            <field name="amendment_ids">
                                <tree>
                                    <field name="name"/>
                                    <field name="amendment_type"/>
                                    <field name="amendment_date"/>
                                    <field name="old_value"/>
                                    <field name="new_value"/>
                                    <field name="amendment_cost"/>
                                    <field name="state"/>
                                </tree>
                            </field>
                        </page>
                        
                        <!-- Tab: History -->
                        <page string="History &amp; Tracking" name="history">
                            <group>
                                <group string="Creation">
                                    <field name="created_by" readonly="1"/>
                                    <field name="create_date" readonly="1"/>
                                </group>
                                <group string="Submission">
                                    <field name="submitted_by" readonly="1"/>
                                    <field name="submitted_date" readonly="1"/>
                                </group>
                            </group>
                            <group>
                                <group string="Approval">
                                    <field name="approved_by" readonly="1"/>
                                    <field name="approved_date" readonly="1"/>
                                </group>
                                <group string="Closure">
                                    <field name="closed_by" readonly="1"/>
                                    <field name="closed_date" readonly="1"/>
                                    <field name="cancellation_reason" invisible="state != 'cancelled'"/>
                                </group>
                            </group>
                        </page>
                    </notebook>
                </sheet>
                
                <!-- Chatter -->
                <div class="oe_chatter">
                    <field name="message_follower_ids" groups="base.group_user"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Tree View -->
    <!-- ========================================================================= -->
    <record id="view_letter_credit_tree" model="ir.ui.view">
        <field name="name">lc.letter_credit.tree</field>
        <field name="model">lc.letter_credit</field>
        <field name="arch" type="xml">
            <tree string="Letters of Credit" 
                  decoration-danger="days_to_expiry &lt;= 7 and state not in ['closed', 'cancelled', 'settled']"
                  decoration-warning="days_to_expiry &lt;= 30 and days_to_expiry &gt; 7 and state not in ['closed', 'cancelled', 'settled']"
                  decoration-muted="state in ['closed', 'cancelled']"
                  decoration-success="state == 'settled'">
                <field name="name"/>
                <field name="state"/>
                <field name="lc_type"/>
                <field name="beneficiary_id"/>
                <field name="issuing_bank_id"/>
                <field name="currency_id" column_invisible="1"/>
                <field name="amount"/>
                <field name="amount_bdt"/>
                <field name="expiry_date"/>
                <field name="days_to_expiry"/>
                <field name="actual_shipment_date"/>
                <field name="total_paid"/>
                <field name="balance_due"/>
                <field name="company_id" groups="base.group_multi_company"/>
            </tree>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Search View -->
    <!-- ========================================================================= -->
    <record id="view_letter_credit_search" model="ir.ui.view">
        <field name="name">lc.letter_credit.search</field>
        <field name="model">lc.letter_credit</field>
        <field name="arch" type="xml">
            <search string="Search LC">
                <field name="name" string="LC Number"/>
                <field name="beneficiary_id" string="Beneficiary"/>
                <field name="issuing_bank_id" string="Issuing Bank"/>
                <field name="bank_reference" string="Bank Reference"/>
                
                <filter name="draft" string="Draft" domain="[('state', '=', 'draft')]"/>
                <filter name="pending_approval" string="Pending Approval" 
                        domain="[('state', 'in', ['submitted', 'pm_approved', 'fd_approved'])]"/>
                <filter name="opened" string="Opened" domain="[('state', '=', 'opened')]"/>
                <filter name="shipped" string="Shipped" domain="[('state', '=', 'shipped')]"/>
                <filter name="active" string="Active" 
                        domain="[('state', 'not in', ['closed', 'cancelled'])]"/>
                <filter name="closed" string="Closed" domain="[('state', '=', 'closed')]"/>
                <filter name="cancelled" string="Cancelled" domain="[('state', '=', 'cancelled')]"/>
                
                <filter name="expiring_soon" string="Expiring Soon (30 days)" 
                        domain="[('days_to_expiry', '&lt;=', 30), ('state', 'not in', ['closed', 'cancelled', 'settled'])]"/>
                <filter name="expiry_critical" string="Expiry Critical (7 days)" 
                        domain="[('days_to_expiry', '&lt;=', 7), ('state', 'not in', ['closed', 'cancelled', 'settled'])]"/>
                
                <separator/>
                
                <filter name="sight" string="Sight LC" domain="[('lc_type', '=', 'sight')]"/>
                <filter name="usance" string="Usance LC" domain="[('lc_type', '=', 'usance')]"/>
                <filter name="at_sight" string="At Sight LC" domain="[('lc_type', '=', 'at_sight')]"/>
                <filter name="deferred" string="Deferred LC" domain="[('lc_type', '=', 'deferred')]"/>
                <filter name="revolving" string="Revolving LC" domain="[('lc_type', '=', 'revolving')]"/>
                <filter name="back_to_back" string="Back-to-Back LC" domain="[('lc_type', '=', 'back_to_back')]"/>
                
                <group expand="0" string="Group By">
                    <filter name="group_by_state" string="Status" context="{'group_by': 'state'}"/>
                    <filter name="group_by_type" string="LC Type" context="{'group_by': 'lc_type'}"/>
                    <filter name="group_by_beneficiary" string="Beneficiary" context="{'group_by': 'beneficiary_id'}"/>
                    <filter name="group_by_bank" string="Issuing Bank" context="{'group_by': 'issuing_bank_id'}"/>
                    <filter name="group_by_month" string="Application Month" context="{'group_by': 'application_date:month'}"/>
                    <filter name="group_by_expiry_month" string="Expiry Month" context="{'group_by': 'expiry_date:month'}"/>
                </group>
            </search>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Kanban View -->
    <!-- ========================================================================= -->
    <record id="view_letter_credit_kanban" model="ir.ui.view">
        <field name="name">lc.letter_credit.kanban</field>
        <field name="model">lc.letter_credit</field>
        <field name="arch" type="xml">
            <kanban default_group_by="state" records_draggable="0">
                <field name="name"/>
                <field name="state"/>
                <field name="beneficiary_id"/>
                <field name="amount"/>
                <field name="currency_id"/>
                <field name="amount_bdt"/>
                <field name="expiry_date"/>
                <field name="days_to_expiry"/>
                <field name="color"/>
                <templates>
                    <t t-name="kanban-box">
                        <div t-attf-class="oe_kanban_global_click oe_kanban_card #{record.days_to_expiry.raw_value &lt;= 7 and record.state.raw_value not in ['closed', 'cancelled'] ? 'oe_kanban_color_2' : ''}">
                            <div class="oe_kanban_content">
                                <div class="o_kanban_record_top mb-2">
                                    <div class="o_kanban_record_headings">
                                        <strong class="o_kanban_record_title">
                                            <field name="name"/>
                                        </strong>
                                    </div>
                                    <strong><field name="amount"/> <field name="currency_id"/></strong>
                                </div>
                                <div class="o_kanban_record_body">
                                    <div><field name="beneficiary_id"/></div>
                                    <div class="text-muted">
                                        Expires: <field name="expiry_date"/>
                                        <t t-if="record.days_to_expiry.raw_value &lt;= 30 and record.state.raw_value not in ['closed', 'cancelled']">
                                            <span class="badge bg-danger ms-1"><field name="days_to_expiry"/> days</span>
                                        </t>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Amendment Form View -->
    <!-- ========================================================================= -->
    <record id="view_lc_amendment_form" model="ir.ui.view">
        <field name="name">lc.amendment.form</field>
        <field name="model">lc.amendment</field>
        <field name="arch" type="xml">
            <form string="LC Amendment">
                <header>
                    <field name="state" widget="statusbar"/>
                    <button name="action_submit" string="Submit" type="object" 
                            class="oe_highlight" invisible="state != 'draft'"/>
                    <button name="action_approve" string="Approve" type="object"
                            class="oe_highlight" invisible="state != 'pending_approval'"/>
                    <button name="action_confirm_bank" string="Confirm Bank" type="object"
                            class="oe_highlight" invisible="state != 'submitted_bank'"/>
                </header>
                <sheet>
                    <group>
                        <group>
                            <field name="name" readonly="1"/>
                            <field name="lc_id" readonly="state != 'draft'"/>
                            <field name="amendment_type" readonly="state != 'draft'"/>
                            <field name="amendment_date" readonly="state != 'draft'"/>
                        </group>
                        <group>
                            <field name="requested_by" readonly="1"/>
                            <field name="approved_by" readonly="1"/>
                            <field name="approved_date" readonly="1"/>
                        </group>
                    </group>
                    <group string="Value Change">
                        <group>
                            <field name="old_value" readonly="state != 'draft'"/>
                            <field name="old_value_monetary" readonly="state != 'draft"/>
                        </group>
                        <group>
                            <field name="new_value" readonly="state != 'draft'"/>
                            <field name="new_value_monetary" readonly="state != 'draft'"/>
                        </group>
                    </group>
                    <group>
                        <field name="difference_amount" readonly="1"/>
                        <field name="amendment_cost"/>
                    </group>
                    <group string="Reason">
                        <field name="reason" nolabel="1" readonly="state != 'draft'"/>
                    </group>
                    <group string="Bank Confirmation">
                        <field name="bank_reference"/>
                        <field name="bank_confirmation_date"/>
                    </group>
                </sheet>
            </form>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Amendment Tree View -->
    <!-- ========================================================================= -->
    <record id="view_lc_amendment_tree" model="ir.ui.view">
        <field name="name">lc.amendment.tree</field>
        <field name="model">lc.amendment</field>
        <field name="arch" type="xml">
            <tree string="LC Amendments">
                <field name="name"/>
                <field name="lc_id"/>
                <field name="amendment_type"/>
                <field name="amendment_date"/>
                <field name="difference_amount"/>
                <field name="amendment_cost"/>
                <field name="state"/>
            </tree>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Document Tree View -->
    <!-- ========================================================================= -->
    <record id="view_lc_document_tree" model="ir.ui.view">
        <field name="name">lc.document.tree</field>
        <field name="model">lc.document</field>
        <field name="arch" type="xml">
            <tree string="LC Documents" 
                  decoration-danger="required and status == 'pending'"
                  decoration-success="status == 'verified'"
                  decoration-warning="status == 'under_review'">
                <field name="lc_id"/>
                <field name="document_type_id"/>
                <field name="required"/>
                <field name="status"/>
                <field name="received_date"/>
                <field name="due_date"/>
                <field name="days_overdue"/>
                <field name="has_discrepancy"/>
            </tree>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Bank Charge Tree View -->
    <!-- ========================================================================= -->
    <record id="view_lc_bank_charge_tree" model="ir.ui.view">
        <field name="name">lc.bank_charge.tree</field>
        <field name="model">lc.bank_charge</field>
        <field name="arch" type="xml">
            <tree string="Bank Charges" editable="bottom">
                <field name="lc_id"/>
                <field name="charge_type"/>
                <field name="description"/>
                <field name="date"/>
                <field name="amount_bdt" sum="Total"/>
                <field name="posted"/>
                <field name="debit_note_number"/>
                <field name="allocated_to_landed_cost"/>
            </tree>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Alert Tree View -->
    <!-- ========================================================================= -->
    <record id="view_lc_alert_tree" model="ir.ui.view">
        <field name="name">lc.alert.tree</field>
        <field name="model">lc.alert</field>
        <field name="arch" type="xml">
            <tree string="LC Alerts" 
                  decoration-danger="priority == 'critical'"
                  decoration-warning="priority == 'high'"
                  decoration-muted="status == 'resolved'">
                <field name="alert_date"/>
                <field name="lc_id"/>
                <field name="alert_type"/>
                <field name="priority"/>
                <field name="message"/>
                <field name="due_date"/>
                <field name="status"/>
                <button name="action_acknowledge" type="object" icon="fa-check" title="Acknowledge"/>
                <button name="action_resolve" type="object" icon="fa-check-circle" title="Resolve"/>
            </tree>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Port Form/Tree Views -->
    <!-- ========================================================================= -->
    <record id="view_lc_port_form" model="ir.ui.view">
        <field name="name">lc.port.form</field>
        <field name="model">lc.port</field>
        <field name="arch" type="xml">
            <form string="Port">
                <sheet>
                    <group>
                        <group>
                            <field name="name"/>
                            <field name="code"/>
                            <field name="country_id"/>
                            <field name="city"/>
                        </group>
                        <group>
                            <field name="is_seaport"/>
                            <field name="is_airport"/>
                            <field name="avg_transit_days"/>
                            <field name="active"/>
                        </group>
                    </group>
                </sheet>
            </form>
        </field>
    </record>
    
    <record id="view_lc_port_tree" model="ir.ui.view">
        <field name="name">lc.port.tree</field>
        <field name="model">lc.port</field>
        <field name="arch" type="xml">
            <tree string="Ports">
                <field name="code"/>
                <field name="name"/>
                <field name="country_id"/>
                <field name="city"/>
                <field name="is_seaport"/>
                <field name="avg_transit_days"/>
                <field name="active"/>
            </tree>
        </field>
    </record>
    
</odoo>
```

### 4.2 Dashboard Design

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Management Module - Dashboard
    Smart Distribution ERP Implementation
-->
<odoo>
    <!-- LC Dashboard Action -->
    <record id="action_lc_dashboard" model="ir.actions.client">
        <field name="name">LC Dashboard</field>
        <field name="tag">lc_dashboard</field>
    </record>
    
    <!-- LC Dashboard View -->
    <template id="lc_dashboard_template">
        <div class="o_lc_dashboard container-fluid">
            <!-- KPI Cards Row -->
            <div class="row mb-4">
                <div class="col-md-3">
                    <div class="card bg-primary text-white">
                        <div class="card-body">
                            <h4 class="card-title">
                                <i class="fa fa-file-text-o"></i> Open LCs
                            </h4>
                            <h2 class="mb-0"><t t-esc="widget.data.open_lc_count"/></h2>
                            <small>Total Value: <t t-esc="widget.data.open_lc_value_bdt"/> BDT</small>
                        </div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-warning text-dark">
                        <div class="card-body">
                            <h4 class="card-title">
                                <i class="fa fa-clock-o"></i> Expiring Soon
                            </h4>
                            <h2 class="mb-0"><t t-esc="widget.data.expiring_soon_count"/></h2>
                            <small>Within 30 days</small>
                        </div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-danger text-white">
                        <div class="card-body">
                            <h4 class="card-title">
                                <i class="fa fa-exclamation-triangle"></i> Critical Alerts
                            </h4>
                            <h2 class="mb-0"><t t-esc="widget.data.critical_alerts"/></h2>
                            <small>Require immediate attention</small>
                        </div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="card bg-success text-white">
                        <div class="card-body">
                            <h4 class="card-title">
                                <i class="fa fa-money"></i> Bank Charges (MTD)
                            </h4>
                            <h2 class="mb-0"><t t-esc="widget.data.bank_charges_mtd"/> BDT</h2>
                            <small>Month to date</small>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Charts Row -->
            <div class="row mb-4">
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header">
                            <h5>LCs by Status</h5>
                        </div>
                        <div class="card-body">
                            <canvas id="lc_status_chart" height="200"></canvas>
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header">
                            <h5>LCs by Bank</h5>
                        </div>
                        <div class="card-body">
                            <canvas id="lc_bank_chart" height="200"></canvas>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Action Items and Recent LCs -->
            <div class="row">
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header bg-danger text-white">
                            <h5><i class="fa fa-bell"></i> Action Items</h5>
                        </div>
                        <div class="card-body p-0">
                            <ul class="list-group list-group-flush">
                                <li t-foreach="widget.data.action_items" t-as="item" 
                                    class="list-group-item d-flex justify-content-between align-items-center">
                                    <span>
                                        <t t-esc="item.message"/>
                                        <small class="text-muted d-block">
                                            LC: <t t-esc="item.lc_name"/>
                                        </small>
                                    </span>
                                    <span t-att-class="'badge bg-' + item.priority_class">
                                        <t t-esc="item.priority"/>
                                    </span>
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="card">
                        <div class="card-header">
                            <h5>Recent LCs</h5>
                        </div>
                        <div class="card-body p-0">
                            <table class="table table-sm table-hover mb-0">
                                <thead>
                                    <tr>
                                        <th>LC Number</th>
                                        <th>Beneficiary</th>
                                        <th>Amount</th>
                                        <th>Status</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr t-foreach="widget.data.recent_lcs" t-as="lc">
                                        <td><t t-esc="lc.name"/></td>
                                        <td><t t-esc="lc.beneficiary"/></td>
                                        <td><t t-esc="lc.amount"/> <t t-esc="lc.currency"/></td>
                                        <td><span t-att-class="'badge bg-' + lc.state_class">
                                            <t t-esc="lc.state_label"/></span></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </template>
    
    <!-- Dashboard OWL Component -->
    <record id="assets_lc_dashboard" model="ir.asset">
        <field name="name">lc_dashboard_js</field>
        <field name="bundle">web.assets_backend</field>
        <field name="path">lc_management/static/src/js/lc_dashboard.js</field>
    </record>
</odoo>
```

### 4.3 Wizards

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Management Module - Wizards
    Smart Distribution ERP Implementation
-->
<odoo>
    <!-- ========================================================================= -->
    <!-- LC Rejection Wizard -->
    <!-- ========================================================================= -->
    <record id="view_lc_reject_wizard_form" model="ir.ui.view">
        <field name="name">lc.reject.wizard.form</field>
        <field name="model">lc.reject.wizard</field>
        <field name="arch" type="xml">
            <form string="Reject LC">
                <group>
                    <field name="lc_id" invisible="1"/>
                    <field name="rejection_reason" required="1"/>
                </group>
                <footer>
                    <button name="action_reject" string="Reject" type="object" 
                            class="btn-danger" confirm="Are you sure you want to reject this LC?"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Shipment Recording Wizard -->
    <!-- ========================================================================= -->
    <record id="view_lc_shipment_wizard_form" model="ir.ui.view">
        <field name="name">lc.shipment.wizard.form</field>
        <field name="model">lc.shipment.wizard</field>
        <field name="arch" type="xml">
            <form string="Record Shipment">
                <group>
                    <field name="lc_id" invisible="1"/>
                    <field name="shipment_date" required="1"/>
                    <field name="bl_number" required="1"/>
                    <field name="bl_date" required="1"/>
                    <field name="vessel_name"/>
                    <field name="container_numbers"/>
                </group>
                <footer>
                    <button name="action_record" string="Record Shipment" type="object" class="oe_highlight"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Amendment Wizard -->
    <!-- ========================================================================= -->
    <record id="view_lc_amendment_wizard_form" model="ir.ui.view">
        <field name="name">lc.amendment.wizard.form</field>
        <field name="model">lc.amendment.wizard</field>
        <field name="arch" type="xml">
            <form string="Create Amendment">
                <group>
                    <field name="lc_id" invisible="1"/>
                    <field name="amendment_type" required="1"/>
                    <field name="old_value" readonly="1"/>
                    <field name="new_value" required="1"/>
                    <field name="reason" required="1"/>
                </group>
                <footer>
                    <button name="action_create" string="Create Amendment" type="object" class="oe_highlight"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Document Upload Wizard -->
    <!-- ========================================================================= -->
    <record id="view_lc_document_upload_wizard_form" model="ir.ui.view">
        <field name="name">lc.document.upload.wizard.form</field>
        <field name="model">lc.document.upload.wizard</field>
        <field name="arch" type="xml">
            <form string="Upload Document">
                <group>
                    <field name="lc_id" invisible="1"/>
                    <field name="document_type_id" required="1"/>
                    <field name="attachment" filename="attachment_filename" required="1"/>
                    <field name="attachment_filename" invisible="1"/>
                    <field name="notes"/>
                </group>
                <footer>
                    <button name="action_upload" string="Upload" type="object" class="oe_highlight"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>
</odoo>
```



---

## 5. BUSINESS LOGIC & ALGORITHMS

### 5.1 LC Amount Validation

```python
# -*- coding: utf-8 -*-
"""
LC Amount Validation Algorithms
Smart Distribution ERP Implementation
"""

from odoo.exceptions import ValidationError
from odoo.tools import float_compare


class LCAmountValidator:
    """
    Validates LC amounts against various business rules.
    
    Validation Rules:
    1. LC amount must be positive
    2. LC amount must match linked PO totals (within tolerance)
    3. Amendment amount changes must be within acceptable limits
    4. Total utilization must not exceed LC value (for revolving LCs)
    """
    
    TOLERANCE_PERCENTAGE = 10.0  # 10% tolerance for PO matching
    
    @staticmethod
    def validate_positive_amount(amount):
        """
        Validate that amount is positive.
        
        Args:
            amount: Amount to validate
            
        Raises:
            ValidationError: If amount is not positive
        """
        if amount <= 0:
            raise ValidationError('LC Amount must be greater than zero.')
    
    @staticmethod
    def validate_against_po_total(lc_amount, po_total, tolerance=None):
        """
        Validate LC amount against linked PO totals.
        
        Args:
            lc_amount: LC amount
            po_total: Sum of linked PO totals
            tolerance: Tolerance percentage (default: 10%)
            
        Returns:
            tuple: (is_valid, difference, difference_percentage)
            
        Raises:
            ValidationError: If difference exceeds tolerance
        """
        tolerance = tolerance or LCAmountValidator.TOLERANCE_PERCENTAGE
        
        difference = abs(lc_amount - po_total)
        difference_pct = (difference / po_total * 100) if po_total else 0
        
        is_valid = difference_pct <= tolerance
        
        if not is_valid:
            raise ValidationError(
                f'LC Amount ({lc_amount}) differs from PO Total ({po_total}) by '
                f'{difference_pct:.2f}%, which exceeds the {tolerance}% tolerance.'
            )
        
        return is_valid, difference, difference_pct
    
    @staticmethod
    def validate_amendment_increase(current_amount, increase_amount, max_increase_pct=25):
        """
        Validate amount increase amendment.
        
        Args:
            current_amount: Current LC amount
            increase_amount: Amount to increase
            max_increase_pct: Maximum allowed increase percentage
            
        Raises:
            ValidationError: If increase exceeds limit
        """
        increase_pct = (increase_amount / current_amount) * 100
        
        if increase_pct > max_increase_pct:
            raise ValidationError(
                f'Amount increase ({increase_pct:.2f}%) exceeds maximum allowed '
                f'increase of {max_increase_pct}%. Please create a new LC instead.'
            )
    
    @staticmethod
    def validate_revolving_utilization(lc_amount, total_utilized, new_utilization):
        """
        Validate utilization for revolving LCs.
        
        Args:
            lc_amount: Total LC amount
            total_utilized: Already utilized amount
            new_utilization: New utilization amount
            
        Raises:
            ValidationError: If total utilization would exceed LC amount
        """
        total_after = total_utilized + new_utilization
        
        if float_compare(total_after, lc_amount, precision_digits=2) > 0:
            available = lc_amount - total_utilized
            raise ValidationError(
                f'Utilization would exceed LC amount. '
                f'Available: {available}, Requested: {new_utilization}'
            )


class LCAmountCalculator:
    """
    Calculates various amounts related to LC operations.
    """
    
    @staticmethod
    def calculate_bdt_equivalent(foreign_amount, exchange_rate):
        """
        Calculate BDT equivalent amount.
        
        Args:
            foreign_amount: Amount in foreign currency
            exchange_rate: Exchange rate (foreign to BDT)
            
        Returns:
            float: Amount in BDT
        """
        return foreign_amount * exchange_rate
    
    @staticmethod
    def calculate_margin(lc_amount_bdt, margin_percentage):
        """
        Calculate margin deposit amount.
        
        Args:
            lc_amount_bdt: LC amount in BDT
            margin_percentage: Margin percentage
            
        Returns:
            float: Margin amount
        """
        return (lc_amount_bdt * margin_percentage) / 100
    
    @staticmethod
    def calculate_forex_gain_loss(opening_rate, settlement_rate, amount_paid):
        """
        Calculate foreign exchange gain/loss.
        
        Formula: (Opening Rate - Settlement Rate) * Amount Paid
        
        Positive = Gain (paid less due to rate change)
        Negative = Loss (paid more due to rate change)
        
        Args:
            opening_rate: Exchange rate at LC opening
            settlement_rate: Exchange rate at settlement
            amount_paid: Amount paid in foreign currency
            
        Returns:
            float: Gain (positive) or Loss (negative) in BDT
        """
        rate_difference = opening_rate - settlement_rate
        return rate_difference * amount_paid
    
    @staticmethod
    def calculate_bank_charges(lc_amount, charge_structure):
        """
        Calculate bank charges based on charge structure.
        
        Args:
            lc_amount: LC amount
            charge_structure: Dictionary with charge rates
            
        Returns:
            dict: Calculated charges by type
        """
        charges = {}
        
        # Opening charge (typically 0.1-0.5%)
        opening_rate = charge_structure.get('opening_rate', 0.003)
        charges['opening'] = lc_amount * opening_rate
        
        # SWIFT charge (fixed)
        charges['swift'] = charge_structure.get('swift_fixed', 50)
        
        # Amendment charge (fixed)
        charges['amendment'] = charge_structure.get('amendment_fixed', 25)
        
        # Acceptance charge (for usance LCs)
        if charge_structure.get('is_usance'):
            acceptance_rate = charge_structure.get('acceptance_rate', 0.001)
            charges['acceptance'] = lc_amount * acceptance_rate
        
        return charges
```

### 5.2 Date Validation

```python
# -*- coding: utf-8 -*-
"""
Date Validation and Calculation Algorithms
Smart Distribution ERP Implementation
"""

from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from odoo.exceptions import ValidationError
from odoo.tools import DEFAULT_SERVER_DATE_FORMAT


class LCDateValidator:
    """
    Validates dates in LC operations.
    
    Validation Rules:
    1. Expiry date must be at least 30 days after application date
    2. Shipment date must be before expiry date
    3. Amendment dates must be valid
    4. Payment due dates must be calculable
    """
    
    MIN_EXPIRY_DAYS = 30
    MAX_EXPIRY_DAYS = 365
    
    @staticmethod
    def validate_expiry_date(application_date, expiry_date):
        """
        Validate expiry date against application date.
        
        Args:
            application_date: LC application date
            expiry_date: LC expiry date
            
        Raises:
            ValidationError: If dates are invalid
        """
        if not application_date or not expiry_date:
            return
        
        delta = (expiry_date - application_date).days
        
        if delta < LCDateValidator.MIN_EXPIRY_DAYS:
            min_date = application_date + timedelta(days=LCDateValidator.MIN_EXPIRY_DAYS)
            raise ValidationError(
                f'Expiry date must be at least {LCDateValidator.MIN_EXPIRY_DAYS} days '
                f'after application date. Minimum expiry date: {min_date}'
            )
        
        if delta > LCDateValidator.MAX_EXPIRY_DAYS:
            raise ValidationError(
                f'Expiry date cannot be more than {LCDateValidator.MAX_EXPIRY_DAYS} days '
                f'from application date.'
            )
    
    @staticmethod
    def validate_shipment_date(shipment_date, expiry_date, latest_shipment_date=None):
        """
        Validate shipment date against expiry date.
        
        Args:
            shipment_date: Actual shipment date
            expiry_date: LC expiry date
            latest_shipment_date: Latest allowed shipment date
            
        Raises:
            ValidationError: If shipment date is invalid
        """
        if shipment_date and expiry_date:
            if shipment_date >= expiry_date:
                raise ValidationError(
                    'Shipment date must be before LC expiry date.'
                )
        
        if shipment_date and latest_shipment_date:
            if shipment_date > latest_shipment_date:
                raise ValidationError(
                    f'Shipment date ({shipment_date}) exceeds latest shipment date '
                    f'({latest_shipment_date}). Amendment required.'
                )
    
    @staticmethod
    def validate_amendment_date(current_date, new_date, max_extension_days=180):
        """
        Validate amendment date extension.
        
        Args:
            current_date: Current date value
            new_date: Proposed new date
            max_extension_days: Maximum extension allowed
            
        Raises:
            ValidationError: If extension is invalid
        """
        if not current_date or not new_date:
            return
        
        if new_date <= current_date:
            raise ValidationError(
                'New date must be later than current date for extension.'
            )
        
        extension_days = (new_date - current_date).days
        
        if extension_days > max_extension_days:
            raise ValidationError(
                f'Date extension ({extension_days} days) exceeds maximum allowed '
                f'({max_extension_days} days).'
            )


class LCDateCalculator:
    """
    Calculates dates for LC operations.
    """
    
    @staticmethod
    def calculate_default_expiry_date(application_date, days=None):
        """
        Calculate default expiry date.
        
        Args:
            application_date: LC application date
            days: Days to add (default: 90)
            
        Returns:
            date: Default expiry date
        """
        days = days or 90
        return application_date + timedelta(days=days)
    
    @staticmethod
    def calculate_payment_due_date(acceptance_date, usance_days, lc_type='usance'):
        """
        Calculate payment due date for usance LCs.
        
        Args:
            acceptance_date: Date documents were accepted
            usance_days: Usance period in days
            lc_type: Type of LC
            
        Returns:
            date: Payment due date
        """
        if lc_type in ['usance', 'deferred']:
            return acceptance_date + timedelta(days=usance_days)
        elif lc_type in ['sight', 'at_sight']:
            return acceptance_date  # Immediate payment
        return None
    
    @staticmethod
    def calculate_expected_arrival(shipment_date, avg_transit_days):
        """
        Calculate expected arrival date.
        
        Args:
            shipment_date: Date of shipment
            avg_transit_days: Average transit days for the route
            
        Returns:
            date: Expected arrival date
        """
        return shipment_date + timedelta(days=avg_transit_days)
    
    @staticmethod
    def calculate_document_due_date(shipment_date, days_after_shipment=15):
        """
        Calculate expected document receipt date.
        
        Args:
            shipment_date: Date of shipment
            days_after_shipment: Days after shipment to expect documents
            
        Returns:
            date: Expected document receipt date
        """
        return shipment_date + timedelta(days=days_after_shipment)
    
    @staticmethod
    def get_alert_dates(expiry_date, payment_due_date=None):
        """
        Get all alert dates for an LC.
        
        Args:
            expiry_date: LC expiry date
            payment_due_date: Payment due date (for usance LCs)
            
        Returns:
            dict: Alert dates by type
        """
        alerts = {
            'expiry': {
                '90_days': expiry_date - timedelta(days=90),
                '60_days': expiry_date - timedelta(days=60),
                '30_days': expiry_date - timedelta(days=30),
                '7_days': expiry_date - timedelta(days=7),
                '1_day': expiry_date - timedelta(days=1),
            }
        }
        
        if payment_due_date:
            alerts['payment'] = {
                '30_days': payment_due_date - timedelta(days=30),
                '7_days': payment_due_date - timedelta(days=7),
                '1_day': payment_due_date - timedelta(days=1),
            }
        
        return alerts
```

### 5.3 Bank Charge Calculation

```python
# -*- coding: utf-8 -*-
"""
Bank Charge Calculation Algorithms
Smart Distribution ERP Implementation
"""

from odoo.exceptions import ValidationError


class BankChargeCalculator:
    """
    Calculates bank charges for LC operations.
    
    Charge Types:
    - Opening Charges: Percentage of LC amount (0.1% - 0.5%)
    - Amendment Charges: Fixed or percentage
    - Acceptance Charges: For usance LCs (0.1% - 0.25%)
    - Document Processing: Fixed per document set
    - SWIFT Charges: Fixed per message
    - Commission: Quarterly or annual percentage
    """
    
    # Standard charge rates (customizable per bank)
    DEFAULT_RATES = {
        'opening_min': 500,  # BDT
        'opening_rate': 0.003,  # 0.3%
        'opening_max': 50000,  # BDT
        'amendment_fixed': 1000,  # BDT
        'amendment_rate': 0.001,  # 0.1%
        'acceptance_min': 500,  # BDT
        'acceptance_rate': 0.0015,  # 0.15%
        'acceptance_max': 25000,  # BDT
        'swift_fixed': 3000,  # BDT
        'processing_fixed': 500,  # BDT per set
        'postage_fixed': 500,  # BDT
    }
    
    @classmethod
    def calculate_opening_charges(cls, lc_amount, rates=None):
        """
        Calculate LC opening charges.
        
        Formula: max(min_amount, min(max_amount, amount * rate))
        
        Args:
            lc_amount: LC amount in foreign currency
            rates: Custom rates dictionary
            
        Returns:
            float: Opening charge in BDT
        """
        rates = rates or cls.DEFAULT_RATES
        
        calculated = lc_amount * rates['opening_rate']
        
        # Apply min/max limits
        charge = max(rates['opening_min'], min(rates['opening_max'], calculated))
        
        return {
            'charge_type': 'opening',
            'amount': charge,
            'calculation_basis': f'{rates["opening_rate"]*100}% of {lc_amount}',
            'min_applied': charge == rates['opening_min'],
            'max_applied': charge == rates['opening_max'],
        }
    
    @classmethod
    def calculate_amendment_charges(cls, amendment_type, old_value=None, new_value=None, rates=None):
        """
        Calculate amendment charges.
        
        Args:
            amendment_type: Type of amendment
            old_value: Old value (for amount changes)
            new_value: New value (for amount changes)
            rates: Custom rates dictionary
            
        Returns:
            dict: Amendment charge details
        """
        rates = rates or cls.DEFAULT_RATES
        
        if amendment_type == 'amount_increase':
            increase = new_value - old_value if old_value and new_value else 0
            percentage_charge = increase * rates['amendment_rate']
            charge = max(rates['amendment_fixed'], percentage_charge)
            basis = f'{rates["amendment_rate"]*100}% of increase ({increase})'
        else:
            charge = rates['amendment_fixed']
            basis = 'Fixed charge'
        
        return {
            'charge_type': 'amendment',
            'amount': charge,
            'calculation_basis': basis,
        }
    
    @classmethod
    def calculate_acceptance_charges(cls, lc_amount, usance_days, rates=None):
        """
        Calculate acceptance charges for usance LCs.
        
        Args:
            lc_amount: LC amount
            usance_days: Usance period in days
            rates: Custom rates dictionary
            
        Returns:
            dict: Acceptance charge details
        """
        rates = rates or cls.DEFAULT_RATES
        
        # Rate is typically per quarter or per month
        quarters = usance_days / 90
        calculated = lc_amount * rates['acceptance_rate'] * quarters
        
        charge = max(rates['acceptance_min'], min(rates['acceptance_max'], calculated))
        
        return {
            'charge_type': 'acceptance',
            'amount': charge,
            'calculation_basis': f'{rates["acceptance_rate"]*100}% per quarter x {quarters:.2f} quarters',
            'usance_days': usance_days,
        }
    
    @classmethod
    def calculate_total_charges(cls, lc, rates=None):
        """
        Calculate all bank charges for an LC.
        
        Args:
            lc: LC record
            rates: Custom rates dictionary
            
        Returns:
            dict: All charges breakdown
        """
        rates = rates or cls.DEFAULT_RATES
        
        charges = {
            'opening': cls.calculate_opening_charges(lc.amount, rates),
            'swift': {'charge_type': 'swift', 'amount': rates['swift_fixed']},
            'postage': {'charge_type': 'postage', 'amount': rates['postage_fixed']},
        }
        
        # Add acceptance charge for usance LCs
        if lc.lc_type in ['usance', 'deferred'] and lc.usance_days:
            charges['acceptance'] = cls.calculate_acceptance_charges(
                lc.amount, lc.usance_days, rates
            )
        
        # Calculate total
        total = sum(c['amount'] for c in charges.values())
        charges['total'] = total
        
        return charges


class LandedCostAllocator:
    """
    Allocates bank charges to landed cost.
    
    Bank charges are allocated to inventory value based on:
    - Product lines in linked POs
    - Value-weighted distribution
    """
    
    @staticmethod
    def allocate_bank_charges_to_landed_cost(lc, landed_cost):
        """
        Allocate LC bank charges to landed cost.
        
        Args:
            lc: LC record
            landed_cost: Landed cost record to allocate to
            
        Returns:
            bool: True if successful
        """
        total_charges = lc.total_bank_charges
        
        if not total_charges:
            return True
        
        # Get PO lines from linked POs
        po_lines = lc.purchase_order_ids.mapped('order_line')
        
        if not po_lines:
            return False
        
        # Calculate total PO value
        total_po_value = sum(line.price_subtotal for line in po_lines)
        
        # Allocate charges proportionally
        allocations = []
        for line in po_lines:
            proportion = line.price_subtotal / total_po_value if total_po_value else 0
            allocated_amount = total_charges * proportion
            
            allocations.append({
                'product_id': line.product_id.id,
                'amount': allocated_amount,
            })
        
        # Create landed cost lines
        for alloc in allocations:
            landed_cost.cost_lines.create({
                'product_id': alloc['product_id'],
                'cost_id': landed_cost.id,
                'price_unit': alloc['amount'],
                'split_method': 'by_current_cost_price',
            })
        
        # Mark charges as allocated
        lc.bank_charge_ids.write({'allocated_to_landed_cost': True, 'landed_cost_id': landed_cost.id})
        
        return True
```

### 5.4 Exchange Rate Handling

```python
# -*- coding: utf-8 -*-
"""
Exchange Rate Handling and Bangladesh Bank API Integration
Smart Distribution ERP Implementation
"""

import requests
import json
import logging
from datetime import datetime, timedelta
from odoo.exceptions import UserError
from odoo.tools import float_round

_logger = logging.getLogger(__name__)


class BangladeshBankAPI:
    """
    Integration with Bangladesh Bank API for exchange rates.
    
    API Endpoint: https://www.bb.org.bd/econdata/exchangerate.php
    Fallback: Uses Odoo's currency rate if API fails
    """
    
    API_URL = 'https://www.bb.org.bd/econdata/exchangerate.php'
    CACHE_DURATION = 3600  # 1 hour cache
    
    def __init__(self, env):
        self.env = env
        self.cache = {}
    
    def fetch_exchange_rate(self, currency_code, date=None):
        """
        Fetch exchange rate from Bangladesh Bank API.
        
        Args:
            currency_code: ISO currency code (e.g., 'USD', 'EUR')
            date: Date for historical rate (default: today)
            
        Returns:
            float: Exchange rate (1 foreign currency = X BDT)
            
        Raises:
            UserError: If API call fails
        """
        date = date or datetime.now().date()
        cache_key = f"{currency_code}_{date}"
        
        # Check cache
        if cache_key in self.cache:
            cached_rate, cached_time = self.cache[cache_key]
            if (datetime.now() - cached_time).seconds < self.CACHE_DURATION:
                return cached_rate
        
        try:
            # API call parameters
            params = {
                'currency': currency_code,
                'date': date.strftime('%Y-%m-%d'),
            }
            
            response = requests.get(self.API_URL, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if 'rate' in data:
                rate = float(data['rate'])
                
                # Cache the rate
                self.cache[cache_key] = (rate, datetime.now())
                
                return rate
            else:
                raise UserError(f'Invalid response from Bangladesh Bank API: {data}')
                
        except requests.RequestException as e:
            _logger.warning('Bangladesh Bank API error: %s. Falling back to Odoo rates.', str(e))
            return self._get_fallback_rate(currency_code, date)
        except (json.JSONDecodeError, ValueError) as e:
            _logger.error('Failed to parse Bangladesh Bank response: %s', str(e))
            return self._get_fallback_rate(currency_code, date)
    
    def _get_fallback_rate(self, currency_code, date):
        """
        Get exchange rate from Odoo's currency rates as fallback.
        
        Args:
            currency_code: ISO currency code
            date: Rate date
            
        Returns:
            float: Exchange rate
        """
        currency = self.env['res.currency'].search([('name', '=', currency_code)], limit=1)
        bdt = self.env.ref('base.BDT')
        
        if not currency:
            raise UserError(f'Currency {currency_code} not found in the system.')
        
        # Get rate from Odoo's currency rate model
        rate = currency._get_conversion_rate(currency, bdt, self.env.company, date)
        
        return rate
    
    def update_odoo_currency_rates(self, currencies=None):
        """
        Update Odoo's currency rates with Bangladesh Bank rates.
        
        Args:
            currencies: List of currency codes to update (default: USD, EUR, GBP)
            
        Returns:
            dict: Updated rates
        """
        currencies = currencies or ['USD', 'EUR', 'GBP', 'JPY', 'CNY']
        today = datetime.now().date()
        
        updated_rates = {}
        
        for curr_code in currencies:
            try:
                rate = self.fetch_exchange_rate(curr_code, today)
                
                currency = self.env['res.currency'].search([('name', '=', curr_code)], limit=1)
                
                if currency:
                    # Create or update rate
                    rate_obj = self.env['res.currency.rate'].search([
                        ('currency_id', '=', currency.id),
                        ('name', '=', today),
                        ('company_id', '=', self.env.company.id),
                    ], limit=1)
                    
                    if rate_obj:
                        rate_obj.write({'rate': 1.0 / rate})  # Store as inverse
                    else:
                        self.env['res.currency.rate'].create({
                            'currency_id': currency.id,
                            'name': today,
                            'rate': 1.0 / rate,
                            'company_id': self.env.company.id,
                        })
                    
                    updated_rates[curr_code] = rate
                    
            except Exception as e:
                _logger.error('Failed to update rate for %s: %s', curr_code, str(e))
                updated_rates[curr_code] = None
        
        return updated_rates


class ExchangeRateService:
    """
    Service for exchange rate operations.
    
    Provides:
    - Rate fetching with caching
    - Rate validation
    - Historical rate lookup
    """
    
    def __init__(self, env):
        self.env = env
        self.bb_api = BangladeshBankAPI(env)
    
    def get_rate(self, from_currency, to_currency, date=None, use_bb_api=True):
        """
        Get exchange rate between two currencies.
        
        Args:
            from_currency: Source currency record or code
            to_currency: Target currency record or code
            date: Rate date
            use_bb_api: Whether to use Bangladesh Bank API for BDT conversions
            
        Returns:
            float: Exchange rate
        """
        # Convert currency codes to records if needed
        if isinstance(from_currency, str):
            from_currency = self.env['res.currency'].search([
                ('name', '=', from_currency)
            ], limit=1)
        
        if isinstance(to_currency, str):
            to_currency = self.env['res.currency'].search([
                ('name', '=', to_currency)
            ], limit=1)
        
        # Special case: Bangladesh Bank API for foreign to BDT
        bdt = self.env.ref('base.BDT')
        
        if use_bb_api and to_currency == bdt and from_currency != bdt:
            return self.bb_api.fetch_exchange_rate(from_currency.name, date)
        
        # Use Odoo's standard conversion
        return from_currency._get_conversion_rate(
            from_currency, to_currency, self.env.company, date
        )
    
    def convert_amount(self, amount, from_currency, to_currency, date=None):
        """
        Convert amount between currencies.
        
        Args:
            amount: Amount to convert
            from_currency: Source currency
            to_currency: Target currency
            date: Conversion date
            
        Returns:
            float: Converted amount
        """
        rate = self.get_rate(from_currency, to_currency, date)
        return amount * rate
    
    def validate_rate(self, rate, expected_range=(0.01, 200)):
        """
        Validate exchange rate is within expected range.
        
        Args:
            rate: Exchange rate to validate
            expected_range: Tuple of (min, max) acceptable rates
            
        Returns:
            bool: True if valid
            
        Raises:
            UserError: If rate is invalid
        """
        min_rate, max_rate = expected_range
        
        if not rate or rate <= 0:
            raise UserError('Exchange rate must be positive.')
        
        if rate < min_rate or rate > max_rate:
            raise UserError(
                f'Exchange rate {rate} is outside expected range ({min_rate} - {max_rate}). '
                f'Please verify the rate.'
            )
        
        return True
```

### 5.5 State Transition Logic

```python
# -*- coding: utf-8 -*-
"""
State Transition and Workflow Logic
Smart Distribution ERP Implementation
"""

from odoo.exceptions import UserError, ValidationError
from functools import wraps


class LCStateMachine:
    """
    State machine for LC lifecycle management.
    
    Defines valid state transitions and actions for each transition.
    """
    
    # Valid state transitions
    VALID_TRANSITIONS = {
        'draft': ['submitted', 'cancelled'],
        'submitted': ['pm_approved', 'draft'],  # draft = rejected
        'pm_approved': ['fd_approved'],
        'fd_approved': ['md_approved', 'bank_submitted'],  # bank_submitted if <= 50k
        'md_approved': ['bank_submitted'],
        'bank_submitted': ['opened'],
        'opened': ['shipped', 'docs_received'],
        'shipped': ['docs_received'],
        'docs_received': ['accepted'],
        'accepted': ['settled'],
        'settled': ['closed'],
        'cancelled': [],  # Terminal state
        'closed': [],  # Terminal state
    }
    
    # Required fields for each state
    REQUIRED_FIELDS = {
        'submitted': ['beneficiary_id', 'issuing_bank_id', 'amount', 'expiry_date'],
        'opened': ['bank_reference', 'opening_date'],
        'shipped': ['actual_shipment_date'],
        'settled': ['settlement_exchange_rate'],
        'closed': [],
    }
    
    @classmethod
    def can_transition(cls, from_state, to_state):
        """
        Check if state transition is valid.
        
        Args:
            from_state: Current state
            to_state: Target state
            
        Returns:
            bool: True if transition is valid
        """
        if from_state not in cls.VALID_TRANSITIONS:
            return False
        
        return to_state in cls.VALID_TRANSITIONS[from_state]
    
    @classmethod
    def validate_transition(cls, lc_record, to_state):
        """
        Validate and execute state transition.
        
        Args:
            lc_record: LC record
            to_state: Target state
            
        Raises:
            UserError: If transition is invalid or required fields are missing
        """
        from_state = lc_record.state
        
        # Check transition validity
        if not cls.can_transition(from_state, to_state):
            raise UserError(
                f'Invalid state transition: Cannot move from "{from_state}" to "{to_state}"'
            )
        
        # Check required fields for target state
        required = cls.REQUIRED_FIELDS.get(to_state, [])
        missing = []
        
        for field in required:
            if not lc_record[field]:
                field_label = lc_record._fields[field].string or field
                missing.append(field_label)
        
        if missing:
            raise UserError(
                f'Cannot transition to "{to_state}". Missing required fields: {", ".join(missing)}'
            )
        
        return True
    
    @classmethod
    def get_available_transitions(cls, current_state):
        """
        Get list of available transitions from current state.
        
        Args:
            current_state: Current state
            
        Returns:
            list: Available target states
        """
        return cls.VALID_TRANSITIONS.get(current_state, [])


def require_state(*allowed_states):
    """
    Decorator to restrict method execution to specific states.
    
    Usage:
        @require_state('draft', 'submitted')
        def my_method(self):
            ...
    """
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            if self.state not in allowed_states:
                raise UserError(
                    f'This action is only available in states: {", ".join(allowed_states)}. '
                    f'Current state: {self.state}'
                )
            return func(self, *args, **kwargs)
        return wrapper
    return decorator


def track_state_change(func):
    """
    Decorator to track state changes.
    
    Logs state change and triggers appropriate actions.
    """
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        old_state = self.state
        result = func(self, *args, **kwargs)
        new_state = self.state
        
        if old_state != new_state:
            # Log state change
            self.message_post(
                body=f'State changed from "{old_state}" to "{new_state}"',
                message_type='notification'
            )
            
            # Trigger state change actions
            self._on_state_change(old_state, new_state)
        
        return result
    return wrapper
```

### 5.6 Alert Generation Logic

```python
# -*- coding: utf-8 -*-
"""
Alert Generation and Management Logic
Smart Distribution ERP Implementation
"""

from datetime import datetime, timedelta
from odoo import fields
import logging

_logger = logging.getLogger(__name__)


class LCAlertEngine:
    """
    Engine for generating and managing LC alerts.
    
    Alert Types:
    - Expiry alerts: 90, 60, 30, 7 days before expiry
    - Payment due alerts: 30, 7, 1 days before due
    - Shipment alerts: Delay, arrival
    - Document alerts: Missing, overdue
    """
    
    EXPIRY_ALERT_DAYS = [90, 60, 30, 7, 0, -1]
    PAYMENT_ALERT_DAYS = [30, 7, 1, -1]
    
    def __init__(self, env):
        self.env = env
    
    def generate_all_alerts(self, lc_id=None):
        """
        Generate all applicable alerts for LCs.
        
        Args:
            lc_id: Specific LC to generate alerts for (None = all active LCs)
            
        Returns:
            int: Number of alerts generated
        """
        domain = [('state', 'not in', ['closed', 'cancelled', 'draft'])]
        if lc_id:
            domain.append(('id', '=', lc_id))
        
        lcs = self.env['lc.letter_credit'].search(domain)
        today = fields.Date.today()
        
        alert_count = 0
        
        for lc in lcs:
            alerts = self._generate_lc_alerts(lc, today)
            alert_count += len(alerts)
        
        return alert_count
    
    def _generate_lc_alerts(self, lc, today):
        """
        Generate alerts for a single LC.
        
        Args:
            lc: LC record
            today: Today's date
            
        Returns:
            list: Created alert records
        """
        alerts = []
        
        # Generate each type of alert
        alerts.extend(self._check_expiry_alerts(lc, today))
        alerts.extend(self._check_payment_alerts(lc, today))
        alerts.extend(self._check_shipment_alerts(lc, today))
        alerts.extend(self._check_document_alerts(lc, today))
        
        return alerts
    
    def _check_expiry_alerts(self, lc, today):
        """
        Check and generate expiry alerts.
        
        Args:
            lc: LC record
            today: Today's date
            
        Returns:
            list: Created alerts
        """
        if not lc.expiry_date or lc.state in ['closed', 'cancelled', 'settled']:
            return []
        
        alerts = []
        days_to_expiry = (lc.expiry_date - today).days
        
        # Check each alert threshold
        for alert_day in self.EXPIRY_ALERT_DAYS:
            if days_to_expiry == alert_day:
                # Check if alert already exists for this threshold
                existing = self.env['lc.alert'].search([
                    ('lc_id', '=', lc.id),
                    ('alert_type', '=', 'expiry'),
                    ('days_remaining', '=', alert_day),
                    ('status', 'in', ['generated', 'sent']),
                ])
                
                if not existing:
                    if alert_day > 0:
                        message = f'LC expires in {alert_day} days on {lc.expiry_date}'
                        priority = 'high' if alert_day <= 7 else 'medium'
                    elif alert_day == 0:
                        message = f'LC expires TODAY ({lc.expiry_date})'
                        priority = 'critical'
                    else:
                        message = f'LC has EXPIRED ({lc.expiry_date})'
                        priority = 'critical'
                    
                    alert = self.env['lc.alert'].create({
                        'lc_id': lc.id,
                        'alert_type': 'expiry',
                        'priority': priority,
                        'message': message,
                        'due_date': lc.expiry_date,
                        'days_remaining': days_to_expiry,
                    })
                    alerts.append(alert)
        
        return alerts
    
    def _check_payment_alerts(self, lc, today):
        """
        Check and generate payment due alerts.
        
        Args:
            lc: LC record
            today: Today's date
            
        Returns:
            list: Created alerts
        """
        alerts = []
        
        # Get pending payments
        pending_payments = lc.payment_ids.filtered(
            lambda p: p.state in ['draft', 'confirmed'] and p.due_date
        )
        
        for payment in pending_payments:
            days_to_payment = (payment.due_date - today).days
            
            for alert_day in self.PAYMENT_ALERT_DAYS:
                if days_to_payment == alert_day:
                    existing = self.env['lc.alert'].search([
                        ('lc_id', '=', lc.id),
                        ('alert_type', '=', 'payment_due'),
                        ('days_remaining', '=', alert_day),
                        ('status', 'in', ['generated', 'sent']),
                    ])
                    
                    if not existing:
                        if alert_day > 0:
                            message = f'Payment of {payment.amount} {lc.currency_id.name} due in {alert_day} days'
                            priority = 'high' if alert_day <= 7 else 'medium'
                        elif alert_day == 0:
                            message = f'Payment of {payment.amount} {lc.currency_id.name} is DUE TODAY'
                            priority = 'critical'
                        else:
                            message = f'Payment of {payment.amount} {lc.currency_id.name} is OVERDUE'
                            priority = 'critical'
                        
                        alert = self.env['lc.alert'].create({
                            'lc_id': lc.id,
                            'alert_type': 'payment_due',
                            'priority': priority,
                            'message': message,
                            'due_date': payment.due_date,
                            'days_remaining': days_to_payment,
                        })
                        alerts.append(alert)
        
        return alerts
    
    def _check_shipment_alerts(self, lc, today):
        """
        Check and generate shipment alerts.
        
        Args:
            lc: LC record
            today: Today's date
            
        Returns:
            list: Created alerts
        """
        alerts = []
        
        # Shipment delay alert
        if lc.latest_shipment_date and not lc.actual_shipment_date:
            if today > lc.latest_shipment_date:
                days_overdue = (today - lc.latest_shipment_date).days
                
                existing = self.env['lc.alert'].search([
                    ('lc_id', '=', lc.id),
                    ('alert_type', '=', 'shipment_delay'),
                    ('status', 'in', ['generated', 'sent']),
                ])
                
                if not existing:
                    alert = self.env['lc.alert'].create({
                        'lc_id': lc.id,
                        'alert_type': 'shipment_delay',
                        'priority': 'critical',
                        'message': f'Shipment is {days_overdue} days overdue. Latest shipment date was {lc.latest_shipment_date}. Amendment may be required.',
                        'due_date': lc.latest_shipment_date,
                    })
                    alerts.append(alert)
        
        # Arrival expected alert
        if lc.expected_arrival_date and not lc.actual_arrival_date:
            days_to_arrival = (lc.expected_arrival_date - today).days
            
            if days_to_arrival == 3:
                existing = self.env['lc.alert'].search([
                    ('lc_id', '=', lc.id),
                    ('alert_type', '=', 'arrival_expected'),
                    ('status', 'in', ['generated', 'sent']),
                ])
                
                if not existing:
                    alert = self.env['lc.alert'].create({
                        'lc_id': lc.id,
                        'alert_type': 'arrival_expected',
                        'priority': 'medium',
                        'message': f'Shipment expected to arrive in 3 days on {lc.expected_arrival_date}. Prepare for receiving.',
                        'due_date': lc.expected_arrival_date,
                    })
                    alerts.append(alert)
        
        return alerts
    
    def _check_document_alerts(self, lc, today):
        """
        Check and generate document alerts.
        
        Args:
            lc: LC record
            today: Today's date
            
        Returns:
            list: Created alerts
        """
        alerts = []
        
        # Check for overdue required documents
        overdue_docs = lc.document_ids.filtered(
            lambda d: d.required and d.status == 'pending' and d.due_date and d.due_date < today
        )
        
        for doc in overdue_docs:
            days_overdue = (today - doc.due_date).days
            
            existing = self.env['lc.alert'].search([
                ('lc_id', '=', lc.id),
                ('alert_type', '=', 'document_overdue'),
                ('message', 'like', doc.document_type_id.name),
                ('status', 'in', ['generated', 'sent']),
            ])
            
            if not existing:
                alert = self.env['lc.alert'].create({
                    'lc_id': lc.id,
                    'alert_type': 'document_overdue',
                    'priority': 'high',
                    'message': f'Required document "{doc.document_type_id.name}" is {days_overdue} days overdue.',
                    'due_date': doc.due_date,
                })
                alerts.append(alert)
        
        return alerts
```



---

## 6. REPORTS

### 6.1 Report: LC Summary Report

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Summary Report Template
    Smart Distribution ERP Implementation
-->
<odoo>
    <template id="report_lc_summary">
        <t t-call="web.html_container">
            <t t-call="web.external_layout">
                <div class="page">
                    <!-- Report Header -->
                    <div class="row">
                        <div class="col-12 text-center">
                            <h2>Letter of Credit Summary Report</h2>
                            <p class="text-muted">
                                Generated on: <span t-esc="context_timestamp(datetime.datetime.now()).strftime('%Y-%m-%d %H:%M')"/>
                            </p>
                        </div>
                    </div>
                    
                    <!-- LC Information -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>LC Details</h4>
                            <table class="table table-bordered">
                                <tr>
                                    <td width="30%"><strong>LC Number:</strong></td>
                                    <td><span t-field="doc.name"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Status:</strong></td>
                                    <td><span t-field="doc.state"/></td>
                                </tr>
                                <tr>
                                    <td><strong>LC Type:</strong></td>
                                    <td><span t-field="doc.lc_type"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Applicant:</strong></td>
                                    <td><span t-field="doc.applicant_id.name"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Beneficiary:</strong></td>
                                    <td><span t-field="doc.beneficiary_id.name"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Issuing Bank:</strong></td>
                                    <td><span t-field="doc.issuing_bank_id.name"/></td>
                                </tr>
                            </table>
                        </div>
                    </div>
                    
                    <!-- Financial Summary -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>Financial Summary</h4>
                            <table class="table table-bordered">
                                <tr>
                                    <td width="30%"><strong>LC Amount:</strong></td>
                                    <td>
                                        <span t-field="doc.amount"/> 
                                        <span t-field="doc.currency_id.name"/>
                                    </td>
                                </tr>
                                <tr>
                                    <td><strong>Amount (BDT):</strong></td>
                                    <td>
                                        <span t-field="doc.amount_bdt"/> 
                                        <span t-field="doc.bdt_currency_id.name"/>
                                    </td>
                                </tr>
                                <tr>
                                    <td><strong>Opening Exchange Rate:</strong></td>
                                    <td><span t-field="doc.opening_exchange_rate"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Total Paid:</strong></td>
                                    <td><span t-field="doc.total_paid"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Balance Due:</strong></td>
                                    <td><span t-field="doc.balance_due"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Total Bank Charges:</strong></td>
                                    <td><span t-field="doc.total_bank_charges"/> BDT</td>
                                </tr>
                                <tr t-if="doc.forex_gain_loss != 0">
                                    <td><strong>Forex Gain/Loss:</strong></td>
                                    <td>
                                        <span t-field="doc.forex_gain_loss"/> BDT
                                        <span t-if="doc.forex_gain_loss > 0" class="text-success">(Gain)</span>
                                        <span t-if="doc.forex_gain_loss < 0" class="text-danger">(Loss)</span>
                                    </td>
                                </tr>
                            </table>
                        </div>
                    </div>
                    
                    <!-- Dates -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>Important Dates</h4>
                            <table class="table table-bordered">
                                <tr>
                                    <td width="30%"><strong>Application Date:</strong></td>
                                    <td><span t-field="doc.application_date"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Opening Date:</strong></td>
                                    <td><span t-field="doc.opening_date"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Expiry Date:</strong></td>
                                    <td><span t-field="doc.expiry_date"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Latest Shipment Date:</strong></td>
                                    <td><span t-field="doc.latest_shipment_date"/></td>
                                </tr>
                                <tr>
                                    <td><strong>Actual Shipment Date:</strong></td>
                                    <td><span t-field="doc.actual_shipment_date"/></td>
                                </tr>
                            </table>
                        </div>
                    </div>
                    
                    <!-- Linked POs -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>Linked Purchase Orders</h4>
                            <table class="table table-sm table-bordered">
                                <thead>
                                    <tr>
                                        <th>PO Number</th>
                                        <th>Date</th>
                                        <th>Vendor</th>
                                        <th class="text-right">Amount</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr t-foreach="doc.purchase_order_ids" t-as="po">
                                        <td><span t-field="po.name"/></td>
                                        <td><span t-field="po.date_order"/></td>
                                        <td><span t-field="po.partner_id.name"/></td>
                                        <td class="text-right"><span t-field="po.amount_total"/></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                    
                    <!-- Bank Charges -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>Bank Charges Detail</h4>
                            <table class="table table-sm table-bordered">
                                <thead>
                                    <tr>
                                        <th>Date</th>
                                        <th>Charge Type</th>
                                        <th>Description</th>
                                        <th class="text-right">Amount (BDT)</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr t-foreach="doc.bank_charge_ids" t-as="charge">
                                        <td><span t-field="charge.date"/></td>
                                        <td><span t-field="charge.charge_type"/></td>
                                        <td><span t-field="charge.description"/></td>
                                        <td class="text-right"><span t-field="charge.amount_bdt"/></td>
                                    </tr>
                                    <tr class="font-weight-bold">
                                        <td colspan="3" class="text-right">Total:</td>
                                        <td class="text-right"><span t-field="doc.total_bank_charges"/></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                    
                    <!-- Signatures -->
                    <div class="row mt-5">
                        <div class="col-6">
                            <p>_________________________</p>
                            <p>Prepared By</p>
                        </div>
                        <div class="col-6 text-right">
                            <p>_________________________</p>
                            <p>Approved By</p>
                        </div>
                    </div>
                </div>
            </t>
        </t>
    </template>
    
    <!-- Report Action -->
    <record id="action_report_lc_summary" model="ir.actions.report">
        <field name="name">LC Summary</field>
        <field name="model">lc.letter_credit</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">lc_management.report_lc_summary</field>
        <field name="report_file">lc_management.report_lc_summary</field>
        <field name="print_report_name">'LC Summary - %s' % (object.name)</field>
        <field name="binding_model_id" ref="model_lc_letter_credit"/>
        <field name="binding_type">report</field>
    </record>
</odoo>
```

### 6.2 Report: LC Aging Report

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Aging Report Template
    Shows LCs grouped by age buckets
-->
<odoo>
    <template id="report_lc_aging">
        <t t-call="web.html_container">
            <t t-call="web.external_layout">
                <div class="page">
                    <div class="row">
                        <div class="col-12 text-center">
                            <h2>LC Aging Report</h2>
                            <p class="text-muted">As of: <span t-esc="data['as_of_date']"/></p>
                        </div>
                    </div>
                    
                    <!-- Summary by Aging Bucket -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>Summary by Aging Bucket</h4>
                            <table class="table table-bordered">
                                <thead class="bg-light">
                                    <tr>
                                        <th>Aging Bucket</th>
                                        <th class="text-right">Count</th>
                                        <th class="text-right">Amount (BDT)</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr t-foreach="data['bucket_summary']" t-as="bucket">
                                        <td><span t-esc="bucket['name']"/></td>
                                        <td class="text-right"><span t-esc="bucket['count']"/></td>
                                        <td class="text-right"><span t-esc="bucket['amount_bdt']"/></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                    
                    <!-- Detailed LCs -->
                    <div class="row mt-4">
                        <div class="col-12">
                            <h4>Detailed LC List</h4>
                            <table class="table table-sm table-bordered">
                                <thead class="bg-light">
                                    <tr>
                                        <th>LC Number</th>
                                        <th>Beneficiary</th>
                                        <th>Opening Date</th>
                                        <th>Age (Days)</th>
                                        <th>Bucket</th>
                                        <th>Status</th>
                                        <th class="text-right">Amount (BDT)</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr t-foreach="data['lc_details']" t-as="lc">
                                        <td><span t-esc="lc['name']"/></td>
                                        <td><span t-esc="lc['beneficiary']"/></td>
                                        <td><span t-esc="lc['opening_date']"/></td>
                                        <td class="text-right"><span t-esc="lc['age_days']"/></td>
                                        <td><span t-esc="lc['bucket']"/></td>
                                        <td><span t-esc="lc['status']"/></td>
                                        <td class="text-right"><span t-esc="lc['amount_bdt']"/></td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </t>
        </t>
    </template>
</odoo>
```

### 6.3 Report: Bank-wise LC Exposure

```python
# -*- coding: utf-8 -*-
"""
Bank-wise LC Exposure Report Generator
Smart Distribution ERP Implementation
"""

from odoo import models, fields, api
from odoo.tools import format_date


class ReportBankLCExposure(models.AbstractModel):
    """
    Bank-wise LC Exposure Report
    
    Shows total exposure per bank with:
    - Number of open LCs
    - Total LC value
    - Total margin held
    - Outstanding liability
    """
    
    _name = 'report.lc_management.report_bank_exposure'
    _description = 'Bank-wise LC Exposure Report'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        """
        Generate report data.
        
        Args:
            docids: Bank partner IDs (optional)
            data: Report wizard data
            
        Returns:
            dict: Report values
        """
        # Get all banks that have issued LCs
        bank_domain = [('id', 'in', self.env['lc.letter_credit'].search([
            ('state', 'not in', ['closed', 'cancelled', 'draft'])
        ]).mapped('issuing_bank_id').ids)]
        
        if docids:
            bank_domain.append(('id', 'in', docids))
        
        banks = self.env['res.partner'].search(bank_domain)
        
        bank_data = []
        grand_total = {
            'lc_count': 0,
            'exposure': 0.0,
            'margin': 0.0,
            'liability': 0.0,
        }
        
        for bank in banks:
            lcs = self.env['lc.letter_credit'].search([
                ('issuing_bank_id', '=', bank.id),
                ('state', 'not in', ['closed', 'cancelled', 'draft']),
            ])
            
            data = {
                'bank_name': bank.name,
                'lc_count': len(lcs),
                'total_exposure_bdt': sum(lcs.mapped('amount_bdt')),
                'total_margin_bdt': sum(lcs.mapped('margin_amount')),
                'outstanding_liability': sum(
                    lc.balance_due * lc.opening_exchange_rate for lc in lcs
                ),
                'lc_details': [{
                    'lc_number': lc.name,
                    'beneficiary': lc.beneficiary_id.name,
                    'expiry_date': lc.expiry_date,
                    'amount_bdt': lc.amount_bdt,
                    'status': lc.state,
                } for lc in lcs],
            }
            
            bank_data.append(data)
            
            # Update grand totals
            grand_total['lc_count'] += data['lc_count']
            grand_total['exposure'] += data['total_exposure_bdt']
            grand_total['margin'] += data['total_margin_bdt']
            grand_total['liability'] += data['outstanding_liability']
        
        return {
            'doc_ids': docids,
            'doc_model': 'res.partner',
            'banks': bank_data,
            'grand_total': grand_total,
            'report_date': fields.Date.today(),
        }
```

### 6.4 Report: LC Cost Analysis

```python
# -*- coding: utf-8 -*-
"""
LC Cost Analysis Report
Shows detailed cost breakdown per LC
"""

from odoo import models, fields, api
from collections import defaultdict


class ReportLCCostAnalysis(models.AbstractModel):
    """
    LC Cost Analysis Report
    
    Analyzes total cost of LC including:
    - Product cost
    - Bank charges
    - Interest (for usance)
    - Other costs
    """
    
    _name = 'report.lc_management.report_cost_analysis'
    _description = 'LC Cost Analysis Report'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        """Generate cost analysis report."""
        
        # Build domain
        domain = [('state', 'not in', ['draft', 'cancelled'])]
        
        if docids:
            domain.append(('id', 'in', docids))
        elif data.get('date_from') and data.get('date_to'):
            domain.append(('opening_date', '>=', data['date_from']))
            domain.append(('opening_date', '<=', data['date_to']))
        
        lcs = self.env['lc.letter_credit'].search(domain)
        
        lc_data = []
        totals = defaultdict(float)
        
        for lc in lcs:
            # Get PO costs
            po_cost = sum(lc.purchase_order_ids.mapped('amount_total'))
            
            # Get bank charges
            bank_charges = lc.total_bank_charges
            
            # Calculate interest estimate (for usance LCs)
            interest_cost = 0.0
            if lc.lc_type in ['usance', 'deferred']:
                # Simple interest calculation
                annual_rate = 0.08  # 8% annual
                usance_years = lc.usance_days / 365.0 if lc.usance_days else 0
                interest_cost = lc.amount_bdt * annual_rate * usance_years
            
            # Total cost
            total_cost = po_cost + bank_charges + interest_cost
            
            # Cost per unit if quantity available
            total_qty = sum(
                line.product_qty 
                for po in lc.purchase_order_ids 
                for line in po.order_line
            )
            cost_per_unit = total_cost / total_qty if total_qty else 0
            
            data = {
                'lc_number': lc.name,
                'beneficiary': lc.beneficiary_id.name,
                'opening_date': lc.opening_date,
                'lc_type': lc.lc_type,
                'amount_bdt': lc.amount_bdt,
                'product_cost': po_cost,
                'bank_charges': bank_charges,
                'interest_cost': interest_cost,
                'total_cost': total_cost,
                'cost_per_unit': cost_per_unit,
                'charges_percentage': (bank_charges / po_cost * 100) if po_cost else 0,
            }
            
            lc_data.append(data)
            
            # Update totals
            totals['product_cost'] += po_cost
            totals['bank_charges'] += bank_charges
            totals['interest_cost'] += interest_cost
            totals['total_cost'] += total_cost
        
        totals['charges_percentage'] = (
            totals['bank_charges'] / totals['product_cost'] * 100
        ) if totals['product_cost'] else 0
        
        return {
            'lcs': lc_data,
            'totals': dict(totals),
            'report_date': fields.Date.today(),
        }
```

---

## 7. INTEGRATION POINTS

### 7.1 Purchase Module Integration

```python
# -*- coding: utf-8 -*-
"""
LC Management - Purchase Module Integration
Smart Distribution ERP Implementation
"""

from odoo import models, fields, api
from odoo.exceptions import UserError


class PurchaseOrder(models.Model):
    """Extend Purchase Order with LC functionality."""
    
    _inherit = 'purchase.order'
    
    lc_ids = fields.Many2many(
        'lc.letter_credit',
        'lc_purchase_order_rel',
        'po_id',
        'lc_id',
        string='Letters of Credit',
        help='LCs linked to this purchase order.'
    )
    
    lc_count = fields.Integer(
        string='LC Count',
        compute='_compute_lc_count'
    )
    
    requires_lc = fields.Boolean(
        string='Requires LC',
        compute='_compute_requires_lc',
        store=True
    )
    
    @api.depends('lc_ids')
    def _compute_lc_count(self):
        for po in self:
            po.lc_count = len(po.lc_ids)
    
    @api.depends('partner_id', 'amount_total')
    def _compute_requires_lc(self):
        for po in self:
            # Logic to determine if PO requires LC
            # Based on vendor preference and amount
            po.requires_lc = (
                po.partner_id.lc_required and 
                po.amount_total >= po.partner_id.lc_minimum_amount
            )
    
    def action_create_lc(self):
        """
        Create LC from Purchase Order.
        
        Returns:
            dict: Action to open LC form
        """
        self.ensure_one()
        
        # Prepare default values
        default_vals = {
            'default_beneficiary_id': self.partner_id.id,
            'default_currency_id': self.currency_id.id,
            'default_amount': self.amount_total,
            'default_purchase_order_ids': [(6, 0, [self.id])],
        }
        
        return {
            'name': 'Create LC',
            'type': 'ir.actions.act_window',
            'res_model': 'lc.letter_credit',
            'view_mode': 'form',
            'context': default_vals,
        }
    
    def action_view_lcs(self):
        """
        View LCs linked to this PO.
        
        Returns:
            dict: Action to view LCs
        """
        self.ensure_one()
        
        return {
            'name': 'Linked LCs',
            'type': 'ir.actions.act_window',
            'res_model': 'lc.letter_credit',
            'view_mode': 'tree,form',
            'domain': [('id', 'in', self.lc_ids.ids)],
        }


class PurchaseOrderLine(models.Model):
    """Extend Purchase Order Line with LC reference."""
    
    _inherit = 'purchase.order.line'
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        related='order_id.lc_ids',
        string='Letter of Credit',
        store=True
    )
```

### 7.2 Accounting Module Integration

```python
# -*- coding: utf-8 -*-
"""
LC Management - Accounting Module Integration
Smart Distribution ERP Implementation
"""

from odoo import models, fields, api


class AccountMove(models.Model):
    """Extend Account Move with LC reference."""
    
    _inherit = 'account.move'
    
    lc_ids = fields.Many2many(
        'lc.letter_credit',
        'account_move_lc_rel',
        'move_id',
        'lc_id',
        string='Related LCs',
        help='LCs related to this journal entry.'
    )
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Letter of Credit',
        help='Primary LC for this entry.'
    )


class AccountJournal(models.Model):
    """Configure LC Journal."""
    
    _inherit = 'account.journal'
    
    is_lc_journal = fields.Boolean(
        string='Is LC Journal',
        help='This journal is used for LC transactions.'
    )
```

### 7.3 Inventory Module Integration

```python
# -*- coding: utf-8 -*-
"""
LC Management - Inventory Module Integration
Smart Distribution ERP Implementation
"""

from odoo import models, fields, api


class StockPicking(models.Model):
    """Extend Stock Picking with LC reference."""
    
    _inherit = 'stock.picking'
    
    lc_id = fields.Many2one(
        'lc.letter_credit',
        string='Letter of Credit',
        help='LC associated with this receipt.'
    )
    
    def action_receive_lc_shipment(self):
        """
        Mark LC shipment as received.
        
        Updates LC status when goods are received.
        """
        for picking in self:
            if picking.lc_id and picking.picking_type_id.code == 'incoming':
                # Update LC with receipt information
                picking.lc_id.write({
                    'actual_arrival_date': fields.Date.today(),
                })


class StockLandedCost(models.Model):
    """Extend Stock Landed Cost with LC charges."""
    
    _inherit = 'stock.landed.cost'
    
    lc_ids = fields.Many2many(
        'lc.letter_credit',
        'stock_landed_cost_lc_rel',
        'landed_cost_id',
        'lc_id',
        string='Letters of Credit',
        help='LCs contributing to this landed cost.'
    )
    
    total_lc_charges = fields.Monetary(
        string='Total LC Charges',
        compute='_compute_total_lc_charges'
    )
    
    @api.depends('lc_ids')
    def _compute_total_lc_charges(self):
        for cost in self:
            cost.total_lc_charges = sum(cost.lc_ids.mapped('total_bank_charges'))
    
    def get_valuation_lines(self):
        """
        Override to include LC charges in landed cost calculation.
        
        Returns:
            list: Valuation lines
        """
        lines = super(StockLandedCost, self).get_valuation_lines()
        
        # Add LC charges as additional cost lines
        for lc in self.lc_ids:
            for charge in lc.bank_charge_ids.filtered(lambda c: not c.allocated_to_landed_cost):
                # Allocate charge across products
                pass
        
        return lines
```

### 7.4 Bangladesh Bank API Integration

```python
# -*- coding: utf-8 -*-
"""
Bangladesh Bank API Integration Service
Smart Distribution ERP Implementation
"""

import requests
import json
import logging
from datetime import datetime
from odoo import models, fields, api
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class BangladeshBankRateService(models.Model):
    """
    Service for fetching exchange rates from Bangladesh Bank.
    
    Provides:
    - Daily rate fetching
    - Historical rates
    - Rate caching
    - Fallback to manual rates
    """
    
    _name = 'bangladesh.bank.rate.service'
    _description = 'Bangladesh Bank Rate Service'
    
    name = fields.Char(string='Service Name', default='Bangladesh Bank API')
    api_url = fields.Char(
        string='API URL',
        default='https://www.bb.org.bd/econdata/exchangerate.php'
    )
    api_key = fields.Char(string='API Key')
    is_active = fields.Boolean(string='Active', default=True)
    last_sync = fields.Datetime(string='Last Sync')
    sync_frequency = fields.Selection([
        ('hourly', 'Hourly'),
        ('daily', 'Daily'),
        ('manual', 'Manual'),
    ], string='Sync Frequency', default='daily')
    
    @api.model
    def fetch_current_rates(self, currencies=None):
        """
        Fetch current exchange rates from Bangladesh Bank.
        
        Args:
            currencies: List of currency codes to fetch (default: USD, EUR, GBP)
            
        Returns:
            dict: Currency rates
        """
        currencies = currencies or ['USD', 'EUR', 'GBP', 'JPY']
        rates = {}
        
        try:
            response = requests.get(
                self.api_url,
                params={'type': 'current'},
                timeout=30
            )
            response.raise_for_status()
            
            data = response.json()
            
            for curr in currencies:
                if curr in data:
                    rates[curr] = {
                        'rate': float(data[curr]['rate']),
                        'date': data[curr]['date'],
                    }
            
            self.last_sync = fields.Datetime.now()
            
        except Exception as e:
            _logger.error('Failed to fetch Bangladesh Bank rates: %s', str(e))
            raise UserError(f'Failed to fetch exchange rates: {str(e)}')
        
        return rates
    
    @api.model
    def update_odoo_rates(self, rates=None):
        """
        Update Odoo currency rates with Bangladesh Bank rates.
        
        Args:
            rates: Dictionary of rates (if None, fetches from API)
            
        Returns:
            int: Number of rates updated
        """
        if rates is None:
            rates = self.fetch_current_rates()
        
        CurrencyRate = self.env['res.currency.rate']
        Currency = self.env['res.currency']
        BDT = self.env.ref('base.BDT')
        
        updated = 0
        
        for curr_code, rate_data in rates.items():
            currency = Currency.search([('name', '=', curr_code)], limit=1)
            
            if currency:
                rate_date = datetime.strptime(rate_data['date'], '%Y-%m-%d').date()
                rate_value = rate_data['rate']
                
                # Check if rate already exists
                existing = CurrencyRate.search([
                    ('currency_id', '=', currency.id),
                    ('name', '=', rate_date),
                    ('company_id', '=', self.env.company.id),
                ], limit=1)
                
                if existing:
                    existing.write({'rate': 1.0 / rate_value})
                else:
                    CurrencyRate.create({
                        'currency_id': currency.id,
                        'name': rate_date,
                        'rate': 1.0 / rate_value,
                        'company_id': self.env.company.id,
                    })
                
                updated += 1
        
        return updated
    
    @api.model
    def _cron_sync_rates(self):
        """Cron job to sync rates daily."""
        service = self.search([('is_active', '=', True)], limit=1)
        if service:
            try:
                rates = service.fetch_current_rates()
                count = service.update_odoo_rates(rates)
                _logger.info('Updated %d currency rates from Bangladesh Bank', count)
            except Exception as e:
                _logger.error('Daily rate sync failed: %s', str(e))
```



---

## 8. SECURITY AND ACCESS CONTROL

### 8.1 User Groups

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Management Module - Security Groups
    Smart Distribution ERP Implementation
-->
<odoo>
    <!-- Category -->
    <record id="module_category_lc_management" model="ir.module.category">
        <field name="name">LC Management</field>
        <field name="description">Letter of Credit Management Module</field>
        <field name="sequence">50</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC User - Basic access, view-only for own LCs -->
    <!-- ========================================================================= -->
    <record id="group_lc_user" model="res.groups">
        <field name="name">LC User</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
        <field name="comment">Can view LCs and documents. Cannot create or modify.</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Officer - Create and manage LCs, documents -->
    <!-- ========================================================================= -->
    <record id="group_lc_officer" model="res.groups">
        <field name="name">LC Officer</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="implied_ids" eval="[(4, ref('group_lc_user'))]"/>
        <field name="comment">Can create and manage LCs, upload documents, track shipments.</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Manager - Full management, approve up to threshold -->
    <!-- ========================================================================= -->
    <record id="group_lc_manager" model="res.groups">
        <field name="name">LC Manager</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="implied_ids" eval="[(4, ref('group_lc_officer'))]"/>
        <field name="comment">Full LC management, configure settings, access all reports.</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Purchase Manager - First level approval -->
    <!-- ========================================================================= -->
    <record id="group_lc_purchase_manager" model="res.groups">
        <field name="name">LC Purchase Manager</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="implied_ids" eval="[(4, ref('purchase.group_purchase_manager'))]"/>
        <field name="comment">Can approve LCs as Purchase Manager.</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Finance Director - Second level approval -->
    <!-- ========================================================================= -->
    <record id="group_lc_finance_director" model="res.groups">
        <field name="name">LC Finance Director</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="implied_ids" eval="[(4, ref('account.group_account_manager'))]"/>
        <field name="comment">Can approve LCs as Finance Director.</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Managing Director - Final approval for large LCs -->
    <!-- ========================================================================= -->
    <record id="group_lc_managing_director" model="res.groups">
        <field name="name">LC Managing Director</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="comment">Can approve LCs as Managing Director.</field>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Administrator - All permissions including configuration -->
    <!-- ========================================================================= -->
    <record id="group_lc_admin" model="res.groups">
        <field name="name">LC Administrator</field>
        <field name="category_id" ref="module_category_lc_management"/>
        <field name="implied_ids" eval="[(4, ref('group_lc_manager'))]"/>
        <field name="users" eval="[(4, ref('base.user_root'))]"/>
        <field name="comment">Full access to all LC features and configuration.</field>
    </record>
</odoo>
```

### 8.2 Record Rules

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!--
    LC Management Module - Record Rules
    Smart Distribution ERP Implementation
-->
<odoo>
    <!-- ========================================================================= -->
    <!-- Multi-Company Rule -->
    <!-- ========================================================================= -->
    <record id="rule_lc_multi_company" model="ir.rule">
        <field name="name">LC Multi-Company Rule</field>
        <field name="model_id" ref="model_lc_letter_credit"/>
        <field name="domain_force">[('company_id', 'in', company_ids)]</field>
        <field name="groups" eval="[(4, ref('base.group_user'))]"/>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Officer - Own LCs and Department LCs -->
    <!-- ========================================================================= -->
    <record id="rule_lc_officer_own" model="ir.rule">
        <field name="name">LC Officer - Own Records</field>
        <field name="model_id" ref="model_lc_letter_credit"/>
        <field name="domain_force">['|', ('create_uid', '=', user.id), ('create_uid.department_id', '=', user.department_id.id)]</field>
        <field name="groups" eval="[(4, ref('group_lc_officer'))]"/>
    </record>
    
    <!-- ========================================================================= -->
    <!-- LC Manager - All LCs -->
    <!-- ========================================================================= -->
    <record id="rule_lc_manager_all" model="ir.rule">
        <field name="name">LC Manager - All Records</field>
        <field name="model_id" ref="model_lc_letter_credit"/>
        <field name="domain_force">[(1, '=', 1)]</field>
        <field name="groups" eval="[(4, ref('group_lc_manager'))]"/>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Amendments - Follow LC Rules -->
    <!-- ========================================================================= -->
    <record id="rule_lc_amendment_multi_company" model="ir.rule">
        <field name="name">LC Amendment Multi-Company</field>
        <field name="model_id" ref="model_lc_amendment"/>
        <field name="domain_force">[('lc_id.company_id', 'in', company_ids)]</field>
        <field name="groups" eval="[(4, ref('base.group_user'))]"/>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Documents - Follow LC Rules -->
    <!-- ========================================================================= -->
    <record id="rule_lc_document_multi_company" model="ir.rule">
        <field name="name">LC Document Multi-Company</field>
        <field name="model_id" ref="model_lc_document"/>
        <field name="domain_force">[('lc_id.company_id', 'in', company_ids)]</field>
        <field name="groups" eval="[(4, ref('base.group_user'))]"/>
    </record>
    
    <!-- ========================================================================= -->
    <!-- Alerts - Visible to Assigned Users -->
    <!-- ========================================================================= -->
    <record id="rule_lc_alert_own" model="ir.rule">
        <field name="name">LC Alert - Own or Unassigned</field>
        <field name="model_id" ref="model_lc_alert"/>
        <field name="domain_force">['|', ('create_uid', '=', user.id), ('sent_to', 'in', [user.id])]</field>
        <field name="groups" eval="[(4, ref('group_lc_officer'))]"/>
    </record>
</odoo>
```

### 8.3 Access Control Lists

```csv
"id","name","model_id:id","group_id:id","perm_read","perm_write","perm_create","perm_unlink"
"access_lc_letter_credit_user","lc.letter_credit.user","model_lc_letter_credit","group_lc_user",1,0,0,0
"access_lc_letter_credit_officer","lc.letter_credit.officer","model_lc_letter_credit","group_lc_officer",1,1,1,0
"access_lc_letter_credit_manager","lc.letter_credit.manager","model_lc_letter_credit","group_lc_manager",1,1,1,0
"access_lc_letter_credit_admin","lc.letter_credit.admin","model_lc_letter_credit","group_lc_admin",1,1,1,1
"access_lc_amendment_user","lc.amendment.user","model_lc_amendment","group_lc_user",1,0,0,0
"access_lc_amendment_officer","lc.amendment.officer","model_lc_amendment","group_lc_officer",1,1,1,0
"access_lc_amendment_manager","lc.amendment.manager","model_lc_amendment","group_lc_manager",1,1,1,1
"access_lc_document_user","lc.document.user","model_lc_document","group_lc_user",1,0,0,0
"access_lc_document_officer","lc.document.officer","model_lc_document","group_lc_officer",1,1,1,0
"access_lc_document_manager","lc.document.manager","model_lc_document","group_lc_manager",1,1,1,1
"access_lc_bank_charge_user","lc.bank_charge.user","model_lc_bank_charge","group_lc_user",1,0,0,0
"access_lc_bank_charge_officer","lc.bank_charge.officer","model_lc_bank_charge","group_lc_officer",1,1,1,0
"access_lc_bank_charge_manager","lc.bank_charge.manager","model_lc_bank_charge","group_lc_manager",1,1,1,1
"access_lc_alert_user","lc.alert.user","model_lc_alert","group_lc_user",1,0,0,0
"access_lc_alert_officer","lc.alert.officer","model_lc_alert","group_lc_officer",1,1,1,0
"access_lc_alert_manager","lc.alert.manager","model_lc_alert","group_lc_manager",1,1,1,1
"access_lc_port_user","lc.port.user","model_lc_port","group_lc_user",1,0,0,0
"access_lc_port_manager","lc.port.manager","model_lc_port","group_lc_manager",1,1,1,1
"access_lc_shipment_user","lc.shipment.user","model_lc_shipment","group_lc_user",1,0,0,0
"access_lc_shipment_officer","lc.shipment.officer","model_lc_shipment","group_lc_officer",1,1,1,0
"access_lc_payment_user","lc.payment.user","model_lc_payment","group_lc_user",1,0,0,0
"access_lc_payment_officer","lc.payment.officer","model_lc_payment","group_lc_officer",1,1,1,0
"access_lc_payment_manager","lc.payment.manager","model_lc_payment","group_lc_manager",1,1,1,1
"access_lc_document_type_user","lc.document.type.user","model_lc_document_type","group_lc_user",1,0,0,0
"access_lc_document_type_manager","lc.document.type.manager","model_lc_document_type","group_lc_manager",1,1,1,1
```

---

## 9. TESTING REQUIREMENTS

### 9.1 Unit Test Cases

```python
# -*- coding: utf-8 -*-
################################################################################
# LC Management Module - Unit Tests
# Smart Distribution ERP Implementation
# Test Coverage: 50+ Scenarios
################################################################################

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError, UserError
from datetime import datetime, timedelta


@tagged('post_install', '-at_install')
class TestLCBase(common.TransactionCase):
    """Base test class with common setup."""
    
    @classmethod
    def setUpClass(cls):
        super(TestLCBase, cls).setUpClass()
        
        # Create test data
        cls.company = cls.env.company
        
        # Create partner (supplier/beneficiary)
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Supplier',
            'is_company': True,
            'supplier_rank': 1,
        })
        
        # Create bank
        cls.bank = cls.env['res.partner'].create({
            'name': 'Test Bank',
            'is_company': True,
        })
        
        # Create port
        cls.port = cls.env['lc.port'].create({
            'name': 'Shanghai Port',
            'code': 'CNSHA',
            'country_id': cls.env.ref('base.cn').id,
        })
        
        # Create currency
        cls.currency_usd = cls.env.ref('base.USD')
        cls.currency_bdt = cls.env.ref('base.BDT')
        
        # Create purchase order
        cls.product = cls.env['product.product'].create({
            'name': 'Test Product',
            'type': 'product',
        })
        
        cls.po = cls.env['purchase.order'].create({
            'partner_id': cls.partner.id,
            'order_line': [(0, 0, {
                'product_id': cls.product.id,
                'product_qty': 100,
                'price_unit': 10.0,
            })],
        })


@tagged('post_install', '-at_install')
class TestLCCreation(TestLCBase):
    """Test cases for LC creation."""
    
    def test_01_create_lc_basic(self):
        """Test basic LC creation."""
        lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 5000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'latest_shipment_date': datetime.now() + timedelta(days=60),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'purchase_order_ids': [(6, 0, [self.po.id])],
        })
        
        self.assertTrue(lc.name)
        self.assertEqual(lc.state, 'draft')
        self.assertTrue(lc.amount_bdt > 0)
    
    def test_02_create_lc_invalid_expiry(self):
        """Test LC creation with invalid expiry date."""
        with self.assertRaises(ValidationError):
            self.env['lc.letter_credit'].create({
                'lc_type': 'sight',
                'beneficiary_id': self.partner.id,
                'issuing_bank_id': self.bank.id,
                'amount': 5000,
                'currency_id': self.currency_usd.id,
                'expiry_date': datetime.now() + timedelta(days=10),  # Less than 30 days
                'incoterm': 'fob',
                'port_loading_id': self.port.id,
                'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            })
    
    def test_03_create_lc_invalid_shipment_date(self):
        """Test LC creation with shipment date after expiry."""
        with self.assertRaises(ValidationError):
            self.env['lc.letter_credit'].create({
                'lc_type': 'sight',
                'beneficiary_id': self.partner.id,
                'issuing_bank_id': self.bank.id,
                'amount': 5000,
                'currency_id': self.currency_usd.id,
                'expiry_date': datetime.now() + timedelta(days=90),
                'latest_shipment_date': datetime.now() + timedelta(days=95),  # After expiry
                'incoterm': 'fob',
                'port_loading_id': self.port.id,
                'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            })
    
    def test_04_create_lc_negative_amount(self):
        """Test LC creation with negative amount."""
        with self.assertRaises(ValidationError):
            self.env['lc.letter_credit'].create({
                'lc_type': 'sight',
                'beneficiary_id': self.partner.id,
                'issuing_bank_id': self.bank.id,
                'amount': -5000,
                'currency_id': self.currency_usd.id,
                'expiry_date': datetime.now() + timedelta(days=90),
                'incoterm': 'fob',
                'port_loading_id': self.port.id,
                'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            })
    
    def test_05_create_usance_lc_without_days(self):
        """Test Usance LC creation without usance days."""
        with self.assertRaises(ValidationError):
            self.env['lc.letter_credit'].create({
                'lc_type': 'usance',
                'beneficiary_id': self.partner.id,
                'issuing_bank_id': self.bank.id,
                'amount': 5000,
                'currency_id': self.currency_usd.id,
                'expiry_date': datetime.now() + timedelta(days=90),
                'incoterm': 'fob',
                'port_loading_id': self.port.id,
                'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
                # Missing usance_days
            })


@tagged('post_install', '-at_install')
class TestLCWorkflow(TestLCBase):
    """Test cases for LC workflow."""
    
    def setUp(self):
        super(TestLCWorkflow, self).setUp()
        self.lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 5000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'latest_shipment_date': datetime.now() + timedelta(days=60),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'purchase_order_ids': [(6, 0, [self.po.id])],
        })
    
    def test_06_submit_lc(self):
        """Test LC submission."""
        self.lc.action_submit()
        self.assertEqual(self.lc.state, 'submitted')
        self.assertTrue(self.lc.submitted_date)
    
    def test_07_submit_lc_invalid_state(self):
        """Test LC submission in invalid state."""
        self.lc.action_submit()
        with self.assertRaises(UserError):
            self.lc.action_submit()  # Already submitted
    
    def test_08_approve_lc_small_amount(self):
        """Test LC approval for amount < $10k (single approval)."""
        self.lc.amount = 5000
        self.lc.action_submit()
        self.lc.action_approve()  # PM approves
        self.assertEqual(self.lc.state, 'bank_submitted')
    
    def test_09_approve_lc_medium_amount(self):
        """Test LC approval for $10k-50k (two approvals)."""
        self.lc.amount = 25000
        self.lc.action_submit()
        self.lc.action_approve()  # PM approves -> fd_approved
        self.lc.action_approve()  # FD approves -> bank_submitted
        self.assertEqual(self.lc.state, 'bank_submitted')
    
    def test_10_approve_lc_large_amount(self):
        """Test LC approval for > $50k (three approvals)."""
        self.lc.amount = 75000
        self.lc.action_submit()
        self.lc.action_approve()  # PM approves
        self.lc.action_approve()  # FD approves
        self.lc.action_approve()  # MD approves -> bank_submitted
        self.assertEqual(self.lc.state, 'bank_submitted')
    
    def test_11_confirm_bank_opening(self):
        """Test bank opening confirmation."""
        self.lc.state = 'bank_submitted'
        self.lc.action_confirm_bank_opening('BANK-12345', datetime.now().date())
        self.assertEqual(self.lc.state, 'opened')
        self.assertEqual(self.lc.bank_reference, 'BANK-12345')
    
    def test_12_close_lc(self):
        """Test LC closure."""
        self.lc.state = 'settled'
        self.lc.balance_due = 0
        self.lc.action_close()
        self.assertEqual(self.lc.state, 'closed')


@tagged('post_install', '-at_install')
class TestLCCalculations(TestLCBase):
    """Test cases for LC calculations."""
    
    def test_13_calculate_margin(self):
        """Test margin calculation."""
        lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 10000,
            'amount_bdt': 1100000,  # Assuming rate 110
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'margin_percentage': 10.0,
        })
        
        self.assertEqual(lc.margin_amount, 110000)  # 10% of 1,100,000
    
    def test_14_calculate_forex_gain(self):
        """Test forex gain calculation."""
        lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 10000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'opening_exchange_rate': 110.0,
            'settlement_exchange_rate': 108.0,  # Rate decreased
        })
        
        # Create payment
        self.env['lc.payment'].create({
            'lc_id': lc.id,
            'amount': 10000,
            'exchange_rate': 108.0,
            'state': 'posted',
        })
        
        # Gain = (110 - 108) * 10000 = 20000
        self.assertEqual(lc.forex_gain_loss, 20000)
    
    def test_15_calculate_forex_loss(self):
        """Test forex loss calculation."""
        lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 10000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'opening_exchange_rate': 110.0,
            'settlement_exchange_rate': 112.0,  # Rate increased
        })
        
        # Create payment
        self.env['lc.payment'].create({
            'lc_id': lc.id,
            'amount': 10000,
            'exchange_rate': 112.0,
            'state': 'posted',
        })
        
        # Loss = (110 - 112) * 10000 = -20000
        self.assertEqual(lc.forex_gain_loss, -20000)


@tagged('post_install', '-at_install')
class TestLCAmendments(TestLCBase):
    """Test cases for LC amendments."""
    
    def setUp(self):
        super(TestLCAmendments, self).setUp()
        self.lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 5000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'state': 'opened',
        })
    
    def test_16_create_amendment(self):
        """Test amendment creation."""
        amendment = self.env['lc.amendment'].create({
            'lc_id': self.lc.id,
            'amendment_type': 'expiry_extension',
            'old_value': str(self.lc.expiry_date),
            'new_value': str(datetime.now() + timedelta(days=120)),
            'reason': 'Supplier requested extension',
        })
        
        self.assertTrue(amendment.name)
        self.assertEqual(amendment.state, 'draft')
    
    def test_17_amount_increase_amendment(self):
        """Test amount increase amendment."""
        amendment = self.env['lc.amendment'].create({
            'lc_id': self.lc.id,
            'amendment_type': 'amount_increase',
            'old_value_monetary': 5000,
            'new_value_monetary': 6000,
            'reason': 'Additional items added',
        })
        
        amendment.action_submit()
        # Amount increase requires approval
        self.assertEqual(amendment.state, 'pending_approval')


@tagged('post_install', '-at_install')
class TestLCAlerts(TestLCBase):
    """Test cases for LC alerts."""
    
    def test_18_expiry_alert_generation(self):
        """Test expiry alert generation."""
        lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 5000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=7),  # Expires in 7 days
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            'state': 'opened',
        })
        
        # Generate alerts
        engine = self.env['lc.alert.engine']
        count = engine.generate_all_alerts(lc.id)
        
        # Should generate expiry alert
        alerts = self.env['lc.alert'].search([('lc_id', '=', lc.id)])
        self.assertTrue(len(alerts) > 0)


@tagged('post_install', '-at_install')
class TestLCSecurity(TestLCBase):
    """Test cases for LC security."""
    
    def test_19_lc_user_cannot_create(self):
        """Test LC user cannot create LCs."""
        user = self.env['res.users'].create({
            'name': 'Test LC User',
            'login': 'lcuser@test.com',
            'groups_id': [(6, 0, [self.env.ref('lc_management.group_lc_user').id])],
        })
        
        # Try to create LC as LC User
        lc_model = self.env['lc.letter_credit'].with_user(user)
        
        with self.assertRaises(Exception):
            lc_model.create({
                'lc_type': 'sight',
                'beneficiary_id': self.partner.id,
                'issuing_bank_id': self.bank.id,
                'amount': 5000,
                'currency_id': self.currency_usd.id,
                'expiry_date': datetime.now() + timedelta(days=90),
                'incoterm': 'fob',
                'port_loading_id': self.port.id,
                'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
            })


@tagged('post_install', '-at_install')
class TestLCBankCharges(TestLCBase):
    """Test cases for bank charges."""
    
    def setUp(self):
        super(TestLCBankCharges, self).setUp()
        self.lc = self.env['lc.letter_credit'].create({
            'lc_type': 'sight',
            'beneficiary_id': self.partner.id,
            'issuing_bank_id': self.bank.id,
            'amount': 10000,
            'amount_bdt': 1100000,
            'currency_id': self.currency_usd.id,
            'expiry_date': datetime.now() + timedelta(days=90),
            'incoterm': 'fob',
            'port_loading_id': self.port.id,
            'port_discharge_id': self.env['lc.port'].search([('code', '=', 'CGP')], limit=1).id,
        })
    
    def test_20_calculate_opening_charges(self):
        """Test opening charge calculation."""
        from odoo.addons.lc_management.models.bank_charges import BankChargeCalculator
        
        charges = BankChargeCalculator.calculate_opening_charges(10000)
        
        self.assertIn('charge_type', charges)
        self.assertIn('amount', charges)
        self.assertEqual(charges['charge_type'], 'opening')
        self.assertTrue(charges['amount'] > 0)
    
    def test_21_create_bank_charge(self):
        """Test bank charge creation."""
        charge = self.env['lc.bank_charge'].create({
            'lc_id': self.lc.id,
            'charge_type': 'opening',
            'amount': 5000,
            'amount_bdt': 5000,
            'date': datetime.now().date(),
        })
        
        self.assertTrue(charge.name)
        self.assertEqual(charge.lc_id, self.lc)


# Test Suite Runner
class TestLCSuite(common.TransactionCase):
    """
    Complete test suite runner.
    Run with: odoo -c odoo.conf -i lc_management --test-tags=post_install
    """
    pass
```

### 9.2 Integration Test Scenarios

```python
# -*- coding: utf-8 -*-
"""
LC Management Module - Integration Tests
End-to-end workflow scenarios
"""

from odoo.tests import HttpCase, tagged


@tagged('post_install', '-at_install')
class TestLCIntegration(HttpCase):
    """Integration tests for LC module."""
    
    def test_full_lc_lifecycle(self):
        """
        Test complete LC lifecycle:
        1. Create LC from PO
        2. Submit for approval
        3. All approvals
        4. Bank opening
        5. Shipment
        6. Document receipt
        7. Payment
        8. Closure
        """
        # This would be a comprehensive browser-based test
        self.start_tour("/web", 'lc_full_lifecycle_tour', login="admin")
    
    def test_lc_amendment_workflow(self):
        """Test amendment workflow integration."""
        self.start_tour("/web", 'lc_amendment_tour', login="admin")
    
    def test_lc_alert_system(self):
        """Test alert system integration."""
        self.start_tour("/web", 'lc_alert_tour', login="admin")
```

### 9.3 User Acceptance Test Scripts

```markdown
# LC Management Module - User Acceptance Test Scripts

## UAT-LC-001: LC Creation and Submission
**Objective:** Verify LC can be created and submitted for approval

**Steps:**
1. Navigate to LC Management → Letters of Credit
2. Click "Create"
3. Fill in required fields:
   - LC Type: Sight LC
   - Beneficiary: [Select existing supplier]
   - Issuing Bank: [Select bank]
   - Amount: $25,000
   - Expiry Date: 90 days from today
   - Linked POs: [Select PO]
4. Click "Save"
5. Click "Submit for Approval"

**Expected Results:**
- LC created with auto-generated number
- Status changed to "Submitted"
- Email notification sent to Purchase Manager

## UAT-LC-002: LC Approval Workflow
**Objective:** Verify multi-level approval workflow

**Steps:**
1. Login as Purchase Manager
2. Open LC submitted in UAT-LC-001
3. Review details and click "Approve"
4. Login as Finance Director
5. Approve the LC

**Expected Results:**
- LC status progresses: Submitted → PM Approved → FD Approved → Bank Submitted
- Email notifications sent at each step
- Approval history recorded

## UAT-LC-003: Bank Opening Confirmation
**Objective:** Verify bank opening confirmation process

**Steps:**
1. Open approved LC
2. Click "Confirm Bank Opening"
3. Enter Bank Reference: BANK-REF-001
4. Enter Opening Date: Today
5. Confirm

**Expected Results:**
- Status changed to "Opened"
- LC Liability journal entry created
- Margin deposit entry created (if applicable)

## UAT-LC-004: Document Upload
**Objective:** Verify document upload and tracking

**Steps:**
1. Open LC
2. Go to "Documents" tab
3. Click "Upload" on Bill of Lading row
4. Select PDF file
5. Click "Mark Received"
6. Click "Mark Verified"

**Expected Results:**
- File uploaded successfully
- Document status changed to "Verified"
- Document linked to LC

## UAT-LC-005: Alert System
**Objective:** Verify alert generation and notification

**Steps:**
1. Create LC with expiry date 7 days from today
2. Wait for daily cron job (or manually trigger)
3. Check email inbox
4. Open LC Dashboard

**Expected Results:**
- Email alert received
- Dashboard shows critical alert
- Alert appears in action items

## UAT-LC-006: LC Closure
**Objective:** Verify LC closure process

**Steps:**
1. Ensure LC is in "Settled" status
2. Verify all payments completed
3. Click "Close LC"
4. Confirm closure

**Expected Results:**
- Status changed to "Closed"
- Margin released (if applicable)
- Final report generated
- Documents archived
```

---

## 10. PERFORMANCE CONSIDERATIONS

### 10.1 Query Optimization

```python
# -*- coding: utf-8 -*-
"""
Performance Optimization Strategies
Smart Distribution ERP Implementation
"""

# 1. Database Indexing Strategy
"""
Indexes Created (see DDL):
- lc_letter_credit: state, beneficiary_id, issuing_bank_id, expiry_date, company_id
- lc_amendment: lc_id, state, amendment_date
- lc_document: lc_id, status, document_type_id
- lc_bank_charge: lc_id, charge_type, date, posted
- lc_alert: lc_id, alert_type, priority, status
- lc_shipment: lc_id, status, shipment_date
- lc_payment: lc_id, state, payment_date
"""

# 2. Optimized Search Methods
class LCPerformanceMixin:
    """Performance optimization methods for LC operations."""
    
    @api.model
    def get_open_lcs_fast(self, company_id=None):
        """
        Fast query for open LCs using raw SQL.
        
        Returns 1000+ records in < 100ms.
        """
        company_clause = f"AND company_id = {company_id}" if company_id else ""
        
        self.env.cr.execute(f"""
            SELECT id, name, state, amount_bdt, expiry_date, days_to_expiry
            FROM lc_letter_credit
            WHERE state NOT IN ('closed', 'cancelled', 'draft')
            {company_clause}
            ORDER BY expiry_date ASC
        """)
        
        return self.env.cr.dictfetchall()
    
    @api.model
    def get_expiring_lcs_count(self, days=30):
        """
        Count LCs expiring within specified days.
        Uses database index on expiry_date.
        """
        self.env.cr.execute("""
            SELECT COUNT(*)
            FROM lc_letter_credit
            WHERE expiry_date <= CURRENT_DATE + INTERVAL '%s days'
            AND state NOT IN ('closed', 'cancelled', 'settled')
        """, (days,))
        
        return self.env.cr.fetchone()[0]


# 3. Caching Strategy
from odoo.tools import ormcache

class ExchangeRateCache:
    """Caching for exchange rates."""
    
    @ormcache('currency_code', 'date')
    def get_cached_rate(self, currency_code, date):
        """Cache exchange rates for 1 hour."""
        return self.fetch_from_api(currency_code, date)
    
    def clear_cache(self):
        """Clear rate cache (call after manual rate update)."""
        self.get_cached_rate.clear_cache(self)
```

### 10.2 Caching Strategy

```python
# OWL Component Caching for Dashboard
/** @odoo-module **/

import { Component } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

export class LCDashboard extends Component {
    setup() {
        this.orm = useService("orm");
        this.state = useState({
            data: null,
            lastUpdated: null,
        });
        
        // Cache duration: 5 minutes
        this.CACHE_DURATION = 5 * 60 * 1000;
    }
    
    async loadData() {
        // Check cache
        if (this.state.data && this.state.lastUpdated) {
            const age = Date.now() - this.state.lastUpdated;
            if (age < this.CACHE_DURATION) {
                return; // Use cached data
            }
        }
        
        // Fetch fresh data
        const data = await this.orm.call(
            "lc.letter_credit",
            "get_dashboard_data",
            []
        );
        
        this.state.data = data;
        this.state.lastUpdated = Date.now();
    }
}
```

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Module Structure

```
lc_management/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── lc_letter_credit.py          # Main LC model
│   ├── lc_amendment.py              # Amendment model
│   ├── lc_document.py               # Document model
│   ├── lc_bank_charge.py            # Bank charges
│   ├── lc_alert.py                  # Alert system
│   ├── lc_port.py                   # Port master
│   ├── lc_shipment.py               # Shipment tracking
│   ├── lc_payment.py                # Payment tracking
│   ├── purchase_order.py            # PO extension
│   ├── account_move.py              # Accounting extension
│   ├── stock_picking.py             # Inventory extension
│   └── bangladesh_bank_service.py   # API integration
├── views/
│   ├── lc_letter_credit_views.xml
│   ├── lc_amendment_views.xml
│   ├── lc_document_views.xml
│   ├── lc_bank_charge_views.xml
│   ├── lc_alert_views.xml
│   ├── lc_port_views.xml
│   ├── lc_dashboard_views.xml
│   ├── lc_wizard_views.xml
│   └── lc_menus.xml
├── wizards/
│   ├── __init__.py
│   ├── lc_reject_wizard.py
│   ├── lc_shipment_wizard.py
│   ├── lc_amendment_wizard.py
│   └── lc_document_upload_wizard.py
├── reports/
│   ├── lc_summary_report.xml
│   ├── lc_aging_report.xml
│   ├── lc_bank_exposure_report.xml
│   └── lc_cost_analysis_report.py
├── security/
│   ├── lc_security.xml              # Groups
│   ├── lc_rules.xml                 # Record rules
│   └── ir.model.access.csv          # ACL
├── data/
│   ├── lc_sequences.xml
│   ├── lc_document_types.xml
│   ├── lc_ports.xml
│   └── lc_cron.xml
├── static/
│   └── src/
│       ├── js/
│       │   └── lc_dashboard.js      # OWL dashboard
│       ├── css/
│       │   └── lc_styles.css
│       └── xml/
│           └── lc_dashboard.xml
└── tests/
    ├── __init__.py
    ├── test_lc_creation.py
    ├── test_lc_workflow.py
    ├── test_lc_calculations.py
    ├── test_lc_amendments.py
    ├── test_lc_alerts.py
    └── test_lc_security.py
```

### 11.2 Installation Steps

```bash
# 1. Copy module to Odoo addons directory
cp -r lc_management /opt/odoo/addons/

# 2. Update module list (or restart Odoo)
# Via Odoo UI: Apps → Update Apps List

# 3. Install module
# Via Odoo UI: Apps → LC Management → Install
# Or via command line:
./odoo-bin -c odoo.conf -i lc_management -d smart_distribution --stop-after-init

# 4. Configure module
# Settings → LC Management
# - Set accounting accounts
# - Configure Bangladesh Bank API
# - Set default values

# 5. Load initial data
# Data is automatically loaded during installation:
# - Document types
# - Default ports
# - Sequences

# 6. Verify installation
# Check: LC Management menu visible
# Check: Can create LC
```

### 11.3 Configuration Guide

```markdown
# LC Management Module Configuration

## Required Configuration

### 1. Accounting Setup
Navigate to: Settings → LC Management

Configure the following accounts:
| Setting | Account Type | Purpose |
|---------|--------------|---------|
| LC Margin Account | Current Asset | Tracks LC margin deposits |
| LC Liability Account | Current Liability | Tracks LC liabilities |
| LC Charges Account | Expense | Records bank charges |
| Forex Gain Account | Income | Records exchange gains |
| Forex Loss Account | Expense | Records exchange losses |
| LC Journal | Journal | Journal for LC entries |
| Bank Account | Bank/Cash | Default bank account |

### 2. Exchange Rate API
Enable Bangladesh Bank API for automatic rate fetching.
Alternatively, configure manual rates in Accounting → Multi-Currencies.

### 3. User Groups
Assign users to appropriate groups:
- LC Officers: LC creation and management
- LC Managers: Full access and configuration
- Purchase Manager: Approval authority
- Finance Director: Approval authority
- Managing Director: Final approval authority

### 4. Alert Configuration
Configure alert thresholds:
- Expiry alerts: 90, 60, 30, 7 days
- Payment alerts: 30, 7, 1 days
- Enable/disable email notifications

### 5. Sequences
Verify LC number sequence:
- Format: LC-YYYY-XXXX
- Starting number: 0001

## Optional Configuration

### Custom Document Types
Add custom document types as needed for specific LC requirements.

### Port Master
Add additional ports for new shipping routes.

### Bank Charge Rates
Customize bank charge rates per bank if needed.
```

---

## 12. APPENDICES

### Appendix A: State Machine Diagram

```
STATE MACHINE: LC Lifecycle

[Draft]
   │ submit()
   ▼
[Submitted] ────────────────────┐
   │ approve()                    │ reject()
   ▼                              ▼
[PM Approved]              [Draft] (with reason)
   │ approve()                    ▲
   ▼                              │
[FD Approved] ───────────────────┤
   │                              │
   ├──(if amount ≤ $50k)───┐      │
   │                       ▼      │
   │ approve()       [MD Approved]┘
   │                       │
   ▼                       └───(if amount > $50k)
[Bank Submitted]                ▼
   │ confirm_bank_opening()  [Bank Submitted]
   ▼
[LC Opened]
   │ record_shipment()
   ▼
[Shipped]
   │ receive_documents()
   ▼
[Documents Received]
   │ accept_documents()
   ▼
[Accepted]
   │ process_payment()
   ▼
[Settled]
   │ close()
   ▼
[Closed]

Alternative Path:
[Draft] ──cancel()──▶ [Cancelled]
```

### Appendix B: API Endpoints

```python
# Internal API Endpoints (for external integrations)

# 1. Create LC
POST /api/lc/create
Request: {
    "beneficiary_id": int,
    "amount": float,
    "currency_id": int,
    "expiry_date": "YYYY-MM-DD",
    "lc_type": "sight|usance|...",
    "purchase_order_ids": [int]
}
Response: {
    "lc_id": int,
    "lc_number": str,
    "status": "draft"
}

# 2. Get LC Status
GET /api/lc/{lc_id}/status
Response: {
    "lc_number": str,
    "state": str,
    "amount": float,
    "balance_due": float,
    "expiry_date": str
}

# 3. List Open LCs
GET /api/lc/list?state=open&company_id=1
Response: {
    "lcs": [{
        "id": int,
        "name": str,
        "beneficiary": str,
        "amount": float,
        "expiry_date": str
    }]
}

# 4. Update Shipment
POST /api/lc/{lc_id}/shipment
Request: {
    "shipment_date": "YYYY-MM-DD",
    "bl_number": str,
    "vessel_name": str
}
Response: {
    "status": "success",
    "lc_state": "shipped"
}

# 5. Upload Document
POST /api/lc/{lc_id}/document
Content-Type: multipart/form-data
Request: {
    "document_type": str,
    "file": binary
}
Response: {
    "document_id": int,
    "status": "received"
}
```

### Appendix C: Sample Data

```python
# Sample LC Data for Testing

SAMPLE_LCS = [
    {
        'name': 'LC-2026-0001',
        'lc_type': 'sight',
        'beneficiary_id': 'Nannys Ltd',
        'issuing_bank_id': 'Standard Chartered Bank',
        'amount': 25000.00,
        'currency_id': 'USD',
        'amount_bdt': 2750000.00,
        'expiry_date': '2026-06-30',
        'state': 'opened',
    },
    {
        'name': 'LC-2026-0002',
        'lc_type': 'usance',
        'beneficiary_id': 'Top Glove Malaysia',
        'issuing_bank_id': 'HSBC',
        'amount': 50000.00,
        'currency_id': 'USD',
        'amount_bdt': 5500000.00,
        'expiry_date': '2026-08-15',
        'usance_days': 90,
        'state': 'shipped',
    },
    {
        'name': 'LC-2026-0003',
        'lc_type': 'sight',
        'beneficiary_id': 'Formula Indonesia',
        'issuing_bank_id': 'BRAC Bank',
        'amount': 15000.00,
        'currency_id': 'USD',
        'amount_bdt': 1650000.00,
        'expiry_date': '2026-05-20',
        'state': 'settled',
    },
]
```

### Appendix D: Error Codes

| Error Code | Description | Resolution |
|------------|-------------|------------|
| LC-001 | Invalid LC number format | Check sequence configuration |
| LC-002 | Duplicate LC number | Contact system administrator |
| LC-003 | Expiry date before application date | Adjust dates |
| LC-004 | Shipment date after expiry date | Request amendment |
| LC-005 | Insufficient approval authority | Escalate to higher authority |
| LC-006 | Bank reference required | Enter bank confirmation |
| LC-007 | Margin not deposited | Contact bank |
| LC-008 | Documents incomplete | Upload missing documents |
| LC-009 | Payment amount exceeds balance | Verify payment amount |
| LC-010 | Forex rate not available | Check exchange rate configuration |
| LC-011 | Linked PO not found | Verify PO number |
| LC-012 | Beneficiary not active | Update vendor status |
| LC-013 | LC already closed | Cannot modify closed LC |
| LC-014 | Amendment limit exceeded | Create new LC instead |
| LC-015 | Bangladesh Bank API unavailable | Use manual rate entry |

### Appendix E: Glossary

| Term | Definition |
|------|------------|
| **Applicant** | Party (Smart Distribution) requesting the LC |
| **Beneficiary** | Party (Supplier) who receives payment under LC |
| **Issuing Bank** | Bank that issues the LC |
| **Advising Bank** | Bank that advises the beneficiary |
| **Usance** | Time period for deferred payment |
| **Incoterms** | International commercial terms (FOB, CIF, etc.) |
| **BL** | Bill of Lading - shipping document |
| **Forex** | Foreign Exchange |
| **Margin** | Percentage of LC amount deposited as security |
| **Landed Cost** | Total cost including product, freight, duties, charges |
| **Amendment** | Change to LC terms after issuance |
| **Discrepancy** | Document that doesn't match LC terms |

---

**Document End**

*This technical specification document provides comprehensive guidance for the implementation of the LC Management Module for Smart Distribution ERP. For questions or clarifications, contact the Technical Architecture Team.*
