# LC Management Module — Complete Workflow & Demo Guide

---

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [LC Types Explained](#2-lc-types-explained)
3. [Master Workflow (State Machine)](#3-master-workflow-state-machine)
4. [Approval Matrix](#4-approval-matrix)
5. [Sub-Process Workflows](#5-sub-process-workflows)
6. [Role-Based Access](#6-role-based-access)
7. [Automated Alerts & Cron Jobs](#7-automated-alerts--cron-jobs)
8. [Demo Data Walkthrough](#8-demo-data-walkthrough)
9. [Key Business Rules](#9-key-business-rules)
10. [Module Menu Structure](#10-module-menu-structure)

---

## 1. Module Overview

The **sd_lc_management** module provides end-to-end management of Letters of Credit within Odoo ERP. It covers the full LC lifecycle — from application through to settlement and closure — with support for **6 LC types**, **multi-level approvals**, **automated alerts**, **document tracking**, **shipment management**, **bank charge accounting**, and **payment settlement with forex tracking**.

### Core Models

| Model | Purpose |
|---|---|
| **sd.lc.master** | Main LC record — all LC data, state, approvals |
| **sd.lc.amendment** | Changes to an existing LC (amount, dates, terms) |
| **sd.lc.shipment** | Shipment tracking against an LC |
| **sd.lc.document** | Document checklist with verification workflow |
| **sd.lc.bank.charge** | Bank charges with accounting integration |
| **sd.lc.payment** | Payments (margin, settlement, retirement) with forex |
| **sd.lc.alert** | Automated alerts and manual reminders |
| **sd.lc.document.type** | Master data — document type definitions |
| **sd.lc.port** | Master data — port definitions (sea/air/land/river) |

---

## 2. LC Types Explained

### 2.1 Sight LC
- **How it works**: The issuing bank pays immediately upon presentation of compliant documents
- **Payment trigger**: Document presentation
- **Use case**: Standard import purchases where supplier demands immediate payment assurance
- **Workflow note**: Generates immediate payment alert upon document acceptance

### 2.2 Usance LC (Time LC)
- **How it works**: Payment is due after a fixed period (e.g., 60/90/120 days) from the Bill of Lading date
- **Payment trigger**: B/L date + usance days = maturity date
- **Use case**: When buyer negotiates deferred payment terms with supplier
- **Key field**: `usance_days` — the credit period in days
- **Maturity date**: Auto-calculated as `B/L date + usance_days (+ optional grace days)`

### 2.3 At-Sight LC
- **How it works**: Similar to Sight LC but requires negotiation — bank examines documents before paying
- **Payment trigger**: Document negotiation (bank review)
- **Use case**: When stricter document compliance is required
- **Workflow note**: ALL documents must be verified before acceptance is allowed

### 2.4 Deferred Payment LC
- **How it works**: Payment after a fixed date (acceptance date + usance days), not tied to B/L date
- **Payment trigger**: Acceptance date + usance days
- **Use case**: When payment is tied to acceptance of goods/documents rather than shipment
- **Key field**: `acceptance_date` — the anchor date for maturity calculation

### 2.5 Revolving LC
- **How it works**: A single LC that automatically reinstates after each drawdown, allowing multiple shipments/payments over time
- **Payment trigger**: Per drawdown cycle
- **Sub-types**:
  - **Cumulative**: Unused amount from one period carries forward to the next
  - **Non-cumulative**: Unused amount is forfeited at period end
- **Use case**: Regular/recurring purchases from the same supplier
- **Key fields**:
  - `revolving_type` (cumulative / non-cumulative)
  - `revolving_period` (monthly / quarterly / annual)
  - `max_revolving_count` — total number of allowed drawdowns
  - `revolving_amount_per_period` — amount available per period
  - `total_drawdown_amount` — total drawn so far
  - `max_total_exposure` — maximum total liability

### 2.6 Back-to-Back LC
- **How it works**: A secondary (child) LC is issued using the primary (parent) LC as collateral. Common in intermediary trade.
- **Payment trigger**: Depends on child LC type
- **Use case**: Trading companies that buy from one supplier and sell to one buyer, using the buyer's LC to secure their own LC with the supplier
- **Key constraints**:
  - Child LC amount cannot exceed parent LC amount
  - Child LC currency must match parent LC currency
  - Child LC expiry must be before parent LC expiry
  - Cannot create a back-to-back LC against another back-to-back LC (no chaining)
  - When parent LC status changes → child LCs are notified

---

## 3. Master Workflow (State Machine)

```
┌──────────┐     action_submit      ┌───────────┐    action_pm_approve   ┌─────────────┐
│  DRAFT   │ ─────────────────────► │ SUBMITTED │ ────────────────────► │ PM_APPROVED │
└──────────┘                        └───────────┘                       └─────────────┘
      ▲                                                                  │
      │                                                          action_fd_approve
      │ action_reset_to_draft                                          │
      │                                                                  ▼
┌───────────┐    action_cancel     ┌─────────────┐              ┌─────────────┐
│  CLOSED   │ ◄────────────────── │  SETTLED    │              │ FD_APPROVED │
└───────────┘                     └─────────────┘              └─────────────┘
      ▲                                  ▲                           │
      │                          action_settle               action_md_approve
      │ action_close                  │                          (only if ≥$50k)
      │                                │                           ▼
┌───────────┐                        │                  ┌─────────────┐
│ ACCEPTED  │ ───────────────────────┘                  │ MD_APPROVED │
└───────────┘                                             └─────────────┘
      ▲                                                        │
      │ action_accept                                   action_bank_submit
      │                                                        │
┌──────────────┐                                              ▼
│DOCS_RECEIVED │                                     ┌──────────────┐
└──────────────┘                                     │BANK_SUBMITTED│
      ▲                                              └──────────────┘
      │ action_docs_received                               │
      │                                              action_open
┌──────────┐                                              │
│ SHIPPED  │                                              ▼
└──────────┘                                        ┌──────────┐
      ▲                                              │  OPENED  │
      │                                        ┌─────└──────────┘
      │ action_mark_shipped                    │
      │                                        │
┌──────────┐                                   │
│  OPENED  │ ◄─────────────────────────────────┘
└──────────┘
```

### State Descriptions

| State | Description | Who Can Trigger Next |
|---|---|---|
| **draft** | LC is being prepared, all fields editable | LC User |
| **submitted** | LC submitted for internal approval | PM Approver |
| **pm_approved** | Project Manager has approved | FD Approver (if amount ≥ $10k) or user can submit to bank |
| **fd_approved** | Finance Director has approved | MD Approver (if amount ≥ $50k) or user can submit to bank |
| **md_approved** | Managing Director has approved | LC Manager |
| **bank_submitted** | LC application sent to issuing bank | LC Manager |
| **opened** | Bank has opened/issued the LC | LC User |
| **shipped** | Goods have been shipped | LC User |
| **docs_received** | Shipping documents received from supplier/bank | LC User |
| **accepted** | Documents verified and accepted | LC User |
| **settled** | Payment has been made | LC Manager |
| **closed** | LC lifecycle complete | LC Manager |
| **cancelled** | LC has been cancelled | LC Manager (can reset to draft) |

---

## 4. Approval Matrix

Approval levels are determined by the LC amount:

| LC Amount | Approval Chain |
|---|---|
| **< $10,000** | PM Approval only |
| **$10,000 – $49,999** | PM → FD Approval |
| **≥ $50,000** | PM → FD → MD Approval |

### Approval Groups in Odoo

| Group | Technical Name | Capabilities |
|---|---|---|
| LC User | `group_lc_user` | Create/edit LCs, amendments, shipments, documents, alerts |
| LC Manager / PM Approver | `group_lc_manager` | All above + PM approval + configuration + bank charges + payments |
| LC FD Approver | `group_lc_fd_approver` | All above + FD approval |
| LC MD Approver | `group_lc_md_approver` | All above + MD approval |

---

## 5. Sub-Process Workflows

### 5.1 Amendment Workflow

```
DRAFT ──► SUBMITTED ──► CONFIRMED
  │                         │
  └──► (editable)          └──► REJECTED (back to draft)
```

**Amendment Types**: Amount, Expiry Date, Shipment Date, Beneficiary, Terms, Other

**Fields tracked**: Original value → New value → Difference (auto-calculated)

### 5.2 Shipment Workflow

```
DRAFT ──► SHIPPED ──► IN_TRANSIT ──► ARRIVED ──► CLEARED ──► DELIVERED
```

**Key data captured**:
- Vessel/AWB details, B/L number & date
- Container numbers & count
- Loading & discharge ports
- Shipment value, freight, insurance amounts
- Weight & volume
- Linked Purchase Order & Stock Picking

### 5.3 Document Checklist Workflow

```
PENDING ──► RECEIVED ──► VERIFIED
  │              │
  │              └──► DISCREPANT
  │                        │
  └──► (can be waived) ────┘
```

**Document types** (configured in master data):
- Bill of Lading / Airway Bill
- Commercial Invoice
- Packing List
- Certificate of Origin
- Insurance Certificate
- Inspection Certificate
- Bill of Exchange
- Any custom document type

**Each document tracks**: is_required, is_received, is_verified, has_discrepancy, verifier, verified_date, file attachment

### 5.4 Bank Charge Workflow

```
DRAFT ──► CONFIRMED ──► INVOICED
```

**Charge Types**: Opening, Amendment, Advising, Confirmation, Negotiation, Payment, Telex, Courier, Stamp, Other

**Accounting**: Each charge can generate a journal entry (linked to `account_move_id`)

### 5.5 Payment Workflow

```
DRAFT ──► CONFIRMED ──► DONE
  │
  └──► CANCELLED
```

**Payment Types**: Margin, Settlement, Retirement, Interest, Charges, Other

**Forex Tracking**: Exchange rate booked vs. current rate → Forex gain/loss auto-calculated

### 5.6 Alert Management

Alerts are **not state-driven** — they are active/resolved:
- `action_resolve()` — mark as resolved
- `action_reopen()` — reopen a resolved alert

**Alert types**: Expiry Warning, Shipment Overdue, Document Pending, Payment Due, Amendment Required, Discrepancy, Maturity Due, Revolving Reset, Parent LC Change, Custom

**Severity levels**: Info, Warning, Critical

---

## 6. Role-Based Access

| Feature | LC User | LC Manager/PM | FD Approver | MD Approver |
|---|---|---|---|---|
| Create/Edit LC | ✅ | ✅ | ✅ | ✅ |
| Submit for Approval | ✅ | ✅ | ✅ | ✅ |
| PM Approve | ❌ | ✅ | ✅ | ✅ |
| FD Approve | ❌ | ❌ | ✅ | ✅ |
| MD Approve | ❌ | ❌ | ❌ | ✅ |
| Bank Charges | ❌ | ✅ | ✅ | ✅ |
| Payments | ❌ | ✅ | ✅ | ✅ |
| Configuration | ❌ | ✅ | ✅ | ✅ |
| Delete Records | ❌ | ✅ | ✅ | ✅ |
| Cancel/Reset LC | ❌ | ✅ | ✅ | ✅ |

All records are filtered by **company** — users only see LCs belonging to their company.

---

## 7. Automated Alerts & Cron Jobs

| Cron Job | Frequency | What It Does |
|---|---|---|
| **LC Expiry Alert** | Daily | Checks for LCs expiring within 15 days |
| **LC Maturity Alert** | Daily | Checks usance/deferred LCs maturing within 7 days |
| **Revolving Reset Alert** | Daily | Checks if revolving LC periods need resetting |

---

## 8. Demo Data Walkthrough

### Demo Scenario 1: Standard Import Sight LC

**Business Case**: Importing raw materials from a Chinese supplier worth $25,000

1. **Create LC** (`draft`)
   - LC Type: Sight
   - LC Category: Import
   - Applicant: Your Company
   - Beneficiary: Chinese Supplier
   - Amount: $25,000 USD
   - Issuing Bank: Your Bank
   - Expiry Date: 90 days from issue
   - Partial Shipment: Not Allowed
   - Incoterm: CIF

2. **Submit for Approval** (`submitted`)
   - System routes to PM for approval (amount < $50k but ≥ $10k)

3. **PM Approves** (`pm_approved`)
   - PM reviews and approves

4. **FD Approves** (`fd_approved`)
   - FD reviews and approves (required for ≥ $10k)

5. **Submit to Bank** (`bank_submitted`)
   - Manager sends LC application to issuing bank

6. **Bank Opens LC** (`opened`)
   - Bank issues the LC, sends SWIFT MT700 to advising bank

7. **Mark Shipped** (`shipped`)
   - Supplier ships goods, provides B/L details
   - Record: Vessel name, B/L number, container numbers, shipment value

8. **Documents Received** (`docs_received`)
   - Supplier's bank sends documents through banking channels
   - Checklist auto-generated:
     - [ ] Bill of Lading
     - [ ] Commercial Invoice
     - [ ] Packing List
     - [ ] Certificate of Origin

9. **Accept** (`accepted`)
   - Documents verified — no discrepancies found
   - For Sight LC: payment alert generated immediately

10. **Settle** (`settled`)
    - Bank makes payment to beneficiary
    - Record payment details and bank charges

11. **Close** (`closed`)
    - LC lifecycle complete

---

### Demo Scenario 2: Usance LC (90 Days)

**Business Case**: Importing machinery from Germany worth $75,000 with 90-day credit

1. **Create LC** — Same as above but:
   - LC Type: Usance
   - Amount: $75,000
   - Usance Days: 90
   - Grace Days: 5 (optional buffer)

2. **Full Approval Chain** (amount ≥ $50k)
   - PM Approve → FD Approve → MD Approve

3. **After Shipment**: Maturity date auto-calculated
   - `Maturity Date = B/L Date + 90 days + 5 grace days`

4. **Alert**: System generates maturity alert 7 days before due date

5. **Settlement**: Payment made at maturity (not immediately)

---

### Demo Scenario 3: Revolving LC

**Business Case**: Monthly raw material purchases worth $10,000/month for 12 months

1. **Create LC**
   - LC Type: Revolving
   - Revolving Type: Cumulative
   - Amount: $10,000 per period
   - Period: Monthly
   - Max Revolving Count: 12
   - Max Total Exposure: $120,000

2. **Workflow**: Same approval → open → ship cycle repeats

3. **Each Drawdown**:
   - Record shipment
   - Documents received & verified
   - Payment settled
   - LC auto-revolves for next period (if cumulative, unused amount carries forward)

4. **Alert**: System notifies when revolving period needs reset

---

### Demo Scenario 4: Back-to-Back LC

**Business Case**: Trading company — buying from Supplier A (China) to sell to Buyer B (Dubai)

1. **Parent LC** (from Buyer B to your company)
   - LC Type: Sight
   - Amount: $100,000
   - Beneficiary: Your Company

2. **Child LC** (from your company to Supplier A)
   - LC Type: Back-to-Back
   - Parent LC: [select parent LC]
   - Amount: $80,000 (must be ≤ parent)
   - Currency: Same as parent
   - Expiry: Before parent LC expiry

3. **Constraints Validated by System**:
   - Child amount ≤ Parent amount ✓
   - Currency match ✓
   - Child expiry < Parent expiry ✓
   - Not a back-to-back of a back-to-back ✓

---

## 9. Key Business Rules

### Validation Rules
- Expiry date must be after issue date
- LC amount must be positive
- Tolerance must be 0–100%
- Revolving LC: `revolving_amount_per_period` and `max_revolving_count` required
- Back-to-back: amount ≤ parent, currency match, expiry < parent expiry

### At-Sight LC Rule
- ALL required documents must be verified before the LC can be accepted

### Sight LC Rule
- Generates an immediate payment alert upon acceptance

### Back-to-Back LC Rules
- Cannot chain (no back-to-back of a back-to-back)
- Total child LC amounts tracked on parent
- Parent status changes trigger notifications to child LCs

### Revolving LC Rules
- Cumulative: unused amounts carry forward
- Non-cumulative: unused amounts forfeited each period
- System tracks drawdown count and total exposure

### Cancellation Rules
- Cannot cancel an LC that is already settled or closed
- Cancelled LCs can be reset to draft via `action_reset_to_draft`

### Accounting Integration
- Bank charges can generate journal entries
- Payments track exchange rate differences (forex gain/loss)
- Multi-currency support with company currency conversion

---

## 10. Module Menu Structure

```
LC Management (root)
├── Letters of Credit          →  sd.lc.master list/form
├── Operations
│   ├── Amendments             →  sd.lc.amendment list/form
│   ├── Shipments              →  sd.lc.shipment list/form
│   ├── Documents              →  sd.lc.document list/form
│   ├── Bank Charges           →  sd.lc.bank.charge (Manager only)
│   └── Payments               →  sd.lc.payment (Manager only)
├── Alerts                     →  sd.lc.alert list/form
└── Configuration (Manager+)
    ├── Ports                  →  sd.lc.port list/form
    └── Document Types         →  sd.lc.document.type list/form
```

### Smart Buttons on LC Form

| Button | Shows |
|---|---|
| Amendments | Count of amendments |
| Shipments | Count of shipments |
| Documents | Count of documents |
| Payments | Total payment amount |
| Child LCs | Count (back-to-back only) |

---

## Quick Reference: LC Type Comparison

| Feature | Sight | Usance | At-Sight | Deferred | Revolving | Back-to-Back |
|---|---|---|---|---|---|---|
| Payment timing | Immediate | After usance period | After negotiation | After acceptance + period | Per drawdown | Per child LC terms |
| B/L dependency | No | Yes (maturity calc) | No | No | No | No |
| Special fields | None | usance_days, grace_days | Strict doc check | acceptance_date | revolving_type, period, count, exposure | parent_lc_id, child constraints |
| Repeat usage | No | No | No | No | Yes (auto-revolves) | No (one-time child) |
| Typical use | Standard import | Deferred payment | Strict compliance | Acceptance-based | Regular purchases | Intermediary trade |

---

## Technical Reference: Key Fields for Demo

### LC Master Key Fields
- `name` / `reference` — Auto-generated sequence
- `lc_type` — sight / usance / at_sight / deferred / revolving / back_to_back
- `lc_category` — import / export
- `applicant_id` — Your company (res.partner)
- `beneficiary_id` — Supplier/buyer (res.partner)
- `issuing_bank_id` — Your bank (res.partner)
- `advising_bank_id` — Supplier's country bank
- `lc_amount` — LC value in foreign currency
- `currency_id` — Foreign currency
- `tolerance_plus` / `tolerance_minus` — Acceptable deviation %
- `margin_percentage` — Bank margin requirement
- `exchange_rate` — Rate at LC creation
- `incoterm_id` — Trade term (FOB, CIF, CFR, etc.)
- `partial_shipment` / `transshipment` — Allowed yes/no
- `purchase_order_id` — Linked PO

---

*This document covers the complete LC Management module workflow. Use the demo scenarios to walk through each LC type during your presentation.*
