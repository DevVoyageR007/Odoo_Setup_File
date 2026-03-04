# TRAIN-001: Training Presentation Slides Outline

## Smart Distribution UniERP Ver 19.00 Implementation

---

| Document Attribute | Details |
|-------------------|---------|
| **Document ID** | TRAIN-001 |
| **Version** | 1.0 |
| **Status** | Draft |
| **Created Date** | 2026-02-04 |
| **Last Updated** | 2026-02-04 |
| **Author** | Training Team, Unisoft Solutions |
| **Reviewers** | Project Manager, Module Leaders |
| **Approval** | Client Representative |

> **v2.0 Note:** Credit control functionality referenced in training slides is provided by OCA `account_credit_control` + `partner_credit_limit` modules. Approval workflows use OCA `base_tier_validation`. Product expiry tracking uses native Odoo 19 `product_expiry`. Trainers should reference these OCA modules when demonstrating credit limit setup and approval processes.

---

## Table of Contents

1. [Document Overview](#1-document-overview)
2. [Training Deck 1: Sales Training](#2-training-deck-1-sales-training)
3. [Training Deck 2: Purchase Training](#3-training-deck-2-purchase-training)
4. [Training Deck 3: LC Management Training](#4-training-deck-3-lc-management-training)
5. [Training Deck 4: Landing Cost Training](#5-training-deck-4-landing-cost-training)
6. [Training Deck 5: Inventory Training](#6-training-deck-5-inventory-training)
7. [Training Deck 6: Manufacturing Training](#7-training-deck-6-manufacturing-training)
8. [Training Deck 7: Accounting Training](#8-training-deck-7-accounting-training)
9. [Training Deck 8: HR Training](#9-training-deck-8-hr-training)
10. [Training Deck 9: Mobile Sales App Training](#10-training-deck-9-mobile-sales-app-training)
11. [Training Deck 10: Reporting Training](#11-training-deck-10-reporting-training)
12. [Training Session Plans](#12-training-session-plans)
13. [Appendices](#13-appendices)

---

## 1. Document Overview

### 1.1 Purpose

This document provides comprehensive slide outlines for 10 training presentation decks covering all modules of the Smart Distribution UniERP Ver 19.00 Implementation. These outlines serve as the foundation for creating actual PowerPoint presentations for end-user training sessions.

### 1.2 Scope

| Aspect | Coverage |
|--------|----------|
| **Target Audience** | End users across all departments (70+ users) |
| **Total Slide Decks** | 10 specialized training presentations |
| **Total Slide Outlines** | 530 slides |
| **Training Types** | Role-based and module-based |
| **Delivery Method** | Instructor-led, hands-on, and self-paced |

### 1.3 Training Methodology

| Method | Description | Application |
|--------|-------------|-------------|
| **Instructor-Led** | Live presentations with demonstrations | All modules |
| **Hands-On Labs** | Practical exercises in training environment | All modules |
| **Scenario-Based** | Real business case simulations | LC, Sales, Purchase |
| **Self-Paced** | E-learning modules for reference | All modules |
| **Just-in-Time** | Quick reference guides | Daily operations |

### 1.4 Document Structure

Each training deck outline includes:
- Module-level breakdown with slide count
- Detailed slide content descriptions
- Speaker notes suggestions
- Interactive elements
- Exercise specifications

---

## 2. TRAINING DECK 1: SALES TRAINING

**Total Slides:** 60  
**Target Audience:** Sales Team, Sales Managers, Customer Service  
**Duration:** 1 Day (8 hours including hands-on practice)

---

### MODULE 1: Sales Overview (5 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Smart Distribution ERP - Sales Module** | Title slide with company logo, training title, presenter name, date |
| 1.2 | **Sales Process Overview** | Visual diagram showing: Lead → Opportunity → Quotation → Sales Order → Delivery → Invoice → Payment |
| 1.3 | **Key Terms and Concepts** | Definitions: Customer, Quotation, Sales Order, Delivery Order, Invoice, Credit Limit, Territory, Price List |
| 1.4 | **User Roles in Sales Module** | Role matrix: Salesperson, Sales Manager, Customer Service, Finance Approver - with permissions overview |
| 1.5 | **Today's Learning Objectives** | Bullet list: Create customers, Process quotations, Manage orders, Handle deliveries, Generate invoices, Run reports |

**Speaker Notes:** Emphasize integration between sales and other modules (Inventory, Accounting, LC).

---

### MODULE 2: Customer Management (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Customer Management Overview** | Introduction to customer master data importance |
| 2.2 | **Creating a New Customer** | Step-by-step screenshot flow: Sales → Customers → Create → Fill mandatory fields (Name, Address, Contact) |
| 2.3 | **Customer Categories** | Visual hierarchy: Area (Dhaka Division) → Block (Gulshan) → Territory (Gulshan-1) - with Bangladesh market context |
| 2.4 | **Credit Limit Setup** | How to set credit limits, credit period, credit hold settings - warning vs blocking |
| 2.5 | **Customer Price Lists** | Assigning price lists: Standard, Wholesale, Retail, Special - with effective dates |
| 2.6 | **Customer History & Analysis** | Viewing sales history, outstanding balance, payment trends, top products |
| 2.7 | **Customer Master Best Practices** | Data quality tips, duplicate checking, regular updates |
| 2.8 | **Exercise: Create 3 Customers** | Hands-on instruction slide with scenario details |

**Exercise Detail:** Create customers for:
1. Gulshan Supermarket (Retail, Block: Gulshan, Credit: BDT 500,000)
2. Banani Department Store (Wholesale, Block: Banani, Credit: BDT 1,200,000)
3. Dhanmondi Corner Shop (Retail, Block: Dhanmondi, Credit: BDT 200,000)

---

### MODULE 3: Quotations (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Quotations Module Introduction** | Purpose and business value of quotations |
| 3.2 | **Creating a New Quotation** | Navigation: Sales → Quotations → Create → Select Customer → Add Products |
| 3.3 | **Adding Products and Quantities** | Product search, adding lines, quantity entry, UoM selection |
| 3.4 | **Applying Discounts** | Line discount vs Global discount, percentage vs fixed amount, approval requirements |
| 3.5 | **Quotation Terms and Conditions** | Payment terms, delivery terms, validity period, special notes |
| 3.6 | **Sending Quotations to Customers** | Email integration, PDF generation, print options, tracking sent status |
| 3.7 | **Converting Quotations to Orders** | Confirmation process, order creation, quotation closure |
| 3.8 | **Exercise: Create Quotation** | Scenario: Create quotation for Gulshan Supermarket for 100 units of SmartCare Wet Wipes with 5% discount |

---

### MODULE 4: Sales Orders (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Sales Order Process Flow** | Detailed flowchart: Quotation → Order Confirmation → Availability Check → Credit Check → Approval → Delivery Planning |
| 4.2 | **Order Confirmation Process** | Confirming orders, reservation strategy, availability check |
| 4.3 | **Credit Limit Checking** | Automatic credit check display, warning messages, blocking mechanisms |
| 4.4 | **Credit Override Scenarios** | When and how managers can override credit holds, audit trail |
| 4.5 | **Delivery Scheduling** | Requested date, committed date, warehouse selection, partial delivery options |
| 4.6 | **Approval Workflows** | Multi-level approval setup, notification system, approval history |
| 4.7 | **Order Modifications** | Editing confirmed orders, canceling orders, order amendment process |
| 4.8 | **Order Status Tracking** | Status meanings: Draft, Confirmed, Partially Delivered, Fully Delivered, Cancelled |
| 4.9 | **Sales Order Best Practices** | Tips for accuracy, customer communication, urgency handling |
| 4.10 | **Exercise: Process Sales Order** | End-to-end: Confirm quotation, check credit, schedule delivery, track status |

---

### MODULE 5: Deliveries (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Delivery Management Overview** | Link between sales orders and deliveries |
| 5.2 | **Delivery Order Creation** | Auto-creation from SO, manual creation, batch creation |
| 5.3 | **Picking Operations** | Picking list generation, warehouse locations, picking strategies (FIFO, FEFO) |
| 5.4 | **Delivery Approval Process** | Warehouse manager approval, quantity verification, quality check |
| 5.5 | **Partial Deliveries** | Backorder handling, partial delivery recording, remaining quantity tracking |
| 5.6 | **Returns Handling** | Return merchandise authorization (RMA), return reasons, credit note link |
| 5.7 | **Delivery Documentation** | Delivery challan printing, customer signature capture, proof of delivery |
| 5.8 | **Exercise: Process Delivery** | Complete picking, approve delivery, handle partial delivery scenario |

---

### MODULE 6: Invoicing and Payments (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 6.1 | **Invoicing Process Overview** | Invoice creation triggers, timing options (On Delivery, On Order, Manual) |
| 6.2 | **Creating Invoices from Deliveries** | Auto-invoice generation, consolidated invoicing, single invoice per delivery |
| 6.3 | **Invoice Validation** | Reviewing invoice details, tax calculation, accuracy checks |
| 6.4 | **Invoice Approval Workflow** | Finance approval process, printing authorization |
| 6.5 | **Recording Payments** | Payment registration: Cash, Check, Bank Transfer, Mobile Banking (bKash, Nagad) |
| 6.6 | **Payment Follow-up** | Outstanding payment tracking, follow-up calls, payment reminders |
| 6.7 | **Credit Notes** | When to issue credit notes, return processing, adjustment invoices |
| 6.8 | **Exercise: Create Invoice and Record Payment** | Generate invoice, validate, record partial payment, check outstanding |

---

### MODULE 7: Sales Reports (5 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 7.1 | **Sales Reports Overview** | Available report types, access methods, export options |
| 7.2 | **Sales by Customer Report** | Filtering by customer, date range, territory, export to Excel |
| 7.3 | **Sales by Product Report** | Product-wise sales analysis, trending products, slow movers |
| 7.4 | **Sales by Salesperson Report** | Individual performance, target vs actual, commission calculation |
| 7.5 | **Exercise: Generate Reports** | Generate all three reports for last month, analyze data |

---

### MODULE 8: Practice Session (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 8.1 | **End-to-End Exercise Overview** | Complete sales cycle scenario description |
| 8.2 | **Exercise Step 1: Customer Setup** | Create new customer with complete details |
| 8.3 | **Exercise Step 2: Create Quotation** | Create and send quotation |
| 8.4 | **Exercise Step 3: Convert to Order** | Confirm quotation, handle approval |
| 8.5 | **Exercise Step 4: Process Delivery** | Complete delivery with picking |
| 8.6 | **Exercise Step 5: Invoice and Payment** | Create invoice, record payment |
| 8.7 | **Common Mistakes to Avoid** | Wrong customer selection, incorrect pricing, missing credit checks, wrong warehouse |
| 8.8 | **Tips, Tricks & Q&A** | Keyboard shortcuts, quick search tips, open floor for questions |

---

## 3. TRAINING DECK 2: PURCHASE TRAINING

**Total Slides:** 50  
**Target Audience:** Procurement Team, Purchase Managers, Warehouse Receiving  
**Duration:** 1 Day (8 hours including hands-on practice)

---

### MODULE 1: Purchase Overview (5 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Purchase Module** | Title slide with module introduction |
| 1.2 | **Purchase Process Flow** | Diagram: Purchase Request → RFQ → Vendor Selection → PO → Receipt → Bill → Payment |
| 1.3 | **Key Terminology** | RFQ, PO, GRN, Vendor Bill, Three-way Match, Lead Time, MOQ |
| 1.4 | **Integration with Other Modules** | How Purchase connects to Inventory, Accounting, LC Management, Manufacturing |
| 1.5 | **Learning Objectives** | Manage vendors, Create RFQs and POs, Handle receipts, Process payments |

---

### MODULE 2: Vendor Management (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Vendor Master Importance** | Why accurate vendor data matters for Smart Distribution |
| 2.2 | **Creating Vendors** | Navigation: Purchase → Vendors → Create → Company/Individual, Address, Contacts, Bank Details |
| 2.3 | **Vendor Categories** | Classification: Local Suppliers, Foreign Suppliers (LC-based), C&F Agents, Service Providers |
| 2.4 | **Vendor Price Lists** | Creating vendor-specific prices, minimum quantities, validity periods |
| 2.5 | **Vendor Evaluation** | Performance metrics: On-time delivery, Quality rating, Price competitiveness |
| 2.6 | **Vendor Bank Information** | Multiple bank accounts, currency preferences, payment instructions |
| 2.7 | **Vendor Documents** | Trade license, VAT certificate, TIN, agreement attachments |
| 2.8 | **Exercise: Create 3 Vendors** | Create vendors for: Local packaging supplier, Foreign raw material supplier, C&F agent |

---

### MODULE 3: RFQ and Purchase Orders (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **RFQ Process Overview** | When and why to create RFQs, competitive bidding benefits |
| 3.2 | **Creating RFQs** | Navigation: Purchase → Requests for Quotation → Create → Add Products → Send to Vendors |
| 3.3 | **Multi-Vendor RFQs** | Sending same RFQ to multiple vendors, comparing quotations |
| 3.4 | **Vendor Selection** | Quotation comparison, selection criteria, approval for selection |
| 3.5 | **Converting RFQ to PO** | One-click conversion, terms carry-over, acknowledgment |
| 3.6 | **Creating POs Directly** | Bypassing RFQ for repeat orders, blanket POs, call-off orders |
| 3.7 | **PO Approval Workflow** | Department head approval, finance approval for high values, delegation |
| 3.8 | **PO Amendments** | Changing quantities, prices, delivery dates, amendment tracking |
| 3.9 | **PO Status Tracking** | Draft, Sent, Partially Received, Fully Received, Cancelled |
| 3.10 | **Exercise: Complete RFQ to PO Process** | Create RFQ, receive quotes, select vendor, convert to PO, get approval |

---

### MODULE 4: Goods Receipt (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Goods Receipt Process** | Introduction to GRN (Goods Receipt Note) process |
| 4.2 | **GRN Creation from PO** | Auto-population from PO, expected quantity, batch/serial tracking |
| 4.3 | **Quality Checking** | Quality parameters, acceptance criteria, rejection handling |
| 4.4 | **Partial Receipts** | Receiving partial quantities, backorder tracking, multiple receipts |
| 4.5 | **Handling Rejections** | Reject reasons, return to vendor, damage documentation |
| 4.6 | **GRN Approval** | Warehouse manager sign-off, quality approval, system posting |
| 4.7 | **Putaway Process** | Moving goods to storage locations, bin assignment, stock update |
| 4.8 | **GRN Documentation** | GRN printing, vendor acknowledgment, filing requirements |
| 4.9 | **Linking to LC (Imports)** | Connecting GRN to LC documents, landed cost allocation |
| 4.10 | **Exercise: Process Goods Receipt** | Receive partial shipment, perform quality check, handle rejections |

---

### MODULE 5: Vendor Bills and Payments (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Vendor Bill Process** | Bill receipt, verification, entry into system |
| 5.2 | **Creating Vendor Bills** | Navigation: Purchase → Vendor Bills → Create → Select PO → Auto-fill |
| 5.3 | **Bill Matching with PO** | Three-way match: PO vs Receipt vs Bill, variance handling |
| 5.4 | **Payment Terms** | Due date calculation, early payment discounts, installment payments |
| 5.5 | **Bill Verification** | Checking prices, quantities, tax calculations, approval |
| 5.6 | **Making Payments** | Payment methods, check printing, bank transfer setup |
| 5.7 | **Withholding Taxes (AIT)** | Bangladesh AIT deduction, TDS calculation, certificate issuance |
| 5.8 | **Vendor Reconciliation** | Statement reconciliation, dispute resolution, balance confirmation |
| 5.9 | **Foreign Vendor Payments** | LC-based payments, TT payments, exchange rate handling |
| 5.10 | **Exercise: Complete Bill to Payment** | Create vendor bill, match with PO, process payment with AIT |

---

### MODULE 6: Purchase Reports (7 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 6.1 | **Purchase Analysis Report** | Spend analysis, category-wise purchasing, trend analysis |
| 6.2 | **Vendor Performance Report** | Delivery performance, quality ratings, price variance |
| 6.3 | **Pending Orders Report** | Overdue POs, aging analysis, follow-up priority |
| 6.4 | **Purchase vs Budget** | Budget compliance, variance analysis, department-wise |
| 6.5 | **Product-wise Purchase History** | Price trends, volume analysis, vendor comparison |
| 6.6 | **Foreign Purchase Tracking** | LC-linked purchases, import status, landed cost summary |
| 6.7 | **Exercise: Generate Purchase Reports** | Generate reports, analyze vendor performance, identify action items |

---

## 4. TRAINING DECK 3: LC MANAGEMENT TRAINING

**Total Slides:** 80  
**Target Audience:** Import Department, Finance Team, Commercial Team, Management  
**Duration:** 1.5 Days (12 hours including case studies)

---

### MODULE 1: LC Basics (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to LC Management Module** | Title slide emphasizing criticality for import business |
| 1.2 | **What is a Letter of Credit?** | Definition, purpose, parties involved, security mechanism |
| 1.3 | **Types of LCs** | Sight LC, Usance LC, Revocable vs Irrevocable, Confirmed LC, Transferable LC |
| 1.4 | **LC Lifecycle Overview** | Visual timeline: Application → Issuance → Amendment → Shipment → Documents → Settlement → Closure |
| 1.5 | **Key Stakeholders** | Importer (Smart Distribution), Issuing Bank, Advising Bank, Exporter, Shipping Company |
| 1.6 | **Bangladesh LC Regulations** | Bangladesh Bank guidelines, Foreign Exchange Regulation Act, required permissions |
| 1.7 | **LC Costs Overview** | Commission, SWIFT charges, Amendment charges, Negotiation charges |
| 1.8 | **Common LC Terms** | FOB, CIF, CFR, Bill of Lading, Commercial Invoice, Packing List, Certificate of Origin |
| 1.9 | **Smart Distribution LC Volume** | Statistics: Annual LC count, average value, top supplier countries, banks used |
| 1.10 | **Learning Objectives** | Master LC creation, amendments, document management, settlement |

---

### MODULE 2: LC Creation (15 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **LC Creation Process Overview** | From Purchase Order to LC Application |
| 2.2 | **Creating LC from PO** | Navigation: LC Management → Create → Select PO → Auto-populate details |
| 2.3 | **LC Header Information** | LC Number (auto-generated), Reference PO, Issue Date, Applicant details |
| 2.4 | **Beneficiary Information** | Exporter details, country, bank details, contact information |
| 2.5 | **LC Value and Currency** | Amount calculation, multi-currency handling (USD, EUR, CNY, MYR) |
| 2.6 | **Tolerance Percentage** | Amount tolerance (+/- 10%), quantity tolerance settings |
| 2.7 | **Expiry Date Calculation** | Validity period, shipment date, presentation period, latest shipment date |
| 2.8 | **Bank Selection** | Issuing bank selection, advising bank, consideration factors |
| 2.9 | **LC Terms and Conditions** | Partial shipment allowed, Transhipment allowed, Incoterms |
| 2.10 | **Required Documents List** | Configuring mandatory documents, document specifications |
| 2.11 | **Special Conditions** | Insurance requirements, inspection certificates, GSP Form A |
| 2.12 | **LC Application Form** | Generating bank application, review checklist, authorization |
| 2.13 | **LC Approval Workflow** | Commercial approval, Finance approval, Management approval for high values |
| 2.14 | **LC Issuance Tracking** | Submission to bank, bank reference number, SWIFT MT700 |
| 2.15 | **Exercise: Create Complete LC** | Create LC from existing PO with all details for Cyprus supplier |

---

### MODULE 3: LC Amendment (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **When to Amend an LC** | Common scenarios: Value increase, Extension needed, Terms change |
| 3.2 | **Amendment Types** | Value amendment, Date extension, Document requirement change, Terms modification |
| 3.3 | **Creating Amendment Request** | Navigation: Open LC → Request Amendment → Specify changes → Reason |
| 3.4 | **Value Increase Amendment** | Calculating new value, tolerance adjustment, budget impact |
| 3.5 | **Value Decrease Amendment** | Reducing LC value, minimum order considerations |
| 3.6 | **Extension Requests** | Extending expiry date, shipment date, presentation period |
| 3.7 | **Amendment Approval Workflow** | Urgency levels, approval hierarchy, bank notification |
| 3.8 | **Amendment Charges** | Bank charges calculation, cost allocation, vendor charges |
| 3.9 | **Amendment Tracking** | Status monitoring, bank acknowledgment, beneficiary notification |
| 3.10 | **Exercise: Process Amendment** | Create value increase amendment with extension request |

---

### MODULE 4: Document Management (15 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Document Management Overview** | Criticality of document accuracy for LC settlement |
| 4.2 | **Required Documents Checklist** | Standard list: Invoice, BL, CO, Packing List, Insurance, Certificate |
| 4.3 | **Document Upload Process** | Scanning requirements, file naming convention, upload locations |
| 4.4 | **Document Verification** | Checking against LC terms, discrepancy identification |
| 4.5 | **Commercial Invoice** | Required fields, consistency with LC, pricing verification |
| 4.6 | **Bill of Lading (BL)** | Types: Original BL, Telex Release, Sea Waybill, key data points |
| 4.7 | **Certificate of Origin** | GSP Form A, Country of origin, Chamber of Commerce attestation |
| 4.8 | **Packing List** | Details required, consistency with invoice, weight/volume |
| 4.9 | **Insurance Certificate/Policy** | Coverage amount, risks covered, insurance company credentials |
| 4.10 | **Inspection Certificate** | Pre-shipment inspection, SGS/Bureau Veritas, quality compliance |
| 4.11 | **Bill of Exchange** | Draft preparation, acceptance process, usance terms |
| 4.12 | **AWB (Air Waybill)** | For air shipments, differences from BL, tracking |
| 4.13 | **Document Discrepancies** | Common discrepancies, how to handle, waiver requests |
| 4.14 | **Document Approval** | Verification checklist, approval workflow, bank submission |
| 4.15 | **Exercise: Document Verification** | Review uploaded documents, identify discrepancies, prepare submission |

---

### MODULE 5: LC Settlement (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Settlement Process Overview** | From document submission to payment/acceptance |
| 5.2 | **Document Submission to Bank** | Preparing submission letter, checklist, tracking number |
| 5.3 | **Bank Review Process** | Checking for discrepancies, acceptance, rejection scenarios |
| 5.4 | **Payment Processing (Sight LC)** | Immediate payment, debit from account, accounting entry |
| 5.5 | **Acceptance Process (Usance LC)** | Draft acceptance, maturity date calculation, acceptance commission |
| 5.6 | **Foreign Exchange Handling** | Exchange rate application, forward contracts, rate locking |
| 5.7 | **Exchange Rate Gain/Loss** | Calculation method, accounting treatment, reporting |
| 5.8 | **LC Closure** | Final settlement, document archiving, status update to Closed |
| 5.9 | **Landed Cost Linkage** | Passing costs to Landing Cost module, cost allocation |
| 5.10 | **Exercise: Complete Settlement** | Process sight LC settlement with document submission |

---

### MODULE 6: LC Reports (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 6.1 | **LC Status Report** | Real-time view of all LCs by status: Open, Amended, Settled, Closed |
| 6.2 | **Open LCs Report** | LCs awaiting shipment, approaching expiry, action required |
| 6.3 | **Bank-wise LC Summary** | Exposure by bank, limit utilization, commission analysis |
| 6.4 | **Supplier-wise LC Report** | LC history by supplier, outstanding commitments, performance |
| 6.5 | **LC Cost Analysis** | Total costs: Commission, SWIFT, Amendment, Negotiation, Acceptance |
| 6.6 | **Monthly LC Register** | Month-wise LC issuance, settlement summary, trend analysis |
| 6.7 | **Maturity Report (Usance LCs)** | Upcoming maturities, fund planning, bank wise |
| 6.8 | **Aging Report** | LCs by age, pending documents, overdue shipments |
| 6.9 | **Discrepancy Analysis** | Common discrepancies, vendor-wise, corrective actions |
| 6.10 | **Exercise: Generate LC Reports** | Generate comprehensive report package for management review |

---

### MODULE 7: Case Studies (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 7.1 | **Case Study Overview** | Learning through real-world scenarios |
| 7.2 | **Case 1: Complete LC Lifecycle** | Turkey supplier, USD 50,000, 60-day usance, full walkthrough |
| 7.3 | **Case 1: Steps 1-3** | PO → LC Creation → Bank Issuance |
| 7.4 | **Case 1: Steps 4-6** | Shipment → Document Upload → Verification |
| 7.5 | **Case 1: Steps 7-8** | Acceptance → Maturity → Settlement → Closure |
| 7.6 | **Case 2: Amendment Scenario** | Value increase due to additional order, date extension for delay |
| 7.7 | **Case 2: Amendment Walkthrough** | Request → Approval → Bank submission → Acknowledgment |
| 7.8 | **Case 3: Document Discrepancy** | Invoice amount mismatch, discrepancy handling, waiver approach |
| 7.9 | **Common Issues & Solutions** | LC expiry, document errors, bank delays, vendor communication |
| 7.10 | **Q&A and Discussion** | Open forum, participant scenarios, expert guidance |

---

## 5. TRAINING DECK 4: LANDING COST TRAINING

**Total Slides:** 40  
**Target Audience:** Import Department, Finance Team, Costing Team, Management  
**Duration:** Half Day (4 hours including calculations practice)

---

### MODULE 1: Landing Cost Overview (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Landing Cost Module** | Title slide, importance for accurate product costing |
| 1.2 | **What is Landing Cost?** | Definition: Total cost to bring goods to warehouse, components breakdown |
| 1.3 | **Landing Cost Components** | Visual pie chart: Product Cost + Freight + Insurance + Duties + Charges |
| 1.4 | **Bangladesh Customs Structure** | National Board of Revenue (NBR), customs stations, procedures |
| 1.5 | **FOB vs CIF vs Landed** | Definitions, when each applies, calculation differences |
| 1.6 | **Why Landing Cost Accuracy Matters** | Pricing decisions, profit margins, inventory valuation, GST/VAT impact |
| 1.7 | **Smart Distribution Context** | Import-heavy business (70% revenue), multiple countries, currency complexity |
| 1.8 | **Learning Objectives** | Understand components, Calculate duties, Allocate costs, Verify accuracy |

---

### MODULE 2: Duty Calculation (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Bangladesh Import Duties Overview** | Types of duties applicable, calculation sequence |
| 2.2 | **HS Code Importance** | Harmonized System codes, classification, duty determination |
| 2.3 | **Customs Duty (CD)** | Basic duty rate (0-25%), calculation on CIF value |
| 2.4 | **Regulatory Duty (RD)** | Additional duty on specific products, current rates |
| 2.5 | **Supplementary Duty (SD)** | Luxury/Non-essential goods, rate structure |
| 2.6 | **Value Added Tax (VAT) Calculation** | 15% VAT on (CIF + CD + RD + SD), input credit mechanism |
| 2.7 | **Advance Income Tax (AIT)** | 5% AIT on CIF value, adjustable against income tax |
| 2.8 | **Advance Trade VAT (ATV)** | 5% ATV, adjustment against output VAT |
| 2.9 | **Duty Calculation Example** | Step-by-step calculation for $10,000 CIF shipment |
| 2.10 | **Preferential Duty Rates** | SAFTA, APTA, BIMSTEC, EU GSP benefits |
| 2.11 | **HS Code Lookup in System** | Finding correct HS codes, recent changes, updates |
| 2.12 | **Exercise: Calculate Duties** | Calculate all duties for sample import shipment |

**Calculation Example:**
```
CIF Value: $10,000 = BDT 1,100,000 (@110)
CD (10%): BDT 110,000
RD (3%): BDT 33,000
SD (20%): BDT 220,000
VAT Base: 1,100,000 + 110,000 + 33,000 + 220,000 = BDT 1,463,000
VAT (15%): BDT 219,450
AIT (5%): BDT 55,000
ATV (5%): BDT 55,000
Total Duties: BDT 692,450
Landed Cost: BDT 1,792,450
```

---

### MODULE 3: Additional Costs (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Additional Costs Overview** | Beyond duties - transportation and handling costs |
| 3.2 | **Freight Charges** | Sea freight, air freight, inland transport, calculation methods |
| 3.3 | **Insurance** | Marine insurance premium, coverage types, calculation basis |
| 3.4 | **C&F Agent Charges** | Agency commission, documentation, handling fees |
| 3.5 | **Port Charges** | Port authority fees, berth charges, container handling |
| 3.6 | **Handling Charges** | Offloading, stacking, movement within port |
| 3.7 | **Bank Charges** | LC commission, amendment charges, negotiation fees |
| 3.8 | **Other Miscellaneous** | Survey fees, fumigation, weighing, sealing |
| 3.9 | **Cost Summary Template** | Standard cost sheet format, mandatory fields |
| 3.10 | **Exercise: Calculate Total Landing Cost** | Add all costs to duty calculation from previous exercise |

---

### MODULE 4: Cost Allocation (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Cost Allocation Overview** | Distributing total cost to individual products |
| 4.2 | **Allocation Methods** | By Quantity, By Value, By Weight, By Volume, Hybrid |
| 4.3 | **Allocation by Quantity** | Equal distribution per unit, suitable for similar items |
| 4.4 | **Allocation by Value** | Proportional to item value, suitable for varied price items |
| 4.5 | **Allocation by Weight/Volume** | Based on physical characteristics, freight-related costs |
| 4.6 | **Selecting Allocation Method** | Decision matrix, best practices, examples |
| 4.7 | **Multi-Product Shipment Example** | Container with 5 different products, allocation walkthrough |
| 4.8 | **Verifying Calculations** | Check totals, reasonableness tests, exception reporting |
| 4.9 | **System Entry Process** | Entering costs in ERP, linking to GRN, auto-calculation |
| 4.10 | **Exercise: Allocate Costs** | Allocate total landing cost across multiple products in shipment |

---

## 6. TRAINING DECK 5: INVENTORY TRAINING

**Total Slides:** 70  
**Target Audience:** Warehouse Staff, Inventory Managers, Procurement, Sales Support  
**Duration:** 1 Day (8 hours including physical inventory practice)

---

### MODULE 1: Inventory Overview (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Inventory Module** | Title slide, warehouse operations context |
| 1.2 | **Smart Distribution Warehouse Network** | 3 locations map: Main Warehouse (Dhaka), Distribution Center, Manufacturing Warehouse |
| 1.3 | **Multi-Warehouse Setup** | Warehouse hierarchy, location structure, virtual locations |
| 1.4 | **Locations and Zones** | Receiving Zone, Putaway Zone, Storage (Rack/Shelf/Bin), Picking Zone, Dispatch Zone |
| 1.5 | **Inventory Flow Overview** | Visual flow: Receipt → Quality → Putaway → Storage → Picking → Dispatch |
| 1.6 | **Integration with Other Modules** | Purchase, Sales, Manufacturing, Accounting connections |
| 1.7 | **Key Performance Indicators** | Inventory accuracy, turnover, fill rate, stockout frequency |
| 1.8 | **Learning Objectives** | Master receipts, movements, control, counting, barcode operations |

---

### MODULE 2: Goods Receipt (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Goods Receipt Process** | From truck arrival to system receipt |
| 2.2 | **GRN Creation from PO** | Navigation: Inventory → Receipts → Create from PO → Validate quantities |
| 2.3 | **Physical Receiving** | Unloading procedures, quantity verification, damage inspection |
| 2.4 | **Quality Inspection** | QC parameters, sampling, accept/reject decisions, quarantine |
| 2.5 | **Batch/Lot Creation** | Lot number assignment, expiry date entry, manufacturing date |
| 2.6 | **Serial Number Tracking** | When to use serial numbers, scanning, unique identification |
| 2.7 | **Expiry Date Management** | FEFO (First Expiry First Out), expiry alerts, shelf-life tracking |
| 2.8 | **Label Printing** | Generating barcode labels, content specifications, printing locations |
| 2.9 | **Putaway Strategies** | Direct putaway, directed putaway, zone-based, ABC classification |
| 2.10 | **System Confirmation** | Posting receipt, stock update, accounting entry |
| 2.11 | **GRN Documentation** | GRN printing, vendor acknowledgment, filing |
| 2.12 | **Exercise: Complete Goods Receipt** | Receive shipment, perform QC, create lots, print labels, confirm |

---

### MODULE 3: Stock Movements (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Stock Movements Overview** | Types of movements within and between warehouses |
| 3.2 | **Internal Transfers** | Movement within same warehouse (zone to zone), reasons |
| 3.3 | **Creating Internal Transfer** | Navigation: Inventory → Internal Transfers → Create → Source → Destination |
| 3.4 | **Inter-Warehouse Transfers** | Transfer between physical locations, in-transit tracking |
| 3.5 | **Transfer Approval Workflow** | Request → Approval → Picking → Transit → Receipt |
| 3.6 | **Delivery Orders** | Sales-linked deliveries, reservation, picking list |
| 3.7 | **Returns Handling** | Customer returns, supplier returns, return reasons, condition assessment |
| 3.8 | **Scrap Handling** | Damaged goods, expiry disposal, scrap reasons, approval |
| 3.9 | **Stock Adjustments** | Inventory gains/losses, system vs physical differences |
| 3.10 | **Movement History** | Tracking all transactions, audit trail, investigation |
| 3.11 | **Negative Stock** | Prevention, handling exceptions, configuration |
| 3.12 | **Exercise: Process Multiple Movements** | Internal transfer, inter-warehouse transfer, handle return |

---

### MODULE 4: Inventory Control (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Inventory Control Overview** | Monitoring and maintaining optimal stock levels |
| 4.2 | **Stock Levels Monitoring** | On-hand quantity, reserved quantity, available quantity, incoming |
| 4.3 | **Reorder Points** | Setting reorder levels, lead time consideration, safety stock |
| 4.4 | **Safety Stock Calculation** | Formula, variability factors, service level targets |
| 4.5 | **ABC Analysis** | Classifying items: A (High value), B (Medium), C (Low) - different control levels |
| 4.6 | **Slow-Moving Stock** | Identification, analysis, clearance strategies |
| 4.7 | **Non-Moving/Dead Stock** | Definition, reporting, disposal recommendations |
| 4.8 | **Expiring Stock Alerts** | Alert configuration, notification recipients, action workflow |
| 4.9 | **Stock Valuation** | FIFO, Weighted Average, inventory valuation reports |
| 4.10 | **Inventory Dashboard** | Key metrics visualization, drill-down capabilities |
| 4.11 | **Exception Management** | Stockouts, overstock, negative stock alerts |
| 4.12 | **Exercise: Analyze Stock Status** | Review ABC classification, identify slow movers, set reorder points |

---

### MODULE 5: Physical Inventory (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Physical Inventory Overview** | Counting actual stock vs system records |
| 5.2 | **Cycle Counting** | Regular partial counts, frequency by ABC class, continuous verification |
| 5.3 | **Setting Up Cycle Counts** | Count schedules, location selection, counter assignment |
| 5.4 | **Annual Stock Count** | Full inventory count preparation, planning, execution |
| 5.5 | **Count Sheet Preparation** | System-generated count sheets, blank count sheets, sequencing |
| 5.6 | **Physical Counting Process** | Best practices, team structure, counting techniques, blind counts |
| 5.7 | **Count Entry in System** | Entering physical counts, counting by lot/serial, multi-user entry |
| 5.8 | **Variance Analysis** | System vs Physical comparison, tolerance levels, variance reasons |
| 5.9 | **Stock Adjustments** | Creating adjustments, approval requirements, posting |
| 5.10 | **Adjustment Approval Workflow** | Supervisor review, finance approval for high value, reason documentation |
| 5.11 | **Inventory Accuracy Measurement** | Accuracy formula: (1 - |Variance|/Total) x 100, target 99%+ |
| 5.12 | **Exercise: Conduct Physical Count** | Perform cycle count, enter counts, analyze variances, create adjustments |

---

### MODULE 6: Barcode Operations (14 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 6.1 | **Barcode System Overview** | Benefits: Speed, Accuracy, Real-time, Reduced errors |
| 6.2 | **Barcode Hardware** | Scanner types: Handheld, Fixed, Mobile computers, specifications |
| 6.3 | **Barcode Standards** | EAN-13, Code 128, QR Codes, internal coding structure |
| 6.4 | **Barcode Label Format** | Information encoded: Product code, Batch/Lot, Expiry, Serial |
| 6.5 | **Scanning GRN** | Step-by-step: Scan PO → Scan product → Enter/Confirm qty → Confirm receipt |
| 6.6 | **Putaway with Barcode** | Scan location barcode, scan product, confirm placement |
| 6.7 | **Picking with Barcode** | Scan picking order, scan location, scan product, confirm qty |
| 6.8 | **Internal Transfer Scanning** | Scan source location, product, destination, confirm |
| 6.9 | **Cycle Counting with Barcode** | Scan location, scan product, enter count, auto-compare |
| 6.10 | **Stock Inquiry by Scanning** | Scan product to see details: Qty, Location, Expiry |
| 6.11 | **Mobile Device Interface** | Handheld terminal screens, buttons, navigation |
| 6.12 | **Barcode Troubleshooting** | Unreadable labels, wrong scans, system errors, solutions |
| 6.13 | **Maintenance and Care** | Scanner maintenance, battery management, cleaning |
| 6.14 | **Exercise: Complete Barcode Operations** | Perform full workflow using barcode scanners |

---

## 7. TRAINING DECK 6: MANUFACTURING TRAINING

**Total Slides:** 60  
**Target Audience:** Production Team, Production Managers, Planning Team, Warehouse  
**Duration:** 1 Day (8 hours including production simulation)

---

### MODULE 1: Manufacturing Overview (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Manufacturing Module** | Title slide, Smart Distribution manufacturing context |
| 1.2 | **Smart Distribution Manufacturing** | Products: SmartCare Wet Wipes, Ermani Air Fresheners, production volume |
| 1.3 | **Manufacturing Process Overview** | Diagram: Planning → Material Issue → Production → Quality → Finished Goods |
| 1.4 | **Bill of Materials (BoM) Concept** | Definition, components, multi-level BoMs |
| 1.5 | **Work Centers** | Production areas: Mixing, Filling, Packing, Quality Lab |
| 1.6 | **Integration with Other Modules** | Inventory (materials/FG), Purchase (raw materials), Sales (demand), Accounting (costs) |
| 1.7 | **Manufacturing KPIs** | Efficiency, Yield, Quality rate, OEE (Overall Equipment Effectiveness) |
| 1.8 | **Learning Objectives** | Manage BoMs, Create MOs, Track production, Complete work orders, Report production |

---

### MODULE 2: Bill of Materials (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **BoM Overview** | What is BoM, importance, accuracy requirements |
| 2.2 | **Creating a New BoM** | Navigation: Manufacturing → BoMs → Create → Select Product → Add Components |
| 2.3 | **BoM Types** | Manufacturing BoM, Kit BoM, Phantom BoM, Subcontracting BoM |
| 2.4 | **Adding Components** | Raw materials, quantities, units of measure, waste percentage |
| 2.5 | **By-Products** | Defining by-products, allocation methods, accounting |
| 2.6 | **Multi-Level BoMs** | Sub-assemblies, nested BoMs, explosion view |
| 2.7 | **BoM Versions** | Version control, effective dates, revision history |
| 2.8 | **BoM Cost Roll-Up** | Calculating standard cost from components, labor, overhead |
| 2.9 | **BoM Reports** | Component requirements, where-used report, cost analysis |
| 2.10 | **Engineering Changes** | Change control, approval workflow, impact analysis |
| 2.11 | **BoM Maintenance** | Regular review, updating for formula changes, audit |
| 2.12 | **Exercise: Create BoM** | Create BoM for SmartCare Wet Wipes with all components |

---

### MODULE 3: Manufacturing Orders (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Manufacturing Order Overview** | Production request, authorization, tracking document |
| 3.2 | **Creating Manufacturing Orders** | Navigation: Manufacturing → Manufacturing Orders → Create → Select BoM → Quantity |
| 3.3 | **MO from Sales Orders** | Make-to-order production, demand linking, priority |
| 3.4 | **MO from Planning (MPS)** | Make-to-stock, forecast-based, reorder point trigger |
| 3.5 | **Planning and Scheduling** | Production scheduling, capacity planning, sequence optimization |
| 3.6 | **Material Availability Check** | Checking component stock, shortage identification, procurement |
| 3.7 | **MO Approval Process** | Production manager approval, material reservation |
| 3.8 | **Starting Production** | Material allocation, work order creation, status change to "In Progress" |
| 3.9 | **MO Status Tracking** | Draft, Confirmed, In Progress, Done, Cancelled |
| 3.10 | **MO Modifications** | Quantity changes, component substitutions, cancellation |
| 3.11 | **MO Reporting** | Workload view, priority list, bottleneck identification |
| 3.12 | **Exercise: Create and Plan MO** | Create MO for 1000 units, check materials, approve, start production |

---

### MODULE 4: Work Orders (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Work Order Overview** | Individual operation tasks within manufacturing order |
| 4.2 | **Work Order Creation** | Auto-creation from MO, work center assignment, duration estimation |
| 4.3 | **Operation Sequencing** | Step order, dependencies, parallel operations |
| 4.4 | **Work Center Loading** | Capacity check, queue management, load balancing |
| 4.5 | **Time Tracking** | Setup time, run time, actual vs planned time tracking |
| 4.6 | **Material Consumption** | Issuing materials to work order, consumption posting, backflushing |
| 4.7 | **Quality Checks** | In-process quality, inspection points, pass/fail recording |
| 4.8 | **Work Order Completion** | Finishing operation, output recording, next operation trigger |
| 4.9 | **Shop Floor Interface** | Tablet/computer interface for operators, simple buttons |
| 4.10 | **Production Issues** | Reporting breakdowns, material shortages, quality issues |
| 4.11 | **Work Order Reporting** | Pending work orders, work center status, efficiency metrics |
| 4.12 | **Exercise: Process Work Orders** | Start work order, record time, consume materials, complete operation |

---

### MODULE 5: Finished Goods (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Production Completion Process** | From last operation to finished goods inventory |
| 5.2 | **Quality Inspection** | Final QC, batch testing, release for sale, quarantine hold |
| 5.3 | **Receiving Finished Goods** | Production to inventory transfer, location assignment, batch creation |
| 5.4 | **Production Cost Calculation** | Material cost + Labor cost + Overhead = Total production cost |
| 5.5 | **Actual vs Standard Cost** | Variance analysis, price variance, quantity variance |
| 5.6 | **By-Product Handling** | Recording by-products, cost allocation, inventory update |
| 5.7 | **Scrap and Waste Recording** | Normal vs abnormal waste, scrap reasons, accounting |
| 5.8 | **Production Posting** | Completing MO, accounting entries, inventory update |
| 5.9 | **Co-Product Management** | Multiple main products from single production, cost splitting |
| 5.10 | **Exercise: Complete Production Cycle** | Finish work order, QC, receive FG, review costs |

---

### MODULE 6: Manufacturing Reports (6 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 6.1 | **Production Analysis Report** | Quantity produced, planned vs actual, trend analysis |
| 6.2 | **Material Consumption Report** | Actual vs standard consumption, variance analysis, usage trends |
| 6.3 | **Production Cost Analysis** | Cost breakdown, variance analysis, trend by product |
| 6.4 | **Work Center Efficiency** | Utilization, performance, availability, OEE calculation |
| 6.5 | **Production Planning Reports** | Capacity planning, workload forecast, bottleneck analysis |
| 6.6 | **Exercise: Generate and Analyze Reports** | Generate reports, identify improvement opportunities |

---

## 8. TRAINING DECK 7: ACCOUNTING TRAINING

**Total Slides:** 70  
**Target Audience:** Finance Team, Accountants, Management, Department Heads  
**Duration:** 1.5 Days (12 hours including hands-on exercises)

---

### MODULE 1: Accounting Overview (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Accounting Module** | Title slide, finance transformation with ERP |
| 1.2 | **Chart of Accounts** | Bangladesh-compliant COA structure, account codes, hierarchy |
| 1.3 | **Accounting Periods** | Fiscal year setup, period closing, year-end procedures |
| 1.4 | **Bangladesh Accounting Standards** | BAS compliance, BAS 2 (Inventories), BAS 16 (PPE), etc. |
| 1.5 | **Double Entry System** | Debits and Credits, accounting equation, journal entries |
| 1.6 | **Integration with Operations** | Automatic entries from Sales, Purchase, Inventory, Payroll |
| 1.7 | **Multi-Currency Accounting** | BDT (Base), USD, EUR, CNY, exchange rate handling |
| 1.8 | **Learning Objectives** | Manage invoicing, Process payments, Reconcile banks, Handle taxes, Generate reports |

---

### MODULE 2: Customer Invoicing (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Customer Invoicing Overview** | Invoice creation triggers, timing, types |
| 2.2 | **Creating Invoices from Deliveries** | Auto-generation, consolidated invoicing, delivery-based invoicing |
| 2.3 | **Creating Manual Invoices** | Direct invoice creation, debit notes, advance invoices |
| 2.4 | **Invoice Lines and Details** | Products, quantities, prices, discounts, taxes, descriptions |
| 2.5 | **Invoice Validation** | Review process, automatic validations, approval requirements |
| 2.6 | **Invoice Printing and Sending** | Print formats, email templates, PDF generation, tracking |
| 2.7 | **Credit Notes** | When to issue, return processing, discount adjustments |
| 2.8 | **Debit Notes** | Additional charges, price corrections, penalty charges |
| 2.9 | **Invoice Analysis** | Aging report, customer balances, collection tracking |
| 2.10 | **Write-offs and Adjustments** | Bad debt provision, write-off approval, accounting |
| 2.11 | **Invoice Registers** | Monthly invoice summary, VAT register, audit trail |
| 2.12 | **Exercise: Process Customer Invoices** | Create invoice, validate, print, issue credit note |

---

### MODULE 3: Vendor Bills (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Vendor Bills Overview** | Recording supplier invoices, verification, liability recognition |
| 3.2 | **Creating Vendor Bills from PO** | Auto-population from PO/Receipt, matching process |
| 3.3 | **Creating Manual Vendor Bills** | Direct entry for non-PO expenses, recurring bills |
| 3.4 | **Bill Verification** | Checking details, tax verification, approval workflow |
| 3.5 | **Three-Way Matching** | PO vs Receipt vs Bill, tolerance settings, exception handling |
| 3.6 | **Debit Notes to Vendors** | Purchase returns, price adjustments, claim processing |
| 3.7 | **Withholding Tax (AIT)** | 5% AIT deduction, TDS certificates, monthly return |
| 3.8 | **Vendor Bill Analysis** | Aging report, due date tracking, cash flow planning |
| 3.9 | **Expense Recognition** | Prepayments, accruals, expense allocation |
| 3.10 | **Exercise: Process Vendor Bills** | Create bill, perform three-way match, handle AIT |

---

### MODULE 4: Payments (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Payment Process Overview** | Customer receipts and vendor payments |
| 4.2 | **Customer Receipts** | Recording payments: Cash, Check, Bank Transfer, Mobile Banking |
| 4.3 | **Check Receipts** | Check details, deposit slip, clearance tracking |
| 4.4 | **Bank Transfer Receipts** | RTGS, BEFTN, NPSB reference matching |
| 4.5 | **Mobile Banking Receipts** | bKash, Nagad, Rocket integration, reference verification |
| 4.6 | **Vendor Payments** | Payment selection, payment batching, priority |
| 4.7 | **Check Printing** | Check format setup, printing process, signature management |
| 4.8 | **Bank Transfer Payments** | Payment advice generation, online banking, bulk payments |
| 4.9 | **Payment Approvals** | Authority matrix, dual approval for high amounts |
| 4.10 | **Partial Payments** | Handling partial receipts/payments, balance tracking |
| 4.11 | **Advance Payments** | Recording advances, adjustment against bills |
| 4.12 | **Exercise: Process Payments** | Record customer payment, process vendor payment, print check |

---

### MODULE 5: Bank Reconciliation (12 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Bank Reconciliation Overview** | Matching bank statements with system records |
| 5.2 | **Importing Bank Statements** | CSV/Excel import, format mapping, auto-import setup |
| 5.3 | **Statement Lines Review** | Import review, date range, opening/closing balance check |
| 5.4 | **Matching Transactions** | Auto-matching rules, confidence levels, manual matching |
| 5.5 | **Reconciliation Process** | Selecting lines, confirming matches, batch reconciliation |
| 5.6 | **Handling Unmatched Items** | New transactions, timing differences, errors |
| 5.7 | **Creating Missing Entries** | Direct entry from reconciliation, auto-population |
| 5.8 | **Unreconciled Items** | Outstanding checks, deposits in transit, investigation |
| 5.9 | **Multi-Currency Reconciliation** | Foreign currency accounts, exchange differences |
| 5.10 | **Reconciliation Reports** | Reconciliation statement, difference analysis |
| 5.11 | **Month-End Closing** | Final reconciliation, cutoff procedures, adjustments |
| 5.12 | **Exercise: Complete Bank Reconciliation** | Import statement, match transactions, reconcile account |

---

### MODULE 6: VAT and Tax (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 6.1 | **Bangladesh VAT Structure** | Standard rate 15%, reduced rates, exempt supplies |
| 6.2 | **Input VAT (Purchase)** | Recording input VAT, VAT on imports, adjustment mechanism |
| 6.3 | **Output VAT (Sales)** | Charging VAT, VAT invoice requirements, credit notes |
| 6.4 | **VAT Calculation** | Monthly VAT liability: Output - Input = Payable/Adjustable |
| 6.5 | **Mushak Forms Overview** | Mushak 6.3 (Invoices), 6.6 (Purchase), 6.10 (Return) |
| 6.6 | **VAT Payment** | Payment process, challan generation, due dates |
| 6.7 | **VAT Returns Filing** | Monthly return preparation, submission process, compliance |
| 6.8 | **AIT (Advance Income Tax)** | 5% on imports, 3% on local supplies, adjustment |
| 6.9 | **Tax Reports** | VAT register, AIT register, reconciliation reports |
| 6.10 | **Exercise: Process VAT Transactions** | Record VAT invoice, calculate liability, prepare return data |

---

### MODULE 7: Financial Reports (6 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 7.1 | **Trial Balance** | Account balances, debit/credit equality, review |
| 7.2 | **Profit & Loss Statement** | Revenue, expenses, gross profit, net profit, period comparison |
| 7.3 | **Balance Sheet** | Assets, liabilities, equity, financial position |
| 7.4 | **Cash Flow Statement** | Operating, investing, financing activities |
| 7.5 | **Custom Reports** | Report builder, dimensions, analytical accounts |
| 7.6 | **Exercise: Generate Financial Reports** | Generate TB, P&L, BS, analyze results |

---

## 9. TRAINING DECK 8: HR TRAINING

**Total Slides:** 40  
**Target Audience:** HR Team, Department Heads, Employees  
**Duration:** Half Day (4 hours including self-service practice)

---

### MODULE 1: HR Overview (5 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to HR Module** | Title slide, HR digital transformation |
| 1.2 | **HR Module Features** | Employee management, Attendance, Leave, Payroll, Recruitment |
| 1.3 | **Employee Lifecycle** | Hire → Onboard → Manage → Develop → Exit |
| 1.4 | **Integration with Other Modules** | Payroll, Accounting, Project (timesheets), Attendance devices |
| 1.5 | **Learning Objectives** | Manage employees, Track attendance, Handle leave, Process payroll |

---

### MODULE 2: Employee Management (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Employee Management Overview** | Employee master data, importance, privacy |
| 2.2 | **Adding New Employees** | Navigation: Employees → Create → Personal info → Job info → Salary info |
| 2.3 | **Personal Information** | Name, address, contact, emergency contact, photo |
| 2.4 | **Job Information** | Department, position, manager, job type, joining date |
| 2.5 | **Employee Contracts** | Contract creation, terms, salary structure, benefits |
| 2.6 | **Departments and Positions** | Organization structure, hierarchy, reporting lines |
| 2.7 | **Employee Documents** | ID cards, certificates, contracts, visa/passport (expiry alerts) |
| 2.8 | **Employee Self-Service** | Profile update, password change, document access |
| 2.9 | **Employee Separation** | Resignation process, clearance, final settlement |
| 2.10 | **Exercise: Create Employee Record** | Complete employee creation with all details |

---

### MODULE 3: Attendance (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Attendance Management Overview** | Tracking working hours, compliance, payroll link |
| 3.2 | **Attendance Recording Methods** | Manual entry, biometric integration, mobile app, web check-in |
| 3.3 | **Biometric Integration** | Device connectivity, real-time sync, offline handling |
| 3.4 | **Attendance Sheets** | Daily view, monthly view, calendar view |
| 3.5 | **Attendance Policies** | Working hours, grace period, overtime rules, shift patterns |
| 3.6 | **Late Comings and Early Departures** | Tracking, warnings, deductions, reports |
| 3.7 | **Overtime Management** | OT calculation, approval, payroll integration |
| 3.8 | **Attendance Corrections** | Missed punch, wrong punch, approval workflow |
| 3.9 | **Attendance Reports** | Monthly summary, individual reports, exceptions |
| 3.10 | **Exercise: Process Attendance** | Review attendance, handle exceptions, generate report |

---

### MODULE 4: Leave Management (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Leave Management Overview** | Leave types, entitlements, accruals |
| 4.2 | **Leave Types** | Annual, Casual, Sick, Maternity, Paternity, Unpaid, Special |
| 4.3 | **Leave Allocation** | Annual allocation, accrual rules, pro-rata calculation |
| 4.4 | **Leave Application (Employee)** | Self-service application, date selection, reason, attachment |
| 4.5 | **Leave Approval Workflow** | Manager approval, HR approval, notification |
| 4.6 | **Leave Calendar** | Team calendar, department calendar, conflict check |
| 4.7 | **Leave Balance** | Real-time balance, encashment, carry forward, lapse |
| 4.8 | **Compensatory Leave** | Holiday working, comp-off accrual, utilization |
| 4.9 | **Leave Reports** | Leave register, balance report, utilization analysis |
| 4.10 | **Exercise: Complete Leave Cycle** | Apply for leave, approve, check balance, report |

---

### MODULE 5: Payroll (5 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 5.1 | **Payroll Overview** | Monthly payroll process, components, compliance |
| 5.2 | **Salary Components** | Basic, House Rent, Medical, Conveyance, Other allowances |
| 5.3 | **Deductions** | Tax (AIT), Provident Fund, Loan, Advances, Other |
| 5.4 | **Payslip Generation** | Batch processing, validation, approval, distribution |
| 5.5 | **Payslip Printing and Distribution** | Print formats, email payslips, employee portal access |

---

## 10. TRAINING DECK 9: MOBILE SALES APP TRAINING

**Total Slides:** 30  
**Target Audience:** Field Sales Team, Sales Supervisors  
**Duration:** Half Day (4 hours including field simulation)

---

### MODULE 1: App Introduction (5 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Mobile Sales App** | Title slide, app purpose for field sales |
| 1.2 | **App Features Overview** | Route planning, Customer visits, Order taking, Photo capture, GPS tracking |
| 1.3 | **Device Requirements** | Android version, storage, camera, GPS specifications |
| 1.4 | **Installation and Setup** | Download from Play Store, initial configuration, permissions |
| 1.5 | **Login and User Setup** | Credentials, profile setup, territory assignment |

---

### MODULE 2: Daily Operations (15 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Daily Operations Overview** | Typical day workflow for sales representative |
| 2.2 | **Route Planning** | Assigned route view, customer sequence, optimization |
| 2.3 | **Starting the Day** | Check-in, sync data, review targets, check inventory |
| 2.4 | **Customer Visit - Check-in** | GPS check-in, visit start time, customer verification |
| 2.5 | **Customer Visit - Profile View** | Customer details, credit limit, outstanding, order history |
| 2.6 | **Taking Orders - Product Selection** | Catalog view, search, barcode scan, price display |
| 2.7 | **Taking Orders - Quantity and Discount** | Quantity entry, discount request, promotion application |
| 2.8 | **Taking Orders - Order Summary** | Review order, total value, credit check, submit |
| 2.9 | **Photo Capture** | Store photo, display photo, product photo, signature capture |
| 2.10 | **Collection Entry** | Recording payments, payment mode, reference number |
| 2.11 | **No-Sale Visit** | Recording reasons: Closed, No requirement, competitor, etc. |
| 2.12 | **Customer Visit - Check-out** | GPS check-out, visit duration, next visit schedule |
| 2.13 | **Offline Mode** | Working without internet, queue actions, auto-sync when connected |
| 2.14 | **End of Day** | Check-out, sync all data, review day's performance |
| 2.15 | **Exercise: Simulate Daily Route** | Complete check-in, visits, orders, check-out in test mode |

---

### MODULE 3: Sync and Reports (10 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Data Synchronization** | What syncs: Orders, Payments, Visits, Photos, Master data |
| 3.2 | **Manual Sync** | Pull to refresh, sync button, checking sync status |
| 3.3 | **Auto-Sync Settings** | Real-time vs scheduled, battery optimization |
| 3.4 | **Viewing Visit History** | Past visits, orders, payments, notes by customer |
| 3.5 | **Sales Performance Dashboard** | Today's sales, MTD, target achievement, comparison |
| 3.6 | **Customer-wise Performance** | Sales by customer, growth, collection status |
| 3.7 | **Product-wise Performance** | Top products, category performance, focus products |
| 3.8 | **Sync Troubleshooting** | Sync failures, conflict resolution, manual upload |
| 3.9 | **App Maintenance** | Cache clearing, update installation, logout/login |
| 3.10 | **Exercise: Review Reports and Sync** | Check sync status, view reports, resolve issues |

---

## 11. TRAINING DECK 10: REPORTING TRAINING

**Total Slides:** 30  
**Target Audience:** All Users, Department Heads, Management  
**Duration:** Half Day (4 hours including report building practice)

---

### MODULE 1: Report Basics (6 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 1.1 | **Welcome to Reporting Module** | Title slide, reporting capabilities overview |
| 1.2 | **Report Types in ERP** | List views, Pivot tables, Graphs/Charts, PDF reports, Excel exports |
| 1.3 | **Accessing Reports** | Menu navigation, favorites, bookmarks, dashboard widgets |
| 1.4 | **Date Ranges** | Predefined ranges (Today, This Week, This Month), Custom dates, Relative dates |
| 1.5 | **Saving and Sharing Reports** | Save filters, share with team, scheduled reports |
| 1.6 | **Report Export Options** | Excel, PDF, CSV, Print, Email |

---

### MODULE 2: Using Filters (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 2.1 | **Filters Overview** | Narrowing down data to relevant records |
| 2.2 | **Simple Filters** | Single field filters, search box, quick filters |
| 2.3 | **Filter Operators** | Equals, Contains, Starts with, Greater than, Between, etc. |
| 2.4 | **Multiple Filters** | AND logic, combining conditions, filter stack |
| 2.5 | **Advanced Filters** | OR logic, complex conditions, nested filters |
| 2.6 | **Custom Filters** | Creating custom filter combinations, naming, saving |
| 2.7 | **Preset Filters** | Using system presets, modifying, saving as new |
| 2.8 | **Exercise: Apply Complex Filters** | Filter sales by customer, date range, product category, amount |

---

### MODULE 3: Group By and Analysis (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 3.1 | **Group By Overview** | Aggregating data by categories |
| 3.2 | **Grouping Data** | Single-level grouping: By Customer, By Product, By Month |
| 3.3 | **Multi-Level Grouping** | Nested groups: By Country → By Customer → By Product |
| 3.4 | **Pivot Tables** | Row fields, Column fields, Measures, Drag-and-drop |
| 3.5 | **Measures and Aggregations** | Sum, Count, Average, Minimum, Maximum, Standard Deviation |
| 3.6 | **Graphs and Charts** | Bar charts, Line charts, Pie charts, Selection criteria |
| 3.7 | **Exporting Analysis** | Export pivot to Excel, chart images, data tables |
| 3.8 | **Exercise: Create Pivot Analysis** | Create pivot report showing sales by region and product category |

---

### MODULE 4: Dashboards (8 slides)

| Slide | Title | Content Description |
|-------|-------|---------------------|
| 4.1 | **Dashboards Overview** | Visual overview of key metrics, real-time updates |
| 4.2 | **Executive Dashboard** | High-level KPIs: Revenue, Orders, Cash position, Inventory value |
| 4.3 | **Sales Dashboard** | Orders today, Monthly target, Top customers, Pipeline |
| 4.4 | **Purchase Dashboard** | Open POs, Pending receipts, Vendor performance, Spend analysis |
| 4.5 | **Inventory Dashboard** | Stock levels, Reorder alerts, Slow movers, Inventory value |
| 4.6 | **Customizing Dashboards** | Adding widgets, arranging layout, resizing, setting refresh |
| 4.7 | **KPI Monitoring** | Setting targets, traffic lights, trend indicators |
| 4.8 | **Exercise: Build Personal Dashboard** | Create dashboard with relevant widgets for your role |

---

## 12. TRAINING SESSION PLANS

### 12.1 Session Plan Summary

| # | Training Deck | Duration | Target Audience | Priority | Prerequisites |
|---|---------------|----------|-----------------|----------|---------------|
| 1 | Sales Training | 1 Day | Sales Team (20 users) | High | Basic computer skills |
| 2 | Purchase Training | 1 Day | Procurement (5 users) | High | Basic computer skills |
| 3 | LC Management | 1.5 Days | Import Dept (4 users) | Critical | Purchase module knowledge |
| 4 | Landing Cost | 0.5 Day | Import/Finance (6 users) | Critical | LC Management knowledge |
| 5 | Inventory | 1 Day | Warehouse (15 users) | High | Basic computer skills |
| 6 | Manufacturing | 1 Day | Production (10 users) | High | Inventory knowledge |
| 7 | Accounting | 1.5 Days | Finance (8 users) | Critical | Basic ERP navigation |
| 8 | HR | 0.5 Day | HR (5 users) | Medium | Basic computer skills |
| 9 | Mobile Sales App | 0.5 Day | Field Sales (12 users) | High | Sales module knowledge |
| 10 | Reporting | 0.5 Day | All Users (70 users) | Medium | Module-specific knowledge |

**Total Training Hours:** 10 Days × 8 hours = 80 hours of instructor-led training

---

### 12.2 Detailed Session Plans

#### TRAIN-001-S1: Sales Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S1 |
| **Duration** | 8 hours (1 Day) |
| **Timing** | 9:00 AM - 5:00 PM (with breaks) |
| **Target Audience** | Sales Representatives, Sales Managers, Customer Service Staff |
| **Max Participants** | 15 per batch |
| **Prerequisites** | Basic computer literacy, Understanding of sales processes |

**Learning Objectives:**
By the end of this session, participants will be able to:
1. Create and manage customer master data with proper categorization
2. Create quotations and convert them to sales orders
3. Process sales orders with credit limit verification
4. Manage deliveries and handle returns
5. Create invoices and record customer payments
6. Generate sales performance reports

**Session Agenda:**

| Time | Activity | Duration | Method |
|------|----------|----------|--------|
| 09:00 - 09:30 | Welcome, Introduction, System Overview | 30 min | Presentation |
| 09:30 - 10:30 | Customer Management (Theory + Demo) | 60 min | Lecture + Demo |
| 10:30 - 10:45 | Tea Break | 15 min | - |
| 10:45 - 11:45 | Quotations and Sales Orders (Theory + Demo) | 60 min | Lecture + Demo |
| 11:45 - 12:30 | Hands-on: Create Customers and Quotations | 45 min | Practice |
| 12:30 - 13:30 | Lunch Break | 60 min | - |
| 13:30 - 14:30 | Deliveries and Invoicing (Theory + Demo) | 60 min | Lecture + Demo |
| 14:30 - 15:15 | Hands-on: Process Orders and Deliveries | 45 min | Practice |
| 15:15 - 15:30 | Tea Break | 15 min | - |
| 15:30 - 16:15 | Payments and Reports (Theory + Demo) | 45 min | Lecture + Demo |
| 16:15 - 16:45 | End-to-End Practice Exercise | 30 min | Practice |
| 16:45 - 17:00 | Q&A, Wrap-up, Feedback | 15 min | Discussion |

**Materials Needed:**
- Projector and screen
- Training laptops (1 per participant) with training environment access
- Training manual (printed or digital)
- Exercise worksheets
- Sample data sheets
- Whiteboard and markers
- Name cards for participants

**Evaluation Method:**
- Pre-training assessment (10 minutes): Basic ERP knowledge
- Hands-on exercise completion checklist
- Post-training quiz (20 questions, pass mark 70%)
- Practical demonstration of end-to-end sales process

**Success Criteria:**
- 90% of participants pass post-training quiz
- 100% complete hands-on exercises
- All participants can independently create a sales order

---

#### TRAIN-001-S2: Purchase Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S2 |
| **Duration** | 8 hours (1 Day) |
| **Timing** | 9:00 AM - 5:00 PM |
| **Target Audience** | Procurement Officers, Purchase Managers |
| **Max Participants** | 10 per batch |
| **Prerequisites** | Basic computer literacy, Understanding of procurement processes |

**Learning Objectives:**
1. Create and manage vendor master data
2. Create RFQs and convert to Purchase Orders
3. Process goods receipts with quality checks
4. Handle vendor bills and payments
5. Generate purchase analysis reports

**Session Agenda:**

| Time | Activity | Duration | Method |
|------|----------|----------|--------|
| 09:00 - 09:30 | Introduction and Purchase Process Overview | 30 min | Presentation |
| 09:30 - 10:30 | Vendor Management | 60 min | Lecture + Demo |
| 10:30 - 10:45 | Tea Break | 15 min | - |
| 10:45 - 12:00 | RFQ and Purchase Order Creation | 75 min | Lecture + Demo |
| 12:00 - 12:30 | Hands-on: Create Vendors and RFQs | 30 min | Practice |
| 12:30 - 13:30 | Lunch Break | 60 min | - |
| 13:30 - 14:30 | Goods Receipt Process | 60 min | Lecture + Demo |
| 14:30 - 15:00 | Hands-on: Process Goods Receipt | 30 min | Practice |
| 15:00 - 15:15 | Tea Break | 15 min | - |
| 15:15 - 16:00 | Vendor Bills and Payments | 45 min | Lecture + Demo |
| 16:00 - 16:30 | Purchase Reports | 30 min | Lecture + Demo |
| 16:30 - 16:50 | End-to-End Exercise | 20 min | Practice |
| 16:50 - 17:00 | Q&A and Wrap-up | 10 min | Discussion |

---

#### TRAIN-001-S3: LC Management Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S3 |
| **Duration** | 12 hours (1.5 Days) |
| **Timing** | Day 1: 9:00 AM - 5:00 PM, Day 2: 9:00 AM - 1:00 PM |
| **Target Audience** | Import Department Staff, Commercial Managers |
| **Max Participants** | 8 per batch |
| **Prerequisites** | Purchase module training, Understanding of international trade |

**Learning Objectives:**
1. Understand LC types and Bangladesh regulations
2. Create LCs from Purchase Orders with complete accuracy
3. Process LC amendments correctly
4. Manage document upload and verification
5. Complete LC settlement process
6. Generate LC status and cost reports

**Session Agenda - Day 1:**

| Time | Activity | Duration |
|------|----------|----------|
| 09:00 - 10:00 | LC Basics and Bangladesh Regulations | 60 min |
| 10:00 - 10:15 | Tea Break | 15 min |
| 10:15 - 12:00 | LC Creation Process (Detailed) | 105 min |
| 12:00 - 13:00 | Lunch Break | 60 min |
| 13:00 - 14:00 | Hands-on: Create Complete LC | 60 min |
| 14:00 - 14:15 | Tea Break | 15 min |
| 14:15 - 15:15 | LC Amendments | 60 min |
| 15:15 - 16:15 | Document Management | 60 min |
| 16:15 - 17:00 | Hands-on: Document Upload and Verification | 45 min |

**Session Agenda - Day 2:**

| Time | Activity | Duration |
|------|----------|----------|
| 09:00 - 10:30 | LC Settlement Process | 90 min |
| 10:30 - 10:45 | Tea Break | 15 min |
| 10:45 - 11:45 | LC Reports and Analysis | 60 min |
| 11:45 - 12:45 | Case Studies and Scenarios | 60 min |
| 12:45 - 13:00 | Q&A and Assessment | 15 min |

---

#### TRAIN-001-S4: Landing Cost Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S4 |
| **Duration** | 4 hours (Half Day) |
| **Timing** | 9:00 AM - 1:00 PM |
| **Target Audience** | Import Department, Finance Team |
| **Max Participants** | 12 per batch |
| **Prerequisites** | LC Management training |

**Learning Objectives:**
1. Understand landing cost components
2. Calculate Bangladesh customs duties accurately
3. Apply additional cost factors
4. Allocate costs across multiple products
5. Verify landing cost accuracy

---

#### TRAIN-001-S5: Inventory Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S5 |
| **Duration** | 8 hours (1 Day) |
| **Timing** | 9:00 AM - 5:00 PM |
| **Target Audience** | Warehouse Staff, Inventory Managers |
| **Max Participants** | 15 per batch |
| **Prerequisites** | Basic computer literacy |

**Learning Objectives:**
1. Understand warehouse structure and locations
2. Process goods receipts with batch/serial tracking
3. Execute various stock movements
4. Monitor inventory levels and reorder points
5. Conduct physical inventory counts
6. Use barcode scanners for operations

---

#### TRAIN-001-S6: Manufacturing Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S6 |
| **Duration** | 8 hours (1 Day) |
| **Timing** | 9:00 AM - 5:00 PM |
| **Target Audience** | Production Staff, Production Planners |
| **Max Participants** | 12 per batch |
| **Prerequisites** | Inventory module training |

**Learning Objectives:**
1. Create and manage Bills of Materials
2. Plan and create Manufacturing Orders
3. Execute Work Orders with time tracking
4. Complete production and receive finished goods
5. Analyze production costs and efficiency

---

#### TRAIN-001-S7: Accounting Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S7 |
| **Duration** | 12 hours (1.5 Days) |
| **Timing** | Day 1: 9:00 AM - 5:00 PM, Day 2: 9:00 AM - 1:00 PM |
| **Target Audience** | Accountants, Finance Managers |
| **Max Participants** | 10 per batch |
| **Prerequisites** | Understanding of accounting principles |

**Learning Objectives:**
1. Navigate Bangladesh-compliant Chart of Accounts
2. Process customer invoicing and receipts
3. Handle vendor bills and payments
4. Perform bank reconciliations
5. Manage VAT and withholding taxes
6. Generate financial reports

---

#### TRAIN-001-S8: HR Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S8 |
| **Duration** | 4 hours (Half Day) |
| **Timing** | 9:00 AM - 1:00 PM |
| **Target Audience** | HR Team, Department Heads |
| **Max Participants** | 15 per batch |
| **Prerequisites** | Basic computer literacy |

**Learning Objectives:**
1. Manage employee records and contracts
2. Process attendance with biometric integration
3. Handle leave applications and approvals
4. Generate payslips and process payroll

---

#### TRAIN-001-S9: Mobile Sales App Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S9 |
| **Duration** | 4 hours (Half Day) |
| **Timing** | 9:00 AM - 1:00 PM |
| **Target Audience** | Field Sales Representatives |
| **Max Participants** | 12 per batch |
| **Prerequisites** | Sales module training, Android smartphone |

**Learning Objectives:**
1. Install and configure mobile app
2. Execute daily route with check-in/check-out
3. Take orders and capture photos
4. Work in offline mode
5. Sync data and view performance reports

---

#### TRAIN-001-S10: Reporting Training Session Plan

| Attribute | Details |
|-----------|---------|
| **Session Code** | TRAIN-001-S10 |
| **Duration** | 4 hours (Half Day) |
| **Timing** | 2:00 PM - 6:00 PM |
| **Target Audience** | All Users, Department Heads |
| **Max Participants** | 20 per batch |
| **Prerequisites** | Basic module knowledge |

**Learning Objectives:**
1. Access and navigate standard reports
2. Apply filters and advanced search
3. Use grouping and pivot analysis
4. Customize personal dashboards
5. Export and share reports

---

### 12.3 Training Schedule Template

| Week | Day | Session | Participants | Trainer |
|------|-----|---------|--------------|---------|
| Week 1 | Mon | Sales Training - Batch 1 | Sales Team A | Lead Trainer |
| Week 1 | Tue | Sales Training - Batch 2 | Sales Team B | Lead Trainer |
| Week 1 | Wed | Purchase Training | Procurement | Lead Trainer |
| Week 1 | Thu-Fri | LC Management | Import Team | Senior Trainer |
| Week 2 | Mon | Landing Cost | Import/Finance | Senior Trainer |
| Week 2 | Tue-Wed | Inventory Training - Batch 1 | Warehouse A | Lead Trainer |
| Week 2 | Thu | Inventory Training - Batch 2 | Warehouse B | Lead Trainer |
| Week 2 | Fri | Manufacturing Training | Production | Lead Trainer |
| Week 3 | Mon-Tue | Accounting Training | Finance | Senior Trainer |
| Week 3 | Wed | HR Training | HR Team | Lead Trainer |
| Week 3 | Thu | Mobile Sales App - Batch 1 | Field Sales A | Lead Trainer |
| Week 3 | Fri | Mobile Sales App - Batch 2 | Field Sales B | Lead Trainer |
| Week 4 | Mon-Wed | Reporting Training (Dept-wise) | All Users | Lead Trainer |
| Week 4 | Thu-Fri | Refresher and Assessment | As needed | All Trainers |

---

### 12.4 Evaluation and Assessment Framework

| Level | Evaluation Type | Timing | Purpose | Method |
|-------|-----------------|--------|---------|--------|
| Level 1 | Reaction | End of each session | Participant satisfaction | Feedback form (1-5 rating) |
| Level 2 | Learning | End of each session | Knowledge acquisition | Quiz (20 questions, 70% pass) |
| Level 3 | Behavior | 2 weeks post-training | On-the-job application | Supervisor observation |
| Level 4 | Results | 1 month post-training | Business impact | KPI improvement metrics |

**Pass Criteria by Module:**

| Module | Quiz Pass % | Practical Demo | Certification |
|--------|-------------|----------------|---------------|
| Sales | 70% | End-to-end order process | Certified Sales User |
| Purchase | 70% | Complete PO to Payment | Certified Purchase User |
| LC Management | 80% | Case study solution | Certified LC Specialist |
| Landing Cost | 80% | Accurate cost calculation | Certified LC Specialist |
| Inventory | 70% | Receipt + Count + Movement | Certified Inventory User |
| Manufacturing | 75% | Complete production cycle | Certified Manufacturing User |
| Accounting | 80% | Month-end closing tasks | Certified Accounting User |
| HR | 70% | Employee lifecycle | Certified HR User |
| Mobile Sales | 70% | Field simulation | Certified Mobile User |
| Reporting | 70% | Custom report creation | Certified Report User |

---

## 13. APPENDICES

### Appendix A: Training Material Templates

#### A.1 Slide Master Specifications

| Element | Specification |
|---------|--------------|
| **Slide Size** | 16:9 Widescreen |
| **Master Layout** | Smart Distribution branded template |
| **Color Scheme** | Primary: Corporate Blue (#0066CC), Secondary: Green (#00AA44) |
| **Font** | Headings: Arial Bold 32-44pt, Body: Arial 18-24pt |
| **Logo** | Top right corner on all slides except title |
| **Footer** | Document ID (TRAIN-001), Date, Slide number |
| **Background** | White with subtle watermark logo |

#### A.2 Standard Slide Layouts

1. **Title Slide** - Training title, subtitle, presenter, date
2. **Section Header** - Module divider with module name
3. **Content Slide** - Title + bullet points (max 6 per slide)
4. **Two-Column** - Title + two content areas
5. **Image/Chart** - Title + visual element
6. **Exercise Slide** - Instruction box + details
7. **Q&A Slide** - Discussion prompt
8. **Summary Slide** - Key takeaways

### Appendix B: Sample Exercise Scenarios

#### B.1 Sales Exercise Scenario

**Scenario:** Customer Gulshan Supermarket calls for 200 units of SmartCare Wet Wipes (Regular) and 100 units of Ermani Air Freshener (Lavender).

**Tasks:**
1. Check if customer exists (create if not)
2. Verify credit limit availability
3. Create quotation with 3% discount
4. Send quotation to customer email
5. Customer approves - convert to Sales Order
6. Confirm order and check stock availability
7. Create Delivery Order
8. Process picking and complete delivery
9. Create Invoice
10. Record partial payment of BDT 50,000

**Expected Duration:** 30 minutes

#### B.2 LC Exercise Scenario

**Scenario:** Need to import raw materials from Turkey for USD 75,000 CIF value.

**Tasks:**
1. Create LC from existing PO
2. Set expiry date 90 days from today
3. Configure required documents list
4. Submit for approval
5. Process amendment for value increase to USD 80,000
6. Upload sample documents
7. Verify documents against LC terms
8. Calculate exchange rate gain/loss
9. Complete settlement process

**Expected Duration:** 45 minutes

### Appendix C: Quick Reference Cards

#### C.1 Sales Quick Reference (Pocket Card)

```
SALES PROCESS SHORTCUTS
━━━━━━━━━━━━━━━━━━━━━━
New Customer: Sales → Customers → Create
New Quotation: Sales → Quotations → Create
Convert to Order: Open Quote → Confirm
Check Credit: Customer → Accounting tab
Create Delivery: Sales → Delivery Orders → Create
Create Invoice: Delivery → Create Invoice
Record Payment: Invoice → Register Payment

KEY FIELDS TO VERIFY:
□ Customer name and address
□ Product and quantity
□ Price and discount
□ Credit limit availability
□ Delivery date

SUPPORT: help@smartdistributionbd.com
```

#### C.2 LC Quick Reference (Pocket Card)

```
LC PROCESS CHECKLIST
━━━━━━━━━━━━━━━━━━━━
☐ PO value matches LC value (within tolerance)
☐ Expiry date covers shipment + presentation period
☐ Beneficiary details are correct
☐ Required documents list is complete
☐ HS codes are verified with customs
☐ Insurance covers 110% of CIF value
☐ All amendments are documented
☐ Documents verified before submission
☐ Exchange rate recorded at settlement

DUTY CALCULATION ORDER:
CIF → CD → RD → SD → (CIF+CD+RD+SD) × VAT%

EMERGENCY CONTACTS:
Import Manager: ext. 201
Finance Manager: ext. 301
```

### Appendix D: Training Environment Setup

| Component | Specification |
|-----------|--------------|
| **Training Database** | Isolated copy of production (anonymized) |
| **URL** | training.smartdistributionbd.com |
| **User Accounts** | trainee001 - trainee100 (password: Training@2026) |
| **Data Set** | 3 months of sample transactions |
| **Reset Frequency** | Daily at 2:00 AM |
| **Support** | training-support@unisoftsolutions.com |

### Appendix E: Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-04 | Training Team | Initial document creation |

**Document Approval:**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Prepared By | Training Lead | _____________ | _______ |
| Reviewed By | Project Manager | _____________ | _______ |
| Approved By | Client Representative | _____________ | _______ |

---

**Document End**

*This document is part of the Smart Distribution UniERP Ver 19.00 Implementation documentation suite. For queries, contact the Training Team.*
