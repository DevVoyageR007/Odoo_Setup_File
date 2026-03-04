# INTEGRATION TEST SCENARIOS
## Smart Distribution ERP Implementation
### TEST-003 | Phase 4: Testing & Quality Assurance

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | TEST-003 |
| Version | 1.0 |
| Status | Final |
| Author | QA Lead / Integration Test Specialist |
| Date | February 03, 2026 |
| Classification | Internal - Confidential |

---

**Document Approval**
| Role | Name | Signature | Date |
|------|------|-----------|------|
| Project Manager | | | |
| Technical Lead | | | |
| QA Lead | | | |
| Business Analyst | | | |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | QA Lead | Initial release with 200+ integration scenarios |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Integration Testing Strategy](#2-integration-testing-strategy)
3. [Sales to Inventory Integration (40 Scenarios)](#3-sales-to-inventory-integration-40-scenarios)
4. [Purchase to Inventory Integration (40 Scenarios)](#4-purchase-to-inventory-integration-40-scenarios)
5. [LC to Purchase to Inventory Integration (50 Scenarios)](#5-lc-to-purchase-to-inventory-integration-50-scenarios)
6. [Landing Cost to Purchase to Inventory to Accounting (50 Scenarios)](#6-landing-cost-to-purchase-to-inventory-to-accounting-50-scenarios)
7. [Inventory to Accounting Integration (30 Scenarios)](#7-inventory-to-accounting-integration-30-scenarios)
8. [Manufacturing to Purchase to Inventory Integration (40 Scenarios)](#8-manufacturing-to-purchase-to-inventory-integration-40-scenarios)
9. [Sales to Accounting Integration (30 Scenarios)](#9-sales-to-accounting-integration-30-scenarios)
10. [Purchase to Accounting Integration (30 Scenarios)](#10-purchase-to-accounting-integration-30-scenarios)
11. [HR to Accounting Integration (20 Scenarios)](#11-hr-to-accounting-integration-20-scenarios)
12. [E-commerce to Sales to Inventory Integration (30 Scenarios)](#12-e-commerce-to-sales-to-inventory-integration-30-scenarios)
13. [Mobile Sales to Backend Integration (20 Scenarios)](#13-mobile-sales-to-backend-integration-20-scenarios)
14. [VAT Compliance Integration (20 Scenarios)](#14-vat-compliance-integration-20-scenarios)
15. [Integration Test Data Requirements](#15-integration-test-data-requirements)
16. [Environment Setup for Integration Testing](#16-environment-setup-for-integration-testing)
17. [Defect Reporting for Integration Issues](#17-defect-reporting-for-integration-issues)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Integration Testing Scope

This document defines the comprehensive integration testing approach for the Smart Distribution ERP Implementation project. Integration testing validates that individual modules work together seamlessly to support end-to-end business processes critical to Smart Distribution's FMCG import, distribution, and manufacturing operations.

**Key Integration Points Covered:**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    SMART DISTRIBUTION INTEGRATION LANDSCAPE              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌──────────┐      ┌──────────┐      ┌──────────┐      ┌──────────┐   │
│   │  E-Comm  │◄────►│  Sales   │◄────►│ Inventory│◄────►│Accounting│   │
│   │  Mobile  │      │          │      │          │      │          │   │
│   └────┬─────┘      └────┬─────┘      └────┬─────┘      └────┬─────┘   │
│        │                 │                 │                 │          │
│        │           ┌─────┴─────┐      ┌─────┴─────┐          │          │
│        │           │  Credit   │      │  Landing  │          │          │
│        │           │  Control  │      │   Cost    │          │          │
│        │           └─────┬─────┘      └─────┬─────┘          │          │
│        │                 │                 │                 │          │
│   ┌────▼─────────────────▼─────────────────▼─────────────────▼─────┐   │
│   │                         VAT Compliance                          │   │
│   │                    (Mushak 6.3, 9.1, 4.3)                       │   │
│   └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│   ┌──────────┐      ┌──────────┐      ┌──────────┐      ┌──────────┐   │
│   │    LC    │◄────►│ Purchase │◄────►│Inventory │◄────►│Accounting│   │
│   │Management│      │          │      │          │      │          │   │
│   └──────────┘      └──────────┘      └──────────┘      └──────────┘   │
│        │                                                    ▲          │
│        │              ┌──────────┐      ┌──────────┐        │          │
│        └─────────────►│    HR    │◄────►│  MRP/Mfg │────────┘          │
│                       │ & Payroll│      │          │                   │
│                       └──────────┘      └──────────┘                   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Integration Testing Approach

| Aspect | Description |
|--------|-------------|
| **Test Levels** | Module-to-Module, System-to-System, End-to-End |
| **Test Types** | Functional, Data Flow, Transaction Integrity, Error Handling |
| **Total Scenarios** | 200+ detailed integration test scenarios |
| **Coverage** | All critical business process flows |
| **Automation** | 80% automated via Odoo TransactionCase |
| **Execution** | Staged approach, module clusters |

### 1.3 Business Context

Smart Distribution's operations require seamless integration across:

1. **Import Operations:** LC Management → Purchase → Landing Cost → Inventory
2. **Sales Operations:** Multi-channel Sales → Credit Control → Inventory → Accounting
3. **Manufacturing:** MRP → Purchase → Production → Inventory
4. **Compliance:** All modules → Bangladesh VAT → Mushak Reporting
5. **Field Operations:** Mobile Sales → Backend Sync → Order Fulfillment

### 1.4 Risk-Based Priority Matrix

| Priority | Business Impact | Examples |
|----------|----------------|----------|
| **Critical** | Business halt, financial loss | LC-Purchase-Inventory, Landing Cost-Accounting |
| **High** | Significant operational impact | Sales-Credit-Inventory, VAT Compliance |
| **Medium** | Workflow inefficiency | HR-Accounting, Mobile Sync |
| **Low** | Minor inconvenience | Report generation delays |

---

## 2. INTEGRATION TESTING STRATEGY

### 2.1 Integration Testing Approaches Comparison

| Approach | Description | Pros | Cons | Suitable For |
|----------|-------------|------|------|--------------|
| **Big Bang** | Test all modules together after development | Comprehensive | Hard to isolate defects | Small systems |
| **Incremental** | Test modules progressively as developed | Early defect detection | Requires stubs/drivers | Large systems |
| **Top-Down** | Test from UI downward | Validates user workflows | Lower modules need stubs | UI-centric systems |
| **Bottom-Up** | Test from database upward | Validates data integrity | Upper modules need drivers | Data-centric systems |
| **Sandwich** | Combine Top-Down and Bottom-Up | Balanced approach | Complex coordination | ERP systems |
| **Hybrid** | Selective approach per module cluster | Flexible, pragmatic | Requires planning | Custom ERP |

### 2.2 Selected Approach: Hybrid Sandwich Model

For Smart Distribution ERP, we adopt a **Hybrid Sandwich Integration Approach**:

```
┌─────────────────────────────────────────────────────────────────────────┐
│              HYBRID SANDWICH INTEGRATION APPROACH                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   TOP-DOWN (User Interface Layer)                                        │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │ • E-commerce → Sales integration                                 │   │
│   │ • Mobile Sales → Backend integration                             │   │
│   │ • Sales UI → Credit Control → Inventory                          │   │
│   └─────────────────────────────────────────────────────────────────┘   │
│                              ▼                                           │
│   MIDDLE-OUT (Business Logic Layer) - PARALLEL EXECUTION                 │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │ • LC → Purchase → Landing Cost                                   │   │
│   │ • MRP → Purchase → Production                                    │   │
│   │ • Inventory → Accounting                                         │   │
│   └─────────────────────────────────────────────────────────────────┘   │
│                              ▼                                           │
│   BOTTOM-UP (Data/Reporting Layer)                                       │
│   ┌─────────────────────────────────────────────────────────────────┐   │
│   │ • All modules → VAT Compliance                                   │   │
│   │ • All modules → Accounting Journal Entries                       │   │
│   │ • All modules → Management Reports                               │   │
│   └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│   EXECUTION ORDER:                                                       │
│   Phase 1: Bottom-Up (Foundation) → Phase 2: Middle-Out (Core)          │
│   Phase 3: Top-Down (UI) → Phase 4: Cross-Cutting (Compliance)          │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.3 Integration Test Execution Phases

| Phase | Focus Area | Scenarios | Timeline | Dependencies |
|-------|-----------|-----------|----------|--------------|
| **Phase 1** | Inventory-Accounting Foundation | 30 | Week 1 | Unit tests complete |
| **Phase 2** | Core Business Flows | 130 | Weeks 2-4 | Phase 1 complete |
| **Phase 3** | UI/External Integrations | 50 | Week 5 | Phase 2 complete |
| **Phase 4** | Compliance & Reporting | 40 | Week 6 | Phase 3 complete |
| **Phase 5** | End-to-End Regression | 50 | Week 7 | All phases complete |

### 2.4 Scenario Naming Convention

**Format:** `INT-[MODULE1]-[MODULE2]-[NNN]`

| Component | Meaning | Examples |
|-----------|---------|----------|
| INT | Integration Test prefix | INT |
| MODULE1 | Primary module | SAL, PUR, LC, LAND, INV, ACCT |
| MODULE2 | Secondary module(s) | INV, PUR, ACCT, MRP, HR, ECOMM |
| NNN | Sequential number | 001, 002, ... |

**Examples:**
- `INT-SAL-INV-001`: Sales to Inventory integration #1
- `INT-LC-PUR-INV-025`: LC-Purchase-Inventory integration #25
- `INT-LAND-ACCT-045`: Landing Cost to Accounting integration #45

---

## 3. SALES TO INVENTORY INTEGRATION (40 SCENARIOS)

### Module Interactions

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Quotation  │────►│ Sales Order │────►│   Delivery  │────►│   Invoice   │
│             │     │             │     │   Order     │     │             │
└─────────────┘     └─────────────┘     └──────┬──────┘     └─────────────┘
                                               │
                                               ▼
                                        ┌─────────────┐
                                        │ Stock Moves │
                                        │  (Reserve/  │
                                        │   Update)   │
                                        └─────────────┘
```

---

### Scenario INT-SAL-INV-001: Quotation to Sales Order Conversion

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-001 |
| **Description** | Verify Quotation conversion to Sales Order creates proper stock reservation |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Customer "Apex Supermarket" exists with credit limit BDT 500,000
- Product "SmartCare Wet Wipes (Pack of 10)" exists with:
  - Qty on Hand: 500 units
  - Reserved Qty: 0 units
  - Available Qty: 500 units
- Product route: Buy (MTO not enabled)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Navigate to Sales → Quotations | Quotations list view displayed |
| 2 | Click "Create" | New quotation form opened |
| 3 | Select Customer: "Apex Supermarket" | Customer details auto-populated |
| 4 | Add product line: SmartCare Wet Wipes, Qty: 100, Price: BDT 850 | Line added, subtotal BDT 85,000 |
| 5 | Click "Confirm" | Quotation converted to Sales Order |
| 6 | Check stock reservation | Virtual Available = 400, Reserved = 100 |
| 7 | Navigate to Inventory → Product → SmartCare Wet Wipes | Product form displayed |
| 8 | Verify "Reserved" quantity | Reserved = 100 units |

**Test Data:**
```
Customer: Apex Supermarket (ID: CUST-001)
Product: SmartCare Wet Wipes (SKU: SC-WW-001)
Quantity: 100 units
Unit Price: BDT 850
Total: BDT 85,000
```

**Actual Results:**
| Step | Actual | Status |
|------|--------|--------|
| 1-5 | [To be filled during execution] | Not Executed |
| 6-8 | [To be filled during execution] | Not Executed |

**Status:** Not Executed

---

### Scenario INT-SAL-INV-002: SO Confirmation with Insufficient Stock

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-002 |
| **Description** | Verify system behavior when SO quantity exceeds available stock |
| **Modules Involved** | Sales, Inventory, Purchase (indirectly) |
| **Priority** | Critical |

**Pre-conditions:**
- Product "Ermani Air Freshener Rose" has Qty on Hand: 50 units
- Reordering rule: Min 100, Max 500
- Product route: Buy + MTO

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for Ermani Air Freshener, Qty: 200 | SO created in draft |
| 2 | Click "Confirm" | SO confirmed, warning displayed: "Insufficient stock - Procurement will be created" |
| 3 | Check Purchase module | RFQ auto-created for 200 units |
| 4 | Check product availability | Forecasted quantity updated to -150 |
| 5 | Check Inventory → Replenishment | Product appears in replenishment list |

**Test Data:**
```
Product: Ermani Air Freshener Rose (SKU: EA-AF-002)
On Hand: 50 units
Ordered: 200 units
Shortfall: 150 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-003: Delivery Order Creation from SO

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-003 |
| **Description** | Verify Delivery Order is created and linked to SO upon confirmation |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Confirmed SO exists with 3 products, total 150 units
- All products have sufficient stock

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open confirmed SO SO-2026-001 | SO displayed with status "Sales Order" |
| 2 | Click "Delivery" smart button | Delivery Order WH/OUT/00001 displayed |
| 3 | Verify DO lines | 3 lines matching SO products and quantities |
| 4 | Check DO source document | Source Document = SO-2026-001 |
| 5 | Check Scheduled Date | Scheduled Date = SO Commitment Date |
| 6 | Return to SO, check Delivery Count | Smart button shows "1 Delivery" |

**Test Data:**
```
SO Number: SO-2026-001
Products: 
  - SC-WW-001: 50 units
  - EA-AF-002: 60 units
  - SC-WW-002: 40 units
Total: 150 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-004: Partial Delivery Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-004 |
| **Description** | Verify partial delivery updates SO delivered quantity correctly |
| **Modules Involved** | Sales, Inventory, Invoicing |
| **Priority** | High |

**Pre-conditions:**
- SO exists for 100 units of SmartCare Wet Wipes
- Full quantity available in stock

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open DO for SO-2026-002 | DO in "Ready" state |
| 2 | Click "Edit" | DO in edit mode |
| 3 | Change Done quantity to 60 (from 100) | Done = 60, remaining 40 pending |
| 4 | Validate DO | DO validated, backorder created |
| 5 | Check SO delivered quantity | Delivered = 60, Invoiced = 0 |
| 6 | Check Backorder | Backorder WH/OUT/00002 created for 40 units |
| 7 | Check SO status | Status = "Sales Order" (not fully delivered) |

**Test Data:**
```
SO: SO-2026-002
Ordered: 100 units
Delivered (1st): 60 units
Backorder: 40 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-005: Credit Control Blocking on SO Confirmation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-005 |
| **Description** | Verify SO confirmation is blocked when customer exceeds credit limit |
| **Modules Involved** | Sales, Credit Control, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Customer "City Mart" has:
  - Credit Limit: BDT 100,000
  - Current Receivable: BDT 95,000
  - Available Credit: BDT 5,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for City Mart, amount BDT 50,000 | SO created in draft |
| 2 | Click "Confirm" | Error: "Credit limit exceeded. Available: BDT 5,000, Required: BDT 50,000" |
| 3 | Check SO state | State remains "Quotation" |
| 4 | Request Credit Override | Approval workflow initiated |
| 5 | Manager approves override | SO confirmed, credit override logged |
| 6 | Check customer credit history | Override recorded with reason |

**Test Data:**
```
Customer: City Mart
Credit Limit: BDT 100,000
Current Balance: BDT 95,000
SO Amount: BDT 50,000
Required Override: BDT 45,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-006: Credit Control Warning (Near Limit)

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-006 |
| **Description** | Verify warning is shown when customer near credit limit |
| **Modules Involved** | Sales, Credit Control |
| **Priority** | High |

**Pre-conditions:**
- Customer "Metro Stores" has:
  - Credit Limit: BDT 200,000
  - Current Receivable: BDT 175,000
  - Warning Threshold: 80%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for Metro Stores, amount BDT 15,000 | Warning banner: "Customer at 95% of credit limit" |
| 2 | Click "Confirm" | Confirmation dialog: "Credit limit warning. Proceed?" |
| 3 | Click "Proceed" | SO confirmed |
| 4 | Check credit utilization | Updated to 95% |

**Test Data:**
```
Credit Limit: BDT 200,000
Current: BDT 175,000 (87.5%)
New SO: BDT 15,000
New Total: BDT 190,000 (95%)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-007: Batch/Lot Selection on Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-007 |
| **Description** | Verify FEFO batch selection for FMCG products on delivery |
| **Modules Involved** | Sales, Inventory (Lot/Serial Tracking) |
| **Priority** | Critical |

**Pre-conditions:**
- Product "SmartCare Wet Wipes" tracked by Lots
- Available lots:
  - LOT-A: 30 units, Expiry: 2026-05-15
  - LOT-B: 50 units, Expiry: 2026-04-20 (earliest)
  - LOT-C: 40 units, Expiry: 2026-06-01
- Removal strategy: FEFO (First Expiry First Out)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 60 units | SO confirmed |
| 2 | Open Delivery Order | DO displayed |
| 3 | Click "Edit" on stock move | Lot selection interface displayed |
| 4 | Check auto-suggested lots | LOT-B (40 units) + LOT-A (20 units) suggested |
| 5 | Validate DO | Stock deducted from LOT-B (40) and LOT-A (20) |
| 6 | Check lot quantities | LOT-B: 10 remaining, LOT-A: 10 remaining |

**Test Data:**
```
Required: 60 units
LOT-B (Expiry 2026-04-20): 50 → 10 (40 used)
LOT-A (Expiry 2026-05-15): 30 → 10 (20 used)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-008: Return from Customer - Full Return

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-008 |
| **Description** | Verify full customer return process updates inventory and SO |
| **Modules Involved** | Sales, Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Delivered SO exists: SO-2026-003, 50 units delivered
- Customer reports damaged goods

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open delivered SO | SO status "Fully Delivered" |
| 2 | Click "Return" | Return wizard opened |
| 3 | Enter return quantity: 50, reason: Damaged | Return prepared |
| 4 | Confirm return | Return picking created |
| 5 | Receive returned goods | Stock increased by 50 units |
| 6 | Check SO delivered quantity | Changed from 50 to 0 |
| 7 | Check SO status | Status changed to "To Deliver" |
| 8 | Create credit note | Credit note available for invoicing |

**Test Data:**
```
SO: SO-2026-003
Original Delivery: 50 units
Return: 50 units
Return Reason: Damaged
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-009: Return from Customer - Partial Return

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-009 |
| **Description** | Verify partial return updates quantities correctly |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Delivered SO: 100 units
- Customer wants to return 25 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create return for 25 units | Return picking created |
| 2 | Process return | Stock updated (+25) |
| 3 | Check SO delivered quantity | Changed from 100 to 75 |
| 4 | Check SO status | Remains "Fully Delivered" (partial delivery allowed) |
| 5 | Check invoicing | Invoice created for 75 units |

**Test Data:**
```
Delivered: 100 units
Return: 25 units
Net Delivered: 75 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-010: Multi-Warehouse Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-010 |
| **Description** | Verify SO fulfillment from multiple warehouses |
| **Modules Involved** | Sales, Inventory (Multi-warehouse) |
| **Priority** | High |

**Pre-conditions:**
- Product available in:
  - Main Warehouse: 30 units
  - Gulshan Branch: 40 units
- SO requires: 60 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 60 units | SO confirmed |
| 2 | Check delivery creation | 2 delivery orders created |
| 3 | Check WH/Main/OUT/001 | For 30 units from Main |
| 4 | Check WH/Gul/OUT/001 | For 30 units from Gulshan |
| 5 | Validate both deliveries | Both completed |
| 6 | Check SO status | Fully Delivered |

**Test Data:**
```
Total Required: 60 units
Main Warehouse: 30 units
Gulshan Branch: 30 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-011: Stock Reservation Release on SO Cancel

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-011 |
| **Description** | Verify reserved stock is released when SO is cancelled |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Confirmed SO exists with 80 units reserved
- Available stock: 200 units
- Reserved: 80, Available: 120

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check current reservation | Reserved = 80, Available = 120 |
| 2 | Cancel the SO | SO cancelled |
| 3 | Check reservation | Reserved = 0, Available = 200 |
| 4 | Check inventory moves | Reservation moves cancelled |

**Test Data:**
```
Initial Reserved: 80 units
After Cancel: 0 units
Stock Released: 80 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-012: Backorder Creation on Partial Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-012 |
| **Description** | Verify backorder is created for undelivered quantities |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- SO for 150 units confirmed
- Stock available: 100 units only

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create and confirm SO | SO confirmed, DO created |
| 2 | Open DO, check availability | Available = 100, Required = 150 |
| 3 | Validate DO with partial quantity | Validation dialog: "Create Backorder?" |
| 4 | Select "Create Backorder" | Current DO validated, backorder created |
| 5 | Check backorder | WH/OUT/00002 for 50 units created |
| 6 | Check SO delivery status | Shows partial delivery |

**Test Data:**
```
Ordered: 150 units
Available: 100 units
Delivered: 100 units
Backorder: 50 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-013: Stock Move Cancellation Impact

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-013 |
| **Description** | Verify cancelled stock move doesn't affect SO state incorrectly |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- SO confirmed, DO in ready state
- Stock available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel the delivery order | DO cancelled |
| 2 | Check SO status | Status = "Sales Order" (delivery pending) |
| 3 | Check stock reservation | Reservation released |
| 4 | Check "Delivery" button | Button available to create new delivery |

**Test Data:**
```
SO: SO-2026-005
Initial State: Confirmed
After Cancel: Still Confirmed, delivery pending
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-014: Sales Order Amendment Impact on Inventory

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-014 |
| **Description** | Verify inventory reservation updates when SO quantity is changed |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Confirmed SO with 50 units
- 50 units reserved in inventory

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open confirmed SO | SO displayed |
| 2 | Click "Unlock" | SO unlocked for editing |
| 3 | Increase quantity from 50 to 80 | Quantity updated |
| 4 | Save | Reservation updated to 80 units |
| 5 | Check inventory | Reserved = 80 units |
| 6 | Lock SO | SO locked |

**Test Data:**
```
Original: 50 units
New: 80 units
Reservation Change: +30 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-015: Product Replacement on SO

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-015 |
| **Description** | Verify inventory updates when product is replaced on SO |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Confirmed SO with Product A (30 units reserved)
- Customer wants Product B instead

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Unlock SO | SO in edit mode |
| 2 | Replace Product A with Product B | Product line updated |
| 3 | Save | Reservation updated |
| 4 | Check Product A reservation | Released (30 units) |
| 5 | Check Product B reservation | Reserved (30 units) |

**Test Data:**
```
Original Product: SC-WW-001 (30 units reserved)
New Product: SC-WW-002 (30 units reserved)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-016: Delivery with Serial Number Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-016 |
| **Description** | Verify serial number assignment on delivery for high-value items |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Product "Premium Gift Hamper" tracked by Serial Numbers
- 10 serial numbers in stock: SN001-SN010

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 5 units | SO confirmed |
| 2 | Open Delivery | DO displayed |
| 3 | Assign serial numbers | Serial number selection interface |
| 4 | Select SN001-SN005 | Serial numbers assigned |
| 5 | Validate DO | Delivery validated |
| 6 | Check serial number status | SN001-SN005 marked as "Delivered" |

**Test Data:**
```
Product: Premium Gift Hamper
Tracking: By Serial Number
Delivered: SN001, SN002, SN003, SN004, SN005
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-017: Consignment Delivery Flow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-017 |
| **Description** | Verify consignment sales delivery doesn't reduce owned stock |
| **Modules Involved** | Sales, Inventory (Consignment) |
| **Priority** | Medium |

**Pre-conditions:**
- Consignment location configured for customer "Big Bazaar"
- 200 units in consignment location

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create consignment SO | SO created with consignment route |
| 2 | Confirm SO | DO created from consignment location |
| 3 | Validate delivery | Consignment stock reduced |
| 4 | Check owned stock | No change to owned stock |
| 5 | Create consignment invoice | Invoice created at delivery |

**Test Data:**
```
Customer: Big Bazaar
Consignment Stock: 200 units
Delivered: 50 units
Remaining Consignment: 150 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-018: Drop Shipping Flow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-018 |
| **Description** | Verify drop shipping delivery from vendor to customer |
| **Modules Involved** | Sales, Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Product configured with Drop Shipping route
- Vendor assigned to product

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO with drop ship product | SO created |
| 2 | Confirm SO | RFQ auto-created to vendor |
| 3 | Confirm RFQ → PO | PO confirmed |
| 4 | Check delivery | No internal delivery created |
| 5 | Vendor delivers to customer | Customer receives goods |
| 6 | Process vendor bill | Bill linked to SO |

**Test Data:**
```
Route: Drop Shipping
Vendor: Overseas Supplier
Customer: Local Retailer
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-019: Kit Product Explosion on Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-019 |
| **Description** | Verify kit/bundle products explode into components on delivery |
| **Modules Involved** | Sales, Inventory (BOM/Kits) |
| **Priority** | Medium |

**Pre-conditions:**
- Kit product "Family Care Bundle" defined with:
  - 2x Wet Wipes
  - 1x Air Freshener
  - 1x Tissue Box

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 5 kits | SO shows 5 Family Care Bundles |
| 2 | Confirm SO | DO created |
| 3 | Check DO lines | 3 component lines with exploded quantities |
| 4 | Validate DO | Component stock reduced |
| 5 | Check kit product stock | No change (virtual product) |

**Test Data:**
```
Kit: Family Care Bundle (5 units)
Components:
  - Wet Wipes: 10 units (2 per kit)
  - Air Freshener: 5 units (1 per kit)
  - Tissue Box: 5 units (1 per kit)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-020: Reserved Stock Priority

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-020 |
| **Description** | Verify reserved stock cannot be used for other orders |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Product stock: 100 units
- SO-001 reserved: 60 units
- SO-002 requires: 50 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create and confirm SO-001 | 60 units reserved |
| 2 | Create and confirm SO-002 | Warning: Only 40 units available |
| 3 | Try to force delivery for SO-002 | Error: Insufficient stock |
| 4 | Cancel SO-001 | 60 units released |
| 5 | Check SO-002 availability | Now 100 units available |

**Test Data:**
```
Total Stock: 100 units
SO-001 Reserved: 60 units
SO-002 Required: 50 units
Available after SO-001: 40 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-021: Stock Transfer Between Warehouses for Fulfillment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-021 |
| **Description** | Verify automatic inter-warehouse transfer when stock not available in primary warehouse |
| **Modules Involved** | Sales, Inventory, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Main Warehouse: 0 units
- Gulshan Branch: 100 units
- SO created for Main Warehouse customer

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 50 units | SO confirmed |
| 2 | Check procurement rules | Inter-warehouse transfer created |
| 3 | Check internal transfer | WH/INT/00001 created (Gulshan → Main) |
| 4 | Process internal transfer | Stock moved to Main Warehouse |
| 5 | Check delivery availability | DO now has available stock |

**Test Data:**
```
Required: 50 units
Source: Gulshan Branch
Destination: Main Warehouse
Transfer: 50 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-022: Expired Lot Blocking on Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-022 |
| **Description** | Verify system blocks delivery of expired lots |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Current date: 2026-03-01
- LOT-EXP: 20 units, Expiry: 2026-02-28 (expired yesterday)
- LOT-OK: 50 units, Expiry: 2026-06-01

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 30 units | SO confirmed |
| 2 | Open delivery | Lot selection displayed |
| 3 | Try to select expired lot | Error: "Lot LOT-EXP has expired" |
| 4 | Select valid lots only | LOT-OK selected for 30 units |
| 5 | Validate delivery | Delivery successful |

**Test Data:**
```
Current Date: 2026-03-01
Expired Lot: LOT-EXP (Expiry: 2026-02-28)
Valid Lot: LOT-OK (Expiry: 2026-06-01)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-023: Sales Order with Multiple UOM

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-023 |
| **Description** | Verify UOM conversion on SO and inventory update |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Product: Wet Wipes (UOM: Box)
- Purchase UOM: Carton (1 Carton = 10 Boxes)
- Stock: 50 Boxes

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 5 Cartons | SO shows 5 Cartons |
| 2 | Check conversion | System converts to 50 Boxes |
| 3 | Confirm SO | Reservation = 50 Boxes |
| 4 | Validate delivery | 50 Boxes deducted |
| 5 | Check stock | Reduced by 50 Boxes (5 Cartons) |

**Test Data:**
```
Sales UOM: Carton
Inventory UOM: Box
Conversion: 1 Carton = 10 Boxes
Ordered: 5 Cartons = 50 Boxes
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-024: Negative Inventory Blocking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-024 |
| **Description** | Verify system prevents negative inventory |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Product: Strict stock validation enabled
- Available stock: 10 units
- Force availability not allowed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 15 units | SO confirmed |
| 2 | Try to force delivery | Error: "Cannot validate: negative stock would result" |
| 3 | Check delivery state | Remains "Waiting Availability" |
| 4 | Adjust inventory to 20 units | Stock increased |
| 5 | Validate delivery | Success |

**Test Data:**
```
Available: 10 units
Trying to deliver: 15 units
Negative blocking: Enabled
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-025: Delivery Date vs Scheduled Date Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-025 |
| **Description** | Verify delivery scheduling and date validation |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- SO commitment date: 2026-03-15
- Current date: 2026-03-10

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO with commitment date 2026-03-15 | SO created |
| 2 | Confirm SO | DO created with scheduled date 2026-03-15 |
| 3 | Try to validate before scheduled date | Warning: "Delivery scheduled for future date" |
| 4 | Change scheduled date to today | Date updated |
| 5 | Validate delivery | Success |

**Test Data:**
```
Commitment Date: 2026-03-15
Scheduled Date: 2026-03-15
Actual Delivery: 2026-03-10 (early)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-026: Sales Order with Promotions Impact on Inventory

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-026 |
| **Description** | Verify free products from promotions reserve inventory |
| **Modules Involved** | Sales, Inventory, Promotions |
| **Priority** | Medium |

**Pre-conditions:**
- Promotion: "Buy 10 Get 1 Free" on Wet Wipes
- Customer orders 20 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 20 units | SO created |
| 2 | Apply promotion | Free product line added (2 units) |
| 3 | Confirm SO | Total reserved = 22 units |
| 4 | Check inventory | 22 units reserved |
| 5 | Validate delivery | 22 units delivered |

**Test Data:**
```
Paid Quantity: 20 units
Free Quantity: 2 units
Total Reserved: 22 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-027: Customer-Specific Route Selection

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-027 |
| **Description** | Verify customer-specific delivery route is applied |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Customer "Express Delivery Inc" has express route configured
- Standard delivery: 3 days
- Express delivery: 1 day

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for Express Delivery Inc | SO created |
| 2 | Confirm SO | DO created with express route |
| 3 | Check scheduled date | 1 day from confirmation |
| 4 | Check warehouse | Express fulfillment location selected |

**Test Data:**
```
Customer: Express Delivery Inc
Route: Express Delivery
Standard Lead Time: 3 days
Express Lead Time: 1 day
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-028: Sales Return to Different Location

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-028 |
| **Description** | Verify return can be directed to different warehouse |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Delivered from Main Warehouse
- Return to be received at QC Warehouse

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create return for delivered SO | Return wizard opened |
| 2 | Specify destination location: QC Warehouse | Location set |
| 3 | Confirm return | Return picking to QC Warehouse |
| 4 | Process return | Stock received at QC Warehouse |
| 5 | Check destination stock | Increased at QC Warehouse |

**Test Data:**
```
Original Location: Main Warehouse
Return Location: QC Warehouse
Return Quantity: 25 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-029: Multi-Step Delivery Process

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-029 |
| **Description** | Verify pick-pack-ship process updates SO correctly |
| **Modules Involved** | Sales, Inventory (Multi-step routes) |
| **Priority** | High |

**Pre-conditions:**
- Warehouse configured with Pick → Pack → Ship operation type
- SO confirmed for 100 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Confirm SO | Pick operation created |
| 2 | Complete picking | Pack operation created |
| 3 | Complete packing | Delivery order created |
| 4 | Complete delivery | SO marked delivered |
| 5 | Check all pickings | 3 operations linked to SO |

**Test Data:**
```
Process: Pick → Pack → Ship
Quantity: 100 units
Operations: 3 pickings created
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-030: Sales Order Cancellation After Partial Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-030 |
| **Description** | Verify SO cancellation handling with partial delivery |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- SO for 100 units
- 60 units delivered
- 40 units pending

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel the SO | Warning: "Partially delivered. Cancel remaining?" |
| 2 | Confirm cancellation | Pending deliveries cancelled |
| 3 | Check delivered quantity | Remains 60 units |
| 4 | Check SO state | State = "Cancelled" |
| 5 | Check reservation | Released for pending 40 units |

**Test Data:**
```
Ordered: 100 units
Delivered: 60 units
Pending: 40 units (cancelled)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-031: Stock Availability Check in Real-Time

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-031 |
| **Description** | Verify real-time stock availability during SO creation |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Product has 50 units in stock
- No reservations

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO line with qty 30 | Stock info shows "30 available" |
| 2 | In another session, create another SO for 30 units | Second SO shows "20 available" |
| 3 | Confirm first SO | Reservation created |
| 4 | Check second SO availability | Now shows "20 available" |

**Test Data:**
```
Stock: 50 units
SO-1: 30 units
SO-2: 30 units (shows warning)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-032: Package Creation on Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-032 |
| **Description** | Verify package is created and linked to delivery |
| **Modules Involved** | Sales, Inventory (Packages) |
| **Priority** | Medium |

**Pre-conditions:**
- Product requires packaging
- Package type: Carton (holds 12 units)
- SO for 36 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 36 units | SO confirmed |
| 2 | Open delivery | DO displayed |
| 3 | Put in pack | 3 packages created |
| 4 | Assign package numbers | PACK-001, PACK-002, PACK-003 |
| 5 | Validate delivery | Packages marked as delivered |

**Test Data:**
```
Quantity: 36 units
Package Capacity: 12 units
Packages Required: 3
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-033: Scrap During Delivery Process

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-033 |
| **Description** | Verify scrap handling during picking process |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- SO for 100 units
- During picking, 5 units found damaged

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Start picking process | Picking created |
| 2 | Mark 5 units as scrap | Scrap move created |
| 3 | Complete picking with 95 units | 95 units moved to packing |
| 4 | Process scrap | 5 units moved to scrap location |
| 5 | Complete delivery | SO delivered 95 units |

**Test Data:**
```
Ordered: 100 units
Scrap: 5 units
Delivered: 95 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-034: Cross-Dock Sales Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-034 |
| **Description** | Verify cross-docking flow for quick turnover products |
| **Modules Involved** | Sales, Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Product configured for cross-dock route
- No stock on hand

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for cross-dock product | SO confirmed |
| 2 | Check procurement | RFQ created to supplier |
| 3 | Confirm PO | Goods to be delivered to cross-dock location |
| 4 | Receive at cross-dock | Immediate delivery to customer |
| 5 | Check inventory | No stock held, direct flow |

**Test Data:**
```
Route: Cross-Dock
Supplier: Direct Delivery
Customer: Local Retailer
Stock Holding: Zero
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-035: Sales Order with Parent-Child Products

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-035 |
| **Description** | Verify variant products handle stock correctly |
| **Modules Involved** | Sales, Inventory (Product Variants) |
| **Priority** | Medium |

**Pre-conditions:**
- Product template: "SmartCare Wet Wipes"
- Variants: Lavender (50 units), Lemon (30 units), Rose (20 units)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for Lavender variant (40 units) | Reservation from Lavender stock |
| 2 | Create SO for Lemon variant (25 units) | Reservation from Lemon stock |
| 3 | Check template stock | Aggregated view shows 100 units |
| 4 | Check variant stock | Individual tracking maintained |
| 5 | Validate deliveries | Correct variants deducted |

**Test Data:**
```
Lavender: 50 units
Lemon: 30 units
Rose: 20 units
Total: 100 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-036: Automated Reordering Trigger from SO

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-036 |
| **Description** | Verify SO triggers automatic reordering when stock below threshold |
| **Modules Involved** | Sales, Inventory, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Reordering rule: Min 50, Max 200
- Current stock: 60 units
- SO requires: 30 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Confirm SO for 30 units | Reservation created |
| 2 | Check virtual stock | 30 units remaining (60 - 30) |
| 3 | Check reordering | Below min threshold, RFQ triggered |
| 4 | Check procurement quantity | RFQ for 170 units (200 - 30) |
| 5 | Confirm RFQ | PO created |

**Test Data:**
```
Min: 50 units
Max: 200 units
Current: 60 units
Reserved: 30 units
Virtual: 30 units (below min)
Order Quantity: 170 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-037: Customer Return with Quality Inspection

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-037 |
| **Description** | Verify return with quality check workflow |
| **Modules Involved** | Sales, Inventory, Quality |
| **Priority** | High |

**Pre-conditions:**
- Customer returns 20 units
- Quality check required before restocking

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create customer return | Return picking created |
| 2 | Receive goods at QC location | Goods in QC location |
| 3 | Quality inspection | Quality check created |
| 4 | Pass inspection | Goods moved to stock |
| 5 | Stock updated | 20 units added to available stock |

**Test Data:**
```
Return: 20 units
QC Location: Quality Control
Inspection: Passed
Restocked: 20 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-038: Sales Order Merge Impact on Inventory

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-038 |
| **Description** | Verify merged SOs handle inventory reservations correctly |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Two draft SOs for same customer:
  - SO-A: 30 units
  - SO-B: 40 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Merge SO-A and SO-B | New merged SO created |
| 2 | Check merged SO lines | 70 units total |
| 3 | Confirm merged SO | Single reservation for 70 units |
| 4 | Check original SOs | Cancelled and linked to merged SO |
| 5 | Validate delivery | 70 units delivered |

**Test Data:**
```
SO-A: 30 units
SO-B: 40 units
Merged: 70 units
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-039: Delivery with Multiple Lots Same Product

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-039 |
| **Description** | Verify delivery splits across multiple lots correctly |
| **Modules Involved** | Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- LOT-001: 25 units, Expiry 2026-04-01
- LOT-002: 35 units, Expiry 2026-03-15
- SO requires: 40 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for 40 units | SO confirmed |
| 2 | Check lot allocation | FEFO suggests LOT-002 first |
| 3 | Assign lots | LOT-002: 35, LOT-001: 5 |
| 4 | Validate delivery | Both lots updated |
| 5 | Check lot balances | LOT-002: 0, LOT-001: 20 |

**Test Data:**
```
Required: 40 units
LOT-002 (earlier expiry): 35 units (used first)
LOT-001: 5 units (remainder)
```

**Status:** Not Executed

---

### Scenario INT-SAL-INV-040: Seasonal Product Availability

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-INV-040 |
| **Description** | Verify seasonal product handling during off-season |
| **Modules Involved** | Sales, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Product marked as "Summer Season Only"
- Current date: December (off-season)
- Stock available: 100 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create SO for seasonal product | Warning: "Seasonal product - off season" |
| 2 | Check availability | Stock shown but flagged |
| 3 | Confirm SO | Allowed with manager approval |
| 4 | Process delivery | Normal delivery process |

**Test Data:**
```
Season: Summer
Current: Winter (off-season)
Available: 100 units
Warning: Seasonal mismatch
```

**Status:** Not Executed

---

## 4. PURCHASE TO INVENTORY INTEGRATION (40 SCENARIOS)

### Module Interactions

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│   RFQ    │────►│    PO    │────►│  Receipt │────►│ Vendor   │
│          │     │          │     │   (GRN)  │     │   Bill   │
└──────────┘     └──────────┘     └────┬─────┘     └──────────┘
                                       │
                                       ▼
                                ┌─────────────┐
                                │ Stock Update│
                                │   Quality   │
                                │    Check    │
                                └─────────────┘
```

---

### Scenario INT-PUR-INV-001: RFQ to PO to Receipt Flow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-001 |
| **Description** | Verify complete procurement flow from RFQ to stock receipt |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Vendor "Turkish Goods Ltd" exists
- Product "Imported Air Freshener" has no stock
- Reordering rule active

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | RFQ auto-generated from reordering rule | RFQ created |
| 2 | Edit RFQ, add prices | RFQ updated with vendor prices |
| 3 | Confirm RFQ → PO | PO created, state "Purchase Order" |
| 4 | Check receipt creation | Receipt WH/IN/00001 created |
| 5 | Receive goods | Stock updated, receipt validated |
| 6 | Check product quantity | On hand quantity updated |

**Test Data:**
```
Vendor: Turkish Goods Ltd
Product: Imported Air Freshener
Quantity: 500 units
Unit Price: USD 2.50
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-002: Three-Way Matching Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-002 |
| **Description** | Verify three-way matching between PO, Receipt, and Bill |
| **Modules Involved** | Purchase, Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- PO exists: PO-2026-001, 1000 units @ USD 3.00
- Receipt completed: 1000 units received
- Vendor bill received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create vendor bill from PO | Bill created with PO reference |
| 2 | Check auto-populated quantities | 1000 units @ USD 3.00 |
| 3 | Compare with receipt | System shows "Matched" |
| 4 | Try to change quantity to 1200 | Warning: "Exceeds received quantity" |
| 5 | Try to change price to USD 3.50 | Warning: "Price differs from PO" |
| 6 | Confirm bill with matching data | Bill confirmed, status "Posted" |

**Test Data:**
```
PO Quantity: 1000 units
PO Price: USD 3.00
Received: 1000 units
Bill Quantity: 1000 units
Bill Price: USD 3.00
Match Status: Valid
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-003: GRN vs PO Quantity Variance

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-003 |
| **Description** | Verify handling when received quantity differs from PO |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- PO: 1000 units of Wet Wipes
- Actual delivery: 950 units (50 short)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open receipt for PO | Receipt displayed |
| 2 | Enter received quantity: 950 | Quantity updated |
| 3 | Validate receipt | Warning: "Quantity less than ordered" |
| 4 | Confirm validation | Receipt validated, PO updated |
| 5 | Check PO received quantity | Shows 950/1000 received |
| 6 | Create backorder | Optional backorder for 50 units |

**Test Data:**
```
Ordered: 1000 units
Received: 950 units
Variance: -50 units
Variance %: 5%
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-004: Over-Receipt Handling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-004 |
| **Description** | Verify system handles over-receipt scenarios |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- PO: 500 units
- Vendor delivers: 550 units (50 extra)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive 550 units | System shows excess |
| 2 | Check tolerance settings | If within 10% tolerance, allowed |
| 3 | Accept over-receipt | All 550 units received |
| 4 | Check PO status | Fully received |
| 5 | Create vendor bill | Bill created for 550 units |

**Test Data:**
```
Ordered: 500 units
Received: 550 units
Excess: 50 units (10%)
Tolerance: 10% (allowed)
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-005: Quality Check on Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-005 |
| **Description** | Verify quality inspection workflow on goods receipt |
| **Modules Involved** | Purchase, Inventory, Quality |
| **Priority** | Critical |

**Pre-conditions:**
- Product requires quality check on receipt
- Quality control team configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods | Goods in "Quality Control" location |
| 2 | Quality inspection created | Inspection request auto-generated |
| 3 | QC team performs inspection | Inspection form filled |
| 4 | Approve quality | Goods moved to stock |
| 5 | Reject quality | Goods moved to rejection/scrap |

**Test Data:**
```
Received: 1000 units
Passed QC: 980 units
Rejected: 20 units
Pass Rate: 98%
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-006: Multi-Product Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-006 |
| **Description** | Verify receipt with multiple products updates inventory correctly |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- PO with 5 different products
- All products received together

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open multi-product PO | PO with 5 lines displayed |
| 2 | Receive all products | Receipt shows all 5 lines |
| 3 | Enter quantities for each | All quantities entered |
| 4 | Validate receipt | All products updated |
| 5 | Check each product stock | All quantities increased |

**Test Data:**
```
Products: 5 SKUs
Quantities: 100, 200, 150, 300, 250 units
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-007: Purchase Return to Vendor

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-007 |
| **Description** | Verify purchase return process updates inventory |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Goods received: 200 units
- 20 units found damaged

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create return to vendor | Return picking created |
| 2 | Select 20 damaged units | Return for 20 units |
| 3 | Send goods to vendor | Stock reduced by 20 |
| 4 | Create vendor credit note | Credit note created |
| 5 | Check inventory | On hand: 180 units |

**Test Data:**
```
Received: 200 units
Return: 20 units
Final Stock: 180 units
Reason: Damaged
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-008: Partial Receipt with Backorder

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-008 |
| **Description** | Verify partial receipt creates backorder for remaining |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- PO: 1000 units
- Vendor delivers: 600 units first

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive 600 units | Receipt validated |
| 2 | Check backorder creation | Backorder for 400 units created |
| 3 | Check PO status | Partially received |
| 4 | Receive remaining 400 units | Second receipt validated |
| 5 | Check PO status | Fully received |

**Test Data:**
```
Ordered: 1000 units
1st Receipt: 600 units
2nd Receipt: 400 units
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-009: Drop Shipment Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-009 |
| **Description** | Verify drop shipment doesn't create internal stock movement |
| **Modules Involved** | Purchase, Inventory, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Drop shipment route configured
- Customer SO exists

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | SO triggers drop shipment PO | PO created |
| 2 | Confirm PO | Vendor delivers directly to customer |
| 3 | Check inventory | No internal stock move |
| 4 | Confirm receipt at customer | SO marked delivered |
| 5 | Process vendor bill | Bill linked to PO |

**Test Data:**
```
Route: Drop Shipment
Internal Stock: No change
Delivery: Direct vendor to customer
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-010: Landed Cost on Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-010 |
| **Description** | Verify landed costs are applied to receipt valuation |
| **Modules Involved** | Purchase, Inventory, Landing Cost |
| **Priority** | Critical |

**Pre-conditions:**
- Import shipment received
- Landed costs: Freight, Insurance, Duty

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive imported goods | Receipt validated |
| 2 | Create landed cost document | LC document created |
| 3 | Add cost lines (freight, duty) | Costs added |
| 4 | Compute landed costs | Costs allocated to products |
| 5 | Validate landed costs | Product cost price updated |

**Test Data:**
```
Product Cost: USD 10,000
Freight: USD 500
Insurance: USD 200
Duty: USD 2,500
Landed Cost: USD 13,200
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-011: Receipt with Serial Number Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-011 |
| **Description** | Verify serial number assignment on goods receipt |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Product tracked by serial numbers
- 10 units to receive

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open receipt | Receipt displayed |
| 2 | Assign serial numbers | SN-001 to SN-010 assigned |
| 3 | Validate receipt | All serial numbers recorded |
| 4 | Check product tracking | Serial numbers in stock |
| 5 | Trace serial numbers | Full traceability available |

**Test Data:**
```
Quantity: 10 units
Serial Numbers: SN-001 to SN-010
Tracking: Individual unit
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-012: Receipt with Lot Numbers

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-012 |
| **Description** | Verify lot number assignment and expiry tracking |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- FMCG product with expiry tracking
- Lot number and expiry date required

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive 500 units | Receipt open |
| 2 | Create lot: LOT-2026-001 | Lot created |
| 3 | Set expiry date: 2026-12-31 | Expiry recorded |
| 4 | Assign lot to receipt | 500 units linked to lot |
| 5 | Validate receipt | Lot in stock with expiry |

**Test Data:**
```
Lot: LOT-2026-001
Quantity: 500 units
Manufacture Date: 2026-01-15
Expiry Date: 2026-12-31
Shelf Life: 11.5 months
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-013: Multi-Warehouse Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-013 |
| **Description** | Verify PO with multiple destination warehouses |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- PO with lines for different warehouses
- Main: 300 units, Gulshan: 200 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO with multi-warehouse | PO lines with destination locations |
| 2 | Confirm PO | Two receipts created |
| 3 | Receive at Main | 300 units to Main Warehouse |
| 4 | Receive at Gulshan | 200 units to Gulshan Branch |
| 5 | Check warehouse stocks | Both warehouses updated |

**Test Data:**
```
Main Warehouse: 300 units
Gulshan Branch: 200 units
Total: 500 units
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-014: Purchase Order Amendment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-014 |
| **Description** | Verify PO modification updates linked receipts |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Confirmed PO for 500 units
- No goods received yet

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Unlock PO | PO in edit mode |
| 2 | Change quantity to 700 | Quantity updated |
| 3 | Save and lock | PO updated |
| 4 | Check receipt | Receipt quantity updated to 700 |
| 5 | Receive goods | 700 units received |

**Test Data:**
```
Original: 500 units
Amended: 700 units
Change: +200 units
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-015: Purchase Order Cancellation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-015 |
| **Description** | Verify PO cancellation removes pending receipts |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Confirmed PO
- Receipt pending (not received)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel PO | Cancel confirmation dialog |
| 2 | Confirm cancellation | PO cancelled |
| 3 | Check receipt status | Receipt cancelled |
| 4 | Check stock | No stock impact |
| 5 | Check accounting | No entries created |

**Test Data:**
```
PO State: Cancelled
Receipt State: Cancelled
Stock Impact: None
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-016: Vendor Bill without Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-016 |
| **Description** | Verify vendor bill can be created before receipt (pre-payment) |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Confirmed PO
- Vendor requires advance payment

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create bill from PO | Bill created |
| 2 | Check received quantity | Shows 0 received |
| 3 | Confirm bill | Bill posted, accrual entry created |
| 4 | Later receive goods | Goods received |
| 5 | Reconcile | Bill already paid, no double entry |

**Test Data:**
```
PO: 1000 units
Bill: 1000 units (advance)
Receipt: Later
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-017: Price Variance Handling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-017 |
| **Description** | Verify price difference between PO and Bill is handled |
| **Modules Involved** | Purchase, Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- PO price: USD 10.00
- Vendor bill price: USD 10.50 (price increase)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods at PO price | Stock valued at USD 10.00 |
| 2 | Create bill at USD 10.50 | Price variance detected |
| 3 | Confirm bill with variance | Price difference journal entry created |
| 4 | Check stock value | Updated to USD 10.50 (if perpetual) |
| 5 | Check price variance account | Variance posted to P&L |

**Test Data:**
```
PO Price: USD 10.00
Bill Price: USD 10.50
Variance: USD 0.50
Quantity: 1000 units
Total Variance: USD 500
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-018: Blanket PO with Releases

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-018 |
| **Description** | Verify blanket PO and individual release orders |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Blanket PO: 10,000 units for year
- Release 1: 2,000 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create blanket PO | Blanket PO created |
| 2 | Create release order | Release PO created from blanket |
| 3 | Confirm release | Receipt created |
| 4 | Receive 2,000 units | Stock updated |
| 5 | Check blanket balance | Remaining: 8,000 units |

**Test Data:**
```
Blanket: 10,000 units
Release 1: 2,000 units
Remaining: 8,000 units
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-019: Purchase with Consignment Stock

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-019 |
| **Description** | Verify consignment purchase doesn't affect owned stock |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Consignment location configured
- Vendor: Consignment Supplier

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create consignment PO | PO marked as consignment |
| 2 | Receive goods | Goods to consignment location |
| 3 | Check owned stock | No change to owned stock |
| 4 | Check consignment stock | 500 units in consignment |
| 5 | Sell from consignment | Ownership transfers on sale |

**Test Data:**
```
Consignment: 500 units
Owned Stock: Unchanged
Location: Consignment/Supplier-A
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-020: Currency Conversion on Import Purchase

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-020 |
| **Description** | Verify multi-currency handling in purchase and inventory |
| **Modules Involved** | Purchase, Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Vendor currency: USD
- Company currency: BDT
- Exchange rate: 1 USD = 110 BDT

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO in USD | PO amount: USD 10,000 |
| 2 | Confirm PO | Receipt created |
| 3 | Receive goods | Stock valued in BDT at current rate |
| 4 | Check inventory value | BDT 1,100,000 (10,000 × 110) |
| 5 | Create bill | Bill in USD, accounting in BDT |

**Test Data:**
```
PO Currency: USD
PO Amount: USD 10,000
Exchange Rate: 110 BDT/USD
BDT Value: BDT 1,100,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-021: Receipt with Multiple UOM

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-021 |
| **Description** | Verify UOM conversion on goods receipt |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Purchase UOM: Carton (50 units)
- Storage UOM: Unit
- PO: 20 Cartons

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive 20 Cartons | Receipt shows 20 Cartons |
| 2 | Convert to storage UOM | System converts to 1,000 Units |
| 3 | Validate receipt | Stock updated by 1,000 Units |
| 4 | Check stock report | Shows 1,000 Units |
| 5 | Check valuation | Based on unit cost |

**Test Data:**
```
Purchase: 20 Cartons
Conversion: 1 Carton = 50 Units
Stock: 1,000 Units
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-022: Purchase with Trade Discount

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-022 |
| **Description** | Verify trade discount handling in receipt valuation |
| **Modules Involved** | Purchase, Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- PO: 1,000 units @ BDT 100 = BDT 100,000
- Trade discount: 10%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO with discount | PO shows gross and net amounts |
| 2 | Confirm PO | Receipt created with net value |
| 3 | Receive goods | Stock valued at net cost |
| 4 | Check inventory value | BDT 90,000 (after discount) |
| 5 | Create bill | Bill reflects discount |

**Test Data:**
```
Gross Amount: BDT 100,000
Discount: 10% (BDT 10,000)
Net Amount: BDT 90,000
Unit Cost: BDT 90
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-023: Purchase with Cash Discount Terms

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-023 |
| **Description** | Verify cash discount (2/10 Net 30) handling |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Payment terms: 2% discount if paid within 10 days
- Bill amount: BDT 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create vendor bill | Bill: BDT 50,000 |
| 2 | Check payment terms | Shows "2/10 Net 30" |
| 3 | Pay within 10 days | Payment: BDT 49,000 |
| 4 | Check discount taken | BDT 1,000 discount recorded |
| 5 | Check vendor account | Fully reconciled |

**Test Data:**
```
Bill Amount: BDT 50,000
Discount: 2%
Discount Amount: BDT 1,000
Payment: BDT 49,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-024: Purchase Order with Down Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-024 |
| **Description** | Verify down payment handling in purchase flow |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- PO: BDT 200,000
- Down payment required: 30%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO | PO created |
| 2 | Create down payment invoice | Advance invoice: BDT 60,000 |
| 3 | Pay down payment | Payment recorded |
| 4 | Receive goods | Goods received |
| 5 | Create final bill | BDT 200,000 less advance paid |

**Test Data:**
```
PO Value: BDT 200,000
Down Payment: 30% (BDT 60,000)
Final Bill: BDT 140,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-025: Subcontracting Purchase Flow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-025 |
| **Description** | Verify subcontracting PO sends raw materials and receives finished goods |
| **Modules Involved** | Purchase, Inventory, Manufacturing |
| **Priority** | High |

**Pre-conditions:**
- Subcontractor configured
- BOM defined for finished product
- Raw materials in stock

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create subcontracting PO | PO for finished goods |
| 2 | Confirm PO | Raw material transfer created |
| 3 | Send raw materials | Raw stock reduced |
| 4 | Receive finished goods | Finished goods received |
| 5 | Check raw material consumption | Consumed in manufacturing order |

**Test Data:**
```
Finished Goods: 100 units
Raw Materials Sent: As per BOM
Labor/Service: Charged by subcontractor
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-026: Emergency Purchase Flow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-026 |
| **Description** | Verify expedited purchase process |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Stock-out situation
- Emergency supplier configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create emergency PO | PO marked as "Emergency" |
| 2 | Skip approval workflow | Direct confirmation |
| 3 | Confirm PO | Receipt created immediately |
| 4 | Expedite receipt | Same-day receiving |
| 5 | Update stock | Stock available for sales |

**Test Data:**
```
Type: Emergency
Approval: Bypassed
Priority: Highest
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-027: Purchase with Approved Vendor List

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-027 |
| **Description** | Verify only approved vendors can be used for specific products |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Product has approved vendor list
- Non-approved vendor exists

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Try PO with non-approved vendor | Warning: "Vendor not approved for this product" |
| 2 | Request vendor approval | Approval workflow initiated |
| 3 | Approve vendor | Vendor added to approved list |
| 4 | Create PO | PO accepted |
| 5 | Process normally | Standard flow |

**Test Data:**
```
Approved Vendors: Vendor A, Vendor B
Attempted Vendor: Vendor C
Result: Blocked then approved
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-028: Purchase with Minimum Order Quantity

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-028 |
| **Description** | Verify MOQ enforcement on purchase orders |
| **Modules Involved** | Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- Vendor MOQ: 500 units
- User tries to order 300 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO for 300 units | Warning: "Below MOQ of 500 units" |
| 2 | Try to confirm | Error: "Cannot confirm below MOQ" |
| 3 | Increase to 500 units | Accepted |
| 4 | Confirm PO | Success |
| 5 | Process normally | Standard flow |

**Test Data:**
```
MOQ: 500 units
Ordered: 300 units (rejected)
Adjusted: 500 units (accepted)
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-029: Purchase Lead Time Impact on Planning

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-029 |
| **Description** | Verify vendor lead time affects receipt scheduling |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Vendor lead time: 14 days
- Order date: 2026-03-01

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO | PO created |
| 2 | Check scheduled date | Receipt date: 2026-03-15 (14 days) |
| 3 | Confirm PO | Scheduled date locked |
| 4 | Monitor delay | Delay alerts if overdue |
| 5 | Receive goods | Actual date recorded |

**Test Data:**
```
Order Date: 2026-03-01
Lead Time: 14 days
Expected Receipt: 2026-03-15
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-030: Goods Received Note (GRN) Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-030 |
| **Description** | Verify GRN document generation and numbering |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Receipt ready for validation
- GRN numbering sequence configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods | Receipt validated |
| 2 | Check GRN number | GRN-2026-001 generated |
| 3 | Print GRN report | GRN report with details |
| 4 | File GRN | Document filed |
| 5 | Link to accounting | GRN referenced in journal entries |

**Test Data:**
```
GRN Number: GRN-2026-001
PO Reference: PO-2026-015
Receipt Date: 2026-03-10
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-031: Purchase with Inspection Results

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-031 |
| **Description** | Verify inspection results affect stock acceptance |
| **Modules Involved** | Purchase, Inventory, Quality |
| **Priority** | High |

**Pre-conditions:**
- Goods received: 1,000 units
- Quality inspection performed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive to QC location | Goods in QC |
| 2 | Perform inspection | Quality check done |
| 3 | Approve 950, reject 50 | Acceptance decision recorded |
| 4 | Move approved to stock | 950 units to stock |
| 5 | Move rejected to scrap | 50 units to rejection |
| 6 | Adjust vendor bill | Bill adjusted for accepted quantity |

**Test Data:**
```
Received: 1,000 units
Approved: 950 units (95%)
Rejected: 50 units (5%)
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-032: Purchase with Putaway Strategy

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-032 |
| **Description** | Verify putaway rules direct goods to correct locations |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Putaway rule: Cold storage items → Cold Zone
- Product: Frozen goods

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive frozen goods | Receipt created |
| 2 | Check suggested location | Cold Zone suggested |
| 3 | Validate receipt | Goods moved to Cold Zone |
| 4 | Check location stock | Stock in Cold Zone |
| 5 | Verify storage condition | Temperature recorded |

**Test Data:**
```
Product Category: Frozen
Putaway Rule: Cold Zone
Location: WH/Cold/Zone-A
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-033: Purchase Order with Multiple Deliveries

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-033 |
| **Description** | Verify multiple scheduled deliveries for same PO |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- PO: 3,000 units
- Delivery schedule: 1,000 per month

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO with delivery schedule | 3 receipt schedules |
| 2 | Month 1 receipt | 1,000 units received |
| 3 | Month 2 receipt | 1,000 units received |
| 4 | Month 3 receipt | 1,000 units received |
| 5 | Check PO status | Fully received |

**Test Data:**
```
Total: 3,000 units
Schedule: 1,000 × 3 months
Receipts: 3 separate receipts
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-034: Purchase with Import Documentation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-034 |
| **Description** | Verify import docs (Bill of Lading, Invoice, Packing List) attachment |
| **Modules Involved** | Purchase, Inventory, LC Management |
| **Priority** | High |

**Pre-conditions:**
- Import shipment arrived
- Documents available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods | Receipt created |
| 2 | Attach B/L copy | Document attached |
| 3 | Attach commercial invoice | Document attached |
| 4 | Attach packing list | Document attached |
| 5 | Complete documentation | All docs verified |

**Test Data:**
```
B/L Number: B/L-2026-12345
Invoice: INV-SUP-789
Packing List: PL-001
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-035: Purchase Receipt Valuation with Tax

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-035 |
| **Description** | Verify tax inclusion in inventory valuation |
| **Modules Involved** | Purchase, Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Purchase: BDT 100,000
- VAT 15%: BDT 15,000
- Inventory valuation method: Tax inclusive

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO with tax | PO includes VAT |
| 2 | Receive goods | Receipt validated |
| 3 | Check stock value | BDT 115,000 (incl. tax) |
| 4 | Create vendor bill | Bill with VAT separate |
| 5 | Check tax account | VAT posted to input tax account |

**Test Data:**
```
Net: BDT 100,000
VAT 15%: BDT 15,000
Gross: BDT 115,000
Stock Value: BDT 115,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-036: Purchase with Warranty Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-036 |
| **Description** | Verify warranty information capture on receipt |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Product has warranty period
- Warranty information required

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods | Receipt open |
| 2 | Enter warranty info | Warranty date recorded |
| 3 | Validate receipt | Warranty info saved |
| 4 | Check product warranty | Trackable by serial/lot |
| 5 | Warranty report | Available for tracking |

**Test Data:**
```
Purchase Date: 2026-03-01
Warranty Period: 1 year
Warranty Expiry: 2027-03-01
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-037: Purchase with Vendor Evaluation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-037 |
| **Description** | Verify vendor rating update based on receipt performance |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Vendor has historical ratings
- New receipt completed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Complete receipt | Goods received |
| 2 | Rate vendor delivery | On-time, quality rated |
| 3 | Enter evaluation scores | Scores recorded |
| 4 | Check vendor rating | Average rating updated |
| 5 | Generate vendor report | Performance report available |

**Test Data:**
```
Delivery Rating: 5/5 (on-time)
Quality Rating: 4/5 (minor defects)
Price Rating: 4/5
Overall: 4.3/5
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-038: Purchase with Alternative Product

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-038 |
| **Description** | Verify alternative product substitution on receipt |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- PO for Product A
- Vendor delivers Product B (approved alternative)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive Product B | System detects mismatch |
| 2 | Check alternative approval | Product B is approved alternative |
| 3 | Accept substitution | Receipt updated with Product B |
| 4 | Update PO | PO line changed to Product B |
| 5 | Stock updated | Product B stock increased |

**Test Data:**
```
Ordered: Product A
Delivered: Product B (alternative)
Approval: Pre-approved substitute
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-039: Purchase Receipt with Expiry Alert

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-039 |
| **Description** | Verify short-dated stock warning on receipt |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Current date: 2026-03-01
- Received goods expiry: 2026-04-15 (short dated)
- Warning threshold: 6 months

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods | Expiry date entered |
| 2 | System checks expiry | Warning: "Short-dated product" |
| 3 | Review and accept | Receipt proceeds |
| 4 | Special handling | Product flagged for quick sale |
| 5 | Expiry alert set | Alert for nearing expiry |

**Test Data:**
```
Current: 2026-03-01
Expiry: 2026-04-15 (1.5 months)
Warning: Short-dated
Shelf Life Remaining: 10%
```

**Status:** Not Executed

---

### Scenario INT-PUR-INV-040: Purchase Order Archival

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-INV-040 |
| **Description** | Verify completed PO archival process |
| **Modules Involved** | Purchase, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- PO fully received and billed
- All payments completed
- More than 1 year old

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify old completed PO | PO found |
| 2 | Archive PO | PO marked as archived |
| 3 | Check visibility | Not in active lists |
| 4 | Search archived | Found in archive search |
| 5 | Reporting | Still available in reports |

**Test Data:**
```
PO Date: 2025-01-15
Current Date: 2026-03-01
Status: Done
Action: Archived
```

**Status:** Not Executed

---

## 5. LC TO PURCHASE TO INVENTORY INTEGRATION (50 SCENARIOS)

### Module Interactions

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│    LC    │────►│    PO    │────►│  Receipt │────►│ Inventory│
│   Open   │     │  Create  │     │   Link   │     │  Update  │
└──────────┘     └──────────┘     └──────────┘     └──────────┘
      │                                              │
      │              ┌──────────┐                    │
      └─────────────►│ LC Costs │◄───────────────────┘
                     │  Track   │
                     └──────────┘
```

---

### Scenario INT-LC-PUR-INV-001: Create LC-Linked Purchase Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-001 |
| **Description** | Verify PO creation directly from approved LC |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Critical |

**Pre-conditions:**
- LC LC-2026-001 exists (Issued state)
- LC Amount: USD 50,000
- Beneficiary: Cyprus Trading Co.

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open issued LC | LC displayed |
| 2 | Click "Create PO" | PO creation wizard opened |
| 3 | Select products and quantities | PO lines populated |
| 4 | Check auto-filled values | Vendor, currency, LC reference filled |
| 5 | Confirm PO | PO created with LC link |
| 6 | Check LC utilization | LC shows linked PO |

**Test Data:**
```
LC: LC-2026-001
LC Amount: USD 50,000
PO Amount: USD 45,000
Remaining LC: USD 5,000
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-002: LC Value Tracking Through PO

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-002 |
| **Description** | Verify LC value utilization is tracked across multiple POs |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Critical |

**Pre-conditions:**
- LC Amount: USD 100,000
- PO-1 created: USD 40,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO-1 from LC | PO-1: USD 40,000 |
| 2 | Check LC utilization | Used: USD 40,000, Available: USD 60,000 |
| 3 | Create PO-2 from LC | PO-2: USD 50,000 |
| 4 | Check LC utilization | Used: USD 90,000, Available: USD 10,000 |
| 5 | Try to create PO-3 for USD 20,000 | Warning: "Insufficient LC value" |

**Test Data:**
```
LC Value: USD 100,000
PO-1: USD 40,000
PO-2: USD 50,000
PO-3 Attempt: USD 20,000 (blocked)
Remaining: USD 10,000
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-003: LC Amendment Increases PO Value

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-003 |
| **Description** | Verify LC amendment allows PO value increase |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC: USD 50,000
- PO: USD 45,000
- Need to increase PO to USD 55,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Request LC amendment | Amendment for +USD 10,000 |
| 2 | Approve amendment | LC value: USD 60,000 |
| 3 | Amend bank letter | Bank confirms amendment |
| 4 | Increase PO to USD 55,000 | PO updated |
| 5 | Check utilization | Used: USD 55,000, Available: USD 5,000 |

**Test Data:**
```
Original LC: USD 50,000
Amendment: +USD 10,000
New LC Value: USD 60,000
New PO Value: USD 55,000
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-004: Goods Receipt Linked to LC

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-004 |
| **Description** | Verify goods receipt shows LC reference and updates LC status |
| **Modules Involved** | LC Management, Purchase, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- LC-linked PO confirmed
- Goods arrived at port

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open PO receipt | Receipt displayed |
| 2 | Check LC reference | LC-2026-001 shown on receipt |
| 3 | Enter received quantity | 1000 units |
| 4 | Validate receipt | Stock updated |
| 5 | Check LC status | Status changed to "Partially Received" |

**Test Data:**
```
LC: LC-2026-001
PO: PO-2026-LC-001
Receipt: 1000 units
LC Status: Partially Received
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-005: LC Documents Verification on Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-005 |
| **Description** | Verify required LC documents are checked on goods receipt |
| **Modules Involved** | LC Management, Purchase, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- LC requires: B/L, Commercial Invoice, Packing List, Certificate of Origin
- Goods arrived

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open receipt | Document checklist displayed |
| 2 | Attach B/L | B/L checked |
| 3 | Attach Invoice | Invoice checked |
| 4 | Attach Packing List | Packing List checked |
| 5 | Attach Certificate | Certificate checked |
| 6 | Complete receipt | All documents verified |

**Test Data:**
```
Required Docs: 4
Attached: 4
Status: Complete
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-006: LC Expiry Warning Before Shipment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-006 |
| **Description** | Verify system warns when LC nearing expiry before shipment |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC Expiry: 2026-03-15
- Current date: 2026-03-01 (14 days remaining)
- Warning threshold: 15 days

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC dashboard | Warning: "LC-2026-001 expires in 14 days" |
| 2 | Check linked PO | PO shows shipment pending |
| 3 | Expedite shipment | Shipment rushed |
| 4 | Request extension if needed | Extension requested |
| 5 | Monitor LC status | Alert until shipment |

**Test Data:**
```
Expiry Date: 2026-03-15
Current Date: 2026-03-01
Days Remaining: 14
Warning Threshold: 15 days
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-007: Partial Shipment Under LC

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-007 |
| **Description** | Verify partial shipment handling for large LC orders |
| **Modules Involved** | LC Management, Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- LC: USD 100,000 for 5,000 units
- First shipment: 2,000 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive first shipment | 2,000 units received |
| 2 | Check LC balance | USD 60,000 remaining |
| 3 | Receive second shipment | 2,000 units received |
| 4 | Check LC balance | USD 20,000 remaining |
| 5 | Receive final shipment | 1,000 units received |
| 6 | Check LC status | Fully utilized |

**Test Data:**
```
LC Value: USD 100,000
Shipment 1: 2,000 units (USD 40,000)
Shipment 2: 2,000 units (USD 40,000)
Shipment 3: 1,000 units (USD 20,000)
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-008: LC Cancellation Before Shipment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-008 |
| **Description** | Verify LC cancellation blocks linked PO receipts |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC issued and linked to PO
- Goods not yet shipped

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel LC | LC cancelled with bank |
| 2 | Check system LC status | Status: Cancelled |
| 3 | Check linked PO | PO shows warning: "LC Cancelled" |
| 4 | Try to receive goods | Blocked: "LC Cancelled - Cannot Receive" |
| 5 | Cancel or amend PO | PO cancelled or new LC linked |

**Test Data:**
```
LC Status: Cancelled
PO Status: Blocked
Action: Cancel PO or relink
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-009: LC Payment at Sight

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-009 |
| **Description** | Verify sight LC payment processing upon document presentation |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Sight LC issued
- Documents presented by bank

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive documents from bank | Documents received |
| 2 | Verify documents | All documents match LC terms |
| 3 | Process payment | Payment of USD 50,000 |
| 4 | Record journal entry | Bank → Accounts Payable |
| 5 | Update LC status | Status: Paid |
| 6 | Receive goods later | Goods received against paid LC |

**Test Data:**
```
LC Type: Sight
Amount: USD 50,000
Payment: Documents against payment
Receipt: Goods to follow
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-010: Usance LC with Deferred Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-010 |
| **Description** | Verify usance LC payment scheduling at 90 days |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Usance LC: 90 days
- Documents accepted

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Accept documents | Documents accepted |
| 2 | Schedule payment | Payment due in 90 days |
| 3 | Record acceptance liability | Acceptance entry created |
| 4 | Track maturity date | Maturity date recorded |
| 5 | Process payment at maturity | Payment executed on day 90 |

**Test Data:**
```
LC Type: Usance
Tenor: 90 days
Acceptance Date: 2026-03-01
Maturity Date: 2026-05-30
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-011: LC Margin Calculation and Block

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-011 |
| **Description** | Verify LC margin (10-15%) is blocked in bank account |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- LC Amount: USD 100,000
- Margin requirement: 10%
- Exchange rate: 110 BDT/USD

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create LC | LC details entered |
| 2 | Calculate margin | Margin: USD 10,000 = BDT 1,100,000 |
| 3 | Block margin amount | Bank blocks BDT 1,100,000 |
| 4 | Record journal entry | Margin blocked entry posted |
| 5 | Check bank balance | Available balance reduced by margin |

**Test Data:**
```
LC Amount: USD 100,000
Margin %: 10%
Margin USD: USD 10,000
Margin BDT: BDT 1,100,000
Exchange Rate: 110
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-012: LC Amendment with Cost Impact

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-012 |
| **Description** | Verify LC amendment fees are tracked and allocated |
| **Modules Involved** | LC Management, Purchase, Landing Cost |
| **Priority** | High |

**Pre-conditions:**
- LC amendment required (quantity increase)
- Amendment fee: USD 150

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create amendment request | Amendment created |
| 2 | Pay amendment fee | Fee paid to bank |
| 3 | Record amendment cost | Cost linked to LC |
| 4 | Process amendment | LC updated |
| 5 | Allocate cost to landing cost | Fee added to product landed cost |

**Test Data:**
```
Amendment Fee: USD 150
Exchange Rate: 110
Fee BDT: BDT 16,500
Allocation: To product landed cost
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-013: LC Documents Discrepancy Handling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-013 |
| **Description** | Verify document discrepancy handling and waiver process |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Documents presented with discrepancy (quantity mismatch)
- LC terms strict

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Bank notifies discrepancy | Discrepancy alert received |
| 2 | Review discrepancy details | Quantity: B/L shows 990 vs LC 1000 |
| 3 | Accept or reject | Decision: Accept with short-ship |
| 4 | Issue waiver | Waiver letter issued |
| 5 | Process payment/advice | Payment processed |

**Test Data:**
```
LC Quantity: 1000 units
B/L Quantity: 990 units
Discrepancy: 10 units short
Action: Accept with waiver
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-014: Back-to-Back LC Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-014 |
| **Description** | Verify back-to-back LC creation from master LC |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Master LC received from customer: USD 100,000
- Need to open back-to-back LC to supplier: USD 80,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record master LC | Master LC recorded |
| 2 | Create back-to-back LC | New LC linked to master |
| 3 | Set value (80% of master) | Value: USD 80,000 |
| 4 | Issue to supplier | LC issued to supplier |
| 5 | Track linkage | Master LC shows linked back-to-back |

**Test Data:**
```
Master LC: USD 100,000
Back-to-Back LC: USD 80,000
Margin: 20% retained
Linkage: Tracked
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-015: LC Insurance Requirement Verification

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-015 |
| **Description** | Verify marine insurance coverage meets LC requirements |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC requires: 110% CIF value insurance
- Insurance policy received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC insurance clause | 110% CIF required |
| 2 | Verify insurance policy | Policy amount: 110% of invoice |
| 3 | Check coverage period | Warehouse to warehouse |
| 4 | Validate insurance certificate | Certificate matches LC |
| 5 | Accept documents | Insurance requirement met |

**Test Data:**
```
CIF Value: USD 50,000
Insurance Required: 110% = USD 55,000
Policy Coverage: USD 55,000
Status: Compliant
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-016: Transshipment and Partial Shipment Terms

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-016 |
| **Description** | Verify LC terms for transshipment and partial shipments |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- LC allows partial shipments
- LC prohibits transshipment

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC terms | Partial: Allowed, Transshipment: Prohibited |
| 2 | First partial shipment | Shipment accepted |
| 3 | Second partial shipment | Shipment accepted |
| 4 | B/L shows transshipment | Flag: Transshipment detected |
| 5 | Reject or accept | Decision based on LC terms |

**Test Data:**
```
Partial Shipments: Allowed
Transshipment: Prohibited
Shipments: 2 partial (OK)
Transshipment: Detected (Review)
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-017: LC Latest Shipment Date Compliance

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-017 |
| **Description** | Verify shipment date compliance with LC latest shipment date |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Critical |

**Pre-conditions:**
- LC Latest Shipment Date: 2026-04-30
- B/L Date: 2026-04-28

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC latest shipment date | 2026-04-30 |
| 2 | Check B/L date | 2026-04-28 |
| 3 | Verify compliance | Within date (OK) |
| 4 | If B/L shows 2026-05-02 | Discrepancy: Late shipment |
| 5 | Handle discrepancy | Waiver or rejection |

**Test Data:**
```
Latest Shipment: 2026-04-30
B/L Date: 2026-04-28
Status: Compliant
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-018: LC Negotiation with Confirming Bank

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-018 |
| **Description** | Verify confirmed LC negotiation process |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Confirmed LC with advising bank
- Documents presented for negotiation

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Present documents to advising bank | Documents submitted |
| 2 | Bank negotiates documents | Payment processed by confirming bank |
| 3 | Receive payment | Funds credited |
| 4 | Bank charges deducted | Negotiation fees deducted |
| 5 | Record transaction | Journal entry posted |

**Test Data:**
```
LC Type: Confirmed
Negotiation Amount: USD 50,000
Negotiation Fee: USD 250
Net Received: USD 49,750
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-019: LC Transfer to Second Beneficiary

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-019 |
| **Description** | Verify transferable LC process to secondary supplier |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- Transferable LC received
- Need to transfer portion to actual manufacturer

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Request LC transfer | Transfer request to bank |
| 2 | Specify second beneficiary | Manufacturer details |
| 3 | Set transfer amount | USD 40,000 of USD 50,000 |
| 4 | Bank issues transferred LC | Secondary LC issued |
| 5 | Track both LCs | Original and transferred tracked |

**Test Data:**
```
Original LC: USD 50,000
Transferred: USD 40,000
Retained: USD 10,000
Second Beneficiary: Manufacturer
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-020: LC Standby for Performance Bond

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-020 |
| **Description** | Verify standby LC for supplier performance guarantee |
| **Modules Involved** | LC Management |
| **Priority** | Medium |

**Pre-conditions:**
- Standby LC issued for supplier performance
- Contract value: USD 200,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Issue standby LC | Standby LC issued |
| 2 | Supplier meets obligations | No claim on standby |
| 3 | Contract completed | Standby LC expired/cancelled |
| 4 | If supplier defaults | Claim process initiated |
| 5 | Process claim | Payment under standby |

**Test Data:**
```
Standby LC: USD 200,000
Type: Performance Guarantee
Status: Active → Expired
Claim: None (successful performance)
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-021: LC Reversal Journal Entries

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-021 |
| **Description** | Verify journal entries when LC is cancelled and margin released |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | High |

**Pre-conditions:**
- LC margin blocked: BDT 1,100,000
- LC cancelled before shipment

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel LC with bank | Cancellation processed |
| 2 | Request margin release | Release requested |
| 3 | Bank releases margin | Margin unblocked |
| 4 | Record reversal entry | Margin blocked account reversed |
| 5 | Bank balance restored | Available balance increased |

**Test Data:**
```
Blocked Margin: BDT 1,100,000
Cancellation: Approved
Reversal Entry: Dr Bank, Cr LC Margin Blocked
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-022: Multi-Currency LC with Exchange Rate Variation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-022 |
| **Description** | Verify exchange rate impact on LC payment and inventory |
| **Modules Involved** | LC Management, Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- LC: USD 50,000
- Rate at LC open: 110 BDT/USD
- Rate at payment: 112 BDT/USD

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Block margin at 110 | BDT 5,500,000 blocked |
| 2 | Payment at rate 112 | Payment: BDT 5,600,000 |
| 3 | Calculate exchange difference | Difference: BDT 100,000 |
| 4 | Record exchange loss | Loss to P&L |
| 5 | Update inventory value | Based on actual payment rate |

**Test Data:**
```
LC Value: USD 50,000
Rate (Open): 110
Rate (Payment): 112
Difference: 2 BDT/USD
Exchange Loss: BDT 100,000
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-023: LC-Linked PO Approval Workflow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-023 |
| **Description** | Verify approval workflow for LC-linked purchase orders |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC exists and approved
- PO value exceeds user approval limit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO from LC | PO created |
| 2 | Submit for approval | Approval workflow triggered |
| 3 | Manager review | LC linkage verified |
| 4 | Approve PO | PO approved |
| 5 | Proceed with confirmation | PO confirmed |

**Test Data:**
```
PO Value: USD 75,000
User Limit: USD 50,000
Approval: Required
Status: Approved
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-024: LC Utilization Report Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-024 |
| **Description** | Verify LC utilization tracking and reporting |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple LCs active
- Various utilization levels

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate LC report | Report requested |
| 2 | Check utilization by LC | Each LC shows used/remaining |
| 3 | Check total exposure | Total LC liability |
| 4 | Check margin blocked | Total margin held |
| 5 | Export for management | Report exported |

**Test Data:**
```
Active LCs: 10
Total Value: USD 500,000
Utilized: USD 350,000
Remaining: USD 150,000
Margin Blocked: BDT 5,500,000
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-025: LC-PO Receipt with Duty Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-025 |
| **Description** | Verify duty calculation triggered on LC-linked import receipt |
| **Modules Involved** | LC Management, Purchase, Landing Cost |
| **Priority** | Critical |

**Pre-conditions:**
- LC-linked goods received
- Import duty applicable

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive LC-linked goods | Receipt validated |
| 2 | Trigger landed cost | Landing cost document suggested |
| 3 | Calculate import duty | Duty calculated: 25% of CIF |
| 4 | Add other costs | Freight, insurance, VAT added |
| 5 | Allocate to products | Costs allocated |

**Test Data:**
```
CIF Value: USD 50,000
Import Duty 25%: USD 12,500
VAT 15%: USD 9,375
Other Costs: USD 2,000
Total Landed: USD 73,875
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-026: LC Amendment Fee Allocation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-026 |
| **Description** | Verify LC amendment fees are allocated to relevant shipments |
| **Modules Involved** | LC Management, Landing Cost |
| **Priority** | Medium |

**Pre-conditions:**
- LC amended twice
- Amendment fees: USD 150 + USD 150 = USD 300
- Two shipments under LC

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record amendment fees | Fees recorded against LC |
| 2 | First shipment arrives | Fee portion allocated |
| 3 | Second shipment arrives | Remaining fee allocated |
| 4 | Check landed cost | Fees included in product cost |
| 5 | Verify allocation fairness | Proportional to shipment value |

**Test Data:**
```
Total Amendment Fees: USD 300
Shipment 1 Value: 60% of LC
Shipment 2 Value: 40% of LC
Allocation 1: USD 180
Allocation 2: USD 120
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-027: LC Status Dashboard Update

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-027 |
| **Description** | Verify LC status updates in real-time dashboard |
| **Modules Involved** | LC Management, Purchase, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- LC dashboard active
- Multiple LCs in various states

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | View LC dashboard | All LCs displayed |
| 2 | Confirm PO linked to LC | Status: "In Use" |
| 3 | Receive goods | Status: "Partially Received" |
| 4 | Complete all receipts | Status: "Fully Received" |
| 5 | Make payment | Status: "Closed" |

**Test Data:**
```
LC Status Flow: Open → In Use → Partially Received → Fully Received → Closed
Dashboard: Real-time updates
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-028: LC Documents Digital Storage

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-028 |
| **Description** | Verify all LC documents are stored and retrievable |
| **Modules Involved** | LC Management, Document Management |
| **Priority** | Medium |

**Pre-conditions:**
- LC with all documents
- Document management system configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Upload LC application | Document stored |
| 2 | Upload LC copy | Document stored |
| 3 | Upload amendments | Documents stored with version |
| 4 | Upload shipping docs | B/L, Invoice, Packing List stored |
| 5 | Retrieve documents | All documents accessible |

**Test Data:**
```
Documents: LC, Amendments, B/L, Invoice, Packing List, Certificate
Storage: Digital with indexing
Retention: 7 years
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-029: LC-Related Vendor Performance Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-029 |
| **Description** | Verify vendor performance tracking for LC suppliers |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Low |

**Pre-conditions:**
- Multiple shipments under LCs from same vendor
- Performance metrics tracked

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Track on-time delivery | Percentage calculated |
| 2 | Track document accuracy | Discrepancy rate calculated |
| 3 | Track quality | Acceptance rate calculated |
| 4 | Generate vendor scorecard | Scorecard available |
| 5 | Use for future LC decisions | Data informs LC limits |

**Test Data:**
```
Vendor: Cyprus Trading Co.
On-time Delivery: 85%
Document Accuracy: 95%
Quality Acceptance: 98%
Overall Score: B+
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-030: LC Audit Trail

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-030 |
| **Description** | Verify complete audit trail for LC lifecycle |
| **Modules Involved** | LC Management |
| **Priority** | High |

**Pre-conditions:**
- LC exists with full lifecycle
- Audit logging enabled

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | View LC audit trail | All changes listed |
| 2 | Check creation record | Created by, date, time |
| 3 | Check amendment records | Each amendment logged |
| 4 | Check approval records | All approvals logged |
| 5 | Export audit trail | Report generated for auditors |

**Test Data:**
```
LC: LC-2026-001
Events: 15
Users: 5
Amendments: 2
Approvals: 4
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-031: Revolving LC Auto-Replenishment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-031 |
| **Description** | Verify revolving LC value auto-replenishment after payment |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Revolving LC: USD 100,000
- First shipment: USD 40,000 (paid)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | First shipment paid | USD 40,000 paid |
| 2 | Check LC value | Auto-replenished to USD 100,000 |
| 3 | Use for second shipment | New PO created |
| 4 | Second shipment paid | USD 50,000 paid |
| 5 | Value replenished | Back to USD 100,000 |

**Test Data:**
```
LC Type: Revolving
Limit: USD 100,000
Shipment 1: USD 40,000 (replenished)
Shipment 2: USD 50,000 (replenished)
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-032: LC Force Majeure Extension

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-032 |
| **Description** | Verify LC extension due to force majeure (shipping delays) |
| **Modules Involved** | LC Management |
| **Priority** | Medium |

**Pre-conditions:**
- LC nearing expiry
- Force majeure event (port strike)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify force majeure | Event documented |
| 2 | Request extension | Extension request to bank |
| 3 | Provide documentation | Force majeure proof attached |
| 4 | Bank approves extension | LC expiry extended |
| 5 | Record extension | LC document updated |

**Test Data:**
```
Original Expiry: 2026-03-15
Force Majeure: Port strike
Extension: 30 days
New Expiry: 2026-04-15
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-033: LC Provisional Acceptance

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-033 |
| **Description** | Verify provisional acceptance of documents with minor discrepancies |
| **Modules Involved** | LC Management |
| **Priority** | Medium |

**Pre-conditions:**
- Documents with minor discrepancy
- LC allows provisional acceptance

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Documents received with typo | Minor spelling discrepancy |
| 2 | Request provisional acceptance | Request to bank |
| 3 | Bank accepts provisionally | Payment processed with reserve |
| 4 | If beneficiary corrects | Reserve released |
| 5 | If not corrected | Claim processed |

**Test Data:**
```
Discrepancy: Minor spelling
Acceptance: Provisional
Reserve: Held by bank
Outcome: Depends on correction
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-034: LC-PO Matching Automatic

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-034 |
| **Description** | Verify automatic matching of LC with PO upon receipt |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Multiple LCs and POs active
- Goods received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Goods arrive at port | Shipment identified |
| 2 | System matches to LC | LC-2026-003 matched |
| 3 | System matches to PO | PO-2026-045 matched |
| 4 | Verify quantities | Match confirmed |
| 5 | Process receipt | Linked to LC and PO |

**Test Data:**
```
Shipment ID: CONT-2026-12345
Matched LC: LC-2026-003
Matched PO: PO-2026-045
Match Confidence: 95%
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-035: LC Cost Center Allocation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-035 |
| **Description** | Verify LC and associated costs are allocated to correct cost center |
| **Modules Involved** | LC Management, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- LC for specific division
- Cost center: Import Division

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create LC with cost center | Cost center: Import Division |
| 2 | All costs tagged | Margin, fees tagged |
| 3 | Payment recorded | Payment to cost center |
| 4 | Goods received | Inventory to division |
| 5 | Reporting | Costs visible in division reports |

**Test Data:**
```
Cost Center: Import Division
LC Value: USD 50,000
All Costs: Tagged to Import Division
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-036: LC SWIFT Message Integration

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-036 |
| **Description** | Verify SWIFT message parsing for LC MT700/MT707 |
| **Modules Involved** | LC Management, Banking Integration |
| **Priority** | High |

**Pre-conditions:**
- SWIFT connectivity established
- MT700 received from bank

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive SWIFT MT700 | Message received |
| 2 | Parse message | LC details extracted |
| 3 | Auto-create LC draft | Draft LC created |
| 4 | Review and approve | User reviews parsed data |
| 5 | Confirm LC | LC confirmed in system |

**Test Data:**
```
SWIFT Type: MT700
Content: LC Issuance
Parsed Fields: 40A, 20, 31C, 31D, 50, 59, 32B, etc.
Auto-creation: Draft
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-037: LC Multiple Shipments Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-037 |
| **Description** | Verify tracking of multiple shipments under single LC |
| **Modules Involved** | LC Management, Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- LC allows 3 partial shipments
- First 2 shipments completed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Shipment 1 received | Tracked against LC |
| 2 | Shipment 2 received | Tracked against LC |
| 3 | Check LC shipments | 2 of 3 shipments displayed |
| 4 | Shipment 3 received | All shipments complete |
| 5 | Check LC utilization | 100% utilized |

**Test Data:**
```
Allowed Shipments: 3
Shipment 1: 1000 units
Shipment 2: 1500 units
Shipment 3: 500 units
Total: 3000 units
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-038: LC Proforma to Final Invoice

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-038 |
| **Description** | Verify LC adjustment when proforma differs from final invoice |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- LC based on proforma: USD 48,000
- Final invoice: USD 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | LC opened on proforma | USD 48,000 |
| 2 | Final invoice received | USD 50,000 |
| 3 | Detect overage | USD 2,000 over LC |
| 4 | Request LC amendment | Amendment for +USD 2,500 (with tolerance) |
| 5 | Process documents | Documents accepted |

**Test Data:**
```
Proforma: USD 48,000
Final Invoice: USD 50,000
Difference: USD 2,000
Action: Amendment or tolerance
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-039: LC Availability Notification

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-039 |
| **Description** | Verify notification to procurement when LC issued and available |
| **Modules Involved** | LC Management, Purchase, Notifications |
| **Priority** | Medium |

**Pre-conditions:**
- LC issued by bank
- Procurement team waiting

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Bank issues LC | LC status: Issued |
| 2 | System notification sent | Email to procurement |
| 3 | Notification content | LC number, value, beneficiary |
| 4 | Procurement notified | Team aware |
| 5 | PO creation initiated | PO created from LC |

**Test Data:**
```
Notification: Email + System Alert
Recipients: Procurement team
Content: LC issued details
Action: PO creation
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-040: LC Insurance Claim Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-040 |
| **Description** | Verify insurance claim process for damaged LC shipment |
| **Modules Involved** | LC Management, Insurance, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Shipment received damaged
- Marine insurance in place

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Document damage | Damage report created |
| 2 | Notify insurance | Claim filed |
| 3 | Surveyor inspection | Inspection completed |
| 4 | Claim approval | Claim approved |
| 5 | Receive compensation | Payment received |
| 6 | Adjust inventory | Damaged quantity written off |

**Test Data:**
```
Shipment Value: USD 50,000
Damage: 20% (USD 10,000)
Claim: USD 10,000
Compensation: Received
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-041: LC Beneficiary Change

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-041 |
| **Description** | Verify LC beneficiary change process |
| **Modules Involved** | LC Management |
| **Priority** | Low |

**Pre-conditions:**
- LC issued to Supplier A
- Need to change to Supplier B

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Request beneficiary change | Amendment request |
| 2 | Bank approves change | Amendment issued |
| 3 | Update LC record | Beneficiary updated |
| 4 | Notify new beneficiary | Supplier B notified |
| 5 | Proceed with shipments | Shipments from Supplier B |

**Test Data:**
```
Original Beneficiary: Supplier A
New Beneficiary: Supplier B
Amendment: MT707
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-042: LC Incoterms Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-042 |
| **Description** | Verify Incoterms on shipping documents match LC requirements |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC requires CIF Incoterms
- B/L shows FOB

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC Incoterms | CIF required |
| 2 | Check B/L Incoterms | FOB stated |
| 3 | Detect discrepancy | Incoterms mismatch |
| 4 | Request waiver or correction | Decision made |
| 5 | Process accordingly | Waiver issued or documents corrected |

**Test Data:**
```
LC Incoterms: CIF
Document Incoterms: FOB
Discrepancy: Yes
Action: Waiver required
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-043: LC Payment Terms Alignment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-043 |
| **Description** | Verify PO payment terms align with LC terms |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | High |

**Pre-conditions:**
- LC: 90 days usance
- PO being created

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create PO from LC | PO payment terms auto-set |
| 2 | Check payment terms | 90 days usance |
| 3 | Verify alignment | Matches LC terms |
| 4 | If mismatch detected | Warning displayed |
| 5 | Confirm PO | Terms aligned with LC |

**Test Data:**
```
LC Terms: 90 days usance
PO Terms: 90 days usance
Alignment: Matched
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-044: LC Port of Loading/Discharge Verification

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-044 |
| **Description** | Verify shipping ports match LC specifications |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- LC specifies: Loading: Limassol, Discharge: Chittagong
- B/L shows actual ports

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC ports | Limassol → Chittagong |
| 2 | Check B/L ports | Limassol → Chittagong |
| 3 | Verify match | Ports match (OK) |
| 4 | If different ports | Discrepancy flagged |
| 5 | Handle discrepancy | Waiver or rejection |

**Test Data:**
```
LC Loading: Limassol
LC Discharge: Chittagong
B/L Loading: Limassol
B/L Discharge: Chittagong
Status: Compliant
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-045: LC Notify Party Verification

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-045 |
| **Description** | Verify notify party on B/L matches LC requirements |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- LC specifies notify party: Smart Distribution Ltd
- B/L received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC notify party | Smart Distribution Ltd |
| 2 | Check B/L notify party | Smart Distribution Ltd |
| 3 | Verify match | Match confirmed |
| 4 | If mismatch | Discrepancy noted |
| 5 | Take action | Correct or waive |

**Test Data:**
```
LC Notify Party: Smart Distribution Ltd
B/L Notify Party: Smart Distribution Ltd
Match: Yes
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-046: LC Description of Goods Matching

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-046 |
| **Description** | Verify goods description on invoice matches LC |
| **Modules Involved** | LC Management, Purchase |
| **Priority** | Critical |

**Pre-conditions:**
- LC describes: "SmartCare Wet Wipes 80pcs"
- Invoice received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC description | "SmartCare Wet Wipes 80pcs" |
| 2 | Check invoice description | "SmartCare Wet Wipes 80pcs" |
| 3 | Verify exact match | Match confirmed |
| 4 | If different wording | Discrepancy flagged |
| 5 | Handle per banking norms | Waiver or correction |

**Test Data:**
```
LC Description: SmartCare Wet Wipes 80pcs
Invoice Description: SmartCare Wet Wipes 80pcs
Match: Exact
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-047: LC Bank Charges Allocation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-047 |
| **Description** | Verify LC opening and amendment charges allocation to import cost |
| **Modules Involved** | LC Management, Landing Cost |
| **Priority** | High |

**Pre-conditions:**
- LC opened with charges: BDT 25,000
- Goods received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record LC charges | BDT 25,000 recorded |
| 2 | Link charges to LC | Charges linked |
| 3 | Goods received | Receipt processed |
| 4 | Allocate charges to landed cost | Charges included in valuation |
| 5 | Update product cost | Cost price includes LC charges |

**Test Data:**
```
LC Charges: BDT 25,000
Allocation: To landed cost
Product Cost Impact: Included
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-048: LC Credit Available By Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-048 |
| **Description** | Verify LC credit availability terms (payment/negotiation/acceptance) |
| **Modules Involved** | LC Management |
| **Priority** | High |

**Pre-conditions:**
- LC states: "Credit available by acceptance"
- Documents presented

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check LC credit availability | By acceptance |
| 2 | Present documents | Documents to bank |
| 3 | Bank acceptance | Draft accepted |
| 4 | Schedule maturity | 90 days from acceptance |
| 5 | Payment at maturity | Payment processed |

**Test Data:**
```
Credit Available: By acceptance
Acceptance Date: 2026-03-01
Maturity: 2026-05-30
Payment: At maturity
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-049: LC Confirmation Instructions

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-049 |
| **Description** | Verify LC confirmation instructions are followed |
| **Modules Involved** | LC Management |
| **Priority** | Medium |

**Pre-conditions:**
- LC: "Confirm" requested
- Advising bank confirms

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check confirmation instruction | "Confirm" requested |
| 2 | Bank adds confirmation | Confirmation added |
| 3 | Record confirmation | Confirmation details recorded |
| 4 | Confirmation charges | Charges calculated |
| 5 | Beneficiary notification | Notified of confirmation |

**Test Data:**
```
Confirmation: Requested
Confirmed By: Advising Bank
Charges: USD 500
Status: Confirmed
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-050: LC Settlement and Closure

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-050 |
| **Description** | Verify complete LC settlement and closure process |
| **Modules Involved** | LC Management, Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- All shipments received
- All payments made
- Margin released

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Verify all receipts complete | 100% received |
| 2 | Verify all payments made | All payments processed |
| 3 | Release remaining margin | Margin unblocked |
| 4 | Update LC status | Status: Closed |
| 5 | Archive LC record | Record archived |
| 6 | Final report | Closure report generated |

**Test Data:**
```
LC Value: USD 100,000
Utilized: USD 100,000
Payments: Complete
Margin: Released
Status: Closed
```

**Status:** Not Executed

---

## 6. LANDING COST TO PURCHASE TO INVENTORY TO ACCOUNTING (50 SCENARIOS)

### Module Interactions

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│  Import  │────►│  Landing │────►│ Inventory│────►│ Accounting│
│  Receipt │     │   Cost   │     │  Update  │     │  Journal  │
│          │     │ Calculate│     │          │     │  Entries  │
└──────────┘     └────┬─────┘     └──────────┘     └──────────┘
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
   ┌─────────┐   ┌─────────┐   ┌─────────┐
   │  Duty   │   │ Freight │   │  VAT    │
   │  25%    │   │Insurance│   │  15%    │
   └─────────┘   └─────────┘   └─────────┘
```

---

### Scenario INT-LAND-PUR-INV-ACCT-001: Basic Landing Cost Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-001 |
| **Description** | Verify basic landed cost calculation with all components |
| **Modules Involved** | Landing Cost, Purchase, Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Import shipment received: CIF USD 50,000
- Bangladesh customs duty structure configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create landed cost document | Document created from receipt |
| 2 | Import CIF value | USD 50,000 (auto-populated) |
| 3 | Calculate CD (Customs Duty) 25% | USD 12,500 |
| 4 | Calculate RD (Regulatory Duty) 3% | USD 1,500 |
| 5 | Calculate SD (Supplementary Duty) 20% | USD 10,000 |
| 6 | Calculate VAT 15% on (CIF+CD+RD+SD) | USD 11,025 |
| 7 | Add AIT 5% | USD 2,500 |
| 8 | Add AT 3% | USD 1,500 |
| 9 | Add freight, insurance, handling | USD 3,000 |
| 10 | Compute total landed cost | USD 92,025 |

**Test Data:**
```
CIF: USD 50,000
CD 25%: USD 12,500
RD 3%: USD 1,500
SD 20%: USD 10,000
VAT 15%: USD 11,025
AIT 5%: USD 2,500
AT 3%: USD 1,500
Freight/Handling: USD 3,000
-------------------
Total Landed: USD 92,025 (184% of CIF)
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-002: Landing Cost Allocation by Quantity

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-002 |
| **Description** | Verify landing cost allocation by quantity to multiple products |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Shipment contains 2 products
- Total landing cost: BDT 500,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create landed cost for shipment | Document created |
| 2 | Select allocation method: By Quantity | Method selected |
| 3 | Product A: 600 units | Allocated 60% = BDT 300,000 |
| 4 | Product B: 400 units | Allocated 40% = BDT 200,000 |
| 5 | Compute per unit cost | A: BDT 500/unit, B: BDT 500/unit |
| 6 | Validate landed cost | Costs allocated |

**Test Data:**
```
Total Cost: BDT 500,000
Product A: 600 units → BDT 300,000 (BDT 500/unit)
Product B: 400 units → BDT 200,000 (BDT 500/unit)
Allocation: By Quantity (Equal per unit)
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-003: Landing Cost Allocation by Value

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-003 |
| **Description** | Verify landing cost allocation proportional to product value |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Shipment with different value products
- Total landing cost: BDT 400,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create landed cost | Document created |
| 2 | Select allocation: By Value | Method selected |
| 3 | Product A value: BDT 600,000 (60%) | Allocated BDT 240,000 |
| 4 | Product B value: BDT 400,000 (40%) | Allocated BDT 160,000 |
| 5 | Calculate unit costs | Based on value proportion |
| 6 | Validate | Allocation correct |

**Test Data:**
```
Total Landing Cost: BDT 400,000
Product A: Value BDT 600,000 → Allocated BDT 240,000 (60%)
Product B: Value BDT 400,000 → Allocated BDT 160,000 (40%)
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-004: Landing Cost Allocation by Weight

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-004 |
| **Description** | Verify landing cost allocation based on product weight |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Shipment contains heavy and light products
- Freight cost significant

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create landed cost | Document created |
| 2 | Select allocation: By Weight | Method selected |
| 3 | Product A: 1000 kg (66.7%) | Allocated 66.7% of freight |
| 4 | Product B: 500 kg (33.3%) | Allocated 33.3% of freight |
| 5 | Verify weight-based allocation | Freight cost by weight |
| 6 | Other costs by chosen method | As configured |

**Test Data:**
```
Total Weight: 1500 kg
Product A: 1000 kg (66.7%)
Product B: 500 kg (33.3%)
Freight Cost: BDT 30,000
Allocation: A = BDT 20,000, B = BDT 10,000
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-005: Landing Cost Allocation by Volume

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-005 |
| **Description** | Verify landing cost allocation by volume (CBM) |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Container shipment
- Products have different volumes
- Ocean freight to allocate

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create landed cost | Document created |
| 2 | Select allocation: By Volume | Method selected |
| 3 | Product A: 10 CBM (50%) | Allocated 50% of ocean freight |
| 4 | Product B: 10 CBM (50%) | Allocated 50% of ocean freight |
| 5 | Verify CBM allocation | Costs by volume |

**Test Data:**
```
Total Volume: 20 CBM
Ocean Freight: BDT 100,000
Product A: 10 CBM → BDT 50,000
Product B: 10 CBM → BDT 50,000
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-006: Mixed Allocation Methods

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-006 |
| **Description** | Verify different allocation methods for different cost types |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Multiple cost types with different allocation needs

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create landed cost | Document created |
| 2 | Duty/VAT: Allocate by Value | As per customs valuation |
| 3 | Freight: Allocate by Weight | As per actual freight basis |
| 4 | Insurance: Allocate by Value | As per insured value |
| 5 | Handling: Allocate by Quantity | Per unit handling |
| 6 | Compute total | All costs allocated correctly |

**Test Data:**
```
Duty: By Value (customs)
Freight: By Weight
Insurance: By Value
Handling: By Quantity
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-007: Standard Cost Update on Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-007 |
| **Description** | Verify product standard cost updates after landed cost validation |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Product costing method: Standard
- Initial standard cost: BDT 500

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check initial standard cost | BDT 500 |
| 2 | Receive import shipment | Goods received |
| 3 | Calculate landed cost | New cost: BDT 650 |
| 4 | Validate landed cost | Journal entries posted |
| 5 | Check product standard cost | Updated to BDT 650 |

**Test Data:**
```
Initial Standard Cost: BDT 500
Landed Cost per Unit: BDT 650
Cost Update: Standard cost revised to BDT 650
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-008: Average Cost Update on Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-008 |
| **Description** | Verify average cost recalculation after landed cost validation |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Product costing method: Average
- Existing stock: 100 units @ BDT 500
- New receipt: 100 units @ BDT 600 (before landing cost)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check current average cost | BDT 500 |
| 2 | Receive 100 units @ BDT 600 | Receipt done |
| 3 | Calculate landed cost | Additional BDT 50/unit |
| 4 | New receipt cost: BDT 650 | Landed cost added |
| 5 | Validate landed cost | Average recalculated |
| 6 | Check new average | (100×500 + 100×650)/200 = BDT 575 |

**Test Data:**
```
Existing: 100 units @ BDT 500 = BDT 50,000
New Receipt: 100 units @ BDT 650 = BDT 65,000
Total: 200 units = BDT 115,000
New Average: BDT 575
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-009: Journal Entry Generation for Duties

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-ACCT-009 |
| **Description** | Verify journal entries for customs duty payment |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Customs duty paid: BDT 250,000
- Landed cost ready for validation

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Landed cost computed | Duty: BDT 250,000 |
| 2 | Validate landed cost | Journal entries generated |
| 3 | Check inventory valuation | Dr Inventory BDT 250,000 |
| 4 | Check customs duty payable | Cr Customs Duty Payable BDT 250,000 |
| 5 | When duty paid | Dr Customs Duty Payable, Cr Bank |

**Test Data:**
```
Customs Duty: BDT 250,000
Entry 1: Dr Inventory 250,000, Cr Customs Duty Payable 250,000
Entry 2: Dr Customs Duty Payable 250,000, Cr Bank 250,000
```

**Status:** Not Executed

---

### Scenario INT-LC-PUR-INV-ACCT-010: VAT Input Tax Credit Recording

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LC-PUR-INV-ACCT-010 |
| **Description** | Verify input VAT is recorded separately for tax credit |
| **Modules Involved** | Landing Cost, Accounting, VAT |
| **Priority** | Critical |

**Pre-conditions:**
- Import VAT paid: BDT 150,000
- VAT recovery eligible

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Landed cost computed | VAT: BDT 150,000 |
| 2 | Validate landed cost | Entries generated |
| 3 | Check inventory entry | Inventory includes VAT |
| 4 | Check VAT input account | Dr Input VAT BDT 150,000 |
| 5 | Check VAT payable | Cr VAT Payable BDT 150,000 |
| 6 | Mushak 6.3 generated | VAT document created |

**Test Data:**
```
Import VAT: BDT 150,000
Inventory: Includes VAT in cost
Input VAT: Recorded for credit
Mushak: 6.3 generated
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-011: AIT (Advance Income Tax) Recording

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-011 |
| **Description** | Verify AIT is recorded as advance tax adjustment |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | High |

**Pre-conditions:**
- AIT paid on import: BDT 50,000
- Income tax return filed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Landed cost computed | AIT: BDT 50,000 |
| 2 | Validate landed cost | AIT recorded to inventory |
| 3 | AIT recorded as asset | Dr Advance Income Tax BDT 50,000 |
| 4 | Annual tax return | AIT claimed as adjustment |
| 5 | Tax liability reduced | By BDT 50,000 |

**Test Data:**
```
AIT Paid: BDT 50,000
Inventory Cost: Includes AIT
Tax Treatment: Advance payment
Adjustment: Against annual tax
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-012: AT (Advance Trade VAT) Recording

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-012 |
| **Description** | Verify AT is recorded and adjustable against output VAT |
| **Modules Involved** | Landing Cost, Accounting, VAT |
| **Priority** | High |

**Pre-conditions:**
- AT paid: BDT 30,000
- Mushak 6.3 issued

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Landed cost computed | AT: BDT 30,000 |
| 2 | Validate landed cost | AT recorded to inventory |
| 3 | AT recorded as advance VAT | Dr Advance VAT (AT) BDT 30,000 |
| 4 | Mushak 6.3 | Shows AT separately |
| 5 | Monthly VAT return | AT adjustable against output VAT |

**Test Data:**
```
AT Paid: BDT 30,000
Inventory: Includes AT
Mushak 6.3: Shows AT
Adjustment: Against output VAT
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-013: Multi-Currency Landing Cost Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-013 |
| **Description** | Verify landing cost in BDT for USD-denominated import |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Import: USD 50,000
- Exchange rate: 110 BDT/USD
- Duties calculated on BDT value

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Convert CIF to BDT | USD 50,000 × 110 = BDT 5,500,000 |
| 2 | Calculate CD 25% on BDT | BDT 1,375,000 |
| 3 | Calculate other duties | On BDT base |
| 4 | Add BDT costs | Freight, handling in BDT |
| 5 | Total landed cost in BDT | BDT 10,115,500 |

**Test Data:**
```
CIF USD: USD 50,000
Rate: 110
CIF BDT: BDT 5,500,000
CD 25%: BDT 1,375,000
VAT 15%: BDT 1,031,250
Others: BDT 2,209,250
Total: BDT 10,115,500
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-014: Landed Cost Reversal

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-014 |
| **Description** | Verify landed cost reversal when receipt is cancelled |
| **Modules Involved** | Landing Cost, Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Landed cost validated
- Need to cancel receipt

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel goods receipt | Receipt cancelled |
| 2 | System reverses landed cost | Reversal journal created |
| 3 | Check inventory | Stock reduced, cost reversed |
| 4 | Check accounting | Reversal entries posted |
| 5 | Landed cost status | Marked as cancelled |

**Test Data:**
```
Original Landed Cost: BDT 500,000
Reversal: Full reversal
Inventory: Reduced
Accounting: Reversal entries
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-015: Landed Cost Adjustment After Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-015 |
| **Description** | Verify adjustment to landed cost after initial validation |
| **Modules Involved** | Landing Cost, Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Landed cost validated: BDT 500,000
- Additional freight invoice received: BDT 20,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Original landed cost posted | BDT 500,000 |
| 2 | Additional cost identified | BDT 20,000 freight |
| 3 | Create adjustment | Adjustment entry |
| 4 | Allocate additional cost | To products |
| 5 | Update inventory value | Inventory increased by BDT 20,000 |
| 6 | Adjusting journal | Dr Inventory, Cr Freight Payable |

**Test Data:**
```
Original: BDT 500,000
Additional Freight: BDT 20,000
Adjusted Total: BDT 520,000
Entry: Adjustment journal
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-016: Landed Cost with Demurrage Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-016 |
| **Description** | Verify demurrage charges inclusion in landed cost |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Container delayed at port
- Demurrage charged: BDT 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive demurrage invoice | BDT 50,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | Based on allocation method |
| 4 | Validate | Demurrage in product cost |
| 5 | Expense or capitalize | Based on company policy |

**Test Data:**
```
Demurrage: BDT 50,000
Treatment: Add to landed cost
Allocation: By value
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-017: Landed Cost with Detention Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-017 |
| **Description** | Verify detention charges for late container return |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Container not returned on time
- Detention charges: BDT 25,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive detention invoice | BDT 25,000 |
| 2 | Decision: Expense or capitalize | Based on policy |
| 3 | If capitalize: Add to landed cost | Included in valuation |
| 4 | If expense: Direct to P&L | Expense recorded |
| 5 | Record accordingly | Journal entry posted |

**Test Data:**
```
Detention: BDT 25,000
Treatment: Expense (penalty)
Account: Port Charges Expense
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-018: Landed Cost with Customs Penalty

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-018 |
| **Description** | Verify customs penalty treatment (not included in inventory) |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Customs penalty assessed: BDT 10,000
- For documentation error

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive penalty notice | BDT 10,000 |
| 2 | Record as expense | Penalty not part of inventory |
| 3 | Journal entry | Dr Penalty Expense, Cr Bank |
| 4 | Verify not in landed cost | Inventory cost unchanged |
| 5 | Pay penalty | Payment processed |

**Test Data:**
```
Penalty: BDT 10,000
Treatment: Expense
Not included: In inventory cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-019: Landed Cost with Agency Commission

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-019 |
| **Description** | Verify C&F agent commission in landed cost |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- C&F agent commission: BDT 30,000
- For customs clearance services

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive agent invoice | BDT 30,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By allocation method |
| 4 | Validate | Commission in product cost |
| 5 | Journal entry | Dr Inventory, Cr Agent Payable |

**Test Data:**
```
C&F Commission: BDT 30,000
Treatment: Include in landed cost
Allocation: By value
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-020: Landed Cost with THC (Terminal Handling)

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-020 |
| **Description** | Verify terminal handling charges in landed cost |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- THC charged: BDT 15,000
- Port handling charges

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive THC invoice | BDT 15,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate by volume/weight | Based on shipment |
| 4 | Validate | THC in product cost |
| 5 | Journal entry | Posted |

**Test Data:**
```
THC: BDT 15,000
Treatment: Include in landed cost
Allocation: By volume
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-021: Landed Cost with Container Cleaning

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-021 |
| **Description** | Verify container cleaning charges treatment |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Container cleaning required: BDT 5,000
- Hygiene requirements for FMCG

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive cleaning invoice | BDT 5,000 |
| 2 | Decision: Include or expense | Policy decision |
| 3 | If regular: Include in cost | Added to landed cost |
| 4 | If exceptional: Expense | Direct to P&L |
| 5 | Record accordingly | Journal posted |

**Test Data:**
```
Cleaning: BDT 5,000
Treatment: Include (regular)
Allocation: By quantity
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-022: Landed Cost with Fumigation Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-022 |
| **Description** | Verify fumigation charges for agricultural/pharma imports |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Fumigation required by customs
- Fumigation cost: BDT 8,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive fumigation invoice | BDT 8,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value/quantity |
| 4 | Validate | Fumigation in cost |
| 5 | Certificate received | Fumigation certificate filed |

**Test Data:**
```
Fumigation: BDT 8,000
Required: By customs
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-023: Landed Cost with Surveyor Fees

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-023 |
| **Description** | Verify surveyor/inspection fees in landed cost |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Third-party surveyor engaged
- Surveyor fees: BDT 12,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive surveyor invoice | BDT 12,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By allocation method |
| 4 | Validate | Surveyor fees in cost |
| 5 | Report attached | Survey report filed |

**Test Data:**
```
Surveyor Fees: BDT 12,000
Purpose: Quality inspection
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-024: Landed Cost with Port Storage

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-024 |
| **Description** | Verify port storage charges beyond free days |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Free days: 4 days
- Actual storage: 7 days
- Storage charges: BDT 18,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive storage invoice | BDT 18,000 |
| 2 | Evaluate treatment | Delay caused by documentation |
| 3 | Add to landed cost | If delay normal |
| 4 | Or expense | If delay due to negligence |
| 5 | Record accordingly | Journal posted |

**Test Data:**
```
Storage: BDT 18,000
Free Days: 4
Used Days: 7
Chargeable: 3 days
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-025: Landed Cost with Weighbridge Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-025 |
| **Description** | Verify weighbridge charges for weight verification |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Weighbridge verification required
- Charges: BDT 2,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive weighbridge invoice | BDT 2,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Weight certificate | Document filed |
| 4 | Allocate by weight | Logical allocation |
| 5 | Validate | Charges in product cost |

**Test Data:**
```
Weighbridge: BDT 2,000
Verification: Weight check
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-026: Landed Cost with Documentation Fees

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-026 |
| **Description** | Verify import documentation fees (IRC, IMP) |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- IRC (Import Registration Certificate) renewal fee
- Fee: BDT 10,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Pay IRC fee | BDT 10,000 |
| 2 | Decision: Direct or allocate | Annual fee vs per shipment |
| 3 | If per shipment: Add to cost | Allocated proportionally |
| 4 | If annual: Prepay and amortize | Asset then expense |
| 5 | Record accordingly | Journal posted |

**Test Data:**
```
IRC Fee: BDT 10,000
Type: Annual renewal
Treatment: Allocate to shipments
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-027: Landed Cost with Bank Charges (L/C)

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-027 |
| **Description** | Verify LC opening charges allocation to landed cost |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | High |

**Pre-conditions:**
- LC opening charges: BDT 25,000
- Amendment charges: BDT 5,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Total LC charges | BDT 30,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value |
| 4 | Validate | LC charges in cost |
| 5 | Journal entry | Posted to inventory |

**Test Data:**
```
LC Opening: BDT 25,000
Amendment: BDT 5,000
Total: BDT 30,000
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-028: Landed Cost with Swift Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-028 |
| **Description** | Verify SWIFT message charges for international transfers |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- SWIFT charges: BDT 3,000
- For LC messages

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive SWIFT charges | BDT 3,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value |
| 4 | Validate | Charges in product cost |
| 5 | Journal entry | Posted |

**Test Data:**
```
SWIFT Charges: BDT 3,000
Purpose: LC messaging
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-029: Landed Cost with Courier Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-029 |
| **Description** | Verify international courier charges for documents |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Document courier charges: BDT 5,000
- DHL/FedEx for original documents

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive courier invoice | BDT 5,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value |
| 4 | Validate | Charges in cost |
| 5 | Journal entry | Posted |

**Test Data:**
```
Courier: BDT 5,000
Carrier: DHL
Purpose: Document delivery
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-030: Landed Cost with Insurance Premium

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-030 |
| **Description** | Verify marine insurance premium allocation |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Marine insurance premium: BDT 15,000
- Coverage: 110% of CIF

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive insurance invoice | BDT 15,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate by value | Higher value = more insurance |
| 4 | Validate | Insurance in product cost |
| 5 | Policy document | Filed with LC docs |

**Test Data:**
```
Insurance: BDT 15,000
Coverage: 110% of CIF
Rate: 0.3% of insured value
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-031: Landed Cost with Exchange Rate Difference

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-031 |
| **Description** | Verify exchange rate difference on foreign currency payments |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | High |

**Pre-conditions:**
- CIF: USD 50,000
- Rate at receipt: 110
- Rate at payment: 112

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record at receipt rate | BDT 5,500,000 |
| 2 | Payment at current rate | BDT 5,600,000 |
| 3 | Exchange difference | BDT 100,000 loss |
| 4 | Treatment: Inventory or P&L | Policy decision |
| 5 | If inventory: Add to landed cost | Cost increased |
| 6 | If P&L: Exchange loss | Expense recorded |

**Test Data:**
```
USD 50,000 @ 110 = BDT 5,500,000
USD 50,000 @ 112 = BDT 5,600,000
Difference: BDT 100,000 loss
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-032: Landed Cost with Interest on Usance LC

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-032 |
| **Description** | Verify interest on usance LC period treatment |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Usance LC: 90 days
- Interest charged: BDT 45,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Interest calculated | BDT 45,000 for 90 days |
| 2 | Treatment decision | Capitalize or expense |
| 3 | If capitalize: Add to landed cost | Interest in product cost |
| 4 | If expense: Finance cost | P&L expense |
| 5 | Record accordingly | Journal posted |

**Test Data:**
```
LC Amount: USD 50,000
Tenor: 90 days
Interest Rate: 12% p.a.
Interest: BDT 45,000
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-033: Landed Cost with Commission to Agent

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-033 |
| **Description** | Verify buying agent commission in landed cost |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Buying agent commission: 2% of FOB
- FOB: USD 40,000
- Commission: USD 800

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate commission | USD 800 |
| 2 | Convert to BDT | BDT 88,000 @ 110 |
| 3 | Add to landed cost | Included in valuation |
| 4 | Allocate to products | By value |
| 5 | Validate | Commission in product cost |

**Test Data:**
```
FOB: USD 40,000
Commission: 2% = USD 800
In BDT: BDT 88,000
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-034: Landed Cost with Pre-Shipment Inspection

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-034 |
| **Description** | Verify pre-shipment inspection (PSI) charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- PSI required by Bangladesh Bank
- SGS/Bureau Veritas inspection
- Fee: BDT 20,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive PSI invoice | BDT 20,000 |
| 2 | PSI certificate received | Clean report of findings |
| 3 | Add to landed cost | Included in valuation |
| 4 | Allocate to products | By value |
| 5 | Validate | PSI fee in product cost |

**Test Data:**
```
PSI Fee: BDT 20,000
Inspector: SGS
Certificate: Clean Report
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-035: Landed Cost with Certificate of Origin Fee

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-035 |
| **Description** | Verify certificate of origin charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Certificate of origin required
- Chamber of commerce fee: BDT 3,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive certificate fee | BDT 3,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value |
| 4 | Validate | Fee in product cost |
| 5 | Certificate filed | With LC documents |

**Test Data:**
```
Certificate Fee: BDT 3,000
Issuer: Chamber of Commerce
Origin: Cyprus
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-036: Landed Cost with Container Seal Fee

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-036 |
| **Description** | Verify container seal charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- High-security seal required
- Seal fee: BDT 1,500

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive seal fee | BDT 1,500 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value/quantity |
| 4 | Validate | Fee in product cost |
| 5 | Seal number recorded | For tracking |

**Test Data:**
```
Seal Fee: BDT 1,500
Type: High-security bolt seal
Number: BOLT123456
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-037: Landed Cost with Palletization Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-037 |
| **Description** | Verify palletization at origin port |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Palletization done at origin
- Charge: USD 200 = BDT 22,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive palletization charge | BDT 22,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By quantity |
| 4 | Validate | Charge in product cost |
| 5 | Pallet count recorded | For warehouse |

**Test Data:**
```
Palletization: BDT 22,000
Pallets: 10
Charge per pallet: BDT 2,200
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-038: Landed Cost with Shrink Wrapping

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-038 |
| **Description** | Verify shrink wrapping charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Shrink wrapping done
- Charge: BDT 5,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive shrink wrap charge | BDT 5,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By quantity |
| 4 | Validate | Charge in product cost |
| 5 | Journal entry | Posted |

**Test Data:**
```
Shrink Wrapping: BDT 5,000
Pallets Wrapped: 10
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-039: Landed Cost with Labeling/Tagging

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-039 |
| **Description** | Verify barcode/labeling charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Barcode labeling done
- Charge: BDT 3,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive labeling charge | BDT 3,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By quantity |
| 4 | Validate | Charge in product cost |
| 5 | Labels verified | Scanning works |

**Test Data:**
```
Labeling: BDT 3,000
Labels: 500
Cost per label: BDT 6
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-040: Landed Cost with Testing Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-040 |
| **Description** | Verify laboratory testing charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Lab testing required
- Testing fee: BDT 12,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive testing invoice | BDT 12,000 |
| 2 | Test report: Pass | Quality confirmed |
| 3 | Add to landed cost | Included in valuation |
| 4 | Allocate to tested products | By value |
| 5 | Validate | Testing cost in product cost |

**Test Data:**
```
Testing: BDT 12,000
Lab: BSTI approved
Result: Pass
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-041: Landed Cost with Temporary Import License

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-041 |
| **Description** | Verify temporary import license fees |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Temporary import for exhibition
- License fee: BDT 8,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive license fee | BDT 8,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value |
| 4 | Validate | Fee in product cost |
| 5 | Re-export tracking | Temporary import flagged |

**Test Data:**
```
License Fee: BDT 8,000
Type: Temporary import
Duration: 6 months
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-042: Landed Cost with Bond License

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-042 |
| **Description** | Verify bonded warehouse license charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Bonded warehouse storage
- License fee: BDT 15,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive bond license fee | BDT 15,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to bonded products | By value |
| 4 | Validate | Fee in product cost |
| 5 | Bond tracking | Customs bond record |

**Test Data:**
```
Bond License: BDT 15,000
Warehouse: Customs bonded
Duration: Annual
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-043: Landed Cost with Baggage Declaration

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-043 |
| **Description** | Verify air freight baggage/sample declaration charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Sample shipment by air
- Declaration fee: BDT 2,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive declaration fee | BDT 2,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to samples | By value |
| 4 | Validate | Fee in cost |
| 5 | Sample tracking | For marketing/QC |

**Test Data:**
```
Declaration: BDT 2,000
Shipment: Samples by air
Purpose: Marketing
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-044: Landed Cost with Miscellaneous Handling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-044 |
| **Description** | Verify miscellaneous handling charges |
| **Modules Involved** | Landing Cost, Inventory |
| **Priority** | Low |

**Pre-conditions:**
- Miscellaneous charges: BDT 4,000
- Various small port charges

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive miscellaneous charges | BDT 4,000 |
| 2 | Add to landed cost | Included in valuation |
| 3 | Allocate to products | By value |
| 4 | Validate | Charges in cost |
| 5 | Journal entry | Posted |

**Test Data:**
```
Miscellaneous: BDT 4,000
Components: Various port fees
Treatment: Include in landed cost
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-045: Landed Cost Reconciliation Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-ACCT-045 |
| **Description** | Verify landed cost reconciliation with actual payments |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Landed cost validated
- Actual payments made

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate reconciliation report | Report created |
| 2 | Compare estimated vs actual | Variances identified |
| 3 | Check duty payments | Match with customs |
| 4 | Check freight payments | Match with forwarder |
| 5 | Check other costs | All verified |

**Test Data:**
```
Estimated: BDT 500,000
Actual: BDT 495,000
Variance: BDT 5,000 favorable
Status: Reconciled
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-046: Landed Cost Report by Product

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-046 |
| **Description** | Verify landed cost breakdown by product report |
| **Modules Involved** | Landing Cost, Reporting |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple shipments landed
- Costs allocated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate product landed cost report | Report created |
| 2 | Check by product | Each product's total cost |
| 3 | Check cost components | CIF, duty, freight breakdown |
| 4 | Compare historical | Trend analysis |
| 5 | Export for analysis | Excel/PDF export |

**Test Data:**
```
Report: Landed Cost by Product
Products: All imported
Period: FY 2026
Format: Detailed breakdown
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-047: Landed Cost Impact on Gross Margin

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-047 |
| **Description** | Verify accurate landed cost for correct gross margin calculation |
| **Modules Involved** | Landing Cost, Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Product landed cost: BDT 650
- Selling price: BDT 850

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check product cost | BDT 650 (with landed cost) |
| 2 | Make sale | Selling price BDT 850 |
| 3 | Calculate COGS | BDT 650 |
| 4 | Calculate gross profit | BDT 200 |
| 5 | Calculate gross margin | 23.5% |
| 6 | Verify accuracy | Correct margin reported |

**Test Data:**
```
Landed Cost: BDT 650
Selling Price: BDT 850
Gross Profit: BDT 200
Margin: 23.5%
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-048: Landed Cost Year-End Adjustment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-048 |
| **Description** | Verify year-end landed cost accruals and adjustments |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Goods received before year-end
- Some costs not yet invoiced

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify uninvoiced costs | Freight, duty estimated |
| 2 | Create accrual | Accrual journal entry |
| 3 | Include in landed cost | Estimated costs added |
| 4 | Year-end reporting | Accurate inventory valuation |
| 5 | Reverse and actualize next year | Adjustment in new year |

**Test Data:**
```
Received: Before year-end
Uninvoiced: BDT 50,000
Accrual: Created
Reversal: Next year
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-049: Landed Cost with Related Party Transactions

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-049 |
| **Description** | Verify landed cost for related party imports |
| **Modules Involved** | Landing Cost, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Import from related party
- Transfer pricing considerations

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Import at transfer price | Price set per policy |
| 2 | Calculate landed cost | Including all components |
| 3 | Document related party | Flagged in system |
| 4 | Disclosure reporting | For financial statements |
| 5 | Tax compliance | Meet transfer pricing rules |

**Test Data:**
```
Related Party: Yes
Transfer Price: USD 50,000
Arm's Length: Documented
Landed Cost: Calculated normally
```

**Status:** Not Executed

---

### Scenario INT-LAND-PUR-INV-ACCT-050: Landed Cost Audit Trail

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-LAND-PUR-INV-ACCT-050 |
| **Description** | Verify complete audit trail for landed cost calculations |
| **Modules Involved** | Landing Cost, Audit |
| **Priority** | High |

**Pre-conditions:**
- Landed cost validated
- Audit requested

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate audit trail | All changes logged |
| 2 | Check calculation history | Formula steps recorded |
| 3 | Check allocation basis | Method documented |
| 4 | Check approval chain | Approvers recorded |
| 5 | Check journal postings | Entries traceable |

**Test Data:**
```
Landed Cost: LC-2026-001
Changes: 2 amendments
Allocations: By value
Approvals: 2 levels
Audit: Complete trail
```

**Status:** Not Executed

---

## 7. INVENTORY TO ACCOUNTING INTEGRATION (30 SCENARIOS)

### Module Interactions

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Stock     │────►│  Valuation  │────►│  Accounting │
│   Moves     │     │   Layer     │     │   Entries   │
└─────────────┘     └─────────────┘     └─────────────┘
       │                                    │
       │              ┌─────────────┐       │
       └─────────────►│    COGS     │◄──────┘
                      │ Recognition │
                      └─────────────┘
```

---

### Scenario INT-INV-ACCT-001: Stock Receipt Accounting Entry

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-001 |
| **Description** | Verify accounting entry for goods receipt |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Product received: 100 units @ BDT 500
- Perpetual inventory enabled

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive 100 units | Receipt validated |
| 2 | Check journal entry | Dr Inventory BDT 50,000 |
| 3 | Check credit entry | Cr Stock Input BDT 50,000 |
| 4 | Check when PO confirmed | Cr Accounts Payable BDT 50,000 |
| 5 | Verify balance | Inventory increased |

**Test Data:**
```
Receipt: 100 units @ BDT 500
Entry: Dr Inventory 50,000, Cr Stock Input 50,000
Final: Cr Accounts Payable 50,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-002: COGS Recognition on Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-002 |
| **Description** | Verify COGS recognition when goods delivered to customer |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Product cost: BDT 500/unit
- 50 units delivered to customer

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Deliver 50 units | Delivery validated |
| 2 | Check COGS entry | Dr COGS BDT 25,000 |
| 3 | Check inventory reduction | Cr Inventory BDT 25,000 |
| 4 | Check COGS account | Increased by BDT 25,000 |
| 5 | Check inventory balance | Reduced by BDT 25,000 |

**Test Data:**
```
Delivery: 50 units @ BDT 500
COGS: BDT 25,000
Inventory: Reduced by BDT 25,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-003: Stock Adjustment Accounting - Gain

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-003 |
| **Description** | Verify accounting for positive stock adjustment |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Physical count: 105 units (system shows 100)
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create inventory adjustment | +5 units |
| 2 | Validate adjustment | Adjustment posted |
| 3 | Check entry | Dr Inventory BDT 2,500 |
| 4 | Check offset | Cr Inventory Gain BDT 2,500 |
| 5 | Check inventory balance | Increased by 5 units, BDT 2,500 |

**Test Data:**
```
System: 100 units
Physical: 105 units
Adjustment: +5 units @ BDT 500
Entry: Dr Inventory 2,500, Cr Inventory Gain 2,500
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-004: Stock Adjustment Accounting - Loss

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-004 |
| **Description** | Verify accounting for negative stock adjustment |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Physical count: 95 units (system shows 100)
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create inventory adjustment | -5 units |
| 2 | Validate adjustment | Adjustment posted |
| 3 | Check entry | Dr Inventory Loss BDT 2,500 |
| 4 | Check offset | Cr Inventory BDT 2,500 |
| 5 | Check inventory balance | Reduced by 5 units, BDT 2,500 |

**Test Data:**
```
System: 100 units
Physical: 95 units
Adjustment: -5 units @ BDT 500
Entry: Dr Inventory Loss 2,500, Cr Inventory 2,500
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-005: Inter-Warehouse Transfer Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-005 |
| **Description** | Verify accounting entries for inter-warehouse transfer |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Transfer 50 units from Main to Gulshan
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create internal transfer | Transfer created |
| 2 | Send from Main | No accounting entry (same company) |
| 3 | Receive at Gulshan | No accounting entry |
| 4 | Check Main stock | Reduced by 50 units |
| 5 | Check Gulshan stock | Increased by 50 units |
| 6 | Verify no P&L impact | Internal transfer only |

**Test Data:**
```
Transfer: 50 units @ BDT 500
Source: Main Warehouse
Destination: Gulshan Branch
Accounting: No entry (internal)
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-006: Scrap Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-006 |
| **Description** | Verify accounting for scrapped inventory |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- 10 units damaged and scrapped
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create scrap move | 10 units to scrap location |
| 2 | Validate scrap | Scrap move posted |
| 3 | Check entry | Dr Scrap Loss BDT 5,000 |
| 4 | Check offset | Cr Inventory BDT 5,000 |
| 5 | Check scrap location | 10 units at zero value |

**Test Data:**
```
Scrap: 10 units @ BDT 500
Entry: Dr Scrap Loss 5,000, Cr Inventory 5,000
Location: Scrap (zero value)
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-007: Stock Valuation at Year-End

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-007 |
| **Description** | Verify year-end inventory valuation report |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Multiple products in stock
- Year-end: December 31, 2026

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate inventory valuation report | Report created |
| 2 | Check quantities | All stock counted |
| 3 | Check valuations | At correct cost |
| 4 | Check accounting tie | Matches GL balance |
| 5 | Report for auditors | Export available |

**Test Data:**
```
Date: December 31, 2026
Products: All SKUs
Valuation: By costing method
Report: For audit
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-008: FIFO Cost Layer Consumption

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-008 |
| **Description** | Verify FIFO cost layer consumption on delivery |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Layer 1: 50 units @ BDT 400
- Layer 2: 50 units @ BDT 500
- Sell 70 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Deliver 70 units | Delivery validated |
| 2 | Check COGS composition | FIFO layers consumed |
| 3 | Layer 1 consumed | 50 units @ BDT 400 = BDT 20,000 |
| 4 | Layer 2 consumed | 20 units @ BDT 500 = BDT 10,000 |
| 5 | Total COGS | BDT 30,000 |

**Test Data:**
```
Layer 1: 50 @ BDT 400
Layer 2: 50 @ BDT 500
Sale: 70 units
COGS: (50×400) + (20×500) = BDT 30,000
Remaining: 30 @ BDT 500
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-009: Average Cost Recalculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-009 |
| **Description** | Verify average cost recalculation on new receipt |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Current: 100 units @ BDT 500 = BDT 50,000
- New receipt: 100 units @ BDT 600

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive 100 @ BDT 600 | Receipt validated |
| 2 | Calculate new average | (50,000 + 60,000) / 200 |
| 3 | New average cost | BDT 550 per unit |
| 4 | Check stock valuation | 200 units @ BDT 550 = BDT 110,000 |
| 5 | Future sales use new average | COGS @ BDT 550 |

**Test Data:**
```
Before: 100 @ BDT 500 = BDT 50,000
Receipt: 100 @ BDT 600 = BDT 60,000
After: 200 @ BDT 550 = BDT 110,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-010: Standard Cost Variance

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-010 |
| **Description** | Verify standard cost variance posting |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Standard cost: BDT 500
- Actual receipt: BDT 550
- 100 units received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive at actual BDT 550 | Receipt validated |
| 2 | Inventory recorded at standard | BDT 50,000 (100×500) |
| 3 | Price variance | BDT 5,000 (100×50) |
| 4 | Check entry | Dr Inventory 50,000 |
| 5 | Check variance | Dr Price Variance 5,000 |
| 6 | Check AP | Cr AP 55,000 |

**Test Data:**
```
Standard: BDT 500
Actual: BDT 550
Variance: BDT 50 unfavorable
Quantity: 100 units
Variance Amount: BDT 5,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-011: Inventory Provision for Obsolescence

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-011 |
| **Description** | Verify inventory provision journal entry |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Slow-moving inventory identified
- Provision required: BDT 100,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate provision | BDT 100,000 |
| 2 | Create provision entry | Dr Inventory Provision Expense |
| 3 | Check credit | Cr Inventory Provision (contra asset) |
| 4 | Check balance sheet | Inventory net of provision |
| 5 | Period-end reporting | Provision disclosed |

**Test Data:**
```
Inventory Value: BDT 500,000
Provision: BDT 100,000
Net Inventory: BDT 400,000
Entry: Dr Provision Expense, Cr Provision
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-012: Inventory Return to Supplier Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-012 |
| **Description** | Verify accounting for purchase return |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Return 20 units to supplier
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create return | Return validated |
| 2 | Check inventory | Cr Inventory BDT 10,000 |
| 3 | Check AP adjustment | Dr AP BDT 10,000 |
| 4 | Or check refund receivable | Dr Vendor Refund Receivable |
| 5 | Balance verification | Inventory reduced, AP reduced |

**Test Data:**
```
Return: 20 units @ BDT 500
Entry: Dr AP 10,000, Cr Inventory 10,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-013: Customer Return Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-013 |
| **Description** | Verify accounting for customer return |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Customer returns 10 units
- Original COGS: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive customer return | Return validated |
| 2 | Check inventory | Dr Inventory BDT 5,000 |
| 3 | Check COGS reversal | Cr COGS BDT 5,000 |
| 4 | Check sales return | Dr Sales Return |
| 5 | Check AR adjustment | Cr AR |

**Test Data:**
```
Return: 10 units @ BDT 500 COGS
Entry: Dr Inventory 5,000, Cr COGS 5,000
Sales: Dr Sales Return, Cr AR
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-014: Stock Consumption in Manufacturing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-014 |
| **Description** | Verify raw material consumption accounting |
| **Modules Involved** | Inventory, Manufacturing, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Production order consumes raw materials
- Raw material cost: BDT 10,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Consume raw materials | Consumption posted |
| 2 | Check WIP | Dr WIP BDT 10,000 |
| 3 | Check inventory | Cr Raw Material Inventory BDT 10,000 |
| 4 | Production continues | WIP accumulates |
| 5 | Finished goods | Dr FG, Cr WIP |

**Test Data:**
```
Consumption: BDT 10,000
Entry: Dr WIP 10,000, Cr Raw Material 10,000
Next: Dr FG, Cr WIP
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-015: Finished Goods Receipt Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-015 |
| **Description** | Verify finished goods production receipt |
| **Modules Involved** | Inventory, Manufacturing, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Production completed
- Cost: BDT 15,000 for 100 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Complete production | Production validated |
| 2 | Receive finished goods | 100 units @ BDT 150 |
| 3 | Check FG inventory | Dr FG Inventory BDT 15,000 |
| 4 | Check WIP reduction | Cr WIP BDT 15,000 |
| 5 | Verify unit cost | BDT 150 per unit |

**Test Data:**
```
Production Cost: BDT 15,000
Units: 100
Unit Cost: BDT 150
Entry: Dr FG 15,000, Cr WIP 15,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-016: Cycle Count Adjustment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-016 |
| **Description** | Verify cycle count adjustment accounting |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Cycle count shows -3 units variance
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Post cycle count | Variance recorded |
| 2 | Approve adjustment | Adjustment validated |
| 3 | Check entry | Dr Inventory Loss BDT 1,500 |
| 4 | Check offset | Cr Inventory BDT 1,500 |
| 5 | Inventory updated | Quantity and value adjusted |

**Test Data:**
```
Variance: -3 units
Cost: BDT 500
Entry: Dr Inventory Loss 1,500, Cr Inventory 1,500
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-017: Expired Stock Write-Off

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-017 |
| **Description** | Verify expired inventory write-off |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Expired stock identified: 50 units
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify expired lots | Expiry report generated |
| 2 | Create write-off | Move to scrap/write-off |
| 3 | Validate write-off | Journal posted |
| 4 | Check entry | Dr Expired Stock Loss BDT 25,000 |
| 5 | Check offset | Cr Inventory BDT 25,000 |

**Test Data:**
```
Expired: 50 units @ BDT 500
Loss: BDT 25,000
Entry: Dr Expired Stock Loss, Cr Inventory
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-018: Stock on Consignment Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-018 |
| **Description** | Verify consignment stock accounting treatment |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- 100 units sent to customer on consignment
- Cost: BDT 500/unit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Send to consignment | Transfer to consignment location |
| 2 | Check accounting | No entry (still owned) |
| 3 | Track consignment stock | Separate location tracking |
| 4 | When sold by customer | COGS recognized |
| 5 | Then invoice customer | Revenue recognized |

**Test Data:**
```
Consignment: 100 units @ BDT 500
Movement: To consignment location
Ownership: Still Smart Distribution
Sale trigger: Customer sale report
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-019: Inventory Revaluation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-019 |
| **Description** | Verify inventory revaluation journal entry |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- 100 units @ BDT 500 = BDT 50,000
- Market value declined to BDT 400
- Revaluation required

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate revaluation | BDT 100/unit decline |
| 2 | Create revaluation entry | Dr Revaluation Loss BDT 10,000 |
| 3 | Check offset | Cr Inventory BDT 10,000 |
| 4 | New inventory value | BDT 40,000 (100×400) |
| 5 | Disclosure | NRV adjustment noted |

**Test Data:**
```
Original: 100 @ BDT 500 = BDT 50,000
Revalued: 100 @ BDT 400 = BDT 40,000
Loss: BDT 10,000
Entry: Dr Revaluation Loss, Cr Inventory
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-020: Inter-Company Stock Transfer

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-020 |
| **Description** | Verify inter-company transfer accounting |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Transfer between related companies
- Transfer price: BDT 550 (cost BDT 500)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create inter-company sale | Invoice at BDT 550 |
| 2 | Selling company entry | Dr AR BDT 550, Cr Revenue BDT 550 |
| 3 | COGS entry | Dr COGS BDT 500, Cr Inventory BDT 500 |
| 4 | Buying company entry | Dr Inventory BDT 550, Cr AP BDT 550 |
| 5 | Elimination entry | For consolidation |

**Test Data:**
```
Cost: BDT 500
Transfer Price: BDT 550
Profit: BDT 50
Entries: Both companies
Elimination: At consolidation
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-021: Inventory Count Suspense Account

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-021 |
| **Description** | Verify suspense account usage during stock take |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Physical count in progress
- Inventory movements frozen

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Freeze inventory | Movements stopped |
| 2 | Count variance found | Discrepancy identified |
| 3 | Post to suspense | Temporary entry |
| 4 | Investigation | Reason for variance found |
| 5 | Clear suspense | Correct to final accounts |

**Test Data:**
```
Count Variance: BDT 10,000
Suspense: Temporary posting
Investigation: Finding reason
Clearing: To correct accounts
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-022: Goods in Transit Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-022 |
| **Description** | Verify goods in transit recognition |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Goods shipped by supplier
- Not yet received
- Year-end cutoff

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify goods in transit | Shipped not received |
| 2 | Record accrual | Dr Goods in Transit |
| 3 | Check offset | Cr AP or Stock Input |
| 4 | Year-end reporting | Included in inventory |
| 5 | Next year receipt | Clear goods in transit |

**Test Data:**
```
Goods in Transit: BDT 100,000
Entry: Dr Goods in Transit, Cr AP
Cutoff: Year-end
Receipt: Next period
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-023: Inventory Damaged Write-Down

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-023 |
| **Description** | Verify damaged inventory write-down |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | High |

**Pre-conditions:**
- 20 units damaged in warehouse
- Cost: BDT 500, NRV: BDT 200

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Assess damage | 20 units affected |
| 2 | Determine NRV | BDT 200 per unit |
| 3 | Calculate write-down | BDT 300 × 20 = BDT 6,000 |
| 4 | Post write-down | Dr Inventory Write-Down Loss |
| 5 | Check offset | Cr Inventory BDT 6,000 |

**Test Data:**
```
Damaged: 20 units
Cost: BDT 500
NRV: BDT 200
Write-down: BDT 300 per unit
Total: BDT 6,000
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-024: Bonded Warehouse Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-024 |
| **Description** | Verify bonded warehouse inventory tracking |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Goods in bonded warehouse
- Duty not yet paid

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive to bonded | Bonded location |
| 2 | Record inventory | At CIF value |
| 3 | Duty liability | Not yet recognized |
| 4 | Clear from bond | Duty paid on clearance |
| 5 | Update to landed cost | Full cost recognized |

**Test Data:**
```
Bonded Value: CIF only
Duty: Deferred
Clearance: Duty paid
Final: Full landed cost
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-025: Drop Ship Inventory Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-025 |
| **Description** | Verify drop shipment never hits inventory |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Drop ship order created
- Goods shipped directly to customer

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create drop ship order | Order confirmed |
| 2 | Vendor ships to customer | Direct delivery |
| 3 | Check inventory | No entry (never received) |
| 4 | Check accounting | Dr COGS, Cr AP (direct) |
| 5 | Verify no inventory impact | Zero inventory effect |

**Test Data:**
```
Route: Drop Ship
Inventory: No impact
Entry: Direct COGS to AP
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-026: Inventory Held on Behalf of Customer

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-026 |
| **Description** | verify customer-owned inventory tracking |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Goods owned by customer
- Stored at Smart Distribution warehouse

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive customer stock | To separate location |
| 2 | No accounting entry | Not company inventory |
| 3 | Memorandum tracking | Quantity tracked only |
| 4 | Deliver to customer | Out from memo location |
| 5 | No accounting impact | Throughout process |

**Test Data:**
```
Ownership: Customer
Storage: Smart Distribution
Tracking: Memorandum only
Accounting: No entry
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-027: Inventory Line Item Reporting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-027 |
| **Description** | Verify inventory detail ties to GL summary |
| **Modules Involved** | Inventory, Accounting, Reporting |
| **Priority** | High |

**Pre-conditions:**
- Month-end reporting
- Multiple products

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate inventory detail | By product |
| 2 | Sum all products | Total calculated |
| 3 | Compare to GL balance | Should match |
| 4 | Investigate variances | If any found |
| 5 | Certify reconciliation | Signed off |

**Test Data:**
```
Detail Total: BDT 5,000,000
GL Balance: BDT 5,000,000
Variance: Zero
Status: Reconciled
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-028: Inventory Cutoff Testing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-028 |
| **Description** | Verify proper cutoff for period-end inventory |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Year-end: December 31
- Receipts in transit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify pre-cutoff receipts | Goods received before 31st |
| 2 | Ensure AP recorded | Liabilities recognized |
| 3 | Identify post-cutoff receipts | Goods received after 31st |
| 4 | Exclude from inventory | Not in year-end count |
| 5 | Verify cutoff accuracy | No cutoff errors |

**Test Data:**
```
Cutoff Date: December 31
Pre-cutoff: Included
Post-cutoff: Excluded
Testing: Document-based
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-029: Inventory Dashboard Reconciliation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-029 |
| **Description** | Verify dashboard figures match accounting records |
| **Modules Involved** | Inventory, Accounting, Dashboard |
| **Priority** | Medium |

**Pre-conditions:**
- Dashboard shows inventory metrics
- Accounting records updated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check dashboard inventory value | Displayed |
| 2 | Check GL balance | Inventory account |
| 3 | Compare figures | Should match |
| 4 | Check other metrics | COGS, turns, etc. |
| 5 | Verify data refresh | Real-time or scheduled |

**Test Data:**
```
Dashboard Value: BDT 5,000,000
GL Balance: BDT 5,000,000
Match: Yes
Refresh: Real-time
```

**Status:** Not Executed

---

### Scenario INT-INV-ACCT-030: Inventory Audit Confirmation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-INV-ACCT-030 |
| **Description** | Verify inventory records support external audit |
| **Modules Involved** | Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- External audit in progress
- Inventory material balance

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Provide inventory listing | Complete detail |
| 2 | Provide valuation method | FIFO/Average/Standard |
| 3 | Provide movement report | Receipts and issues |
| 4 | Provide COGS detail | Supporting P&L |
| 5 | Support physical count | Count sheets, variances |

**Test Data:**
```
Audit Request: Inventory files
Provided: Listing, movements, COGS
Physical: Count documentation
Result: Clean audit
```

**Status:** Not Executed

---

## 8. MANUFACTURING TO PURCHASE TO INVENTORY INTEGRATION (40 SCENARIOS)

### Module Interactions

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│   MRP    │────►│ Purchase │────►│   MO     │────►│  Receipt │
│  Plan    │     │   Order  │     │  Issue   │     │    FG    │
└──────────┘     └──────────┘     └────┬─────┘     └──────────┘
                                       │
                    ┌──────────────────┼──────────────────┐
                    ▼                  ▼                  ▼
               ┌─────────┐       ┌─────────┐       ┌─────────┐
               │Raw Mat  │       │  Labor  │       │Overhead │
               │Consume  │       │  Cost   │       │  Apply  │
               └─────────┘       └─────────┘       └─────────┘
```

---

### Scenario INT-MFG-PUR-INV-001: MRP Generates Purchase Requisition

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-001 |
| **Description** | Verify MRP run generates purchase requisitions for raw materials |
| **Modules Involved** | Manufacturing, Purchase, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Production plan: 1000 units of FG
- BOM defined with raw materials
- Raw materials below reorder point

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Run MRP | MRP calculation executed |
| 2 | Check planned orders | Production orders suggested |
| 3 | Check purchase requisitions | PRs for raw materials |
| 4 | Review quantities | Based on BOM × FG quantity |
| 5 | Convert PR to RFQ/PO | Procurement initiated |

**Test Data:**
```
FG Required: 1000 units
BOM: Raw Mat A (2 units), Raw Mat B (1 unit)
PR Generated: A = 2000 units, B = 1000 units
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-002: BOM Explosion for Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-002 |
| **Description** | Verify BOM components are correctly exploded for manufacturing order |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- MO created for 500 units
- BOM has 3 levels

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create MO for 500 units | MO created |
| 2 | Check BOM explosion | All components listed |
| 3 | Level 1: Sub-assemblies | Quantities calculated |
| 4 | Level 2: Raw materials | Quantities calculated |
| 5 | Total requirements | Aggregated |

**Test Data:**
```
MO: 500 units FG
Level 1: Sub-assembly A (500×1), Sub-assembly B (500×2)
Level 2: Raw materials for sub-assemblies
Explosion: Complete
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-003: Material Reservation for Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-003 |
| **Description** | Verify raw materials reserved when MO is confirmed |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- MO confirmed for 100 units
- Raw materials available in stock

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Confirm MO | MO status: Confirmed |
| 2 | Check material reservation | Raw materials reserved |
| 3 | Check available stock | Reduced by reserved qty |
| 4 | Check reserved quantity | Matches BOM requirement |
| 5 | Other orders affected | Cannot use reserved stock |

**Test Data:**
```
MO: 100 units FG
Raw Mat A Required: 200 units
Reservation: 200 units created
Available: Reduced by 200
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-004: Material Consumption Posting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-004 |
| **Description** | Verify raw material consumption updates inventory and WIP |
| **Modules Involved** | Manufacturing, Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- MO in progress
- 100 units of raw material consumed
- Cost: BDT 10,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Post consumption | 100 units consumed |
| 2 | Check raw inventory | Reduced by 100 units |
| 3 | Check WIP | Increased by BDT 10,000 |
| 4 | Check accounting | Dr WIP, Cr Raw Inventory |
| 5 | MO cost updated | Material cost added |

**Test Data:**
```
Consumption: 100 units
Cost: BDT 10,000
Entry: Dr WIP 10,000, Cr Raw Inventory 10,000
MO Status: In Progress
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-005: Finished Goods Receipt from Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-005 |
| **Description** | Verify FG receipt updates inventory and closes MO |
| **Modules Involved** | Manufacturing, Inventory, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- MO completed
- 100 FG units produced
- Total cost: BDT 15,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Produce FG | 100 units completed |
| 2 | Check FG inventory | Increased by 100 units |
| 3 | Check WIP | Reduced by BDT 15,000 |
| 4 | Check accounting | Dr FG Inventory, Cr WIP |
| 5 | MO status | Done |

**Test Data:**
```
FG Produced: 100 units
Total Cost: BDT 15,000
Unit Cost: BDT 150
Entry: Dr FG 15,000, Cr WIP 15,000
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-006: By-Product Receipt

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-006 |
| **Description** | Verify by-product receipt and valuation |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Production creates main product + by-product
- By-product: Scrap material

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Complete production | Main product: 100 units |
| 2 | Record by-product | 10 kg scrap produced |
| 3 | Check by-product inventory | Scrap location increased |
| 4 | Cost allocation | By-product reduces main product cost |
| 5 | By-product value | At net realizable value |

**Test Data:**
```
Main Product: 100 units
By-Product: 10 kg scrap
Scrap Value: BDT 500
Net MO Cost: BDT 14,500 (reduced by scrap value)
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-007: Scrap in Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-007 |
| **Description** | Verify production scrap handling |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Production planned: 100 units
- Actual yield: 95 units (5 scrapped)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record actual production | 95 units good |
| 2 | Record scrap | 5 units scrapped |
| 3 | Check scrap to scrap location | Moved to scrap |
| 4 | Cost allocation | Scrap cost absorbed by good units |
| 5 | Unit cost | Higher due to scrap |

**Test Data:**
```
Input Cost: BDT 15,000
Good Units: 95
Scrap: 5 units
Unit Cost: BDT 157.89 (15,000/95)
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-008: Work Center Cost Allocation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-008 |
| **Description** | Verify work center costs allocated to production |
| **Modules Involved** | Manufacturing, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Work center costs: Labor BDT 3,000, Overhead BDT 2,000
- MO uses work center

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Run production | MO uses work center |
| 2 | Capture time | 10 hours recorded |
| 3 | Calculate costs | Based on work center rates |
| 4 | Post to MO | Labor BDT 3,000, Overhead BDT 2,000 |
| 5 | Total MO cost | Materials + Labor + Overhead |

**Test Data:**
```
Work Center Rate: BDT 500/hour
Time: 10 hours
Labor: BDT 3,000
Overhead: BDT 2,000
Total WC Cost: BDT 5,000
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-009: Subcontracting Manufacturing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-009 |
| **Description** | Verify subcontracting flow with raw material send and FG receipt |
| **Modules Involved** | Manufacturing, Purchase, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Subcontractor configured
- Raw materials to send: BDT 8,000
- Subcontracting charge: BDT 2,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create subcontracting MO | MO created |
| 2 | Send raw materials | Transfer to subcontractor location |
| 3 | Raw inventory reduced | By BDT 8,000 |
| 4 | Receive finished goods | 100 units @ BDT 100 |
| 5 | Cost: Materials + Service | BDT 8,000 + BDT 2,000 |

**Test Data:**
```
Raw Materials: BDT 8,000
Subcontract Charge: BDT 2,000
FG Received: 100 units
Unit Cost: BDT 100
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-010: Multi-Level BOM Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-010 |
| **Description** | Verify production with multi-level BOM |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | High |

**Pre-conditions:**
- 3-level BOM structure
- MO for final product

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create MO for FG | MO created |
| 2 | System creates sub-assembly MOs | Automatic |
| 3 | Sub-assembly production | Completed first |
| 4 | FG production uses sub-assemblies | Components available |
| 5 | All MOs complete | FG produced |

**Test Data:**
```
Level 0: FG (1 unit)
Level 1: Sub-assembly A (2 units), Sub-assembly B (1 unit)
Level 2: Raw materials for A and B
Auto-MOs: Created for sub-assemblies
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-011: Phantom BOM Explosion

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-011 |
| **Description** | Verify phantom BOM components are exploded, not stocked |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Phantom BOM defined
- MO created with phantom

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create MO with phantom | MO created |
| 2 | Phantom exploded | Components shown directly |
| 3 | No phantom inventory | Phantom not tracked |
| 4 | Components consumed | Raw materials used |
| 5 | MO cost correct | Components cost only |

**Test Data:**
```
Phantom: Sub-assembly (not stocked)
Components: A + B + C
MO Shows: A, B, C directly
Phantom Cost: Rolled into components
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-012: Production with Alternative Components

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-012 |
| **Description** | Verify alternative component substitution in production |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Component A out of stock
- Component B is approved alternative

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check component A availability | Out of stock |
| 2 | System suggests alternative B | Available |
| 3 | Substitute B for A | Substitution approved |
| 4 | Consume component B | Production proceeds |
| 5 | Cost adjusted | Based on B's cost |

**Test Data:**
```
Original: Component A (not available)
Alternative: Component B (available)
Substitution: Approved
Production: Continues with B
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-013: Rework Order Creation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-013 |
| **Description** | Verify rework order for defective production |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- 20 units produced with defect
- Need rework

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify defect | Quality check failed |
| 2 | Create rework order | Rework MO created |
| 3 | Move to rework location | Goods transferred |
| 4 | Perform rework | Additional operations |
| 5 | Receive reworked goods | Back to FG |

**Test Data:**
```
Defective: 20 units
Rework MO: Created
Additional Cost: BDT 1,000
Final Cost: Original + Rework
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-014: Unbuild/Disassembly Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-014 |
| **Description** | Verify unbuild order breaks FG into components |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- 10 FG units to disassemble
- Return to raw materials

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create unbuild order | Unbuild MO created |
| 2 | Consume FG | FG inventory reduced |
| 3 | Produce components | Raw materials received |
| 4 | Check component inventory | Increased |
| 5 | Cost allocation | FG cost to components |

**Test Data:**
```
Unbuild: 10 FG units
FG Cost: BDT 1,500
Components Received: As per BOM
Component Value: Pro-rated from FG
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-015: Kit/Assembly Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-015 |
| **Description** | Verify kit assembly production |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Kit product defined
- Components in stock

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create kit assembly MO | MO created |
| 2 | Consume components | Component stock reduced |
| 3 | Produce kit | Kit stock increased |
| 4 | Kit cost | Sum of components |
| 5 | Kit exploded on sale | Components delivered |

**Test Data:**
```
Kit: Gift Pack
Components: A + B + C
Assembly: Consumes components
Kit Value: Sum of components
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-016: Production with Lot/Serial Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-016 |
| **Description** | Verify lot/serial assignment in production |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | High |

**Pre-conditions:**
- FG tracked by lot
- Components tracked by lot

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create MO | MO created |
| 2 | Select component lots | Specific lots consumed |
| 3 | Complete production | FG lot created |
| 4 | Traceability | Component lots linked to FG lot |
| 5 | Report | Lot traceability report |

**Test Data:**
```
FG Lot: FG-2026-001
Components: Lot A-001, Lot B-002
Traceability: Full backward trace
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-017: Capacity Planning Integration

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-017 |
| **Description** | Verify capacity planning for production scheduling |
| **Modules Involved** | Manufacturing |
| **Priority** | Medium |

**Pre-conditions:**
- Work center capacity defined
- Multiple MOs pending

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Run capacity planning | Load calculated |
| 2 | Check work center load | Hours allocated |
| 3 | Identify bottlenecks | Over-capacity flagged |
| 4 | Schedule MOs | Based on capacity |
| 5 | Adjust if needed | Overtime or outsourcing |

**Test Data:**
```
Work Center Capacity: 160 hours/month
Planned Load: 180 hours
Bottleneck: Yes
Action: Schedule overtime
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-018: Production Backflushing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-018 |
| **Description** | Verify automatic material consumption on FG receipt |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Backflushing enabled
- MO completed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Complete production | FG produced |
| 2 | System backflushes | Auto-consumption posted |
| 3 | Check consumption | BOM quantity consumed |
| 4 | No manual posting needed | Automated |
| 5 | Variance if any | Adjusted separately |

**Test Data:**
```
Backflushing: Enabled
FG Produced: 100 units
Auto-Consumption: Per BOM × 100
Manual: Not required
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-019: Production Variance Analysis

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-019 |
| **Description** | Verify production variance reporting |
| **Modules Involved** | Manufacturing, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Standard costs defined
- Actual production completed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Compare actual vs standard | Variances calculated |
| 2 | Material variance | Price and usage |
| 3 | Labor variance | Rate and efficiency |
| 4 | Overhead variance | Spending and volume |
| 5 | Report variances | Variance report generated |

**Test Data:**
```
Standard Cost: BDT 100/unit
Actual Cost: BDT 105/unit
Variance: BDT 5/unit unfavorable
Analysis: Price + Usage breakdown
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-020: Production Order Cancellation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-020 |
| **Description** | Verify MO cancellation releases reservations |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- MO confirmed with reservations
- Need to cancel

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Cancel MO | Cancellation requested |
| 2 | Check reservations | Released |
| 3 | Check stock availability | Returned to available |
| 4 | Check linked POs | Can be cancelled |
| 5 | MO status | Cancelled |

**Test Data:**
```
MO Status: Confirmed → Cancelled
Reservations: Released
Stock: Available again
Linked POs: Optional cancellation
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-021: Material Request from Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-021 |
| **Description** | Verify material request triggers procurement |
| **Modules Involved** | Manufacturing, Purchase |
| **Priority** | High |

**Pre-conditions:**
- MO created
- Components short

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check component availability | Shortage identified |
| 2 | Generate material request | Request created |
| 3 | Convert to RFQ | Procurement initiated |
| 4 | Expedite if needed | Priority flagged |
| 5 | Track delivery | For production schedule |

**Test Data:**
```
Component A Required: 500
Available: 200
Shortage: 300
Action: Material request → RFQ
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-022: Production with Tooling/Equipment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-022 |
| **Description** | Verify tooling cost allocation to production |
| **Modules Involved** | Manufacturing, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Special tooling required
- Tooling cost: BDT 5,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Setup tooling | Tooling prepared |
| 2 | Allocate tooling cost | To production run |
| 3 | Amortize if applicable | Over production volume |
| 4 | Include in MO cost | Tooling cost added |
| 5 | Track tooling life | Maintenance scheduled |

**Test Data:**
```
Tooling Cost: BDT 5,000
Production Run: 1000 units
Per Unit: BDT 5
Amortization: Per production
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-023: Quality Check in Production

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-023 |
| **Description** | Verify quality checkpoints during production |
| **Modules Involved** | Manufacturing, Quality |
| **Priority** | High |

**Pre-conditions:**
- Quality points defined in routing
- Production in progress

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Start production | Operation 1 |
| 2 | Quality checkpoint 1 | Inspection required |
| 3 | Pass inspection | Continue to next operation |
| 4 | Quality checkpoint 2 | Final inspection |
| 5 | Complete production | Only if QC passed |

**Test Data:**
```
Routing: Op 1 → QC1 → Op 2 → QC2 → FG
QC1: In-process check
QC2: Final inspection
Pass: Production continues
Fail: Rework or scrap
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-024: Production with Operations/Time Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-024 |
| **Description** | Verify time tracking per operation |
| **Modules Involved** | Manufacturing |
| **Priority** | Medium |

**Pre-conditions:**
- Routing with multiple operations
- Workers assigned

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Start operation 1 | Time logged |
| 2 | Complete operation 1 | Time captured |
| 3 | Start operation 2 | Time logged |
| 4 | Complete operation 2 | Time captured |
| 5 | Total time | Sum of all operations |

**Test Data:**
```
Op 1: 2 hours
Op 2: 1.5 hours
Op 3: 1 hour
Total: 4.5 hours
Labor Cost: 4.5 × Rate
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-025: Production Yield Analysis

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-025 |
| **Description** | Verify production yield reporting |
| **Modules Involved** | Manufacturing, Reporting |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple production runs
- Yield data available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate planned yield | 95% expected |
| 2 | Calculate actual yield | From production data |
| 3 | Compare | Variance identified |
| 4 | Analyze reasons | Scrap, rework analysis |
| 5 | Generate yield report | By product, by period |

**Test Data:**
```
Planned Yield: 95%
Actual Yield: 93%
Variance: 2% unfavorable
Scrap: 5%, Rework: 2%
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-026: Production Cost Rollup

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-026 |
| **Description** | Verify cost rollup for multi-level BOM |
| **Modules Involved** | Manufacturing, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Multi-level BOM
- Component costs available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Roll up level 2 costs | Raw materials |
| 2 | Add labor/overhead | At level 2 |
| 3 | Roll up to level 1 | Sub-assembly cost |
| 4 | Add labor/overhead | At level 1 |
| 5 | Roll up to level 0 | Final product cost |

**Test Data:**
```
Level 2: Raw = BDT 30, Labor = BDT 10, OH = BDT 5
Level 1: Sub-asm = BDT 45, Labor = BDT 15, OH = BDT 10
Level 0: FG = BDT 70, Labor = BDT 20, OH = BDT 15
Total: BDT 105
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-027: Production Planning Integration with Sales

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-027 |
| **Description** | Verify production plan based on sales demand |
| **Modules Involved** | Manufacturing, Sales |
| **Priority** | High |

**Pre-conditions:**
- Sales forecast available
- Production plan needed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Import sales forecast | 1000 units demand |
| 2 | Check FG inventory | 200 units available |
| 3 | Calculate net requirement | 800 units to produce |
| 4 | Create production plan | 800 units scheduled |
| 5 | Trigger MRP | Raw materials planned |

**Test Data:**
```
Sales Forecast: 1000 units
FG Stock: 200 units
Net Requirement: 800 units
Production Plan: 800 units
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-028: Production with Make-to-Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-028 |
| **Description** | Verify make-to-order production flow |
| **Modules Involved** | Manufacturing, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Customer order received
- Make-to-order route configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Confirm sales order | MTO product |
| 2 | Auto-create production order | MO linked to SO |
| 3 | Produce specifically for order | Custom requirements |
| 4 | Deliver to customer | Against SO |
| 5 | No inventory buildup | Produced only for order |

**Test Data:**
```
SO: Custom order
Route: Make-to-Order
MO: Auto-created
Delivery: Direct to customer
Inventory: No residual
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-029: Production with Make-to-Stock

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-029 |
| **Description** | Verify make-to-stock production for inventory |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Stock below reorder point
- MTS route configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Reorder point triggered | Production suggested |
| 2 | Create production order | For inventory replenishment |
| 3 | Produce to stock | Batch production |
| 4 | Receive to inventory | FG available for sales |
| 5 | Available for any customer | General stock |

**Test Data:**
```
Reorder Point: 500 units
Current Stock: 300 units
Production: 500 units
To Stock: General inventory
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-030: Production Order Split

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-030 |
| **Description** | Verify splitting production order into multiple batches |
| **Modules Involved** | Manufacturing |
| **Priority** | Low |

**Pre-conditions:**
- Large MO: 1000 units
- Need to split for capacity

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Original MO | 1000 units |
| 2 | Split MO | Into 4 × 250 units |
| 3 | Each MO independent | Separate scheduling |
| 4 | Track completion | Per split MO |
| 5 | Consolidate receipts | Total 1000 units |

**Test Data:**
```
Original: 1000 units
Split: MO-1 (250), MO-2 (250), MO-3 (250), MO-4 (250)
Schedule: Parallel or sequential
Total: 1000 units
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-031: Production Order Merge

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-031 |
| **Description** | Verify merging multiple small MOs into one |
| **Modules Involved** | Manufacturing |
| **Priority** | Low |

**Pre-conditions:**
- Multiple small MOs for same product
- Same planned date

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify MOs to merge | 3 MOs: 100, 150, 200 |
| 2 | Merge MOs | One MO: 450 units |
| 3 | Cancel original MOs | Status: Merged |
| 4 | Reservations consolidated | Combined |
| 5 | Produce as one batch | Efficiency gain |

**Test Data:**
```
MO-1: 100 units
MO-2: 150 units
MO-3: 200 units
Merged: 450 units
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-032: Production with Expiry Date Management

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-032 |
| **Description** | Verify FEFO consumption of raw materials with expiry |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Raw materials have expiry dates
- FEFO strategy enabled

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check raw material lots | Multiple lots with dates |
| 2 | MO consumption | Suggests earliest expiry first |
| 3 | Consume FEFO | Expiring soon consumed |
| 4 | Track lot usage | In production |
| 5 | FG lot tracks raw lots | Full traceability |

**Test Data:**
```
Raw Lot 1: Expiry 2026-04-01
Raw Lot 2: Expiry 2026-06-01
Consumption: Lot 1 first (FEFO)
FG Trace: Links to Lot 1
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-033: Production Work Order Scheduling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-033 |
| **Description** | Verify work order scheduling on work centers |
| **Modules Involved** | Manufacturing |
| **Priority** | Medium |

**Pre-conditions:**
- MO confirmed
- Work centers available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Schedule work orders | Based on routing |
| 2 | Assign work centers | Available capacity |
| 3 | Assign workers | If required |
| 4 | Set start/end times | Scheduled |
| 5 | Calendar view | Gantt chart displayed |

**Test Data:**
```
WO-1: Work Center A, Day 1
WO-2: Work Center B, Day 2
WO-3: Work Center C, Day 3
Schedule: Sequential
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-034: Production with Component Availability Check

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-034 |
| **Description** | Verify component availability before starting production |
| **Modules Involved** | Manufacturing, Inventory |
| **Priority** | High |

**Pre-conditions:**
- MO ready to start
- Components to check

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check component availability | System check |
| 2 | If all available | Start production allowed |
| 3 | If short | Warning displayed |
| 4 | Shortage list | Generated |
| 5 | Action | Procure or wait |

**Test Data:**
```
Component A: Available
Component B: Short by 50
Status: Cannot start
Action: Procurement
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-035: Production Cost Center Reporting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-035 |
| **Description** | Verify production costs by cost center |
| **Modules Involved** | Manufacturing, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Production completed
- Costs allocated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate cost report | By cost center |
| 2 | Materials | Cost per center |
| 3 | Labor | Cost per center |
| 4 | Overhead | Cost per center |
| 5 | Total cost | Aggregated |

**Test Data:**
```
Cost Center A: BDT 50,000
Cost Center B: BDT 30,000
Cost Center C: BDT 20,000
Total: BDT 100,000
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-036: Production with Outsourced Operation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-036 |
| **Description** | Verify outsourced operation in production routing |
| **Modules Involved** | Manufacturing, Purchase |
| **Priority** | Medium |

**Pre-conditions:**
- Routing has outsourced operation
- Supplier configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Send WIP to subcontractor | Transfer |
| 2 | Subcontractor performs operation | External processing |
| 3 | Receive back | Operation complete |
| 4 | Subcontracting charge | Added to MO cost |
| 5 | Continue production | Next internal operation |

**Test Data:**
```
Op 1: Internal
Op 2: Outsourced (Plating)
Op 3: Internal
Subcontract Cost: BDT 5,000
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-037: Production with Batch Size Optimization

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-037 |
| **Description** | Verify production batch size based on EOQ |
| **Modules Involved** | Manufacturing |
| **Priority** | Low |

**Pre-conditions:**
- EOQ calculated
- Setup costs known

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate EOQ | Economic order quantity |
| 2 | Consider setup cost | Per batch |
| 3 | Consider holding cost | Per unit per period |
| 4 | Optimize batch size | Minimize total cost |
| 5 | Schedule production | Per optimal batch |

**Test Data:**
```
Setup Cost: BDT 10,000
Holding Cost: BDT 5/unit/year
Demand: 10,000 units
EOQ: 632 units
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-038: Production with Changeover Time

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-038 |
| **Description** | Verify changeover time between different products |
| **Modules Involved** | Manufacturing |
| **Priority** | Low |

**Pre-conditions:**
- Schedule has multiple products
- Changeover time defined

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Schedule product A | Production |
| 2 | Changeover | Clean/setup time |
| 3 | Schedule product B | Production |
| 4 | Track changeover time | Recorded |
| 5 | Optimize sequence | Minimize changeovers |

**Test Data:**
```
Changeover A→B: 2 hours
Changeover B→C: 1 hour
Changeover C→A: 3 hours
Optimal: Sequence to minimize
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-039: Production with Labor Efficiency Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-039 |
| **Description** | Verify labor efficiency vs standard time |
| **Modules Involved** | Manufacturing |
| **Priority** | Medium |

**Pre-conditions:**
- Standard time defined
- Actual time tracked

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Set standard time | 2 hours per 100 units |
| 2 | Record actual time | 2.5 hours per 100 units |
| 3 | Calculate efficiency | 80% (below standard) |
| 4 | Variance analysis | 0.5 hours excess |
| 5 | Report | Efficiency report |

**Test Data:**
```
Standard: 2 hours/100 units
Actual: 2.5 hours/100 units
Efficiency: 80%
Variance: 0.5 hours unfavorable
```

**Status:** Not Executed

---

### Scenario INT-MFG-PUR-INV-040: Production Dashboard Metrics

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MFG-PUR-INV-040 |
| **Description** | Verify production KPIs on dashboard |
| **Modules Involved** | Manufacturing, Reporting |
| **Priority** | Medium |

**Pre-conditions:**
- Production data available
- Dashboard configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | View production dashboard | KPIs displayed |
| 2 | OEE (Overall Equipment Effectiveness) | Calculated |
| 3 | On-time completion rate | Percentage |
| 4 | Yield rate | Good units / total |
| 5 | Cost per unit | Trend analysis |

**Test Data:**
```
OEE: 85%
On-time: 90%
Yield: 95%
Cost Trend: Decreasing
```

**Status:** Not Executed

---

## 9. SALES TO ACCOUNTING INTEGRATION (30 SCENARIOS)

### Module Interactions

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│   Sales  │────►│ Invoice  │────►│ Payment  │────►│Accounting│
│   Order  │     │          │     │          │     │  Entries │
└──────────┘     └──────────┘     └──────────┘     └──────────┘
```

---

### Scenario INT-SAL-ACCT-001: Invoice Creation from Sales Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-001 |
| **Description** | Verify customer invoice creation from delivered SO |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- SO delivered: 100 units @ BDT 850
- Ready to invoice

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create invoice from SO | Invoice generated |
| 2 | Check invoice lines | 100 units @ BDT 850 = BDT 85,000 |
| 3 | Check tax | VAT 15% = BDT 12,750 |
| 4 | Check total | BDT 97,750 |
| 5 | Post invoice | Dr AR, Cr Revenue, Cr VAT |

**Test Data:**
```
Quantity: 100 units
Price: BDT 850
Subtotal: BDT 85,000
VAT 15%: BDT 12,750
Total: BDT 97,750
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-002: Revenue Recognition on Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-002 |
| **Description** | Verify revenue recognized when goods delivered |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Goods delivered
- Invoice posted

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Deliver goods | Delivery completed |
| 2 | Post invoice | Invoice confirmed |
| 3 | Check revenue entry | Dr AR BDT 85,000 |
| 4 | Check revenue credit | Cr Sales Revenue BDT 85,000 |
| 5 | Revenue recognized | In correct period |

**Test Data:**
```
Revenue: BDT 85,000
Entry: Dr AR, Cr Revenue
Period: Delivery date
Recognition: Point-in-time
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-003: Customer Payment Reconciliation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-003 |
| **Description** | Verify customer payment matches and reconciles invoice |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Invoice outstanding: BDT 97,750
- Customer payment received: BDT 97,750

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record bank receipt | BDT 97,750 received |
| 2 | Match to invoice | Auto-matched |
| 3 | Reconcile | Invoice marked paid |
| 4 | Check entry | Dr Bank, Cr AR |
| 5 | AR balance | Reduced by BDT 97,750 |

**Test Data:**
```
Invoice: BDT 97,750
Payment: BDT 97,750
Match: Full
Entry: Dr Bank 97,750, Cr AR 97,750
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-004: Partial Payment Reconciliation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-004 |
| **Description** | Verify partial payment handling |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Invoice: BDT 100,000
- Payment: BDT 60,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record partial payment | BDT 60,000 |
| 2 | Allocate to invoice | Partially paid |
| 3 | Check remaining | BDT 40,000 outstanding |
| 4 | Check aging | Shows BDT 40,000 due |
| 5 | Second payment | Remaining BDT 40,000 |

**Test Data:**
```
Invoice: BDT 100,000
Payment 1: BDT 60,000
Remaining: BDT 40,000
Payment 2: BDT 40,000
Status: Fully paid
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-005: Credit Note for Sales Return

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-005 |
| **Description** | Verify credit note creation for customer return |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Customer returned 20 units
- Original invoice: BDT 100,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create return | 20 units received |
| 2 | Create credit note | BDT 20,000 (revenue) |
| 3 | VAT adjustment | BDT 3,000 |
| 4 | Post credit note | Dr Revenue, Dr VAT, Cr AR |
| 5 | AR reduced | By BDT 23,000 |

**Test Data:**
```
Return Value: BDT 20,000
VAT: BDT 3,000
Total Credit: BDT 23,000
Entry: Dr Revenue 20,000, Dr VAT 3,000, Cr AR 23,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-006: Debit Note for Additional Charges

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-006 |
| **Description** | Verify debit note for undercharged amount |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Original invoice: BDT 100,000
- Additional charges discovered: BDT 5,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create debit note | BDT 5,000 |
| 2 | Post debit note | Dr AR, Cr Revenue |
| 3 | AR increased | By BDT 5,000 |
| 4 | Customer notified | Debit note sent |
| 5 | Payment received | BDT 5,000 |

**Test Data:**
```
Additional Charge: BDT 5,000
Debit Note: BDT 5,000
New AR Balance: +BDT 5,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-007: Customer Advance Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-007 |
| **Description** | Verify advance payment from customer handling |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Customer pays advance: BDT 50,000
- No invoice yet

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive advance | BDT 50,000 in bank |
| 2 | Record liability | Dr Bank, Cr Customer Advance |
| 3 | Create SO | Against advance |
| 4 | Deliver and invoice | BDT 50,000 |
| 5 | Adjust advance | Dr Customer Advance, Cr AR |

**Test Data:**
```
Advance: BDT 50,000
Liability: Customer Advance account
Invoice: BDT 50,000
Adjustment: Advance applied
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-008: Multi-Currency Sales Invoice

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-008 |
| **Description** | Verify foreign currency sales invoice |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Customer currency: USD
- Invoice: USD 1,000 @ rate 110

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create USD invoice | USD 1,000 |
| 2 | Convert to BDT | BDT 110,000 |
| 3 | Post invoice | Dr AR USD 1,000 (BDT 110,000) |
| 4 | Payment at different rate | USD 1,000 @ 112 |
| 5 | Exchange difference | BDT 2,000 gain |

**Test Data:**
```
Invoice: USD 1,000 @ 110 = BDT 110,000
Payment: USD 1,000 @ 112 = BDT 112,000
Gain: BDT 2,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-009: Sales Discount Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-009 |
| **Description** | Verify cash discount for early payment |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Invoice: BDT 100,000
- Terms: 2/10 Net 30
- Customer pays in 7 days

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create invoice with terms | 2/10 Net 30 |
| 2 | Customer pays in 7 days | BDT 98,000 |
| 3 | Discount taken | BDT 2,000 |
| 4 | Record payment | Dr Bank BDT 98,000 |
| 5 | Record discount | Dr Sales Discount BDT 2,000 |
| 6 | Clear AR | Cr AR BDT 100,000 |

**Test Data:**
```
Invoice: BDT 100,000
Discount: 2% = BDT 2,000
Payment: BDT 98,000
Discount Account: Sales Discount
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-010: Trade Discount on Invoice

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-010 |
| **Description** | Verify trade discount at invoice level |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Gross amount: BDT 100,000
- Trade discount: 10%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create invoice with discount | 10% trade discount |
| 2 | Net amount | BDT 90,000 |
| 3 | VAT on net | 15% of BDT 90,000 |
| 4 | Post invoice | Dr AR, Cr Revenue (net) |
| 5 | Revenue recognized | BDT 90,000 (net of discount) |

**Test Data:**
```
Gross: BDT 100,000
Discount: 10% = BDT 10,000
Net: BDT 90,000
VAT: 15% of 90,000 = BDT 13,500
Total: BDT 103,500
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-011: Bad Debt Provision

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-011 |
| **Description** | Verify bad debt provision for overdue receivables |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Customer overdue: BDT 100,000 (180 days)
- Provision policy: 50%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Review aging | 180 days overdue |
| 2 | Calculate provision | 50% of BDT 100,000 |
| 3 | Create provision entry | Dr Bad Debt Expense BDT 50,000 |
| 4 | Credit provision account | Cr Provision for Bad Debts |
| 5 | AR net value | BDT 100,000 gross, BDT 50,000 net |

**Test Data:**
```
Overdue AR: BDT 100,000
Provision %: 50%
Provision: BDT 50,000
Net AR: BDT 50,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-012: Bad Debt Write-Off

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-012 |
| **Description** | Verify bad debt write-off when uncollectible |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Customer bankrupt
- AR BDT 100,000 uncollectible

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Confirm uncollectible | Legal documentation |
| 2 | Write off AR | Dr Provision for Bad Debts |
| 3 | Credit AR | Cr AR BDT 100,000 |
| 4 | If no provision | Dr Bad Debt Expense |
| 5 | Remove from AR | No longer in aging |

**Test Data:**
```
Write-off: BDT 100,000
Provision Available: BDT 50,000
Additional Expense: BDT 50,000
AR Impact: Removed
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-013: Customer Statement Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-013 |
| **Description** | Verify customer statement with transactions |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple transactions with customer
- Month-end statement

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate statement | For customer |
| 2 | Opening balance | From previous period |
| 3 | List invoices | All invoices in period |
| 4 | List payments | All payments in period |
| 5 | Closing balance | Current outstanding |

**Test Data:**
```
Opening: BDT 200,000
Invoices: BDT 500,000
Payments: BDT 450,000
Closing: BDT 250,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-014: Accounts Receivable Aging Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-014 |
| **Description** | Verify AR aging report by customer and period |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Multiple customers with AR
- Various invoice dates

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate aging report | All customers |
| 2 | Current bucket | Not yet due |
| 3 | 1-30 days bucket | Slightly overdue |
| 4 | 31-60 days bucket | Moderately overdue |
| 5 | 60+ days bucket | Seriously overdue |

**Test Data:**
```
Customer A: Current BDT 50K, 30D BDT 30K, 60D+ BDT 20K
Customer B: Current BDT 100K, 30D BDT 0, 60D+ BDT 0
Total AR: BDT 200,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-015: Sales Commission Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-015 |
| **Description** | Verify sales commission on paid invoices |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Salesperson has commission rate: 2%
- Paid invoices: BDT 500,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate commission | 2% of BDT 500,000 |
| 2 | Commission amount | BDT 10,000 |
| 3 | Accrue commission | Dr Commission Expense |
| 4 | Credit payable | Cr Commission Payable |
| 5 | Pay commission | Dr Payable, Cr Bank |

**Test Data:**
```
Paid Invoices: BDT 500,000
Rate: 2%
Commission: BDT 10,000
Payment: Monthly
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-016: Revenue by Product Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-016 |
| **Description** | Verify revenue breakdown by product |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple products sold
- Period-end report

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate revenue report | By product |
| 2 | Product A revenue | BDT 300,000 |
| 3 | Product B revenue | BDT 200,000 |
| 4 | Product C revenue | BDT 100,000 |
| 5 | Total revenue | BDT 600,000 |

**Test Data:**
```
Product A: BDT 300,000
Product B: BDT 200,000
Product C: BDT 100,000
Total: BDT 600,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-017: Revenue by Customer Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-017 |
| **Description** | Verify revenue breakdown by customer |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple customers
- Period-end report

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate revenue report | By customer |
| 2 | Customer A revenue | BDT 400,000 |
| 3 | Customer B revenue | BDT 150,000 |
| 4 | Customer C revenue | BDT 50,000 |
| 5 | Total revenue | BDT 600,000 |

**Test Data:**
```
Customer A: BDT 400,000
Customer B: BDT 150,000
Customer C: BDT 50,000
Total: BDT 600,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-018: Revenue by Region Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-018 |
| **Description** | Verify revenue breakdown by sales region |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Sales regions defined
- Customer assigned to regions

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate report by region | Dhaka, Chittagong, Others |
| 2 | Dhaka region | BDT 400,000 |
| 3 | Chittagong region | BDT 150,000 |
| 4 | Other regions | BDT 50,000 |
| 5 | Total | BDT 600,000 |

**Test Data:**
```
Dhaka: BDT 400,000
Chittagong: BDT 150,000
Others: BDT 50,000
Total: BDT 600,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-019: Revenue by Salesperson Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-019 |
| **Description** | Verify revenue breakdown by salesperson |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Salesperson assigned to SOs
- Period-end report

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate report by salesperson | All sales team |
| 2 | Salesperson 1 | BDT 250,000 |
| 3 | Salesperson 2 | BDT 200,000 |
| 4 | Salesperson 3 | BDT 150,000 |
| 5 | Total | BDT 600,000 |

**Test Data:**
```
SP 1: BDT 250,000
SP 2: BDT 200,000
SP 3: BDT 150,000
Total: BDT 600,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-020: Gross Profit Analysis

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-020 |
| **Description** | Verify gross profit by product/customer |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Revenue and COGS data available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate revenue | By product |
| 2 | Calculate COGS | By product |
| 3 | Calculate gross profit | Revenue - COGS |
| 4 | Calculate gross margin % | GP / Revenue |
| 5 | Rank by profitability | Highest to lowest |

**Test Data:**
```
Product A: Revenue BDT 300K, COGS BDT 200K, GP BDT 100K (33%)
Product B: Revenue BDT 200K, COGS BDT 150K, GP BDT 50K (25%)
Product C: Revenue BDT 100K, COGS BDT 80K, GP BDT 20K (20%)
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-021: Sales Return Impact on Revenue

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-021 |
| **Description** | Verify sales return reduces recognized revenue |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Revenue recognized: BDT 500,000
- Returns: BDT 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Original revenue | BDT 500,000 |
| 2 | Process returns | BDT 50,000 |
| 3 | Revenue reversal | Dr Revenue BDT 50,000 |
| 4 | Net revenue | BDT 450,000 |
| 5 | Reporting | Net revenue shown |

**Test Data:**
```
Gross Revenue: BDT 500,000
Returns: BDT 50,000
Net Revenue: BDT 450,000
Entry: Dr Revenue (returns)
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-022: Sales with Deposit/Down Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-022 |
| **Description** | Verify deposit handling before delivery |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Customer pays deposit: BDT 30,000
- Order not yet delivered

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive deposit | Dr Bank BDT 30,000 |
| 2 | Record liability | Cr Customer Deposit BDT 30,000 |
| 3 | Deliver goods | Invoice BDT 100,000 |
| 4 | Apply deposit | Dr Customer Deposit BDT 30,000 |
| 5 | Remaining AR | BDT 70,000 |

**Test Data:**
```
Deposit: BDT 30,000
Invoice: BDT 100,000
Applied: BDT 30,000
Remaining AR: BDT 70,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-023: Consignment Sales Recognition

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-023 |
| **Description** | Verify revenue recognition only when consignment sold |
| **Modules Involved** | Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Goods sent on consignment
- Customer sells 50 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Send 100 units consignment | No revenue |
| 2 | Customer sells 50 units | Revenue trigger |
| 3 | Invoice for 50 units | Dr AR, Cr Revenue |
| 4 | Remaining 50 units | Still consignment |
| 5 | COGS for 50 units | Recognized |

**Test Data:**
```
Consignment Sent: 100 units
Sold by Customer: 50 units
Revenue: 50 units only
COGS: 50 units only
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-024: Sales with Warranty Provision

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-024 |
| **Description** | Verify warranty provision at point of sale |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Products sold with 1-year warranty
- Estimated warranty cost: 2% of sales

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record sale | BDT 100,000 |
| 2 | Calculate warranty provision | 2% = BDT 2,000 |
| 3 | Create provision entry | Dr Warranty Expense BDT 2,000 |
| 4 | Credit provision liability | Cr Warranty Provision |
| 5 | When claim occurs | Dr Provision, Cr Inventory/Cash |

**Test Data:**
```
Sales: BDT 100,000
Provision Rate: 2%
Provision: BDT 2,000
Matching: Revenue and warranty expense
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-025: Sales with Loyalty Points

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-025 |
| **Description** | Verify deferred revenue for loyalty points |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Customer earns points on purchase
- Points have monetary value

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Sale BDT 100,000 | Points awarded |
| 2 | Fair value of points | BDT 5,000 |
| 3 | Revenue allocation | Product BDT 95,000, Points BDT 5,000 |
| 4 | Defer points value | Cr Deferred Revenue BDT 5,000 |
| 5 | When points redeemed | Recognize deferred revenue |

**Test Data:**
```
Sale: BDT 100,000
Points Value: BDT 5,000
Immediate Revenue: BDT 95,000
Deferred: BDT 5,000
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-026: Sales with Gift Vouchers

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-026 |
| **Description** | Verify gift voucher sale and redemption |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Gift voucher sold: BDT 5,000
- Customer redeems voucher

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Sell voucher | Dr Cash BDT 5,000 |
| 2 | Record liability | Cr Gift Voucher Liability |
| 3 | Customer redeems | Purchase BDT 5,000 |
| 4 | Clear liability | Dr Gift Voucher Liability |
| 5 | Record revenue | Cr Revenue BDT 5,000 |

**Test Data:**
```
Voucher Sold: BDT 5,000
Liability: Created
Redeemed: Full amount
Revenue: Recognized on redemption
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-027: Customer Deposit Forfeiture

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-027 |
| **Description** | Verify deposit forfeiture when order cancelled |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Customer deposit: BDT 10,000
- Customer cancels order

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer cancels | Non-refundable per terms |
| 2 | Forfeit deposit | Dr Customer Deposit BDT 10,000 |
| 3 | Record income | Cr Deposit Forfeiture Income |
| 4 | Close SO | Cancelled |
| 5 | Release reservation | Inventory released |

**Test Data:**
```
Deposit: BDT 10,000
Cancellation: By customer
Forfeiture: Non-refundable
Income: Deposit Forfeiture
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-028: Sales with Third-Party Delivery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-028 |
| **Description** | Verify agent/principal accounting for third-party delivery |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Acting as agent
- Commission only recognized

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Sale to customer | BDT 100,000 |
| 2 | Third party delivers | Principal delivers |
| 3 | Commission earned | BDT 10,000 (10%) |
| 4 | Revenue | Only commission BDT 10,000 |
| 5 | Third party revenue | BDT 90,000 |

**Test Data:**
```
Total Sale: BDT 100,000
Role: Agent
Commission: BDT 10,000
Revenue Recognized: BDT 10,000 only
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-029: Sales with Extended Payment Terms

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-029 |
| **Description** | Verify financing component for extended payment terms |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Normal terms: 30 days
- Extended terms: 180 days
- Financing element exists

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate present value | Of extended payment |
| 2 | Discount to PV | Using market rate |
| 3 | Revenue at PV | Lower than nominal |
| 4 | Recognize interest over time | Unwinding discount |
| 5 | Full amount collected | After 180 days |

**Test Data:**
```
Nominal: BDT 100,000
Terms: 180 days
PV: BDT 95,000
Interest: BDT 5,000 over 180 days
```

**Status:** Not Executed

---

### Scenario INT-SAL-ACCT-030: Year-End Sales Cutoff

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-SAL-ACCT-030 |
| **Description** | Verify proper revenue cutoff at year-end |
| **Modules Involved** | Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Year-end: December 31
- Deliveries on Dec 31 and Jan 1

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Goods delivered Dec 31 | Revenue in current year |
| 2 | Goods delivered Jan 1 | Revenue in next year |
| 3 | Check shipping docs | B/L date verification |
| 4 | Check GRN | Receipt date |
| 5 | Revenue correctly periodized | No cutoff errors |

**Test Data:**
```
Delivery 1: Dec 31 → Current year revenue
Delivery 2: Jan 1 → Next year revenue
Cutoff: Based on delivery date
```

**Status:** Not Executed

---

## 10. PURCHASE TO ACCOUNTING INTEGRATION (30 SCENARIOS)

---

### Scenario INT-PUR-ACCT-001: Vendor Bill Creation from PO

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-001 |
| **Description** | Verify vendor bill auto-creation from PO/Receipt |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- PO received: 1000 units @ BDT 500
- Goods received and validated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Receive goods | Receipt validated |
| 2 | Create vendor bill | From PO/Receipt |
| 3 | Auto-populate quantities | 1000 units |
| 4 | Auto-populate price | BDT 500/unit |
| 5 | Post bill | Dr Inventory/Expense, Cr AP |

**Test Data:**
```
Received: 1000 units @ BDT 500
Bill Amount: BDT 500,000
Entry: Dr Inventory 500,000, Cr AP 500,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-002: Accounts Payable Aging Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-002 |
| **Description** | Verify AP aging by vendor and due date |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Multiple vendor bills
- Various due dates

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate AP aging | All vendors |
| 2 | Current (not due) | Bills not yet due |
| 3 | 1-30 days overdue | Slightly overdue |
| 4 | 31-60 days overdue | Moderately overdue |
| 5 | 60+ days overdue | Seriously overdue |

**Test Data:**
```
Vendor A: Current BDT 200K, 30D BDT 100K
Vendor B: Current BDT 300K, 60D+ BDT 50K
Total AP: BDT 650,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-003: Vendor Payment Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-003 |
| **Description** | Verify vendor payment and reconciliation |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Vendor bill: BDT 500,000
- Payment due

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Select bill for payment | BDT 500,000 |
| 2 | Create payment | Bank or cash |
| 3 | Post payment | Dr AP, Cr Bank |
| 4 | Reconcile bill | Marked paid |
| 5 | Update AP balance | Reduced by BDT 500,000 |

**Test Data:**
```
Bill: BDT 500,000
Payment: BDT 500,000
Entry: Dr AP 500,000, Cr Bank 500,000
Status: Paid
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-004: Partial Vendor Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-004 |
| **Description** | Verify partial payment with remaining balance |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Bill: BDT 100,000
- Payment: BDT 60,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Make partial payment | BDT 60,000 |
| 2 | Allocate to bill | Partially paid |
| 3 | Remaining balance | BDT 40,000 |
| 4 | AP aging | Shows BDT 40,000 due |
| 5 | Second payment | Remaining BDT 40,000 |

**Test Data:**
```
Bill: BDT 100,000
Payment 1: BDT 60,000
Remaining: BDT 40,000
Payment 2: BDT 40,000
Status: Fully paid
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-005: Debit Note to Vendor

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-005 |
| **Description** | Verify debit note for return or price adjustment |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Return to vendor: BDT 20,000
- Or price discrepancy

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create debit note | BDT 20,000 |
| 2 | Post debit note | Dr AP, Cr Inventory/Expense |
| 3 | AP reduced | By BDT 20,000 |
| 4 | Vendor notified | Debit note sent |
| 5 | Future payment offset | Or refund received |

**Test Data:**
```
Debit Note: BDT 20,000
Reason: Return/Price adjustment
Entry: Dr AP 20,000, Cr Inventory 20,000
AP Impact: Reduced
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-006: Vendor Advance Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-006 |
| **Description** | Verify advance payment to vendor before receipt |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Advance required: BDT 100,000
- No receipt yet

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Pay advance | Dr Vendor Advance BDT 100,000 |
| 2 | Credit bank | Cr Bank BDT 100,000 |
| 3 | Goods received | Invoice BDT 500,000 |
| 4 | Apply advance | Dr AP BDT 100,000 |
| 5 | Remaining payment | BDT 400,000 |

**Test Data:**
```
Advance: BDT 100,000
Invoice: BDT 500,000
Applied: BDT 100,000
Balance Paid: BDT 400,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-007: Vendor Retention/Holdback

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-007 |
| **Description** | Verify retention amount held from vendor payment |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Bill: BDT 500,000
- Retention: 5% = BDT 25,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create bill | BDT 500,000 |
| 2 | Calculate retention | BDT 25,000 |
| 3 | Pay net amount | BDT 475,000 |
| 4 | Record retention | Cr Retention Payable |
| 5 | Release later | After warranty period |

**Test Data:**
```
Bill: BDT 500,000
Retention: 5% = BDT 25,000
Payment: BDT 475,000
Held: BDT 25,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-008: Multi-Currency Vendor Bill

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-008 |
| **Description** | Verify foreign currency vendor bill and payment |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Vendor bill: USD 10,000 @ 110
- Payment at different rate

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record bill | USD 10,000 = BDT 1,100,000 |
| 2 | Payment @ 112 | BDT 1,120,000 |
| 3 | Exchange loss | BDT 20,000 |
| 4 | Entry | Dr AP BDT 1,100,000, Dr Loss BDT 20,000, Cr Bank BDT 1,120,000 |
| 5 | Or if gain | Reverse entry |

**Test Data:**
```
Bill: USD 10,000 @ 110 = BDT 1,100,000
Payment: USD 10,000 @ 112 = BDT 1,120,000
Loss: BDT 20,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-009: Vendor Payment with Discount

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-009 |
| **Description** | Verify early payment discount taken |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Bill: BDT 100,000
- Terms: 2/10 Net 30
- Pay in 7 days

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Pay within discount period | BDT 98,000 |
| 2 | Discount taken | BDT 2,000 |
| 3 | Entry | Dr AP BDT 100,000, Cr Bank BDT 98,000, Cr Purchase Discount BDT 2,000 |
| 4 | AP cleared | Fully paid |
| 5 | Discount recorded | Income or cost reduction |

**Test Data:**
```
Bill: BDT 100,000
Discount: 2% = BDT 2,000
Payment: BDT 98,000
Discount Account: Purchase Discount
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-010: Vendor Statement Reconciliation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-010 |
| **Description** | Verify vendor statement against system records |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Vendor statement received
- System records available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Compare opening balances | Should match |
| 2 | Compare invoices | Each invoice matched |
| 3 | Compare payments | Each payment matched |
| 4 | Compare credits | Returns/adjustments |
| 5 | Verify closing balance | Reconciled |

**Test Data:**
```
Vendor Statement: Closing BDT 200,000
System Balance: BDT 200,000
Variance: Zero
Status: Reconciled
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-011: Vendor 1099/Withholding Tax Reporting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-011 |
| **Description** | Verify withholding tax deduction and reporting |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Payment to vendor subject to AIT
- AIT rate: 5%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate gross payment | BDT 100,000 |
| 2 | Calculate AIT | BDT 5,000 (5%) |
| 3 | Net payment | BDT 95,000 |
| 4 | Entry | Dr AP BDT 100,000, Cr Bank BDT 95,000, Cr AIT Payable BDT 5,000 |
| 5 | Report to tax authority | Quarterly return |

**Test Data:**
```
Gross: BDT 100,000
AIT 5%: BDT 5,000
Net Payment: BDT 95,000
AIT Payable: Remitted to NBR
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-012: Recurring Vendor Bills

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-012 |
| **Description** | Verify recurring bill auto-generation |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Monthly recurring expense: Rent BDT 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Setup recurring bill | Monthly on 1st |
| 2 | Auto-generate | Bill created |
| 3 | Review and post | Approved |
| 4 | Next month | Another bill auto-created |
| 5 | Track recurring bills | List available |

**Test Data:**
```
Type: Monthly rent
Amount: BDT 50,000
Auto-create: Yes
Post: After review
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-013: Vendor Payment Batch Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-013 |
| **Description** | Verify batch payment to multiple vendors |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Multiple vendors to pay
- Bank batch payment

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Select vendors to pay | Multiple vendors |
| 2 | Create batch | Single payment batch |
| 3 | Generate payment file | For bank upload |
| 4 | Process payments | All vendors paid |
| 5 | Reconcile | All bills marked paid |

**Test Data:**
```
Vendors: 10
Total Payment: BDT 2,000,000
Batch: Single file
Bank: Processed together
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-014: Void Vendor Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-014 |
| **Description** | Verify voiding an erroneous payment |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Payment posted: BDT 50,000
- Need to void

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Void payment | Reversal requested |
| 2 | Reversal entry | Dr Bank, Cr AP |
| 3 | AP reinstated | BDT 50,000 |
| 4 | Bill status | Back to open |
| 5 | New payment | Processed correctly |

**Test Data:**
```
Payment: BDT 50,000 (voided)
Reversal: Dr Bank 50,000, Cr AP 50,000
Bill: Reinstated to open
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-015: Vendor Credit Limit Monitoring

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-015 |
| **Description** | Verify vendor credit limit and exposure |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Vendor credit limit: BDT 500,000
- Current AP: BDT 400,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check credit limit | BDT 500,000 |
| 2 | Check current exposure | BDT 400,000 |
| 3 | Check available credit | BDT 100,000 |
| 4 | New PO BDT 150,000 | Warning: Exceeds limit |
| 5 | Manage exposure | Payment or approval |

**Test Data:**
```
Credit Limit: BDT 500,000
Current AP: BDT 400,000
Available: BDT 100,000
Warning: If exceeds
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-016: Vendor Prepayment Amortization

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-016 |
| **Description** | Verify amortization of prepaid vendor expenses |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Annual insurance premium: BDT 120,000 paid upfront
- Monthly amortization: BDT 10,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record prepayment | Dr Prepaid Expense BDT 120,000 |
| 2 | Monthly amortization | Dr Insurance Expense BDT 10,000 |
| 3 | Reduce prepaid | Cr Prepaid Expense BDT 10,000 |
| 4 | Repeat 12 months | Fully amortized |
| 5 | Track balance | Prepaid balance reduces |

**Test Data:**
```
Prepaid: BDT 120,000
Monthly: BDT 10,000
Period: 12 months
Balance: Reduces monthly
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-017: Purchase Accruals

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-017 |
| **Description** | Verify month-end accrual for goods received not invoiced |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Goods received: BDT 100,000
- No invoice yet (year-end)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create accrual | Dr Inventory/Expense BDT 100,000 |
| 2 | Credit accrual account | Cr Accrued Purchases BDT 100,000 |
| 3 | Next month invoice | BDT 100,000 |
| 4 | Reverse accrual | Dr Accrued Purchases BDT 100,000 |
| 5 | Post invoice normally | Dr AP, Cr Inventory |

**Test Data:**
```
GRNI: BDT 100,000
Accrual: Created at year-end
Reversal: Next month
Invoice: Matches accrual
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-018: Vendor Rebate/Volume Discount

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-018 |
| **Description** | Verify vendor rebate recognition |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Annual purchase target met
- Rebate earned: BDT 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate rebate | BDT 50,000 |
| 2 | Receive rebate credit | From vendor |
| 3 | Record rebate | Dr AP or Bank BDT 50,000 |
| 4 | Credit purchase reduction | Cr Purchase Discount/Rebate BDT 50,000 |
| 5 | Or reduce inventory cost | If applicable |

**Test Data:**
```
Rebate: BDT 50,000
Treatment: Income or cost reduction
Entry: Dr Bank/AP, Cr Rebate Income
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-019: Vendor Consignment Settlement

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-019 |
| **Description** | Verify payment for consignment stock consumed |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Consignment stock held
- Monthly consumption: BDT 200,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Track consumption | BDT 200,000 |
| 2 | Monthly settlement | Pay for consumed |
| 3 | Create bill | For consumed amount |
| 4 | Payment | BDT 200,000 |
| 5 | Consignment balance | Updated |

**Test Data:**
```
Consumed: BDT 200,000
Payment: BDT 200,000
Unconsumed: Still consignment
Settlement: Monthly
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-020: Vendor Payment Reconciliation Automation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-020 |
| **Description** | Verify auto-reconciliation of bank payments to vendor bills |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Bank statement imported
- Vendor payments in statement

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Import bank statement | CSV/MT940 |
| 2 | Auto-match payments | To vendor bills |
| 3 | Confirm matches | High confidence auto-reconciled |
| 4 | Review exceptions | Unmatched items |
| 5 | Manual match if needed | For exceptions |

**Test Data:**
```
Bank Payments: 20
Auto-matched: 18
Exceptions: 2
Manual: Required for exceptions
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-021: Vendor Dunning Letters

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-021 |
| **Description** | Verify automated dunning for overdue payables |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Overdue vendor bills
- Dunning policy configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify overdue bills | 30, 60, 90 days |
| 2 | Generate dunning letters | By severity |
| 3 | Send to vendors | Email/mail |
| 4 | Track responses | Payment promises |
| 5 | Escalate if needed | Management notification |

**Test Data:**
```
Overdue 30D: 5 vendors
Overdue 60D: 3 vendors
Overdue 90D: 1 vendor
Action: Dunning letters sent
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-022: Vendor Analysis Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-022 |
| **Description** | Verify vendor spend analysis and ranking |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Full year purchase data

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate vendor report | By spend |
| 2 | Top 10 vendors | Highest spend |
| 3 | Spend trend | Year-on-year |
| 4 | Payment terms analysis | Early/late payments |
| 5 | Discounts taken | Savings achieved |

**Test Data:**
```
Vendor A: BDT 5,000,000 (20%)
Vendor B: BDT 3,000,000 (12%)
Vendor C: BDT 2,000,000 (8%)
Total Spend: BDT 25,000,000
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-023: Duplicate Vendor Payment Prevention

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-023 |
| **Description** | Verify system prevents duplicate vendor payments |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Bill already paid
- Attempt to pay again

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Try to pay paid bill | Warning displayed |
| 2 | Block duplicate | Payment prevented |
| 3 | Override requires approval | Manager approval |
| 4 | If approved | With justification |
| 5 | Audit trail | Logged |

**Test Data:**
```
Bill Status: Paid
Attempt: Second payment
Warning: Duplicate payment detected
Action: Blocked or requires approval
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-024: Vendor Payment Approval Workflow

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-024 |
| **Description** | Verify payment approval hierarchy |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Payment thresholds configured
- User limits defined

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Payment BDT 50,000 | User can approve |
| 2 | Payment BDT 200,000 | Manager approval required |
| 3 | Payment BDT 500,000 | Director approval required |
| 4 | Approval chain | Workflow followed |
| 5 | Process payment | After all approvals |

**Test Data:**
```
User Limit: BDT 100,000
Manager Limit: BDT 300,000
Director: Above BDT 300,000
Hierarchy: Enforced
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-025: Year-End Vendor Confirmation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-025 |
| **Description** | Verify vendor balance confirmation for audit |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Year-end closing
- Vendor confirmations needed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate confirmation letters | For all vendors |
| 2 | Send to vendors | Email/mail |
| 3 | Receive responses | Signed confirmations |
| 4 | Compare to system | Verify matches |
| 5 | Investigate differences | If any |

**Test Data:**
```
Confirmations Sent: 50
Responses: 45
Matches: 44
Differences: 1 (investigated)
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-026: Vendor Payment Scheduling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-026 |
| **Description** | Verify payment scheduling based on due dates and cash flow |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple bills with different due dates
- Cash flow constraints

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Review upcoming due dates | Next 30 days |
| 2 | Check cash availability | Bank balance |
| 3 | Prioritize payments | Critical vendors first |
| 4 | Schedule payments | Optimal dates |
| 5 | Maximize discounts | Early payment where beneficial |

**Test Data:**
```
Due This Week: BDT 500,000
Due Next Week: BDT 300,000
Cash Available: BDT 600,000
Schedule: Prioritize critical + discounts
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-027: Vendor Bill Variance Investigation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-027 |
| **Description** | Verify investigation of PO vs Bill variances |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | High |

**Pre-conditions:**
- PO: BDT 100,000
- Bill: BDT 110,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify variance | BDT 10,000 |
| 2 | Investigate reason | Price increase? Quantity? |
| 3 | Review approval | Approved by authorized person |
| 4 | Document reason | File with bill |
| 5 | Process payment | If approved |

**Test Data:**
```
PO: BDT 100,000
Bill: BDT 110,000
Variance: BDT 10,000 (10%)
Reason: Approved price increase
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-028: Vendor Liquidation/Final Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-028 |
| **Description** | Verify final settlement with closing vendor |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Vendor relationship ending
- Final payment required

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Reconcile all transactions | Ensure no disputes |
| 2 | Calculate final balance | Net amount |
| 3 | Process final payment | Full and final |
| 4 | Close vendor account | Mark as inactive |
| 5 | Retain records | As per retention policy |

**Test Data:**
```
Outstanding: BDT 50,000
Disputed: BDT 0
Final Payment: BDT 50,000
Status: Account closed
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-029: Vendor Payment by Letter of Credit

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-029 |
| **Description** | Verify LC payment to import vendor |
| **Modules Involved** | Purchase, Accounting, LC Management |
| **Priority** | Critical |

**Pre-conditions:**
- Import via LC
- Documents accepted

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Documents accepted | Bank notifies |
| 2 | Payment processed | By issuing bank |
| 3 | Record payment | Dr AP, Cr Bank |
| 4 | Bank charges | Recorded separately |
| 5 | Reconcile | Bill marked paid |

**Test Data:**
```
LC Amount: USD 50,000
Payment: Through LC
Charges: USD 250
AP: Cleared
```

**Status:** Not Executed

---

### Scenario INT-PUR-ACCT-030: Vendor Spend Budget vs Actual

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-PUR-ACCT-030 |
| **Description** | Verify vendor spend against budget |
| **Modules Involved** | Purchase, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Annual budget by vendor category
- Actual spend tracked

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Review budget | By category |
| 2 | Check actual spend | Year-to-date |
| 3 | Calculate variance | Budget vs actual |
| 4 | Analyze overspend | Reasons identified |
| 5 | Forecast year-end | Projected spend |

**Test Data:**
```
Budget: BDT 10,000,000
Actual YTD: BDT 6,000,000
Variance: On track (60% at mid-year)
Forecast: BDT 11,000,000 (over budget)
```

**Status:** Not Executed

---

## 11. HR TO ACCOUNTING INTEGRATION (20 SCENARIOS)

---

### Scenario INT-HR-ACCT-001: Payroll Journal Entry Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-001 |
| **Description** | Verify payroll journal entries posted to accounting |
| **Modules Involved** | HR, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Payroll calculated for 50 employees
- Gross: BDT 2,000,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate payroll | Salaries, deductions |
| 2 | Generate journal entry | Summary or detailed |
| 3 | Salary expense | Dr Salary Expense |
| 4 | Deductions | Cr Payables (tax, PF) |
| 5 | Net salary payable | Cr Salary Payable |

**Test Data:**
```
Gross Salary: BDT 2,000,000
Tax Deduction: BDT 200,000
PF Deduction: BDT 100,000
Net Payable: BDT 1,700,000
Entry: Dr Expense 2M, Cr Tax 200K, Cr PF 100K, Cr Payable 1.7M
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-002: Salary Payment Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-002 |
| **Description** | Verify salary payment through bank transfer |
| **Modules Involved** | HR, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Net salary: BDT 1,700,000
- Bank payment file ready

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate bank file | For all employees |
| 2 | Upload to bank | Processed |
| 3 | Confirm payments | All successful |
| 4 | Post payment | Dr Salary Payable |
| 5 | Credit bank | Cr Bank BDT 1,700,000 |

**Test Data:**
```
Net Salary: BDT 1,700,000
Employees: 50
Bank File: Generated
Payment: Processed
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-003: Provident Fund Contribution

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-003 |
| **Description** | Verify PF contribution by employee and employer |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Employee PF contribution: BDT 100,000
- Employer PF contribution: BDT 100,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Deduct employee PF | From salary |
| 2 | Add employer PF | Expense |
| 3 | Post to PF payable | Employee + Employer |
| 4 | Remit to PF trust | BDT 200,000 |
| 5 | Clear payable | Dr PF Payable |

**Test Data:**
```
Employee PF: BDT 100,000
Employer PF: BDT 100,000
Total Contribution: BDT 200,000
PF Payable: Remitted monthly
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-004: Income Tax Deduction and Remittance

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-004 |
| **Description** | Verify TDS deduction and deposit to government |
| **Modules Involved** | HR, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Monthly TDS: BDT 200,000
- Due date for remittance

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate TDS | Per employee slab |
| 2 | Deduct from salary | BDT 200,000 |
| 3 | Post to TDS payable | Cr TDS Payable |
| 4 | Remit to NBR | Before due date |
| 5 | File return | Monthly TDS return |

**Test Data:**
```
TDS Deducted: BDT 200,000
Payable Account: TDS Payable
Remittance: To NBR
Return: Monthly 5th
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-005: Gratuity Provision

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-005 |
| **Description** | Verify gratuity provision for eligible employees |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Actuarial valuation done
- Monthly provision: BDT 50,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate provision | Based on service years |
| 2 | Post monthly provision | Dr Gratuity Expense |
| 3 | Credit provision account | Cr Gratuity Provision |
| 4 | Track provision balance | Increasing monthly |
| 5 | On payment | Dr Provision, Cr Bank |

**Test Data:**
```
Monthly Provision: BDT 50,000
Liability: Increasing
Payment: On separation
Accounting: IAS 19
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-006: Leave Encashment Accounting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-006 |
| **Description** | Verify leave encashment payment and accounting |
| **Modules Involved** | HR, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Employee leaving
- 30 days leave balance
- Daily rate: BDT 3,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate encashment | 30 × BDT 3,000 = BDT 90,000 |
| 2 | Add to final settlement | With salary |
| 3 | Post expense | Dr Leave Encashment Expense |
| 4 | Pay with final salary | Through bank |
| 5 | Clear leave balance | Set to zero |

**Test Data:**
```
Leave Balance: 30 days
Daily Rate: BDT 3,000
Encashment: BDT 90,000
Payment: With final settlement
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-007: Overtime Payment Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-007 |
| **Description** | Verify overtime calculation and payment |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Overtime hours: 100 total
- Rate: BDT 500/hour

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate overtime | 100 × BDT 500 = BDT 50,000 |
| 2 | Add to payroll | Current month |
| 3 | Post entry | Dr Overtime Expense |
| 4 | Pay with salary | BDT 50,000 |
| 5 | Report | Overtime summary |

**Test Data:**
```
Overtime Hours: 100
Rate: BDT 500/hour
Amount: BDT 50,000
Expense: Overtime Expense
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-008: Loan Deduction from Salary

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-008 |
| **Description** | Verify employee loan repayment through salary deduction |
| **Modules Involved** | HR, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Employee loan: BDT 100,000
- Monthly deduction: BDT 10,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Deduct from salary | BDT 10,000 |
| 2 | Post to loan account | Dr Employee Loan |
| 3 | Reduce loan balance | By BDT 10,000 |
| 4 | Continue monthly | Until paid off |
| 5 | Final deduction | Balance cleared |

**Test Data:**
```
Loan Balance: BDT 100,000
Monthly EMI: BDT 10,000
Deduction: 10 months
Interest: If applicable
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-009: Advance Salary Recovery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-009 |
| **Description** | Verify advance salary deduction from subsequent payroll |
| **Modules Involved** | HR, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Advance given: BDT 30,000
- Recovery: BDT 10,000/month for 3 months

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Advance given | Dr Employee Advance |
| 2 | Monthly recovery | Deduct BDT 10,000 |
| 3 | Post recovery | Dr Salary Payable, Cr Employee Advance |
| 4 | Track balance | Reducing by BDT 10,000 |
| 5 | Final recovery | Balance zero |

**Test Data:**
```
Advance: BDT 30,000
Recovery: BDT 10,000/month
Period: 3 months
Balance: Tracked
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-010: Bonus Accrual and Payment

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-010 |
| **Description** | Verify festival/performance bonus accounting |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Eid bonus declared: BDT 500,000
- To be paid next month

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Accrue bonus | Dr Bonus Expense |
| 2 | Credit payable | Cr Bonus Payable |
| 3 | Next month payment | Dr Bonus Payable |
| 4 | Credit bank | Cr Bank |
| 5 | Employee receipt | Payslip shows bonus |

**Test Data:**
```
Bonus Amount: BDT 500,000
Accrual: Month declared
Payment: Following month
Expense: Current period
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-011: Employee Expense Reimbursement

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-011 |
| **Description** | Verify employee expense claim reimbursement |
| **Modules Involved** | HR, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Expense claim: BDT 15,000
- Approved by manager

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Submit expense claim | With receipts |
| 2 | Manager approval | Approved |
| 3 | Post to expense | Dr Travel/Entertainment Expense |
| 4 | Reimburse employee | Cr Bank BDT 15,000 |
| 5 | Or add to salary | If payroll reimbursement |

**Test Data:**
```
Claim: BDT 15,000
Approved: Yes
Reimbursement: Bank transfer
Expense: Travel/Entertainment
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-012: Final Settlement on Resignation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-012 |
| **Description** | Verify full and final settlement calculation |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Employee resigning
- Settlement components calculated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate salary dues | Days worked |
| 2 | Calculate leave encashment | Balance days |
| 3 | Calculate gratuity | If eligible |
| 4 | Deduct outstanding loan | If any |
| 5 | Net payment | All components |

**Test Data:**
```
Salary Due: BDT 50,000
Leave Encashment: BDT 30,000
Gratuity: BDT 100,000
Loan Deduct: (BDT 20,000)
Net Payment: BDT 160,000
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-013: Medical Reimbursement

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-013 |
| **Description** | Verify medical expense reimbursement |
| **Modules Involved** | HR, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Medical bills: BDT 20,000
- Within annual limit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Submit medical bills | With prescriptions |
| 2 | HR verification | Eligibility confirmed |
| 3 | Approve reimbursement | BDT 20,000 |
| 4 | Post entry | Dr Medical Expense/Reimbursement |
| 5 | Pay employee | Cr Bank BDT 20,000 |

**Test Data:**
```
Medical Bills: BDT 20,000
Annual Limit: BDT 50,000
Used: BDT 20,000
Remaining: BDT 30,000
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-014: Mobile/Utility Allowance

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-014 |
| **Description** | Verify monthly allowance payment and accounting |
| **Modules Involved** | HR, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Mobile allowance: BDT 1,000/employee
- 50 employees

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate allowance | 50 × BDT 1,000 = BDT 50,000 |
| 2 | Add to payroll | With salary |
| 3 | Post entry | Dr Allowance Expense |
| 4 | Pay with salary | Included in net pay |
| 5 | Tax treatment | As per rules |

**Test Data:**
```
Allowance: BDT 1,000/month
Employees: 50
Monthly: BDT 50,000
Expense: Allowance Expense
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-015: Training Cost Capitalization

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-015 |
| **Description** | Verify employee training cost treatment |
| **Modules Involved** | HR, Accounting |
| **Priority** | Low |

**Pre-conditions:**
- Training cost: BDT 100,000
- External certification

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Evaluate training | Capitalize or expense |
| 2 | If immediate benefit | Expense BDT 100,000 |
| 3 | If future benefit | Capitalize as asset |
| 4 | If capitalized | Amortize over useful life |
| 5 | Record accordingly | Based on evaluation |

**Test Data:**
```
Training: BDT 100,000
Type: External certification
Treatment: Expense (immediate benefit)
Account: Training Expense
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-016: Payroll Cost Allocation by Department

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-016 |
| **Description** | Verify payroll cost allocation to cost centers |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Employees in different departments
- Total payroll: BDT 2,000,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Map employees to departments | Cost centers |
| 2 | Allocate salary cost | By department |
| 3 | Sales: BDT 800,000 | Sales department |
| 4 | Production: BDT 700,000 | Manufacturing |
| 5 | Admin: BDT 500,000 | Administration |

**Test Data:**
```
Sales Dept: BDT 800,000 (40%)
Production: BDT 700,000 (35%)
Admin: BDT 500,000 (25%)
Total: BDT 2,000,000
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-017: Employee Insurance Premium

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-017 |
| **Description** | Verify group insurance premium accounting |
| **Modules Involved** | HR, Accounting |
| **Priority** | Medium |

**Pre-conditions:**
- Annual insurance premium: BDT 300,000
- Group health insurance

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Pay annual premium | Dr Prepaid Insurance |
| 2 | Monthly amortization | BDT 25,000 |
| 3 | Dr Insurance Expense | BDT 25,000 |
| 4 | Cr Prepaid Insurance | BDT 25,000 |
| 5 | Employee benefit | Health coverage |

**Test Data:**
```
Annual Premium: BDT 300,000
Monthly: BDT 25,000
Coverage: Group health
Benefit: Employee welfare
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-018: Payroll Reconciliation with Bank

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-018 |
| **Description** | Verify payroll total matches bank disbursement |
| **Modules Involved** | HR, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Net payroll: BDT 1,700,000
- Bank statement received

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Compare payroll total | BDT 1,700,000 |
| 2 | Compare bank debit | BDT 1,700,000 |
| 3 | Check individual payments | Match payslips |
| 4 | Investigate differences | If any |
| 5 | Reconcile | Zero variance |

**Test Data:**
```
Payroll Net: BDT 1,700,000
Bank Debit: BDT 1,700,000
Employees Paid: 50
Variance: Zero
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-019: Year-End Payroll Reporting

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-019 |
| **Description** | Verify annual payroll reports for tax and compliance |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Year-end closing
- Full year payroll data

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate annual payslips | For all employees |
| 2 | Generate Form 16 | Tax certificate |
| 3 | Generate PF statement | Annual contribution |
| 4 | Reconcile TDS | With NBR records |
| 5 | Distribute to employees | Tax documents |

**Test Data:**
```
Annual Salary: BDT 24,000,000
TDS Deducted: BDT 2,400,000
PF Contribution: BDT 1,200,000
Reports: Generated and distributed
```

**Status:** Not Executed

---

### Scenario INT-HR-ACCT-020: Payroll Budget vs Actual

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-HR-ACCT-020 |
| **Description** | Verify payroll expenses against budget |
| **Modules Involved** | HR, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Annual payroll budget: BDT 25,000,000
- Actual YTD: BDT 20,000,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Review budget | Department-wise |
| 2 | Check actual | YTD spend |
| 3 | Calculate variance | Budget vs actual |
| 4 | Analyze over/under | Reasons identified |
| 5 | Forecast year-end | Projected vs budget |

**Test Data:**
```
Budget: BDT 25,000,000
Actual YTD: BDT 20,000,000 (8 months)
Trend: On track
Forecast: BDT 30,000,000 (over budget)
```

**Status:** Not Executed

---

## 12. E-COMMERCE TO SALES TO INVENTORY INTEGRATION (30 SCENARIOS)

---

### Scenario INT-ECOM-SAL-INV-001: Web Order Sync to ERP

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-001 |
| **Description** | Verify e-commerce order auto-sync to ERP as SO |
| **Modules Involved** | E-commerce, Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Customer places order on website
- Integration active

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer places order | Website checkout |
| 2 | Order syncs to ERP | Within 1 minute |
| 3 | SO created automatically | Draft status |
| 4 | Product reserved | Stock reserved |
| 5 | Confirm SO | Process for fulfillment |

**Test Data:**
```
Web Order: WEB-2026-001
Products: 3 items
ERP SO: SO-2026-WEB-001
Sync: Real-time
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-002: Stock Synchronization Across Channels

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-002 |
| **Description** | Verify inventory sync between ERP and e-commerce platforms |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Product stock in ERP: 100 units
- Multi-channel selling

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check ERP stock | 100 units |
| 2 | Sync to web store | Shows 100 available |
| 3 | Sale on web (10 units) | Web shows 90 |
| 4 | ERP syncs | ERP shows 90 |
| 5 | Sale in store (5 units) | Both show 85 |

**Test Data:**
```
Initial: 100 units
Web Sale: -10
Store Sale: -5
Sync: Real-time across channels
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-003: Web Order Stock Availability Check

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-003 |
| **Description** | Verify stock check before web order confirmation |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Product stock: 5 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer views product | Shows 5 available |
| 2 | Add 3 to cart | Allowed |
| 3 | Add 5 more to cart | Error: Only 5 available |
| 4 | Checkout with 5 | Allowed |
| 5 | Stock reserved | 5 units reserved |

**Test Data:**
```
Stock: 5 units
Cart Attempt: 8 units
Result: Rejected, max 5
Reservation: 5 units on checkout
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-004: Multi-Channel Order Conflict Resolution

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-004 |
| **Description** | Verify overselling prevention when simultaneous orders placed |
| **Modules Involved** | E-commerce, Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Stock: 1 unit
- Two customers attempt purchase simultaneously

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer A checks out | Order accepted |
| 2 | Stock reserved | 1 unit reserved |
| 3 | Customer B checks out | Order rejected |
| 4 | "Out of stock" message | Displayed |
| 5 | Waitlist option | Offered to Customer B |

**Test Data:**
```
Stock: 1 unit
Customer A: Order accepted
Customer B: Order rejected
Prevention: Overselling blocked
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-005: Web Order Delivery Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-005 |
| **Description** | Verify delivery order creation for web orders |
| **Modules Involved** | E-commerce, Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Web SO confirmed
- Stock available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Confirm web SO | SO confirmed |
| 2 | Auto-create delivery | DO generated |
| 3 | Pick products | From warehouse |
| 4 | Pack for shipping | Ready for courier |
| 5 | Ship and update tracking | Customer notified |

**Test Data:**
```
Web Order: WEB-2026-002
SO: SO-2026-WEB-002
DO: Auto-created
Tracking: Updated to web
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-006: Web Order Cancellation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-006 |
| **Description** | Verify cancellation sync from web to ERP |
| **Modules Involved** | E-commerce, Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Web order placed
- SO created in ERP

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer cancels on web | Cancellation submitted |
| 2 | Sync to ERP | SO cancelled |
| 3 | Stock released | Reservation cancelled |
| 4 | If not yet shipped | Full cancellation |
| 5 | If already shipped | Return process initiated |

**Test Data:**
```
Web Order: WEB-2026-003
ERP SO: Cancelled
Stock: Released
Sync: Real-time
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-007: Web Order Return Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-007 |
| **Description** | Verify web return processed in ERP |
| **Modules Involved** | E-commerce, Sales, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Web order delivered
- Customer requests return

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer initiates return | On website |
| 2 | Return request syncs to ERP | Return created |
| 3 | Authorize return | Approval workflow |
| 4 | Receive returned goods | Stock updated |
| 5 | Process refund | Customer credited |

**Test Data:**
```
Original Order: WEB-2026-004
Return: Authorized
Receipt: Stock updated
Refund: Processed
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-008: Price Sync Between ERP and Web Store

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-008 |
| **Description** | Verify price changes sync to e-commerce platform |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | High |

**Pre-conditions:**
- ERP price updated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Update price in ERP | BDT 850 → BDT 900 |
| 2 | Trigger sync | To web store |
| 3 | Check web store | Shows BDT 900 |
| 4 | Special promotions | Override available |
| 5 | Sale price sync | Promotional prices |

**Test Data:**
```
ERP Price: BDT 900
Web Price: BDT 900 (after sync)
Promo: BDT 850 (override)
Sync: Within 5 minutes
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-009: Customer Data Sync

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-009 |
| **Description** | Verify customer registration sync between web and ERP |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- New customer registers on website

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer registers | On website |
| 2 | Sync to ERP | Customer created |
| 3 | Profile available | In CRM/Sales |
| 4 | Order history sync | Both directions |
| 5 | Customer tier applied | Based on ERP rules |

**Test Data:**
```
Web Registration: Customer A
ERP Customer: Created
Sync: Real-time
Profile: Complete
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-010: Web Order Invoice Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-010 |
| **Description** | Verify auto-invoice generation for web orders |
| **Modules Involved** | E-commerce, Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Web order delivered

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Delivery confirmed | DO validated |
| 2 | Auto-generate invoice | Invoice created |
| 3 | Email to customer | Invoice PDF sent |
| 4 | Update ERP accounting | AR posted |
| 5 | Mushak 6.3 | Generated for VAT |

**Test Data:**
```
Order: WEB-2026-005
Invoice: Auto-generated
Email: Sent to customer
Accounting: AR posted
VAT: Mushak 6.3
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-011: Web Payment Gateway Integration

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-011 |
| **Description** | Verify payment sync and reconciliation |
| **Modules Involved** | E-commerce, Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Customer pays online
- Payment gateway integrated

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer pays online | Payment gateway |
| 2 | Payment confirmed | Success response |
| 3 | Sync to ERP | Prepayment recorded |
| 4 | SO confirmed | Auto-confirm |
| 5 | Reconcile gateway | Daily settlement |

**Test Data:**
```
Order: BDT 5,000
Payment: SSLCommerz/bKash
Status: Success
ERP: Prepayment recorded
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-012: Web Order Shipping Rate Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-012 |
| **Description** | Verify shipping cost calculation based on delivery address |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Delivery location: Dhaka
- Shipping rules configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer enters address | Dhaka city |
| 2 | Calculate shipping | Based on weight/zone |
| 3 | Dhaka rate | BDT 100 |
| 4 | Outside Dhaka | BDT 200 |
| 5 | Free shipping threshold | Above BDT 2,000 |

**Test Data:**
```
Dhaka: BDT 100
Outside: BDT 200
Free Threshold: BDT 2,000
Weight: Factor in calculation
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-013: Promotional Code Application

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-013 |
| **Description** | Verify promo code sync and validation |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Promo code: SAVE20
- 20% discount

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Enter promo code | SAVE20 |
| 2 | Validate code | Active and valid |
| 3 | Apply discount | 20% off subtotal |
| 4 | Sync to ERP | Discount recorded |
| 5 | Usage tracking | Increment count |

**Test Data:**
```
Code: SAVE20
Discount: 20%
Cart: BDT 5,000
After Discount: BDT 4,000
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-014: Wishlist to Order Conversion

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-014 |
| **Description** | Verify wishlist items can be converted to orders |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Low |

**Pre-conditions:**
- Customer has wishlist items

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | View wishlist | Saved items |
| 2 | Add to cart from wishlist | Item moved |
| 3 | Check availability | Current stock |
| 4 | Proceed to checkout | Normal flow |
| 5 | Remove from wishlist | After purchase |

**Test Data:**
```
Wishlist Items: 5
Added to Cart: 2
Stock Check: Real-time
Checkout: Standard flow
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-015: Abandoned Cart Recovery

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-015 |
| **Description** | Verify abandoned cart data for marketing follow-up |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Low |

**Pre-conditions:**
- Customer adds items
- Leaves without checkout

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Detect abandoned cart | Timeout after 1 hour |
| 2 | Save cart data | Products, customer |
| 3 | Trigger email | Reminder sent |
| 4 | Track recovery | If customer returns |
| 5 | Conversion rate | Reported |

**Test Data:**
```
Abandoned: 10 carts/day
Email Sent: After 1 hour
Recovery Rate: 15%
Revenue Recovered: Tracked
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-016: Product Review Sync

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-016 |
| **Description** | Verify product reviews visible on web and ERP |
| **Modules Involved** | E-commerce |
| **Priority** | Low |

**Pre-conditions:**
- Customer submits review

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer submits review | Rating and comment |
| 2 | Moderation | Approved by admin |
| 3 | Published on web | Visible to customers |
| 4 | Sync to ERP | For product analysis |
| 5 | Report | Review analytics |

**Test Data:**
```
Review: 5 stars
Product: SmartCare Wet Wipes
Published: Yes
ERP: Synced for analysis
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-017: B2B Customer Portal Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-017 |
| **Description** | Verify B2B portal orders with special pricing |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | High |

**Pre-conditions:**
- B2B customer logged in
- Special price list assigned

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | B2B customer logs in | Identified |
| 2 | View special prices | B2B price list |
| 3 | Place bulk order | Higher quantities |
| 4 | Apply credit terms | Net 30 days |
| 5 | Sync to ERP | SO with special pricing |

**Test Data:**
```
Customer: Apex Supermarket
Price List: B2B Wholesale
Terms: Net 30
MOQ: 100 units
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-018: Order Tracking Integration

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-018 |
| **Description** | Verify shipment tracking sync to web store |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Order shipped
- Courier tracking available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Courier provides tracking | Number assigned |
| 2 | Sync to ERP | Tracking recorded |
| 3 | Update web store | Customer view |
| 4 | Customer tracks | Real-time status |
| 5 | Delivery confirmation | Updated on delivery |

**Test Data:**
```
Courier: Pathao/RedX
Tracking: TRK123456
Sync: Real-time
Status: In Transit → Delivered
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-019: Inventory Alert for Low Stock

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-019 |
| **Description** | Verify low stock alert on web store |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Product stock: 5 units
- Alert threshold: 10 units

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Stock drops to 5 | Below threshold |
| 2 | Alert triggered | Admin notification |
| 3 | Web store indicator | "Low Stock" badge |
| 4 | Customer notification | "Only 5 left" |
| 5 | Reorder triggered | Procurement alert |

**Test Data:**
```
Threshold: 10 units
Current: 5 units
Alert: Triggered
Web Badge: Low Stock
Action: Reorder suggested
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-020: Out of Stock Handling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-020 |
| **Description** | Verify out of stock product handling on web store |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Product stock: 0

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Stock reaches zero | Out of stock |
| 2 | Web store update | Marked "Out of Stock" |
| 3 | Customer view | Cannot add to cart |
| 4 | Waitlist option | Notify when available |
| 5 | Auto-reorder | Procurement triggered |

**Test Data:**
```
Stock: 0
Status: Out of Stock
Cart: Disabled
Waitlist: Available
Reorder: Auto-triggered
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-021: Multi-Warehouse Fulfillment for Web Orders

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-021 |
| **Description** | Verify web order fulfilled from nearest warehouse |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Customer in Chittagong
- Stock available in Chittagong warehouse

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer places order | From Chittagong |
| 2 | System checks stock | All warehouses |
| 3 | Allocate from nearest | Chittagong warehouse |
| 4 | Create delivery | From Chittagong |
| 5 | Faster delivery | Reduced shipping time |

**Test Data:**
```
Customer: Chittagong
Nearest WH: Chittagong
Allocation: From nearest
Shipping: Faster
Cost: Lower
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-022: Gift Wrapping Service

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-022 |
| **Description** | Verify gift wrapping option and charge |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Low |

**Pre-conditions:**
- Gift wrapping service available

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer selects gift wrap | Option checked |
| 2 | Add wrapping charge | BDT 50 per item |
| 3 | Add gift message | Free text |
| 4 | Sync to ERP | Service line added |
| 5 | Fulfillment | Wrap before shipping |

**Test Data:**
```
Gift Wrap: Selected
Charge: BDT 50
Message: "Happy Birthday!"
Fulfillment: Wrapped
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-023: Loyalty Points Integration

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-023 |
| **Description** | Verify loyalty points earn and burn on web orders |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Customer has 500 points
- 1 point = BDT 1

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Place order | BDT 1,000 |
| 2 | Earn points | 10 points (1%) |
| 3 | Redeem points | Use 200 points |
| 4 | Discount applied | BDT 200 off |
| 5 | Balance updated | 300 points remaining |

**Test Data:**
```
Points Balance: 500
Earned: 10 points
Redeemed: 200 points
Remaining: 310 points
Discount: BDT 200
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-024: Guest Checkout Order

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-024 |
| **Description** | Verify guest checkout without account registration |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Guest checkout enabled

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Guest adds to cart | Without login |
| 2 | Proceed to checkout | Guest option |
| 3 | Enter email and address | For delivery |
| 4 | Complete purchase | Order placed |
| 5 | Account creation optional | Offer to register |

**Test Data:**
```
Checkout: Guest
Email: Collected
Account: Optional
Tracking: Via email
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-025: Web Order Tax Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-025 |
| **Description** | Verify VAT calculation based on customer location |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Critical |

**Pre-conditions:**
- Product price: BDT 1,000
- VAT rate: 15%

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Add to cart | BDT 1,000 |
| 2 | Calculate VAT | BDT 150 (15%) |
| 3 | Show subtotal and tax | Breakdown visible |
| 4 | Total with VAT | BDT 1,150 |
| 5 | Sync to ERP | Tax recorded correctly |

**Test Data:**
```
Price: BDT 1,000
VAT 15%: BDT 150
Total: BDT 1,150
Sync: Tax component preserved
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-026: Bulk Import of Web Orders

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-026 |
| **Description** | Verify bulk import of offline web orders to ERP |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Offline orders from marketplace (Daraz)

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Export from marketplace | CSV file |
| 2 | Import to ERP | Bulk import function |
| 3 | Map fields | Customer, product, qty |
| 4 | Validate data | Errors reported |
| 5 | Create SOs | Bulk creation |

**Test Data:**
```
Source: Daraz marketplace
Format: CSV
Orders: 100
Import: Bulk
SOs: Created
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-027: Web Store Analytics Sync

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-027 |
| **Description** | Verify sales analytics from web store to ERP |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple web orders
- Reporting required

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Aggregate web sales | By product |
| 2 | Sync to ERP reporting | Combined with store |
| 3 | Channel comparison | Web vs Store |
| 4 | Trend analysis | Growth rate |
| 5 | Export reports | Management view |

**Test Data:**
```
Web Sales: BDT 500,000
Store Sales: BDT 2,000,000
Total: BDT 2,500,000
Web %: 20%
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-028: Product Catalog Sync

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-028 |
| **Description** | Verify product catalog sync from ERP to web store |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | High |

**Pre-conditions:**
- New product added to ERP

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create product in ERP | New SKU |
| 2 | Mark for web store | Publish flag |
| 3 | Sync to web store | Auto or manual |
| 4 | Product appears online | With details |
| 5 | Images and description | Complete |

**Test Data:**
```
ERP Product: New SKU
Publish: Yes
Sync: Automatic
Web Store: Listed
Complete: All details
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-029: Subscription Order Processing

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-029 |
| **Description** | Verify recurring subscription order creation |
| **Modules Involved** | E-commerce, Sales |
| **Priority** | Low |

**Pre-conditions:**
- Customer subscribes to monthly delivery

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Customer subscribes | Monthly plan |
| 2 | First order processed | Immediate |
| 3 | Auto-create next order | After 30 days |
| 4 | Payment auto-charged | Saved card |
| 5 | Delivery auto-fulfilled | Subscription continues |

**Test Data:**
```
Frequency: Monthly
Product: Wet Wipes Pack
Auto-charge: Enabled
Fulfillment: Automatic
```

**Status:** Not Executed

---

### Scenario INT-ECOM-SAL-INV-030: Flash Sale Inventory Management

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-ECOM-SAL-INV-030 |
| **Description** | Verify inventory management during flash sales |
| **Modules Involved** | E-commerce, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Flash sale announced
- High traffic expected

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Reserve inventory | For flash sale |
| 2 | Monitor sales velocity | Real-time |
| 3 | Stock out handling | When depleted |
| 4 | Post-sale reconciliation | Actual vs sold |
| 5 | Replenishment planning | Based on demand |

**Test Data:**
```
Flash Sale: 50% off
Reserved: 1000 units
Sold Out: In 2 hours
Reconciliation: 1000 units
```

**Status:** Not Executed

---

## 13. MOBILE SALES TO BACKEND INTEGRATION (20 SCENARIOS)

---

### Scenario INT-MOB-SAL-001: Mobile Order Creation Offline

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-001 |
| **Description** | Verify offline order creation on mobile app |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | Critical |

**Pre-conditions:**
- Sales rep in field with no connectivity

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create order offline | Mobile app |
| 2 | Data stored locally | Queue for sync |
| 3 | Take customer signature | Captured offline |
| 4 | Connect to network | Sync triggered |
| 5 | Order syncs to ERP | SO created |

**Test Data:**
```
Offline Orders: 5
Sync: When connected
Validation: Online
SO Created: After sync
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-002: Mobile Order with Real-Time Sync

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-002 |
| **Description** | Verify real-time order sync when online |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | Critical |

**Pre-conditions:**
- Sales rep has connectivity

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create order online | Mobile app |
| 2 | Immediate sync | Within seconds |
| 3 | ERP SO created | Auto |
| 4 | Customer sees order | Portal update |
| 5 | Inventory reserved | Real-time |

**Test Data:**
```
Connectivity: Online
Sync: Real-time
ERP SO: Created immediately
Reservation: Instant
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-003: Customer Data Sync to Mobile

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-003 |
| **Description** | Verify customer master data sync to mobile devices |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | High |

**Pre-conditions:**
- New customer added in ERP

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Add customer in ERP | New record |
| 2 | Sync to mobile | Download to device |
| 3 | Sales rep sees customer | In mobile app |
| 4 | View customer history | Past orders |
| 5 | Credit limit visible | Available credit |

**Test Data:**
```
New Customer: Added in ERP
Sync: To mobile devices
Visibility: Sales rep access
History: Available
Credit: Real-time
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-004: Product Catalog Sync to Mobile

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-004 |
| **Description** | Verify product data sync to mobile for offline viewing |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | High |

**Pre-conditions:**
- Product data updated in ERP

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Update product in ERP | Price/availability |
| 2 | Sync to mobile | Download updates |
| 3 | Sales rep sees updates | Latest information |
| 4 | Offline access | Cached data |
| 5 | Images and specs | Available offline |

**Test Data:**
```
Products: 500 SKUs
Sync: Daily or on-demand
Offline: Full catalog access
Update: Price changes
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-005: Mobile Stock Check

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-005 |
| **Description** | Verify real-time stock availability check from mobile |
| **Modules Involved** | Mobile Sales, Inventory |
| **Priority** | Critical |

**Pre-conditions:**
- Sales rep with customer
- Needs stock information

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Search product | Mobile app |
| 2 | Check stock | Real-time query |
| 3 | View availability | By warehouse |
| 4 | Check alternative products | If out of stock |
| 5 | Promise delivery date | Based on stock |

**Test Data:**
```
Product: SmartCare Wet Wipes
Main WH: 500 units
Gulshan WH: 200 units
Availability: Real-time
Delivery: Based on nearest
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-006: Mobile Customer Visit Logging

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-006 |
| **Description** | Verify customer visit tracking from mobile app |
| **Modules Involved** | Mobile Sales, CRM |
| **Priority** | Medium |

**Pre-conditions:**
- Sales rep visits customer

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check in at customer | GPS location |
| 2 | Record visit purpose | Notes |
| 3 | Capture order if any | Order taken |
| 4 | Check out | Time logged |
| 5 | Sync to ERP | Visit recorded |

**Test Data:**
```
Customer: Apex Supermarket
Check-in: 10:00 AM
Duration: 45 minutes
Order: BDT 50,000
Purpose: Regular visit
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-007: Mobile Route Planning

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-007 |
| **Description** | Verify optimized route for sales visits |
| **Modules Involved** | Mobile Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Multiple customers to visit

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Select customers to visit | 5 customers |
| 2 | Generate optimized route | Shortest path |
| 3 | View on map | Navigation |
| 4 | Follow route | Sequential visits |
| 5 | Track completion | All visited |

**Test Data:**
```
Customers: 5
Starting Point: Office
Optimized Route: Generated
Distance: Minimized
Time: Estimated
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-008: Mobile Photo Capture for Delivery Proof

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-008 |
| **Description** | Verify photo capture as proof of delivery |
| **Modules Involved** | Mobile Sales, Inventory |
| **Priority** | Medium |

**Pre-conditions:**
- Goods delivered
- Signature not possible

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Deliver goods | To customer |
| 2 | Capture photo | Goods at location |
| 3 | Record geolocation | GPS coordinates |
| 4 | Upload to ERP | Attached to DO |
| 5 | Delivery confirmed | With photo evidence |

**Test Data:**
```
Delivery: 50 units
Photo: Captured
GPS: 23.8103° N, 90.4125° E
Attachment: To DO
Status: Delivered with proof
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-009: Mobile Payment Collection

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-009 |
| **Description** | Verify payment collection recording on mobile |
| **Modules Involved** | Mobile Sales, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Customer makes cash/cheque payment

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record payment | Mobile app |
| 2 | Capture cheque image | If cheque |
| 3 | Issue receipt | From mobile |
| 4 | Sync to ERP | Payment recorded |
| 5 | Update AR | Customer balance |

**Test Data:**
```
Payment: BDT 50,000
Mode: Cheque
Cheque Image: Captured
Receipt: Generated
Sync: To ERP accounting
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-010: Mobile Sales Target Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-010 |
| **Description** | Verify sales rep target achievement on mobile dashboard |
| **Modules Involved** | Mobile Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Monthly target: BDT 500,000
- Current sales: BDT 300,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | View dashboard | Mobile app |
| 2 | Check target | BDT 500,000 |
| 3 | Check achievement | BDT 300,000 (60%) |
| 4 | Days remaining | 10 days |
| 5 | Required daily | BDT 20,000/day |

**Test Data:**
```
Target: BDT 500,000
Achieved: BDT 300,000
Remaining: BDT 200,000
Days Left: 10
Daily Required: BDT 20,000
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-011: Mobile App Data Conflict Resolution

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-011 |
| **Description** | Verify conflict resolution when offline order conflicts with stock |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | High |

**Pre-conditions:**
- Order created offline
- Stock depleted before sync

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Offline order created | For 100 units |
| 2 | Stock depleted | By other orders |
| 3 | Sync attempted | Conflict detected |
| 4 | Alert sales rep | Insufficient stock |
| 5 | Resolution options | Partial/adjust/cancel |

**Test Data:**
```
Offline Order: 100 units
Current Stock: 50 units
Conflict: Detected on sync
Resolution: Partial order
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-012: Mobile Customer Signature Capture

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-012 |
| **Description** | Verify digital signature capture on mobile device |
| **Modules Involved** | Mobile Sales |
| **Priority** | High |

**Pre-conditions:**
- Order placed
- Customer approval needed

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Present order summary | On tablet/mobile |
| 2 | Customer reviews | Items and prices |
| 3 | Capture signature | Digital sign |
| 4 | Attach to order | In ERP |
| 5 | Confirm order | Final submission |

**Test Data:**
```
Order Value: BDT 100,000
Signature: Captured
Attachment: To SO
Confirmation: Binding
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-013: Mobile Sales History Access

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-013 |
| **Description** | Verify customer sales history access on mobile |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | Medium |

**Pre-conditions:**
- Customer has order history

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Select customer | From list |
| 2 | View history | Past 12 months |
| 3 | Check order patterns | Frequency, products |
| 4 | Check payment history | On-time/delayed |
| 5 | Recommend products | Based on history |

**Test Data:**
```
Customer: Metro Stores
History: 24 orders
Avg Order: BDT 50,000
Frequent Product: Wet Wipes
Payment: Always on time
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-014: Mobile Push Notifications

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-014 |
| **Description** | Verify push notifications for new orders/approvals |
| **Modules Involved** | Mobile Sales |
| **Priority** | Low |

**Pre-conditions:**
- Order requires approval
- Sales rep waiting

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Order submitted | For approval |
| 2 | Manager approves | In ERP |
| 3 | Push notification | Sent to mobile |
| 4 | Sales rep notified | Instantly |
| 5 | Proceed with delivery | Order confirmed |

**Test Data:**
```
Order: BDT 200,000
Status: Pending approval
Approval: Granted
Notification: Push alert
Action: Delivery scheduled
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-015: Mobile Device Security

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-015 |
| **Description** | Verify mobile app security and authentication |
| **Modules Involved** | Mobile Sales |
| **Priority** | Critical |

**Pre-conditions:**
- Sales rep device

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | App login | Username/password |
| 2 | Biometric option | Fingerprint/Face ID |
| 3 | Session timeout | Auto-logout |
| 4 | Data encryption | Local storage |
| 5 | Remote wipe | If device lost |

**Test Data:**
```
Authentication: Multi-factor
Timeout: 15 minutes
Encryption: AES-256
Remote Wipe: Enabled
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-016: Mobile Competitor Activity Logging

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-016 |
| **Description** | Verify competitor price/activity recording |
| **Modules Involved** | Mobile Sales |
| **Priority** | Low |

**Pre-conditions:**
- Sales rep observes competitor activity

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Log competitor price | Photo or manual |
| 2 | Record promotion details | Discounts, offers |
| 3 | Capture shelf photo | If applicable |
| 4 | Sync to ERP | Marketing notified |
| 5 | Analytics | Competitor tracking |

**Test Data:**
```
Competitor: Brand X
Price: BDT 80 (vs our BDT 85)
Promotion: Buy 2 Get 1
Action: Price review triggered
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-017: Mobile Survey/Feedback Collection

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-017 |
| **Description** | Verify customer feedback collection via mobile |
| **Modules Involved** | Mobile Sales |
| **Priority** | Low |

**Pre-conditions:**
- Customer feedback form configured

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Open feedback form | Mobile app |
| 2 | Customer rates service | 1-5 stars |
| 3 | Enter comments | Optional |
| 4 | Submit feedback | Sync to ERP |
| 5 | Report generation | Satisfaction trends |

**Test Data:**
```
Rating: 4.5/5
Feedback: "Good service"
Sync: To CRM
Analysis: Monthly report
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-018: Multi-Device Sync for Same User

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-018 |
| **Description** | Verify sync when same user uses multiple devices |
| **Modules Involved** | Mobile Sales, Backend |
| **Priority** | Medium |

**Pre-conditions:**
- User has tablet and phone

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Create order on tablet | Offline |
| 2 | Switch to phone | Log in |
| 3 | Sync status | Shows pending order |
| 4 | Complete on phone | Sync order |
| 5 | Both devices updated | Consistent state |

**Test Data:**
```
Device 1: Tablet (offline order)
Device 2: Phone (sync)
User: Same credentials
State: Synchronized
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-019: Mobile App Version Compatibility

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-019 |
| **Description** | Verify backward compatibility with older app versions |
| **Modules Involved** | Mobile Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Users on different app versions

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Check app version | Update if needed |
| 2 | Force update | For critical features |
| 3 | Grace period | For non-critical |
| 4 | Sync compatibility | Works across versions |
| 5 | Deprecation notice | For old versions |

**Test Data:**
```
Latest Version: 2.5
Minimum Supported: 2.0
Force Update: Critical security
Grace Period: 30 days
```

**Status:** Not Executed

---

### Scenario INT-MOB-SAL-020: Mobile Sales Performance Dashboard

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-MOB-SAL-020 |
| **Description** | Verify individual and team performance metrics on mobile |
| **Modules Involved** | Mobile Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Month-end reporting

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | View performance | Dashboard |
| 2 | My sales | BDT 450,000 |
| 3 | Team ranking | 3rd out of 10 |
| 4 | Target achievement | 90% |
| 5 | Commission earned | BDT 9,000 |

**Test Data:**
```
Personal Sales: BDT 450,000
Target: BDT 500,000
Achievement: 90%
Team Rank: 3/10
Commission: BDT 9,000
```

**Status:** Not Executed

---

## 14. VAT COMPLIANCE INTEGRATION (20 SCENARIOS)

---

### Scenario INT-VAT-001: Mushak 6.3 Generation from Sales Invoice

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-001 |
| **Description** | Verify Mushak 6.3 (VAT Invoice) auto-generation from sales invoice |
| **Modules Involved** | VAT, Sales, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Sales invoice posted: BDT 100,000 + VAT BDT 15,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Post sales invoice | VAT applicable |
| 2 | Auto-generate Mushak 6.3 | VAT document |
| 3 | Include required fields | Seller info, buyer info, VAT amount |
| 4 | Assign document number | Sequential |
| 5 | Print/Email | To customer |

**Test Data:**
```
Invoice: BDT 115,000 (incl. VAT)
VAT Amount: BDT 15,000
Mushak 6.3: Auto-generated
Format: NBR compliant
```

**Status:** Not Executed

---

### Scenario INT-VAT-002: Mushak 6.2 Generation from Purchase

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-002 |
| **Description** | Verify Mushak 6.2 (Purchase Input VAT) recording |
| **Modules Involved** | VAT, Purchase, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Vendor bill posted: BDT 100,000 + VAT BDT 15,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Post vendor bill | With VAT |
| 2 | Record Mushak 6.2 | Input VAT document |
| 3 | Capture vendor BIN | Business identification |
| 4 | Calculate input VAT | BDT 15,000 |
| 5 | Available for credit | In VAT return |

**Test Data:**
```
Purchase: BDT 100,000
VAT: BDT 15,000
Mushak 6.2: Recorded
Input VAT: Available for credit
```

**Status:** Not Executed

---

### Scenario INT-VAT-003: Mushak 9.1 VAT Return Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-003 |
| **Description** | Verify monthly VAT return (Mushak 9.1) auto-generation |
| **Modules Involved** | VAT, Accounting |
| **Priority** | Critical |

**Pre-conditions:**
- Month-end closed
- All transactions posted

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Run VAT report | For period |
| 2 | Aggregate output VAT | From sales |
| 3 | Aggregate input VAT | From purchases |
| 4 | Calculate net VAT | Output - Input |
| 5 | Generate Mushak 9.1 | Ready for submission |

**Test Data:**
```
Output VAT: BDT 500,000
Input VAT: BDT 300,000
Net VAT Payable: BDT 200,000
Mushak 9.1: Generated
```

**Status:** Not Executed

---

### Scenario INT-VAT-004: Mushak 6.1 (Turnover) Generation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-004 |
| **Description** | Verify turnover declaration (Mushak 6.1) for exempt supplies |
| **Modules Involved** | VAT, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Zero-rated or exempt sales

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify exempt sales | From system |
| 2 | Calculate turnover | Total exempt amount |
| 3 | Generate Mushak 6.1 | Turnover declaration |
| 4 | No VAT charged | But reported |
| 5 | Submit to NBR | Monthly |

**Test Data:**
```
Exempt Sales: BDT 1,000,000
VAT Rate: 0%
Mushak 6.1: Generated
Purpose: Turnover reporting
```

**Status:** Not Executed

---

### Scenario INT-VAT-005: Mushak 4.3 (Input VAT Credit) Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-005 |
| **Description** | Verify input VAT credit eligibility calculation |
| **Modules Involved** | VAT, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Multiple purchases with VAT
- Some with compliant invoices

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Review purchase invoices | Check compliance |
| 2 | Identify eligible input VAT | With Mushak 6.2 |
| 3 | Calculate credit amount | Sum of eligible |
| 4 | Exclude non-compliant | Without proper docs |
| 5 | Report eligible amount | In Mushak 9.1 |

**Test Data:**
```
Total Input VAT: BDT 400,000
Eligible: BDT 350,000 (with docs)
Non-compliant: BDT 50,000
Credit Claimed: BDT 350,000
```

**Status:** Not Executed

---

### Scenario INT-VAT-006: Mushak 6.5 (Credit Note) for Sales Return

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-006 |
| **Description** | Verify VAT credit note generation for sales return |
| **Modules Involved** | VAT, Sales |
| **Priority** | High |

**Pre-conditions:**
- Sales return processed
- Original VAT invoice exists

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Process sales return | Goods received |
| 2 | Create credit note | VAT adjustment |
| 3 | Generate Mushak 6.5 | VAT credit note |
| 4 | Link to original | Mushak 6.3 |
| 5 | Reduce output VAT | For the period |

**Test Data:**
```
Original Invoice: BDT 115,000
Return: BDT 23,000
VAT Credit: BDT 3,000
Mushak 6.5: Generated
Adjustment: Output VAT reduced
```

**Status:** Not Executed

---

### Scenario INT-VAT-007: Mushak 6.6 (Debit Note) for Purchase Return

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-007 |
| **Description** | Verify VAT debit note for purchase return |
| **Modules Involved** | VAT, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Purchase return processed
- Original VAT invoice exists

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Process purchase return | Goods sent back |
| 2 | Create debit note | VAT adjustment |
| 3 | Generate Mushak 6.6 | VAT debit note |
| 4 | Link to original | Mushak 6.2 |
| 5 | Reduce input VAT | For the period |

**Test Data:**
```
Original Bill: BDT 115,000
Return: BDT 23,000
VAT Debit: BDT 3,000
Mushak 6.6: Generated
Adjustment: Input VAT reduced
```

**Status:** Not Executed

---

### Scenario INT-VAT-008: VAT Rate Change Handling

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-008 |
| **Description** | Verify system handles VAT rate changes correctly |
| **Modules Involved** | VAT, Sales, Purchase |
| **Priority** | Critical |

**Pre-conditions:**
- VAT rate changed from 15% to 15% (or new rate)
- Effective date defined

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Update VAT rate | In system |
| 2 | Effective date | Configured |
| 3 | Old invoices | Use old rate |
| 4 | New invoices | Use new rate |
| 5 | Mixed period | Both rates tracked |

**Test Data:**
```
Old Rate: 15%
New Rate: 15%
Effective: 2026-07-01
Transition: Smooth
Reporting: Separate tracking
```

**Status:** Not Executed

---

### Scenario INT-VAT-009: HS Code Mapping for Products

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-009 |
| **Description** | Verify HS code mapping for accurate VAT classification |
| **Modules Involved** | VAT, Inventory |
| **Priority** | High |

**Pre-conditions:**
- Products have HS codes

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Map HS codes | To products |
| 2 | Determine VAT rate | Based on HS code |
| 3 | Import duty rate | Linked to HS code |
| 4 | SD rate | If applicable |
| 5 | Reporting | HS code on returns |

**Test Data:**
```
Product: Wet Wipes
HS Code: 3307.90
VAT: 15%
SD: 20%
CD: 25%
```

**Status:** Not Executed

---

### Scenario INT-VAT-010: VAT on Import (Customs VAT)

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-010 |
| **Description** | Verify import VAT calculation and input credit |
| **Modules Involved** | VAT, Landing Cost |
| **Priority** | Critical |

**Pre-conditions:**
- Import shipment received
- Customs VAT paid

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate CIF value | Base for VAT |
| 2 | Add customs duty | To taxable value |
| 3 | Calculate VAT | 15% on total |
| 4 | Record as input VAT | Mushak 6.2 |
| 5 | Claim credit | In Mushak 9.1 |

**Test Data:**
```
CIF: BDT 5,500,000
CD 25%: BDT 1,375,000
VAT Base: BDT 6,875,000
VAT 15%: BDT 1,031,250
Input VAT: Claimable
```

**Status:** Not Executed

---

### Scenario INT-VAT-011: Advance VAT (AT) Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-011 |
| **Description** | Verify Advance Trade VAT (AT) tracking and adjustment |
| **Modules Involved** | VAT, Accounting |
| **Priority** | High |

**Pre-conditions:**
- AT paid on imports: BDT 100,000

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Record AT payment | On import |
| 2 | Track AT balance | Separate account |
| 3 | Monthly adjustment | Against output VAT |
| 4 | Reduce VAT payable | By AT amount |
| 5 | Report remaining AT | Carry forward |

**Test Data:**
```
AT Paid: BDT 100,000
Output VAT: BDT 200,000
AT Adjustment: BDT 100,000
Net VAT Payable: BDT 100,000
Remaining AT: BDT 0
```

**Status:** Not Executed

---

### Scenario INT-VAT-012: Reverse VAT Mechanism

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-012 |
| **Description** | Verify reverse VAT for specified goods/services |
| **Modules Involved** | VAT, Purchase |
| **Priority** | High |

**Pre-conditions:**
- Purchase of goods under reverse VAT

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Identify reverse VAT items | Based on category |
| 2 | Purchase without VAT | From vendor |
| 3 | Self-assess VAT | Buyer calculates |
| 4 | Record input VAT | Claimable |
| 5 | Record output VAT | Payable |
| 6 | Net effect | Zero if rates same |

**Test Data:**
```
Purchase: BDT 100,000
Reverse VAT: 15%
Input VAT: BDT 15,000
Output VAT: BDT 15,000
Net: Zero (if same period)
```

**Status:** Not Executed

---

### Scenario INT-VAT-013: VAT Registration Number Validation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-013 |
| **Description** | Verify BIN (Business Identification Number) validation |
| **Modules Involved** | VAT, Sales, Purchase |
| **Priority** | High |

**Pre-conditions:**
- New customer/vendor added

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Enter BIN | 13-digit number |
| 2 | Validate format | Correct format |
| 3 | Check NBR database | If integrated |
| 4 | Verify active status | Not cancelled |
| 5 | Alert if invalid | Cannot create invoice |

**Test Data:**
```
BIN: 1234567890123
Format: Valid
Status: Active
Validation: At transaction
```

**Status:** Not Executed

---

### Scenario INT-VAT-014: Zero-Rated Export VAT

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-014 |
| **Description** | Verify zero-rated VAT treatment for exports |
| **Modules Involved** | VAT, Sales |
| **Priority** | High |

**Pre-conditions:**
- Export sale to foreign customer

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Classify as export | Zero-rated |
| 2 | Invoice at 0% VAT | No VAT charged |
| 3 | Record in Mushak 6.1 | Turnover only |
| 4 | Export documents | Bill of Export |
| 5 | Input VAT on exports | Claimable as refund |

**Test Data:**
```
Export Value: USD 10,000
VAT Rate: 0%
Mushak: 6.1 (exempt)
Input VAT: Refundable
```

**Status:** Not Executed

---

### Scenario INT-VAT-015: VAT Exempt Supplies Tracking

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-015 |
| **Description** | Verify tracking of VAT exempt supplies |
| **Modules Involved** | VAT, Sales |
| **Priority** | Medium |

**Pre-conditions:**
- Product category exempt from VAT

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Sell exempt product | No VAT charged |
| 2 | Record turnover | For Mushak 6.1 |
| 3 | No output VAT | Reported |
| 4 | Input VAT proportion | May need apportionment |
| 5 | Separate reporting | Exempt vs taxable |

**Test Data:**
```
Product: Essential goods
VAT: Exempt
Turnover: BDT 1,000,000
Reporting: Mushak 6.1
Apportionment: Input VAT
```

**Status:** Not Executed

---

### Scenario INT-VAT-016: VAT Reconciliation Report

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-016 |
| **Description** | Verify VAT GL reconciliation with returns |
| **Modules Involved** | VAT, Accounting |
| **Priority** | High |

**Pre-conditions:**
- Month-end closing

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Extract GL balances | VAT accounts |
| 2 | Compare to VAT return | Mushak 9.1 |
| 3 | Output VAT match | Should equal |
| 4 | Input VAT match | Should equal |
| 5 | Investigate variances | If any |

**Test Data:**
```
GL Output VAT: BDT 500,000
Return Output VAT: BDT 500,000
GL Input VAT: BDT 300,000
Return Input VAT: BDT 300,000
Variance: Zero
```

**Status:** Not Executed

---

### Scenario INT-VAT-017: Late Payment Interest Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-017 |
| **Description** | Verify interest calculation for late VAT payment |
| **Modules Involved** | VAT |
| **Priority** | Medium |

**Pre-conditions:**
- VAT payment delayed
- Interest rate defined

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate days late | From due date |
| 2 | Apply interest rate | As per NBR |
| 3 | Calculate interest | On VAT amount |
| 4 | Add to payment | Total amount |
| 5 | Record expense | Interest expense |

**Test Data:**
```
VAT Due: BDT 100,000
Due Date: 15th
Paid: 25th (10 days late)
Interest Rate: 0.05% per day
Interest: BDT 500
```

**Status:** Not Executed

---

### Scenario INT-VAT-018: VAT Audit Trail

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-018 |
| **Description** | Verify complete audit trail for VAT transactions |
| **Modules Involved** | VAT |
| **Priority** | High |

**Pre-conditions:**
- Multiple VAT transactions
- Audit required

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Extract VAT transactions | By period |
| 2 | Trace from source | Invoice to return |
| 3 | Document linkage | Mushak references |
| 4 | Modification history | Changes logged |
| 5 | Export for auditor | Complete trail |

**Test Data:**
```
Transactions: 1000
Period: Monthly
Linkage: Complete
Audit: Ready
```

**Status:** Not Executed

---

### Scenario INT-VAT-019: NBR Online Portal Upload

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-019 |
| **Description** | Verify data export for NBR online portal upload |
| **Modules Involved** | VAT |
| **Priority** | Critical |

**Pre-conditions:**
- VAT return ready
- NBR format defined

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Generate return | Mushak 9.1 |
| 2 | Export to format | CSV/XML for NBR |
| 3 | Validate format | NBR compliant |
| 4 | Upload to portal | Online submission |
| 5 | Confirmation | Receipt number |

**Test Data:**
```
Format: NBR specified
Export: CSV/XML
Upload: Successful
Confirmation: Receipt generated
```

**Status:** Not Executed

---

### Scenario INT-VAT-020: VAT Penalty Calculation

| Attribute | Value |
|-----------|-------|
| **Scenario ID** | INT-VAT-020 |
| **Description** | Verify penalty calculation for non-compliance |
| **Modules Involved** | VAT |
| **Priority** | Medium |

**Pre-conditions:**
- Return filed late
- Payment late

**Test Steps:**

| Step | Action | Expected Result |
|------|--------|-----------------|
| 1 | Calculate late filing penalty | Per day |
| 2 | Calculate late payment penalty | Per day |
| 3 | Calculate interest | On VAT amount |
| 4 | Total liability | Tax + penalties |
| 5 | Provision | In accounts |

**Test Data:**
```
VAT: BDT 100,000
Filing Delay: 5 days
Payment Delay: 10 days
Penalty: BDT 25,000
Interest: BDT 500
Total: BDT 125,500
```

**Status:** Not Executed

---

## 15. INTEGRATION TEST DATA REQUIREMENTS

### 15.1 Master Data Requirements

| Data Category | Volume | Key Attributes |
|---------------|--------|----------------|
| **Customers** | 100+ | Name, BIN, Credit Limit, Territory, Price List |
| **Vendors** | 50+ | Name, BIN, Payment Terms, Currency |
| **Products** | 500+ | SKU, HS Code, Cost, Price, Tax Category, Tracking |
| **Warehouses** | 3 | Main, Gulshan, Chittagong |
| **Chart of Accounts** | 200+ | Account codes, Types, Parent-child relationships |
| **Employees** | 70+ | Name, Department, Salary, Tax Slab |
| **Banks** | 5+ | Name, Account Numbers, Branches |

### 15.2 Transactional Data Requirements

| Transaction Type | Volume | Time Period |
|-----------------|--------|-------------|
| **Sales Orders** | 1,000+ | Last 12 months |
| **Purchase Orders** | 500+ | Last 12 months |
| **LCs** | 100+ | Various stages |
| **Receipts** | 2,000+ | Last 12 months |
| **Deliveries** | 3,000+ | Last 12 months |
| **Invoices** | 4,000+ | Last 12 months |
| **Payments** | 3,000+ | Last 12 months |
| **Journal Entries** | 10,000+ | Last 12 months |
| **Payroll Records** | 840+ | 12 months × 70 employees |

### 15.3 Test Data Scenarios by Category

#### Sales Test Data
```
- Multi-currency sales (USD, EUR)
- Credit control scenarios (limit, override, blocking)
- Return scenarios (full, partial, with/without invoice)
- Multi-warehouse fulfillment
- Discount scenarios (trade, cash, promotional)
```

#### Purchase Test Data
```
- Import purchases (LC-based)
- Local purchases
- Consignment stock
- Drop shipments
- Return to vendor scenarios
```

#### Inventory Test Data
```
- Products with lot/serial tracking
- Products with expiry dates
- Multi-UOM products
- Kit/BOM products
- Standard, FIFO, Average costing products
```

#### Accounting Test Data
```
- Multi-currency transactions
- Exchange rate differences
- Inter-company transactions
- Accruals and prepayments
- Fixed asset transactions
```

### 15.4 Data Privacy and Security

| Requirement | Implementation |
|-------------|----------------|
| **Anonymization** | Customer/vendor names anonymized |
| **Data Masking** | Bank accounts, BIN numbers masked |
| **Access Control** | Test data access restricted to QA team |
| **Retention** | Test data purged after project completion |
| **Encryption** | Sensitive data encrypted at rest |

---

## 16. ENVIRONMENT SETUP FOR INTEGRATION TESTING

### 16.1 Test Environment Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    INTEGRATION TEST ENVIRONMENT                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                        TEST SERVERS                              │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │   │
│  │  │   Odoo App   │  │   PostgreSQL │  │    Redis     │          │   │
│  │  │   Server     │  │   Database   │  │    Cache     │          │   │
│  │  │              │  │              │  │              │          │   │
│  │  │  Ubuntu      │  │  PostgreSQL  │  │   Redis      │          │   │
│  │  │  24.04 LTS   │  │  15          │  │   Latest     │          │   │
│  │  │  8 GB RAM    │  │  4 GB RAM    │  │   2 GB RAM   │          │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                     CLIENT MACHINES                              │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │   │
│  │  │  QA Workst-  │  │   Browser    │  │   Mobile     │          │   │
│  │  │    ation     │  │   Testing    │  │   Devices    │          │   │
│  │  │  (Windows)   │  │  (Chrome,    │  │  (Android/   │          │   │
│  │  │              │  │   Firefox)   │  │    iOS)      │          │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 16.2 Environment Specifications

| Component | Specification | Quantity |
|-----------|--------------|----------|
| **Application Server** | 4 vCPU, 8GB RAM, 100GB SSD | 1 |
| **Database Server** | 4 vCPU, 8GB RAM, 200GB SSD | 1 |
| **Cache Server** | 2 vCPU, 4GB RAM, 20GB SSD | 1 |
| **QA Workstations** | 2 vCPU, 4GB RAM | 3 |

### 16.3 Software Configuration

| Software | Version | Configuration |
|----------|---------|---------------|
| **Odoo** | 19.0 CE | All custom modules installed |
| **PostgreSQL** | 15 | Test database: `sd_erp_test` |
| **Python** | 3.11+ | Virtual environment |
| **Node.js** | 18.x | For frontend builds |
| **Redis** | Latest | Session store, cache |
| **Nginx** | Latest | Reverse proxy |

### 16.4 Test Data Reset Procedure

```bash
# Database Reset Script
#!/bin/bash
echo "Resetting test database..."

# Drop and recreate database
dropdb sd_erp_test
createdb sd_erp_test -O odoo

# Restore base test data
psql sd_erp_test < /backup/sd_erp_test_base.sql

# Run Odoo with test data
./odoo-bin -d sd_erp_test -i base --stop-after-init

echo "Test database reset complete"
```

### 16.5 Environment Access

| Role | Access Level | Credentials |
|------|-------------|-------------|
| **QA Lead** | Full admin | qa-lead@test.local |
| **QA Engineer** | Test execution | qa-eng@test.local |
| **Developer** | Read-only | dev@test.local |
| **Business Analyst** | UAT access | ba@test.local |

---

## 17. DEFECT REPORTING FOR INTEGRATION ISSUES

### 17.1 Integration Defect Severity Classification

| Severity | Definition | Examples | Response Time |
|----------|-----------|----------|---------------|
| **Critical** | Complete flow broken, data corruption, financial impact | COGS not posting, VAT calculation wrong, duplicate payments | 4 hours |
| **High** | Major feature impaired, workaround difficult | Credit control not working, stock reservation failed | 24 hours |
| **Medium** | Feature impaired, workaround exists | Report formatting issue, slow performance | 72 hours |
| **Low** | Cosmetic, minor inconvenience | UI alignment, label typo | Next release |

### 17.2 Integration Defect Report Template

```markdown
## INTEGRATION DEFECT REPORT

**Defect ID:** INT-BUG-001
**Title:** [Brief description]
**Severity:** [Critical/High/Medium/Low]
**Priority:** [P1/P2/P3/P4]
**Integration Area:** [e.g., LC-Purchase-Inventory]
**Reporter:** [Name]
**Date:** [YYYY-MM-DD]

### Environment
- **Server:** staging.smartdistributionbd.com
- **Database:** staging_db
- **Browser:** Chrome 120
- **Module Versions:** [List relevant modules]

### Pre-conditions
[What needs to be set up before reproducing]

### Steps to Reproduce
1. [Step 1]
2. [Step 2]
3. [Step 3]
...

### Expected Result
[What should happen]

### Actual Result
[What actually happened]

### Data Impact
- [ ] No data impact
- [ ] Data inconsistency (explain)
- [ ] Financial impact (amount)

### Screenshots
[Attach screenshots]

### Logs
```
[Relevant log entries]
```

### Related Scenarios
- [List affected test scenarios from TEST-003]

### Root Cause Analysis (for developers)
[To be filled by dev team]

### Fix Verification
[To be filled by QA]
```

### 17.3 Integration Issue Tracking Workflow

```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│  NEW    │───►│ASSIGNED │───►│  FIXED  │───►│  VERIFY │───►│ CLOSED  │
│(Reported)│   │(To Dev) │    │(By Dev) │    │(By QA)  │    │(Verified)│
└─────────┘    └─────────┘    └─────────┘    └────┬────┘    └─────────┘
     │                                              │
     │              ┌─────────┐                     │
     └─────────────►│DEFERRED │◄────────────────────┘
                    │(Fix in  │    (Cannot reproduce)
                    │ release)│
                    └─────────┘
```

### 17.4 Common Integration Issue Categories

| Category | Description | Detection Method |
|----------|-------------|------------------|
| **Data Flow** | Data not flowing between modules | End-to-end testing |
| **Transaction Integrity** | Partial commit, orphaned records | Database validation |
| **Timing** | Race conditions, sync delays | Concurrent testing |
| **Mapping** | Field mapping errors | Data comparison |
| **Calculation** | Formula errors, rounding issues | Calculation verification |
| **State Management** | Incorrect workflow states | State transition testing |

### 17.5 Integration Test Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Test Case Pass Rate** | ≥ 95% | Passed / Total |
| **Integration Defect Density** | < 2 per 1000 LOC | Defects / Code size |
| **Critical Defects** | 0 open at release | Count |
| **Test Coverage** | ≥ 90% critical paths | Paths tested / Total |
| **Mean Time to Detect** | < 4 hours | Time to find defect |
| **Mean Time to Repair** | < 24 hours (Critical) | Fix + verify time |

### 17.6 Integration Regression Testing

| Trigger | Regression Scope |
|---------|-----------------|
| **Module Update** | All integration points with updated module |
| **Database Schema Change** | Full integration test suite |
| **API Change** | All consuming modules |
| **Configuration Change** | Related integration scenarios |
| **Patch/Fix** | Affected scenarios + smoke test |

---

## APPENDIX A: SCENARIO COUNT SUMMARY

| Section | Scenarios | Priority Distribution |
|---------|-----------|----------------------|
| Sales to Inventory | 40 | Critical: 12, High: 18, Medium: 10 |
| Purchase to Inventory | 40 | Critical: 10, High: 20, Medium: 10 |
| LC to Purchase to Inventory | 50 | Critical: 15, High: 25, Medium: 10 |
| Landing Cost to Purchase to Inventory to Accounting | 50 | Critical: 18, High: 22, Medium: 10 |
| Inventory to Accounting | 30 | Critical: 12, High: 12, Medium: 6 |
| Manufacturing to Purchase to Inventory | 40 | Critical: 10, High: 18, Medium: 12 |
| Sales to Accounting | 30 | Critical: 12, High: 12, Medium: 6 |
| Purchase to Accounting | 30 | Critical: 10, High: 14, Medium: 6 |
| HR to Accounting | 20 | Critical: 6, High: 10, Medium: 4 |
| E-commerce to Sales to Inventory | 30 | Critical: 10, High: 14, Medium: 6 |
| Mobile Sales to Backend | 20 | Critical: 6, High: 10, Medium: 4 |
| VAT Compliance Integration | 20 | Critical: 12, High: 8, Medium: 0 |
| **TOTAL** | **400** | **Critical: 143, High: 183, Medium: 74** |

---

## APPENDIX B: EXECUTION SCHEDULE

| Phase | Week | Focus Area | Scenarios | Target |
|-------|------|-----------|-----------|--------|
| 1 | 1-2 | Core Business (Sales-Inventory-Purchase) | 80 | 100% |
| 2 | 3-4 | Import Operations (LC-Landing Cost) | 100 | 100% |
| 3 | 5-6 | Accounting Integration | 80 | 100% |
| 4 | 7 | Manufacturing & HR | 60 | 100% |
| 5 | 8 | E-commerce & Mobile | 50 | 100% |
| 6 | 9 | VAT & Compliance | 20 | 100% |
| 7 | 10 | Regression & Final | 10 | 100% |

---

## APPENDIX C: ROLES AND RESPONSIBILITIES

| Role | Responsibility |
|------|----------------|
| **QA Lead** | Overall test planning, defect triage, reporting |
| **Integration Test Specialist** | Scenario execution, defect reporting |
| **Business Analyst** | Business scenario validation, UAT support |
| **Technical Lead** | Technical issue resolution, environment support |
| **Developer** | Defect fixing, test support |
| **VAT Consultant** | VAT compliance scenario validation |

---

## DOCUMENT CONTROL

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | QA Lead | Initial release with 400 integration scenarios |

---

**End of Document - TEST-003 Integration Test Scenarios**
