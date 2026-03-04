# VAT ACT COMPLIANCE CHECKLIST
## Smart Distribution ERP Implementation
### COMP-002 | Phase 1: Compliance & Regulatory Documentation

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | COMP-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | High |
| Classification | Internal Use |

---

## TABLE OF CONTENTS

1. [Executive Summary](#1-executive-summary)
2. [Regulatory Framework Overview](#2-regulatory-framework-overview)
3. [VAT Registration Requirements](#3-vat-registration-requirements)
4. [Mushak Forms Compliance](#4-mushak-forms-compliance)
5. [Transaction-Level VAT Compliance](#5-transaction-level-vat-compliance)
6. [Monthly VAT Compliance Checklist](#6-monthly-vat-compliance-checklist)
7. [Quarterly VAT Compliance Checklist](#7-quarterly-vat-compliance-checklist)
8. [Annual VAT Compliance Checklist](#8-annual-vat-compliance-checklist)
9. [AIT (Advance Income Tax) Compliance](#9-ait-advance-income-tax-compliance)
10. [Input VAT Credit Management](#10-input-vat-credit-management)
11. [VAT Exemptions and Zero-Rated Supplies](#11-vat-exemptions-and-zero-rated-supplies)
12. [Record Keeping Requirements](#12-record-keeping-requirements)
13. [Penalty Avoidance Guidelines](#13-penalty-avoidance-guidelines)
14. [ERP System VAT Configuration Checklist](#14-erp-system-vat-configuration-checklist)
15. [Audit Preparation Checklist](#15-audit-preparation-checklist)
16. [Appendices](#16-appendices)

---

## 1. EXECUTIVE SUMMARY

### 1.1 Document Purpose

This document provides a comprehensive compliance checklist for Bangladesh VAT Act 2012 (as amended) and related tax regulations applicable to Smart Distribution Ltd operations. It ensures systematic adherence to National Board of Revenue (NBR) requirements through daily, monthly, quarterly, and annual compliance verification procedures.

### 1.2 Scope of Coverage

| Compliance Area | Applicable Regulations | Priority |
|-----------------|------------------------|----------|
| VAT Registration | VAT Act 2012 Section 4, 5 | Critical |
| VAT Calculation | VAT Act 2012 Section 3 | Critical |
| Tax Invoices (Mushak 6.3) | VAT Act 2012 Section 15 | Critical |
| VAT Returns (Mushak 9.1) | VAT Act 2012 Section 18 | Critical |
| Input VAT Credit | VAT Act 2012 Section 6 | High |
| Record Keeping | VAT Act 2012 Section 35 | Critical |
| AIT Compliance | Income Tax Ordinance 1984 | High |
| Penalty Prevention | VAT Act 2012 Section 63-73 | High |

### 1.3 Smart Distribution Business Context

| Parameter | Details |
|-----------|---------|
| Business Type | Importer and Distributor (FMCG) |
| BIN Type | Trader/Importer (13 digits) |
| Annual Turnover | Exceeds BDT 80 lakhs threshold |
| VAT Category | Regular Trader |
| Products | Baby care, hygiene, tissue products |
| Primary Transactions | Import, Local Sales, B2B Distribution |

### 1.4 Key Compliance Dates

| Activity | Deadline | Frequency |
|----------|----------|-----------|
| Mushak 9.1 Return Filing | 15th of following month | Monthly |
| VAT Challan Payment | 15th of following month | Monthly |
| AIT Challan Deposit | 15th of following month | Monthly |
| Annual Return | Within 90 days of FY end | Annual |
| BIN Renewal | Before expiry | Annual |

---

## 2. REGULATORY FRAMEWORK OVERVIEW

### 2.1 Bangladesh VAT Act 2012 - Key Provisions

#### 2.1.1 Standard VAT Rate

| Section | Provision | Implementation |
|---------|-----------|----------------|
| Section 3 | Standard VAT rate of 15% | Default rate on all taxable goods/services |
| Supplementary Duty | SD on specific goods | Applied before VAT calculation |
| Zero Rate | Export supplies | 0% VAT with input credit |
| Exemption | Essential items | No VAT, no input credit |

#### 2.1.2 Registration Threshold

| Criteria | Threshold | Applicability |
|----------|-----------|---------------|
| Annual Turnover | BDT 80 lakhs | Mandatory registration |
| Below Threshold | BDT 30-80 lakhs | Turnover tax option |
| Below BDT 30 lakhs | Exempt | No registration required |

#### 2.1.3 Smart Distribution VAT Registration Details

| Parameter | Details | Verification |
|-----------|---------|--------------|
| BIN Number | [Company BIN - 13 digits] | Verify format valid |
| Registration Date | [Date] | Confirm current |
| VAT Circle | [Circle Name] | Confirm jurisdiction |
| Registration Type | Regular Trader/Importer | Confirm classification |
| Economic Activity Code | [Code] | Verify accuracy |

### 2.2 VAT Act Section Reference Matrix

| Section | Title | Compliance Requirement |
|---------|-------|------------------------|
| Section 3 | Imposition of VAT | 15% on taxable supplies |
| Section 4 | Registration threshold | BDT 80 lakhs mandatory |
| Section 5 | Voluntary registration | Allowed for small businesses |
| Section 6 | Input tax credit | Allowed for registered persons |
| Section 7 | Turnover tax | 4% for small traders |
| Section 8 | Zero-rated supplies | Exports, diplomatic supplies |
| Section 9 | Exempt supplies | Schedule-based exemptions |
| Section 15 | Tax invoice | Mandatory Mushak 6.3 |
| Section 16 | Credit note | Mushak 6.6 for returns |
| Section 17 | Debit note | Mushak 6.7 for adjustments |
| Section 18 | Monthly return | Mushak 9.1 by 15th |
| Section 35 | Record keeping | 7-year retention |
| Section 52 | Assessment | NBR audit powers |
| Section 63-73 | Penalties | Non-compliance fines |

### 2.3 VAT Calculation Formula

```
VAT Formula for Standard Rated Goods:
═══════════════════════════════════════

TAXABLE VALUE = Selling Price - Any Exempt Component
VAT AMOUNT = TAXABLE VALUE × 15%
TOTAL INVOICE = TAXABLE VALUE + VAT AMOUNT

For Import Transactions:
─────────────────────────
ASSESSABLE VALUE = CIF × Exchange Rate
VAT ON IMPORT = ASSESSABLE VALUE × 15%
(Paid at customs, claimed as input VAT)
```

---

## 3. VAT REGISTRATION REQUIREMENTS

### 3.1 Initial Registration Checklist

| # | Requirement | Document | Status | Notes |
|---|-------------|----------|--------|-------|
| 1 | Trade License | Valid copy | [ ] | Must be current |
| 2 | TIN Certificate | 12-digit TIN | [ ] | Required for BIN |
| 3 | IRC (Import Registration Certificate) | Valid copy | [ ] | For importers |
| 4 | Bank Certificate | Account confirmation | [ ] | Business account |
| 5 | Memorandum of Association | Certified copy | [ ] | Company registration |
| 6 | NID of Proprietor/Directors | Valid copies | [ ] | Identity verification |
| 7 | Rent Agreement/Ownership | Business premises | [ ] | Address proof |
| 8 | Board Resolution | For registration | [ ] | Authorization |
| 9 | Photograph | Proprietor/Directors | [ ] | Passport size |
| 10 | Application Form VAT-1 | Completed form | [ ] | Online submission |

### 3.2 BIN Maintenance Checklist

| # | Activity | Frequency | Responsible | Status |
|---|----------|-----------|-------------|--------|
| 1 | Verify BIN active status | Monthly | Accounts | [ ] |
| 2 | Check BIN expiry date | Quarterly | Accounts | [ ] |
| 3 | Update business information | As needed | Accounts | [ ] |
| 4 | Report address changes | Within 15 days | Accounts | [ ] |
| 5 | Report activity changes | Within 15 days | Accounts | [ ] |
| 6 | Renew BIN before expiry | Annual | Accounts | [ ] |
| 7 | Display BIN certificate | Continuous | Admin | [ ] |
| 8 | Update authorized signatories | As needed | Accounts | [ ] |

### 3.3 BIN Validation Rules

| Validation | Rule | Example |
|------------|------|---------|
| Length | 13 digits (Trader) or 17 digits (Manufacturer) | 0012345678901 |
| Format | Numeric only | No letters or special chars |
| Uniqueness | One BIN per business unit | Verify no duplicates |
| Status | Must be "Active" | Check on NBR portal |

### 3.4 Annual BIN Compliance Checklist

| # | Requirement | Due Date | Responsible | Status |
|---|-------------|----------|-------------|--------|
| 1 | Ensure BIN certificate displayed | Year-round | Admin | [ ] |
| 2 | Verify BIN on NBR portal active | Quarterly | Accounts | [ ] |
| 3 | Update BIN if business name changes | Within 30 days | Accounts | [ ] |
| 4 | Renew BIN before expiry | 30 days before | Accounts | [ ] |
| 5 | Maintain BIN certificate copy | Continuous | Accounts | [ ] |
| 6 | Update economic activity code | As needed | Accounts | [ ] |

---

## 4. MUSHAK FORMS COMPLIANCE

### 4.1 Mushak Form Overview

| Form | Name | Purpose | Frequency | ERP Generation |
|------|------|---------|-----------|----------------|
| Mushak 6.3 | Tax Invoice | Sales VAT documentation | Per transaction | Auto-generated |
| Mushak 6.2 | Purchase Register | Local purchase tracking | Monthly | Report |
| Mushak 6.2.1 | Local Purchase Register | VAT input tracking | Monthly | Report |
| Mushak 6.6 | Credit Note | Sales return adjustment | As needed | Auto-generated |
| Mushak 6.7 | Debit Note | Purchase return adjustment | As needed | Auto-generated |
| Mushak 9.1 | Monthly VAT Return | VAT declaration/payment | Monthly | Report |

### 4.2 Mushak 6.3 (Tax Invoice) Compliance Checklist

#### 4.2.1 Mandatory Fields Verification

| # | Field | Requirement | Validation Rule | Status |
|---|-------|-------------|-----------------|--------|
| 1 | Invoice Number | Sequential, unique | YYYY/SEQ format | [ ] |
| 2 | Invoice Date | Date of supply | Not future dated | [ ] |
| 3 | Supplier BIN | 13/17 digits | Company BIN | [ ] |
| 4 | Supplier Name | Legal name | As per BIN certificate | [ ] |
| 5 | Supplier Address | Registered address | Match BIN address | [ ] |
| 6 | Customer BIN | 13/17 digits (if applicable) | Valid format | [ ] |
| 7 | Customer Name | Legal name | Match customer record | [ ] |
| 8 | Customer Address | Business address | Complete address | [ ] |
| 9 | Product Description | Detailed description | Clear identification | [ ] |
| 10 | HS Code | 8-10 digits | Valid customs code | [ ] |
| 11 | Quantity | Numeric value | Positive number | [ ] |
| 12 | Unit of Measure | Standard UOM | Consistent with HS | [ ] |
| 13 | Unit Price | Per unit rate | Positive amount | [ ] |
| 14 | Total Value | Qty × Unit Price | Calculated correctly | [ ] |
| 15 | VAT Rate | Percentage | 15% or 0% | [ ] |
| 16 | VAT Amount | Value × Rate | Calculated correctly | [ ] |
| 17 | Grand Total | Value + VAT | Sum verified | [ ] |
| 18 | Authorized Signature | Signatory name | Authorized person | [ ] |

#### 4.2.2 Mushak 6.3 Generation Rules

| Rule | Description | Implementation |
|------|-------------|----------------|
| Sequential Numbering | No gaps in sequence | Auto-increment by ERP |
| Immediate Generation | Generated with invoice | Triggered on invoice post |
| Immutability | Cannot modify after issue | System lock after print |
| Copy Maintenance | Original + Duplicate + Office | Triple copy maintained |
| Time of Supply | Date goods/services provided | Match delivery date |

#### 4.2.3 Mushak 6.3 Quality Checklist (Per Transaction)

| # | Check | Verification Method | Status |
|---|-------|---------------------|--------|
| 1 | BIN printed correctly | Visual inspection | [ ] |
| 2 | All amounts calculated correctly | Recalculate manually | [ ] |
| 3 | Customer BIN validated (if applicable) | BIN format check | [ ] |
| 4 | HS Codes accurate | Reference product master | [ ] |
| 5 | Sequential number issued | Previous + 1 | [ ] |
| 6 | Print quality legible | Visual inspection | [ ] |
| 7 | Authorized signature present | Verify signatory | [ ] |
| 8 | Date stamp applied | Current date check | [ ] |

### 4.3 Mushak 6.2.1 (Local Purchase Register) Compliance

#### 4.3.1 Register Content Requirements

| # | Field | Source | Validation |
|---|-------|--------|------------|
| 1 | Serial Number | Auto-generated | Sequential |
| 2 | Date of Purchase | Invoice date | Within reporting period |
| 3 | Supplier Name | Purchase invoice | Match vendor master |
| 4 | Supplier BIN | Purchase invoice | Valid format |
| 5 | Invoice Number | Supplier invoice | Unique reference |
| 6 | Invoice Date | Supplier invoice | Within period |
| 7 | Product Description | Purchase invoice | Detailed |
| 8 | HS Code | Purchase invoice | Valid code |
| 9 | Quantity | Purchase invoice | Positive |
| 10 | Value Excluding VAT | Calculated | Base amount |
| 11 | VAT Amount | Invoice VAT | 15% calculated |
| 12 | Total Value | Sum | Base + VAT |

#### 4.3.2 Monthly Mushak 6.2.1 Generation Checklist

| # | Activity | Deadline | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Capture all purchase invoices | Ongoing | Accounts | [ ] |
| 2 | Validate supplier BINs | Before closing | Accounts | [ ] |
| 3 | Verify HS Codes on purchases | Before closing | Accounts | [ ] |
| 4 | Calculate input VAT totals | Month end | Accounts | [ ] |
| 5 | Generate Mushak 6.2.1 report | 10th of next month | Accounts | [ ] |
| 6 | Review and approve | 12th of next month | Finance Manager | [ ] |
| 7 | Archive report copy | 15th of next month | Accounts | [ ] |

### 4.4 Mushak 6.6 (Credit Note) Compliance

#### 4.4.1 When to Issue Mushak 6.6

| Scenario | Action Required | VAT Impact |
|----------|-----------------|------------|
| Sales Return | Issue credit note | Reduce output VAT |
| Discount After Sale | Issue credit note | Reduce output VAT |
| Pricing Error (Overcharged) | Issue credit note | Reduce output VAT |
| Goods Rejected | Issue credit note | Reduce output VAT |
| Partial Return | Issue credit note for returned portion | Proportional reduction |

#### 4.4.2 Mushak 6.6 Mandatory Fields

| # | Field | Requirement | Status |
|---|-------|-------------|--------|
| 1 | Credit Note Number | Sequential | [ ] |
| 2 | Credit Note Date | Date of issue | [ ] |
| 3 | Original Invoice Reference | Mushak 6.3 number | [ ] |
| 4 | Original Invoice Date | From original | [ ] |
| 5 | Reason for Credit | Clear explanation | [ ] |
| 6 | Value Adjustment | Negative amount | [ ] |
| 7 | VAT Adjustment | 15% of adjustment | [ ] |
| 8 | Customer Details | As per original | [ ] |
| 9 | Authorized Signature | Valid signatory | [ ] |

### 4.5 Mushak 6.7 (Debit Note) Compliance

#### 4.5.1 When to Issue Mushak 6.7

| Scenario | Action Required | VAT Impact |
|----------|-----------------|------------|
| Purchase Return | Issue debit note | Reduce input VAT |
| Discount Received After Purchase | Issue debit note | Reduce input VAT |
| Pricing Error on Purchase | Issue debit note | Adjust input VAT |
| Goods Rejected to Supplier | Issue debit note | Reduce input VAT |

#### 4.5.2 Mushak 6.7 Requirements Checklist

| # | Requirement | Verification | Status |
|---|-------------|--------------|--------|
| 1 | Linked to original purchase invoice | Reference present | [ ] |
| 2 | Supplier notification | Acknowledgment received | [ ] |
| 3 | VAT adjustment calculated | 15% verified | [ ] |
| 4 | Recorded in purchase register | Entry confirmed | [ ] |
| 5 | Input VAT adjusted | Ledger updated | [ ] |

### 4.6 Mushak 9.1 (Monthly VAT Return) Compliance

#### 4.6.1 Return Structure

| Section | Description | Data Source |
|---------|-------------|-------------|
| Part A | Business Information | BIN details |
| Part B | Output VAT Summary | Sales ledger |
| Part C | Input VAT Summary | Purchase ledger |
| Part D | VAT Payable/Refundable | Calculation |
| Part E | Declaration | Authorized signature |

#### 4.6.2 Mushak 9.1 Preparation Checklist

| # | Activity | Source | Verification | Status |
|---|----------|--------|--------------|--------|
| 1 | Total taxable sales | Sales register | Match sales ledger | [ ] |
| 2 | Output VAT on sales | Calculated | 15% of taxable | [ ] |
| 3 | Zero-rated supplies | Export register | Documentary proof | [ ] |
| 4 | Exempt supplies | Exempt register | Category verification | [ ] |
| 5 | Total purchases with VAT | Purchase register | Match purchase ledger | [ ] |
| 6 | Input VAT claimed | Calculated | Valid invoices only | [ ] |
| 7 | Import VAT paid | Customs records | Treasury challan | [ ] |
| 8 | Net VAT payable | Output - Input | Calculation check | [ ] |
| 9 | Previous period credit | Brought forward | From last return | [ ] |
| 10 | Final payable amount | Net calculation | Double-checked | [ ] |

#### 4.6.3 Mushak 9.1 Submission Checklist

| # | Task | Deadline | Responsible | Status |
|---|------|----------|-------------|--------|
| 1 | Prepare draft return | 8th of month | Accounts | [ ] |
| 2 | Review by Finance Manager | 10th of month | Finance Manager | [ ] |
| 3 | Make corrections if needed | 12th of month | Accounts | [ ] |
| 4 | Final approval | 13th of month | Director | [ ] |
| 5 | Calculate payment amount | 13th of month | Accounts | [ ] |
| 6 | Prepare VAT challan | 14th of month | Accounts | [ ] |
| 7 | Make bank payment | 14th of month | Finance | [ ] |
| 8 | Submit return online | 15th of month | Accounts | [ ] |
| 9 | Print submission confirmation | 15th of month | Accounts | [ ] |
| 10 | Archive return copy | 15th of month | Accounts | [ ] |

---

## 5. TRANSACTION-LEVEL VAT COMPLIANCE

### 5.1 Sales Transaction VAT Checklist

| # | Check Point | Verification | Responsible | Status |
|---|-------------|--------------|-------------|--------|
| 1 | Product VAT category verified | Standard/Zero/Exempt | Sales | [ ] |
| 2 | Customer BIN captured (if B2B) | 13/17 digit format | Sales | [ ] |
| 3 | VAT calculated at 15% (standard) | System calculation | System | [ ] |
| 4 | Mushak 6.3 generated | Auto-generated | System | [ ] |
| 5 | Invoice sequential number | No gaps | System | [ ] |
| 6 | HS Code on invoice | 8-10 digits | System | [ ] |
| 7 | Unit price and VAT separated | Clear breakdown | System | [ ] |
| 8 | Total matches VAT calculation | Manual verification | Accounts | [ ] |
| 9 | Output VAT posted to ledger | GL entry confirmed | Accounts | [ ] |
| 10 | Customer copy issued | Delivered | Sales | [ ] |

### 5.2 Purchase Transaction VAT Checklist

| # | Check Point | Verification | Responsible | Status |
|---|-------------|--------------|-------------|--------|
| 1 | Supplier BIN verified | Valid and active | Procurement | [ ] |
| 2 | Invoice has valid Mushak 6.3 | Format compliance | Accounts | [ ] |
| 3 | VAT amount clearly stated | 15% calculation | Accounts | [ ] |
| 4 | Invoice within claiming period | Not older than 6 months | Accounts | [ ] |
| 5 | Invoice original (not duplicate) | Original stamp | Accounts | [ ] |
| 6 | Product description matches HS | Code verification | Procurement | [ ] |
| 7 | Payment made by banking channel | Above BDT 50,000 | Finance | [ ] |
| 8 | Input VAT recorded correctly | Ledger entry | Accounts | [ ] |
| 9 | AIT deducted if applicable | 5% or 7.5% | Accounts | [ ] |
| 10 | Invoice filed for audit | Document archived | Accounts | [ ] |

### 5.3 Import Transaction VAT Checklist

| # | Check Point | Verification | Responsible | Status |
|---|-------------|--------------|-------------|--------|
| 1 | Customs VAT paid | Treasury challan | Import | [ ] |
| 2 | Bill of Entry obtained | ASYCUDA reference | Import | [ ] |
| 3 | Assessable value verified | CIF × Rate | Import | [ ] |
| 4 | VAT calculation correct | 15% of AV | Import | [ ] |
| 5 | Input VAT credit recorded | Ledger entry | Accounts | [ ] |
| 6 | Treasury challan attached | Physical copy | Accounts | [ ] |
| 7 | HS Code matches product | Declaration check | Import | [ ] |
| 8 | Exchange rate applied correctly | Bangladesh Bank rate | Import | [ ] |
| 9 | Customs duty VAT base correct | CD + SD included | Import | [ ] |
| 10 | C&F agent invoice processed | With VAT if applicable | Accounts | [ ] |

### 5.4 Return Transaction VAT Checklist

#### 5.4.1 Sales Return (Customer Returns)

| # | Check Point | Action | Responsible | Status |
|---|-------------|--------|-------------|--------|
| 1 | Original invoice identified | Link to Mushak 6.3 | Sales | [ ] |
| 2 | Return reason documented | Written record | Sales | [ ] |
| 3 | Return quantity verified | Physical count | Warehouse | [ ] |
| 4 | Mushak 6.6 generated | Credit note | Accounts | [ ] |
| 5 | Output VAT reversed | Negative entry | Accounts | [ ] |
| 6 | Customer notified | Communication sent | Sales | [ ] |
| 7 | Inventory updated | Stock adjustment | Warehouse | [ ] |
| 8 | Adjustment reported in Mushak 9.1 | Monthly return | Accounts | [ ] |

#### 5.4.2 Purchase Return (Returns to Supplier)

| # | Check Point | Action | Responsible | Status |
|---|-------------|--------|-------------|--------|
| 1 | Original purchase invoice identified | Reference noted | Procurement | [ ] |
| 2 | Return reason documented | Written record | Procurement | [ ] |
| 3 | Return quantity verified | Physical count | Warehouse | [ ] |
| 4 | Mushak 6.7 generated | Debit note | Accounts | [ ] |
| 5 | Input VAT reversed | Adjustment entry | Accounts | [ ] |
| 6 | Supplier notified | Communication sent | Procurement | [ ] |
| 7 | Supplier credit note received | Mushak 6.6 from supplier | Accounts | [ ] |
| 8 | Inventory adjusted | Stock update | Warehouse | [ ] |
| 9 | Adjustment reported in Mushak 9.1 | Monthly return | Accounts | [ ] |

---

## 6. MONTHLY VAT COMPLIANCE CHECKLIST

### 6.1 Week 1 Activities (1st - 7th)

| Day | Activity | Responsible | Verification | Status |
|-----|----------|-------------|--------------|--------|
| 1 | Previous month-end close confirmed | Finance | Books closed | [ ] |
| 1 | Sales ledger finalized | Accounts | No pending entries | [ ] |
| 2 | Purchase ledger finalized | Accounts | No pending entries | [ ] |
| 2 | Import VAT verified | Import | Challans matched | [ ] |
| 3 | Output VAT total calculated | Accounts | Ledger balance | [ ] |
| 3 | Input VAT total calculated | Accounts | Ledger balance | [ ] |
| 4 | Credit/Debit notes reconciled | Accounts | All posted | [ ] |
| 5 | Mushak 6.2.1 draft prepared | Accounts | Purchase register | [ ] |
| 6 | VAT reconciliation worksheet | Accounts | Output vs Input | [ ] |
| 7 | Previous month carry-forward verified | Accounts | Balance confirmed | [ ] |

### 6.2 Week 2 Activities (8th - 15th)

| Day | Activity | Responsible | Verification | Status |
|-----|----------|-------------|--------------|--------|
| 8 | Draft Mushak 9.1 prepared | Accounts | All sections | [ ] |
| 9 | Review by accountant | Sr. Accountant | Accuracy check | [ ] |
| 10 | Mushak 6.2.1 finalized | Accounts | Ready for filing | [ ] |
| 10 | Discrepancies identified | Sr. Accountant | List prepared | [ ] |
| 11 | Corrections made | Accounts | Issues resolved | [ ] |
| 12 | Final Mushak 9.1 ready | Accounts | For approval | [ ] |
| 12 | Payment amount calculated | Accounts | Net VAT payable | [ ] |
| 13 | Management approval | Finance Manager | Sign-off | [ ] |
| 13 | VAT payment challan prepared | Accounts | Bank form ready | [ ] |
| 14 | Payment to bank | Finance | Transfer made | [ ] |
| 14 | Payment confirmation received | Finance | Challan stamped | [ ] |
| 15 | Mushak 9.1 submitted to NBR | Accounts | Online submission | [ ] |
| 15 | Submission confirmation obtained | Accounts | Receipt/Reference | [ ] |
| 15 | All documents archived | Accounts | Filed properly | [ ] |

### 6.3 Monthly VAT Reconciliation Checklist

| # | Reconciliation Item | Source 1 | Source 2 | Difference | Status |
|---|---------------------|----------|----------|------------|--------|
| 1 | Output VAT per Sales Register | Sales Ledger | Mushak 9.1 Part B | | [ ] |
| 2 | Input VAT per Purchase Register | Purchase Ledger | Mushak 9.1 Part C | | [ ] |
| 3 | Import VAT per Customs Records | Treasury Challans | Input VAT Ledger | | [ ] |
| 4 | Credit Notes per Register | Credit Note Register | Mushak 9.1 | | [ ] |
| 5 | Debit Notes per Register | Debit Note Register | Mushak 9.1 | | [ ] |
| 6 | VAT Payable per Books | GL VAT Payable | Mushak 9.1 Part D | | [ ] |
| 7 | Bank Payment | Bank Statement | Challan Amount | | [ ] |
| 8 | Carry Forward Balance | Previous Mushak 9.1 | Current Opening | | [ ] |

### 6.4 Monthly VAT Compliance Sign-off Form

```
═══════════════════════════════════════════════════════════════════════════
                    MONTHLY VAT COMPLIANCE SIGN-OFF
                    Smart Distribution Limited
═══════════════════════════════════════════════════════════════════════════

Month/Year: ________________    BIN: _________________________________

SECTION A: OUTPUT VAT
─────────────────────────────────────────────────────────────────────────
Total Taxable Sales:                    BDT ___________________
Output VAT (15%):                       BDT ___________________
Zero-Rated Sales:                       BDT ___________________
Exempt Sales:                           BDT ___________________
Credit Notes Issued:                    BDT ___________________
Net Output VAT:                         BDT ___________________

SECTION B: INPUT VAT
─────────────────────────────────────────────────────────────────────────
Local Purchases (VAT Eligible):         BDT ___________________
Input VAT on Local Purchases:           BDT ___________________
Import VAT Paid:                        BDT ___________________
Debit Notes Issued:                     BDT ___________________
Net Input VAT:                          BDT ___________________

SECTION C: NET VAT POSITION
─────────────────────────────────────────────────────────────────────────
Net Output VAT:                         BDT ___________________
Less: Net Input VAT:                    BDT ___________________
Add: Previous Month Payable:            BDT ___________________
Less: Previous Month Credit:            BDT ___________________
                                        ─────────────────────────
NET VAT PAYABLE/(REFUNDABLE):           BDT ___________________

SECTION D: PAYMENT DETAILS
─────────────────────────────────────────────────────────────────────────
Challan Number:                         ___________________
Payment Date:                           ___________________
Bank Name:                              ___________________
Amount Paid:                            BDT ___________________

SECTION E: APPROVALS
─────────────────────────────────────────────────────────────────────────
Prepared By: _____________________     Date: ___________________
Reviewed By: _____________________     Date: ___________________
Approved By: _____________________     Date: ___________________

═══════════════════════════════════════════════════════════════════════════
```

---

## 7. QUARTERLY VAT COMPLIANCE CHECKLIST

### 7.1 Quarterly Review Activities

| # | Activity | Responsibility | Quarter End +Days | Status |
|---|----------|----------------|-------------------|--------|
| 1 | Review 3 months Mushak 9.1 returns | Finance Manager | +5 | [ ] |
| 2 | Input/Output VAT trend analysis | Accounts | +7 | [ ] |
| 3 | Reconcile VAT ledger to returns | Sr. Accountant | +10 | [ ] |
| 4 | Verify all challans filed | Accounts | +5 | [ ] |
| 5 | Review credit/debit note register | Accounts | +7 | [ ] |
| 6 | Analyze VAT-exempt transactions | Accounts | +10 | [ ] |
| 7 | Supplier BIN verification | Procurement | +15 | [ ] |
| 8 | Customer BIN verification | Sales | +15 | [ ] |
| 9 | Review pending assessments | Finance Manager | +10 | [ ] |
| 10 | Address NBR queries if any | Finance Manager | As needed | [ ] |

### 7.2 Quarterly VAT Health Check

| # | Health Check Item | Expected | Actual | Status |
|---|-------------------|----------|--------|--------|
| 1 | All monthly returns filed on time | 3 of 3 | | [ ] |
| 2 | All challans paid before deadline | 3 of 3 | | [ ] |
| 3 | Zero penalty notices received | 0 | | [ ] |
| 4 | Input VAT claimed within limits | Within 6 months | | [ ] |
| 5 | All supplier BINs verified | 100% | | [ ] |
| 6 | Mushak 6.3 sequential (no gaps) | Yes | | [ ] |
| 7 | Credit notes linked to invoices | 100% | | [ ] |
| 8 | Bank payment > BDT 50,000 rule | 100% compliance | | [ ] |
| 9 | VAT ledger = Mushak 9.1 totals | Match | | [ ] |
| 10 | Document retention maintained | 7 years | | [ ] |

### 7.3 Quarterly VAT Analysis Report Template

```
═══════════════════════════════════════════════════════════════════════════
                QUARTERLY VAT ANALYSIS REPORT
                Smart Distribution Limited
                Quarter: Q__ FY 20__-__
═══════════════════════════════════════════════════════════════════════════

1. VAT SUMMARY
─────────────────────────────────────────────────────────────────────────
                        Month 1     Month 2     Month 3     Quarter Total
─────────────────────────────────────────────────────────────────────────
Output VAT              _______     _______     _______     _______
Input VAT               _______     _______     _______     _______
Net VAT Paid            _______     _______     _______     _______

2. TREND ANALYSIS
─────────────────────────────────────────────────────────────────────────
Output VAT vs Previous Quarter:         ___% Change
Input VAT vs Previous Quarter:          ___% Change
Net Payment vs Previous Quarter:        ___% Change

3. COMPLIANCE STATUS
─────────────────────────────────────────────────────────────────────────
Returns Filed on Time:                  ___/3
Payments Made on Time:                  ___/3
NBR Queries Received:                   ___
Queries Resolved:                       ___

4. KEY OBSERVATIONS
─────────────────────────────────────────────────────────────────────────
a) ________________________________________________________________
b) ________________________________________________________________
c) ________________________________________________________________

5. RECOMMENDATIONS
─────────────────────────────────────────────────────────────────────────
a) ________________________________________________________________
b) ________________________________________________________________

Prepared By: ___________________     Date: ___________________
Approved By: ___________________     Date: ___________________
═══════════════════════════════════════════════════════════════════════════
```

---

## 8. ANNUAL VAT COMPLIANCE CHECKLIST

### 8.1 Year-End VAT Activities

| # | Activity | Deadline | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Review all 12 monthly returns | FY+15 days | Finance Manager | [ ] |
| 2 | Verify annual VAT reconciliation | FY+30 days | Sr. Accountant | [ ] |
| 3 | Review any pending assessments | FY+30 days | Finance Manager | [ ] |
| 4 | Prepare annual VAT statement | FY+45 days | Accounts | [ ] |
| 5 | Verify BIN renewal status | FY+30 days | Accounts | [ ] |
| 6 | Update authorized signatories | FY+30 days | Admin | [ ] |
| 7 | Archive all VAT documents | FY+60 days | Accounts | [ ] |
| 8 | Review compliance audit findings | FY+60 days | Finance Manager | [ ] |
| 9 | Update VAT procedures if needed | FY+90 days | Accounts | [ ] |
| 10 | Plan for next year compliance | FY+90 days | Finance Manager | [ ] |

### 8.2 Annual VAT Reconciliation Checklist

| # | Reconciliation | Books Total | Returns Total | Difference | Status |
|---|----------------|-------------|---------------|------------|--------|
| 1 | Total Output VAT | | | | [ ] |
| 2 | Total Input VAT | | | | [ ] |
| 3 | Total VAT Payments | | | | [ ] |
| 4 | Total Credit Notes | | | | [ ] |
| 5 | Total Debit Notes | | | | [ ] |
| 6 | Year-End VAT Payable/Credit | | | | [ ] |
| 7 | Import VAT Total | | | | [ ] |
| 8 | Zero-Rated Sales Total | | | | [ ] |
| 9 | Exempt Sales Total | | | | [ ] |

### 8.3 Annual Compliance Certificate

```
═══════════════════════════════════════════════════════════════════════════
            ANNUAL VAT COMPLIANCE CERTIFICATE
            Smart Distribution Limited
            Fiscal Year: ________________
═══════════════════════════════════════════════════════════════════════════

I/We hereby certify that:

1. All required Mushak 9.1 returns for the fiscal year have been filed
   with the National Board of Revenue on or before the due dates.

2. All VAT payments have been made through proper banking channels and
   treasury challans have been submitted.

3. All taxable supplies have been charged VAT at the appropriate rate
   (15% standard rate or 0% for zero-rated supplies).

4. All input VAT claimed is supported by valid tax invoices (Mushak 6.3)
   from registered suppliers.

5. All records and documentation required under VAT Act 2012 Section 35
   have been maintained and are available for inspection.

6. The company's BIN registration is valid and current.

7. No penalties or interest for non-compliance have been incurred during
   the fiscal year. [OR: Penalties/interest incurred: BDT _______]

8. All NBR queries/notices received during the year have been addressed
   within stipulated timelines.

CERTIFICATION
─────────────────────────────────────────────────────────────────────────

_____________________________          _____________________________
Finance Manager                        Managing Director
Date: _______________                  Date: _______________

Company Seal:

═══════════════════════════════════════════════════════════════════════════
```

### 8.4 BIN Renewal Checklist

| # | Activity | Due Date | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Check BIN expiry date | 60 days before | Accounts | [ ] |
| 2 | Prepare renewal application | 45 days before | Accounts | [ ] |
| 3 | Gather supporting documents | 45 days before | Accounts | [ ] |
| 4 | Submit renewal application | 30 days before | Accounts | [ ] |
| 5 | Pay renewal fees | 30 days before | Finance | [ ] |
| 6 | Follow up with VAT office | 15 days before | Accounts | [ ] |
| 7 | Collect renewed certificate | Before expiry | Accounts | [ ] |
| 8 | Update ERP with new details | Upon receipt | IT | [ ] |
| 9 | Display new certificate | Upon receipt | Admin | [ ] |

---

## 9. AIT (ADVANCE INCOME TAX) COMPLIANCE

### 9.1 AIT Overview

| Parameter | Details |
|-----------|---------|
| Governing Law | Income Tax Ordinance 1984 |
| Applicable Sections | Section 49, 50, 50A |
| Responsible Party | Payer (Withholding agent) |
| Payment Deadline | 15th of following month |
| Submission | Monthly challan to NBR |

### 9.2 AIT Rates Reference

| Category | Section | With TIN | Without TIN | Smart Distribution Application |
|----------|---------|----------|-------------|--------------------------------|
| Supply of Goods | 49 | 5% | 7.5% | Local purchases from suppliers |
| Service Fees | 50 | 7.5% | 10% | Professional services, C&F fees |
| Import | 50A | 5% | 5% | All import transactions |
| Commission | 50 | 10% | 15% | Commission payments |

### 9.3 Monthly AIT Compliance Checklist

| # | Activity | Deadline | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Identify all AIT-applicable transactions | Month-end | Accounts | [ ] |
| 2 | Verify supplier TIN status | Month-end | Accounts | [ ] |
| 3 | Calculate AIT at correct rate | Month-end | Accounts | [ ] |
| 4 | Record AIT deductions | Month-end | Accounts | [ ] |
| 5 | Prepare AIT challan | 10th | Accounts | [ ] |
| 6 | Submit AIT to treasury | 14th | Finance | [ ] |
| 7 | Obtain challan confirmation | 14th | Finance | [ ] |
| 8 | Issue AIT certificates to suppliers | 15th | Accounts | [ ] |
| 9 | Update AIT register | 15th | Accounts | [ ] |
| 10 | File monthly AIT statement | 15th | Accounts | [ ] |

### 9.4 AIT Deduction Verification Checklist

| # | Transaction Type | TIN Check | Rate Applied | Amount | Certificate | Status |
|---|------------------|-----------|--------------|--------|-------------|--------|
| 1 | Local Purchase - Goods | [ ] | [ ] 5%/7.5% | | [ ] | [ ] |
| 2 | Service Provider Payment | [ ] | [ ] 7.5%/10% | | [ ] | [ ] |
| 3 | C&F Agent Fees | [ ] | [ ] 7.5%/10% | | [ ] | [ ] |
| 4 | Professional Fees | [ ] | [ ] 7.5%/10% | | [ ] | [ ] |
| 5 | Commission Payments | [ ] | [ ] 10%/15% | | [ ] | [ ] |
| 6 | Transport Charges | [ ] | [ ] 5%/7.5% | | [ ] | [ ] |

### 9.5 AIT Certificate Template

```
═══════════════════════════════════════════════════════════════════════════
            ADVANCE INCOME TAX (AIT) DEDUCTION CERTIFICATE
            Under Income Tax Ordinance 1984
═══════════════════════════════════════════════════════════════════════════

DEDUCTOR INFORMATION
─────────────────────────────────────────────────────────────────────────
Company Name:           Smart Distribution Limited
TIN:                    [Company TIN]
Address:                [Company Address]

DEDUCTEE (SUPPLIER) INFORMATION
─────────────────────────────────────────────────────────────────────────
Name:                   _________________________________
TIN:                    _________________________________
Address:                _________________________________

DEDUCTION DETAILS
─────────────────────────────────────────────────────────────────────────
Financial Year:         _________________________________
Period:                 From: _____________ To: _____________

Invoice Number:         _________________________________
Invoice Date:           _________________________________
Invoice Amount:         BDT ______________________________

Nature of Supply:       [ ] Goods (Section 49)
                        [ ] Services (Section 50)

AIT Rate Applied:       ____%
AIT Amount Deducted:    BDT ______________________________
Net Amount Paid:        BDT ______________________________

CHALLAN DETAILS
─────────────────────────────────────────────────────────────────────────
Challan Number:         _________________________________
Challan Date:           _________________________________
Bank Name:              _________________________________

CERTIFICATION
─────────────────────────────────────────────────────────────────────────
This is to certify that AIT of BDT _____________ has been deducted and
deposited to the Government Treasury as per above details.

_____________________________          Date: _______________
Authorized Signatory
Company Seal

═══════════════════════════════════════════════════════════════════════════
```

### 9.6 Annual AIT Compliance Checklist

| # | Activity | Deadline | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Consolidate all AIT deductions | FY+15 days | Accounts | [ ] |
| 2 | Verify all certificates issued | FY+15 days | Accounts | [ ] |
| 3 | Reconcile AIT to payments | FY+30 days | Sr. Accountant | [ ] |
| 4 | Prepare annual AIT statement | FY+45 days | Accounts | [ ] |
| 5 | Submit annual AIT return (if required) | As per NBR | Accounts | [ ] |
| 6 | Archive AIT records (7 years) | FY+60 days | Accounts | [ ] |

---

## 10. INPUT VAT CREDIT MANAGEMENT

### 10.1 Input VAT Eligibility Rules

| # | Rule | Eligible | Not Eligible |
|---|------|----------|--------------|
| 1 | Registration Status | Purchases from BIN-registered suppliers | Purchases from unregistered suppliers |
| 2 | Invoice Type | Valid Mushak 6.3 | Receipt, delivery note |
| 3 | Invoice Age | Within 6 months | Older than 6 months |
| 4 | Payment Mode | Banking channel (>BDT 50,000) | Cash (>BDT 50,000) |
| 5 | Business Use | For taxable supplies | Personal/private use |
| 6 | Documentation | Original invoice | Duplicate/copy |
| 7 | VAT Calculation | Correctly calculated 15% | Incorrect amounts |

### 10.2 Input VAT Credit Claim Checklist

| # | Verification | Check | Status |
|---|--------------|-------|--------|
| 1 | Supplier has valid BIN | Verify on NBR portal | [ ] |
| 2 | Invoice is Mushak 6.3 format | All mandatory fields | [ ] |
| 3 | VAT calculated correctly | 15% of value | [ ] |
| 4 | Invoice date within 6 months | Date validation | [ ] |
| 5 | Invoice is original | Not duplicate | [ ] |
| 6 | Payment > BDT 50,000 by banking | Bank evidence | [ ] |
| 7 | Goods/services for business | Business purpose | [ ] |
| 8 | Not on restricted list | Check exemptions | [ ] |
| 9 | Supplier BIN active | Portal verification | [ ] |
| 10 | No prior claim on same invoice | Duplicate check | [ ] |

### 10.3 Input VAT Disallowed Categories

| # | Category | Reason | Treatment |
|---|----------|--------|-----------|
| 1 | Employee welfare expenses | Personal consumption | No credit |
| 2 | Entertainment expenses | Not business input | No credit |
| 3 | Passenger vehicles | Restricted item | No credit |
| 4 | Capital goods (some) | Check specific rules | Partial/No credit |
| 5 | Construction (building) | Immovable property | No credit |
| 6 | From unregistered supplier | No valid VAT invoice | No credit |
| 7 | Old invoices (>6 months) | Time-barred | No credit |
| 8 | Cash purchases >BDT 50,000 | Payment rule violation | No credit |

### 10.4 Monthly Input VAT Verification

| Week | Activity | Responsible | Status |
|------|----------|-------------|--------|
| Week 1 | Collect all purchase invoices | Accounts | [ ] |
| Week 1 | Verify supplier BINs | Accounts | [ ] |
| Week 2 | Classify VAT-eligible vs non-eligible | Accounts | [ ] |
| Week 2 | Check invoice dates (within 6 months) | Accounts | [ ] |
| Week 3 | Verify payment method compliance | Accounts | [ ] |
| Week 3 | Calculate total eligible input VAT | Accounts | [ ] |
| Week 4 | Prepare input VAT claim report | Accounts | [ ] |
| Week 4 | Include in Mushak 9.1 return | Accounts | [ ] |

---

## 11. VAT EXEMPTIONS AND ZERO-RATED SUPPLIES

### 11.1 Zero-Rated Supplies

| # | Category | Description | Documentation Required |
|---|----------|-------------|------------------------|
| 1 | Direct Exports | Goods exported from Bangladesh | Export documents, B/E, B/L |
| 2 | Deemed Exports | Supply to export processing zones | EPZ documentation |
| 3 | International Transport | Export freight services | Transport documents |
| 4 | Diplomatic Supplies | Supply to embassies/missions | Exemption certificate |

### 11.2 Smart Distribution Zero-Rated Transactions

| Transaction | VAT Rate | Input Credit | Documentation |
|-------------|----------|--------------|---------------|
| Export Sales (if any) | 0% | Full credit allowed | Export documents |
| Supply to EPZ (if any) | 0% | Full credit allowed | EPZ certificate |
| N/A for current business | - | - | - |

### 11.3 Exempt Supplies

| # | Category | Examples | VAT Treatment |
|---|----------|----------|---------------|
| 1 | Agricultural products | Rice, wheat, vegetables | No VAT, no input credit |
| 2 | Essential medicines | Schedule items | No VAT |
| 3 | Educational services | School fees | No VAT |
| 4 | Financial services | Bank charges (some) | No VAT |
| 5 | Essential food items | Specific list | No VAT |

### 11.4 Smart Distribution Exempt Verification

| # | Check | Verification | Status |
|---|-------|--------------|--------|
| 1 | Products are not on exempt list | Product category review | [ ] |
| 2 | Products are standard-rated | 15% VAT applicable | [ ] |
| 3 | No mixed exempt/taxable supplies | Single category | [ ] |
| 4 | Input VAT fully claimable | Business input | [ ] |

**Note:** Smart Distribution products (baby care, hygiene, tissue) are STANDARD RATED at 15% VAT.

---

## 12. RECORD KEEPING REQUIREMENTS

### 12.1 Statutory Retention Period

| Record Type | Retention Period | Legal Basis | Storage |
|-------------|------------------|-------------|---------|
| Tax Invoices (Mushak 6.3) | 7 years | VAT Act Section 35 | Physical + Digital |
| Purchase Invoices | 7 years | VAT Act Section 35 | Physical + Digital |
| VAT Returns (Mushak 9.1) | 7 years | VAT Act Section 35 | Physical + Digital |
| Payment Challans | 7 years | VAT Act Section 35 | Physical + Digital |
| Credit/Debit Notes | 7 years | VAT Act Section 35 | Physical + Digital |
| Registers (6.2, 6.2.1) | 7 years | VAT Act Section 35 | Physical + Digital |
| AIT Certificates | 7 years | ITO 1984 | Physical + Digital |
| Import Documents | 7 years | Customs Act | Physical + Digital |

### 12.2 Document Retention Checklist

| # | Document Type | Format | Location | Backup | Status |
|---|---------------|--------|----------|--------|--------|
| 1 | Sales Invoices (Mushak 6.3) | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 2 | Purchase Invoices | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 3 | Monthly VAT Returns | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 4 | VAT Payment Challans | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 5 | Credit Notes (6.6) | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 6 | Debit Notes (6.7) | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 7 | Purchase Registers | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 8 | AIT Deduction Records | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |
| 9 | Import B/E Documents | Hard copy + PDF | Import Archive | ERP + Cloud | [ ] |
| 10 | Treasury Challans | Hard copy + PDF | Accounts Archive | ERP + Cloud | [ ] |

### 12.3 Archive Organization Structure

```
VAT_RECORDS/
├── FY_2025-26/
│   ├── Monthly_Returns/
│   │   ├── July_2025/
│   │   │   ├── Mushak_9_1_July_2025.pdf
│   │   │   ├── VAT_Challan_July_2025.pdf
│   │   │   └── Supporting_Documents/
│   │   ├── August_2025/
│   │   └── ... (12 months)
│   ├── Sales_Invoices/
│   │   ├── July_2025/
│   │   ├── August_2025/
│   │   └── ... (12 months)
│   ├── Purchase_Invoices/
│   │   ├── July_2025/
│   │   ├── August_2025/
│   │   └── ... (12 months)
│   ├── Credit_Notes/
│   ├── Debit_Notes/
│   ├── AIT_Records/
│   └── Import_Documents/
├── FY_2024-25/
└── ... (7 years)
```

### 12.4 Document Destruction Policy

| # | Condition | Action | Authorization |
|---|-----------|--------|---------------|
| 1 | Document older than 7 years | May be destroyed | Finance Director |
| 2 | No pending assessment | May be destroyed | Verify with VAT office |
| 3 | No pending litigation | May be destroyed | Legal clearance |
| 4 | No NBR audit notification | May be destroyed | Written confirmation |
| 5 | Document destruction log | Maintain permanently | Finance Director |

---

## 13. PENALTY AVOIDANCE GUIDELINES

### 13.1 VAT Act Penalty Provisions

| Violation | Section | Penalty | Avoidance Measure |
|-----------|---------|---------|-------------------|
| Late return filing | Section 63 | BDT 10,000 per month | File by 15th |
| Late payment | Section 64 | 2% per month | Pay by 15th |
| Non-registration | Section 65 | BDT 50,000 + back taxes | Register timely |
| Wrong BIN on invoice | Section 66 | BDT 25,000 per invoice | Verify BIN |
| Missing Mushak 6.3 | Section 67 | BDT 10,000 per invoice | Always issue |
| Incorrect VAT calculation | Section 68 | 100% of shortfall | Verify calculation |
| No record keeping | Section 69 | BDT 50,000 | Maintain 7 years |
| False declaration | Section 70 | 200% of VAT | Accurate returns |
| Obstruction of audit | Section 71 | BDT 100,000 | Cooperate fully |

### 13.2 Common Non-Compliance Issues

| # | Issue | Risk Level | Prevention | Status |
|---|-------|------------|------------|--------|
| 1 | Late Mushak 9.1 submission | High | Calendar reminders, early preparation | [ ] |
| 2 | Incorrect VAT calculation | High | System validation, manual checks | [ ] |
| 3 | Missing supplier BIN | Medium | Vendor verification process | [ ] |
| 4 | Incomplete Mushak 6.3 | Medium | Template compliance, training | [ ] |
| 5 | Cash payment > BDT 50,000 | Medium | Payment policy enforcement | [ ] |
| 6 | Old invoice VAT claim | Medium | Date validation in ERP | [ ] |
| 7 | Missing credit note | Low | Return process compliance | [ ] |
| 8 | Document retention gaps | Low | Archive policy enforcement | [ ] |

### 13.3 Penalty Prevention Checklist

| # | Prevention Measure | Frequency | Responsible | Status |
|---|---------------------|-----------|-------------|--------|
| 1 | Set reminder for return filing | Monthly | Accounts | [ ] |
| 2 | Set reminder for payment | Monthly | Finance | [ ] |
| 3 | Verify VAT calculations | Per transaction | System | [ ] |
| 4 | Validate supplier BINs | Before payment | Accounts | [ ] |
| 5 | Review Mushak 6.3 format | Per invoice | Accounts | [ ] |
| 6 | Enforce banking payment rule | Per payment | Finance | [ ] |
| 7 | Check invoice age for input VAT | Monthly | Accounts | [ ] |
| 8 | Maintain document archive | Continuous | Accounts | [ ] |
| 9 | Respond to NBR notices promptly | As received | Finance Manager | [ ] |
| 10 | Conduct internal compliance audit | Quarterly | Internal Audit | [ ] |

---

## 14. ERP SYSTEM VAT CONFIGURATION CHECKLIST

### 14.1 Master Data Configuration

| # | Configuration | Setting | Verification | Status |
|---|---------------|---------|--------------|--------|
| 1 | Company BIN | 13-digit BIN | Format validated | [ ] |
| 2 | Company TIN | 12-digit TIN | Format validated | [ ] |
| 3 | Default VAT Rate | 15% | Applied to standard items | [ ] |
| 4 | Zero Rate | 0% | For exports (if any) | [ ] |
| 5 | VAT Exemption Flag | Yes/No | For exempt items | [ ] |
| 6 | BIN field on Customer | 13/17 digits | Validation rule | [ ] |
| 7 | BIN field on Vendor | 13/17 digits | Validation rule | [ ] |
| 8 | TIN field on Partners | 12 digits | Validation rule | [ ] |
| 9 | HS Code on Products | 8-10 digits | Format check | [ ] |
| 10 | VAT Category on Products | Selection field | Standard/Zero/Exempt | [ ] |

### 14.2 Transaction Configuration

| # | Configuration | Setting | Verification | Status |
|---|---------------|---------|--------------|--------|
| 1 | Auto VAT calculation | Enabled | Test transaction | [ ] |
| 2 | Mushak 6.3 auto-generation | Enabled | On invoice post | [ ] |
| 3 | Sequential invoice numbering | Enabled | No gaps | [ ] |
| 4 | BIN mandatory on B2B sales | Enabled | Validation rule | [ ] |
| 5 | VAT amount rounding | 2 decimals | BDT standard | [ ] |
| 6 | Credit note VAT reversal | Auto | Test return | [ ] |
| 7 | Input VAT recording | Auto | On purchase post | [ ] |
| 8 | AIT calculation | Auto | Based on TIN/no TIN | [ ] |
| 9 | Payment mode tracking | Enabled | Banking/Cash flag | [ ] |
| 10 | Invoice date validation | Enabled | No future dates | [ ] |

### 14.3 Report Configuration

| # | Report | Configuration | Output Format | Status |
|---|--------|---------------|---------------|--------|
| 1 | Mushak 9.1 Generator | Monthly parameters | PDF/Excel | [ ] |
| 2 | Mushak 6.2.1 Register | Purchase filter | PDF/Excel | [ ] |
| 3 | Output VAT Report | Sales VAT summary | PDF/Excel | [ ] |
| 4 | Input VAT Report | Purchase VAT summary | PDF/Excel | [ ] |
| 5 | AIT Deduction Report | Monthly summary | PDF/Excel | [ ] |
| 6 | VAT Reconciliation | Output vs Input | PDF/Excel | [ ] |
| 7 | Challan Report | Payment summary | PDF | [ ] |
| 8 | Credit Note Register | Returns summary | PDF/Excel | [ ] |
| 9 | Supplier BIN Report | Validation status | PDF/Excel | [ ] |
| 10 | Customer BIN Report | Validation status | PDF/Excel | [ ] |

### 14.4 VAT GL Account Configuration

| # | Account | Code | Type | Purpose |
|---|---------|------|------|---------|
| 1 | Output VAT Payable | 2XXX | Liability | Sales VAT collected |
| 2 | Input VAT Receivable | 1XXX | Asset | Purchase VAT paid |
| 3 | VAT Payable to NBR | 2XXX | Liability | Net VAT due |
| 4 | Import VAT Paid | 1XXX | Asset | Customs VAT |
| 5 | AIT Payable | 2XXX | Liability | AIT to deposit |
| 6 | AIT Receivable | 1XXX | Asset | AIT on sales (if any) |
| 7 | VAT Expense (disallowed) | 6XXX | Expense | Non-claimable VAT |

### 14.5 User Access Configuration

| # | Role | VAT Permissions | Access Level |
|---|------|-----------------|--------------|
| 1 | Accounts Executive | View, Create transactions | Standard |
| 2 | Senior Accountant | View, Create, Edit, Approve | Full |
| 3 | Finance Manager | All + Reports + Returns | Full + Approve |
| 4 | Director | View, Approve Returns | Approval only |
| 5 | Auditor | Read-only all VAT data | View only |
| 6 | IT Admin | Configuration only | Config only |

---

## 15. AUDIT PREPARATION CHECKLIST

### 15.1 Pre-Audit Preparation

| # | Activity | Timeline | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Notify relevant departments | Upon notice | Finance Manager | [ ] |
| 2 | Identify audit period | Immediately | Finance Manager | [ ] |
| 3 | Gather all returns for period | Day 1 | Accounts | [ ] |
| 4 | Gather all challans for period | Day 1 | Accounts | [ ] |
| 5 | Prepare reconciliation statements | Day 2-3 | Sr. Accountant | [ ] |
| 6 | Organize invoice files | Day 2-3 | Accounts | [ ] |
| 7 | Verify document completeness | Day 3-4 | Accounts | [ ] |
| 8 | Prepare summary schedules | Day 4-5 | Sr. Accountant | [ ] |
| 9 | Brief audit team contacts | Day 5 | Finance Manager | [ ] |
| 10 | Arrange audit workspace | Day 5 | Admin | [ ] |

### 15.2 Document Checklist for Audit

| # | Document | Period | Copies | Location | Status |
|---|----------|--------|--------|----------|--------|
| 1 | BIN Certificate | Current | 1 | Ready | [ ] |
| 2 | TIN Certificate | Current | 1 | Ready | [ ] |
| 3 | Monthly Mushak 9.1 Returns | Audit period | All | Organized | [ ] |
| 4 | VAT Payment Challans | Audit period | All | Organized | [ ] |
| 5 | Sales Invoices (Mushak 6.3) | Audit period | Sample | Organized | [ ] |
| 6 | Purchase Invoices | Audit period | Sample | Organized | [ ] |
| 7 | Import Documents | Audit period | All | Organized | [ ] |
| 8 | Credit/Debit Notes | Audit period | All | Organized | [ ] |
| 9 | Bank Statements | Audit period | All | Organized | [ ] |
| 10 | GL Trial Balance | Audit period | All | Organized | [ ] |
| 11 | VAT Ledger Printout | Audit period | All | Organized | [ ] |
| 12 | Reconciliation Schedules | Audit period | All | Prepared | [ ] |

### 15.3 Audit Response Protocol

| # | Stage | Action | Responsible | Timeline |
|---|-------|--------|-------------|----------|
| 1 | Query Received | Log and acknowledge | Finance Manager | Same day |
| 2 | Query Analysis | Understand requirement | Sr. Accountant | Day 1 |
| 3 | Document Gathering | Collect supporting docs | Accounts | Day 1-2 |
| 4 | Response Preparation | Draft response | Sr. Accountant | Day 2-3 |
| 5 | Review | Verify accuracy | Finance Manager | Day 3 |
| 6 | Approval | Sign-off | Director | Day 4 |
| 7 | Submission | Submit to auditor | Finance Manager | Day 4-5 |
| 8 | Follow-up | Track response status | Accounts | Ongoing |

### 15.4 Post-Audit Actions

| # | Activity | Timeline | Responsible | Status |
|---|----------|----------|-------------|--------|
| 1 | Review audit findings | Immediately | Finance Manager | [ ] |
| 2 | Document observations | Within 3 days | Sr. Accountant | [ ] |
| 3 | Develop corrective actions | Within 7 days | Finance Manager | [ ] |
| 4 | Implement improvements | Within 30 days | Accounts | [ ] |
| 5 | Update procedures if needed | Within 30 days | Finance Manager | [ ] |
| 6 | Train staff on findings | Within 30 days | Finance Manager | [ ] |
| 7 | Monitor compliance improvements | Ongoing | Finance Manager | [ ] |

---

## 16. APPENDICES

### Appendix A: VAT Compliance Calendar FY 2025-26

| Month | Return Due | Payment Due | Other Activities |
|-------|------------|-------------|------------------|
| July 2025 | Aug 15 | Aug 15 | BIN renewal check |
| August 2025 | Sep 15 | Sep 15 | - |
| September 2025 | Oct 15 | Oct 15 | Q1 review |
| October 2025 | Nov 15 | Nov 15 | - |
| November 2025 | Dec 15 | Dec 15 | - |
| December 2025 | Jan 15 | Jan 15 | Q2 review |
| January 2026 | Feb 15 | Feb 15 | - |
| February 2026 | Mar 15 | Mar 15 | - |
| March 2026 | Apr 15 | Apr 15 | Q3 review |
| April 2026 | May 15 | May 15 | - |
| May 2026 | Jun 15 | Jun 15 | - |
| June 2026 | Jul 15 | Jul 15 | Q4 review, Annual |

### Appendix B: VAT Rates Quick Reference

| Category | Rate | Examples |
|----------|------|----------|
| Standard | 15% | Most goods and services |
| Zero | 0% | Exports |
| Exempt | N/A | Essential items (specific list) |
| Turnover Tax | 4% | Small traders (<BDT 80 lakh) |

### Appendix C: Mushak 6.3 Sample Format

```
═══════════════════════════════════════════════════════════════════════════
                         মূসক-৬.৩ / MUSHAK 6.3
                    কর চালানপত্র / TAX INVOICE
═══════════════════════════════════════════════════════════════════════════

বিক্রেতার নাম / Seller Name:     Smart Distribution Limited
বিক্রেতার বিআইএন / Seller BIN:   [13-digit BIN]
ঠিকানা / Address:                [Business Address]

চালানপত্র নম্বর / Invoice No:    INV/2026/XXXXX
তারিখ / Date:                    DD/MM/YYYY

ক্রেতার নাম / Buyer Name:        [Customer Name]
ক্রেতার বিআইএন / Buyer BIN:      [Customer BIN if B2B]
ঠিকানা / Address:                [Customer Address]

─────────────────────────────────────────────────────────────────────────
ক্রমিক  | পণ্যের বিবরণ      | এইচএস কোড | পরিমাণ | একক    | মূল্য    | মূসক
নং     | Description       | HS Code   | Qty    | Unit   | Value    | VAT
─────────────────────────────────────────────────────────────────────────
1      | [Product Name]    | XXXXXXXX  | XX     | Pcs    | X,XXX    | XXX
2      | [Product Name]    | XXXXXXXX  | XX     | Pcs    | X,XXX    | XXX
─────────────────────────────────────────────────────────────────────────
                                        মোট / Total:      | XX,XXX   | X,XXX
                                        সর্বমোট / Grand:  | XX,XXX
─────────────────────────────────────────────────────────────────────────

স্বাক্ষর / Signature: ___________________

═══════════════════════════════════════════════════════════════════════════
```

### Appendix D: Key Contacts

| Entity | Purpose | Contact Information |
|--------|---------|---------------------|
| VAT Circle Office | Local VAT matters | [Circle Address/Phone] |
| LTU (Large Taxpayer Unit) | If applicable | Dhaka LTU Office |
| NBR Helpline | General queries | 16222 |
| NBR Portal | Online services | vat.gov.bd |
| Company Tax Consultant | Professional advice | [Consultant Contact] |

### Appendix E: Glossary

| Term | Bengali | Definition |
|------|---------|------------|
| VAT | মূসক | Value Added Tax - 15% on taxable supplies |
| BIN | বিআইএন | Business Identification Number |
| TIN | টিআইএন | Taxpayer Identification Number |
| AIT | অগ্রিম আয়কর | Advance Income Tax |
| NBR | এনবিআর | National Board of Revenue |
| Mushak | মূসক | VAT-related statutory forms |
| Challan | চালান | Treasury payment receipt |
| Input VAT | উপকরণ কর | VAT paid on purchases |
| Output VAT | নির্গত কর | VAT collected on sales |

### Appendix F: Compliance Checklist Summary

| Frequency | Total Checks | Document Section |
|-----------|--------------|------------------|
| Per Transaction | 20+ checks | Section 5 |
| Monthly | 25+ activities | Section 6 |
| Quarterly | 10+ reviews | Section 7 |
| Annual | 15+ activities | Section 8 |
| As Needed | 10+ procedures | Various |

---

## DOCUMENT APPROVAL

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Prepared By | Lead Technical Architect | | February 04, 2026 |
| Reviewed By | Project Manager | | |
| Approved By | Client Stakeholder | | |

---

## REVISION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Lead Technical Architect | Initial creation |

---

**END OF DOCUMENT**

*This document is part of the Smart Distribution ERP Implementation project and should be read in conjunction with COMP-001 (Bangladesh Customs Regulations Reference Guide), COMP-003 (Audit Trail Configuration Guide), and MOD-004 (Bangladesh VAT/AIT Compliance Technical Specification).*
