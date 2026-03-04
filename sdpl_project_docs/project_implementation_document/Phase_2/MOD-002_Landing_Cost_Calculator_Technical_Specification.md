# LANDING COST CALCULATOR MODULE - TECHNICAL SPECIFICATION
## Smart Distribution ERP Implementation
### MOD-002 | Phase 2: Module Technical Specifications

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | MOD-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 03, 2026 |
| Priority | Critical ⭐⭐⭐⭐⭐ |
| Review Cycle | 3-Phase Review (Technical, Functional, Security) |
| Estimated Implementation Effort | 320 Person-Hours |

---

## TABLE OF CONTENTS

1. [Module Overview](#1-module-overview)
2. [Functional Specifications](#2-functional-specifications)
3. [Calculation Algorithms](#3-calculation-algorithms)
4. [Data Models (Complete)](#4-data-models-complete)
5. [Views and User Interface](#5-views-and-user-interface)
6. [Reports](#6-reports)
7. [Integration Points](#7-integration-points)
8. [HS Code Master Data Management](#8-hs-code-master-data-management)
9. [Testing Requirements](#9-testing-requirements)
10. [Performance Considerations](#10-performance-considerations)
11. [Implementation Guidelines](#11-implementation-guidelines)
12. [Appendices](#12-appendices)

---

## 1. MODULE OVERVIEW

### 1.1 Business Requirements Summary

The Landing Cost Calculator Module is a mission-critical component of the Smart Distribution ERP system designed to accurately compute the total landed cost of imported goods based on Bangladesh customs regulations and international trade practices. This module addresses the current 70% accuracy limitation in landed cost calculations, targeting 95%+ accuracy to support accurate pricing decisions and margin analysis.

**Business Context:**
Smart Distribution (Pvt.) Ltd operates as an FMCG import and distribution company, importing goods from multiple countries (Cyprus, Turkey, Malaysia, Indonesia, China) through Letter of Credit (LC) arrangements. The company faces significant challenges in accurately calculating the true cost of imported products due to the complexity of Bangladesh customs duties, exchange rate fluctuations, and multiple cost components.

**Current State Challenges:**
- Manual Excel-based calculations with 70% accuracy
- Inability to track multiple exchange rates (LC opening, B/L, customs clearance, settlement)
- No systematic allocation of common costs (freight, insurance) across product lines
- Missing integration between LC costs and product costing
- Delayed visibility into true product costs affecting pricing decisions
- Compliance risks due to incorrect duty calculations

**Target State Benefits:**
- 95%+ accuracy in landed cost calculations through automated, auditable processes
- Real-time visibility into product costs at each stage (CIF, Assessable Value, Landed Cost)
- Automated allocation of freight, insurance, and other common charges
- Integration with LC module for automatic bank charge capture
- Automated journal entries for duty payments and cost capitalization
- Historical tracking of cost components for variance analysis

### 1.2 Landing Cost Calculation Methodology

The module implements a sequential, cascading calculation methodology aligned with Bangladesh Customs requirements:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    LANDING COST CALCULATION METHODOLOGY                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  STAGE 1: FOREIGN VALUE (USD/EUR/Foreign Currency)                          │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                  │
│  │ FOB Value    │───>│ Add Freight  │───>│ Add Insurance│                  │
│  └──────────────┘    └──────────────┘    └──────────────┘                  │
│          │                   │                    │                        │
│          └───────────────────┴────────────────────┘                        │
│                              │                                             │
│                              ▼                                             │
│                    ┌──────────────────┐                                    │
│                    │ CIF Value (USD)  │                                    │
│                    └────────┬─────────┘                                    │
│                             │                                             │
│                             ▼                                             │
│              ┌──────────────────────────────┐                             │
│              │ × Exchange Rate              │                             │
│              └──────────────┬───────────────┘                             │
│                             │                                             │
│  STAGE 2: ASSESSABLE VALUE (BDT)                                           │
│                             ▼                                             │
│              ┌──────────────────────────────┐                             │
│              │ Assessable Value (BDT)       │                             │
│              └──────────────┬───────────────┘                             │
│                             │                                             │
│  STAGE 3: CUSTOMS DUTIES (Sequential Calculation)                          │
│                             ▼                                             │
│              ┌──────────────────────────────┐                             │
│              │ CD = AV × CD%                │                             │
│              │ RD = AV × RD%                │                             │
│              │ SD = (AV+CD+RD) × SD%        │                             │
│              │ VAT = (AV+CD+RD+SD) × 15%    │                             │
│              │ AIT = AV × AIT%              │                             │
│              │ ATV = Total × ATV%           │                             │
│              └──────────────┬───────────────┘                             │
│                             │                                             │
│  STAGE 4: LOCAL CHARGES                                                    │
│                             ▼                                             │
│              ┌──────────────────────────────┐                             │
│              │ Port Handling Charges        │                             │
│              │ C&F Agent Fees               │                             │
│              │ Customs Clearance            │                             │
│              │ Documentation                │                             │
│              │ Container/Demurrage          │                             │
│              └──────────────┬───────────────┘                             │
│                             │                                             │
│  STAGE 5: LC & BANKING CHARGES                                             │
│                             ▼                                             │
│              ┌──────────────────────────────┐                             │
│              │ LC Opening Charges           │                             │
│              │ LC Amendment Charges         │                             │
│              │ Acceptance Charges           │                             │
│              │ Bank Commission              │                             │
│              │ SWIFT Charges                │                             │
│              └──────────────┬───────────────┘                             │
│                             │                                             │
│                             ▼                                             │
│  STAGE 6: FINAL LANDED COST                                                │
│              ┌──────────────────────────────┐                             │
│              │ TOTAL LANDED COST (BDT)      │                             │
│              └──────────────────────────────┘                             │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Success Criteria

The Landing Cost Calculator Module will be considered successfully implemented when the following criteria are met:

| Success Criteria | Target | Measurement Method |
|-----------------|--------|-------------------|
| Calculation Accuracy | 95%+ | Comparison with manual calculations by external auditors |
| Processing Time | < 5 minutes per LC | Time from LC selection to landed cost posting |
| Cost Allocation Accuracy | 100% | Sum of allocated costs equals total cost |
| Exchange Rate Handling | 4 rates per LC | LC opening, B/L, Customs, Settlement rates |
| Duty Calculation Compliance | 100% | Validation against Bangladesh Customs regulations |
| Integration Completeness | 100% | All integration points functional and tested |
| User Acceptance | 90%+ score | User Acceptance Testing survey |
| System Availability | 99.5% | Uptime monitoring during business hours |

### 1.4 Dependencies

**Upstream Dependencies (Input):**
| Module | Data/Service | Criticality |
|--------|-------------|-------------|
| LC Management | LC details, bank charges, supplier information | Critical |
| Purchase Orders | Product details, FOB prices, quantities | Critical |
| Product Master | HS Codes, weights, volumes, dimensions | Critical |
| Currency Management | Exchange rates, rate types | Critical |
| HS Code Master | Duty rates (CD, RD, SD, VAT, AIT, ATV) | Critical |

**Downstream Dependencies (Output):**
| Module | Data/Service | Criticality |
|--------|-------------|-------------|
| Inventory | Updated product costs, stock valuation | Critical |
| Accounting | Journal entries for duties, cost capitalization | Critical |
| Sales/Pricing | Accurate cost basis for pricing decisions | High |
| Reporting | Landed cost reports, variance analysis | High |

**External Dependencies:**
| System/Service | Purpose | Criticality |
|---------------|---------|-------------|
| Bangladesh Bank API | Exchange rate updates | High |
| Bangladesh Customs Database | HS Code validation | Medium |
| NBR (National Board of Revenue) | Duty rate updates | High |

---

## 2. FUNCTIONAL SPECIFICATIONS

### 2.1 Landing Cost Calculation Process

The landing cost calculation process consists of five major phases, each with specific user interactions and system validations:

#### Phase 1: Document Initialization

**User Actions:**
1. Navigate to Landing Cost → New Calculation
2. Select LC from approved LC list
3. System auto-populates:
   - Supplier information
   - Currency and LC amount
   - LC opening exchange rate
   - Associated Purchase Orders
   - Products under the LC

**System Validations:**
- LC must be in "Shipped" or "Arrived" status
- LC must not have existing landed cost calculation
- All products must have valid HS Codes assigned
- Exchange rates must be available for all required dates

#### Phase 2: Pre-Arrival Cost Entry

**User Actions:**
1. Enter/confirm FOB values for each product line
2. Enter international freight costs (separate by product if known)
3. Enter ocean freight surcharges (BAF, CAF)
4. Enter insurance premium
5. Enter foreign side charges (port handling, documentation)

**System Actions:**
- Calculate CIF value in foreign currency
- Apply exchange rate to get CIF in BDT
- Validate against LC value (warning if variance > 10%)

#### Phase 3: Customs Duty Calculation

**User Actions:**
1. Confirm HS Code for each product
2. Select applicable exchange rate type (Customs rate recommended)
3. Review auto-populated duty rates from HS Code master
4. Adjust rates if special exemption applies (with approval)
5. Enter quantity and unit for customs assessment

**System Actions:**
- Calculate Assessable Value: CIF × Exchange Rate
- Calculate CD (Customs Duty): Assessable Value × CD%
- Calculate RD (Regulatory Duty): Assessable Value × RD%
- Calculate SD (Supplementary Duty): (AV + CD + RD) × SD%
- Calculate VAT Base: AV + CD + RD + SD
- Calculate VAT: VAT Base × 15%
- Calculate AIT (Advance Income Tax): Assessable Value × AIT%
- Calculate ATV (Advance Trade VAT): Total × ATV%
- Validate calculations against NBR rules

#### Phase 4: Local Charges Entry

**User Actions:**
1. Enter port handling charges (Chittagong/Mongla)
2. Enter C&F agent fees
3. Enter customs clearance fees
4. Enter document processing fees
5. Enter examination fees
6. Enter container detention charges
7. Enter demurrage charges
8. Enter port-to-warehouse freight

**System Actions:**
- Allocate common charges using selected allocation method
- Provide real-time allocation preview
- Calculate per-unit landed cost

#### Phase 5: LC & Banking Charges Integration

**System Actions (Automatic):**
1. Fetch LC opening charges from LC Management module
2. Fetch LC amendment charges
3. Fetch acceptance charges
4. Fetch bank commission
5. Fetch SWIFT charges

**User Actions:**
1. Review auto-fetched charges
2. Add any missing charges
3. Verify allocation across products

#### Phase 6: Cost Allocation and Posting

**User Actions:**
1. Select cost allocation method (Quantity/Weight/Volume/Cost/Equal/Manual)
2. Review allocation preview
3. Adjust manual allocations if needed
4. Submit for approval

**System Actions:**
- Calculate per-product landed cost
- Calculate per-unit cost
- Update product master with new cost
- Generate journal entries
- Update inventory valuation

### 2.2 Cost Components (Detailed)

#### 2.2.1 Pre-Arrival Costs

| Cost Component | Description | Input Method | Allocation Method |
|---------------|-------------|--------------|-------------------|
| FOB Price | Free on Board price at supplier's port | Auto from PO/Manual | N/A - Product specific |
| International Freight | Sea or air freight charges | Manual | By Weight/Volume/Cost/Equal |
| BAF (Bunker Adjustment Factor) | Fuel surcharge for ocean freight | Manual | By Weight/Volume |
| CAF (Currency Adjustment Factor) | Currency fluctuation surcharge | Manual | By Weight/Volume |
| Insurance Premium | Marine cargo insurance | Manual | By FOB Value |
| Foreign Port Handling | Loading and handling at origin port | Manual | By Weight/Volume |
| Origin Documentation | Export documentation charges | Manual | Equal across products |
| Origin Customs | Export customs clearance | Manual | Equal across products |

#### 2.2.2 Bangladesh Customs Duties

| Duty Type | Calculation Base | Rate Source | Formula |
|-----------|-----------------|-------------|---------|
| Customs Duty (CD) | Assessable Value | HS Code Master | CD = AV × CD% |
| Regulatory Duty (RD) | Assessable Value | HS Code Master | RD = AV × RD% |
| Supplementary Duty (SD) | AV + CD + RD | HS Code Master | SD = (AV + CD + RD) × SD% |
| Value Added Tax (VAT) | AV + CD + RD + SD | Fixed 15% | VAT = (AV + CD + RD + SD) × 15% |
| Advance Income Tax (AIT) | Assessable Value | HS Code Master | AIT = AV × AIT% |
| Advance Trade VAT (ATV) | Total Value | HS Code Master | ATV = Total × ATV% |
| Anti-dumping Duty | Assessable Value | HS Code Master | ADD = AV × ADD% |
| Specific Duty | Per unit quantity | HS Code Master | Specific = Quantity × Rate |

**Calculation Sequence (Critical - Must Follow):**
```
Step 1: AV = CIF_Value × Exchange_Rate
Step 2: CD = AV × CD_Rate
Step 3: RD = AV × RD_Rate  
Step 4: SD_Base = AV + CD + RD
        SD = SD_Base × SD_Rate
Step 5: VAT_Base = AV + CD + RD + SD
        VAT = VAT_Base × 0.15
Step 6: AIT = AV × AIT_Rate
Step 7: ATV_Base = AV + CD + RD + SD + VAT + AIT
        ATV = ATV_Base × ATV_Rate
Step 8: Total_Duties = CD + RD + SD + VAT + AIT + ATV
```

#### 2.2.3 Local Side Charges

| Charge Category | Description | Estimated Range (BDT) | Allocation |
|-----------------|-------------|----------------------|------------|
| Port Handling | Container handling at Chittagong/Mongla | 15,000 - 45,000 per container | By Weight/Volume |
| C&F Agent Fee | Clearing and forwarding commission | 0.5% - 1% of CIF | By CIF Value |
| Customs Clearance | Custom house agent fees | 5,000 - 15,000 per shipment | Equal |
| Documentation | Bill processing, certificate fees | 2,000 - 5,000 | Equal |
| Examination | Physical inspection charges | 3,000 - 10,000 | Equal |
| Container Detention | Beyond free days at port | 1,500 - 3,000 per day | By Weight/Volume |
| Demurrage | Port storage beyond free time | 500 - 2,000 per day | By Weight/Volume |
| Port-to-Warehouse | Inland transportation | Variable | By Weight/Volume |
| Unloading | Warehouse unloading charges | Variable | By Weight |
| Fumigation | Pest control if required | 5,000 - 15,000 | By Volume |

#### 2.2.4 LC & Banking Charges

| Charge Type | Calculation Basis | Source Module | Allocation |
|-------------|-------------------|---------------|------------|
| LC Opening Commission | LC Value × Rate% (min BDT 5,000) | LC Management | By CIF Value |
| LC Amendment Charges | Fixed per amendment | LC Management | By CIF Value |
| Acceptance Commission | Bill value × Rate% | LC Management | By CIF Value |
| Deferred Payment Interest | If applicable | LC Management | By CIF Value |
| SWIFT Charges | Fixed per message | LC Management | Equal |
| Reimbursement Charges | Bank charges | LC Management | By CIF Value |
| Other Bank Charges | Miscellaneous | LC Management | By CIF Value |

### 2.3 Cost Allocation Methods

The module supports six cost allocation methods, each suitable for different scenarios:

#### Method 1: By Quantity
**Use Case:** Products are similar in size/weight, cost difference is primarily in unit price
**Formula:** `Allocated_Cost = Total_Cost × (Line_Quantity / Total_Quantity)`

**Example:**
```
Total Freight Cost: BDT 100,000
Product A: 500 units
Product B: 300 units
Product C: 200 units
Total: 1,000 units

Product A Allocation: 100,000 × (500/1000) = BDT 50,000
Product B Allocation: 100,000 × (300/1000) = BDT 30,000
Product C Allocation: 100,000 × (200/1000) = BDT 20,000
```

#### Method 2: By Weight
**Use Case:** Freight and handling charges where weight is the primary cost driver
**Formula:** `Allocated_Cost = Total_Cost × (Line_Weight / Total_Weight)`

**Example:**
```
Total Freight Cost: BDT 100,000
Product A: 500 kg (500 units × 1 kg)
Product B: 1,200 kg (300 units × 4 kg)
Product C: 800 kg (200 units × 4 kg)
Total: 2,500 kg

Product A Allocation: 100,000 × (500/2500) = BDT 20,000
Product B Allocation: 100,000 × (1200/2500) = BDT 48,000
Product C Allocation: 100,000 × (800/2500) = BDT 32,000
```

#### Method 3: By Volume (CBM)
**Use Case:** Ocean freight where container space is the primary cost driver
**Formula:** `Allocated_Cost = Total_Cost × (Line_Volume / Total_Volume)`

**Example:**
```
Total Ocean Freight: BDT 150,000
Product A: 2.5 CBM total
Product B: 4.0 CBM total
Product C: 3.5 CBM total
Total: 10 CBM

Product A Allocation: 150,000 × (2.5/10) = BDT 37,500
Product B Allocation: 150,000 × (4.0/10) = BDT 60,000
Product C Allocation: 150,000 × (3.5/10) = BDT 52,500
```

#### Method 4: By Current Cost (FOB Value)
**Use Case:** Insurance, banking charges where value is the primary risk/cost driver
**Formula:** `Allocated_Cost = Total_Cost × (Line_FOB_Value / Total_FOB_Value)`

**Example:**
```
Total Insurance: BDT 25,000
Product A: FOB USD 5,000
Product B: FOB USD 8,000
Product C: FOB USD 2,000
Total FOB: USD 15,000

Product A Allocation: 25,000 × (5000/15000) = BDT 8,333
Product B Allocation: 25,000 × (8000/15000) = BDT 13,333
Product C Allocation: 25,000 × (2000/15000) = BDT 3,334
```

#### Method 5: Equal Distribution
**Use Case:** Fixed charges that don't vary by quantity, weight, or value
**Formula:** `Allocated_Cost = Total_Cost / Number_of_Lines`

**Example:**
```
Total Documentation Fee: BDT 10,000
Number of Products: 5

Each Product Allocation: 10,000 / 5 = BDT 2,000
```

#### Method 6: Manual Allocation
**Use Case:** Special cases where automatic allocation doesn't fit business logic
**User Interface:** Percentage or amount input per line with auto-balancing

**Validation:**
```python
# Sum of all manual allocations must equal total cost
assert sum(manual_allocations) == total_cost, "Allocation must equal total cost"
# Each allocation must be non-negative
assert all(a >= 0 for a in manual_allocations), "Allocations must be non-negative"
```

### 2.4 Product Cost Update Mechanism

The module updates product costs through the following mechanism:

#### Cost Update Flow
```
┌────────────────────────────────────────────────────────────────────┐
│                    PRODUCT COST UPDATE FLOW                        │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  ┌───────────────┐                                                │
│  │ LC Arrival    │                                                │
│  │ Goods Received│                                                │
│  └───────┬───────┘                                                │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Create Landing Cost   │                                        │
│  │ Document              │                                        │
│  └───────┬───────────────┘                                        │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Enter All Costs       │                                        │
│  │ Calculate Duties      │                                        │
│  └───────┬───────────────┘                                        │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Allocate Costs        │                                        │
│  │ (6 methods)           │                                        │
│  └───────┬───────────────┘                                        │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Submit for Approval   │                                        │
│  └───────┬───────────────┘                                        │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Manager Approval      │── No ──> Return for Correction         │
│  └───────┬───────────────┘                                        │
│          │ Yes                                                    │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Update Product Costs  │                                        │
│  │ - Standard Price      │                                        │
│  │ - Inventory Valuation │                                        │
│  └───────┬───────────────┘                                        │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Create Stock Valuation│                                        │
│  │ Layer (FIFO/AVCO)     │                                        │
│  └───────┬───────────────┘                                        │
│          │                                                         │
│          ▼                                                         │
│  ┌───────────────────────┐                                        │
│  │ Post Journal Entries  │                                        │
│  │ - Duties Payable      │                                        │
│  │ - Inventory Asset     │                                        │
│  └───────────────────────┘                                        │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

#### Cost Update Rules

1. **Standard Price Update:**
   - Update `standard_price` field in product.template
   - Store historical costs for trend analysis
   - Trigger price change alerts if variance > threshold

2. **Inventory Valuation:**
   - Create stock.valuation.layer for received goods
   - Use landed cost per unit as unit_cost
   - Support FIFO and AVCO methods

3. **Existing Stock Handling:**
   - Option 1: Update existing stock value (recommended for new implementation)
   - Option 2: Apply new cost only to new receipts
   - Option 3: Create adjustment journal entry for existing stock

#### Journal Entry Structure

**Entry 1: Inventory Capitalization (per product line)**
```
Debit:  Inventory Asset Account    [Landed Cost Amount]
Credit: Inventory Clearing Account [Landed Cost Amount]
```

**Entry 2: Duty Payables (consolidated)**
```
Debit:  Inventory Clearing Account [Total Duties]
Credit: CD Payable Account         [CD Amount]
Credit: RD Payable Account         [RD Amount]
Credit: SD Payable Account         [SD Amount]
Credit: VAT Payable Account        [VAT Amount]
Credit: AIT Payable Account        [AIT Amount]
Credit: ATV Payable Account        [ATV Amount]
```

**Entry 3: Local Charges (as applicable)**
```
Debit:  Inventory Clearing Account [Total Local Charges]
Credit: Accounts Payable / Cash   [Individual Charges]
```

**Entry 4: LC Banking Charges**
```
Debit:  Inventory Clearing Account [Total Bank Charges]
Credit: LC Charges Payable        [Bank Charges]
```

### 2.5 Approval Workflow

The Landing Cost document follows a four-state approval workflow:

```
┌────────────────────────────────────────────────────────────────────┐
│                    APPROVAL WORKFLOW                               │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│   ┌─────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐  │
│   │  DRAFT  │────>│ PENDING  │────>│ APPROVED │────>│  POSTED  │  │
│   └────┬────┘     └────┬─────┘     └────┬─────┘     └────┬─────┘  │
│        │               │                │                │        │
│        │ Cancel        │ Reject         │                │        │
│        ▼               ▼                │                │        │
│   ┌─────────┐     ┌──────────┐          │                │        │
│   │ CANCELLED│    │  DRAFT   │<─────────┘                │        │
│   └─────────┘     └──────────┘     (for correction)      │        │
│                                                          │        │
│   Transitions:                                           │        │
│   1. DRAFT → PENDING: Submit for approval                │        │
│   2. PENDING → APPROVED: Manager approval                │        │
│   3. PENDING → DRAFT: Reject with comments               │        │
│   4. APPROVED → POSTED: Auto-post after approval         │        │
│   5. Any → CANCELLED: Cancel document                    │        │
│                                                          │        │
└────────────────────────────────────────────────────────────────────┘
```

#### State Definitions

| State | Description | User Actions | System Actions |
|-------|-------------|--------------|----------------|
| Draft | Initial state, data entry in progress | Enter costs, save, submit | Calculate preliminary costs, validate data |
| Pending Approval | Submitted for review | View only, add comments | Notify approvers, lock editing |
| Approved | Approved by manager | View only | Auto-post journal entries |
| Posted | Fully processed | View, print, report | Update inventory costs, final state |
| Cancelled | Discarded document | View only | Reverse any posted entries |

#### Approval Authority Matrix

| Document Value | Approver Level | System Action |
|----------------|---------------|---------------|
| < BDT 500,000 | Accounts Manager | Auto-notify, single approval |
| BDT 500,000 - 2,000,000 | Finance Director | Auto-notify, escalated approval |
| > BDT 2,000,000 | Managing Director | Auto-notify, executive approval |

---

## 3. CALCULATION ALGORITHMS

### 3.1 Sequential Duty Calculation Algorithm

This is the core algorithm for calculating Bangladesh customs duties. It uses Python's `Decimal` type for precision to avoid floating-point errors in financial calculations.

```python
# -*- coding: utf-8 -*-
"""
Landing Cost Calculator - Duty Calculation Algorithms
Smart Distribution ERP - Bangladesh Customs Duty Calculator
"""

from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass
from typing import List, Optional, Dict
from enum import Enum

# Constants for precision
PRECISION = Decimal('0.01')  # 2 decimal places for BDT
RATE_PRECISION = Decimal('0.0001')  # 4 decimal places for rates


class AllocationMethod(Enum):
    """Cost allocation methods"""
    BY_QUANTITY = 'by_quantity'
    BY_WEIGHT = 'by_weight'
    BY_VOLUME = 'by_volume'
    BY_COST = 'by_cost'
    EQUAL = 'equal'
    MANUAL = 'manual'


@dataclass
class HSRates:
    """HS Code duty rates container"""
    cd_rate: Decimal  # Customs Duty rate (e.g., 0.25 for 25%)
    rd_rate: Decimal  # Regulatory Duty rate
    sd_rate: Decimal  # Supplementary Duty rate
    vat_rate: Decimal  # VAT rate (typically 0.15)
    ait_rate: Decimal  # Advance Income Tax rate
    atv_rate: Decimal  # Advance Trade VAT rate
    add_rate: Decimal = Decimal('0')  # Anti-dumping Duty rate
    specific_duty: Decimal = Decimal('0')  # Per unit specific duty
    
    def __post_init__(self):
        """Ensure all rates are Decimal"""
        self.cd_rate = Decimal(str(self.cd_rate)).quantize(RATE_PRECISION)
        self.rd_rate = Decimal(str(self.rd_rate)).quantize(RATE_PRECISION)
        self.sd_rate = Decimal(str(self.sd_rate)).quantize(RATE_PRECISION)
        self.vat_rate = Decimal(str(self.vat_rate)).quantize(RATE_PRECISION)
        self.ait_rate = Decimal(str(self.ait_rate)).quantize(RATE_PRECISION)
        self.atv_rate = Decimal(str(self.atv_rate)).quantize(RATE_PRECISION)
        self.add_rate = Decimal(str(self.add_rate)).quantize(RATE_PRECISION)


@dataclass
class ProductLine:
    """Product line in landing cost"""
    product_id: int
    product_name: str
    hs_code: str
    quantity: Decimal
    unit: str
    weight_kg: Decimal
    volume_cbm: Decimal
    fob_value_foreign: Decimal
    fob_currency: str
    hs_rates: HSRates
    
    # Calculated fields (populated by calculator)
    fob_value_bdt: Decimal = Decimal('0')
    freight_allocated: Decimal = Decimal('0')
    insurance_allocated: Decimal = Decimal('0')
    cif_value_foreign: Decimal = Decimal('0')
    cif_value_bdt: Decimal = Decimal('0')
    assessable_value: Decimal = Decimal('0')
    cd_amount: Decimal = Decimal('0')
    rd_amount: Decimal = Decimal('0')
    sd_amount: Decimal = Decimal('0')
    vat_amount: Decimal = Decimal('0')
    ait_amount: Decimal = Decimal('0')
    atv_amount: Decimal = Decimal('0')
    add_amount: Decimal = Decimal('0')
    specific_duty_amount: Decimal = Decimal('0')
    local_charges: Decimal = Decimal('0')
    lc_charges: Decimal = Decimal('0')
    total_landed_cost: Decimal = Decimal('0')
    per_unit_cost: Decimal = Decimal('0')


class DutyCalculator:
    """
    Bangladesh Customs Duty Calculator
    
    Implements the sequential/cascading duty calculation methodology
    as per Bangladesh Customs regulations.
    """
    
    def __init__(self, exchange_rate: Decimal):
        """
        Initialize calculator with exchange rate
        
        Args:
            exchange_rate: BDT per unit foreign currency (e.g., 110.50 for USD)
        """
        self.exchange_rate = Decimal(str(exchange_rate)).quantize(RATE_PRECISION)
        self.validation_errors: List[str] = []
    
    def calculate_assessable_value(
        self, 
        cif_value_foreign: Decimal,
        additional_costs_foreign: Decimal = Decimal('0')
    ) -> Decimal:
        """
        Calculate Assessable Value in BDT
        
        Step 2: AV = (CIF + Additional Costs) × Exchange Rate
        
        Args:
            cif_value_foreign: CIF value in foreign currency
            additional_costs_foreign: Any additional costs in foreign currency
            
        Returns:
            Assessable Value in BDT
        """
        total_foreign = Decimal(str(cif_value_foreign)) + Decimal(str(additional_costs_foreign))
        assessable_value = total_foreign * self.exchange_rate
        return assessable_value.quantize(PRECISION)
    
    def calculate_customs_duty(self, assessable_value: Decimal, cd_rate: Decimal) -> Decimal:
        """
        Calculate Customs Duty (CD)
        
        Step 3: CD = Assessable Value × CD Rate
        
        Args:
            assessable_value: Assessable value in BDT
            cd_rate: Customs duty rate (e.g., 0.25 for 25%)
            
        Returns:
            Customs Duty amount in BDT
        """
        cd = Decimal(str(assessable_value)) * Decimal(str(cd_rate))
        return cd.quantize(PRECISION)
    
    def calculate_regulatory_duty(self, assessable_value: Decimal, rd_rate: Decimal) -> Decimal:
        """
        Calculate Regulatory Duty (RD)
        
        Step 4: RD = Assessable Value × RD Rate
        
        Args:
            assessable_value: Assessable value in BDT
            rd_rate: Regulatory duty rate
            
        Returns:
            Regulatory Duty amount in BDT
        """
        if rd_rate == 0:
            return Decimal('0')
        rd = Decimal(str(assessable_value)) * Decimal(str(rd_rate))
        return rd.quantize(PRECISION)
    
    def calculate_supplementary_duty(
        self, 
        assessable_value: Decimal, 
        cd_amount: Decimal, 
        rd_amount: Decimal, 
        sd_rate: Decimal
    ) -> Decimal:
        """
        Calculate Supplementary Duty (SD)
        
        Step 5: SD = (Assessable Value + CD + RD) × SD Rate
        
        Note: SD is calculated on the sum of AV, CD, and RD (cascading)
        
        Args:
            assessable_value: Assessable value in BDT
            cd_amount: Customs duty amount
            rd_amount: Regulatory duty amount
            sd_rate: Supplementary duty rate
            
        Returns:
            Supplementary Duty amount in BDT
        """
        if sd_rate == 0:
            return Decimal('0')
        sd_base = Decimal(str(assessable_value)) + Decimal(str(cd_amount)) + Decimal(str(rd_amount))
        sd = sd_base * Decimal(str(sd_rate))
        return sd.quantize(PRECISION)
    
    def calculate_vat_base(
        self, 
        assessable_value: Decimal, 
        cd_amount: Decimal, 
        rd_amount: Decimal, 
        sd_amount: Decimal
    ) -> Decimal:
        """
        Calculate VAT Base
        
        Step 6: VAT Base = Assessable Value + CD + RD + SD
        
        Args:
            assessable_value: Assessable value in BDT
            cd_amount: Customs duty amount
            rd_amount: Regulatory duty amount
            sd_amount: Supplementary duty amount
            
        Returns:
            VAT base amount in BDT
        """
        vat_base = (
            Decimal(str(assessable_value)) + 
            Decimal(str(cd_amount)) + 
            Decimal(str(rd_amount)) + 
            Decimal(str(sd_amount))
        )
        return vat_base.quantize(PRECISION)
    
    def calculate_vat(self, vat_base: Decimal, vat_rate: Decimal = Decimal('0.15')) -> Decimal:
        """
        Calculate Value Added Tax (VAT)
        
        Step 7: VAT = VAT Base × 15% (standard rate)
        
        Args:
            vat_base: VAT base amount (AV + CD + RD + SD)
            vat_rate: VAT rate (default 15%)
            
        Returns:
            VAT amount in BDT
        """
        vat = Decimal(str(vat_base)) * Decimal(str(vat_rate))
        return vat.quantize(PRECISION)
    
    def calculate_ait(self, assessable_value: Decimal, ait_rate: Decimal) -> Decimal:
        """
        Calculate Advance Income Tax (AIT)
        
        Step 8: AIT = Assessable Value × AIT Rate
        
        Args:
            assessable_value: Assessable value in BDT
            ait_rate: AIT rate
            
        Returns:
            AIT amount in BDT
        """
        if ait_rate == 0:
            return Decimal('0')
        ait = Decimal(str(assessable_value)) * Decimal(str(ait_rate))
        return ait.quantize(PRECISION)
    
    def calculate_atv(
        self, 
        total_value: Decimal, 
        atv_rate: Decimal
    ) -> Decimal:
        """
        Calculate Advance Trade VAT (ATV)
        
        Step 9: ATV = Total Value × ATV Rate
        
        Note: ATV may be calculated on different bases depending on product
        This implementation uses total value as base (most common)
        
        Args:
            total_value: Total value for ATV calculation
            atv_rate: ATV rate
            
        Returns:
            ATV amount in BDT
        """
        if atv_rate == 0:
            return Decimal('0')
        atv = Decimal(str(total_value)) * Decimal(str(atv_rate))
        return atv.quantize(PRECISION)
    
    def calculate_specific_duty(
        self, 
        quantity: Decimal, 
        specific_rate: Decimal,
        unit: str = 'unit'
    ) -> Decimal:
        """
        Calculate Specific Duty (per unit duty)
        
        Some products have specific duty instead of or in addition to ad-valorem duty
        
        Args:
            quantity: Quantity of product
            specific_rate: Duty rate per unit in BDT
            unit: Unit of measurement
            
        Returns:
            Specific duty amount in BDT
        """
        if specific_rate == 0:
            return Decimal('0')
        specific_duty = Decimal(str(quantity)) * Decimal(str(specific_rate))
        return specific_duty.quantize(PRECISION)
    
    def calculate_product_duties(
        self, 
        product_line: ProductLine,
        cif_value_foreign: Decimal,
        include_specific: bool = True
    ) -> ProductLine:
        """
        Calculate all duties for a product line (Complete Calculation)
        
        This is the main method that performs the complete sequential calculation
        for a single product line following Bangladesh Customs methodology.
        
        Args:
            product_line: Product line with HS rates
            cif_value_foreign: CIF value in foreign currency
            include_specific: Whether to include specific duty calculation
            
        Returns:
            ProductLine with all duty fields populated
        """
        # Step 1: Convert CIF to BDT
        cif_value_bdt = (Decimal(str(cif_value_foreign)) * self.exchange_rate).quantize(PRECISION)
        product_line.cif_value_bdt = cif_value_bdt
        
        # Step 2: Calculate Assessable Value
        # (CIF + any additions) × Exchange Rate - already in BDT
        product_line.assessable_value = cif_value_bdt
        
        # Step 3: Calculate Customs Duty
        product_line.cd_amount = self.calculate_customs_duty(
            product_line.assessable_value,
            product_line.hs_rates.cd_rate
        )
        
        # Step 4: Calculate Regulatory Duty
        product_line.rd_amount = self.calculate_regulatory_duty(
            product_line.assessable_value,
            product_line.hs_rates.rd_rate
        )
        
        # Step 5: Calculate Supplementary Duty
        product_line.sd_amount = self.calculate_supplementary_duty(
            product_line.assessable_value,
            product_line.cd_amount,
            product_line.rd_amount,
            product_line.hs_rates.sd_rate
        )
        
        # Step 6 & 7: Calculate VAT Base and VAT
        vat_base = self.calculate_vat_base(
            product_line.assessable_value,
            product_line.cd_amount,
            product_line.rd_amount,
            product_line.sd_amount
        )
        product_line.vat_amount = self.calculate_vat(vat_base, product_line.hs_rates.vat_rate)
        
        # Step 8: Calculate Advance Income Tax
        product_line.ait_amount = self.calculate_ait(
            product_line.assessable_value,
            product_line.hs_rates.ait_rate
        )
        
        # Step 9: Calculate Advance Trade VAT
        # Base for ATV: AV + CD + RD + SD + VAT + AIT
        atv_base = (
            product_line.assessable_value + 
            product_line.cd_amount + 
            product_line.rd_amount + 
            product_line.sd_amount +
            product_line.vat_amount +
            product_line.ait_amount
        )
        product_line.atv_amount = self.calculate_atv(atv_base, product_line.hs_rates.atv_rate)
        
        # Calculate Anti-dumping Duty if applicable
        if product_line.hs_rates.add_rate > 0:
            product_line.add_amount = (
                product_line.assessable_value * product_line.hs_rates.add_rate
            ).quantize(PRECISION)
        
        # Calculate Specific Duty if applicable
        if include_specific and product_line.hs_rates.specific_duty > 0:
            product_line.specific_duty_amount = self.calculate_specific_duty(
                product_line.quantity,
                product_line.hs_rates.specific_duty,
                product_line.unit
            )
        
        return product_line
    
    def get_total_duties(self, product_line: ProductLine) -> Decimal:
        """
        Calculate total duties for a product line
        
        Returns:
            Sum of all duty amounts
        """
        return (
            product_line.cd_amount +
            product_line.rd_amount +
            product_line.sd_amount +
            product_line.vat_amount +
            product_line.ait_amount +
            product_line.atv_amount +
            product_line.add_amount +
            product_line.specific_duty_amount
        )
    
    def validate_calculation(self, product_line: ProductLine) -> List[str]:
        """
        Validate duty calculation for a product line
        
        Returns:
            List of validation errors (empty if valid)
        """
        errors = []
        
        # Check assessable value is positive
        if product_line.assessable_value <= 0:
            errors.append(f"Assessable value must be positive for {product_line.product_name}")
        
        # Check CIF is reasonable compared to FOB
        if product_line.cif_value_bdt < product_line.fob_value_bdt * Decimal('0.95'):
            errors.append(
                f"CIF value seems too low compared to FOB for {product_line.product_name}"
            )
        
        # Check duty calculations are non-negative
        for duty_name, duty_value in [
            ('CD', product_line.cd_amount),
            ('RD', product_line.rd_amount),
            ('SD', product_line.sd_amount),
            ('VAT', product_line.vat_amount),
            ('AIT', product_line.ait_amount),
            ('ATV', product_line.atv_amount),
        ]:
            if duty_value < 0:
                errors.append(f"{duty_name} cannot be negative for {product_line.product_name}")
        
        # VAT-specific validation: should be ~15% of VAT base
        if product_line.hs_rates.vat_rate > 0:
            expected_vat_base = (
                product_line.assessable_value +
                product_line.cd_amount +
                product_line.rd_amount +
                product_line.sd_amount
            )
            expected_vat = (expected_vat_base * product_line.hs_rates.vat_rate).quantize(PRECISION)
            if abs(product_line.vat_amount - expected_vat) > Decimal('1'):
                errors.append(
                    f"VAT calculation mismatch for {product_line.product_name}: "
                    f"expected {expected_vat}, got {product_line.vat_amount}"
                )
        
        return errors


class LandingCostCalculator:
    """
    Main Landing Cost Calculator
    
    Handles complete landing cost calculation including:
    - CIF calculation
    - Duty calculation (using DutyCalculator)
    - Cost allocation across products
    - Total landed cost computation
    """
    
    def __init__(
        self, 
        exchange_rate: Decimal,
        fob_currency: str = 'USD'
    ):
        """
        Initialize landing cost calculator
        
        Args:
            exchange_rate: Exchange rate (BDT per foreign currency unit)
            fob_currency: Foreign currency code
        """
        self.exchange_rate = Decimal(str(exchange_rate))
        self.fob_currency = fob_currency
        self.duty_calculator = DutyCalculator(exchange_rate)
        self.validation_errors: List[str] = []
        
    def calculate_cif(
        self,
        fob_value: Decimal,
        freight: Decimal,
        insurance: Decimal,
        other_costs: Decimal = Decimal('0')
    ) -> Decimal:
        """
        Calculate CIF (Cost, Insurance, Freight) value
        
        CIF = FOB + Freight + Insurance + Other Costs
        
        Args:
            fob_value: FOB value in foreign currency
            freight: Freight cost in foreign currency
            insurance: Insurance cost in foreign currency
            other_costs: Other pre-arrival costs in foreign currency
            
        Returns:
            CIF value in foreign currency
        """
        cif = (
            Decimal(str(fob_value)) +
            Decimal(str(freight)) +
            Decimal(str(insurance)) +
            Decimal(str(other_costs))
        )
        return cif.quantize(PRECISION)
    
    def allocate_costs(
        self,
        total_cost: Decimal,
        product_lines: List[ProductLine],
        method: AllocationMethod,
        manual_allocations: Optional[Dict[int, Decimal]] = None
    ) -> List[ProductLine]:
        """
        Allocate a common cost across product lines
        
        Args:
            total_cost: Total cost to allocate
            product_lines: List of product lines
            method: Allocation method to use
            manual_allocations: For MANUAL method, dict of product_id -> amount
            
        Returns:
            Updated product lines with allocated costs
        """
        total_cost = Decimal(str(total_cost))
        
        if method == AllocationMethod.BY_QUANTITY:
            return self._allocate_by_quantity(total_cost, product_lines)
        elif method == AllocationMethod.BY_WEIGHT:
            return self._allocate_by_weight(total_cost, product_lines)
        elif method == AllocationMethod.BY_VOLUME:
            return self._allocate_by_volume(total_cost, product_lines)
        elif method == AllocationMethod.BY_COST:
            return self._allocate_by_cost(total_cost, product_lines)
        elif method == AllocationMethod.EQUAL:
            return self._allocate_equal(total_cost, product_lines)
        elif method == AllocationMethod.MANUAL:
            return self._allocate_manual(total_cost, product_lines, manual_allocations)
        else:
            raise ValueError(f"Unknown allocation method: {method}")
    
    def _allocate_by_quantity(
        self, 
        total_cost: Decimal, 
        product_lines: List[ProductLine]
    ) -> List[ProductLine]:
        """Allocate cost proportionally by quantity"""
        total_quantity = sum(line.quantity for line in product_lines)
        
        if total_quantity == 0:
            self.validation_errors.append("Cannot allocate by quantity: total quantity is zero")
            return product_lines
        
        allocated_total = Decimal('0')
        for i, line in enumerate(product_lines):
            if i == len(product_lines) - 1:
                # Last line gets remainder to ensure exact total
                line.freight_allocated = (total_cost - allocated_total).quantize(PRECISION)
            else:
                allocation = (total_cost * (line.quantity / total_quantity)).quantize(PRECISION)
                line.freight_allocated = allocation
                allocated_total += allocation
        
        return product_lines
    
    def _allocate_by_weight(
        self, 
        total_cost: Decimal, 
        product_lines: List[ProductLine]
    ) -> List[ProductLine]:
        """Allocate cost proportionally by weight"""
        total_weight = sum(line.weight_kg for line in product_lines)
        
        if total_weight == 0:
            self.validation_errors.append("Cannot allocate by weight: total weight is zero")
            return product_lines
        
        allocated_total = Decimal('0')
        for i, line in enumerate(product_lines):
            if i == len(product_lines) - 1:
                line.freight_allocated = (total_cost - allocated_total).quantize(PRECISION)
            else:
                allocation = (total_cost * (line.weight_kg / total_weight)).quantize(PRECISION)
                line.freight_allocated = allocation
                allocated_total += allocation
        
        return product_lines
    
    def _allocate_by_volume(
        self, 
        total_cost: Decimal, 
        product_lines: List[ProductLine]
    ) -> List[ProductLine]:
        """Allocate cost proportionally by volume (CBM)"""
        total_volume = sum(line.volume_cbm for line in product_lines)
        
        if total_volume == 0:
            self.validation_errors.append("Cannot allocate by volume: total volume is zero")
            return product_lines
        
        allocated_total = Decimal('0')
        for i, line in enumerate(product_lines):
            if i == len(product_lines) - 1:
                line.freight_allocated = (total_cost - allocated_total).quantize(PRECISION)
            else:
                allocation = (total_cost * (line.volume_cbm / total_volume)).quantize(PRECISION)
                line.freight_allocated = allocation
                allocated_total += allocation
        
        return product_lines
    
    def _allocate_by_cost(
        self, 
        total_cost: Decimal, 
        product_lines: List[ProductLine]
    ) -> List[ProductLine]:
        """Allocate cost proportionally by FOB value (cost)"""
        total_fob = sum(line.fob_value_foreign for line in product_lines)
        
        if total_fob == 0:
            self.validation_errors.append("Cannot allocate by cost: total FOB is zero")
            return product_lines
        
        allocated_total = Decimal('0')
        for i, line in enumerate(product_lines):
            if i == len(product_lines) - 1:
                line.freight_allocated = (total_cost - allocated_total).quantize(PRECISION)
            else:
                allocation = (total_cost * (line.fob_value_foreign / total_fob)).quantize(PRECISION)
                line.freight_allocated = allocation
                allocated_total += allocation
        
        return product_lines
    
    def _allocate_equal(
        self, 
        total_cost: Decimal, 
        product_lines: List[ProductLine]
    ) -> List[ProductLine]:
        """Allocate cost equally across all lines"""
        num_lines = len(product_lines)
        if num_lines == 0:
            return product_lines
        
        base_allocation = (total_cost / num_lines).quantize(PRECISION)
        remainder = total_cost - (base_allocation * num_lines)
        
        for i, line in enumerate(product_lines):
            if i == 0:
                # First line gets remainder to ensure exact total
                line.freight_allocated = (base_allocation + remainder).quantize(PRECISION)
            else:
                line.freight_allocated = base_allocation
        
        return product_lines
    
    def _allocate_manual(
        self, 
        total_cost: Decimal, 
        product_lines: List[ProductLine],
        manual_allocations: Optional[Dict[int, Decimal]]
    ) -> List[ProductLine]:
        """Allocate cost based on manual input"""
        if not manual_allocations:
            self.validation_errors.append("Manual allocations not provided")
            return product_lines
        
        allocated_sum = sum(manual_allocations.values())
        if abs(allocated_sum - total_cost) > Decimal('0.01'):
            self.validation_errors.append(
                f"Manual allocations sum ({allocated_sum}) != total cost ({total_cost})"
            )
            return product_lines
        
        for line in product_lines:
            line.freight_allocated = Decimal(
                str(manual_allocations.get(line.product_id, 0))
            ).quantize(PRECISION)
        
        return product_lines


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def format_bdt(amount: Decimal) -> str:
    """Format amount as Bangladesh Taka string"""
    return f"BDT {amount:,.2f}"


def validate_hs_code(hs_code: str) -> bool:
    """
    Validate Bangladesh HS Code format
    
    Bangladesh uses 8-digit HS codes
    Format: XX.XX.XX.XX or XXXXXXXX
    """
    import re
    # Remove dots if present
    clean_code = hs_code.replace('.', '').replace(' ', '')
    # Check if 8 digits
    return bool(re.match(r'^\d{8}$', clean_code))


def round_bdt(amount: Decimal) -> Decimal:
    """Round amount to 2 decimal places (standard for BDT)"""
    return Decimal(str(amount)).quantize(PRECISION, rounding=ROUND_HALF_UP)


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def example_calculation():
    """
    Example: Calculate landed cost for a sample LC
    """
    # Exchange rate: 1 USD = 110.50 BDT
    exchange_rate = Decimal('110.50')
    
    # Initialize calculator
    calculator = LandingCostCalculator(exchange_rate, 'USD')
    
    # Define HS rates for baby diapers (example)
    diaper_hs_rates = HSRates(
        cd_rate=Decimal('0.25'),      # 25% Customs Duty
        rd_rate=Decimal('0'),          # 0% Regulatory Duty
        sd_rate=Decimal('0'),          # 0% Supplementary Duty
        vat_rate=Decimal('0.15'),      # 15% VAT
        ait_rate=Decimal('0.03'),      # 3% AIT
        atv_rate=Decimal('0'),         # 0% ATV
    )
    
    # Create product line
    diaper_line = ProductLine(
        product_id=1,
        product_name="Nannys Baby Diapers Size M (Pack of 50)",
        hs_code="96190010",
        quantity=Decimal('1000'),
        unit="pack",
        weight_kg=Decimal('500'),      # 0.5 kg per pack
        volume_cbm=Decimal('2.5'),     # Total volume
        fob_value_foreign=Decimal('5000'),  # USD 5,000
        fob_currency="USD",
        hs_rates=diaper_hs_rates,
    )
    
    # Calculate CIF (FOB + Freight + Insurance)
    freight_usd = Decimal('800')
    insurance_usd = Decimal('150')
    cif_foreign = calculator.calculate_cif(
        diaper_line.fob_value_foreign,
        freight_usd,
        insurance_usd
    )
    
    print(f"FOB Value (USD): {diaper_line.fob_value_foreign}")
    print(f"Freight (USD): {freight_usd}")
    print(f"Insurance (USD): {insurance_usd}")
    print(f"CIF Value (USD): {cif_foreign}")
    print(f"Exchange Rate: {exchange_rate}")
    
    # Calculate duties
    diaper_line = calculator.duty_calculator.calculate_product_duties(
        diaper_line, cif_foreign
    )
    
    print(f"\n=== DUTY BREAKDOWN ===")
    print(f"Assessable Value: {format_bdt(diaper_line.assessable_value)}")
    print(f"Customs Duty (25%): {format_bdt(diaper_line.cd_amount)}")
    print(f"Regulatory Duty: {format_bdt(diaper_line.rd_amount)}")
    print(f"Supplementary Duty: {format_bdt(diaper_line.sd_amount)}")
    print(f"VAT (15%): {format_bdt(diaper_line.vat_amount)}")
    print(f"AIT (3%): {format_bdt(diaper_line.ait_amount)}")
    print(f"ATV: {format_bdt(diaper_line.atv_amount)}")
    
    total_duties = calculator.duty_calculator.get_total_duties(diaper_line)
    print(f"\nTotal Duties: {format_bdt(total_duties)}")
    
    # Add local charges (example)
    local_charges = Decimal('25000')
    lc_charges = Decimal('15000')
    
    diaper_line.local_charges = local_charges
    diaper_line.lc_charges = lc_charges
    
    # Calculate total landed cost
    diaper_line.total_landed_cost = (
        diaper_line.cif_value_bdt +
        total_duties +
        local_charges +
        lc_charges
    )
    
    diaper_line.per_unit_cost = (
        diaper_line.total_landed_cost / diaper_line.quantity
    ).quantize(PRECISION)
    
    print(f"\n=== TOTAL LANDED COST ===")
    print(f"CIF Value (BDT): {format_bdt(diaper_line.cif_value_bdt)}")
    print(f"Total Duties: {format_bdt(total_duties)}")
    print(f"Local Charges: {format_bdt(local_charges)}")
    print(f"LC/Bank Charges: {format_bdt(lc_charges)}")
    print(f"TOTAL LANDED COST: {format_bdt(diaper_line.total_landed_cost)}")
    print(f"Per Unit Cost: {format_bdt(diaper_line.per_unit_cost)}")


if __name__ == "__main__":
    example_calculation()
```

### 3.2 Cost Allocation Algorithms (Implementation)

The following Python code provides complete implementations of all six cost allocation methods used in the landing cost calculation:

```python
# -*- coding: utf-8 -*-
"""
Cost Allocation Algorithms
Smart Distribution ERP - Landing Cost Module
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


PRECISION = Decimal('0.01')


class AllocationMethod(Enum):
    """Supported cost allocation methods"""
    BY_QUANTITY = 'by_quantity'
    BY_WEIGHT = 'by_weight'
    BY_VOLUME = 'by_volume'
    BY_COST = 'by_cost'  # By FOB value
    EQUAL = 'equal'
    MANUAL = 'manual'


@dataclass
class AllocationLine:
    """Line item for cost allocation"""
    line_id: int
    quantity: Decimal
    weight_kg: Decimal
    volume_cbm: Decimal
    fob_value: Decimal
    
    # Allocated amounts (populated by allocator)
    allocated_amount: Decimal = Decimal('0')
    allocated_percentage: Decimal = Decimal('0')
    
    def to_dict(self) -> Dict:
        return {
            'line_id': self.line_id,
            'quantity': float(self.quantity),
            'weight_kg': float(self.weight_kg),
            'volume_cbm': float(self.volume_cbm),
            'fob_value': float(self.fob_value),
            'allocated_amount': float(self.allocated_amount),
            'allocated_percentage': float(self.allocated_percentage),
        }


class CostAllocator:
    """
    Cost Allocation Engine
    
    Implements all 6 allocation methods with precision handling
    and remainder distribution logic.
    """
    
    def __init__(self, total_cost: Decimal, lines: List[AllocationLine]):
        """
        Initialize allocator
        
        Args:
            total_cost: Total cost to allocate across lines
            lines: List of allocation line items
        """
        self.total_cost = Decimal(str(total_cost)).quantize(PRECISION)
        self.lines = lines
        self.errors: List[str] = []
        
    def allocate(self, method: AllocationMethod, 
                 manual_percentages: Optional[Dict[int, Decimal]] = None) -> List[AllocationLine]:
        """
        Allocate total cost using specified method
        
        Args:
            method: Allocation method to use
            manual_percentages: For MANUAL method, dict of line_id -> percentage
            
        Returns:
            List of lines with allocated amounts
        """
        if method == AllocationMethod.BY_QUANTITY:
            return self._allocate_by_quantity()
        elif method == AllocationMethod.BY_WEIGHT:
            return self._allocate_by_weight()
        elif method == AllocationMethod.BY_VOLUME:
            return self._allocate_by_volume()
        elif method == AllocationMethod.BY_COST:
            return self._allocate_by_cost()
        elif method == AllocationMethod.EQUAL:
            return self._allocate_equal()
        elif method == AllocationMethod.MANUAL:
            return self._allocate_manual(manual_percentages)
        else:
            raise ValueError(f"Unknown allocation method: {method}")
    
    def _allocate_by_quantity(self) -> List[AllocationLine]:
        """
        Allocate by quantity proportion
        
        Formula: allocation = total_cost × (line_qty / total_qty)
        """
        total_qty = sum(line.quantity for line in self.lines)
        
        if total_qty == 0:
            self.errors.append("Total quantity is zero, cannot allocate by quantity")
            return self.lines
        
        return self._distribute_proportionally(
            [line.quantity for line in self.lines],
            lambda line, pct: setattr(line, 'allocated_percentage', pct)
        )
    
    def _allocate_by_weight(self) -> List[AllocationLine]:
        """
        Allocate by weight proportion
        
        Formula: allocation = total_cost × (line_weight / total_weight)
        """
        total_weight = sum(line.weight_kg for line in self.lines)
        
        if total_weight == 0:
            self.errors.append("Total weight is zero, cannot allocate by weight")
            return self.lines
        
        return self._distribute_proportionally(
            [line.weight_kg for line in self.lines],
            lambda line, pct: setattr(line, 'allocated_percentage', pct)
        )
    
    def _allocate_by_volume(self) -> List[AllocationLine]:
        """
        Allocate by volume (CBM) proportion
        
        Formula: allocation = total_cost × (line_volume / total_volume)
        """
        total_volume = sum(line.volume_cbm for line in self.lines)
        
        if total_volume == 0:
            self.errors.append("Total volume is zero, cannot allocate by volume")
            return self.lines
        
        return self._distribute_proportionally(
            [line.volume_cbm for line in self.lines],
            lambda line, pct: setattr(line, 'allocated_percentage', pct)
        )
    
    def _allocate_by_cost(self) -> List[AllocationLine]:
        """
        Allocate by FOB value proportion
        
        Formula: allocation = total_cost × (line_fob / total_fob)
        """
        total_fob = sum(line.fob_value for line in self.lines)
        
        if total_fob == 0:
            self.errors.append("Total FOB value is zero, cannot allocate by cost")
            return self.lines
        
        return self._distribute_proportionally(
            [line.fob_value for line in self.lines],
            lambda line, pct: setattr(line, 'allocated_percentage', pct)
        )
    
    def _allocate_equal(self) -> List[AllocationLine]:
        """
        Allocate equally across all lines
        
        Formula: allocation = total_cost / number_of_lines
        """
        num_lines = len(self.lines)
        if num_lines == 0:
            self.errors.append("No lines to allocate to")
            return self.lines
        
        base_amount = (self.total_cost / num_lines).quantize(PRECISION)
        base_percentage = (Decimal('100') / num_lines).quantize(Decimal('0.01'))
        
        # Calculate remainder due to rounding
        remainder = self.total_cost - (base_amount * num_lines)
        
        for i, line in enumerate(self.lines):
            if i == 0:
                # First line takes the remainder
                line.allocated_amount = (base_amount + remainder).quantize(PRECISION)
            else:
                line.allocated_amount = base_amount
            
            line.allocated_percentage = base_percentage
        
        return self.lines
    
    def _allocate_manual(self, percentages: Optional[Dict[int, Decimal]]) -> List[AllocationLine]:
        """
        Allocate based on manual percentages
        
        Args:
            percentages: Dict of line_id -> percentage (sum must equal 100)
        """
        if not percentages:
            self.errors.append("Manual percentages not provided")
            return self.lines
        
        total_pct = sum(percentages.values())
        if abs(total_pct - Decimal('100')) > Decimal('0.01'):
            self.errors.append(f"Manual percentages sum to {total_pct}%, expected 100%")
            return self.lines
        
        allocated_total = Decimal('0')
        line_dict = {line.line_id: line for line in self.lines}
        
        for i, (line_id, pct) in enumerate(percentages.items()):
            if line_id not in line_dict:
                self.errors.append(f"Line ID {line_id} not found")
                continue
            
            line = line_dict[line_id]
            pct_decimal = Decimal(str(pct))
            line.allocated_percentage = pct_decimal
            
            if i == len(percentages) - 1:
                # Last line gets remainder
                line.allocated_amount = (self.total_cost - allocated_total).quantize(PRECISION)
            else:
                amount = (self.total_cost * pct_decimal / Decimal('100')).quantize(PRECISION)
                line.allocated_amount = amount
                allocated_total += amount
        
        return self.lines
    
    def _distribute_proportionally(
        self, 
        proportions: List[Decimal],
        percentage_setter
    ) -> List[AllocationLine]:
        """
        Helper method for proportional allocation
        
        Args:
            proportions: List of proportional values
            percentage_setter: Function to set percentage on line
        """
        total = sum(proportions)
        allocated_total = Decimal('0')
        
        for i, (line, prop) in enumerate(zip(self.lines, proportions)):
            if total > 0:
                percentage = (prop / total * Decimal('100')).quantize(Decimal('0.01'))
            else:
                percentage = Decimal('0')
            
            percentage_setter(line, percentage)
            
            if i == len(self.lines) - 1:
                # Last line gets remainder to ensure exact total
                line.allocated_amount = (self.total_cost - allocated_total).quantize(PRECISION)
            else:
                if total > 0:
                    amount = (self.total_cost * prop / total).quantize(PRECISION)
                else:
                    amount = Decimal('0')
                line.allocated_amount = amount
                allocated_total += amount
        
        return self.lines
    
    def validate_allocation(self) -> Tuple[bool, List[str]]:
        """
        Validate that allocation sums to total
        
        Returns:
            (is_valid, list_of_errors)
        """
        allocated_sum = sum(line.allocated_amount for line in self.lines)
        percentage_sum = sum(line.allocated_percentage for line in self.lines)
        
        errors = list(self.errors)
        
        if abs(allocated_sum - self.total_cost) > Decimal('0.01'):
            errors.append(
                f"Allocation sum ({allocated_sum}) != total cost ({self.total_cost})"
            )
        
        if abs(percentage_sum - Decimal('100')) > Decimal('0.1'):
            errors.append(
                f"Percentage sum ({percentage_sum}%) != 100%"
            )
        
        for line in self.lines:
            if line.allocated_amount < 0:
                errors.append(f"Line {line.line_id}: negative allocation")
        
        return len(errors) == 0, errors
    
    def get_allocation_summary(self) -> Dict:
        """
        Get summary of allocation
        """
        return {
            'total_cost': float(self.total_cost),
            'number_of_lines': len(self.lines),
            'allocated_sum': float(sum(line.allocated_amount for line in self.lines)),
            'percentage_sum': float(sum(line.allocated_percentage for line in self.lines)),
            'is_valid': self.validate_allocation()[0],
            'errors': self.errors,
            'lines': [line.to_dict() for line in self.lines]
        }


# ============================================================================
# MULTI-COST ALLOCATION
# ============================================================================

class MultiCostAllocator:
    """
    Handles allocation of multiple cost components with different methods
    """
    
    def __init__(self, lines: List[AllocationLine]):
        self.lines = lines
        self.allocations: Dict[str, Dict] = {}
    
    def add_cost_component(
        self, 
        name: str, 
        amount: Decimal, 
        method: AllocationMethod,
        manual_percentages: Optional[Dict[int, Decimal]] = None
    ) -> List[AllocationLine]:
        """
        Add and allocate a cost component
        
        Args:
            name: Name of cost component (e.g., 'freight', 'insurance')
            amount: Total amount to allocate
            method: Allocation method
            manual_percentages: For manual method
            
        Returns:
            Allocated lines
        """
        allocator = CostAllocator(amount, self.lines)
        allocated = allocator.allocate(method, manual_percentages)
        
        self.allocations[name] = {
            'amount': float(amount),
            'method': method.value,
            'allocation': {line.line_id: float(line.allocated_amount) for line in allocated},
            'is_valid': allocator.validate_allocation()[0],
            'errors': allocator.errors,
        }
        
        return allocated
    
    def get_total_per_line(self) -> Dict[int, Decimal]:
        """Get total allocated amount per line across all cost components"""
        totals = {}
        for line in self.lines:
            total = Decimal('0')
            for comp in self.allocations.values():
                total += Decimal(str(comp['allocation'].get(line.line_id, 0)))
            totals[line.line_id] = total
        return totals


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def example_allocation():
    """Example demonstrating all allocation methods"""
    
    # Create sample product lines
    lines = [
        AllocationLine(1, Decimal('1000'), Decimal('500'), Decimal('2.5'), Decimal('5000')),
        AllocationLine(2, Decimal('500'), Decimal('1500'), Decimal('5.0'), Decimal('8000')),
        AllocationLine(3, Decimal('800'), Decimal('800'), Decimal('2.5'), Decimal('2000')),
    ]
    
    total_cost = Decimal('100000')  # BDT 100,000 to allocate
    
    print("=" * 70)
    print("COST ALLOCATION EXAMPLES")
    print("=" * 70)
    print(f"\nTotal Cost: BDT {total_cost:,.2f}")
    print(f"Number of Lines: {len(lines)}")
    print("\nProduct Lines:")
    for line in lines:
        print(f"  Line {line.line_id}: Qty={line.quantity}, Weight={line.weight_kg}kg, "
              f"Volume={line.volume_cbm}cbm, FOB={line.fob_value}")
    
    # Example 1: By Quantity
    print("\n" + "=" * 70)
    print("METHOD 1: BY QUANTITY")
    print("=" * 70)
    allocator1 = CostAllocator(total_cost, [AllocationLine(**line.__dict__) for line in lines])
    result1 = allocator1.allocate(AllocationMethod.BY_QUANTITY)
    for line in result1:
        print(f"Line {line.line_id}: {line.allocated_percentage}% = BDT {line.allocated_amount:,.2f}")
    
    # Example 2: By Weight
    print("\n" + "=" * 70)
    print("METHOD 2: BY WEIGHT")
    print("=" * 70)
    allocator2 = CostAllocator(total_cost, [AllocationLine(**line.__dict__) for line in lines])
    result2 = allocator2.allocate(AllocationMethod.BY_WEIGHT)
    for line in result2:
        print(f"Line {line.line_id}: {line.allocated_percentage}% = BDT {line.allocated_amount:,.2f}")
    
    # Example 3: By Volume
    print("\n" + "=" * 70)
    print("METHOD 3: BY VOLUME")
    print("=" * 70)
    allocator3 = CostAllocator(total_cost, [AllocationLine(**line.__dict__) for line in lines])
    result3 = allocator3.allocate(AllocationMethod.BY_VOLUME)
    for line in result3:
        print(f"Line {line.line_id}: {line.allocated_percentage}% = BDT {line.allocated_amount:,.2f}")
    
    # Example 4: By Cost
    print("\n" + "=" * 70)
    print("METHOD 4: BY COST (FOB VALUE)")
    print("=" * 70)
    allocator4 = CostAllocator(total_cost, [AllocationLine(**line.__dict__) for line in lines])
    result4 = allocator4.allocate(AllocationMethod.BY_COST)
    for line in result4:
        print(f"Line {line.line_id}: {line.allocated_percentage}% = BDT {line.allocated_amount:,.2f}")
    
    # Example 5: Equal
    print("\n" + "=" * 70)
    print("METHOD 5: EQUAL DISTRIBUTION")
    print("=" * 70)
    allocator5 = CostAllocator(total_cost, [AllocationLine(**line.__dict__) for line in lines])
    result5 = allocator5.allocate(AllocationMethod.EQUAL)
    for line in result5:
        print(f"Line {line.line_id}: {line.allocated_percentage}% = BDT {line.allocated_amount:,.2f}")
    
    # Example 6: Manual
    print("\n" + "=" * 70)
    print("METHOD 6: MANUAL ALLOCATION")
    print("=" * 70)
    manual_pcts = {1: Decimal('50'), 2: Decimal('30'), 3: Decimal('20')}
    print(f"Manual Percentages: {manual_pcts}")
    allocator6 = CostAllocator(total_cost, [AllocationLine(**line.__dict__) for line in lines])
    result6 = allocator6.allocate(AllocationMethod.MANUAL, manual_pcts)
    for line in result6:
        print(f"Line {line.line_id}: {line.allocated_percentage}% = BDT {line.allocated_amount:,.2f}")
    
    # Multi-cost allocation example
    print("\n" + "=" * 70)
    print("MULTI-COST ALLOCATION EXAMPLE")
    print("=" * 70)
    multi = MultiCostAllocator([AllocationLine(**line.__dict__) for line in lines])
    
    # Freight by weight
    multi.add_cost_component('freight', Decimal('50000'), AllocationMethod.BY_WEIGHT)
    # Insurance by cost
    multi.add_cost_component('insurance', Decimal('15000'), AllocationMethod.BY_COST)
    # Documentation equal
    multi.add_cost_component('documentation', Decimal('5000'), AllocationMethod.EQUAL)
    
    print("\nCost Components:")
    for name, data in multi.allocations.items():
        print(f"  {name}: BDT {data['amount']:,.2f} ({data['method']})")
    
    print("\nTotal per Line:")
    totals = multi.get_total_per_line()
    for line_id, total in totals.items():
        print(f"  Line {line_id}: BDT {total:,.2f}")
    print(f"  Grand Total: BDT {sum(totals.values()):,.2f}")


if __name__ == "__main__":
    example_allocation()
```

### 3.3 Exchange Rate Application Algorithm

The module handles multiple exchange rates throughout the LC lifecycle. The following algorithm manages rate selection and application:

```python
# -*- coding: utf-8 -*-
"""
Exchange Rate Management for Landing Cost Calculation
Smart Distribution ERP
"""

from decimal import Decimal
from typing import Optional, Dict
from dataclasses import dataclass
from datetime import date
from enum import Enum


class ExchangeRateType(Enum):
    """Types of exchange rates in LC lifecycle"""
    LC_OPENING = 'lc_opening'      # Rate when LC was opened
    SHIPMENT = 'shipment'          # Rate on Bill of Lading date
    CUSTOMS = 'customs'            # Bangladesh Bank rate on customs clearance
    SETTLEMENT = 'settlement'      # Rate when payment was settled
    CURRENT = 'current'            # Current market rate


@dataclass
class ExchangeRate:
    """Exchange rate data structure"""
    rate_type: ExchangeRateType
    currency: str
    rate: Decimal  # BDT per unit foreign currency
    rate_date: date
    source: str    # Bangladesh Bank, Central Bank, etc.
    is_official: bool = True
    
    def to_bdt(self, foreign_amount: Decimal) -> Decimal:
        """Convert foreign amount to BDT"""
        return (Decimal(str(foreign_amount)) * self.rate).quantize(Decimal('0.01'))
    
    def to_foreign(self, bdt_amount: Decimal) -> Decimal:
        """Convert BDT amount to foreign currency"""
        if self.rate == 0:
            raise ValueError("Exchange rate cannot be zero")
        return (Decimal(str(bdt_amount)) / self.rate).quantize(Decimal('0.01'))


class ExchangeRateManager:
    """
    Manages exchange rates for landed cost calculation
    
    Supports multiple rates for different purposes:
    - LC Opening rate for LC amount verification
    - Shipment rate for initial cost estimation
    - Customs rate for official duty calculation (mandatory)
    - Settlement rate for final payment reconciliation
    """
    
    def __init__(self, currency: str = 'USD'):
        self.currency = currency
        self.rates: Dict[ExchangeRateType, ExchangeRate] = {}
        self.default_rate_type = ExchangeRateType.CUSTOMS
        
    def set_rate(self, rate: ExchangeRate):
        """Set an exchange rate"""
        self.rates[rate.rate_type] = rate
        
    def get_rate(self, rate_type: ExchangeRateType) -> Optional[ExchangeRate]:
        """Get exchange rate by type"""
        return self.rates.get(rate_type)
    
    def get_rate_for_calculation(self, 
                                  prefer_type: ExchangeRateType = None) -> ExchangeRate:
        """
        Get exchange rate for calculation
        
        Priority:
        1. Requested type if available
        2. Customs rate (mandatory for official calculation)
        3. Any available rate
        
        Raises:
            ValueError: If no rate is available
        """
        if prefer_type and prefer_type in self.rates:
            return self.rates[prefer_type]
        
        if ExchangeRateType.CUSTOMS in self.rates:
            return self.rates[ExchangeRateType.CUSTOMS]
        
        if self.rates:
            return list(self.rates.values())[0]
        
        raise ValueError(f"No exchange rate available for {self.currency}")
    
    def convert_to_bdt(self, 
                       foreign_amount: Decimal, 
                       rate_type: ExchangeRateType = None) -> Decimal:
        """Convert foreign amount to BDT using specified or default rate"""
        rate = self.get_rate_for_calculation(rate_type)
        return rate.to_bdt(foreign_amount)
    
    def get_rate_variance(self) -> Dict:
        """
        Calculate variance between different rates
        
        Returns variance analysis useful for FX risk assessment
        """
        if len(self.rates) < 2:
            return {'error': 'Need at least 2 rates for variance calculation'}
        
        rates_values = [r.rate for r in self.rates.values()]
        max_rate = max(rates_values)
        min_rate = min(rates_values)
        avg_rate = sum(rates_values) / len(rates_values)
        
        return {
            'max_rate': float(max_rate),
            'min_rate': float(min_rate),
            'avg_rate': float(avg_rate),
            'variance': float(max_rate - min_rate),
            'variance_pct': float((max_rate - min_rate) / min_rate * 100),
            'rates_count': len(self.rates),
        }


class LandingCostExchangeRateHandler:
    """
    High-level handler for exchange rate operations in landing cost
    """
    
    def __init__(self):
        self.managers: Dict[str, ExchangeRateManager] = {}
        
    def get_manager(self, currency: str) -> ExchangeRateManager:
        """Get or create exchange rate manager for currency"""
        if currency not in self.managers:
            self.managers[currency] = ExchangeRateManager(currency)
        return self.managers[currency]
    
    def apply_exchange_rates(self,
                            currency: str,
                            lc_opening_rate: Decimal,
                            lc_opening_date: date,
                            shipment_rate: Decimal,
                            bl_date: date,
                            customs_rate: Decimal,
                            customs_date: date,
                            settlement_rate: Optional[Decimal] = None,
                            settlement_date: Optional[date] = None):
        """
        Apply all exchange rates for an LC
        
        This is the main method to set up all rates for a landing cost calculation.
        """
        manager = self.get_manager(currency)
        
        # LC Opening Rate
        manager.set_rate(ExchangeRate(
            rate_type=ExchangeRateType.LC_OPENING,
            currency=currency,
            rate=Decimal(str(lc_opening_rate)),
            rate_date=lc_opening_date,
            source='LC Opening Bank'
        ))
        
        # Shipment Rate (B/L Date)
        manager.set_rate(ExchangeRate(
            rate_type=ExchangeRateType.SHIPMENT,
            currency=currency,
            rate=Decimal(str(shipment_rate)),
            rate_date=bl_date,
            source='Bangladesh Bank (B/L Date)'
        ))
        
        # Customs Rate (Mandatory for duty calculation)
        manager.set_rate(ExchangeRate(
            rate_type=ExchangeRateType.CUSTOMS,
            currency=currency,
            rate=Decimal(str(customs_rate)),
            rate_date=customs_date,
            source='Bangladesh Bank Official',
            is_official=True
        ))
        
        # Settlement Rate (if available)
        if settlement_rate and settlement_date:
            manager.set_rate(ExchangeRate(
                rate_type=ExchangeRateType.SETTLEMENT,
                currency=currency,
                rate=Decimal(str(settlement_rate)),
                rate_date=settlement_date,
                source='Settlement Bank'
            ))
        
        return manager


# ============================================================================
# EXCHANGE RATE USAGE IN CALCULATION
# ============================================================================

def calculate_with_exchange_rates():
    """
    Example: Complete calculation using multiple exchange rates
    """
    handler = LandingCostExchangeRateHandler()
    
    # Set up rates for an LC
    manager = handler.apply_exchange_rates(
        currency='USD',
        lc_opening_rate=Decimal('109.50'),
        lc_opening_date=date(2026, 1, 15),
        shipment_rate=Decimal('110.25'),
        bl_date=date(2026, 2, 1),
        customs_rate=Decimal('110.75'),  # This is used for duty calculation
        customs_date=date(2026, 2, 10),
        settlement_rate=Decimal('111.00'),
        settlement_date=date(2026, 2, 20)
    )
    
    # Get customs rate for duty calculation (mandatory)
    customs_rate = manager.get_rate(ExchangeRateType.CUSTOMS)
    print(f"Customs Rate: {customs_rate.rate} BDT/USD (Date: {customs_rate.rate_date})")
    
    # Calculate CIF in BDT
    cif_usd = Decimal('10000')
    cif_bdt = customs_rate.to_bdt(cif_usd)
    print(f"CIF Value: USD {cif_usd:,.2f} = BDT {cif_bdt:,.2f}")
    
    # Check rate variance
    variance = manager.get_rate_variance()
    print(f"\nRate Variance Analysis:")
    print(f"  Min Rate: {variance['min_rate']}")
    print(f"  Max Rate: {variance['max_rate']}")
    print(f"  Variance: {variance['variance']:.2f} ({variance['variance_pct']:.2f}%)")


if __name__ == "__main__":
    calculate_with_exchange_rates()
```

---

## 4. DATA MODELS (COMPLETE)

### 4.1 Model: landing.cost

This is the main landing cost document model that holds the header information and aggregates all cost components.

```python
# -*- coding: utf-8 -*-
"""
Landing Cost Module - Data Models
Smart Distribution ERP - Odoo 19
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from decimal import Decimal, ROUND_HALF_UP


class LandingCost(models.Model):
    """
    Landing Cost Document
    
    Main model for calculating and recording the total landed cost
    of imported goods. Integrates with LC Management, Purchase,
    Inventory, and Accounting modules.
    """
    _name = 'landing.cost'
    _description = 'Landing Cost Calculation'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'
    
    # =========================================================================
    # FIELDS - DOCUMENT HEADER
    # =========================================================================
    
    # Basic Information
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
        help='Unique reference number for this landing cost document'
    )
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('posted', 'Posted'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    date = fields.Date(
        string='Date',
        required=True,
        default=fields.Date.context_today,
        tracking=True
    )
    
    # LC Information
    lc_id = fields.Many2one(
        'lc.management',  # Reference to LC Management module
        string='Letter of Credit',
        required=True,
        tracking=True,
        domain=[('state', 'in', ['shipped', 'arrived', 'completed'])],
        help='Select the LC for which to calculate landed cost'
    )
    
    lc_number = fields.Char(
        string='LC Number',
        related='lc_id.lc_number',
        store=True,
        readonly=True
    )
    
    lc_date = fields.Date(
        string='LC Date',
        related='lc_id.date_issue',
        store=True,
        readonly=True
    )
    
    # Supplier Information
    partner_id = fields.Many2one(
        'res.partner',
        string='Supplier',
        related='lc_id.partner_id',
        store=True,
        readonly=True
    )
    
    partner_ref = fields.Char(
        string='Supplier Reference',
        help='Supplier invoice or proforma reference'
    )
    
    # Currency Information
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='lc_id.currency_id',
        store=True,
        readonly=True
    )
    
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Company Currency',
        related='company_id.currency_id',
        store=True,
        readonly=True
    )
    
    # Exchange Rates
    exchange_rate_lc_opening = fields.Float(
        string='LC Opening Rate',
        digits=(16, 4),
        help='Exchange rate when LC was opened'
    )
    
    exchange_rate_shipment = fields.Float(
        string='Shipment Rate (B/L Date)',
        digits=(16, 4),
        help='Exchange rate on Bill of Lading date'
    )
    
    exchange_rate_customs = fields.Float(
        string='Customs Rate',
        digits=(16, 4),
        required=True,
        help='Bangladesh Bank rate for customs assessment (mandatory)'
    )
    
    exchange_rate_settlement = fields.Float(
        string='Settlement Rate',
        digits=(16, 4),
        help='Exchange rate when LC payment was settled'
    )
    
    exchange_rate_used = fields.Selection([
        ('lc_opening', 'LC Opening Rate'),
        ('shipment', 'Shipment Rate'),
        ('customs', 'Customs Rate'),
        ('settlement', 'Settlement Rate'),
    ], string='Exchange Rate Used', default='customs', required=True)
    
    # Shipping Information
    bl_number = fields.Char(
        string='B/L Number',
        help='Bill of Lading number'
    )
    
    bl_date = fields.Date(
        string='B/L Date',
        help='Bill of Lading date'
    )
    
    vessel_name = fields.Char(
        string='Vessel Name',
        help='Name of vessel/airline'
    )
    
    port_of_loading = fields.Char(
        string='Port of Loading',
        help='Foreign port where goods were loaded'
    )
    
    port_of_discharge = fields.Selection([
        ('chittagong', 'Chittagong'),
        ('mongla', 'Mongla'),
        ('dhaka', 'Dhaka (Airport)'),
    ], string='Port of Discharge', default='chittagong')
    
    eta_date = fields.Date(
        string='ETA Date',
        help='Estimated Time of Arrival'
    )
    
    actual_arrival_date = fields.Date(
        string='Actual Arrival Date',
        help='Actual date of arrival at port'
    )
    
    # =========================================================================
    # FIELDS - COST COMPONENTS (PRE-ARRIVAL)
    # =========================================================================
    
    # FOB Value (Foreign Currency)
    fob_value_foreign = fields.Monetary(
        string='FOB Value (Foreign)',
        currency_field='currency_id',
        help='FOB value in supplier currency'
    )
    
    fob_value_bdt = fields.Monetary(
        string='FOB Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_fob_value_bdt',
        store=True
    )
    
    # Freight Costs
    freight_foreign = fields.Monetary(
        string='Freight (Foreign)',
        currency_field='currency_id',
        help='International freight cost in foreign currency'
    )
    
    freight_bdt = fields.Monetary(
        string='Freight (BDT)',
        currency_field='company_currency_id',
        compute='_compute_freight_bdt',
        store=True
    )
    
    freight_allocation_method = fields.Selection([
        ('by_quantity', 'By Quantity'),
        ('by_weight', 'By Weight'),
        ('by_volume', 'By Volume'),
        ('by_cost', 'By Current Cost'),
        ('equal', 'Equal'),
        ('manual', 'Manual'),
    ], string='Freight Allocation', default='by_weight')
    
    # Ocean Freight Surcharges
    baf_amount = fields.Monetary(
        string='BAF (Bunker Adjustment)',
        currency_field='company_currency_id',
        help='Fuel surcharge'
    )
    
    caf_amount = fields.Monetary(
        string='CAF (Currency Adjustment)',
        currency_field='company_currency_id',
        help='Currency fluctuation surcharge'
    )
    
    other_surcharges = fields.Monetary(
        string='Other Surcharges',
        currency_field='company_currency_id'
    )
    
    # Insurance
    insurance_foreign = fields.Monetary(
        string='Insurance (Foreign)',
        currency_field='currency_id',
        help='Marine insurance premium in foreign currency'
    )
    
    insurance_bdt = fields.Monetary(
        string='Insurance (BDT)',
        currency_field='company_currency_id',
        compute='_compute_insurance_bdt',
        store=True
    )
    
    insurance_allocation_method = fields.Selection([
        ('by_quantity', 'By Quantity'),
        ('by_weight', 'By Weight'),
        ('by_volume', 'By Volume'),
        ('by_cost', 'By Current Cost (FOB Value)'),
        ('equal', 'Equal'),
        ('manual', 'Manual'),
    ], string='Insurance Allocation', default='by_cost')
    
    # Foreign Side Charges
    foreign_port_handling = fields.Monetary(
        string='Foreign Port Handling',
        currency_field='company_currency_id'
    )
    
    foreign_documentation = fields.Monetary(
        string='Foreign Documentation',
        currency_field='company_currency_id'
    )
    
    foreign_customs_clearance = fields.Monetary(
        string='Foreign Customs Clearance',
        currency_field='company_currency_id'
    )
    
    other_foreign_charges = fields.Monetary(
        string='Other Foreign Charges',
        currency_field='company_currency_id'
    )
    
    # =========================================================================
    # FIELDS - CIF AND ASSESSABLE VALUE
    # =========================================================================
    
    cif_value_foreign = fields.Monetary(
        string='CIF Value (Foreign)',
        currency_field='currency_id',
        compute='_compute_cif',
        store=True
    )
    
    cif_value_bdt = fields.Monetary(
        string='CIF Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_cif',
        store=True
    )
    
    assessable_value = fields.Monetary(
        string='Assessable Value',
        currency_field='company_currency_id',
        compute='_compute_cif',
        store=True,
        help='CIF value in BDT - basis for duty calculation'
    )
    
    # =========================================================================
    # FIELDS - CUSTOMS DUTIES
    # =========================================================================
    
    # Customs Duty
    cd_amount = fields.Monetary(
        string='Customs Duty (CD)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Regulatory Duty
    rd_amount = fields.Monetary(
        string='Regulatory Duty (RD)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Supplementary Duty
    sd_amount = fields.Monetary(
        string='Supplementary Duty (SD)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # VAT
    vat_base = fields.Monetary(
        string='VAT Base',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    vat_amount = fields.Monetary(
        string='VAT (15%)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Advance Income Tax
    ait_amount = fields.Monetary(
        string='Advance Income Tax (AIT)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Advance Trade VAT
    atv_amount = fields.Monetary(
        string='Advance Trade VAT (ATV)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Anti-dumping Duty
    add_amount = fields.Monetary(
        string='Anti-dumping Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Specific Duty
    specific_duty_amount = fields.Monetary(
        string='Specific Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # Total Duties
    total_duties = fields.Monetary(
        string='Total Duties',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # =========================================================================
    # FIELDS - LOCAL CHARGES (BANGLADESH SIDE)
    # =========================================================================
    
    # Port Handling
    port_handling_charges = fields.Monetary(
        string='Port Handling Charges',
        currency_field='company_currency_id',
        help='Container handling at Chittagong/Mongla port'
    )
    
    # C&F Agent
    cnf_agent_fee = fields.Monetary(
        string='C&F Agent Fee',
        currency_field='company_currency_id'
    )
    
    cnf_agent_id = fields.Many2one(
        'res.partner',
        string='C&F Agent',
        domain=[('is_cnff_agent', '=', True)],
        help='Clearing and Forwarding agent'
    )
    
    # Customs Clearance
    customs_clearance_fee = fields.Monetary(
        string='Customs Clearance Fee',
        currency_field='company_currency_id'
    )
    
    document_processing_fee = fields.Monetary(
        string='Document Processing Fee',
        currency_field='company_currency_id'
    )
    
    examination_fee = fields.Monetary(
        string='Examination Fee',
        currency_field='company_currency_id',
        help='Physical inspection charges'
    )
    
    # Container/Demurrage
    container_detention = fields.Monetary(
        string='Container Detention',
        currency_field='company_currency_id'
    )
    
    demurrage_charges = fields.Monetary(
        string='Demurrage Charges',
        currency_field='company_currency_id'
    )
    
    # Transportation
    port_to_warehouse_freight = fields.Monetary(
        string='Port to Warehouse Freight',
        currency_field='company_currency_id'
    )
    
    unloading_charges = fields.Monetary(
        string='Unloading Charges',
        currency_field='company_currency_id'
    )
    
    # Other Local Charges
    fumigation_charges = fields.Monetary(
        string='Fumigation Charges',
        currency_field='company_currency_id'
    )
    
    laboratory_test_fee = fields.Monetary(
        string='Laboratory Test Fee',
        currency_field='company_currency_id',
        help='BSTI or other lab testing fees'
    )
    
    other_local_charges = fields.Monetary(
        string='Other Local Charges',
        currency_field='company_currency_id'
    )
    
    local_charges_notes = fields.Text(
        string='Local Charges Notes',
        help='Additional notes about local charges'
    )
    
    # Total Local Charges
    total_local_charges = fields.Monetary(
        string='Total Local Charges',
        currency_field='company_currency_id',
        compute='_compute_local_charges',
        store=True
    )
    
    local_charges_allocation_method = fields.Selection([
        ('by_quantity', 'By Quantity'),
        ('by_weight', 'By Weight'),
        ('by_volume', 'By Volume'),
        ('by_cost', 'By Current Cost'),
        ('equal', 'Equal'),
        ('manual', 'Manual'),
    ], string='Local Charges Allocation', default='by_weight')
    
    # =========================================================================
    # FIELDS - LC & BANKING CHARGES
    # =========================================================================
    
    # These are typically fetched from LC module
    lc_opening_commission = fields.Monetary(
        string='LC Opening Commission',
        currency_field='company_currency_id',
        help='Bank commission for opening LC'
    )
    
    lc_amendment_charges = fields.Monetary(
        string='LC Amendment Charges',
        currency_field='company_currency_id'
    )
    
    acceptance_commission = fields.Monetary(
        string='Acceptance Commission',
        currency_field='company_currency_id'
    )
    
    deferred_payment_interest = fields.Monetary(
        string='Deferred Payment Interest',
        currency_field='company_currency_id'
    )
    
    swift_charges = fields.Monetary(
        string='SWIFT Charges',
        currency_field='company_currency_id'
    )
    
    reimbursement_charges = fields.Monetary(
        string='Reimbursement Charges',
        currency_field='company_currency_id'
    )
    
    other_bank_charges = fields.Monetary(
        string='Other Bank Charges',
        currency_field='company_currency_id'
    )
    
    # Total LC Charges
    total_lc_charges = fields.Monetary(
        string='Total LC/Bank Charges',
        currency_field='company_currency_id',
        compute='_compute_lc_charges',
        store=True
    )
    
    lc_charges_allocation_method = fields.Selection([
        ('by_quantity', 'By Quantity'),
        ('by_weight', 'By Weight'),
        ('by_volume', 'By Volume'),
        ('by_cost', 'By Current Cost (FOB Value)'),
        ('equal', 'Equal'),
        ('manual', 'Manual'),
    ], string='LC Charges Allocation', default='by_cost')
    
    # =========================================================================
    # FIELDS - TOTALS
    # =========================================================================
    
    total_landed_cost = fields.Monetary(
        string='Total Landed Cost',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True,
        help='Sum of CIF + Duties + Local Charges + LC Charges'
    )
    
    cost_variance = fields.Monetary(
        string='Cost Variance',
        currency_field='company_currency_id',
        compute='_compute_variance',
        help='Difference from estimated cost'
    )
    
    variance_percentage = fields.Float(
        string='Variance %',
        compute='_compute_variance',
        digits=(5, 2)
    )
    
    # =========================================================================
    # FIELDS - ACCOUNTING
    # =========================================================================
    
    journal_id = fields.Many2one(
        'account.journal',
        string='Journal',
        default=lambda self: self.env['account.journal'].search([('type', '=', 'general')], limit=1),
        help='Journal for posting landed cost entries'
    )
    
    account_move_id = fields.Many2one(
        'account.move',
        string='Journal Entry',
        readonly=True,
        copy=False,
        help='Auto-generated journal entry for landed cost'
    )
    
    move_state = fields.Selection(
        related='account_move_id.state',
        string='Journal Status',
        readonly=True
    )
    
    # =========================================================================
    # FIELDS - RELATIONS
    # =========================================================================
    
    line_ids = fields.One2many(
        'landing.cost.line',
        'landing_cost_id',
        string='Product Lines',
        copy=True
    )
    
    component_ids = fields.One2many(
        'landing.cost.component',
        'landing_cost_id',
        string='Cost Components',
        copy=True
    )
    
    purchase_order_ids = fields.Many2many(
        'purchase.order',
        string='Purchase Orders',
        help='Related purchase orders'
    )
    
    stock_picking_ids = fields.Many2many(
        'stock.picking',
        string='Receipts',
        help='Related stock receipts'
    )
    
    # =========================================================================
    # FIELDS - COMPANY & USER
    # =========================================================================
    
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )
    
    user_id = fields.Many2one(
        'res.users',
        string='Responsible',
        default=lambda self: self.env.user
    )
    
    # =========================================================================
    # FIELDS - NOTES & ATTACHMENTS
    # =========================================================================
    
    notes = fields.Text(
        string='Notes',
        help='Additional notes about this landing cost'
    )
    
    internal_notes = fields.Text(
        string='Internal Notes',
        help='Internal notes (not visible to suppliers)'
    )
    
    attachment_ids = fields.Many2many(
        'ir.attachment',
        string='Attachments',
        help='Supporting documents (customs assessment, receipts, etc.)'
    )
    
    # =========================================================================
    # COMPUTE METHODS
    # =========================================================================
    
    @api.depends('fob_value_foreign', 'exchange_rate_customs')
    def _compute_fob_value_bdt(self):
        """Convert FOB value to BDT"""
        for record in self:
            if record.fob_value_foreign and record.exchange_rate_customs:
                record.fob_value_bdt = record.fob_value_foreign * record.exchange_rate_customs
            else:
                record.fob_value_bdt = 0
    
    @api.depends('freight_foreign', 'exchange_rate_customs')
    def _compute_freight_bdt(self):
        """Convert freight to BDT"""
        for record in self:
            if record.freight_foreign and record.exchange_rate_customs:
                record.freight_bdt = record.freight_foreign * record.exchange_rate_customs
            else:
                record.freight_bdt = 0
    
    @api.depends('insurance_foreign', 'exchange_rate_customs')
    def _compute_insurance_bdt(self):
        """Convert insurance to BDT"""
        for record in self:
            if record.insurance_foreign and record.exchange_rate_customs:
                record.insurance_bdt = record.insurance_foreign * record.exchange_rate_customs
            else:
                record.insurance_bdt = 0
    
    @api.depends('fob_value_foreign', 'freight_foreign', 'insurance_foreign',
                 'exchange_rate_customs')
    def _compute_cif(self):
        """Calculate CIF and Assessable Value"""
        for record in self:
            # CIF in foreign currency
            record.cif_value_foreign = (
                record.fob_value_foreign + 
                record.freight_foreign + 
                record.insurance_foreign
            )
            
            # CIF and Assessable Value in BDT
            if record.exchange_rate_customs:
                record.cif_value_bdt = record.cif_value_foreign * record.exchange_rate_customs
                record.assessable_value = record.cif_value_bdt  # Base for duty calculation
            else:
                record.cif_value_bdt = 0
                record.assessable_value = 0
    
    @api.depends('line_ids.cd_amount', 'line_ids.rd_amount', 'line_ids.sd_amount',
                 'line_ids.vat_amount', 'line_ids.ait_amount', 'line_ids.atv_amount',
                 'line_ids.add_amount', 'line_ids.specific_duty_amount')
    def _compute_duties(self):
        """Compute total duties from line totals"""
        for record in self:
            record.cd_amount = sum(record.line_ids.mapped('cd_amount'))
            record.rd_amount = sum(record.line_ids.mapped('rd_amount'))
            record.sd_amount = sum(record.line_ids.mapped('sd_amount'))
            record.vat_amount = sum(record.line_ids.mapped('vat_amount'))
            record.ait_amount = sum(record.line_ids.mapped('ait_amount'))
            record.atv_amount = sum(record.line_ids.mapped('atv_amount'))
            record.add_amount = sum(record.line_ids.mapped('add_amount'))
            record.specific_duty_amount = sum(record.line_ids.mapped('specific_duty_amount'))
            
            # VAT Base = AV + CD + RD + SD
            record.vat_base = (
                record.assessable_value + 
                record.cd_amount + 
                record.rd_amount + 
                record.sd_amount
            )
            
            # Total duties
            record.total_duties = (
                record.cd_amount +
                record.rd_amount +
                record.sd_amount +
                record.vat_amount +
                record.ait_amount +
                record.atv_amount +
                record.add_amount +
                record.specific_duty_amount
            )
    
    @api.depends('port_handling_charges', 'cnf_agent_fee', 'customs_clearance_fee',
                 'document_processing_fee', 'examination_fee', 'container_detention',
                 'demurrage_charges', 'port_to_warehouse_freight', 'unloading_charges',
                 'fumigation_charges', 'laboratory_test_fee', 'other_local_charges')
    def _compute_local_charges(self):
        """Compute total local charges"""
        for record in self:
            record.total_local_charges = (
                record.port_handling_charges +
                record.cnf_agent_fee +
                record.customs_clearance_fee +
                record.document_processing_fee +
                record.examination_fee +
                record.container_detention +
                record.demurrage_charges +
                record.port_to_warehouse_freight +
                record.unloading_charges +
                record.fumigation_charges +
                record.laboratory_test_fee +
                record.other_local_charges
            )
    
    @api.depends('lc_opening_commission', 'lc_amendment_charges', 'acceptance_commission',
                 'deferred_payment_interest', 'swift_charges', 'reimbursement_charges',
                 'other_bank_charges')
    def _compute_lc_charges(self):
        """Compute total LC/banking charges"""
        for record in self:
            record.total_lc_charges = (
                record.lc_opening_commission +
                record.lc_amendment_charges +
                record.acceptance_commission +
                record.deferred_payment_interest +
                record.swift_charges +
                record.reimbursement_charges +
                record.other_bank_charges
            )
    
    @api.depends('cif_value_bdt', 'total_duties', 'total_local_charges', 'total_lc_charges')
    def _compute_totals(self):
        """Compute total landed cost"""
        for record in self:
            record.total_landed_cost = (
                record.cif_value_bdt +
                record.total_duties +
                record.total_local_charges +
                record.total_lc_charges
            )
    
    @api.depends('total_landed_cost', 'lc_id')
    def _compute_variance(self):
        """Compute variance from estimated landed cost"""
        for record in self:
            # This would compare with estimated cost from LC
            # For now, set to 0
            record.cost_variance = 0
            record.variance_percentage = 0
    
    # =========================================================================
    # CONSTRAINTS & VALIDATIONS
    # =========================================================================
    
    @api.constrains('exchange_rate_customs')
    def _check_exchange_rate(self):
        """Validate exchange rate is reasonable"""
        for record in self:
            if record.exchange_rate_customs <= 0:
                raise ValidationError(_('Customs exchange rate must be positive'))
            if record.exchange_rate_customs > 500:
                raise ValidationError(_('Customs exchange rate seems too high (>500)'))
    
    @api.constrains('lc_id')
    def _check_lc_status(self):
        """Validate LC status"""
        for record in self:
            if record.lc_id and record.lc_id.state not in ['shipped', 'arrived', 'completed']:
                raise ValidationError(_(
                    'LC must be in Shipped, Arrived, or Completed status to create landing cost'
                ))
    
    # =========================================================================
    # ONCHANGE METHODS
    # =========================================================================
    
    @api.onchange('lc_id')
    def _onchange_lc_id(self):
        """Auto-populate fields from LC"""
        if self.lc_id:
            # Copy exchange rates from LC
            self.exchange_rate_lc_opening = self.lc_id.exchange_rate or 0
            # Fetch LC charges
            self.lc_opening_commission = self.lc_id.opening_commission or 0
            self.swift_charges = self.lc_id.swift_charge or 0
            
    # =========================================================================
    # ACTION METHODS
    # =========================================================================
    
    def action_calculate(self):
        """Calculate landed cost for all lines"""
        self.ensure_one()
        for line in self.line_ids:
            line.calculate_landed_cost()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Success'),
                'message': _('Landed cost calculated successfully'),
                'type': 'success',
            }
        }
    
    def action_submit_for_approval(self):
        """Submit landing cost for approval"""
        self.ensure_one()
        if not self.line_ids:
            raise UserError(_('Please add at least one product line'))
        if self.exchange_rate_customs <= 0:
            raise UserError(_('Please enter customs exchange rate'))
        
        self.write({'state': 'pending'})
        
        # Notify approvers
        # Implementation depends on your approval workflow
        
    def action_approve(self):
        """Approve landing cost"""
        self.ensure_one()
        self.write({'state': 'approved'})
        
        # Auto-post if configured
        self.action_post()
        
    def action_reject(self):
        """Reject landing cost and return to draft"""
        self.ensure_one()
        self.write({'state': 'draft'})
        
    def action_post(self):
        """Post landing cost - update inventory and create journal entries"""
        self.ensure_one()
        
        if self.state != 'approved':
            raise UserError(_('Landing cost must be approved before posting'))
        
        # Create journal entries
        self._create_journal_entries()
        
        # Update product costs
        self._update_product_costs()
        
        # Update stock valuation layers
        self._update_stock_valuation()
        
        self.write({'state': 'posted'})
        
    def action_cancel(self):
        """Cancel landing cost"""
        self.ensure_one()
        if self.state == 'posted':
            raise UserError(_('Cannot cancel a posted landing cost. Please create a reversal.'))
        self.write({'state': 'cancelled'})
        
    def action_draft(self):
        """Reset to draft"""
        self.ensure_one()
        if self.state == 'posted':
            raise UserError(_('Cannot reset a posted landing cost to draft'))
        self.write({'state': 'draft'})
        
    def action_fetch_lc_charges(self):
        """Fetch bank charges from LC module"""
        self.ensure_one()
        if not self.lc_id:
            raise UserError(_('Please select an LC first'))
        
        # Fetch charges from LC
        self.lc_opening_commission = self.lc_id.opening_commission or 0
        self.swift_charges = self.lc_id.swift_charge or 0
        # Fetch other charges as applicable
        
    # =========================================================================
    # BUSINESS LOGIC METHODS
    # =========================================================================
    
    def _create_journal_entries(self):
        """Create accounting journal entries for landed cost"""
        self.ensure_one()
        
        move_lines = []
        
        # Entry 1: Inventory capitalization per product
        for line in self.line_ids:
            if line.total_landed_cost > 0:
                # Debit: Inventory Asset
                move_lines.append({
                    'name': f'Landed Cost - {line.product_id.name}',
                    'debit': line.total_landed_cost,
                    'credit': 0,
                    'account_id': line.product_id.categ_id.property_stock_valuation_account_id.id,
                    'product_id': line.product_id.id,
                })
        
        # Entry 2: Credit to clearing accounts (simplified)
        # Credit: Inventory Clearing Account (temporary)
        clearing_account = self.env['account.account'].search([
            ('code', '=', '131000')  # Adjust based on your chart of accounts
        ], limit=1)
        
        if clearing_account and self.total_landed_cost > 0:
            move_lines.append({
                'name': 'Landed Cost Clearing',
                'debit': 0,
                'credit': self.total_landed_cost,
                'account_id': clearing_account.id,
            })
        
        # Create the move
        if move_lines:
            move_vals = {
                'journal_id': self.journal_id.id,
                'date': self.date,
                'ref': self.name,
                'line_ids': [(0, 0, line) for line in move_lines],
            }
            move = self.env['account.move'].create(move_vals)
            self.account_move_id = move.id
            move.action_post()
    
    def _update_product_costs(self):
        """Update product standard prices"""
        self.ensure_one()
        for line in self.line_ids:
            if line.per_unit_cost > 0:
                line.product_id.standard_price = line.per_unit_cost
    
    def _update_stock_valuation(self):
        """Update stock valuation layers"""
        self.ensure_one()
        # Implementation depends on your inventory valuation method
        # This creates stock.valuation.layer records for the received goods
    
    # =========================================================================
    # CRUD METHODS
    # =========================================================================
    
    @api.model_create_multi
    def create(self, vals_list):
        """Override create to generate sequence number"""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('landing.cost') or _('New')
        return super(LandingCost, self).create(vals_list)
    
    def copy(self, default=None):
        """Override copy to reset state and reference"""
        default = dict(default or {})
        default.update({
            'name': _('New'),
            'state': 'draft',
            'account_move_id': False,
        })
        return super(LandingCost, self).copy(default)
    
    def unlink(self):
        """Prevent deletion of posted landing costs"""
        for record in self:
            if record.state == 'posted':
                raise UserError(_('Cannot delete a posted landing cost'))
        return super(LandingCost, self).unlink()
    
    # =========================================================================
    # SQL CONSTRAINTS
    # =========================================================================
    
    _sql_constraints = [
        ('name_uniq', 'unique(name, company_id)', 'Landing Cost reference must be unique per company!'),
    ]
```

This completes the first part of the comprehensive Technical Specification Document. The document now includes:

1. **Module Overview** - Business context, methodology, success criteria
2. **Functional Specifications** - Complete process flow, cost components, allocation methods
3. **Calculation Algorithms** - Complete Python code for duty calculation, allocation, and exchange rate handling
4. **Data Models** - Complete `landing.cost` model with all fields, methods, and constraints

Let me continue with the remaining sections in the next part.


### 4.2 Model: landing.cost.line

The landing cost line model represents individual product lines within a landing cost document, containing product-specific cost breakdowns.

```python
# -*- coding: utf-8 -*-
"""
Landing Cost Line Model
Product-wise cost breakdown for landing cost calculation
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from decimal import Decimal, ROUND_HALF_UP


class LandingCostLine(models.Model):
    """
    Landing Cost Line
    
    Represents a single product line in a landing cost calculation.
    Contains product-specific cost allocations and duty calculations.
    """
    _name = 'landing.cost.line'
    _description = 'Landing Cost Line'
    _order = 'sequence, id'
    
    # =========================================================================
    # FIELDS - HEADER
    # =========================================================================
    
    sequence = fields.Integer(
        string='Sequence',
        default=10
    )
    
    landing_cost_id = fields.Many2one(
        'landing.cost',
        string='Landing Cost',
        required=True,
        ondelete='cascade'
    )
    
    state = fields.Selection(
        related='landing_cost_id.state',
        string='Status',
        store=True
    )
    
    # =========================================================================
    # FIELDS - PRODUCT INFORMATION
    # =========================================================================
    
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain=[('type', '=', 'product')],
        help='Product for which to calculate landed cost'
    )
    
    product_name = fields.Char(
        string='Product Name',
        related='product_id.name',
        store=True,
        readonly=True
    )
    
    product_code = fields.Char(
        string='Product Code',
        related='product_id.default_code',
        store=True,
        readonly=True
    )
    
    hs_code_id = fields.Many2one(
        'hs.code',
        string='HS Code',
        domain="[('product_ids', 'in', [product_id])]",
        help='Harmonized System code for customs classification'
    )
    
    hs_code = fields.Char(
        string='HS Code',
        related='hs_code_id.code',
        store=True,
        readonly=True
    )
    
    # =========================================================================
    # FIELDS - QUANTITY & MEASUREMENTS
    # =========================================================================
    
    quantity = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
        digits='Product Unit of Measure',
        help='Quantity of product'
    )
    
    uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        related='product_id.uom_id',
        store=True,
        readonly=True
    )
    
    weight_kg = fields.Float(
        string='Weight (kg)',
        digits=(16, 3),
        help='Total weight in kilograms'
    )
    
    weight_per_unit = fields.Float(
        string='Weight per Unit (kg)',
        compute='_compute_weight_per_unit',
        store=True
    )
    
    volume_cbm = fields.Float(
        string='Volume (CBM)',
        digits=(16, 3),
        help='Total volume in cubic meters'
    )
    
    volume_per_unit = fields.Float(
        string='Volume per Unit (CBM)',
        compute='_compute_volume_per_unit',
        store=True
    )
    
    # =========================================================================
    # FIELDS - FOREIGN VALUE
    # =========================================================================
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='landing_cost_id.currency_id',
        store=True,
        readonly=True
    )
    
    company_currency_id = fields.Many2one(
        'res.currency',
        string='Company Currency',
        related='landing_cost_id.company_currency_id',
        store=True,
        readonly=True
    )
    
    fob_price_foreign = fields.Monetary(
        string='FOB Price (Foreign)',
        currency_field='currency_id',
        help='FOB price per unit in foreign currency'
    )
    
    fob_value_foreign = fields.Monetary(
        string='FOB Value (Foreign)',
        currency_field='currency_id',
        compute='_compute_fob',
        store=True
    )
    
    fob_value_bdt = fields.Monetary(
        string='FOB Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_fob',
        store=True
    )
    
    # =========================================================================
    # FIELDS - ALLOCATED COSTS (FROM HEADER)
    # =========================================================================
    
    # Freight (allocated from header freight)
    freight_allocated = fields.Monetary(
        string='Freight Allocated',
        currency_field='company_currency_id',
        help='Freight cost allocated to this line'
    )
    
    # Insurance (allocated from header insurance)
    insurance_allocated = fields.Monetary(
        string='Insurance Allocated',
        currency_field='company_currency_id',
        help='Insurance cost allocated to this line'
    )
    
    # Foreign charges (allocated)
    foreign_charges_allocated = fields.Monetary(
        string='Foreign Charges Allocated',
        currency_field='company_currency_id',
        help='Foreign side charges allocated to this line'
    )
    
    # =========================================================================
    # FIELDS - CIF VALUE
    # =========================================================================
    
    cif_value_foreign = fields.Monetary(
        string='CIF Value (Foreign)',
        currency_field='currency_id',
        compute='_compute_cif',
        store=True
    )
    
    cif_value_bdt = fields.Monetary(
        string='CIF Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_cif',
        store=True
    )
    
    # =========================================================================
    # FIELDS - ASSESSABLE VALUE & DUTIES
    # =========================================================================
    
    assessable_value = fields.Monetary(
        string='Assessable Value',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        help='CIF value in BDT for duty calculation'
    )
    
    # Duty Rates (from HS Code)
    cd_rate = fields.Float(
        string='CD Rate %',
        related='hs_code_id.cd_rate',
        store=True,
        readonly=True
    )
    
    rd_rate = fields.Float(
        string='RD Rate %',
        related='hs_code_id.rd_rate',
        store=True,
        readonly=True
    )
    
    sd_rate = fields.Float(
        string='SD Rate %',
        related='hs_code_id.sd_rate',
        store=True,
        readonly=True
    )
    
    vat_rate = fields.Float(
        string='VAT Rate %',
        related='hs_code_id.vat_rate',
        store=True,
        readonly=True
    )
    
    ait_rate = fields.Float(
        string='AIT Rate %',
        related='hs_code_id.ait_rate',
        store=True,
        readonly=True
    )
    
    atv_rate = fields.Float(
        string='ATV Rate %',
        related='hs_code_id.atv_rate',
        store=True,
        readonly=True
    )
    
    # Duty Amounts
    cd_amount = fields.Monetary(
        string='Customs Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    rd_amount = fields.Monetary(
        string='Regulatory Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    sd_amount = fields.Monetary(
        string='Supplementary Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    vat_base = fields.Monetary(
        string='VAT Base',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    vat_amount = fields.Monetary(
        string='VAT',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    ait_amount = fields.Monetary(
        string='Advance Income Tax',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    atv_amount = fields.Monetary(
        string='Advance Trade VAT',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    add_amount = fields.Monetary(
        string='Anti-dumping Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    specific_duty_amount = fields.Monetary(
        string='Specific Duty',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    total_duties = fields.Monetary(
        string='Total Duties',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True
    )
    
    # =========================================================================
    # FIELDS - LOCAL & LC CHARGES (ALLOCATED)
    # =========================================================================
    
    local_charges_allocated = fields.Monetary(
        string='Local Charges Allocated',
        currency_field='company_currency_id',
        help='Local charges allocated to this line'
    )
    
    lc_charges_allocated = fields.Monetary(
        string='LC Charges Allocated',
        currency_field='company_currency_id',
        help='LC/banking charges allocated to this line'
    )
    
    # =========================================================================
    # FIELDS - TOTALS
    # =========================================================================
    
    total_landed_cost = fields.Monetary(
        string='Total Landed Cost',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True
    )
    
    per_unit_cost = fields.Monetary(
        string='Per Unit Cost',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True,
        help='Total landed cost per unit (for inventory valuation)'
    )
    
    per_unit_cost_variance = fields.Float(
        string='Cost Variance %',
        compute='_compute_variance',
        digits=(5, 2),
        help='Variance from current product cost'
    )
    
    # =========================================================================
    # FIELDS - PURCHASE & INVENTORY REFERENCE
    # =========================================================================
    
    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
        help='Related purchase order'
    )
    
    purchase_order_line_id = fields.Many2one(
        'purchase.order.line',
        string='PO Line',
        help='Related purchase order line'
    )
    
    po_price_unit = fields.Monetary(
        string='PO Unit Price',
        currency_field='currency_id',
        related='purchase_order_line_id.price_unit',
        readonly=True
    )
    
    stock_move_id = fields.Many2one(
        'stock.move',
        string='Stock Move',
        help='Related stock receipt move'
    )
    
    # =========================================================================
    # COMPUTE METHODS
    # =========================================================================
    
    @api.depends('weight_kg', 'quantity')
    def _compute_weight_per_unit(self):
        """Compute weight per unit"""
        for line in self:
            if line.quantity:
                line.weight_per_unit = line.weight_kg / line.quantity
            else:
                line.weight_per_unit = 0
    
    @api.depends('volume_cbm', 'quantity')
    def _compute_volume_per_unit(self):
        """Compute volume per unit"""
        for line in self:
            if line.quantity:
                line.volume_per_unit = line.volume_cbm / line.quantity
            else:
                line.volume_per_unit = 0
    
    @api.depends('quantity', 'fob_price_foreign', 'landing_cost_id.exchange_rate_customs')
    def _compute_fob(self):
        """Compute FOB values"""
        for line in self:
            line.fob_value_foreign = line.quantity * line.fob_price_foreign
            if line.landing_cost_id.exchange_rate_customs:
                line.fob_value_bdt = line.fob_value_foreign * line.landing_cost_id.exchange_rate_customs
            else:
                line.fob_value_bdt = 0
    
    @api.depends('fob_value_foreign', 'freight_allocated', 'insurance_allocated',
                 'landing_cost_id.exchange_rate_customs')
    def _compute_cif(self):
        """Compute CIF values"""
        for line in self:
            # CIF in foreign currency (approximate - freight/insurance are in BDT)
            # For accurate calculation, we should convert freight/insurance back to foreign
            exchange_rate = line.landing_cost_id.exchange_rate_customs or 1
            freight_foreign = line.freight_allocated / exchange_rate if exchange_rate else 0
            insurance_foreign = line.insurance_allocated / exchange_rate if exchange_rate else 0
            
            line.cif_value_foreign = line.fob_value_foreign + freight_foreign + insurance_foreign
            line.cif_value_bdt = line.fob_value_bdt + line.freight_allocated + line.insurance_allocated
    
    @api.depends('cif_value_bdt', 'hs_code_id', 'quantity')
    def _compute_duties(self):
        """Compute all duties using Bangladesh Customs calculation"""
        for line in self:
            # Assessable Value = CIF in BDT
            line.assessable_value = line.cif_value_bdt
            
            if not line.hs_code_id:
                # No HS code - no duties calculated
                line.cd_amount = 0
                line.rd_amount = 0
                line.sd_amount = 0
                line.vat_base = line.assessable_value
                line.vat_amount = 0
                line.ait_amount = 0
                line.atv_amount = 0
                line.add_amount = 0
                line.specific_duty_amount = 0
                line.total_duties = 0
                continue
            
            # Get rates from HS code
            cd_rate = line.hs_code_id.cd_rate / 100 if line.hs_code_id.cd_rate else 0
            rd_rate = line.hs_code_id.rd_rate / 100 if line.hs_code_id.rd_rate else 0
            sd_rate = line.hs_code_id.sd_rate / 100 if line.hs_code_id.sd_rate else 0
            vat_rate = line.hs_code_id.vat_rate / 100 if line.hs_code_id.vat_rate else 0.15
            ait_rate = line.hs_code_id.ait_rate / 100 if line.hs_code_id.ait_rate else 0
            atv_rate = line.hs_code_id.atv_rate / 100 if line.hs_code_id.atv_rate else 0
            add_rate = line.hs_code_id.add_rate / 100 if line.hs_code_id.add_rate else 0
            
            # Calculate duties using Decimal for precision
            av = Decimal(str(line.assessable_value))
            
            # Step 3: Customs Duty
            cd = (av * Decimal(str(cd_rate))).quantize(Decimal('0.01'))
            line.cd_amount = float(cd)
            
            # Step 4: Regulatory Duty
            rd = (av * Decimal(str(rd_rate))).quantize(Decimal('0.01'))
            line.rd_amount = float(rd)
            
            # Step 5: Supplementary Duty (cascading)
            sd_base = av + cd + rd
            sd = (sd_base * Decimal(str(sd_rate))).quantize(Decimal('0.01'))
            line.sd_amount = float(sd)
            
            # Step 6 & 7: VAT
            vat_base = av + cd + rd + sd
            line.vat_base = float(vat_base)
            vat = (vat_base * Decimal(str(vat_rate))).quantize(Decimal('0.01'))
            line.vat_amount = float(vat)
            
            # Step 8: Advance Income Tax
            ait = (av * Decimal(str(ait_rate))).quantize(Decimal('0.01'))
            line.ait_amount = float(ait)
            
            # Step 9: Advance Trade VAT
            atv_base = av + cd + rd + sd + vat + ait
            atv = (atv_base * Decimal(str(atv_rate))).quantize(Decimal('0.01'))
            line.atv_amount = float(atv)
            
            # Anti-dumping Duty
            add = (av * Decimal(str(add_rate))).quantize(Decimal('0.01'))
            line.add_amount = float(add)
            
            # Specific Duty
            if line.hs_code_id.specific_duty and line.quantity:
                specific = (Decimal(str(line.quantity)) * Decimal(str(line.hs_code_id.specific_duty)))
                line.specific_duty_amount = float(specific.quantize(Decimal('0.01')))
            else:
                line.specific_duty_amount = 0
            
            # Total Duties
            line.total_duties = (
                line.cd_amount + line.rd_amount + line.sd_amount +
                line.vat_amount + line.ait_amount + line.atv_amount +
                line.add_amount + line.specific_duty_amount
            )
    
    @api.depends('cif_value_bdt', 'total_duties', 'local_charges_allocated', 'lc_charges_allocated')
    def _compute_totals(self):
        """Compute total landed cost and per unit cost"""
        for line in self:
            line.total_landed_cost = (
                line.cif_value_bdt +
                line.total_duties +
                line.local_charges_allocated +
                line.lc_charges_allocated
            )
            
            if line.quantity:
                line.per_unit_cost = line.total_landed_cost / line.quantity
            else:
                line.per_unit_cost = 0
    
    @api.depends('per_unit_cost', 'product_id')
    def _compute_variance(self):
        """Compute variance from current product standard price"""
        for line in self:
            if line.product_id and line.product_id.standard_price:
                current_cost = line.product_id.standard_price
                if current_cost > 0:
                    variance = ((line.per_unit_cost - current_cost) / current_cost) * 100
                    line.per_unit_cost_variance = variance
                else:
                    line.per_unit_cost_variance = 0
            else:
                line.per_unit_cost_variance = 0
    
    # =========================================================================
    # ONCHANGE METHODS
    # =========================================================================
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Auto-populate fields from product"""
        if self.product_id:
            self.hs_code_id = self.product_id.hs_code_id
            self.weight_kg = self.product_id.weight * self.quantity if self.quantity else 0
            self.volume_cbm = self.product_id.volume * self.quantity if self.quantity else 0
            self.fob_price_foreign = self.product_id.standard_price
    
    @api.onchange('quantity', 'weight_per_unit')
    def _onchange_quantity_weight(self):
        """Update total weight when quantity changes"""
        if self.quantity and self.weight_per_unit:
            self.weight_kg = self.quantity * self.weight_per_unit
    
    @api.onchange('quantity', 'volume_per_unit')
    def _onchange_quantity_volume(self):
        """Update total volume when quantity changes"""
        if self.quantity and self.volume_per_unit:
            self.volume_cbm = self.quantity * self.volume_per_unit
    
    # =========================================================================
    # ACTION METHODS
    # =========================================================================
    
    def calculate_landed_cost(self):
        """Calculate landed cost for this line"""
        # Trigger all compute methods
        self._compute_fob()
        self._compute_cif()
        self._compute_duties()
        self._compute_totals()
        return True
    
    # =========================================================================
    # CONSTRAINTS
    # =========================================================================
    
    @api.constrains('quantity')
    def _check_quantity(self):
        """Validate quantity is positive"""
        for line in self:
            if line.quantity <= 0:
                raise ValidationError(_('Quantity must be positive'))
    
    _sql_constraints = [
        ('positive_quantity', 'CHECK(quantity > 0)', 'Quantity must be positive!'),
    ]
```

### 4.3 Model: hs.code

The HS Code master model stores Bangladesh customs duty rates for each HS Code.

```python
# -*- coding: utf-8 -*-
"""
HS Code Master Model
Harmonized System codes with Bangladesh customs duty rates
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
import re


class HSCode(models.Model):
    """
    HS Code Master
    
    Stores Harmonized System codes with Bangladesh-specific duty rates.
    HS codes are used for customs classification and duty calculation.
    """
    _name = 'hs.code'
    _description = 'HS Code'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'code'
    
    # =========================================================================
    # FIELDS - BASIC INFORMATION
    # =========================================================================
    
    code = fields.Char(
        string='HS Code',
        required=True,
        index=True,
        help='8-digit HS code (Bangladesh format)'
    )
    
    name = fields.Char(
        string='Description',
        required=True,
        translate=True
    )
    
    description_local = fields.Char(
        string='Local Description',
        translate=True,
        help='Description in local language (Bengali)'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True
    )
    
    # =========================================================================
    # FIELDS - CLASSIFICATION
    # =========================================================================
    
    chapter = fields.Char(
        string='Chapter',
        size=2,
        help='HS Chapter (first 2 digits)'
    )
    
    heading = fields.Char(
        string='Heading',
        size=4,
        help='HS Heading (first 4 digits)'
    )
    
    subheading = fields.Char(
        string='Subheading',
        size=6,
        help='HS Subheading (first 6 digits)'
    )
    
    parent_id = fields.Many2one(
        'hs.code',
        string='Parent HS Code',
        domain=[('is_chapter', '=', True)],
        help='Parent category'
    )
    
    child_ids = fields.One2many(
        'hs.code',
        'parent_id',
        string='Child HS Codes'
    )
    
    is_chapter = fields.Boolean(
        string='Is Chapter',
        default=False,
        help='This is a chapter-level code'
    )
    
    level = fields.Integer(
        string='Level',
        compute='_compute_level',
        store=True
    )
    
    # =========================================================================
    # FIELDS - DUTY RATES
    # =========================================================================
    
    # Customs Duty
    cd_rate = fields.Float(
        string='CD Rate %',
        default=0.0,
        digits=(5, 2),
        help='Customs Duty rate percentage'
    )
    
    cd_specific = fields.Float(
        string='CD Specific (per unit)',
        digits=(16, 2),
        help='Specific Customs Duty amount per unit'
    )
    
    # Regulatory Duty
    rd_rate = fields.Float(
        string='RD Rate %',
        default=0.0,
        digits=(5, 2),
        help='Regulatory Duty rate percentage'
    )
    
    # Supplementary Duty
    sd_rate = fields.Float(
        string='SD Rate %',
        default=0.0,
        digits=(5, 2),
        help='Supplementary Duty rate percentage'
    )
    
    # VAT
    vat_rate = fields.Float(
        string='VAT Rate %',
        default=15.0,
        digits=(5, 2),
        help='VAT rate percentage (standard: 15%)'
    )
    
    # Advance Income Tax
    ait_rate = fields.Float(
        string='AIT Rate %',
        default=0.0,
        digits=(5, 2),
        help='Advance Income Tax rate percentage'
    )
    
    # Advance Trade VAT
    atv_rate = fields.Float(
        string='ATV Rate %',
        default=0.0,
        digits=(5, 2),
        help='Advance Trade VAT rate percentage'
    )
    
    # Anti-dumping Duty
    add_rate = fields.Float(
        string='ADD Rate %',
        default=0.0,
        digits=(5, 2),
        help='Anti-dumping Duty rate percentage'
    )
    
    # Specific Duty
    specific_duty = fields.Float(
        string='Specific Duty',
        digits=(16, 2),
        help='Specific duty amount per unit'
    )
    
    specific_duty_uom = fields.Many2one(
        'uom.uom',
        string='Specific Duty UoM',
        help='Unit of measure for specific duty'
    )
    
    # =========================================================================
    # FIELDS - REGULATORY
    # =========================================================================
    
    effective_from = fields.Date(
        string='Effective From',
        required=True,
        default=fields.Date.today,
        help='Date from which these rates are effective'
    )
    
    effective_to = fields.Date(
        string='Effective To',
        help='Date until which these rates are effective (blank = ongoing)'
    )
    
    is_regulatory = fields.Boolean(
        string='Regulatory Item',
        default=False,
        help='This item requires regulatory approval'
    )
    
    requires_license = fields.Boolean(
        string='Requires Import License',
        default=False,
        help='Import of this item requires special license'
    )
    
    restricted = fields.Boolean(
        string='Restricted',
        default=False,
        help='Import of this item is restricted'
    )
    
    prohibited = fields.Boolean(
        string='Prohibited',
        default=False,
        help='Import of this item is prohibited'
    )
    
    # =========================================================================
    # FIELDS - RELATIONS
    # =========================================================================
    
    product_ids = fields.Many2many(
        'product.template',
        'hs_code_product_rel',
        'hs_code_id',
        'product_id',
        string='Products',
        help='Products using this HS code'
    )
    
    product_count = fields.Integer(
        string='Product Count',
        compute='_compute_product_count'
    )
    
    # History tracking
    history_ids = fields.One2many(
        'hs.code.history',
        'hs_code_id',
        string='Rate History',
        help='Historical duty rates'
    )
    
    # =========================================================================
    # FIELDS - STATISTICS
    # =========================================================================
    
    import_count = fields.Integer(
        string='Import Count',
        compute='_compute_statistics',
        help='Number of imports using this HS code'
    )
    
    total_import_value = fields.Float(
        string='Total Import Value',
        compute='_compute_statistics',
        help='Total value of imports with this HS code'
    )
    
    # =========================================================================
    # COMPUTE METHODS
    # =========================================================================
    
    @api.depends('code')
    def _compute_level(self):
        """Compute hierarchy level from code length"""
        for record in self:
            if record.code:
                length = len(record.code.replace('.', '').replace(' ', ''))
                if length == 2:
                    record.level = 1  # Chapter
                elif length == 4:
                    record.level = 2  # Heading
                elif length == 6:
                    record.level = 3  # Subheading
                else:
                    record.level = 4  # Full code
            else:
                record.level = 0
    
    @api.depends('product_ids')
    def _compute_product_count(self):
        """Compute number of products using this HS code"""
        for record in self:
            record.product_count = len(record.product_ids)
    
    def _compute_statistics(self):
        """Compute import statistics"""
        for record in self:
            # This would query historical import data
            record.import_count = 0
            record.total_import_value = 0.0
    
    # =========================================================================
    # CONSTRAINTS
    # =========================================================================
    
    @api.constrains('code')
    def _check_hs_code_format(self):
        """Validate HS code format (8 digits for Bangladesh)"""
        for record in self:
            if record.code:
                # Remove dots and spaces
                clean_code = record.code.replace('.', '').replace(' ', '')
                # Check format
                if not re.match(r'^\d{8}$', clean_code):
                    raise ValidationError(_(
                        'HS Code must be exactly 8 digits (Bangladesh format). '
                        'Format: XXXXXXXX or XX.XX.XX.XX'
                    ))
    
    @api.constrains('effective_from', 'effective_to')
    def _check_effective_dates(self):
        """Validate effective dates"""
        for record in self:
            if record.effective_to and record.effective_from > record.effective_to:
                raise ValidationError(_('Effective From date must be before Effective To date'))
    
    _sql_constraints = [
        ('code_unique', 'unique(code)', 'HS Code must be unique!'),
    ]
    
    # =========================================================================
    # ONCHANGE METHODS
    # =========================================================================
    
    @api.onchange('code')
    def _onchange_code(self):
        """Auto-populate chapter, heading, subheading from code"""
        if self.code:
            clean_code = self.code.replace('.', '').replace(' ', '')
            if len(clean_code) >= 2:
                self.chapter = clean_code[:2]
            if len(clean_code) >= 4:
                self.heading = clean_code[:4]
            if len(clean_code) >= 6:
                self.subheading = clean_code[:6]
    
    # =========================================================================
    # ACTION METHODS
    # =========================================================================
    
    def action_view_products(self):
        """View products using this HS code"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Products'),
            'res_model': 'product.template',
            'view_mode': 'tree,form',
            'domain': [('hs_code_id', '=', self.id)],
        }
    
    def action_update_rates(self):
        """Update duty rates with history tracking"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Update Rates'),
            'res_model': 'hs.code.update.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_hs_code_id': self.id},
        }
    
    def action_duplicate_for_new_period(self):
        """Duplicate this HS code for a new effective period"""
        self.ensure_one()
        new_hs = self.copy(default={
            'effective_from': fields.Date.today(),
            'effective_to': False,
        })
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'hs.code',
            'res_id': new_hs.id,
            'view_mode': 'form',
        }
    
    # =========================================================================
    # BUSINESS METHODS
    # =========================================================================
    
    def get_effective_rate(self, check_date=None):
        """
        Check if this HS code is effective on a given date
        
        Args:
            check_date: Date to check (default: today)
            
        Returns:
            True if effective, False otherwise
        """
        if not check_date:
            check_date = fields.Date.today()
        
        if self.effective_from and check_date < self.effective_from:
            return False
        if self.effective_to and check_date > self.effective_to:
            return False
        return True
    
    def get_duty_rates_dict(self):
        """
        Get duty rates as a dictionary
        
        Returns:
            Dictionary with all duty rates
        """
        return {
            'cd_rate': self.cd_rate,
            'rd_rate': self.rd_rate,
            'sd_rate': self.sd_rate,
            'vat_rate': self.vat_rate,
            'ait_rate': self.ait_rate,
            'atv_rate': self.atv_rate,
            'add_rate': self.add_rate,
            'specific_duty': self.specific_duty,
        }


class HSCodeHistory(models.Model):
    """
    HS Code Rate History
    
    Tracks historical changes to duty rates for audit and reference.
    """
    _name = 'hs.code.history'
    _description = 'HS Code Rate History'
    _order = 'change_date desc'
    
    hs_code_id = fields.Many2one(
        'hs.code',
        string='HS Code',
        required=True,
        ondelete='cascade'
    )
    
    change_date = fields.Date(
        string='Change Date',
        required=True,
        default=fields.Date.today
    )
    
    # Old rates
    cd_rate_old = fields.Float(string='Old CD Rate %', digits=(5, 2))
    rd_rate_old = fields.Float(string='Old RD Rate %', digits=(5, 2))
    sd_rate_old = fields.Float(string='Old SD Rate %', digits=(5, 2))
    vat_rate_old = fields.Float(string='Old VAT Rate %', digits=(5, 2))
    
    # New rates
    cd_rate_new = fields.Float(string='New CD Rate %', digits=(5, 2))
    rd_rate_new = fields.Float(string='New RD Rate %', digits=(5, 2))
    sd_rate_new = fields.Float(string='New SD Rate %', digits=(5, 2))
    vat_rate_new = fields.Float(string='New VAT Rate %', digits=(5, 2))
    
    # Change information
    change_reason = fields.Text(
        string='Change Reason',
        help='Reason for rate change'
    )
    
    changed_by = fields.Many2one(
        'res.users',
        string='Changed By',
        default=lambda self: self.env.user
    )
    
    nbr_notification = fields.Char(
        string='NBR Notification',
        help='National Board of Revenue notification number'
    )
```

### 4.4 Model: landing.cost.component

The cost component model tracks individual cost items within a landing cost.

```python
# -*- coding: utf-8 -*-
"""
Landing Cost Component Model
Individual cost components for detailed tracking
"""

from odoo import models, fields, api, _


class LandingCostComponent(models.Model):
    """
    Landing Cost Component
    
    Tracks individual cost components for detailed analysis
    and reporting. Each component can be allocated to product lines.
    """
    _name = 'landing.cost.component'
    _description = 'Landing Cost Component'
    _order = 'sequence, id'
    
    # =========================================================================
    # FIELDS - BASIC
    # =========================================================================
    
    sequence = fields.Integer(
        string='Sequence',
        default=10
    )
    
    landing_cost_id = fields.Many2one(
        'landing.cost',
        string='Landing Cost',
        required=True,
        ondelete='cascade'
    )
    
    name = fields.Char(
        string='Description',
        required=True
    )
    
    # =========================================================================
    # FIELDS - COMPONENT TYPE
    # =========================================================================
    
    component_type = fields.Selection([
        ('freight', 'International Freight'),
        ('baf', 'BAF - Bunker Adjustment'),
        ('caf', 'CAF - Currency Adjustment'),
        ('insurance', 'Insurance'),
        ('foreign_port', 'Foreign Port Handling'),
        ('foreign_doc', 'Foreign Documentation'),
        ('port_handling', 'Port Handling (BD)'),
        ('cnf_fee', 'C&F Agent Fee'),
        ('customs_clearance', 'Customs Clearance'),
        ('doc_processing', 'Document Processing'),
        ('examination', 'Examination Fee'),
        ('container_detention', 'Container Detention'),
        ('demurrage', 'Demurrage'),
        ('inland_freight', 'Inland Freight'),
        ('unloading', 'Unloading'),
        ('fumigation', 'Fumigation'),
        ('lab_test', 'Laboratory Test'),
        ('lc_commission', 'LC Commission'),
        ('lc_amendment', 'LC Amendment'),
        ('acceptance', 'Acceptance Commission'),
        ('swift', 'SWIFT Charges'),
        ('other_bank', 'Other Bank Charges'),
        ('other', 'Other'),
    ], string='Component Type', required=True)
    
    # =========================================================================
    # FIELDS - COST CATEGORY
    # =========================================================================
    
    cost_category = fields.Selection([
        ('pre_arrival', 'Pre-Arrival Cost'),
        ('duty', 'Customs Duty'),
        ('local', 'Local Charge'),
        ('banking', 'LC/Banking Charge'),
    ], string='Cost Category', compute='_compute_cost_category', store=True)
    
    # =========================================================================
    # FIELDS - AMOUNTS
    # =========================================================================
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        related='landing_cost_id.company_currency_id',
        store=True,
        readonly=True
    )
    
    amount = fields.Monetary(
        string='Amount',
        currency_field='currency_id',
        required=True
    )
    
    # =========================================================================
    # FIELDS - ALLOCATION
    # =========================================================================
    
    allocation_method = fields.Selection([
        ('by_quantity', 'By Quantity'),
        ('by_weight', 'By Weight'),
        ('by_volume', 'By Volume'),
        ('by_cost', 'By Current Cost'),
        ('equal', 'Equal'),
        ('manual', 'Manual'),
    ], string='Allocation Method', default='by_weight')
    
    is_allocated = fields.Boolean(
        string='Allocated',
        default=False,
        help='This component has been allocated to product lines'
    )
    
    # =========================================================================
    # FIELDS - VENDOR INFORMATION
    # =========================================================================
    
    vendor_id = fields.Many2one(
        'res.partner',
        string='Vendor',
        domain=[('supplier_rank', '>', 0)],
        help='Vendor who provided this service'
    )
    
    vendor_bill_id = fields.Many2one(
        'account.move',
        string='Vendor Bill',
        domain=[('move_type', '=', 'in_invoice')],
        help='Related vendor bill'
    )
    
    reference = fields.Char(
        string='Reference',
        help='Invoice number, receipt number, etc.'
    )
    
    # =========================================================================
    # FIELDS - NOTES
    # =========================================================================
    
    notes = fields.Text(
        string='Notes'
    )
    
    # =========================================================================
    # COMPUTE METHODS
    # =========================================================================
    
    @api.depends('component_type')
    def _compute_cost_category(self):
        """Derive cost category from component type"""
        category_map = {
            'freight': 'pre_arrival',
            'baf': 'pre_arrival',
            'caf': 'pre_arrival',
            'insurance': 'pre_arrival',
            'foreign_port': 'pre_arrival',
            'foreign_doc': 'pre_arrival',
            'port_handling': 'local',
            'cnf_fee': 'local',
            'customs_clearance': 'local',
            'doc_processing': 'local',
            'examination': 'local',
            'container_detention': 'local',
            'demurrage': 'local',
            'inland_freight': 'local',
            'unloading': 'local',
            'fumigation': 'local',
            'lab_test': 'local',
            'lc_commission': 'banking',
            'lc_amendment': 'banking',
            'acceptance': 'banking',
            'swift': 'banking',
            'other_bank': 'banking',
            'other': 'local',
        }
        for record in self:
            record.cost_category = category_map.get(record.component_type, 'local')
```

### 4.5 Database Schema (PostgreSQL DDL)

Complete database schema for the Landing Cost module:

```sql
-- =============================================================================
-- LANDING COST MODULE - POSTGRESQL DATABASE SCHEMA
-- Smart Distribution ERP - Odoo 19
-- =============================================================================

-- Enable UUID extension for unique identifiers
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- =============================================================================
-- TABLE: hs_code (HS Code Master)
-- =============================================================================

CREATE TABLE hs_code (
    id SERIAL PRIMARY KEY,
    code VARCHAR(20) NOT NULL,
    name VARCHAR(500) NOT NULL,
    description_local VARCHAR(500),
    active BOOLEAN DEFAULT TRUE,
    
    -- Classification
    chapter VARCHAR(2),
    heading VARCHAR(4),
    subheading VARCHAR(6),
    parent_id INTEGER REFERENCES hs_code(id) ON DELETE SET NULL,
    is_chapter BOOLEAN DEFAULT FALSE,
    level INTEGER DEFAULT 0,
    
    -- Duty Rates
    cd_rate NUMERIC(5,2) DEFAULT 0.0,
    cd_specific NUMERIC(16,2) DEFAULT 0.0,
    rd_rate NUMERIC(5,2) DEFAULT 0.0,
    sd_rate NUMERIC(5,2) DEFAULT 0.0,
    vat_rate NUMERIC(5,2) DEFAULT 15.0,
    ait_rate NUMERIC(5,2) DEFAULT 0.0,
    atv_rate NUMERIC(5,2) DEFAULT 0.0,
    add_rate NUMERIC(5,2) DEFAULT 0.0,
    specific_duty NUMERIC(16,2) DEFAULT 0.0,
    specific_duty_uom_id INTEGER REFERENCES uom_uom(id) ON DELETE SET NULL,
    
    -- Regulatory
    effective_from DATE NOT NULL DEFAULT CURRENT_DATE,
    effective_to DATE,
    is_regulatory BOOLEAN DEFAULT FALSE,
    requires_license BOOLEAN DEFAULT FALSE,
    restricted BOOLEAN DEFAULT FALSE,
    prohibited BOOLEAN DEFAULT FALSE,
    
    -- Audit fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Constraints
    CONSTRAINT hs_code_code_unique UNIQUE (code)
);

-- Indexes for HS Code
CREATE INDEX idx_hs_code_code ON hs_code(code);
CREATE INDEX idx_hs_code_active ON hs_code(active);
CREATE INDEX idx_hs_code_effective ON hs_code(effective_from, effective_to);

-- =============================================================================
-- TABLE: hs_code_history (HS Code Rate History)
-- =============================================================================

CREATE TABLE hs_code_history (
    id SERIAL PRIMARY KEY,
    hs_code_id INTEGER NOT NULL REFERENCES hs_code(id) ON DELETE CASCADE,
    change_date DATE NOT NULL DEFAULT CURRENT_DATE,
    
    -- Old rates
    cd_rate_old NUMERIC(5,2),
    rd_rate_old NUMERIC(5,2),
    sd_rate_old NUMERIC(5,2),
    vat_rate_old NUMERIC(5,2),
    
    -- New rates
    cd_rate_new NUMERIC(5,2),
    rd_rate_new NUMERIC(5,2),
    sd_rate_new NUMERIC(5,2),
    vat_rate_new NUMERIC(5,2),
    
    change_reason TEXT,
    changed_by INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    nbr_notification VARCHAR(100),
    
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_hs_code_history_hs_code ON hs_code_history(hs_code_id);
CREATE INDEX idx_hs_code_history_date ON hs_code_history(change_date);

-- =============================================================================
-- TABLE: hs_code_product_rel (Many-to-many: HS Code <-> Product)
-- =============================================================================

CREATE TABLE hs_code_product_rel (
    hs_code_id INTEGER REFERENCES hs_code(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES product_template(id) ON DELETE CASCADE,
    PRIMARY KEY (hs_code_id, product_id)
);

-- =============================================================================
-- TABLE: landing_cost (Landing Cost Header)
-- =============================================================================

CREATE TABLE landing_cost (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    state VARCHAR(20) DEFAULT 'draft',
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    
    -- LC Information
    lc_id INTEGER REFERENCES lc_management(id) ON DELETE RESTRICT,
    lc_number VARCHAR(100),
    lc_date DATE,
    
    -- Supplier
    partner_id INTEGER REFERENCES res_partner(id) ON DELETE RESTRICT,
    partner_ref VARCHAR(100),
    
    -- Currency
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE RESTRICT,
    company_currency_id INTEGER REFERENCES res_currency(id) ON DELETE RESTRICT,
    
    -- Exchange Rates
    exchange_rate_lc_opening NUMERIC(16,4),
    exchange_rate_shipment NUMERIC(16,4),
    exchange_rate_customs NUMERIC(16,4) NOT NULL,
    exchange_rate_settlement NUMERIC(16,4),
    exchange_rate_used VARCHAR(20) DEFAULT 'customs',
    
    -- Shipping Information
    bl_number VARCHAR(100),
    bl_date DATE,
    vessel_name VARCHAR(200),
    port_of_loading VARCHAR(200),
    port_of_discharge VARCHAR(50) DEFAULT 'chittagong',
    eta_date DATE,
    actual_arrival_date DATE,
    
    -- Pre-Arrival Costs (Foreign Currency)
    fob_value_foreign NUMERIC(16,2) DEFAULT 0.0,
    freight_foreign NUMERIC(16,2) DEFAULT 0.0,
    insurance_foreign NUMERIC(16,2) DEFAULT 0.0,
    
    -- Freight Surcharges (BDT)
    baf_amount NUMERIC(16,2) DEFAULT 0.0,
    caf_amount NUMERIC(16,2) DEFAULT 0.0,
    other_surcharges NUMERIC(16,2) DEFAULT 0.0,
    
    -- Foreign Side Charges (BDT)
    foreign_port_handling NUMERIC(16,2) DEFAULT 0.0,
    foreign_documentation NUMERIC(16,2) DEFAULT 0.0,
    foreign_customs_clearance NUMERIC(16,2) DEFAULT 0.0,
    other_foreign_charges NUMERIC(16,2) DEFAULT 0.0,
    
    -- Allocation Methods
    freight_allocation_method VARCHAR(20) DEFAULT 'by_weight',
    insurance_allocation_method VARCHAR(20) DEFAULT 'by_cost',
    local_charges_allocation_method VARCHAR(20) DEFAULT 'by_weight',
    lc_charges_allocation_method VARCHAR(20) DEFAULT 'by_cost',
    
    -- Local Charges (BDT)
    port_handling_charges NUMERIC(16,2) DEFAULT 0.0,
    cnf_agent_fee NUMERIC(16,2) DEFAULT 0.0,
    cnf_agent_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    customs_clearance_fee NUMERIC(16,2) DEFAULT 0.0,
    document_processing_fee NUMERIC(16,2) DEFAULT 0.0,
    examination_fee NUMERIC(16,2) DEFAULT 0.0,
    container_detention NUMERIC(16,2) DEFAULT 0.0,
    demurrage_charges NUMERIC(16,2) DEFAULT 0.0,
    port_to_warehouse_freight NUMERIC(16,2) DEFAULT 0.0,
    unloading_charges NUMERIC(16,2) DEFAULT 0.0,
    fumigation_charges NUMERIC(16,2) DEFAULT 0.0,
    laboratory_test_fee NUMERIC(16,2) DEFAULT 0.0,
    other_local_charges NUMERIC(16,2) DEFAULT 0.0,
    local_charges_notes TEXT,
    
    -- LC & Banking Charges (BDT)
    lc_opening_commission NUMERIC(16,2) DEFAULT 0.0,
    lc_amendment_charges NUMERIC(16,2) DEFAULT 0.0,
    acceptance_commission NUMERIC(16,2) DEFAULT 0.0,
    deferred_payment_interest NUMERIC(16,2) DEFAULT 0.0,
    swift_charges NUMERIC(16,2) DEFAULT 0.0,
    reimbursement_charges NUMERIC(16,2) DEFAULT 0.0,
    other_bank_charges NUMERIC(16,2) DEFAULT 0.0,
    
    -- Accounting
    journal_id INTEGER REFERENCES account_journal(id) ON DELETE RESTRICT,
    account_move_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    
    -- Notes
    notes TEXT,
    internal_notes TEXT,
    
    -- Company & User
    company_id INTEGER REFERENCES res_company(id) ON DELETE RESTRICT,
    user_id INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    
    -- Audit fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Constraints
    CONSTRAINT landing_cost_name_company_uniq UNIQUE (name, company_id),
    CONSTRAINT landing_cost_positive_exchange CHECK (exchange_rate_customs > 0)
);

-- Indexes for Landing Cost
CREATE INDEX idx_landing_cost_state ON landing_cost(state);
CREATE INDEX idx_landing_cost_date ON landing_cost(date);
CREATE INDEX idx_landing_cost_lc ON landing_cost(lc_id);
CREATE INDEX idx_landing_cost_partner ON landing_cost(partner_id);
CREATE INDEX idx_landing_cost_company ON landing_cost(company_id);

-- =============================================================================
-- TABLE: landing_cost_line (Landing Cost Product Lines)
-- =============================================================================

CREATE TABLE landing_cost_line (
    id SERIAL PRIMARY KEY,
    sequence INTEGER DEFAULT 10,
    landing_cost_id INTEGER NOT NULL REFERENCES landing_cost(id) ON DELETE CASCADE,
    
    -- Product Information
    product_id INTEGER NOT NULL REFERENCES product_product(id) ON DELETE RESTRICT,
    hs_code_id INTEGER REFERENCES hs_code(id) ON DELETE SET NULL,
    
    -- Quantity & Measurements
    quantity NUMERIC(16,3) NOT NULL DEFAULT 1.0,
    uom_id INTEGER REFERENCES uom_uom(id) ON DELETE RESTRICT,
    weight_kg NUMERIC(16,3) DEFAULT 0.0,
    volume_cbm NUMERIC(16,3) DEFAULT 0.0,
    
    -- Foreign Values
    fob_price_foreign NUMERIC(16,2) DEFAULT 0.0,
    fob_value_foreign NUMERIC(16,2) DEFAULT 0.0,
    
    -- Allocated Costs
    freight_allocated NUMERIC(16,2) DEFAULT 0.0,
    insurance_allocated NUMERIC(16,2) DEFAULT 0.0,
    foreign_charges_allocated NUMERIC(16,2) DEFAULT 0.0,
    local_charges_allocated NUMERIC(16,2) DEFAULT 0.0,
    lc_charges_allocated NUMERIC(16,2) DEFAULT 0.0,
    
    -- CIF Value (BDT)
    cif_value_bdt NUMERIC(16,2) DEFAULT 0.0,
    assessable_value NUMERIC(16,2) DEFAULT 0.0,
    
    -- Duties
    cd_amount NUMERIC(16,2) DEFAULT 0.0,
    rd_amount NUMERIC(16,2) DEFAULT 0.0,
    sd_amount NUMERIC(16,2) DEFAULT 0.0,
    vat_base NUMERIC(16,2) DEFAULT 0.0,
    vat_amount NUMERIC(16,2) DEFAULT 0.0,
    ait_amount NUMERIC(16,2) DEFAULT 0.0,
    atv_amount NUMERIC(16,2) DEFAULT 0.0,
    add_amount NUMERIC(16,2) DEFAULT 0.0,
    specific_duty_amount NUMERIC(16,2) DEFAULT 0.0,
    total_duties NUMERIC(16,2) DEFAULT 0.0,
    
    -- Totals
    total_landed_cost NUMERIC(16,2) DEFAULT 0.0,
    per_unit_cost NUMERIC(16,4) DEFAULT 0.0,
    
    -- References
    purchase_order_id INTEGER REFERENCES purchase_order(id) ON DELETE SET NULL,
    purchase_order_line_id INTEGER REFERENCES purchase_order_line(id) ON DELETE SET NULL,
    stock_move_id INTEGER REFERENCES stock_move(id) ON DELETE SET NULL,
    
    -- Audit fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Constraints
    CONSTRAINT landing_cost_line_positive_qty CHECK (quantity > 0)
);

-- Indexes for Landing Cost Lines
CREATE INDEX idx_landing_cost_line_landing ON landing_cost_line(landing_cost_id);
CREATE INDEX idx_landing_cost_line_product ON landing_cost_line(product_id);
CREATE INDEX idx_landing_cost_line_hs ON landing_cost_line(hs_code_id);

-- =============================================================================
-- TABLE: landing_cost_component (Cost Components)
-- =============================================================================

CREATE TABLE landing_cost_component (
    id SERIAL PRIMARY KEY,
    sequence INTEGER DEFAULT 10,
    landing_cost_id INTEGER NOT NULL REFERENCES landing_cost(id) ON DELETE CASCADE,
    name VARCHAR(200) NOT NULL,
    component_type VARCHAR(50) NOT NULL,
    cost_category VARCHAR(20),
    amount NUMERIC(16,2) NOT NULL DEFAULT 0.0,
    currency_id INTEGER REFERENCES res_currency(id) ON DELETE RESTRICT,
    allocation_method VARCHAR(20) DEFAULT 'by_weight',
    is_allocated BOOLEAN DEFAULT FALSE,
    vendor_id INTEGER REFERENCES res_partner(id) ON DELETE SET NULL,
    vendor_bill_id INTEGER REFERENCES account_move(id) ON DELETE SET NULL,
    reference VARCHAR(100),
    notes TEXT,
    
    -- Audit fields
    create_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    create_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    write_uid INTEGER REFERENCES res_users(id) ON DELETE SET NULL,
    write_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_landing_cost_component_landing ON landing_cost_component(landing_cost_id);
CREATE INDEX idx_landing_cost_component_type ON landing_cost_component(component_type);

-- =============================================================================
-- VIEWS
-- =============================================================================

-- View: Landed Cost Summary
CREATE OR REPLACE VIEW v_landed_cost_summary AS
SELECT 
    lc.id,
    lc.name,
    lc.state,
    lc.date,
    lc.lc_number,
    rp.name AS supplier_name,
    rc.name AS currency,
    lc.exchange_rate_customs,
    lc.cif_value_foreign,
    lc.cif_value_bdt,
    lc.assessable_value,
    lc.total_duties,
    lc.total_local_charges,
    lc.total_lc_charges,
    lc.total_landed_cost,
    COUNT(lcl.id) AS product_count,
    SUM(lcl.quantity) AS total_quantity
FROM landing_cost lc
LEFT JOIN res_partner rp ON lc.partner_id = rp.id
LEFT JOIN res_currency rc ON lc.currency_id = rc.id
LEFT JOIN landing_cost_line lcl ON lc.id = lcl.landing_cost_id
GROUP BY lc.id, lc.name, lc.state, lc.date, lc.lc_number, 
         rp.name, rc.name, lc.exchange_rate_customs,
         lc.cif_value_foreign, lc.cif_value_bdt, lc.assessable_value,
         lc.total_duties, lc.total_local_charges, lc.total_lc_charges,
         lc.total_landed_cost;

-- View: Duty Analysis by HS Code
CREATE OR REPLACE VIEW v_duty_analysis_by_hs AS
SELECT 
    hc.code AS hs_code,
    hc.name AS hs_description,
    hc.cd_rate,
    hc.rd_rate,
    hc.sd_rate,
    hc.vat_rate,
    hc.ait_rate,
    COUNT(lcl.id) AS import_count,
    SUM(lcl.quantity) AS total_quantity,
    SUM(lcl.assessable_value) AS total_assessable_value,
    SUM(lcl.cd_amount) AS total_cd,
    SUM(lcl.rd_amount) AS total_rd,
    SUM(lcl.sd_amount) AS total_sd,
    SUM(lcl.vat_amount) AS total_vat,
    SUM(lcl.ait_amount) AS total_ait,
    SUM(lcl.total_duties) AS total_duties
FROM hs_code hc
LEFT JOIN landing_cost_line lcl ON hc.id = lcl.hs_code_id
LEFT JOIN landing_cost lc ON lcl.landing_cost_id = lc.id AND lc.state = 'posted'
GROUP BY hc.id, hc.code, hc.name, hc.cd_rate, hc.rd_rate, hc.sd_rate, 
         hc.vat_rate, hc.ait_rate;

-- =============================================================================
-- FUNCTIONS
-- =============================================================================

-- Function: Calculate Duties for a Product Line
CREATE OR REPLACE FUNCTION calculate_duties(
    p_assessable_value NUMERIC,
    p_cd_rate NUMERIC,
    p_rd_rate NUMERIC,
    p_sd_rate NUMERIC,
    p_vat_rate NUMERIC,
    p_ait_rate NUMERIC,
    p_atv_rate NUMERIC
)
RETURNS TABLE (
    cd_amount NUMERIC,
    rd_amount NUMERIC,
    sd_amount NUMERIC,
    vat_base NUMERIC,
    vat_amount NUMERIC,
    ait_amount NUMERIC,
    atv_amount NUMERIC,
    total_duties NUMERIC
) AS $$
DECLARE
    v_cd NUMERIC;
    v_rd NUMERIC;
    v_sd NUMERIC;
    v_vat_base NUMERIC;
    v_vat NUMERIC;
    v_ait NUMERIC;
    v_atv_base NUMERIC;
    v_atv NUMERIC;
BEGIN
    -- Calculate duties
    v_cd := ROUND(p_assessable_value * p_cd_rate / 100, 2);
    v_rd := ROUND(p_assessable_value * p_rd_rate / 100, 2);
    v_sd := ROUND((p_assessable_value + v_cd + v_rd) * p_sd_rate / 100, 2);
    v_vat_base := p_assessable_value + v_cd + v_rd + v_sd;
    v_vat := ROUND(v_vat_base * p_vat_rate / 100, 2);
    v_ait := ROUND(p_assessable_value * p_ait_rate / 100, 2);
    v_atv_base := v_vat_base + v_vat + v_ait;
    v_atv := ROUND(v_atv_base * p_atv_rate / 100, 2);
    
    RETURN QUERY SELECT 
        v_cd,
        v_rd,
        v_sd,
        v_vat_base,
        v_vat,
        v_ait,
        v_atv,
        v_cd + v_rd + v_sd + v_vat + v_ait + v_atv;
END;
$$ LANGUAGE plpgsql;

-- =============================================================================
-- TRIGGERS
-- =============================================================================

-- Trigger: Update write_date on modification
CREATE OR REPLACE FUNCTION update_write_date()
RETURNS TRIGGER AS $$
BEGIN
    NEW.write_date := CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_landing_cost_write_date
    BEFORE UPDATE ON landing_cost
    FOR EACH ROW
    EXECUTE FUNCTION update_write_date();

CREATE TRIGGER trg_landing_cost_line_write_date
    BEFORE UPDATE ON landing_cost_line
    FOR EACH ROW
    EXECUTE FUNCTION update_write_date();

CREATE TRIGGER trg_hs_code_write_date
    BEFORE UPDATE ON hs_code
    FOR EACH ROW
    EXECUTE FUNCTION update_write_date();
```

This completes Section 4 (Data Models). Let me continue with the remaining sections in the next part.


---

## 5. VIEWS AND USER INTERFACE

### 5.1 Landing Cost Form View

Complete XML definition for the landing cost form view with all tabs and sections:

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- ================================================================== -->
    <!-- LANDING COST FORM VIEW -->
    <!-- ================================================================== -->
    <record id="view_landing_cost_form" model="ir.ui.view">
        <field name="name">landing.cost.form</field>
        <field name="model">landing.cost</field>
        <field name="arch" type="xml">
            <form string="Landing Cost">
                <!-- Header -->
                <header>
                    <button name="action_calculate" 
                            string="Calculate" 
                            type="object" 
                            class="btn-primary"
                            icon="fa-calculator"
                            attrs="{'invisible': [('state', 'not in', ['draft', 'pending'])]}"/>
                    <button name="action_submit_for_approval" 
                            string="Submit for Approval" 
                            type="object" 
                            class="btn-primary"
                            attrs="{'invisible': [('state', '!=', 'draft')]}"/>
                    <button name="action_approve" 
                            string="Approve" 
                            type="object" 
                            class="btn-success"
                            attrs="{'invisible': [('state', '!=', 'pending')]}")
                            groups="account.group_account_manager"/>
                    <button name="action_reject" 
                            string="Reject" 
                            type="object" 
                            class="btn-warning"
                            attrs="{'invisible': [('state', '!=', 'pending')]}"/>
                    <button name="action_post" 
                            string="Post" 
                            type="object" 
                            class="btn-success"
                            attrs="{'invisible': [('state', '!=', 'approved')]}"/>
                    <button name="action_cancel" 
                            string="Cancel" 
                            type="object" 
                            attrs="{'invisible': [('state', 'in', ['cancelled', 'posted'])]}"/>
                    <button name="action_draft" 
                            string="Reset to Draft" 
                            type="object" 
                            attrs="{'invisible': [('state', 'not in', ['cancelled'])]}"/>
                    <button name="action_fetch_lc_charges" 
                            string="Fetch LC Charges" 
                            type="object"
                            icon="fa-download"
                            attrs="{'invisible': [('lc_id', '=', False)]}"/>
                    
                    <field name="state" widget="statusbar" 
                           statusbar_visible="draft,pending,approved,posted"/>
                </header>

                <!-- Sheet -->
                <sheet>
                    <!-- Title -->
                    <div class="oe_title">
                        <h1>
                            <field name="name" readonly="1"/>
                        </h1>
                    </div>

                    <!-- Main Info -->
                    <group>
                        <group>
                            <field name="lc_id" 
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                                <tree>
                                    <field name="lc_number"/>
                                    <field name="partner_id"/>
                                    <field name="lc_value"/>
                                </tree>
                            </field>
                            <field name="lc_number" readonly="1"/>
                            <field name="partner_id" readonly="1"/>
                            <field name="partner_ref"/>
                            <field name="date" attrs="{'readonly': [('state', '!=', 'draft')]}"/>
                        </group>
                        <group>
                            <field name="currency_id" readonly="1"/>
                            <field name="company_currency_id" readonly="1"/>
                            <field name="user_id"/>
                            <field name="company_id" groups="base.group_multi_company"/>
                        </group>
                    </group>

                    <!-- Exchange Rates -->
                    <group string="Exchange Rates">
                        <group>
                            <field name="exchange_rate_lc_opening" digits="[16,4]"/>
                            <field name="exchange_rate_shipment" digits="[16,4]"/>
                        </group>
                        <group>
                            <field name="exchange_rate_customs" 
                                   digits="[16,4]"
                                   attrs="{'required': [('state', '!=', 'draft')]}">
                                <span class="text-danger"> * Required for customs</span>
                            </field>
                            <field name="exchange_rate_settlement" digits="[16,4]"/>
                            <field name="exchange_rate_used" widget="radio"/>
                        </group>
                    </group>

                    <!-- Shipping Information -->
                    <group string="Shipping Information">
                        <group>
                            <field name="bl_number"/>
                            <field name="bl_date"/>
                            <field name="vessel_name"/>
                            <field name="port_of_loading"/>
                        </group>
                        <group>
                            <field name="port_of_discharge"/>
                            <field name="eta_date"/>
                            <field name="actual_arrival_date"/>
                        </group>
                    </group>

                    <!-- Notebook - Tabs -->
                    <notebook>
                        <!-- Tab 1: Pre-Arrival Costs -->
                        <page string="Pre-Arrival Costs">
                            <group>
                                <!-- FOB Value -->
                                <group string="FOB Value">
                                    <field name="fob_value_foreign" 
                                           widget="monetary" 
                                           options="{'currency_field': 'currency_id'}"/>
                                    <field name="fob_value_bdt" 
                                           widget="monetary"
                                           options="{'currency_field': 'company_currency_id'}"/>
                                </group>
                                
                                <!-- Freight -->
                                <group string="Freight">
                                    <field name="freight_foreign" 
                                           widget="monetary"
                                           options="{'currency_field': 'currency_id'}"/>
                                    <field name="freight_bdt" 
                                           widget="monetary"
                                           options="{'currency_field': 'company_currency_id'}"/>
                                    <field name="freight_allocation_method"/>
                                </group>
                            </group>
                            
                            <group>
                                <!-- Ocean Surcharges -->
                                <group string="Ocean Surcharges">
                                    <field name="baf_amount" widget="monetary"/>
                                    <field name="caf_amount" widget="monetary"/>
                                    <field name="other_surcharges" widget="monetary"/>
                                </group>
                                
                                <!-- Insurance -->
                                <group string="Insurance">
                                    <field name="insurance_foreign" 
                                           widget="monetary"
                                           options="{'currency_field': 'currency_id'}"/>
                                    <field name="insurance_bdt" 
                                           widget="monetary"
                                           options="{'currency_field': 'company_currency_id'}"/>
                                    <field name="insurance_allocation_method"/>
                                </group>
                            </group>
                            
                            <group string="Foreign Side Charges">
                                <group>
                                    <field name="foreign_port_handling" widget="monetary"/>
                                    <field name="foreign_documentation" widget="monetary"/>
                                </group>
                                <group>
                                    <field name="foreign_customs_clearance" widget="monetary"/>
                                    <field name="other_foreign_charges" widget="monetary"/>
                                </group>
                            </group>
                            
                            <!-- CIF Summary -->
                            <group string="CIF Summary" class="oe_subtotal_footer">
                                <field name="cif_value_foreign" 
                                       widget="monetary"
                                       options="{'currency_field': 'currency_id'}"/>
                                <field name="cif_value_bdt" 
                                       widget="monetary"
                                       options="{'currency_field': 'company_currency_id'}"/>
                                <field name="assessable_value" 
                                       widget="monetary"
                                       options="{'currency_field': 'company_currency_id'}"
                                       class="oe_subtotal_footer_separator"/>
                            </group>
                        </page>

                        <!-- Tab 2: Customs Duties -->
                        <page string="Customs Duties">
                            <div class="alert alert-info" role="alert">
                                <strong>Note:</strong> Duties are calculated automatically based on HS Code rates and Assessable Value.
                            </div>
                            <group>
                                <group string="Duty Summary">
                                    <field name="cd_amount" widget="monetary"/>
                                    <field name="rd_amount" widget="monetary"/>
                                    <field name="sd_amount" widget="monetary"/>
                                    <field name="vat_base" widget="monetary"/>
                                    <field name="vat_amount" widget="monetary"/>
                                    <field name="ait_amount" widget="monetary"/>
                                    <field name="atv_amount" widget="monetary"/>
                                    <field name="add_amount" widget="monetary"/>
                                    <field name="specific_duty_amount" widget="monetary"/>
                                    <field name="total_duties" 
                                           widget="monetary"
                                           class="oe_subtotal_footer_separator"/>
                                </group>
                                <group string="Duty Breakdown by Product">
                                    <!-- Tree view of lines with duty details -->
                                    <field name="line_ids" 
                                           mode="tree"
                                           nolabel="1"
                                           attrs="{'readonly': [('state', '!=', 'draft')]}">
                                        <tree editable="bottom">
                                            <field name="sequence" widget="handle"/>
                                            <field name="product_id"/>
                                            <field name="hs_code"/>
                                            <field name="quantity"/>
                                            <field name="assessable_value"/>
                                            <field name="cd_amount"/>
                                            <field name="rd_amount"/>
                                            <field name="sd_amount"/>
                                            <field name="vat_amount"/>
                                            <field name="total_duties"/>
                                        </tree>
                                    </field>
                                </group>
                            </group>
                        </page>

                        <!-- Tab 3: Local Charges -->
                        <page string="Local Charges (Bangladesh)">
                            <group>
                                <group string="Port Charges">
                                    <field name="port_handling_charges" widget="monetary"/>
                                    <field name="container_detention" widget="monetary"/>
                                    <field name="demurrage_charges" widget="monetary"/>
                                </group>
                                <group string="C&F & Customs">
                                    <field name="cnf_agent_id"/>
                                    <field name="cnf_agent_fee" widget="monetary"/>
                                    <field name="customs_clearance_fee" widget="monetary"/>
                                    <field name="document_processing_fee" widget="monetary"/>
                                    <field name="examination_fee" widget="monetary"/>
                                </group>
                            </group>
                            <group>
                                <group string="Transportation">
                                    <field name="port_to_warehouse_freight" widget="monetary"/>
                                    <field name="unloading_charges" widget="monetary"/>
                                </group>
                                <group string="Other Charges">
                                    <field name="fumigation_charges" widget="monetary"/>
                                    <field name="laboratory_test_fee" widget="monetary"/>
                                    <field name="other_local_charges" widget="monetary"/>
                                </group>
                            </group>
                            <group>
                                <field name="local_charges_allocation_method"/>
                                <field name="local_charges_notes"/>
                            </group>
                            <group class="oe_subtotal_footer">
                                <field name="total_local_charges" 
                                       widget="monetary"
                                       class="oe_subtotal_footer_separator"/>
                            </group>
                        </page>

                        <!-- Tab 4: LC & Banking Charges -->
                        <page string="LC & Banking Charges">
                            <div class="alert alert-info" role="alert">
                                <strong>Note:</strong> Click "Fetch LC Charges" to auto-populate from LC Management.
                            </div>
                            <group>
                                <group string="LC Charges">
                                    <field name="lc_opening_commission" widget="monetary"/>
                                    <field name="lc_amendment_charges" widget="monetary"/>
                                    <field name="swift_charges" widget="monetary"/>
                                </group>
                                <group string="Banking Charges">
                                    <field name="acceptance_commission" widget="monetary"/>
                                    <field name="deferred_payment_interest" widget="monetary"/>
                                    <field name="reimbursement_charges" widget="monetary"/>
                                    <field name="other_bank_charges" widget="monetary"/>
                                </group>
                            </group>
                            <group>
                                <field name="lc_charges_allocation_method"/>
                            </group>
                            <group class="oe_subtotal_footer">
                                <field name="total_lc_charges" 
                                       widget="monetary"
                                       class="oe_subtotal_footer_separator"/>
                            </group>
                        </page>

                        <!-- Tab 5: Products -->
                        <page string="Products &amp; Allocations">
                            <field name="line_ids" 
                                   attrs="{'readonly': [('state', '!=', 'draft')]}">
                                <tree editable="bottom">
                                    <field name="sequence" widget="handle"/>
                                    <field name="product_id"/>
                                    <field name="hs_code_id"/>
                                    <field name="quantity"/>
                                    <field name="uom_id"/>
                                    <field name="weight_kg"/>
                                    <field name="volume_cbm"/>
                                    <field name="fob_price_foreign"/>
                                    <field name="freight_allocated" readonly="1"/>
                                    <field name="insurance_allocated" readonly="1"/>
                                    <field name="local_charges_allocated" readonly="1"/>
                                    <field name="lc_charges_allocated" readonly="1"/>
                                    <field name="total_landed_cost" readonly="1"/>
                                    <field name="per_unit_cost" readonly="1"/>
                                </tree>
                                <form>
                                    <sheet>
                                        <group>
                                            <group>
                                                <field name="product_id"/>
                                                <field name="hs_code_id"/>
                                                <field name="quantity"/>
                                                <field name="uom_id"/>
                                            </group>
                                            <group>
                                                <field name="weight_kg"/>
                                                <field name="volume_cbm"/>
                                                <field name="weight_per_unit" readonly="1"/>
                                                <field name="volume_per_unit" readonly="1"/>
                                            </group>
                                        </group>
                                        <group string="Values">
                                            <group>
                                                <field name="fob_price_foreign"/>
                                                <field name="fob_value_foreign" readonly="1"/>
                                                <field name="fob_value_bdt" readonly="1"/>
                                            </group>
                                            <group>
                                                <field name="cif_value_bdt" readonly="1"/>
                                                <field name="assessable_value" readonly="1"/>
                                            </group>
                                        </group>
                                        <group string="Allocated Costs">
                                            <field name="freight_allocated"/>
                                            <field name="insurance_allocated"/>
                                            <field name="local_charges_allocated"/>
                                            <field name="lc_charges_allocated"/>
                                        </group>
                                        <group string="Duties">
                                            <field name="cd_amount" readonly="1"/>
                                            <field name="rd_amount" readonly="1"/>
                                            <field name="sd_amount" readonly="1"/>
                                            <field name="vat_amount" readonly="1"/>
                                            <field name="ait_amount" readonly="1"/>
                                            <field name="total_duties" readonly="1"/>
                                        </group>
                                        <group class="oe_subtotal_footer">
                                            <field name="total_landed_cost" readonly="1"/>
                                            <field name="per_unit_cost" readonly="1"/>
                                            <field name="per_unit_cost_variance" readonly="1"/>
                                        </group>
                                    </sheet>
                                </form>
                            </field>
                        </page>

                        <!-- Tab 6: Accounting -->
                        <page string="Accounting" groups="account.group_account_invoice">
                            <group>
                                <group>
                                    <field name="journal_id"/>
                                    <field name="account_move_id"/>
                                    <field name="move_state"/>
                                </group>
                            </group>
                        </page>

                        <!-- Tab 7: Notes & Attachments -->
                        <page string="Notes">
                            <group>
                                <field name="notes"/>
                                <field name="internal_notes" groups="base.group_user"/>
                            </group>
                        </page>
                    </notebook>

                    <!-- Footer Totals -->
                    <div class="oe_clear"/>
                    <group class="oe_subtotal_footer oe_right">
                        <field name="cif_value_bdt" widget="monetary"/>
                        <field name="total_duties" widget="monetary"/>
                        <field name="total_local_charges" widget="monetary"/>
                        <field name="total_lc_charges" widget="monetary"/>
                        <div class="oe_subtotal_footer_separator oe_inline">
                            <label for="total_landed_cost"/>
                        </div>
                        <field name="total_landed_cost" 
                               widget="monetary"
                               class="oe_subtotal_footer_separator"/>
                    </group>
                </sheet>

                <!-- Chatter -->
                <div class="oe_chatter">
                    <field name="message_follower_ids" groups="base.group_user"/>
                    <field name="activity_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <!-- ================================================================== -->
    <!-- LANDING COST TREE VIEW -->
    <!-- ================================================================== -->
    <record id="view_landing_cost_tree" model="ir.ui.view">
        <field name="name">landing.cost.tree</field>
        <field name="model">landing.cost</field>
        <field name="arch" type="xml">
            <tree string="Landing Costs" 
                  decoration-info="state == 'draft'"
                  decoration-warning="state == 'pending'"
                  decoration-success="state == 'posted'"
                  decoration-muted="state == 'cancelled'">
                <field name="name"/>
                <field name="date"/>
                <field name="lc_number"/>
                <field name="partner_id"/>
                <field name="currency_id"/>
                <field name="cif_value_foreign"/>
                <field name="total_duties"/>
                <field name="total_landed_cost"/>
                <field name="state" widget="badge"
                       decoration-info="state == 'draft'"
                       decoration-warning="state == 'pending'"
                       decoration-success="state == 'approved' or state == 'posted'"
                       decoration-danger="state == 'cancelled'"/>
            </tree>
        </field>
    </record>

    <!-- ================================================================== -->
    <!-- LANDING COST SEARCH VIEW -->
    <!-- ================================================================== -->
    <record id="view_landing_cost_search" model="ir.ui.view">
        <field name="name">landing.cost.search</field>
        <field name="model">landing.cost</field>
        <field name="arch" type="xml">
            <search string="Landing Cost">
                <field name="name"/>
                <field name="lc_number"/>
                <field name="partner_id"/>
                <field name="bl_number"/>
                <filter string="Draft" name="draft" domain="[('state', '=', 'draft')]"/>
                <filter string="Pending Approval" name="pending" domain="[('state', '=', 'pending')]"/>
                <filter string="Approved" name="approved" domain="[('state', '=', 'approved')]"/>
                <filter string="Posted" name="posted" domain="[('state', '=', 'posted')]"/>
                <filter string="Cancelled" name="cancelled" domain="[('state', '=', 'cancelled')]"/>
                <separator/>
                <filter string="This Month" name="this_month" 
                        domain="[('date', '>=', time.strftime('%Y-%m-01'))]"/>
                <filter string="Last Month" name="last_month" 
                        domain="[('date', '>=', (context_today() - relativedelta(months=1)).strftime('%Y-%m-01')), 
                                 ('date', '<', time.strftime('%Y-%m-01'))]"/>
                <group expand="0" string="Group By">
                    <filter string="Status" name="group_by_state" context="{'group_by': 'state'}"/>
                    <filter string="Supplier" name="group_by_partner" context="{'group_by': 'partner_id'}"/>
                    <filter string="Month" name="group_by_month" context="{'group_by': 'date:month'}"/>
                </group>
            </search>
        </field>
    </record>

    <!-- ================================================================== -->
    <!-- HS CODE VIEWS -->
    <!-- ================================================================== -->
    <record id="view_hs_code_form" model="ir.ui.view">
        <field name="name">hs.code.form</field>
        <field name="model">hs.code</field>
        <field name="arch" type="xml">
            <form string="HS Code">
                <sheet>
                    <div class="oe_title">
                        <h1>
                            <field name="code" placeholder="e.g., 96190010"/>
                        </h1>
                    </div>
                    <group>
                        <group>
                            <field name="name"/>
                            <field name="description_local"/>
                            <field name="parent_id"/>
                            <field name="active" widget="boolean_toggle"/>
                        </group>
                        <group>
                            <field name="chapter" readonly="1"/>
                            <field name="heading" readonly="1"/>
                            <field name="subheading" readonly="1"/>
                            <field name="level" readonly="1"/>
                        </group>
                    </group>
                    <group string="Duty Rates">
                        <group>
                            <field name="cd_rate"/>
                            <field name="rd_rate"/>
                            <field name="sd_rate"/>
                            <field name="vat_rate"/>
                        </group>
                        <group>
                            <field name="ait_rate"/>
                            <field name="atv_rate"/>
                            <field name="add_rate"/>
                            <field name="specific_duty"/>
                            <field name="specific_duty_uom"/>
                        </group>
                    </group>
                    <group string="Regulatory">
                        <group>
                            <field name="effective_from"/>
                            <field name="effective_to"/>
                        </group>
                        <group>
                            <field name="is_regulatory"/>
                            <field name="requires_license"/>
                            <field name="restricted"/>
                            <field name="prohibited"/>
                        </group>
                    </group>
                    <group string="Statistics">
                        <field name="product_count"/>
                        <field name="product_ids" widget="many2many_tags"/>
                    </group>
                    <notebook>
                        <page string="Rate History">
                            <field name="history_ids" readonly="1">
                                <tree>
                                    <field name="change_date"/>
                                    <field name="cd_rate_old"/>
                                    <field name="cd_rate_new"/>
                                    <field name="changed_by"/>
                                </tree>
                            </field>
                        </page>
                    </notebook>
                </sheet>
                <div class="oe_chatter">
                    <field name="message_follower_ids"/>
                    <field name="message_ids"/>
                </div>
            </form>
        </field>
    </record>

    <record id="view_hs_code_tree" model="ir.ui.view">
        <field name="name">hs.code.tree</field>
        <field name="model">hs.code</field>
        <field name="arch" type="xml">
            <tree string="HS Codes">
                <field name="code"/>
                <field name="name"/>
                <field name="cd_rate"/>
                <field name="rd_rate"/>
                <field name="sd_rate"/>
                <field name="vat_rate"/>
                <field name="ait_rate"/>
                <field name="product_count"/>
                <field name="active" widget="boolean_toggle"/>
            </tree>
        </field>
    </record>

    <record id="view_hs_code_search" model="ir.ui.view">
        <field name="name">hs.code.search</field>
        <field name="model">hs.code</field>
        <field name="arch" type="xml">
            <search string="HS Code">
                <field name="code"/>
                <field name="name"/>
                <field name="chapter"/>
                <filter string="Active" name="active" domain="[('active', '=', True)]"/>
                <filter string="Archived" name="inactive" domain="[('active', '=', False)]"/>
                <filter string="Restricted" name="restricted" domain="[('restricted', '=', True)]"/>
            </search>
        </field>
    </record>

    <!-- ================================================================== -->
    <!-- ACTIONS -->
    <!-- ================================================================== -->
    <record id="action_landing_cost" model="ir.actions.act_window">
        <field name="name">Landing Costs</field>
        <field name="res_model">landing.cost</field>
        <field name="view_mode">tree,form</field>
        <field name="search_view_id" ref="view_landing_cost_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                Create your first Landing Cost calculation
            </p>
            <p>
                Landing cost calculations determine the total cost of imported goods
                including customs duties, freight, insurance, and local charges.
            </p>
        </field>
    </record>

    <record id="action_hs_code" model="ir.actions.act_window">
        <field name="name">HS Codes</field>
        <field name="res_model">hs.code</field>
        <field name="view_mode">tree,form</field>
        <field name="search_view_id" ref="view_hs_code_search"/>
        <field name="help" type="html">
            <p class="o_view_nocontent_smiling_face">
                Create your first HS Code
            </p>
            <p>
                HS (Harmonized System) codes are used for customs classification
                and duty calculation. Import official Bangladesh HS codes with rates.
            </p>
        </field>
    </record>

    <!-- ================================================================== -->
    <!-- MENU ITEMS -->
    <!-- ================================================================== -->
    <menuitem id="menu_landing_cost_root" 
              name="Landing Costs" 
              parent="stock.menu_stock_root"
              sequence="35"/>

    <menuitem id="menu_landing_cost" 
              name="Landing Costs" 
              parent="menu_landing_cost_root"
              action="action_landing_cost"
              sequence="10"/>

    <menuitem id="menu_hs_code" 
              name="HS Codes" 
              parent="menu_landing_cost_root"
              action="action_hs_code"
              sequence="20"/>

</odoo>
```

### 5.2 Calculation Wizard

XML definition for the 6-step landing cost calculation wizard:

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- ================================================================== -->
    <!-- LANDING COST CALCULATION WIZARD -->
    <!-- ================================================================== -->
    <record id="view_landing_cost_wizard_form" model="ir.ui.view">
        <field name="name">landing.cost.wizard.form</field>
        <field name="model">landing.cost.wizard</field>
        <field name="arch" type="xml">
            <form string="Landing Cost Calculation Wizard">
                <field name="state" invisible="1"/>
                <field name="landing_cost_id" invisible="1"/>
                
                <!-- Step 1: Select LC -->
                <group attrs="{'invisible': [('state', '!=', 'select_lc')]}" string="Step 1: Select Letter of Credit">
                    <field name="lc_id" 
                           domain="[('state', 'in', ['shipped', 'arrived'])]"
                           options="{'no_create': True}"/>
                    <div class="alert alert-info" role="alert" attrs="{'invisible': [('lc_id', '=', False)]}">
                        Selected LC details will be displayed here.
                    </div>
                </group>
                
                <!-- Step 2: Pre-Arrival Costs -->
                <group attrs="{'invisible': [('state', '!=', 'pre_arrival')]}" string="Step 2: Pre-Arrival Costs">
                    <group>
                        <field name="fob_value_foreign"/>
                        <field name="freight_foreign"/>
                        <field name="insurance_foreign"/>
                    </group>
                    <group>
                        <field name="exchange_rate_customs"/>
                        <field name="cif_value_bdt" readonly="1"/>
                    </group>
                </group>
                
                <!-- Step 3: Products -->
                <group attrs="{'invisible': [('state', '!=', 'products')]}" string="Step 3: Products &amp; Quantities">
                    <field name="wizard_line_ids" nolabel="1">
                        <tree editable="bottom">
                            <field name="product_id"/>
                            <field name="hs_code_id"/>
                            <field name="quantity"/>
                            <field name="weight_kg"/>
                            <field name="volume_cbm"/>
                            <field name="fob_price_foreign"/>
                        </tree>
                    </field>
                </group>
                
                <!-- Step 4: Local Charges -->
                <group attrs="{'invisible': [('state', '!=', 'local_charges')]}" string="Step 4: Local Charges">
                    <group>
                        <field name="port_handling_charges"/>
                        <field name="cnf_agent_fee"/>
                        <field name="customs_clearance_fee"/>
                    </group>
                    <group>
                        <field name="port_to_warehouse_freight"/>
                        <field name="other_local_charges"/>
                    </group>
                </group>
                
                <!-- Step 5: Review -->
                <group attrs="{'invisible': [('state', '!=', 'review')]}" string="Step 5: Review Calculation">
                    <group>
                        <field name="review_cif_value" readonly="1"/>
                        <field name="review_total_duties" readonly="1"/>
                        <field name="review_local_charges" readonly="1"/>
                    </group>
                    <group>
                        <field name="review_lc_charges" readonly="1"/>
                        <field name="review_total_cost" readonly="1"/>
                    </group>
                </group>
                
                <!-- Step 6: Complete -->
                <div attrs="{'invisible': [('state', '!=', 'complete')]}">
                    <div class="alert alert-success" role="alert">
                        <h4 class="alert-heading">Calculation Complete!</h4>
                        <p>The landing cost has been calculated successfully.</p>
                        <hr/>
                        <p class="mb-0">Click "Create Document" to save the calculation.</p>
                    </div>
                </div>
                
                <footer>
                    <button name="action_previous" 
                            string="Previous" 
                            type="object"
                            class="btn-secondary"
                            attrs="{'invisible': [('state', '=', 'select_lc')]}"/>
                    <button name="action_next" 
                            string="Next" 
                            type="object"
                            class="btn-primary"
                            attrs="{'invisible': [('state', '=', 'complete')]"/>
                    <button name="action_create_document" 
                            string="Create Document" 
                            type="object"
                            class="btn-success"
                            attrs="{'invisible': [('state', '!=', 'complete')]"/>
                    <button string="Cancel" class="btn-secondary" special="cancel"/>
                </footer>
            </form>
        </field>
    </record>

    <record id="action_landing_cost_wizard" model="ir.actions.act_window">
        <field name="name">Calculate Landing Cost</field>
        <field name="res_model">landing.cost.wizard</field>
        <field name="view_mode">form</field>
        <field name="target">new</field>
    </record>

    <menuitem id="menu_landing_cost_wizard" 
              name="Calculate Landing Cost (Wizard)" 
              parent="menu_landing_cost_root"
              action="action_landing_cost_wizard"
              sequence="5"/>
</odoo>
```

---

## 6. REPORTS

### 6.1 Landed Cost Summary Report

QWeb report template for the landed cost summary:

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <!-- ================================================================== -->
    <!-- LANDED COST SUMMARY REPORT -->
    <!-- ================================================================== -->
    <template id="report_landed_cost_summary">
        <t t-call="web.html_container">
            <t t-foreach="docs" t-as="o">
                <t t-call="web.external_layout">
                    <div class="page">
                        <!-- Header -->
                        <div class="row">
                            <div class="col-12 text-center">
                                <h2>LANDED COST SUMMARY</h2>
                                <h4 t-field="o.name"/>
                            </div>
                        </div>
                        
                        <!-- Basic Information -->
                        <div class="row mt-4">
                            <div class="col-6">
                                <table class="table table-sm table-borderless">
                                    <tr>
                                        <td><strong>LC Number:</strong></td>
                                        <td t-field="o.lc_number"/>
                                    </tr>
                                    <tr>
                                        <td><strong>Supplier:</strong></td>
                                        <td t-field="o.partner_id.name"/>
                                    </tr>
                                    <tr>
                                        <td><strong>Date:</strong></td>
                                        <td t-field="o.date"/>
                                    </tr>
                                    <tr>
                                        <td><strong>B/L Number:</strong></td>
                                        <td t-field="o.bl_number"/>
                                    </tr>
                                </table>
                            </div>
                            <div class="col-6">
                                <table class="table table-sm table-borderless">
                                    <tr>
                                        <td><strong>Currency:</strong></td>
                                        <td t-field="o.currency_id.name"/>
                                    </tr>
                                    <tr>
                                        <td><strong>Exchange Rate:</strong></td>
                                        <td t-field="o.exchange_rate_customs"/>
                                    </tr>
                                    <tr>
                                        <td><strong>Status:</strong></td>
                                        <td t-field="o.state"/>
                                    </tr>
                                    <tr>
                                        <td><strong>Vessel:</strong></td>
                                        <td t-field="o.vessel_name"/>
                                    </tr>
                                </table>
                            </div>
                        </div>
                        
                        <!-- Cost Summary Table -->
                        <h4 class="mt-4">Cost Summary</h4>
                        <table class="table table-bordered table-sm">
                            <thead class="thead-light">
                                <tr>
                                    <th>Cost Component</th>
                                    <th class="text-right">Amount (BDT)</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td>FOB Value</td>
                                    <td class="text-right" t-field="o.fob_value_bdt"/>
                                </tr>
                                <tr>
                                    <td>Freight</td>
                                    <td class="text-right" t-field="o.freight_bdt"/>
                                </tr>
                                <tr>
                                    <td>Insurance</td>
                                    <td class="text-right" t-field="o.insurance_bdt"/>
                                </tr>
                                <tr class="table-primary">
                                    <td><strong>CIF Value</strong></td>
                                    <td class="text-right"><strong t-field="o.cif_value_bdt"/></td>
                                </tr>
                                <tr>
                                    <td colspan="2"><strong>Customs Duties:</strong></td>
                                </tr>
                                <tr>
                                    <td style="padding-left: 30px;">Customs Duty (CD)</td>
                                    <td class="text-right" t-field="o.cd_amount"/>
                                </tr>
                                <tr>
                                    <td style="padding-left: 30px;">Regulatory Duty (RD)</td>
                                    <td class="text-right" t-field="o.rd_amount"/>
                                </tr>
                                <tr>
                                    <td style="padding-left: 30px;">Supplementary Duty (SD)</td>
                                    <td class="text-right" t-field="o.sd_amount"/>
                                </tr>
                                <tr>
                                    <td style="padding-left: 30px;">VAT (15%)</td>
                                    <td class="text-right" t-field="o.vat_amount"/>
                                </tr>
                                <tr>
                                    <td style="padding-left: 30px;">Advance Income Tax (AIT)</td>
                                    <td class="text-right" t-field="o.ait_amount"/>
                                </tr>
                                <tr>
                                    <td style="padding-left: 30px;">Advance Trade VAT (ATV)</td>
                                    <td class="text-right" t-field="o.atv_amount"/>
                                </tr>
                                <tr class="table-secondary">
                                    <td><strong>Total Duties</strong></td>
                                    <td class="text-right"><strong t-field="o.total_duties"/></td>
                                </tr>
                                <tr>
                                    <td>Local Charges</td>
                                    <td class="text-right" t-field="o.total_local_charges"/>
                                </tr>
                                <tr>
                                    <td>LC &amp; Banking Charges</td>
                                    <td class="text-right" t-field="o.total_lc_charges"/>
                                </tr>
                                <tr class="table-success">
                                    <td><strong>TOTAL LANDED COST</strong></td>
                                    <td class="text-right"><strong t-field="o.total_landed_cost"/></td>
                                </tr>
                            </tbody>
                        </table>
                        
                        <!-- Product Details -->
                        <h4 class="mt-4">Product-wise Landed Cost</h4>
                        <table class="table table-bordered table-sm">
                            <thead class="thead-light">
                                <tr>
                                    <th>Product</th>
                                    <th>HS Code</th>
                                    <th class="text-right">Qty</th>
                                    <th class="text-right">FOB (BDT)</th>
                                    <th class="text-right">Duties</th>
                                    <th class="text-right">Total Cost</th>
                                    <th class="text-right">Per Unit</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr t-foreach="o.line_ids" t-as="line">
                                    <td t-field="line.product_id.name"/>
                                    <td t-field="line.hs_code"/>
                                    <td class="text-right">
                                        <span t-field="line.quantity"/>
                                        <span t-field="line.uom_id.name"/>
                                    </td>
                                    <td class="text-right" t-field="line.fob_value_bdt"/>
                                    <td class="text-right" t-field="line.total_duties"/>
                                    <td class="text-right" t-field="line.total_landed_cost"/>
                                    <td class="text-right" t-field="line.per_unit_cost"/>
                                </tr>
                            </tbody>
                        </table>
                        
                        <!-- Signatures -->
                        <div class="row mt-5">
                            <div class="col-4 text-center">
                                <hr/>
                                <p>Prepared By</p>
                            </div>
                            <div class="col-4 text-center">
                                <hr/>
                                <p>Checked By</p>
                            </div>
                            <div class="col-4 text-center">
                                <hr/>
                                <p>Approved By</p>
                            </div>
                        </div>
                    </div>
                </t>
            </t>
        </t>
    </template>

    <record id="action_report_landed_cost" model="ir.actions.report">
        <field name="name">Landed Cost Report</field>
        <field name="model">landing.cost</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">landing_cost.report_landed_cost_summary</field>
        <field name="report_file">landing_cost.report_landed_cost_summary</field>
        <field name="print_report_name">'Landed Cost - %s' % (object.name)</field>
        <field name="binding_model_id" ref="model_landing_cost"/>
        <field name="binding_type">report</field>
    </record>
</odoo>
```

### 6.2 Duty Analysis Report

```python
# -*- coding: utf-8 -*-
"""
Duty Analysis Report
Smart Distribution ERP - Landing Cost Module
"""

from odoo import models, fields, api, _
from odoo.tools import format_date


class DutyAnalysisReport(models.AbstractModel):
    """
    Duty Analysis Report
    
    Provides detailed analysis of customs duties by:
    - HS Code
    - Time period
    - Product category
    - Supplier
    """
    _name = 'report.landing_cost.duty_analysis'
    _description = 'Duty Analysis Report'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        """Generate report values"""
        docs = self.env['landing.cost'].browse(docids)
        
        # Aggregate data by HS Code
        hs_analysis = {}
        for doc in docs:
            for line in doc.line_ids:
                hs_code = line.hs_code or 'Unknown'
                if hs_code not in hs_analysis:
                    hs_analysis[hs_code] = {
                        'hs_code': hs_code,
                        'description': line.hs_code_id.name if line.hs_code_id else '',
                        'count': 0,
                        'quantity': 0,
                        'assessable_value': 0,
                        'cd': 0,
                        'rd': 0,
                        'sd': 0,
                        'vat': 0,
                        'ait': 0,
                        'atv': 0,
                        'total': 0,
                    }
                hs_data = hs_analysis[hs_code]
                hs_data['count'] += 1
                hs_data['quantity'] += line.quantity
                hs_data['assessable_value'] += line.assessable_value
                hs_data['cd'] += line.cd_amount
                hs_data['rd'] += line.rd_amount
                hs_data['sd'] += line.sd_amount
                hs_data['vat'] += line.vat_amount
                hs_data['ait'] += line.ait_amount
                hs_data['atv'] += line.atv_amount
                hs_data['total'] += line.total_duties
        
        # Calculate percentages
        total_duties = sum(d['total'] for d in hs_analysis.values())
        for hs_data in hs_analysis.values():
            hs_data['percentage'] = (hs_data['total'] / total_duties * 100) if total_duties else 0
        
        return {
            'docs': docs,
            'hs_analysis': sorted(hs_analysis.values(), key=lambda x: x['total'], reverse=True),
            'total_duties': total_duties,
            'date_from': data.get('date_from') if data else None,
            'date_to': data.get('date_to') if data else None,
        }
```

---

## 7. INTEGRATION POINTS

### 7.1 LC Management Integration

```python
# -*- coding: utf-8 -*-
"""
LC Management Integration
Fetch LC data for landed cost calculation
"""

from odoo import models, fields, api


class LandingCost(models.Model):
    _inherit = 'landing.cost'
    
    def fetch_lc_data(self):
        """Fetch relevant data from LC Management module"""
        self.ensure_one()
        if not self.lc_id:
            return False
        
        lc = self.lc_id
        
        # Fetch exchange rates
        self.exchange_rate_lc_opening = lc.exchange_rate or 0
        
        # Fetch bank charges
        self.lc_opening_commission = lc.opening_commission or 0
        self.swift_charges = lc.swift_charge or 0
        self.lc_amendment_charges = sum(lc.amendment_ids.mapped('charge_amount'))
        
        # Fetch supplier info
        self.partner_id = lc.partner_id
        
        # Fetch PO references
        self.purchase_order_ids = lc.purchase_order_ids
        
        return True


class LCManagement(models.Model):
    """Extend LC Management to link with Landing Cost"""
    _inherit = 'lc.management'
    
    landing_cost_ids = fields.One2many(
        'landing.cost',
        'lc_id',
        string='Landing Costs'
    )
    
    landing_cost_count = fields.Integer(
        string='Landing Cost Count',
        compute='_compute_landing_cost_count'
    )
    
    def _compute_landing_cost_count(self):
        for lc in self:
            lc.landing_cost_count = len(lc.landing_cost_ids)
    
    def action_create_landing_cost(self):
        """Create landing cost from LC"""
        self.ensure_one()
        
        landing_cost = self.env['landing.cost'].create({
            'lc_id': self.id,
            'exchange_rate_lc_opening': self.exchange_rate,
            'lc_opening_commission': self.opening_commission,
            'swift_charges': self.swift_charge,
        })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'landing.cost',
            'res_id': landing_cost.id,
            'view_mode': 'form',
        }
    
    def action_view_landing_costs(self):
        """View related landing costs"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Landing Costs',
            'res_model': 'landing.cost',
            'view_mode': 'tree,form',
            'domain': [('lc_id', '=', self.id)],
        }
```

### 7.2 Purchase Module Integration

```python
# -*- coding: utf-8 -*-
"""
Purchase Module Integration
Link landed cost with purchase orders
"""

from odoo import models, fields, api


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'
    
    landing_cost_ids = fields.Many2many(
        'landing.cost',
        'purchase_order_landing_cost_rel',
        'purchase_id',
        'landing_cost_id',
        string='Landing Costs'
    )
    
    total_landed_cost = fields.Monetary(
        string='Total Landed Cost',
        compute='_compute_total_landed_cost'
    )
    
    def _compute_total_landed_cost(self):
        for po in self:
            po.total_landed_cost = sum(
                lc.total_landed_cost for lc in po.landing_cost_ids 
                if lc.state == 'posted'
            )
    
    def action_create_landing_cost(self):
        """Create landed cost from PO"""
        self.ensure_one()
        
        # Validate PO is for import
        if not self.lc_id:
            raise UserError(_('This PO is not linked to an LC'))
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'landing.cost',
            'view_mode': 'form',
            'context': {
                'default_lc_id': self.lc_id.id,
                'default_purchase_order_ids': [(6, 0, [self.id])],
            }
        }


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'
    
    landing_cost_line_ids = fields.One2many(
        'landing.cost.line',
        'purchase_order_line_id',
        string='Landing Cost Lines'
    )
    
    landed_cost_per_unit = fields.Float(
        string='Landed Cost per Unit',
        compute='_compute_landed_cost'
    )
    
    def _compute_landed_cost(self):
        for line in self:
            total = sum(
                lcl.per_unit_cost * lcl.quantity 
                for lcl in line.landing_cost_line_ids
                if lcl.landing_cost_id.state == 'posted'
            )
            line.landed_cost_per_unit = total / line.product_qty if line.product_qty else 0
```

### 7.3 Inventory Module Integration

```python
# -*- coding: utf-8 -*-
"""
Inventory Module Integration
Update stock valuation with landed costs
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class StockPicking(models.Model):
    _inherit = 'stock.picking'
    
    landing_cost_id = fields.Many2one(
        'landing.cost',
        string='Landing Cost',
        help='Associated landed cost for this receipt'
    )
    
    def action_apply_landed_cost(self):
        """Apply landed cost to this receipt"""
        self.ensure_one()
        
        if not self.landing_cost_id:
            raise UserError(_('No landing cost associated with this receipt'))
        
        # Apply landed costs to stock valuation layers
        for move in self.move_ids:
            landed_cost_line = self.env['landing.cost.line'].search([
                ('landing_cost_id', '=', self.landing_cost_id.id),
                ('product_id', '=', move.product_id.id),
            ], limit=1)
            
            if landed_cost_line:
                # Update stock valuation layer
                for svl in move.stock_valuation_layer_ids:
                    svl.unit_cost = landed_cost_line.per_unit_cost
                    svl.value = svl.unit_cost * svl.quantity


class StockValuationLayer(models.Model):
    _inherit = 'stock.valuation.layer'
    
    landing_cost_line_id = fields.Many2one(
        'landing.cost.line',
        string='Landing Cost Line'
    )
    
    is_landed_cost = fields.Boolean(
        string='Is Landed Cost',
        default=False,
        help='This layer represents a landed cost adjustment'
    )
```

### 7.4 Accounting Module Integration

```python
# -*- coding: utf-8 -*-
"""
Accounting Module Integration
Create journal entries for landed costs
"""

from odoo import models, fields, api, _


class LandingCost(models.Model):
    _inherit = 'landing.cost'
    
    def _create_journal_entries(self):
        """Create comprehensive journal entries for landed cost"""
        self.ensure_one()
        
        move_lines = []
        company_currency = self.company_id.currency_id
        
        # Get accounts
        inventory_account = self.env['account.account'].search([
            ('code', '=', '110100'),  # Inventory Asset
            ('company_id', '=', self.company_id.id)
        ], limit=1)
        
        clearing_account = self.env['account.account'].search([
            ('code', '=', '210900'),  # Landed Cost Clearing
            ('company_id', '=', self.company_id.id)
        ], limit=1)
        
        # Create entry for each product line
        for line in self.line_ids:
            if line.total_landed_cost <= 0:
                continue
            
            # Debit: Inventory Asset (per product)
            move_lines.append((0, 0, {
                'name': f'Landed Cost - {line.product_id.name}',
                'debit': line.total_landed_cost,
                'credit': 0.0,
                'account_id': inventory_account.id,
                'product_id': line.product_id.id,
                'quantity': line.quantity,
            }))
        
        # Credit: Clearing Account (total)
        if move_lines and clearing_account:
            move_lines.append((0, 0, {
                'name': 'Landed Cost Clearing',
                'debit': 0.0,
                'credit': self.total_landed_cost,
                'account_id': clearing_account.id,
            }))
        
        # Create the journal entry
        if move_lines:
            move_vals = {
                'ref': self.name,
                'journal_id': self.journal_id.id,
                'date': self.date,
                'line_ids': move_lines,
                'landing_cost_id': self.id,
            }
            move = self.env['account.move'].create(move_vals)
            move.action_post()
            self.account_move_id = move.id
        
        return True
    
    def _reverse_journal_entries(self):
        """Reverse journal entries when cancelling"""
        if self.account_move_id:
            self.account_move_id.button_cancel()


class AccountMove(models.Model):
    _inherit = 'account.move'
    
    landing_cost_id = fields.Many2one(
        'landing.cost',
        string='Landing Cost',
        readonly=True,
        copy=False
    )
    
    is_landed_cost_entry = fields.Boolean(
        string='Is Landed Cost Entry',
        compute='_compute_is_landed_cost_entry',
        store=True
    )
    
    @api.depends('landing_cost_id')
    def _compute_is_landed_cost_entry(self):
        for move in self:
            move.is_landed_cost_entry = bool(move.landing_cost_id)


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'
    
    landed_cost_line_id = fields.Many2one(
        'landing.cost.line',
        string='Landing Cost Line'
    )
```

---

## 8. HS CODE MASTER DATA MANAGEMENT

### 8.1 HS Code Import Wizard

```python
# -*- coding: utf-8 -*-
"""
HS Code Import Wizard
Import HS codes from CSV/Excel files
"""

from odoo import models, fields, api, _
from odoo.exceptions import UserError
import base64
import csv
import io


class HSCodeImportWizard(models.TransientModel):
    """Wizard for importing HS codes from files"""
    _name = 'hs.code.import.wizard'
    _description = 'HS Code Import Wizard'
    
    file = fields.Binary(
        string='File',
        required=True
    )
    
    file_name = fields.Char(
        string='File Name'
    )
    
    file_type = fields.Selection([
        ('csv', 'CSV'),
        ('excel', 'Excel'),
    ], string='File Type', default='csv')
    
    effective_from = fields.Date(
        string='Effective From',
        required=True,
        default=fields.Date.today
    )
    
    update_existing = fields.Boolean(
        string='Update Existing',
        default=False,
        help='Update existing HS codes or skip them'
    )
    
    preview_lines = fields.Text(
        string='Preview',
        readonly=True
    )
    
    import_count = fields.Integer(
        string='Records to Import',
        readonly=True
    )
    
    def action_preview(self):
        """Preview the file content"""
        self.ensure_one()
        
        if not self.file:
            raise UserError(_('Please upload a file'))
        
        # Decode file
        file_data = base64.b64decode(self.file)
        
        if self.file_type == 'csv':
            reader = csv.DictReader(io.StringIO(file_data.decode('utf-8')))
            rows = list(reader)[:10]  # Preview first 10 rows
            
            preview = "Preview (first 10 rows):\n"
            preview += "=" * 80 + "\n"
            for row in rows:
                preview += f"Code: {row.get('code', 'N/A')}, Name: {row.get('name', 'N/A')[:50]}\n"
            
            self.preview_lines = preview
            self.import_count = len(list(csv.DictReader(io.StringIO(file_data.decode('utf-8')))))
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': self._name,
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'new',
        }
    
    def action_import(self):
        """Import HS codes from file"""
        self.ensure_one()
        
        if not self.file:
            raise UserError(_('Please upload a file'))
        
        file_data = base64.b64decode(self.file)
        imported = 0
        updated = 0
        errors = []
        
        if self.file_type == 'csv':
            reader = csv.DictReader(io.StringIO(file_data.decode('utf-8')))
            
            for row in reader:
                try:
                    code = row.get('code', '').strip()
                    if not code:
                        continue
                    
                    vals = {
                        'code': code,
                        'name': row.get('name', ''),
                        'description_local': row.get('description_local', ''),
                        'cd_rate': float(row.get('cd_rate', 0) or 0),
                        'rd_rate': float(row.get('rd_rate', 0) or 0),
                        'sd_rate': float(row.get('sd_rate', 0) or 0),
                        'vat_rate': float(row.get('vat_rate', 15) or 15),
                        'ait_rate': float(row.get('ait_rate', 0) or 0),
                        'atv_rate': float(row.get('atv_rate', 0) or 0),
                        'effective_from': self.effective_from,
                    }
                    
                    # Check if exists
                    existing = self.env['hs.code'].search([('code', '=', code)], limit=1)
                    
                    if existing:
                        if self.update_existing:
                            existing.write(vals)
                            updated += 1
                    else:
                        self.env['hs.code'].create(vals)
                        imported += 1
                        
                except Exception as e:
                    errors.append(f"Row {imported + updated}: {str(e)}")
        
        # Show result
        message = f"Import Complete:\n"
        message += f"- Imported: {imported}\n"
        message += f"- Updated: {updated}\n"
        if errors:
            message += f"- Errors: {len(errors)}\n"
            message += "\nErrors:\n" + "\n".join(errors[:10])
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Import Complete'),
                'message': message,
                'type': 'success' if not errors else 'warning',
            }
        }
```

### 8.2 Sample HS Code Data for Bangladesh

```csv
code,name,cd_rate,rd_rate,sd_rate,vat_rate,ait_rate,atv_rate
96190010,"Baby diapers, napkin liners and similar articles",25,0,0,15,3,0
96190090,"Sanitary towels, tampons and similar articles",25,0,0,15,3,0
33072000,"Personal deodorants and antiperspirants",25,0,20,15,3,0
33074900,"Perfumes and toilet waters",25,0,45,15,5,0
22021000,"Waters, including mineral and aerated",25,0,0,15,3,0
19059000,"Bread, pastry, cakes, biscuits",25,0,0,15,3,0
40151100,"Surgical gloves",0,0,0,15,0,0
40151900,"Gloves of vulcanised rubber",25,0,0,15,3,0
30051000,"Adhesive dressings",25,0,0,15,3,0
33061000,"Dentifrices",25,0,0,15,3,0
```

---

## 9. TESTING REQUIREMENTS

### 9.1 Unit Test Cases

```python
# -*- coding: utf-8 -*-
"""
Landing Cost Module - Unit Tests
Smart Distribution ERP
"""

from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
from decimal import Decimal


class TestLandingCostCalculation(TransactionCase):
    """Test landing cost calculation logic"""
    
    def setUp(self):
        super().setUp()
        self.HSCode = self.env['hs.code']
        self.LandingCost = self.env['landing.cost']
        self.LandingCostLine = self.env['landing.cost.line']
        self.Product = self.env['product.product']
        self.Partner = self.env['res.partner']
        
        # Create test data
        self.partner = self.Partner.create({
            'name': 'Test Supplier',
            'supplier_rank': 1,
        })
        
        self.hs_code = self.HSCode.create({
            'code': '96190010',
            'name': 'Test Baby Diapers',
            'cd_rate': 25.0,
            'rd_rate': 0.0,
            'sd_rate': 0.0,
            'vat_rate': 15.0,
            'ait_rate': 3.0,
            'atv_rate': 0.0,
            'effective_from': '2026-01-01',
        })
        
        self.product = self.Product.create({
            'name': 'Test Diapers',
            'type': 'product',
            'hs_code_id': self.hs_code.id,
            'weight': 0.5,
            'volume': 0.01,
        })
    
    def test_01_duty_calculation(self):
        """Test basic duty calculation"""
        # Create landing cost
        lc = self.LandingCost.create({
            'date': '2026-02-01',
            'exchange_rate_customs': 110.50,
        })
        
        # Create line
        line = self.LandingCostLine.create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'hs_code_id': self.hs_code.id,
            'quantity': 1000,
            'weight_kg': 500,
            'fob_price_foreign': 5.0,
        })
        
        # Verify calculations
        self.assertEqual(line.fob_value_foreign, 5000.0)  # 1000 * 5
        self.assertEqual(line.assessable_value, 5000.0 * 110.50)  # FOB * exchange rate
        
        # Check duties
        expected_cd = line.assessable_value * 0.25
        self.assertAlmostEqual(line.cd_amount, expected_cd, places=2)
        
        expected_ait = line.assessable_value * 0.03
        self.assertAlmostEqual(line.ait_amount, expected_ait, places=2)
    
    def test_02_vat_calculation(self):
        """Test VAT calculation with cascading duties"""
        # Update HS code with SD
        self.hs_code.sd_rate = 10.0
        
        lc = self.LandingCost.create({
            'date': '2026-02-01',
            'exchange_rate_customs': 110.0,
        })
        
        line = self.LandingCostLine.create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'hs_code_id': self.hs_code.id,
            'quantity': 100,
            'fob_price_foreign': 10.0,
        })
        
        # VAT base should include AV + CD + RD + SD
        expected_vat_base = line.assessable_value + line.cd_amount + line.sd_amount
        self.assertAlmostEqual(line.vat_base, expected_vat_base, places=2)
        
        # VAT should be 15% of VAT base
        expected_vat = expected_vat_base * 0.15
        self.assertAlmostEqual(line.vat_amount, expected_vat, places=2)
    
    def test_03_cost_allocation_by_weight(self):
        """Test cost allocation by weight"""
        lc = self.LandingCost.create({
            'date': '2026-02-01',
            'exchange_rate_customs': 110.0,
            'freight_bdt': 10000,
            'freight_allocation_method': 'by_weight',
        })
        
        # Create two product lines
        line1 = self.LandingCostLine.create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 100,
            'weight_kg': 100,
        })
        
        product2 = self.Product.create({
            'name': 'Test Product 2',
            'type': 'product',
            'weight': 2.0,
        })
        
        line2 = self.LandingCostLine.create({
            'landing_cost_id': lc.id,
            'product_id': product2.id,
            'quantity': 100,
            'weight_kg': 200,
        })
        
        # Trigger allocation
        lc.action_calculate()
        
        # Line 1 should get 1/3 of freight (100/300)
        # Line 2 should get 2/3 of freight (200/300)
        self.assertAlmostEqual(line1.freight_allocated, 3333.33, places=2)
        self.assertAlmostEqual(line2.freight_allocated, 6666.67, places=2)
    
    def test_04_invalid_hs_code_format(self):
        """Test HS code format validation"""
        with self.assertRaises(ValidationError):
            self.HSCode.create({
                'code': '1234',  # Invalid - only 4 digits
                'name': 'Invalid Code',
            })
    
    def test_05_workflow_transitions(self):
        """Test workflow state transitions"""
        lc = self.LandingCost.create({
            'date': '2026-02-01',
            'exchange_rate_customs': 110.0,
        })
        
        # Initial state should be draft
        self.assertEqual(lc.state, 'draft')
        
        # Add a line
        self.LandingCostLine.create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 100,
        })
        
        # Submit for approval
        lc.action_submit_for_approval()
        self.assertEqual(lc.state, 'pending')
        
        # Approve
        lc.action_approve()
        self.assertEqual(lc.state, 'approved')
    
    def test_06_exchange_rate_validation(self):
        """Test exchange rate validation"""
        with self.assertRaises(ValidationError):
            self.LandingCost.create({
                'date': '2026-02-01',
                'exchange_rate_customs': 0,  # Invalid - must be positive
            })
        
        with self.assertRaises(ValidationError):
            self.LandingCost.create({
                'date': '2026-02-01',
                'exchange_rate_customs': 1000,  # Suspiciously high
            })


class TestHSCode(TransactionCase):
    """Test HS Code model"""
    
    def setUp(self):
        super().setUp()
        self.HSCode = self.env['hs.code']
    
    def test_01_hs_code_creation(self):
        """Test HS code creation"""
        hs = self.HSCode.create({
            'code': '96190010',
            'name': 'Baby Diapers',
            'cd_rate': 25.0,
            'vat_rate': 15.0,
        })
        
        self.assertEqual(hs.code, '96190010')
        self.assertEqual(hs.chapter, '96')
        self.assertEqual(hs.heading, '9619')
        self.assertEqual(hs.subheading, '961900')
    
    def test_02_hs_code_uniqueness(self):
        """Test HS code uniqueness constraint"""
        self.HSCode.create({
            'code': '12345678',
            'name': 'Test Code 1',
        })
        
        with self.assertRaises(Exception):  # IntegrityError
            self.HSCode.create({
                'code': '12345678',
                'name': 'Test Code 2',
            })


class TestCostAllocation(TransactionCase):
    """Test cost allocation algorithms"""
    
    def test_01_allocation_by_quantity(self):
        """Test allocation by quantity"""
        from ..models.allocation import CostAllocator, AllocationLine, AllocationMethod
        
        lines = [
            AllocationLine(1, Decimal('100'), Decimal('50'), Decimal('1'), Decimal('500')),
            AllocationLine(2, Decimal('200'), Decimal('100'), Decimal('2'), Decimal('1000')),
        ]
        
        allocator = CostAllocator(Decimal('30000'), lines)
        result = allocator.allocate(AllocationMethod.BY_QUANTITY)
        
        # 100:200 ratio = 1:2, so 10000:20000
        self.assertEqual(result[0].allocated_amount, Decimal('10000'))
        self.assertEqual(result[1].allocated_amount, Decimal('20000'))
    
    def test_02_allocation_equal(self):
        """Test equal allocation"""
        from ..models.allocation import CostAllocator, AllocationLine, AllocationMethod
        
        lines = [
            AllocationLine(1, Decimal('100'), Decimal('50'), Decimal('1'), Decimal('500')),
            AllocationLine(2, Decimal('200'), Decimal('100'), Decimal('2'), Decimal('1000')),
            AllocationLine(3, Decimal('300'), Decimal('150'), Decimal('3'), Decimal('1500')),
        ]
        
        allocator = CostAllocator(Decimal('30000'), lines)
        result = allocator.allocate(AllocationMethod.EQUAL)
        
        # Equal split: 10000 each
        self.assertEqual(result[0].allocated_amount, Decimal('10000'))
        self.assertEqual(result[1].allocated_amount, Decimal('10000'))
        self.assertEqual(result[2].allocated_amount, Decimal('10000'))
```

### 9.2 Accuracy Testing Checklist

| Test Case | Expected Result | Tolerance |
|-----------|----------------|-----------|
| CIF = FOB + Freight + Insurance | Exact match | ±0.01 BDT |
| AV = CIF × Exchange Rate | Exact match | ±0.01 BDT |
| CD = AV × CD% | Exact match | ±0.01 BDT |
| RD = AV × RD% | Exact match | ±0.01 BDT |
| SD = (AV + CD + RD) × SD% | Exact match | ±0.01 BDT |
| VAT = (AV + CD + RD + SD) × 15% | Exact match | ±0.01 BDT |
| AIT = AV × AIT% | Exact match | ±0.01 BDT |
| Total Duties = Sum of all duties | Exact match | ±0.01 BDT |
| Total Landed Cost = CIF + Duties + Local + LC | Exact match | ±0.01 BDT |
| Per Unit Cost = Total / Quantity | Exact match | ±0.0001 BDT |
| Allocation Sum = Total Cost | Exact match | ±0.01 BDT |

---

## 10. PERFORMANCE CONSIDERATIONS

### 10.1 Calculation Optimization

```python
# -*- coding: utf-8 -*-
"""
Performance Optimization for Landing Cost Calculations
"""

from odoo import models, api
from odoo.tools import ormcache


class LandingCostOptimizer:
    """Optimization utilities for landing cost calculations"""
    
    @staticmethod
    @ormcache('hs_code_id')
    def get_hs_rates(hs_code_id):
        """Cache HS code rates to avoid repeated database queries"""
        hs_code = self.env['hs.code'].browse(hs_code_id)
        return {
            'cd_rate': hs_code.cd_rate,
            'rd_rate': hs_code.rd_rate,
            'sd_rate': hs_code.sd_rate,
            'vat_rate': hs_code.vat_rate,
            'ait_rate': hs_code.ait_rate,
            'atv_rate': hs_code.atv_rate,
        }
    
    @staticmethod
    def batch_calculate_lines(line_ids):
        """Calculate multiple lines in batch for better performance"""
        lines = self.env['landing.cost.line'].browse(line_ids)
        
        # Pre-fetch all related data
        lines.mapped('product_id')
        lines.mapped('hs_code_id')
        
        # Calculate all lines
        for line in lines:
            line.calculate_landed_cost()
        
        return True
```

### 10.2 Database Indexing Strategy

```sql
-- Performance indexes for common queries
CREATE INDEX CONCURRENTLY idx_landing_cost_line_lookup 
ON landing_cost_line(landing_cost_id, product_id, hs_code_id);

CREATE INDEX CONCURRENTLY idx_hs_code_lookup 
ON hs_code(code, active, effective_from, effective_to);

CREATE INDEX CONCURRENTLY idx_landing_cost_date_state 
ON landing_cost(date, state, company_id);
```

---

## 11. IMPLEMENTATION GUIDELINES

### 11.1 Module Structure

```
landing_cost/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── landing_cost.py          # Main landing cost model
│   ├── landing_cost_line.py     # Product lines
│   ├── landing_cost_component.py
│   ├── hs_code.py               # HS Code master
│   └── allocation.py            # Allocation algorithms
├── views/
│   ├── landing_cost_views.xml
│   ├── landing_cost_line_views.xml
│   ├── hs_code_views.xml
│   └── wizard_views.xml
├── wizards/
│   ├── __init__.py
│   ├── landing_cost_wizard.py
│   └── hs_code_import_wizard.py
├── reports/
│   ├── __init__.py
│   ├── landed_cost_report.py
│   └── duty_analysis_report.py
├── data/
│   ├── sequence.xml
│   └── sample_hs_codes.csv
├── security/
│   ├── ir.model.access.csv
│   └── landing_cost_security.xml
└── tests/
    ├── __init__.py
    └── test_landing_cost.py
```

### 11.2 Module Manifest

```python
# __manifest__.py
{
    'name': 'Landing Cost Calculator',
    'version': '1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Bangladesh Customs Landed Cost Calculation',
    'description': '''
        Comprehensive landed cost calculator for Bangladesh imports.
        
        Features:
        - Sequential duty calculation (CD, RD, SD, VAT, AIT, ATV)
        - 6 cost allocation methods
        - Multi-currency exchange rate handling
        - HS Code master with rate history
        - Integration with LC, Purchase, Inventory, and Accounting modules
    ''',
    'author': 'Unisoft Solutions',
    'website': 'https://unisoftbd.com',
    'depends': [
        'base',
        'stock',
        'stock_account',
        'purchase',
        'account',
        'lc_management',  # Custom LC module
    ],
    'data': [
        'security/landing_cost_security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/landing_cost_views.xml',
        'views/hs_code_views.xml',
        'views/wizard_views.xml',
        'reports/landed_cost_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

---

## 12. APPENDICES

### Appendix A: Calculation Examples

**Example 1: Baby Diapers Import**
```
Product: Baby Diapers (HS Code: 96190010)
Quantity: 1,000 packs
FOB Price: USD 5.00 per pack
Freight: USD 800
Insurance: USD 150
Exchange Rate: 110.50 BDT/USD
Duty Rates: CD=25%, RD=0%, SD=0%, VAT=15%, AIT=3%, ATV=0%

Calculation:
1. FOB Value: 1,000 × USD 5 = USD 5,000
2. CIF: USD 5,000 + 800 + 150 = USD 5,950
3. Assessable Value: USD 5,950 × 110.50 = BDT 657,475
4. CD: BDT 657,475 × 25% = BDT 164,368.75
5. RD: BDT 0 (0%)
6. SD: BDT 0 (0%)
7. VAT Base: 657,475 + 164,368.75 = BDT 821,843.75
8. VAT: BDT 821,843.75 × 15% = BDT 123,276.56
9. AIT: BDT 657,475 × 3% = BDT 19,724.25
10. ATV: BDT 0 (0%)

Total Duties: 164,368.75 + 123,276.56 + 19,724.25 = BDT 307,369.56
```

**Example 2: Cosmetics with SD**
```
Product: Perfume (HS Code: 33074900)
Quantity: 500 bottles
FOB Price: USD 20.00 per bottle
Freight: USD 500
Insurance: USD 100
Exchange Rate: 110.00 BDT/USD
Duty Rates: CD=25%, RD=0%, SD=45%, VAT=15%, AIT=5%, ATV=0%

Calculation:
1. FOB Value: 500 × USD 20 = USD 10,000
2. CIF: USD 10,000 + 500 + 100 = USD 10,600
3. Assessable Value: USD 10,600 × 110 = BDT 1,166,000
4. CD: BDT 1,166,000 × 25% = BDT 291,500
5. RD: BDT 0 (0%)
6. SD Base: 1,166,000 + 291,500 = BDT 1,457,500
7. SD: BDT 1,457,500 × 45% = BDT 655,875
8. VAT Base: 1,166,000 + 291,500 + 655,875 = BDT 2,113,375
9. VAT: BDT 2,113,375 × 15% = BDT 317,006.25
10. AIT: BDT 1,166,000 × 5% = BDT 58,300

Total Duties: 291,500 + 655,875 + 317,006.25 + 58,300 = BDT 1,322,681.25
```

### Appendix B: Bangladesh Customs Regulations Reference

| Duty Type | Legal Basis | Calculation Method |
|-----------|-------------|-------------------|
| Customs Duty | Customs Act 1969 | Ad valorem on AV |
| Regulatory Duty | Finance Act | Ad valorem on AV |
| Supplementary Duty | VAT Act 1991 | Cascading on AV+CD+RD |
| VAT | VAT Act 1991 | 15% on AV+CD+RD+SD |
| AIT | Income Tax Ordinance | Ad valorem on AV |
| ATV | VAT Act 1991 | Ad valorem on total |

### Appendix C: Validation Rules

| Rule | Error Message | Severity |
|------|--------------|----------|
| Exchange rate must be positive | "Customs exchange rate must be greater than 0" | Error |
| Exchange rate > 500 | "Exchange rate seems too high (>500)" | Warning |
| HS Code must be 8 digits | "HS Code must be exactly 8 digits" | Error |
| CIF < FOB × 0.95 | "CIF value seems too low compared to FOB" | Warning |
| Quantity must be positive | "Quantity must be positive" | Error |
| Total allocation = 100% | "Total allocation must equal 100%" | Error |
| Duty rates cannot be negative | "Duty rates cannot be negative" | Error |

---

**END OF DOCUMENT**

---

**Document Control**

| Version | Date | Author | Changes | Reviewed By |
|---------|------|--------|---------|-------------|
| 1.0 | 2026-02-03 | Lead Technical Architect | Initial version | Technical Team |

**Distribution List:**
- Project Manager
- Technical Lead
- Development Team
- QA Lead
- Business Analyst
