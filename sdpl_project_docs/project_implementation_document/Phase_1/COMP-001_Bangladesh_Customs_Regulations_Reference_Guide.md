# BANGLADESH CUSTOMS REGULATIONS REFERENCE GUIDE
## Smart Distribution ERP Implementation
### COMP-001 | Phase 1: Pre-UAT Compliance Requirements

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | COMP-001 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Compliance Specialist |
| Date | February 04, 2026 |
| Priority | High |
| Related Documents | MOD-001 LC Management, MOD-002 Landing Cost Calculator |
| Review Cycle | Annual / Regulatory Change |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Applicable Regulations](#2-applicable-regulations)
3. [Import Process Overview](#3-import-process-overview)
4. [HS Code Classification](#4-hs-code-classification)
5. [Customs Duty Calculation](#5-customs-duty-calculation)
6. [Document Requirements](#6-document-requirements)
7. [ASYCUDA World System](#7-asycuda-world-system)
8. [C&F Agent Management](#8-cf-agent-management)
9. [Customs Clearance Process](#9-customs-clearance-process)
10. [ERP Integration Points](#10-erp-integration-points)
11. [Compliance Checklist](#11-compliance-checklist)
12. [Common Issues and Resolutions](#12-common-issues-and-resolutions)
13. [Regulatory Updates](#13-regulatory-updates)
14. [Appendices](#14-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Purpose

This document provides a comprehensive reference guide for Bangladesh customs regulations as applicable to Smart Distribution's import operations. It serves as the authoritative source for customs compliance within the ERP implementation, ensuring accurate duty calculation, proper documentation, and regulatory adherence.

### 1.2 Scope

| Area | Coverage |
|------|----------|
| Import Regulations | Bangladesh Customs Act 1969 and amendments |
| Tariff Classification | HS Code classification for company products |
| Duty Calculation | CD, SD, VAT, AIT calculation formulas |
| Documentation | Required import documents |
| Clearance Process | Step-by-step customs clearance |
| ERP Integration | Odoo module configuration for customs |

### 1.3 Key Regulatory Bodies

| Authority | Role | Contact |
|-----------|------|---------|
| National Board of Revenue (NBR) | Tax policy and administration | www.nbr.gov.bd |
| Bangladesh Customs | Import/export regulation | www.bangladeshcustoms.gov.bd |
| Bangladesh Bank | Foreign exchange control | www.bb.org.bd |
| Ministry of Commerce | Trade policy | www.mincom.gov.bd |

---

## 2. APPLICABLE REGULATIONS

### 2.1 Primary Legislation

| Regulation | Description | Relevance |
|------------|-------------|-----------|
| Customs Act 1969 | Primary customs legislation | Import procedures |
| Import Policy Order (IPO) 2021-2024 | Current import policy | Product eligibility |
| VAT and SD Act 2012 | VAT on imports | VAT calculation |
| Income Tax Ordinance 1984 | AIT provisions | AIT deduction |
| Foreign Exchange Regulation Act 1947 | FX transactions | LC payments |
| SRO (Statutory Regulatory Orders) | Specific duties/exemptions | Rate changes |

### 2.2 Relevant SROs (As of 2026)

| SRO Number | Subject | Impact |
|------------|---------|--------|
| SRO 180/2025 | Customs duty rates | Base CD rates |
| SRO 181/2025 | Supplementary duty rates | SD rates |
| SRO 182/2025 | Regulatory duty | RD rates |
| SRO 183/2025 | VAT exemptions | VAT treatment |
| SRO 184/2025 | AIT rates | AIT calculation |

### 2.3 Import Policy Order Highlights

**General Provisions:**
- All imports require valid IRC (Import Registration Certificate)
- Commercial imports must go through banking channel (LC/TT)
- Certain items require special permission (controlled items)

**Smart Distribution Relevant Provisions:**
- Baby care products: Freely importable
- Tissue products: Freely importable
- Packaging materials: Freely importable
- Raw materials for manufacturing: Freely importable

---

## 3. IMPORT PROCESS OVERVIEW

### 3.1 End-to-End Import Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    IMPORT PROCESS FLOW                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌────────────┐    ┌────────────┐    ┌────────────┐    ┌────────────┐ │
│   │    PRE-    │ →  │    LC      │ →  │  SHIPMENT  │ →  │  CUSTOMS   │ │
│   │   IMPORT   │    │  OPENING   │    │  & TRANSIT │    │ CLEARANCE  │ │
│   └────────────┘    └────────────┘    └────────────┘    └────────────┘ │
│        │                 │                 │                 │          │
│        ▼                 ▼                 ▼                 ▼          │
│   • Proforma       • LC Application   • B/L Receipt     • IGM Filing    │
│   • IRC Check      • Bank Approval    • Shipping Docs   • B/E Filing    │
│   • Budget         • LC Issuance      • Insurance       • Duty Payment  │
│   • Vendor         • Amendment        • Transit         • Examination   │
│     Selection        (if any)         • Arrival         • Release       │
│                                                                          │
│   ┌────────────┐    ┌────────────┐    ┌────────────┐    ┌────────────┐ │
│   │   GOODS    │ →  │  COSTING   │ →  │ ACCOUNTING │ →  │  COMPLETE  │ │
│   │  RECEIPT   │    │ & LANDING  │    │   ENTRY    │    │            │ │
│   └────────────┘    └────────────┘    └────────────┘    └────────────┘ │
│        │                 │                 │                 │          │
│        ▼                 ▼                 ▼                 ▼          │
│   • GRN Creation   • Duty Calc       • Vendor Bill      • LC Closure   │
│   • Quality Check  • Landing Cost    • Duty Entry       • Archive      │
│   • Inventory      • Cost Update     • Bank Payment     • Reporting    │
│     Update                                                              │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Timeline Overview

| Stage | Typical Duration | Responsible |
|-------|------------------|-------------|
| Proforma to LC Opening | 3-5 days | Import Dept + Bank |
| LC Opening to Shipment | 15-45 days | Vendor + Shipping |
| Shipping to Arrival | 20-45 days | Shipping Line |
| Arrival to Clearance | 5-10 days | C&F Agent |
| Clearance to Warehouse | 1-2 days | Logistics |
| **Total Lead Time** | **45-100 days** | - |

### 3.3 Key Stakeholders

| Stakeholder | Role | Information Exchange |
|-------------|------|----------------------|
| Vendor/Supplier | Goods provider | Proforma, Packing List |
| Bank (LC Issuing) | LC issuance and payment | LC, Amendments, Payment |
| Shipping Line | Goods transport | B/L, Arrival Notice |
| C&F Agent | Customs clearance | B/E, Duty Documents |
| Customs Authority | Regulatory | Assessment, Release |
| Insurance Company | Cargo insurance | Insurance Certificate |

---

## 4. HS CODE CLASSIFICATION

### 4.1 Harmonized System Overview

The Harmonized System (HS) is an international nomenclature for classification of products. Bangladesh uses 8-digit HS codes (6-digit international + 2-digit national).

**Structure:**
```
3307.90.00
│    │  │
│    │  └── National subdivision (Bangladesh)
│    └───── HS subheading (international)
└────────── HS chapter (international)
```

### 4.2 Smart Distribution Product HS Codes

| Product Category | HS Code | Description | CD% | SD% | VAT% | AIT% |
|------------------|---------|-------------|-----|-----|------|------|
| Wet Wipes (Baby) | 3307.90.00 | Toiletry preparations | 25% | 0% | 15% | 5% |
| Wet Wipes (Alcohol) | 3307.90.00 | Toiletry preparations | 25% | 0% | 15% | 5% |
| Tissue Paper (Box) | 4818.20.00 | Handkerchiefs, tissues | 25% | 0% | 15% | 5% |
| Tissue Paper (Roll) | 4818.10.00 | Toilet paper | 25% | 0% | 15% | 5% |
| Kitchen Towel | 4818.20.00 | Household paper | 25% | 0% | 15% | 5% |
| Napkins | 4818.30.00 | Tablecloths and napkins | 25% | 0% | 15% | 5% |
| Baby Diapers | 9619.00.10 | Babies' napkins | 25% | 20% | 15% | 5% |
| Raw Material - Pulp | 4703.21.00 | Chemical wood pulp | 5% | 0% | 15% | 5% |
| Raw Material - Nonwoven | 5603.11.00 | Nonwoven fabric | 10% | 0% | 15% | 5% |
| Packaging - Plastic | 3923.29.00 | Bags, pouches | 10% | 0% | 15% | 5% |
| Packaging - Carton | 4819.10.00 | Cartons, boxes | 25% | 0% | 15% | 5% |

### 4.3 HS Code Determination Process

```
HS CODE DETERMINATION FLOWCHART
===============================

Start
  │
  ├── What is the primary material?
  │   ├── Paper/Pulp → Chapter 47-48
  │   ├── Plastic → Chapter 39
  │   ├── Textile/Nonwoven → Chapter 55-56
  │   └── Cosmetic/Toiletry → Chapter 33
  │
  ├── What is the product function?
  │   ├── Hygiene/Personal care → 3307
  │   ├── Household cleaning → 4818
  │   └── Baby care → 9619
  │
  ├── Any specific characteristics?
  │   ├── Impregnated with substance → Check notes
  │   ├── For medical use → Check Chapter 30
  │   └── Standard consumer → Continue
  │
  └── Determine 8-digit code
      │
      └── Verify with Customs Tariff Schedule
```

### 4.4 HS Code Verification

**Official Reference:** Bangladesh Customs Tariff Schedule
- Available at: www.bangladeshcustoms.gov.bd
- Updated: With each budget announcement (June)

**Verification Steps:**
1. Consult official tariff schedule
2. Review chapter/section notes
3. Consider product composition
4. Check for specific SRO exemptions
5. Confirm with C&F agent if unclear

---

## 5. CUSTOMS DUTY CALCULATION

### 5.1 Duty Components

| Component | Full Name | Base | Rate Range |
|-----------|-----------|------|------------|
| CD | Customs Duty | Assessable Value | 0-25% |
| SD | Supplementary Duty | AV + CD | 0-500% |
| VAT | Value Added Tax | AV + CD + SD | 15% |
| AIT | Advance Income Tax | CIF Value | 5-7.5% |
| RD | Regulatory Duty | AV + CD | 0-10% |
| CESS | Infrastructure CESS | AV | 0-4% |

### 5.2 Calculation Formulas

```
DUTY CALCULATION FORMULAS
=========================

Step 1: Determine Assessable Value (AV)
───────────────────────────────────────
AV = CIF Value × Exchange Rate

Where:
- CIF = Cost + Insurance + Freight
- Exchange Rate = Bangladesh Bank rate on assessment date

Step 2: Calculate Customs Duty (CD)
───────────────────────────────────
CD = AV × CD Rate

Step 3: Calculate Supplementary Duty (SD)
─────────────────────────────────────────
SD = (AV + CD) × SD Rate

Step 4: Calculate Regulatory Duty (RD) if applicable
────────────────────────────────────────────────────
RD = (AV + CD) × RD Rate

Step 5: Calculate Value Added Tax (VAT)
───────────────────────────────────────
VAT = (AV + CD + SD + RD) × 15%

Step 6: Calculate Advance Income Tax (AIT)
──────────────────────────────────────────
AIT = CIF Value × AIT Rate

AIT Rate:
- With TIN: 5%
- Without TIN: 7.5%

Step 7: Total Duty Payable
──────────────────────────
Total = CD + SD + RD + VAT + AIT

```

### 5.3 Calculation Example

**Scenario:** Import of Wet Wipes (HS 3307.90.00)
- CIF Value: USD 10,000
- Exchange Rate: BDT 110.50/USD
- HS Code: 3307.90.00
- CD: 25%, SD: 0%, RD: 0%, VAT: 15%, AIT: 5%

```
CALCULATION:
────────────

1. Assessable Value (AV):
   AV = USD 10,000 × BDT 110.50
   AV = BDT 1,105,000

2. Customs Duty (CD):
   CD = BDT 1,105,000 × 25%
   CD = BDT 276,250

3. Supplementary Duty (SD):
   SD = (BDT 1,105,000 + BDT 276,250) × 0%
   SD = BDT 0

4. Regulatory Duty (RD):
   RD = BDT 0 (not applicable)

5. VAT:
   VAT = (BDT 1,105,000 + BDT 276,250 + BDT 0) × 15%
   VAT = BDT 1,381,250 × 15%
   VAT = BDT 207,188

6. AIT (with TIN):
   AIT = BDT 1,105,000 × 5%
   AIT = BDT 55,250

7. TOTAL DUTY:
   Total = BDT 276,250 + BDT 0 + BDT 207,188 + BDT 55,250
   Total = BDT 538,688

Duty as % of CIF: 538,688 / 1,105,000 = 48.75%
```

### 5.4 Duty Calculation in ERP (Odoo)

```python
# landing_cost_calculator.py (Reference from MOD-002)

def calculate_customs_duty(cif_value_bdt, hs_code, has_tin=True):
    """
    Calculate customs duties for import.

    Args:
        cif_value_bdt: CIF value in BDT
        hs_code: 8-digit HS code
        has_tin: Whether importer has TIN

    Returns:
        Dictionary with duty breakdown
    """
    # Get duty rates for HS code
    duty_rates = get_duty_rates(hs_code)

    # Assessable Value
    av = cif_value_bdt

    # Customs Duty
    cd = av * duty_rates['cd_rate']

    # Supplementary Duty
    sd = (av + cd) * duty_rates['sd_rate']

    # Regulatory Duty
    rd = (av + cd) * duty_rates['rd_rate']

    # VAT (15%)
    vat = (av + cd + sd + rd) * 0.15

    # AIT
    ait_rate = 0.05 if has_tin else 0.075
    ait = av * ait_rate

    # Total
    total = cd + sd + rd + vat + ait

    return {
        'assessable_value': av,
        'customs_duty': cd,
        'supplementary_duty': sd,
        'regulatory_duty': rd,
        'vat': vat,
        'ait': ait,
        'total_duty': total,
        'effective_rate': (total / av) * 100
    }
```

---

## 6. DOCUMENT REQUIREMENTS

### 6.1 Pre-Shipment Documents

| Document | Source | Purpose | Mandatory |
|----------|--------|---------|-----------|
| Proforma Invoice | Supplier | Price quotation | Yes |
| Purchase Order | Buyer | Order confirmation | Yes |
| IRC Certificate | CCI&E | Import authorization | Yes |
| TIN Certificate | NBR | Tax identification | Yes |
| VAT Registration | NBR | VAT compliance | Yes |
| Bank LC Application | Importer | LC opening request | Yes |

### 6.2 Shipping Documents

| Document | Source | Purpose | Mandatory |
|----------|--------|---------|-----------|
| Bill of Lading (B/L) | Shipping Line | Title to goods | Yes |
| Commercial Invoice | Supplier | Value declaration | Yes |
| Packing List | Supplier | Quantity details | Yes |
| Certificate of Origin | Chamber of Commerce | Origin verification | Yes |
| Insurance Certificate | Insurance Company | Cargo coverage | Yes |
| Phytosanitary Certificate | Govt. Authority | Plant products | If applicable |
| BSTI Certificate | BSTI | Standards compliance | If applicable |
| PSI Certificate | PSI Agency | Pre-shipment inspection | If applicable |

### 6.3 Customs Clearance Documents

| Document | Source | Purpose | Mandatory |
|----------|--------|---------|-----------|
| Bill of Entry (B/E) | C&F Agent | Customs declaration | Yes |
| Import General Manifest | Shipping Line | Cargo manifest | Yes |
| LC Copy | Issuing Bank | Payment confirmation | Yes |
| Bank Endorsement | Issuing Bank | Document release | Yes |
| Delivery Order | Shipping Agent | Cargo release | Yes |
| Customs Assessment | Customs | Duty determination | Yes |
| Treasury Challan | Bank | Duty payment proof | Yes |

### 6.4 Document Retention Requirements

| Document | Retention Period | Storage Location |
|----------|------------------|------------------|
| LC Documents | 7 years | Finance Archive + Odoo |
| B/E and Customs Docs | 7 years | Customs Archive + Odoo |
| Commercial Invoice | 7 years | Accounts Archive + Odoo |
| Duty Payment Challan | 7 years | Finance Archive + Odoo |
| VAT Records | 7 years | VAT Archive + Odoo |

---

## 7. ASYCUDA WORLD SYSTEM

### 7.1 Overview

ASYCUDA (Automated System for Customs Data) World is the electronic customs management system used by Bangladesh Customs for all import/export declarations.

**Access:** https://asycuda.bangladeshcustoms.gov.bd

### 7.2 Key Features

| Feature | Description |
|---------|-------------|
| Electronic B/E Filing | Online Bill of Entry submission |
| Duty Calculation | Automated duty assessment |
| Payment Integration | Electronic duty payment |
| Risk Management | Automated risk profiling |
| Document Attachment | Digital document upload |
| Status Tracking | Real-time clearance status |

### 7.3 Bill of Entry Filing Process

```
ASYCUDA BILL OF ENTRY FILING
============================

Step 1: Login to ASYCUDA World
─────────────────────────────
- Access: https://asycuda.bangladeshcustoms.gov.bd
- User: C&F Agent credentials
- Company: Smart Distribution (IRC linked)

Step 2: Create New Declaration
─────────────────────────────
- Type: Import (IM4)
- Office: ICD Kamalapur / Chittagong Port
- Declarant: C&F Agent details

Step 3: Enter Consignment Details
─────────────────────────────────
General Information:
- IGM Reference
- B/L Number
- Vessel/Flight details
- Country of Origin
- Country of Consignment

Step 4: Enter Item Details
──────────────────────────
For each item:
- HS Code (8 digits)
- Description
- Quantity and Unit
- Unit Price (CIF)
- Total Value
- Country of Origin

Step 5: Calculate Duties
────────────────────────
- System auto-calculates based on HS code
- Review duty breakdown
- Apply any exemptions (with SRO reference)

Step 6: Submit Declaration
──────────────────────────
- Attach required documents (PDF)
- Submit for assessment
- Receive B/E Number

Step 7: Assessment and Payment
──────────────────────────────
- Customs officer reviews
- Assessment finalized
- Generate payment challan
- Pay via designated bank

Step 8: Examination and Release
───────────────────────────────
- Physical/Documentary examination
- Inspection (if selected)
- Release order generated
- Goods delivered
```

### 7.4 B/E Number Structure

```
B/E Number Format: OFFICE-YEAR-TYPE-SERIAL

Example: KML-2026-IM4-12345

Where:
- KML = ICD Kamalapur
- 2026 = Year
- IM4 = Import for home consumption
- 12345 = Serial number

Port Codes:
- CGP = Chittagong Port
- KML = ICD Kamalapur
- DHK = Dhaka Airport
- BRT = Benapole Land Port
```

---

## 8. C&F AGENT MANAGEMENT

### 8.1 C&F Agent Selection Criteria

| Criteria | Requirement | Verification |
|----------|-------------|--------------|
| License | Valid C&F license | License certificate |
| Experience | Minimum 5 years | Reference check |
| Specialization | FMCG/Consumer goods | Past client list |
| Port Coverage | Chittagong + ICD | Confirm operations |
| Financial Stability | Adequate working capital | Credit reference |
| Technology | ASYCUDA access | Demonstrate system |

### 8.2 C&F Agent Master Data (Odoo)

| Field | Description | Required |
|-------|-------------|----------|
| Agent Code | Unique identifier | Yes |
| Agent Name | Legal name | Yes |
| License Number | C&F license | Yes |
| License Expiry | Expiration date | Yes |
| Contact Person | Primary contact | Yes |
| Phone | Contact number | Yes |
| Email | Official email | Yes |
| Port Coverage | Served ports | Yes |
| Bank Account | Payment details | Yes |
| Commission Rate | Standard rate % | Yes |

### 8.3 C&F Agent Performance Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Clearance Time | < 5 days | Average days from arrival |
| Documentation Accuracy | 99% | Errors / Total B/E |
| Cost Efficiency | Within estimate | Actual vs Budgeted |
| Communication | Same-day response | Response time |
| Compliance | Zero penalties | Customs penalties |

---

## 9. CUSTOMS CLEARANCE PROCESS

### 9.1 Step-by-Step Clearance

```
CUSTOMS CLEARANCE PROCESS
=========================

Day 1: VESSEL ARRIVAL
─────────────────────
[ ] Receive arrival notice from shipping agent
[ ] Confirm cargo manifest details
[ ] Notify C&F agent with shipping documents

Day 2-3: IGM FILING
───────────────────
[ ] C&F agent files Import General Manifest
[ ] Receive IGM number
[ ] Verify cargo details on manifest

Day 3-4: B/E FILING
───────────────────
[ ] C&F agent prepares Bill of Entry
[ ] Submit B/E in ASYCUDA World
[ ] Attach required documents
[ ] Receive B/E number

Day 4-5: ASSESSMENT
───────────────────
[ ] Customs officer reviews B/E
[ ] Assessment completed
[ ] Query response (if any)
[ ] Duty amount finalized

Day 5-6: DUTY PAYMENT
─────────────────────
[ ] Generate treasury challan
[ ] Pay duties at designated bank:
    - Customs Duty Challan
    - VAT Challan
    - AIT Challan
[ ] Submit payment proof to customs

Day 6-7: EXAMINATION
────────────────────
[ ] Examination order issued
[ ] Physical examination (if required)
[ ] Documentary check
[ ] Examination report filed

Day 7-8: RELEASE
────────────────
[ ] Release order generated
[ ] Delivery order obtained
[ ] Container/cargo released
[ ] Transport to warehouse

Day 8+: POST-CLEARANCE
──────────────────────
[ ] Update ERP with actual duties
[ ] File documents in archive
[ ] Close LC (if final shipment)
[ ] Generate cost analysis report
```

### 9.2 Clearance Tracking in ERP

**LC Management Module - Clearance Status:**

| Status | Description | Next Action |
|--------|-------------|-------------|
| Vessel Arrived | Cargo at port | File IGM |
| IGM Filed | Manifest registered | File B/E |
| B/E Submitted | Customs declaration | Await assessment |
| B/E Assessed | Duty determined | Pay duties |
| Duty Paid | Payment confirmed | Await examination |
| Under Examination | Inspection ongoing | Await release |
| Released | Clearance complete | Arrange transport |
| Delivered | At warehouse | Close process |

---

## 10. ERP INTEGRATION POINTS

### 10.1 Module Integration Map

```
ERP CUSTOMS INTEGRATION
=======================

┌─────────────────────────────────────────────────────────────────────────┐
│                         ODOO ERP MODULES                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌──────────────┐                              ┌──────────────┐        │
│   │ LC MANAGEMENT│                              │  ACCOUNTING  │        │
│   │   (MOD-001)  │─────────────────────────────→│   (MOD-004)  │        │
│   └──────────────┘                              └──────────────┘        │
│         │                                              │                 │
│         │ LC Details                                   │ Journal Entries │
│         │ Shipping Docs                                │ VAT/AIT         │
│         │                                              │                 │
│         ▼                                              ▼                 │
│   ┌──────────────┐                              ┌──────────────┐        │
│   │ LANDING COST │                              │  INVENTORY   │        │
│   │   (MOD-002)  │─────────────────────────────→│   (MOD-008)  │        │
│   └──────────────┘                              └──────────────┘        │
│         │                                              │                 │
│         │ Duty Calculation                             │ Stock Receipt   │
│         │ Cost Allocation                              │ Valuation       │
│         │                                              │                 │
│         ▼                                              ▼                 │
│   ┌──────────────┐                              ┌──────────────┐        │
│   │ PRODUCT      │                              │  PURCHASE    │        │
│   │  MASTER      │                              │  (Standard)  │        │
│   └──────────────┘                              └──────────────┘        │
│         │                                              │                 │
│         │ HS Code                                      │ Vendor Bills    │
│         │ Duty Rates                                   │ GRN             │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

### 10.2 Key Data Elements

**Product Master - Customs Fields:**
| Field | Type | Purpose |
|-------|------|---------|
| hs_code | Char | 8-digit HS code |
| country_of_origin | Many2one | Manufacturing country |
| customs_duty_rate | Float | CD rate % |
| supplementary_duty | Float | SD rate % |
| regulatory_duty | Float | RD rate % |
| requires_psi | Boolean | PSI inspection required |
| requires_bsti | Boolean | BSTI certification required |

**LC Record - Customs Fields:**
| Field | Type | Purpose |
|-------|------|---------|
| cf_agent_id | Many2one | Assigned C&F agent |
| igm_number | Char | Import manifest number |
| be_number | Char | Bill of Entry number |
| be_date | Date | B/E filing date |
| clearance_status | Selection | Clearance stage |
| duty_assessed | Float | Total duty assessed |
| duty_paid_date | Date | Payment date |
| release_date | Date | Goods release date |

### 10.3 Automated Processes

| Process | Trigger | Action |
|---------|---------|--------|
| Duty Calculation | B/E Filing | Calculate duties based on HS code |
| VAT Entry | Duty Payment | Create VAT input journal entry |
| AIT Entry | Duty Payment | Create AIT payment journal entry |
| Cost Update | Goods Receipt | Update product cost with landed cost |
| Alert | Clearance Delay | Notify if >7 days at port |

---

## 11. COMPLIANCE CHECKLIST

### 11.1 Pre-Import Compliance

```
PRE-IMPORT COMPLIANCE CHECKLIST
===============================

DOCUMENTATION:
[ ] IRC (Import Registration Certificate) valid
[ ] TIN Certificate available
[ ] VAT Registration current
[ ] Bank LC limit adequate
[ ] Insurance coverage confirmed

PRODUCT COMPLIANCE:
[ ] HS Code verified
[ ] Product not on restricted list
[ ] No special permission required
[ ] BSTI certification (if required)
[ ] Labeling requirements met

VENDOR COMPLIANCE:
[ ] Supplier verification complete
[ ] Country of origin confirmed
[ ] No trade restrictions
[ ] Payment terms agreed
```

### 11.2 Customs Clearance Compliance

```
CUSTOMS CLEARANCE COMPLIANCE
============================

DOCUMENTATION:
[ ] All shipping documents received
[ ] Documents match LC terms
[ ] No discrepancies in B/L
[ ] Insurance certificate valid
[ ] Origin certificate authentic

DECLARATION:
[ ] HS Code correctly declared
[ ] Value correctly stated
[ ] Quantity matches packing list
[ ] Country of origin correct
[ ] All applicable duties declared

PAYMENT:
[ ] Duty payment within timeline
[ ] Correct challan codes used
[ ] Payment receipt obtained
[ ] Bank confirmation received
```

### 11.3 Post-Clearance Compliance

```
POST-CLEARANCE COMPLIANCE
=========================

RECORD KEEPING:
[ ] All documents archived
[ ] ERP records updated
[ ] Duty payments recorded
[ ] VAT/AIT entries posted

RECONCILIATION:
[ ] Actual vs estimated duties reconciled
[ ] LC closed properly
[ ] Vendor payment reconciled
[ ] Stock value updated

REPORTING:
[ ] Monthly customs report prepared
[ ] VAT return includes import VAT
[ ] AIT certificates issued
[ ] Internal audit completed
```

---

## 12. COMMON ISSUES AND RESOLUTIONS

### 12.1 Issue Resolution Matrix

| Issue | Cause | Resolution | Prevention |
|-------|-------|------------|------------|
| HS Code mismatch | Incorrect classification | File amendment | Pre-verify with customs |
| Value dispute | Customs assessment differs | Provide justification | Document market prices |
| Document discrepancy | B/L vs Invoice mismatch | Bank amendment | Cross-check before shipment |
| Duty calculation error | Wrong rate applied | Appeal with SRO reference | Maintain rate database |
| Clearance delay | Missing documents | Expedite document collection | Checklist verification |
| Demurrage charges | Slow clearance | Expedite or negotiate | Plan clearance timeline |

### 12.2 Dispute Resolution Process

```
CUSTOMS DISPUTE RESOLUTION
==========================

Level 1: Internal Resolution (3 days)
─────────────────────────────────────
1. Review assessment notice
2. Gather supporting documents
3. Discuss with C&F agent
4. Prepare response

Level 2: Customs Officer (5 days)
─────────────────────────────────
1. Meet with assessing officer
2. Present evidence
3. Request reconsideration
4. Obtain revised assessment (if agreed)

Level 3: ADC/Commissioner (15 days)
───────────────────────────────────
1. File formal appeal
2. Submit written representation
3. Attend hearing
4. Receive decision

Level 4: Customs Appellate Tribunal (30+ days)
──────────────────────────────────────────────
1. File appeal with tribunal
2. Legal representation
3. Formal proceedings
4. Tribunal order

Level 5: High Court (Variable)
──────────────────────────────
1. File writ petition
2. Legal proceedings
3. Court judgment
```

---

## 13. REGULATORY UPDATES

### 13.1 Update Monitoring Process

| Source | Frequency | Responsibility |
|--------|-----------|----------------|
| NBR Website | Daily | Finance Team |
| Customs Notification | As published | C&F Agent |
| Trade Associations | Weekly | Import Manager |
| Professional Networks | Ongoing | Management |

### 13.2 Update Implementation Process

```
REGULATORY UPDATE IMPLEMENTATION
================================

Step 1: Identification
─────────────────────
[ ] Monitor NBR/Customs announcements
[ ] Receive notification from C&F agent
[ ] Trade association alerts

Step 2: Impact Assessment
─────────────────────────
[ ] Identify affected products
[ ] Calculate duty impact
[ ] Assess compliance requirements
[ ] Estimate cost/benefit

Step 3: System Update
─────────────────────
[ ] Update HS code master
[ ] Update duty rates in ERP
[ ] Modify calculation logic (if needed)
[ ] Test calculations

Step 4: Communication
─────────────────────
[ ] Notify relevant departments
[ ] Update procedures
[ ] Train affected staff
[ ] Document changes

Step 5: Verification
────────────────────
[ ] Verify first transaction
[ ] Confirm with C&F agent
[ ] File documentation
```

---

## 14. APPENDICES

### 14.1 Appendix A: HS Code Quick Reference

| Category | HS Chapter | Products |
|----------|------------|----------|
| Toiletries | 33 | Wet wipes, cosmetics |
| Paper Products | 48 | Tissue, napkins, towels |
| Plastics | 39 | Packaging materials |
| Textiles | 55-56 | Nonwoven fabrics |
| Baby Items | 96 | Diapers, baby care |

### 14.2 Appendix B: Duty Rate Quick Reference

| HS Code | CD | SD | RD | VAT | AIT | Total |
|---------|-----|-----|-----|-----|-----|-------|
| 3307.90.00 | 25% | 0% | 0% | 15% | 5% | ~49% |
| 4818.10.00 | 25% | 0% | 0% | 15% | 5% | ~49% |
| 4818.20.00 | 25% | 0% | 0% | 15% | 5% | ~49% |
| 4703.21.00 | 5% | 0% | 0% | 15% | 5% | ~22% |
| 3923.29.00 | 10% | 0% | 0% | 15% | 5% | ~27% |

### 14.3 Appendix C: Key Contacts

| Authority | Contact | Purpose |
|-----------|---------|---------|
| NBR Helpline | 16555 | Tax queries |
| Customs Helpline | 09612-000999 | Customs queries |
| Bangladesh Bank | 9530031-39 | FX queries |
| ICD Kamalapur | 02-8391361 | Port queries |

### 14.4 Appendix D: Glossary

| Term | Definition |
|------|------------|
| AIT | Advance Income Tax |
| B/E | Bill of Entry |
| B/L | Bill of Lading |
| CD | Customs Duty |
| C&F | Clearing and Forwarding |
| CIF | Cost, Insurance, Freight |
| HS Code | Harmonized System Code |
| IGM | Import General Manifest |
| IRC | Import Registration Certificate |
| LC | Letter of Credit |
| NBR | National Board of Revenue |
| PSI | Pre-Shipment Inspection |
| RD | Regulatory Duty |
| SD | Supplementary Duty |
| SRO | Statutory Regulatory Order |

### 14.5 Appendix E: Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Compliance Lead | Initial release |

---

**END OF DOCUMENT**

---

**Document Approval**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Compliance Lead | | | |
| Finance Director | | | |
| Import Manager | | | |
| Project Manager | | | |
