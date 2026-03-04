# User Requirements Document (URD)
## Smart Distribution (Pvt.) Ltd - Enterprise Resource Planning System

**Document Version:** 1.0  
**Document Date:** December 31, 2025  
**Prepared For:** Smart Distribution (Pvt.) Ltd  
**Project Type:** Custom ERP Development  
**Development Environment:** Solo Full-Stack Development (Linux, VSCode, Local Database)

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Company Overview & Business Context](#company-overview--business-context)
3. [Current Business Challenges](#current-business-challenges)
4. [ERP System Objectives](#erp-system-objectives)
5. [Core Functional Requirements](#core-functional-requirements)
6. [Module-Specific Requirements](#module-specific-requirements)
7. [Technical Requirements](#technical-requirements)
8. [System Integration Requirements](#system-integration-requirements)
9. [Reporting & Analytics Requirements](#reporting--analytics-requirements)
10. [Security & Access Control](#security--access-control)
11. [Data Migration & Implementation](#data-migration--implementation)
12. [Training & Support Requirements](#training--support-requirements)
13. [Timeline & Phased Implementation](#timeline--phased-implementation)
14. [Success Criteria & KPIs](#success-criteria--kpis)
15. [Appendices](#appendices)

---

## 1. Executive Summary

### 1.1 Document Purpose
This User Requirements Document (URD) defines the comprehensive functional and technical requirements for a custom Enterprise Resource Planning (ERP) system for Smart Distribution (Pvt.) Ltd, a leading FMCG import, distribution, and light manufacturing company in Bangladesh.

### 1.2 Project Scope
The ERP system will integrate and automate all core business processes including:
- **Import Management** with Letter of Credit (LC) and Landing Cost calculation
- **Light Manufacturing & Assembly** for SmartCare and Ermani brands
- **Multi-warehouse Inventory Management** across nationwide locations
- **B2B Sales & Distribution** network management
- **B2C E-commerce** integration
- **Financial Management** with multi-currency support
- **Purchase Management** (local and international)
- **Human Resources & Payroll**

### 1.3 Business Impact
The ERP system will enable Smart Distribution to:
- Achieve **95% accuracy** in landing cost calculations
- Reduce **LC processing time by 60%**
- Improve **inventory turnover by 30%**
- Increase **sales team productivity by 40%**
- Enable **real-time financial visibility** across all operations
- Scale operations to handle **50% growth** without additional overhead

### 1.4 Development Context
- **Solo Developer:** Full-stack development on Linux environment
- **IDE:** VSCode with required extensions
- **Database:** Local PostgreSQL/MySQL development server
- **Development Server:** Node.js/Python with HMR (Hot Module Replacement)
- **Build Tool:** Vite or similar modern build system
- **Documentation:** All documents in Markdown format

---

## 2. Company Overview & Business Context

### 2.1 Company Profile
- **Company Name:** Smart Distribution (Pvt.) Ltd
- **Industry:** Fast-Moving Consumer Goods (FMCG)
- **Years in Operation:** 16+ years (since 2004)
- **Core Activities:**
  - Import & Exclusive Distribution
  - Light Manufacturing (SmartCare wet wipes, Ermani air fresheners)
  - Nationwide B2B Distribution
  - Online B2C Sales

### 2.2 Product Portfolio

#### Import & Distribution (190+ SKUs)
- **Baby Care:** Nannys diapers (Cyprus), SmartCare products
- **Adult Care:** Tender (Cyprus), Freshlife (Turkey)
- **Household:** SMART brand (Turkey), Ermani, Freshmaker
- **Food & Beverage:** MOUSSY drinks, Fullo Blasto, Lazzat spices, Basmati rice
- **Medical:** TOP GLOVE surgical gloves (Malaysia)
- **Oral Care:** Formula brand (Indonesia)

#### Manufacturing (In-house)
- **SmartCare Wet Wipes:** Baby and adult care (tube/flip-top packaging)
- **Ermani Air Fresheners:** Multiple fragrances (250ml)

### 2.3 Geographic Sourcing
- **Europe (Cyprus):** Nannys, Tender
- **Turkey:** SMART, Freshlife
- **Malaysia:** TOP GLOVE
- **Indonesia:** Fullo Blasto, Formula
- **Pakistan:** Lazzat, Basmati rice
- **China:** Manufacturing components

### 2.4 Distribution Network
- **Headquarters:** Dhaka, Bangladesh
- **Coverage:** Nationwide (urban and rural)
- **Distribution Model:**
  - Direct B2B to retailers/distributors
  - E-commerce partnerships (Rokomari, Foodpanda, Othoba, etc.)
  - Own e-commerce platform
- **Delivery:** 1-3 days (Dhaka), 2-6 days (outside Dhaka)

### 2.5 Business Model Complexity
Smart Distribution operates a **hybrid business model**:
1. **Import Trading:** Purchase in USD/EUR → Import → Distribute in BDT
2. **Manufacturing:** Raw materials → Assembly → Distribution
3. **Distribution:** Bulk B2B and retail B2C
4. **Multi-currency:** Foreign purchases, local sales
5. **Regulatory:** Import duties, VAT, customs clearance

---

## 3. Current Business Challenges

### 3.1 Import Management Challenges
- **Manual LC Processing:** Time-consuming, error-prone documentation
- **Landing Cost Uncertainty:** Difficulty calculating true product cost including freight, duty, insurance
- **Currency Fluctuation Risk:** Manual tracking of exchange rates
- **Document Management:** Physical LC documents, invoices, shipping documents scattered
- **Bank Coordination:** Multiple manual touchpoints with banks
- **Customs Clearance Delays:** Lack of visibility into customs status

### 3.2 Inventory Management Issues
- **Multiple Warehouses:** No centralized real-time visibility
- **Stock Discrepancies:** Manual counting leading to inaccuracies
- **Expiry Date Tracking:** Baby care/food products require FEFO (First Expiry First Out)
- **Batch/Lot Management:** Limited traceability for quality control
- **Safety Stock:** No automated reorder points
- **Inter-warehouse Transfers:** Manual processes, delays

### 3.3 Manufacturing/Assembly Challenges
- **Bill of Materials (BOM):** Manual tracking of component requirements
- **Production Planning:** No automated scheduling
- **Quality Control:** Paper-based inspection records
- **Raw Material Procurement:** Not integrated with production schedule
- **Work Order Management:** Manual job tracking
- **Cost Calculation:** Difficulty determining accurate per-unit manufacturing cost

### 3.4 Sales & Distribution Challenges
- **B2B Order Management:** Phone/WhatsApp orders, manual entry
- **Credit Management:** Excel-based customer credit tracking
- **Sales Team Coordination:** Limited visibility of field sales activities
- **Distributor Performance:** No automated analytics
- **Pricing Management:** Multiple price lists manually maintained
- **E-commerce Integration:** Manual synchronization with online platforms

### 3.5 Financial Management Issues
- **Multi-currency Accounting:** Manual conversion and tracking
- **GL Reconciliation:** Time-consuming month-end closing
- **Cash Flow Visibility:** Delayed reports
- **Cost Center Tracking:** Limited visibility by product/channel
- **Tax Compliance:** Manual VAT calculation and reporting
- **Payables/Receivables:** Aging analysis done manually

### 3.6 Reporting & Analytics Gaps
- **Delayed Reports:** Monthly reports take 7-10 days to prepare
- **Limited KPIs:** No real-time dashboard
- **Decision-making:** Based on outdated data
- **Profitability Analysis:** By product/customer/channel not available
- **Forecasting:** Demand forecasting done in Excel

---

## 4. ERP System Objectives

### 4.1 Strategic Objectives
1. **Operational Excellence:** Automate 80% of manual processes
2. **Financial Visibility:** Real-time P&L, cash flow, AR/AP visibility
3. **Scalability:** Support 50% revenue growth without proportional cost increase
4. **Compliance:** Ensure 100% regulatory compliance (VAT, customs, labor laws)
5. **Data-Driven Decisions:** Enable management decisions based on real-time data

### 4.2 Tactical Objectives
1. **Import Management:**
   - 95% accuracy in landing cost calculations
   - 60% reduction in LC processing time
   - Automated currency conversion and tracking

2. **Inventory Management:**
   - 99% inventory accuracy
   - 30% reduction in carrying costs
   - Real-time stock visibility across all locations
   - Zero stockouts for A-class items

3. **Manufacturing:**
   - Automated BOM-based material planning
   - 40% reduction in production lead time
   - Real-time production cost tracking

4. **Sales & Distribution:**
   - 40% increase in sales team productivity
   - Automated distributor performance analytics
   - Real-time order tracking for B2B customers

5. **Financial Management:**
   - Month-end closing in 2 days (from current 7-10 days)
   - Real-time financial dashboards
   - Automated VAT compliance reporting

### 4.3 User Experience Objectives
- **Intuitive Interface:** Minimal training required (max 2 days per module)
- **Mobile Accessibility:** Sales team mobile app for order entry
- **Fast Performance:** <2 second response time for 90% of transactions
- **Offline Capability:** Sales app works offline, syncs when online
- **Bangla Language Support:** Key modules available in Bangla

---

## 5. Core Functional Requirements

### 5.1 Multi-Currency Management
**Priority:** CRITICAL

#### Requirements:
1. **Base Currency:** BDT (Bangladeshi Taka)
2. **Foreign Currencies:** USD, EUR, MYR, PKR, CNY
3. **Real-time Exchange Rates:**
   - Integration with Bangladesh Bank exchange rate API
   - Manual override capability for negotiated rates
   - Historical exchange rate tracking
4. **Multi-currency Transactions:**
   - Purchase orders in foreign currency
   - Automatic conversion to BDT at booking
   - Realized/unrealized gain-loss tracking
5. **Financial Reporting:**
   - Reports in both foreign currency and BDT
   - Currency-wise exposure reports
   - Exchange rate variance reports

### 5.2 Multi-Warehouse Management
**Priority:** CRITICAL

#### Warehouse Types:
1. **Main Warehouse** (Dhaka HQ)
2. **Regional Warehouses** (3-5 locations)
3. **Manufacturing Facility** (for SmartCare, Ermani)
4. **3PL Warehouses** (e-commerce partners)

#### Requirements:
1. **Real-time Inventory Tracking:**
   - Stock levels by warehouse, product, batch, lot
   - Bin/location level tracking
   - Real-time sync across all locations

2. **Inter-warehouse Transfers:**
   - Transfer orders with approval workflow
   - In-transit tracking
   - Automated stock adjustment upon receipt

3. **Warehouse Operations:**
   - Goods Receipt Note (GRN)
   - Goods Issue Note (GIN)
   - Stock adjustment with reason codes
   - Physical stock count (cycle counting, full inventory)
   - Barcode scanning support

4. **Storage Management:**
   - Zone-based storage (cold storage, ambient, hazmat)
   - FEFO (First Expiry First Out) for perishables
   - ABC classification for location optimization

### 5.3 Multi-company Consolidation
**Priority:** HIGH

#### Requirements:
1. **Legal Entities:**
   - Smart Distribution (Pvt.) Ltd (main entity)
   - Potential future subsidiaries

2. **Consolidation Features:**
   - Consolidated financial statements
   - Inter-company transactions and eliminations
   - Company-wise profit center reporting

### 5.4 Batch & Lot Tracking
**Priority:** CRITICAL

#### Requirements:
1. **Batch Management:**
   - Unique batch number generation
   - Batch-wise stock tracking
   - Batch expiry date management
   - Batch recall capability

2. **Traceability:**
   - Forward traceability (batch → customer)
   - Backward traceability (product issue → batch → supplier)
   - Complete audit trail

3. **Quality Control:**
   - Batch-wise QC inspection
   - Certificate of Analysis (CoA) attachment
   - Non-conformance tracking

### 5.5 Approval Workflows
**Priority:** HIGH

#### Workflow Types:
1. **Purchase Requisition:** Department Head → Purchase Manager
2. **Purchase Order:** Purchase Manager → Finance (if >BDT 100,000) → Approval
3. **LC Opening:** Purchase Manager → Finance Director → Managing Director
4. **Payment Request:** Accounts → Finance Manager → Managing Director (if >BDT 50,000)
5. **Sales Order (Credit):** Sales Rep → Sales Manager → Credit Manager
6. **Manufacturing Order:** Production Manager → Operations Director
7. **Inter-warehouse Transfer:** Warehouse Manager (from) → Warehouse Manager (to)

#### Workflow Features:
- Configurable approval hierarchy
- Email/SMS notifications
- Mobile approval capability
- Escalation rules (auto-approve if no action in 24 hours)
- Audit trail of all approvals/rejections

---

## 6. Module-Specific Requirements

## 6.1 Letter of Credit (LC) Management Module
**Priority:** CRITICAL

### 6.1.1 LC Types to Support
1. **Import LC:**
   - Sight LC (payment on sight)
   - Usance LC (deferred payment, e.g., 60/90/120 days)
   - At Sight LC
   - Deferred Payment LC
   - Revolving LC
   - Back-to-Back LC

2. **Export LC:** (Future scope, minimal for now)

### 6.1.2 LC Life Cycle Management

#### A. LC Application & Opening
**Requirements:**
1. **LC Request Creation:**
   - Link to Purchase Order(s)
   - Supplier details
   - Product details (HS code, quantity, unit price)
   - LC amount in foreign currency
   - Payment terms (sight/usance)
   - Shipment terms (FOB, CIF, CFR)
   - Latest shipment date
   - LC expiry date

2. **Bank Selection:**
   - Preferred bank selection
   - Bank charge estimation
   - Margin calculation (typically 10-20% deposit)

3. **Document Preparation:**
   - Auto-generate LC application form
   - Proforma invoice attachment
   - Insurance documents
   - IMP form (Import Registration Certificate)
   - Other supporting documents

4. **LC Opening:**
   - Record LC number (issued by bank)
   - LC opening date
   - LC expiry date
   - Amendment history
   - Bank charges booking

**Status Tracking:**
- Draft
- Submitted to Bank
- Bank Processing
- LC Opened
- Amendment Requested
- Amended
- Expired
- Cancelled

#### B. LC Amendment Management
**Requirements:**
1. **Amendment Types:**
   - Extend LC validity
   - Increase/decrease LC amount
   - Change shipment date
   - Modify product specifications
   - Change payment terms

2. **Amendment Process:**
   - Amendment request with reason
   - Bank approval tracking
   - Amendment charges
   - Updated LC terms
   - Audit trail of all amendments

#### C. LC Document Management
**Requirements:**
1. **Document Types:**
   - Original LC
   - Amendments
   - Shipping documents (Bill of Lading, AWB)
   - Commercial Invoice
   - Packing List
   - Certificate of Origin
   - Phytosanitary Certificate (if applicable)
   - Certificate of Analysis
   - Insurance Certificate

2. **Document Tracking:**
   - Document receipt notification
   - Document discrepancy tracking
   - Bank acceptance
   - Document courier to bank

3. **Document Repository:**
   - Cloud storage integration
   - Version control
   - Document search
   - Document expiry alerts

#### D. LC Payment & Settlement
**Requirements:**
1. **Payment Schedule:**
   - Due date calculation (sight/usance)
   - Payment reminder alerts
   - Early payment discount tracking

2. **Payment Processing:**
   - Link to bank account
   - Payment booking in accounts
   - Exchange rate at payment date
   - Bank charges
   - Interest charges (for usance LC)

3. **LC Closure:**
   - Full payment confirmation
   - LC retirement
   - Document handover
   - Final reconciliation

### 6.1.3 LC Financial Integration
**Requirements:**
1. **Accounting Entries:**
   - Auto-generate journal entries:
     - LC opening: LC Liability (Cr), Bank (Dr)
     - Goods receipt: Inventory (Dr), LC Liability (Cr)
     - Payment: LC Liability (Dr), Bank (Cr)
     - Charges: LC Charges (Dr), Bank (Cr)

2. **Cost Allocation:**
   - All LC-related costs allocated to landing cost
   - Bank charges, insurance, freight allocated pro-rata

3. **Exchange Rate Management:**
   - Record exchange rate at LC opening
   - Update rate at payment
   - Recognize foreign exchange gain/loss

### 6.1.4 LC Reports
**Requirements:**
1. **Operational Reports:**
   - Outstanding LC list
   - LC ageing (payment due soon)
   - LC utilization by supplier
   - Amendment history
   - Document status
   - Shipment pending list

2. **Financial Reports:**
   - LC liability report
   - Bank-wise LC exposure
   - Currency-wise LC exposure
   - LC cost analysis
   - Projected LC payments (cash flow)

3. **Compliance Reports:**
   - LC vs. PO variance
   - Over-shipment/Under-shipment
   - Expired LC report
   - Document discrepancy report

### 6.1.5 LC Alerts & Notifications
**Requirements:**
1. **Alert Types:**
   - LC expiry approaching (30/15/7 days)
   - Shipment date approaching
   - Document discrepancy
   - Payment due soon
   - Margin call from bank

2. **Notification Channels:**
   - Email
   - SMS
   - In-app notification
   - WhatsApp (optional)

### 6.1.6 LC Vendor/Supplier Integration
**Requirements:**
1. **Supplier Portal:**
   - Supplier can view their LC status
   - Upload shipping documents
   - Track payment status

2. **Bank Integration:**
   - SWIFT message integration (optional, future)
   - Email-based document exchange

---

## 6.2 Landing Cost Calculation Module
**Priority:** CRITICAL

### 6.2.1 Landing Cost Components

#### A. Product Cost (FOB)
- Unit price in foreign currency
- Quantity ordered
- Total FOB value

#### B. International Freight
**Requirements:**
1. **Freight Types:**
   - Sea freight (container-based)
   - Air freight (per kg)
   - Express courier (DHL, FedEx)

2. **Freight Cost Elements:**
   - Base freight rate
   - Bunker Adjustment Factor (BAF)
   - Currency Adjustment Factor (CAF)
   - Port congestion surcharge
   - Peak season surcharge
   - Documentation charges

3. **Freight Allocation:**
   - Weight-based (if mixed cargo)
   - Volume-based (CBM)
   - Value-based
   - Equal allocation

#### C. Insurance
**Requirements:**
1. **Insurance Types:**
   - Marine cargo insurance
   - Air cargo insurance

2. **Insurance Calculation:**
   - Typically 0.5-1% of (FOB + Freight)
   - Manual premium entry
   - Insurance certificate attachment

#### D. Import Duties & Taxes
**Requirements:**
1. **Duty Types:**
   - Customs Duty (CD): Product-specific rate based on HS Code
   - Regulatory Duty (RD): Additional duty if applicable
   - Supplementary Duty (SD): For specific categories
   - Value Added Tax (VAT): Currently 15% in Bangladesh
   - Advance Income Tax (AIT): 5% for most imports
   - Advance Trade VAT (ATV): 4%

2. **Duty Calculation Basis:**
   - **FOB basis:** Duty on product value only
   - **CIF basis:** Duty on product + freight + insurance

3. **HS Code Management:**
   - Product-wise HS code mapping
   - Duty rate master data (updated periodically)
   - Exemption tracking (if any)

4. **Duty Calculation Formula:**
   ```
   Assessable Value = FOB Value + Freight + Insurance
   Customs Duty = Assessable Value × CD Rate
   Regulatory Duty = Assessable Value × RD Rate
   Supplementary Duty = (Assessable Value + CD + RD) × SD Rate
   VAT Base = Assessable Value + CD + RD + SD
   VAT = VAT Base × 15%
   AIT = Assessable Value × AIT Rate
   ATV = Assessable Value × ATV Rate
   
   Total Duty = CD + RD + SD + VAT + AIT + ATV
   ```

#### E. Customs Clearance Charges
**Requirements:**
1. **Clearance Costs:**
   - C&F Agent charges
   - Port charges (container handling, wharfage)
   - Weighment charges
   - Fumigation charges (if applicable)
   - Scanner charges
   - Inspection charges
   - Documentation fees

2. **Allocation:**
   - Pro-rata by value or weight

#### F. Local Transportation
**Requirements:**
1. **Transport Costs:**
   - Port to warehouse
   - Truck/container rental
   - Labor charges for loading/unloading

2. **Allocation:**
   - Per shipment or pro-rata

#### G. Bank Charges
**Requirements:**
1. **Bank Charge Types:**
   - LC opening charges
   - Amendment charges
   - Acceptance commission
   - SWIFT charges
   - Postage & courier
   - Interest (for usance LC)

2. **Allocation:**
   - Pro-rata by LC value

#### H. Other Costs
**Requirements:**
1. **Miscellaneous:**
   - Demurrage (container detention)
   - Storage charges (if delayed clearance)
   - Agency fees
   - Legal fees (if disputes)
   - Quality inspection fees

### 6.2.2 Landing Cost Calculation Process

#### A. Estimated Landing Cost
**Requirements:**
1. **Pre-Import Estimation:**
   - Calculate estimated landing cost at PO stage
   - Use historical freight rates
   - Use current duty rates
   - Estimated insurance & clearance

2. **Purpose:**
   - Selling price determination
   - Profitability analysis
   - Budget approval

#### B. Actual Landing Cost
**Requirements:**
1. **Cost Accumulation:**
   - Capture actual freight invoice
   - Actual insurance premium
   - Customs assessment order
   - Actual C&F agent invoice
   - Actual bank charges
   - Actual transport costs

2. **Variance Analysis:**
   - Estimated vs. Actual comparison
   - Variance reason tracking
   - Approval for significant variance (>5%)

3. **Final Cost Allocation:**
   - Distribute total landing cost to each SKU
   - Update inventory value in system
   - Generate costing report

### 6.2.3 Allocation Methods
**Requirements:**
1. **Allocation Options:**
   - By Value (default for mixed cargo)
   - By Weight (for homogeneous cargo)
   - By Volume (CBM)
   - Equal allocation (rare)
   - Manual allocation (with justification)

2. **Formula:**
   ```
   Allocation Factor = Item Value / Total Shipment Value
   Item Landing Cost = FOB Cost + (Total Charges × Allocation Factor)
   ```

### 6.2.4 Landing Cost Reporting
**Requirements:**
1. **Cost Breakdown Report:**
   - By SKU
   - By shipment
   - By supplier
   - Cost component breakdown

2. **Profitability Analysis:**
   - Landing cost vs. Selling price
   - Gross margin by product
   - Supplier profitability

3. **Trend Analysis:**
   - Freight rate trends
   - Duty rate changes
   - Exchange rate impact

### 6.2.5 Integration with Inventory
**Requirements:**
1. **Automatic Inventory Valuation:**
   - Update COGS based on landing cost
   - FIFO/Weighted Average cost method
   - Revalue existing stock if cost changes

2. **Cost Layers:**
   - Track cost layer by batch/lot
   - Enable profitability by batch

---

## 6.3 Purchase Management Module
**Priority:** CRITICAL

### 6.3.1 Purchase Types
1. **Foreign Purchase:** LC-based, foreign currency
2. **Local Purchase:** Direct payment, BDT

### 6.3.2 Purchase Workflow

#### A. Purchase Requisition (PR)
**Requirements:**
1. **PR Creation:**
   - Initiated by department/warehouse
   - Product, quantity, required date
   - Justification/reason
   - Budget allocation

2. **Approval:**
   - Department head approval
   - Purchase manager review

#### B. Purchase Order (PO)
**Requirements:**
1. **PO Creation:**
   - Convert from PR or create directly
   - Supplier selection
   - Price negotiation tracking
   - Payment terms
   - Delivery terms (Incoterms)
   - Shipping terms
   - LC requirement flag

2. **PO Types:**
   - Standard PO
   - Blanket PO (long-term, multiple releases)
   - Contract PO (annual contracts)

3. **PO Approval:**
   - Based on amount thresholds
   - Budget check
   - Credit limit check (for LC)

4. **PO Tracking:**
   - PO status (Draft, Approved, Sent, Partially Received, Fully Received, Closed, Cancelled)
   - Expected delivery date
   - Actual delivery date
   - Delay notification

#### C. Goods Receipt (GRN)
**Requirements:**
1. **GRN Process:**
   - Receive against PO
   - Quantity verification
   - Quality inspection
   - Batch/Lot assignment
   - Expiry date entry (if applicable)
   - Barcode printing

2. **GRN Types:**
   - Full receipt
   - Partial receipt
   - Over-receipt (with approval)
   - Rejection (with reason)

3. **Quality Control:**
   - QC inspection form
   - Accept/Reject decision
   - Certificate of Analysis (CoA) upload
   - Quarantine stock

4. **Inventory Update:**
   - Auto-update stock level
   - Cost booking (temporary if invoice pending)

#### D. Purchase Invoice
**Requirements:**
1. **Invoice Processing:**
   - Three-way match: PO-GRN-Invoice
   - Variance handling (price, quantity, tax)
   - Approval workflow
   - Payment terms confirmation

2. **Invoice Booking:**
   - Create accounts payable
   - Cost allocation (direct cost, overhead)
   - Tax booking (VAT input)

3. **Payment:**
   - Payment due tracking
   - Early payment discount
   - Payment processing
   - Bank integration

### 6.3.3 Supplier Management
**Requirements:**
1. **Supplier Master:**
   - Basic details (name, address, contact)
   - Tax IDs (TIN, BIN)
   - Bank account details
   - Payment terms
   - Credit limit
   - Lead time
   - Preferred currency
   - Supplier category (A/B/C based on purchase volume)

2. **Supplier Portal:**
   - Login for suppliers
   - View PO
   - Confirm delivery date
   - Upload invoice
   - Track payment status

3. **Supplier Performance:**
   - On-time delivery %
   - Quality acceptance rate
   - Price competitiveness
   - Responsiveness
   - Supplier scorecard

4. **Supplier Reports:**
   - Purchase analysis by supplier
   - Supplier-wise payables
   - Supplier payment history
   - Supplier evaluation report

---

## 6.4 Inventory Management Module
**Priority:** CRITICAL

### 6.4.1 Inventory Structure

#### A. Product Master
**Requirements:**
1. **Product Information:**
   - SKU code (unique identifier)
   - Product name (English & Bangla)
   - Brand
   - Category/Sub-category
   - Unit of Measure (UOM)
   - Conversion factors (e.g., 1 carton = 12 boxes)
   - HS Code (for customs)
   - Barcode (EAN-13, Code-128)
   - Product images

2. **Product Classification:**
   - Product Type: Raw Material, Finished Good, Trading Good
   - ABC Classification: Based on sales value
   - Product Group: Baby Care, Adult Care, Household, etc.

3. **Costing:**
   - Cost Method: FIFO, Weighted Average
   - Standard cost (for budgeting)
   - Last purchase cost
   - Average cost

4. **Pricing:**
   - Multiple price lists (Retail, Wholesale, Distributor, E-commerce)
   - Discount schemes
   - Promotional pricing

5. **Inventory Control:**
   - Reorder Level
   - Reorder Quantity
   - Maximum Stock Level
   - Safety Stock
   - Lead Time (days)
   - Batch/Lot tracking enabled
   - Expiry tracking enabled
   - Serial number tracking enabled

#### B. Inventory Valuation
**Requirements:**
1. **Valuation Methods:**
   - FIFO (First In First Out)
   - Weighted Average
   - Standard Costing

2. **Inventory Value Reports:**
   - Current inventory value
   - Inventory ageing (fast-moving, slow-moving, non-moving)
   - Obsolete stock value
   - Expiry-approaching stock value

### 6.4.2 Inventory Transactions

#### A. Goods Receipt
- From Purchase Order
- From Manufacturing/Assembly
- From Inter-warehouse Transfer
- Stock Adjustment (positive)

#### B. Goods Issue
- Sales Order fulfillment
- Manufacturing/Assembly consumption
- Inter-warehouse Transfer
- Stock Adjustment (negative)
- Samples & Promotions
- Damaged/Expired stock write-off

#### C. Stock Transfer
**Requirements:**
1. **Transfer Order:**
   - From warehouse
   - To warehouse
   - Product, quantity, reason
   - Approval workflow
   - In-transit tracking

2. **Transfer Receipt:**
   - Receive at destination
   - Quantity verification
   - Discrepancy handling

#### D. Stock Adjustment
**Requirements:**
1. **Adjustment Types:**
   - Physical count adjustment
   - Damage/Expiry write-off
   - Theft/Loss
   - System correction

2. **Approval:**
   - Warehouse manager approval
   - Finance approval (for value >threshold)
   - Reason code mandatory

### 6.4.3 Warehouse Operations

#### A. Bin/Location Management
**Requirements:**
1. **Storage Locations:**
   - Zone (e.g., Ambient, Cold Storage, Hazmat)
   - Aisle
   - Rack
   - Shelf
   - Bin

2. **Location Assignment:**
   - Product-location mapping
   - FEFO location strategy
   - Space utilization optimization

#### B. Picking & Packing
**Requirements:**
1. **Pick List Generation:**
   - Auto-generate from sales orders
   - Optimize pick path
   - Batch picking (multiple orders)

2. **Packing:**
   - Packing slip generation
   - Carton/box tracking
   - Shipping label printing

#### C. Cycle Counting
**Requirements:**
1. **Count Planning:**
   - ABC-based frequency (A: monthly, B: quarterly, C: annually)
   - Random sampling
   - High-value items

2. **Count Execution:**
   - Mobile app for counters
   - Barcode scanning
   - Variance reporting
   - Adjustment approval

### 6.4.4 Expiry & Batch Management
**Requirements:**
1. **Expiry Tracking:**
   - Expiry date mandatory for perishables
   - Expiry alert (90, 60, 30 days before)
   - FEFO enforcement
   - Expired stock quarantine

2. **Batch Recall:**
   - Batch-wise traceability
   - Recall notification
   - Customer-batch mapping

### 6.4.5 Inventory Reports
**Requirements:**
1. **Stock Reports:**
   - Stock summary (by warehouse, product, category)
   - Stock movement report (receipts, issues)
   - Ageing analysis (slow-moving, non-moving)
   - Expiry report (near-expiry, expired)
   - Reorder list (below reorder level)

2. **Valuation Reports:**
   - Inventory valuation
   - Cost analysis
   - Stock provision (for slow-moving)

3. **Operational Reports:**
   - Goods Receipt Register
   - Goods Issue Register
   - Stock Transfer Register
   - Stock Adjustment Register

---

## 6.5 Manufacturing & Assembly Module
**Priority:** HIGH

### 6.5.1 Manufacturing Overview
Smart Distribution performs **light manufacturing/assembly** for:
1. **SmartCare Wet Wipes** (baby & adult)
2. **Ermani Air Fresheners** (multiple fragrances)

Manufacturing process is **assembly-based** with minimal processing:
- Purchase raw materials (fabric, chemicals, packaging)
- Assemble/fill/pack finished goods
- Label and pack for distribution

### 6.5.2 Bill of Materials (BOM)

#### A. BOM Structure
**Requirements:**
1. **BOM Types:**
   - **Manufacturing BOM:** Detailed component list with quantities
   - **Assembly BOM:** For simple assembly operations

2. **BOM Levels:**
   - Single-level BOM (for simple products)
   - Multi-level BOM (if sub-assemblies exist)

3. **BOM Components:**
   - Header: Finished Product SKU, BOM version, effective date
   - Items:
     - Component SKU
     - Quantity per unit (e.g., 200 sheets per pack)
     - Unit of Measure
     - Scrap factor (e.g., 2% wastage)
     - Component type (Raw Material, Sub-assembly, Purchased Item)

#### B. BOM Management
**Requirements:**
1. **BOM Creation:**
   - Create BOM for each finished product
   - Multi-level support (if needed)
   - Alternate BOM (different raw material suppliers)

2. **BOM Versioning:**
   - Version control (V1, V2, etc.)
   - Effective date
   - BOM comparison (V1 vs V2)
   - Approval workflow

3. **BOM Costing:**
   - Standard cost roll-up
   - Actual cost calculation
   - Cost variance analysis

### 6.5.3 Production Planning

#### A. Production Order (Work Order)
**Requirements:**
1. **Order Creation:**
   - Manual creation (based on forecast)
   - Auto-creation (from sales order, if Make-to-Order)
   - Based on reorder level (if Make-to-Stock)

2. **Order Details:**
   - Product SKU
   - Quantity to produce
   - BOM version
   - Planned start date
   - Planned finish date
   - Warehouse (raw material consumption, finished goods storage)

3. **Material Requirement Planning (MRP):**
   - Auto-calculate raw material requirement
   - Check stock availability
   - Generate purchase requisition (if shortage)

4. **Order Approval:**
   - Production manager approval
   - Check raw material availability

#### B. Production Execution
**Requirements:**
1. **Material Issuance:**
   - Issue raw materials to production floor
   - Batch/Lot consumption tracking
   - Excess/shortage adjustment

2. **Production Stages:**
   - Start production (change status to "In Progress")
   - Record production quantity (good, rejected)
   - Quality inspection
   - Complete production

3. **Production Reporting:**
   - Daily production report
   - Shift-wise production
   - Operator-wise production
   - Rejection analysis

#### C. Finished Goods Receipt
**Requirements:**
1. **Production Completion:**
   - Transfer finished goods to warehouse
   - Generate batch/lot number
   - Print labels (barcode, expiry date)
   - Update inventory (finished goods +, raw materials -)

2. **Cost Calculation:**
   - Actual material cost
   - Direct labor cost (if tracked)
   - Overhead allocation
   - Variance analysis (standard vs actual)

### 6.5.4 Quality Control

#### A. In-Process QC
**Requirements:**
1. **Inspection Points:**
   - Raw material inspection (before production)
   - In-process inspection (during production)
   - Final inspection (finished goods)

2. **QC Parameters:**
   - Visual inspection
   - Weight/dimension check
   - Chemical composition (for wet wipes, air fresheners)
   - Packaging integrity

3. **QC Outcome:**
   - Accept
   - Reject (with reason)
   - Rework
   - Hold (for further testing)

#### B. Certificate of Analysis (CoA)
**Requirements:**
- Generate CoA for each batch
- Attach to batch record
- Customer access (via portal)

### 6.5.5 By-product & Scrap Management
**Requirements:**
1. **By-product:**
   - Reusable by-products (e.g., fabric scraps)
   - By-product receipt in inventory

2. **Scrap:**
   - Scrap recording
   - Scrap disposal
   - Scrap accounting

### 6.5.6 Manufacturing Reports
**Requirements:**
1. **Production Reports:**
   - Daily production report
   - Production vs plan variance
   - Rejection analysis
   - Production cost analysis

2. **Material Consumption:**
   - Material consumption vs BOM
   - Wastage analysis
   - Material yield %

3. **Capacity Utilization:**
   - Machine/line utilization %
   - Downtime analysis

---

## 6.6 Sales Management Module
**Priority:** CRITICAL

### 6.6.1 Customer Management

#### A. Customer Master
**Requirements:**
1. **Customer Types:**
   - B2B Customers:
     - Distributors (buy in bulk, resell)
     - Retailers (buy for retail)
     - Institutional (hospitals, hotels)
   - B2C Customers:
     - Walk-in (cash sales)
     - Online (e-commerce)

2. **Customer Information:**
   - Customer name, address, contact
   - Customer type
   - Credit terms (e.g., Net 30, Net 60)
   - Credit limit (BDT)
   - Payment terms (COD, Credit, Advance)
   - Tax IDs (TIN, BIN)
   - Bank account (for payments)
   - Territory (geographic region)
   - Sales representative assigned

3. **Customer Portal:**
   - Login for B2B customers
   - View outstanding invoices
   - Place orders online
   - Download invoices/statements
   - Track deliveries

#### B. Customer Credit Management
**Requirements:**
1. **Credit Limit:**
   - Set credit limit per customer
   - Credit utilization tracking
   - Auto-block if over limit

2. **Credit Terms:**
   - Payment due date calculation
   - Overdue alert
   - Interest on overdue (if applicable)

3. **Credit Approval:**
   - New customer credit approval
   - Credit limit increase approval

### 6.6.2 Sales Order Management

#### A. Sales Quotation
**Requirements:**
1. **Quotation Creation:**
   - Customer, products, quantities
   - Price list selection
   - Discount application
   - Validity period

2. **Quotation Approval:**
   - Discount approval (if >threshold)

3. **Quotation Conversion:**
   - Convert to sales order

#### B. Sales Order
**Requirements:**
1. **Order Creation:**
   - From quotation, or direct
   - Customer selection
   - Product selection with real-time stock check
   - Quantity, price, discount
   - Delivery date
   - Delivery address
   - Payment terms
   - Special instructions

2. **Order Types:**
   - Standard order (stock available)
   - Back-order (partial stock)
   - Pre-order (manufacturing required)
   - Drop-ship (direct from supplier)

3. **Order Approval:**
   - Credit check (if credit customer)
   - Discount approval (if >threshold)
   - Stock reservation

4. **Order Tracking:**
   - Order status (Draft, Confirmed, Picking, Packed, Shipped, Delivered, Invoiced, Cancelled)
   - Estimated delivery date
   - SMS notification to customer

#### C. Delivery & Dispatch
**Requirements:**
1. **Delivery Order (DO):**
   - Generate from sales order
   - Pick, pack, weigh
   - Assign to vehicle/courier
   - Driver details
   - Delivery route

2. **Delivery Confirmation:**
   - Proof of delivery (POD)
   - Customer signature (digital)
   - GPS coordinates
   - Photo (if required)

3. **Partial Delivery:**
   - Split delivery if full quantity not available
   - Track partial vs complete

### 6.6.3 Sales Invoicing

#### A. Invoice Generation
**Requirements:**
1. **Invoice Creation:**
   - From delivered sales order
   - Multiple deliveries consolidated in one invoice
   - Tax calculation (VAT 15%)
   - Discount
   - Payment terms

2. **Invoice Types:**
   - Tax invoice (VAT registered)
   - Simplified invoice (for cash sales)
   - Proforma invoice (advance payment)

3. **Invoice Approval:**
   - Auto-approved (if <threshold)
   - Manual approval (if adjustment)

#### B. Invoice Posting
**Requirements:**
1. **Accounting Integration:**
   - Revenue recognition
   - Accounts receivable
   - VAT output
   - Cost of goods sold (COGS)
   - Inventory reduction

### 6.6.4 Sales Return & Credit Note
**Requirements:**
1. **Return Reasons:**
   - Damaged
   - Expired
   - Wrong product
   - Customer dissatisfaction
   - Quality issue

2. **Return Process:**
   - Return authorization (from sales manager)
   - Goods inspection
   - Credit note generation
   - Refund or replacement

3. **Accounting:**
   - Reverse revenue
   - Reverse COGS
   - Reverse VAT
   - Update inventory

### 6.6.5 Pricing & Discount Management

#### A. Price Lists
**Requirements:**
1. **Price List Types:**
   - Retail price list
   - Wholesale price list
   - Distributor price list
   - E-commerce price list
   - Promotional price list

2. **Price Rules:**
   - Date-based pricing (promotional period)
   - Volume-based pricing (buy more, pay less)
   - Customer-based pricing (VIP customers)

#### B. Discount Schemes
**Requirements:**
1. **Discount Types:**
   - Flat discount (BDT)
   - Percentage discount (%)
   - Buy X Get Y free
   - Bundle discount
   - Early payment discount

2. **Discount Approval:**
   - Auto-approve (if within limits)
   - Manual approval (if exceeds limit)

### 6.6.6 Sales Team Management

#### A. Sales Representative
**Requirements:**
1. **Sales Rep Master:**
   - Name, contact, territory
   - Sales target (monthly/quarterly)
   - Commission structure

2. **Territory Management:**
   - Define territories (e.g., Dhaka North, Dhaka South)
   - Assign customers to territories
   - Assign sales reps to territories

#### B. Sales Team Mobile App
**Requirements:**
1. **Mobile App Features:**
   - Customer list (assigned)
   - Place order (with product catalog)
   - Real-time stock check
   - Customer outstanding balance
   - Order history
   - GPS tracking (visit tracking)
   - Offline mode (sync when online)

2. **Daily Call Report (DCR):**
   - Log customer visits
   - Visit purpose (order, collection, service)
   - Competitor activity
   - Photo upload (shop front, stock)

3. **Collection:**
   - Record payment collection
   - Print receipt (Bluetooth printer)
   - Sync to HQ

### 6.6.7 B2B Distributor Management

#### A. Distributor Hierarchy
**Requirements:**
- Super Stockist → Distributor → Sub-Distributor → Retailer

#### B. Distributor Performance
**Requirements:**
1. **Performance Metrics:**
   - Sales volume
   - Sales growth %
   - Outstanding days
   - Product mix
   - Geographic coverage

2. **Incentive Management:**
   - Target-based incentives
   - Volume-based rebates
   - Quarterly bonus

### 6.6.8 E-commerce Integration

#### A. E-commerce Channels
**Requirements:**
- Smart Distribution website
- Rokomari.com
- Foodpanda
- Othoba.com
- Daraz.com
- Others

#### B. Integration
**Requirements:**
1. **Order Sync:**
   - Auto-import orders from e-commerce platforms
   - Order confirmation
   - Inventory sync (real-time stock update)

2. **Fulfillment:**
   - Pick, pack, ship from warehouse
   - Tracking number update to platform
   - Delivery confirmation

3. **Payment Reconciliation:**
   - Platform payment gateway settlement
   - Commission deduction
   - Net payment to Smart Distribution

### 6.6.9 Sales Reports
**Requirements:**
1. **Sales Performance:**
   - Sales by product, category, brand
   - Sales by customer, territory, rep
   - Sales trend (daily, weekly, monthly)
   - Sales growth (YoY, MoM)

2. **Distributor Reports:**
   - Distributor-wise sales
   - Distributor profitability
   - Distributor outstanding

3. **Sales Rep Reports:**
   - Rep-wise sales vs target
   - Commission report
   - Visit efficiency (orders per visit)

4. **Product Analysis:**
   - Best-selling products
   - Slow-moving products
   - Product profitability

---

## 6.7 Financial Management Module
**Priority:** CRITICAL

### 6.7.1 Chart of Accounts (CoA)
**Requirements:**
1. **Account Structure:**
   - Assets (1xxxx)
   - Liabilities (2xxxx)
   - Equity (3xxxx)
   - Revenue (4xxxx)
   - Cost of Goods Sold (5xxxx)
   - Expenses (6xxxx)

2. **Account Levels:**
   - 5-level hierarchy
   - Group → Sub-group → Account → Sub-account

3. **Configurable:**
   - Add/edit/deactivate accounts
   - Account mapping (vendor, customer, tax)

### 6.7.2 General Ledger (GL)

#### A. Journal Entries
**Requirements:**
1. **Journal Types:**
   - General Journal (manual entries)
   - Auto-generated (from modules: Sales, Purchase, Inventory, Payroll)

2. **Entry Controls:**
   - Balanced entries (Dr = Cr)
   - Date restrictions (no future date entries)
   - Period lock (after month-end close)
   - Approval workflow

#### B. Period Management
**Requirements:**
1. **Financial Year:**
   - April-March (Bangladesh standard) or configurable
   - 12 periods (months)

2. **Period Close:**
   - Month-end close (lock transactions)
   - Year-end close
   - Audit trail (who closed, when)

### 6.7.3 Accounts Payable (AP)

#### A. Supplier Invoices
**Requirements:**
1. **Invoice Processing:**
   - From purchase module
   - Manual invoice entry (for expenses)
   - Three-way match (PO-GRN-Invoice)
   - Due date calculation

2. **Invoice Approval:**
   - Based on amount threshold
   - Budget check

#### B. Payment Processing
**Requirements:**
1. **Payment Methods:**
   - Bank transfer
   - Cheque
   - Cash
   - LC payment

2. **Payment Workflow:**
   - Payment request (from accounts)
   - Payment approval (finance manager)
   - Payment execution (bank integration)
   - Payment voucher

3. **Payment Allocation:**
   - Allocate payment to invoices
   - Partial payment
   - Advance payment
   - Early payment discount

### 6.7.4 Accounts Receivable (AR)

#### A. Customer Invoices
**Requirements:**
1. **Invoice Generation:**
   - From sales module
   - Due date calculation (based on credit terms)

2. **Invoice Tracking:**
   - Outstanding invoices
   - Overdue invoices
   - Ageing analysis (0-30, 31-60, 61-90, 90+ days)

#### B. Payment Receipt
**Requirements:**
1. **Receipt Methods:**
   - Bank deposit
   - Cash
   - Cheque
   - Online payment (bKash, Rocket, Nagad)

2. **Receipt Workflow:**
   - Receipt entry
   - Allocation to invoices
   - Bank reconciliation

3. **Receipt Allocation:**
   - Allocate to specific invoices
   - FIFO allocation (oldest first)
   - On-account (unallocated receipt)

### 6.7.5 Bank & Cash Management

#### A. Bank Accounts
**Requirements:**
1. **Bank Master:**
   - Bank name, branch, account number
   - Currency
   - Current balance

2. **Bank Transactions:**
   - Deposits (customer payments, loans)
   - Withdrawals (supplier payments, expenses)
   - Bank charges
   - Interest earned/paid

#### B. Bank Reconciliation
**Requirements:**
1. **Reconciliation Process:**
   - Import bank statement (CSV, Excel)
   - Match transactions (book vs bank)
   - Identify differences (unreconciled items)
   - Adjustment entries (bank charges, interest)

2. **Reconciliation Report:**
   - Reconciled vs unreconciled
   - Outstanding cheques
   - Outstanding deposits

#### C. Cash Management
**Requirements:**
1. **Cash Accounts:**
   - Petty cash
   - Cash at warehouse
   - Cash in hand (sales reps)

2. **Cash Transactions:**
   - Cash receipt
   - Cash payment
   - Cash transfer (to bank)

3. **Cash Reconciliation:**
   - Physical cash count
   - Variance adjustment

### 6.7.6 Fixed Assets Management

#### A. Asset Register
**Requirements:**
1. **Asset Details:**
   - Asset code, name, description
   - Asset category (Building, Machinery, Vehicle, IT Equipment)
   - Purchase date, cost, supplier
   - Location, custodian
   - Useful life, salvage value

2. **Asset Tracking:**
   - Asset transfer (between locations)
   - Asset disposal (sale, scrap)
   - Asset maintenance

#### B. Depreciation
**Requirements:**
1. **Depreciation Methods:**
   - Straight-line
   - Declining balance

2. **Depreciation Calculation:**
   - Monthly/annual depreciation
   - Accumulated depreciation
   - Net book value

3. **Depreciation Posting:**
   - Auto-generate journal entries (monthly)
   - Post to GL

### 6.7.7 Budgeting

#### A. Budget Preparation
**Requirements:**
1. **Budget Types:**
   - Annual operating budget
   - Capital expenditure budget
   - Departmental budgets

2. **Budget Entry:**
   - Account-wise, month-wise
   - Approval workflow

#### B. Budget Control
**Requirements:**
1. **Budget vs Actual:**
   - Real-time comparison
   - Variance analysis (favorable, unfavorable)
   - Budget utilization %

2. **Budget Alert:**
   - Alert if expense exceeds budget
   - Approval required for over-budget expenses

### 6.7.8 Tax Management

#### A. VAT (Value Added Tax)
**Requirements:**
1. **VAT Rate:** 15% (current Bangladesh rate)

2. **VAT on Sales:**
   - Calculate VAT on sales invoices
   - VAT output account

3. **VAT on Purchase:**
   - Capture VAT on purchase invoices
   - VAT input account

4. **VAT Return:**
   - Monthly VAT return (Mushak-9.1)
   - VAT payable calculation (Output - Input)
   - VAT payment challan

#### B. Income Tax
**Requirements:**
1. **Advance Income Tax (AIT):**
   - Deduct AIT on purchases (5% typically)
   - AIT certificate

2. **Tax Deducted at Source (TDS):**
   - TDS on salary (as per tax bracket)
   - TDS on contractor payments

3. **Annual Tax Return:**
   - Income statement preparation
   - Tax computation

### 6.7.9 Multi-Currency Accounting
**Requirements:**
1. **Foreign Currency Transactions:**
   - Record transactions in foreign currency
   - Auto-convert to BDT (base currency)
   - Exchange rate at transaction date

2. **Revaluation:**
   - Period-end revaluation of foreign currency balances
   - Unrealized gain/loss recognition

3. **Foreign Exchange Gain/Loss:**
   - Realized gain/loss (on payment/receipt)
   - Unrealized gain/loss (on revaluation)

### 6.7.10 Financial Reports
**Requirements:**
1. **Primary Financial Statements:**
   - Balance Sheet (as of date)
   - Profit & Loss Statement (P&L) (period)
   - Cash Flow Statement (period)
   - Trial Balance

2. **Management Reports:**
   - P&L by Cost Center (product, channel, region)
   - Sales vs COGS analysis
   - Expense analysis (by category)
   - Cash flow forecast

3. **Compliance Reports:**
   - VAT return (Mushak-9.1)
   - Tax computation
   - Audit trail

---

## 6.8 Human Resources & Payroll Module
**Priority:** MEDIUM

### 6.8.1 Employee Management

#### A. Employee Master
**Requirements:**
1. **Personal Information:**
   - Name, photo, DOB, gender, marital status
   - National ID, Passport
   - Contact (mobile, email, address)
   - Emergency contact

2. **Employment Information:**
   - Employee ID
   - Department, designation, grade
   - Date of joining
   - Employment type (Permanent, Contract, Probation)
   - Reporting manager
   - Work location

3. **Salary Information:**
   - Basic salary
   - Allowances (house rent, medical, transport)
   - Provident fund (employer, employee contribution)

#### B. Attendance Management
**Requirements:**
1. **Attendance Marking:**
   - Biometric device integration (fingerprint, face recognition)
   - Manual punch in/out (if no device)
   - Mobile app attendance (for field staff)

2. **Leave Management:**
   - Leave types (Casual, Sick, Annual, Maternity)
   - Leave balance
   - Leave application (online)
   - Approval workflow
   - Leave accrual rules

3. **Overtime:**
   - Overtime calculation (1.5x, 2x)
   - Approval workflow

#### C. Performance Management
**Requirements:**
1. **Goal Setting:**
   - Annual goals
   - Quarterly review

2. **Appraisal:**
   - Annual appraisal
   - Rating (1-5 scale)
   - Increment recommendation

### 6.8.2 Payroll Processing

#### A. Salary Structure
**Requirements:**
1. **Earnings:**
   - Basic salary
   - House rent allowance
   - Medical allowance
   - Transport allowance
   - Bonus (Eid, performance)

2. **Deductions:**
   - Provident fund (employee contribution)
   - Income tax (TDS)
   - Loan recovery
   - Advance recovery
   - Other deductions

#### B. Payroll Calculation
**Requirements:**
1. **Monthly Payroll:**
   - Calculate based on attendance
   - Pro-rata for new joiners/leavers
   - Overtime calculation
   - Deductions

2. **Payroll Approval:**
   - HR manager approval
   - Finance approval

#### C. Salary Disbursement
**Requirements:**
1. **Payment Methods:**
   - Bank transfer (salary account)
   - Cash (if required)

2. **Payslip:**
   - Generate payslip (PDF)
   - Email to employee
   - Employee portal (download payslip)

### 6.8.3 HR Reports
**Requirements:**
1. **Employee Reports:**
   - Employee list
   - Headcount by department
   - New joiners/leavers

2. **Attendance Reports:**
   - Daily attendance
   - Monthly attendance summary
   - Leave report
   - Overtime report

3. **Payroll Reports:**
   - Monthly salary sheet
   - Bank transfer list
   - Tax deduction report
   - Provident fund report

---

## 6.9 Reporting & Analytics Module
**Priority:** HIGH

### 6.9.1 Dashboard Requirements

#### A. Executive Dashboard
**Users:** Managing Director, Directors

**KPIs:**
1. Revenue (MTD, YTD, vs target)
2. Gross Profit Margin %
3. Net Profit Margin %
4. Cash Balance
5. Outstanding Receivables
6. Outstanding Payables
7. Inventory Value
8. Top 10 Products (by sales)
9. Top 10 Customers (by sales)
10. Sales Trend (last 12 months)

**Visualization:**
- Line charts, bar charts, pie charts
- Drill-down capability (click to see details)

#### B. Sales Dashboard
**Users:** Sales Manager, Sales Director

**KPIs:**
1. Daily sales (today, yesterday, this week, last week)
2. Sales by territory
3. Sales by rep (vs target)
4. Sales by product category
5. Order pipeline (quotations, pending orders)
6. Customer acquisition (new customers this month)
7. Sales funnel (leads → quotations → orders → revenue)

#### C. Inventory Dashboard
**Users:** Warehouse Manager, Operations Director

**KPIs:**
1. Current stock value
2. Stock ageing (fast-moving, slow-moving, non-moving)
3. Stock by warehouse
4. Expiry alerts (items expiring in 30/60/90 days)
5. Reorder alerts (below reorder level)
6. Stock turnover ratio

#### D. Finance Dashboard
**Users:** CFO, Finance Manager

**KPIs:**
1. Cash balance (by bank account)
2. Accounts receivable (total, overdue)
3. Accounts payable (total, due soon)
4. P&L summary (current month)
5. Expense breakdown (by category)
6. Budget vs Actual

### 6.9.2 Standard Reports

#### A. Sales Reports
1. Sales Register (all invoices)
2. Sales by Product/Category/Brand
3. Sales by Customer/Territory/Rep
4. Sales Trend (daily, monthly, yearly)
5. Sales vs Target
6. Customer Analysis (top customers, customer profitability)
7. Product Profitability

#### B. Purchase Reports
1. Purchase Register (all GRNs)
2. Purchase by Supplier
3. Purchase by Product
4. Purchase Trend
5. Supplier Performance

#### C. Inventory Reports
1. Stock Summary (by warehouse, product)
2. Stock Movement (receipts, issues)
3. Stock Ageing
4. Expiry Report
5. Reorder List
6. Stock Valuation
7. ABC Analysis

#### D. Financial Reports
1. Trial Balance
2. Balance Sheet
3. Profit & Loss Statement
4. Cash Flow Statement
5. Accounts Receivable Ageing
6. Accounts Payable Ageing
7. Bank Reconciliation
8. VAT Report (Mushak-9.1)
9. Budget vs Actual

#### E. HR Reports
1. Employee List
2. Attendance Summary
3. Leave Report
4. Payroll Sheet
5. Provident Fund Report

### 6.9.3 Custom Report Builder
**Requirements:**
1. **Report Designer:**
   - Drag-and-drop interface
   - Select tables/fields
   - Apply filters, sorting, grouping
   - Add calculations (sum, average, count)

2. **Report Formats:**
   - PDF
   - Excel
   - CSV

3. **Report Scheduling:**
   - Schedule reports (daily, weekly, monthly)
   - Email to recipients

---

## 7. Technical Requirements

### 7.1 Technology Stack

#### A. Frontend
**Requirements:**
1. **Framework:** React.js or Vue.js
2. **UI Library:** Material-UI or Ant Design
3. **State Management:** Redux or Vuex
4. **Build Tool:** Vite
5. **Language:** TypeScript (preferred) or JavaScript

**Justification:**
- React/Vue: Modern, component-based, large community
- Material-UI/Ant Design: Professional UI components out-of-the-box
- Vite: Fast HMR, modern build tool
- TypeScript: Type safety, better maintainability for large codebase

#### B. Backend
**Requirements:**
1. **Framework:** Node.js (Express.js) or Python (Django/FastAPI)
2. **Language:** JavaScript/TypeScript or Python
3. **API:** RESTful API
4. **Authentication:** JWT (JSON Web Token)

**Justification:**
- Node.js: Same language as frontend (if using TypeScript), fast, async
- Python: Rich ecosystem, great for data processing, ERP libraries available
- Express/FastAPI: Lightweight, flexible
- JWT: Stateless, scalable authentication

#### C. Database
**Requirements:**
1. **RDBMS:** PostgreSQL (preferred) or MySQL
2. **ORM:** Sequelize (Node.js) or SQLAlchemy (Python)
3. **Database Design:** Normalized (3NF) with appropriate indexing

**Justification:**
- PostgreSQL: Open-source, robust, supports JSON, advanced features
- MySQL: Widely used, good performance
- ORM: Abstraction, easier migrations, better security (SQL injection prevention)

#### D. Development Environment
**Requirements:**
1. **OS:** Linux (Ubuntu 22.04 or similar)
2. **IDE:** VSCode
3. **Extensions:**
   - ESLint / Prettier (code formatting)
   - TypeScript/JavaScript language support
   - Python language support (if using Python)
   - GitLens (version control)
   - Database client (PostgreSQL, MySQL)
4. **Version Control:** Git (GitHub or GitLab)

#### E. Local Development Server
**Requirements:**
1. **Development Server:** Node.js dev server or Python development server
2. **HMR:** Hot Module Replacement enabled (Vite supports this)
3. **Database:** Local PostgreSQL/MySQL server
4. **Browser:** Chrome/Firefox with developer tools

### 7.2 System Architecture

#### A. High-Level Architecture
```
┌─────────────────────────────────────────────────────┐
│                  Client Layer                       │
│  - Desktop Browser (Admin, Managers)                │
│  - Mobile Browser (Sales Team)                      │
│  - Mobile App (Sales Team - optional Phase 2)      │
└────────────────┬────────────────────────────────────┘
                 │
                 │ HTTPS
                 │
┌────────────────▼────────────────────────────────────┐
│             Application Layer                       │
│  - Frontend (React/Vue + Vite)                     │
│  - RESTful API (Express.js/FastAPI)                │
│  - Business Logic                                   │
│  - Authentication & Authorization                   │
└────────────────┬────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────┐
│              Data Layer                             │
│  - PostgreSQL/MySQL Database                        │
│  - File Storage (Documents, Images)                 │
│  - Cache (Redis - optional for performance)        │
└─────────────────────────────────────────────────────┘
```

#### B. Module Structure
```
smart-distribution-erp/
│
├── frontend/                 # Frontend application
│   ├── src/
│   │   ├── components/       # Reusable UI components
│   │   ├── pages/            # Page components
│   │   ├── modules/          # Module-specific components
│   │   │   ├── lc/
│   │   │   ├── purchase/
│   │   │   ├── inventory/
│   │   │   ├── sales/
│   │   │   ├── finance/
│   │   │   └── hr/
│   │   ├── services/         # API services
│   │   ├── utils/            # Utility functions
│   │   └── App.tsx
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
│
├── backend/                  # Backend application
│   ├── src/
│   │   ├── controllers/      # Request handlers
│   │   ├── models/           # Database models
│   │   ├── routes/           # API routes
│   │   ├── services/         # Business logic
│   │   ├── middleware/       # Auth, validation, etc.
│   │   └── app.ts
│   ├── database/
│   │   ├── migrations/       # Database migrations
│   │   └── seeders/          # Seed data
│   ├── package.json
│   └── tsconfig.json
│
├── database/                 # Database scripts
│   ├── schema/
│   └── stored_procedures/
│
├── docs/                     # Documentation (Markdown)
│   ├── user_guide.md
│   ├── admin_guide.md
│   ├── api_docs.md
│   └── developer_guide.md
│
├── tests/                    # Test suites
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── docker-compose.yml        # Docker setup (optional)
└── README.md
```

### 7.3 Database Design Principles

#### A. Naming Conventions
1. **Tables:** Lowercase, underscores (e.g., `sales_orders`, `lc_applications`)
2. **Columns:** Lowercase, underscores (e.g., `customer_name`, `unit_price`)
3. **Primary Keys:** `id` (bigint, auto-increment)
4. **Foreign Keys:** `<table_name>_id` (e.g., `customer_id`, `warehouse_id`)
5. **Timestamps:** `created_at`, `updated_at`, `deleted_at` (for soft delete)

#### B. Indexing Strategy
1. **Primary Keys:** Automatically indexed
2. **Foreign Keys:** Index on all foreign keys
3. **Frequently Queried Columns:** Status, dates, customer_id, product_id
4. **Composite Indexes:** For multi-column queries (e.g., warehouse_id + product_id)

#### C. Data Types
1. **IDs:** BIGINT (for scalability)
2. **Money:** DECIMAL(15, 2) (avoid FLOAT/DOUBLE)
3. **Quantities:** DECIMAL(10, 3)
4. **Dates:** DATE or TIMESTAMP
5. **Text:** VARCHAR(length) or TEXT
6. **JSON:** JSON or JSONB (PostgreSQL) for flexible data

#### D. Audit Trail
**Requirements:**
Every transactional table must have:
- `created_by` (user ID who created)
- `created_at` (timestamp)
- `updated_by` (user ID who last updated)
- `updated_at` (timestamp)
- `deleted_at` (for soft delete)

### 7.4 Performance Requirements

#### A. Response Time
1. **Page Load:** <2 seconds (90% of pages)
2. **API Requests:** <500ms (90% of requests)
3. **Reports:** <5 seconds (simple reports), <30 seconds (complex reports)
4. **Dashboard:** <2 seconds

#### B. Concurrency
1. **Concurrent Users:** Support 50-100 concurrent users
2. **Database Connections:** Connection pooling (max 50 connections)

#### C. Scalability
1. **Database:** Optimized queries, proper indexing
2. **Application:** Stateless design (for horizontal scaling)
3. **File Storage:** Cloud storage (optional future)

### 7.5 Security Requirements

#### A. Authentication
1. **User Login:** Username/Email + Password
2. **Password Policy:**
   - Minimum 8 characters
   - At least 1 uppercase, 1 lowercase, 1 number, 1 special character
   - Password expiry: 90 days
   - Password history: Cannot reuse last 5 passwords
3. **Session Management:**
   - JWT token with 24-hour expiry
   - Refresh token mechanism
   - Auto-logout after 30 minutes of inactivity

#### B. Authorization
1. **Role-Based Access Control (RBAC):**
   - Predefined roles (Admin, Manager, User, etc.)
   - Role-to-permission mapping
   - User-to-role assignment
2. **Module-Level Permissions:**
   - View, Create, Edit, Delete, Approve
3. **Data-Level Permissions:**
   - Users can only see data for their assigned warehouse/territory/department

#### C. Data Encryption
1. **In Transit:** HTTPS (SSL/TLS)
2. **At Rest:** Database encryption (if sensitive data like bank accounts)
3. **Password Hashing:** bcrypt or Argon2

#### D. Audit Log
1. **Log All Actions:**
   - User login/logout
   - Create, update, delete operations
   - Approval actions
   - Data export
2. **Log Details:**
   - Who (user ID, username)
   - What (action, module, record ID)
   - When (timestamp)
   - Where (IP address)
   - Old value vs New value (for updates)

#### E. Data Backup
1. **Database Backup:**
   - Daily full backup
   - Incremental backup (every 6 hours)
   - Backup retention: 30 days
   - Offsite backup storage
2. **File Backup:**
   - Documents, images
   - Same schedule as database

### 7.6 Browser Support
**Requirements:**
- Chrome (latest 2 versions)
- Firefox (latest 2 versions)
- Safari (latest 2 versions)
- Edge (latest 2 versions)
- Mobile: Chrome Mobile, Safari Mobile

---

## 8. System Integration Requirements

### 8.1 E-commerce Platform Integration
**Priority:** HIGH

#### Requirements:
1. **Platform APIs:**
   - Integrate with Rokomari, Foodpanda, Othoba, Daraz APIs
   - OAuth authentication

2. **Data Sync:**
   - Real-time inventory sync (every 15 minutes)
   - Order import (every 5 minutes)
   - Order status update

3. **Webhook Support:**
   - Receive webhook for new order
   - Receive webhook for order cancellation

### 8.2 Bank Integration
**Priority:** MEDIUM

#### Requirements:
1. **Bank API Integration (Future):**
   - Some banks in Bangladesh offer APIs for:
     - Balance inquiry
     - Transaction list
     - Payment initiation

2. **Bank Statement Import:**
   - Import CSV/Excel bank statements
   - Auto-matching with book entries

### 8.3 Bangladesh Bank Exchange Rate API
**Priority:** HIGH

#### Requirements:
- Integrate with Bangladesh Bank API for exchange rates
- Auto-update exchange rates daily
- Fallback: Manual entry if API unavailable

### 8.4 SMS Gateway Integration
**Priority:** MEDIUM

#### Requirements:
1. **SMS Notifications:**
   - Order confirmation to customer
   - Delivery notification
   - Payment receipt
   - Alerts (LC expiry, payment due)

2. **SMS Providers:**
   - BulkSMS BD or similar

### 8.5 Email Server
**Priority:** HIGH

#### Requirements:
1. **SMTP Configuration:**
   - Outgoing email server (Gmail, SendGrid, or company SMTP)

2. **Email Templates:**
   - Purchase order email
   - Sales invoice email
   - Payment receipt email
   - Alerts and notifications

### 8.6 Barcode Scanner Integration
**Priority:** MEDIUM

#### Requirements:
- Support USB/Bluetooth barcode scanners
- Scan product barcodes (EAN-13, Code-128)
- Real-time inventory update

### 8.7 Biometric Device Integration
**Priority:** LOW (Phase 2)

#### Requirements:
- Integrate with fingerprint/face recognition devices for attendance
- SDK provided by device vendor

---

## 9. Reporting & Analytics Requirements

### 9.1 Report Generation
**Requirements:**
1. **Report Formats:**
   - PDF (for printing)
   - Excel (for further analysis)
   - CSV (for data export)

2. **Report Features:**
   - Parameterized (select date range, warehouse, etc.)
   - Sorting, grouping
   - Subtotals, grand totals
   - Charts and graphs

### 9.2 Data Export
**Requirements:**
1. **Export Options:**
   - Export to Excel (for all grids/tables)
   - Export to CSV
   - Export to PDF

2. **Large Data Handling:**
   - Background export for large datasets (>10,000 rows)
   - Email report when ready

### 9.3 Scheduled Reports
**Requirements:**
1. **Report Scheduling:**
   - Schedule daily, weekly, monthly reports
   - Email to recipients
   - Example: Daily sales report emailed every morning at 9 AM

---

## 10. Security & Access Control

### 10.1 User Roles
**Predefined Roles:**
1. **Super Admin:** Full access (owner, IT admin)
2. **Finance Manager:** Full access to finance module
3. **Purchase Manager:** Full access to purchase, LC, supplier
4. **Sales Manager:** Full access to sales, customer
5. **Warehouse Manager:** Full access to inventory, warehouse
6. **Production Manager:** Full access to manufacturing
7. **HR Manager:** Full access to HR, payroll
8. **Sales Representative:** Limited access (mobile app, view stock, create orders)
9. **Accountant:** Finance module (no approval)
10. **Warehouse Staff:** Inventory transactions (no approval)

### 10.2 Permission Matrix
**Example:**

| Role | Module | View | Create | Edit | Delete | Approve |
|------|--------|------|--------|------|--------|---------|
| Super Admin | All | ✓ | ✓ | ✓ | ✓ | ✓ |
| Finance Manager | Finance | ✓ | ✓ | ✓ | ✓ | ✓ |
| Purchase Manager | Purchase, LC | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sales Manager | Sales | ✓ | ✓ | ✓ | ✓ | ✓ |
| Warehouse Manager | Inventory | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sales Rep | Sales | ✓ (own) | ✓ | ✓ (own) | ✗ | ✗ |

---

## 11. Data Migration & Implementation

### 11.1 Data Migration Plan

#### A. Legacy Data Assessment
**Requirements:**
1. **Data Sources:**
   - Excel files (current system)
   - Paper records (for old data)
   - E-commerce platform data

2. **Data Cleanup:**
   - Remove duplicates
   - Standardize formats (dates, phone numbers)
   - Validate data (check for errors)

#### B. Migration Scope
**Phase 1 (Critical):**
1. **Master Data:**
   - Customers (name, address, contact, credit terms)
   - Suppliers (name, address, contact, payment terms)
   - Products (SKU, name, price, category)
   - Chart of Accounts

2. **Opening Balances:**
   - Customer opening balance (outstanding invoices)
   - Supplier opening balance (outstanding payables)
   - Inventory opening stock (quantity, value)
   - Bank opening balance
   - GL opening balance

**Phase 2 (Historical):**
1. **Transactional Data:**
   - Sales invoices (last 12 months)
   - Purchase invoices (last 12 months)

#### C. Migration Process
1. **Data Extraction:** Export from Excel to CSV
2. **Data Transformation:** Clean, format, validate
3. **Data Loading:** Import into new ERP (via import tool)
4. **Data Validation:** Verify completeness and accuracy
5. **User Acceptance Testing:** Users verify data

### 11.2 Implementation Timeline

#### Phase 1: Foundation (Months 1-4)
**Modules:**
- User management, roles, permissions
- Product master, customer master, supplier master
- Chart of Accounts
- Basic inventory (stock in, stock out)

**Milestones:**
- Month 1: Database design, initial setup
- Month 2: Master data modules complete
- Month 3: Inventory module complete
- Month 4: User acceptance testing (UAT), data migration

#### Phase 2: Operations (Months 5-8)
**Modules:**
- Purchase management (PO, GRN, invoice)
- Sales management (quotation, SO, invoice)
- Basic finance (GL, AP, AR)

**Milestones:**
- Month 5: Purchase module complete
- Month 6: Sales module complete
- Month 7: Finance module complete
- Month 8: UAT, integration testing

#### Phase 3: Import & Manufacturing (Months 9-12)
**Modules:**
- Letter of Credit (LC) management
- Landing cost calculation
- Manufacturing/assembly (BOM, work order)

**Milestones:**
- Month 9: LC module complete
- Month 10: Landing cost module complete
- Month 11: Manufacturing module complete
- Month 12: UAT, final integration testing

#### Phase 4: Advanced Features (Months 13-16)
**Modules:**
- Bank reconciliation
- Advanced reports and dashboards
- Mobile app for sales team
- E-commerce integration

**Milestones:**
- Month 13: Bank reconciliation, reports
- Month 14: Dashboard development
- Month 15: Mobile app development
- Month 16: E-commerce integration, final UAT

#### Phase 5: Go-Live (Month 17)
- Parallel run (old system + new ERP)
- Final data migration
- User training
- Go-live
- Post-go-live support

---

## 12. Training & Support Requirements

### 12.1 User Training

#### A. Training Plan
1. **Training Audience:**
   - Super Admins (IT team): 5 days
   - Module Admins (Finance, Purchase, Sales, Warehouse, HR): 3 days per module
   - End Users (Sales reps, accountants, warehouse staff): 2 days

2. **Training Format:**
   - Instructor-led training (in-person)
   - Hands-on practice (with sample data)
   - Training videos (recorded for future reference)
   - User manuals (PDF)

3. **Training Modules:**
   - Module 1: System overview, navigation
   - Module 2: Master data setup
   - Module 3: Purchase management
   - Module 4: Sales management
   - Module 5: Inventory management
   - Module 6: Finance management
   - Module 7: LC & Landing cost
   - Module 8: Manufacturing
   - Module 9: Reports and dashboards

#### B. Training Materials
1. **User Manuals:**
   - System administrator guide
   - Module-specific user guides
   - FAQ document

2. **Video Tutorials:**
   - How to create a purchase order
   - How to create a sales invoice
   - How to perform stock transfer
   - Etc.

3. **Quick Reference Guides:**
   - One-page guides for common tasks

### 12.2 Post-Implementation Support

#### A. Support Levels
1. **Level 1 (Helpdesk):**
   - Email support: [email protected]
   - Phone support: Dedicated hotline
   - Response time: Within 4 hours (business hours)

2. **Level 2 (Technical Support):**
   - Bug fixes
   - Performance issues
   - Response time: Within 24 hours

3. **Level 3 (Developer Support):**
   - Critical bugs
   - System down
   - Response time: Immediate

#### B. Support Duration
- **Go-Live Support:** 1 month intensive support (on-site if needed)
- **Warranty Period:** 6 months free bug fixes
- **Annual Maintenance:** Ongoing support contract (optional)

---

## 13. Timeline & Phased Implementation

### 13.1 Development Phases

#### Phase 1: Foundation (Months 1-4)
**Objective:** Build core infrastructure and master data modules

**Deliverables:**
1. Database schema design and creation
2. User authentication and authorization
3. Role-based access control
4. Master data modules:
   - Product master
   - Customer master
   - Supplier master
   - Warehouse master
   - Chart of Accounts
5. Basic inventory module:
   - Stock in (GRN)
   - Stock out (GIN)
   - Stock transfer
   - Stock adjustment
6. Dashboard framework

**Resources:**
- 1 Full-Stack Developer
- Part-time Business Analyst (Smart Distribution team member)

**Testing:**
- Unit testing
- Integration testing (master data ↔ inventory)

**End-of-Phase Deliverable:**
- Working prototype with master data and basic inventory

---

#### Phase 2: Operations (Months 5-8)
**Objective:** Build operational modules for daily transactions

**Deliverables:**
1. Purchase Management:
   - Purchase requisition
   - Purchase order
   - Goods receipt (GRN)
   - Purchase invoice
   - Supplier payments

2. Sales Management:
   - Sales quotation
   - Sales order
   - Delivery order
   - Sales invoice
   - Customer payments

3. Basic Finance:
   - General ledger (GL)
   - Accounts payable (AP)
   - Accounts receivable (AR)
   - Bank accounts
   - Cash management

4. Approval workflows (for PO, SO, payments)

**Testing:**
- Unit testing
- Integration testing (purchase ↔ inventory, sales ↔ inventory, finance)
- User acceptance testing (UAT) with selected users

**End-of-Phase Deliverable:**
- Fully functional purchase, sales, and basic finance modules

---

#### Phase 3: Import & Manufacturing (Months 9-12)
**Objective:** Build specialized modules for import and manufacturing

**Deliverables:**
1. Letter of Credit (LC) Management:
   - LC application
   - LC opening
   - LC amendment
   - LC payment
   - LC documents
   - LC reports

2. Landing Cost Calculation:
   - Cost component configuration
   - Estimated landing cost
   - Actual landing cost
   - Cost allocation
   - Costing reports

3. Manufacturing/Assembly:
   - Bill of Materials (BOM)
   - Production order (Work order)
   - Material requirement planning (MRP)
   - Production execution
   - Finished goods receipt
   - Manufacturing reports

**Testing:**
- Unit testing
- Integration testing (LC ↔ purchase ↔ landing cost ↔ inventory)
- Manufacturing ↔ inventory ↔ costing
- UAT with finance, purchase, and production teams

**End-of-Phase Deliverable:**
- Fully functional LC, landing cost, and manufacturing modules

---

#### Phase 4: Advanced Features (Months 13-16)
**Objective:** Build advanced features and integrations

**Deliverables:**
1. Bank Reconciliation:
   - Bank statement import
   - Auto-matching
   - Reconciliation reports

2. Advanced Reports & Dashboards:
   - Executive dashboard
   - Sales dashboard
   - Inventory dashboard
   - Finance dashboard
   - Custom report builder

3. Mobile App for Sales Team:
   - Customer list
   - Place order
   - Real-time stock check
   - Payment collection
   - Daily call report (DCR)
   - Offline mode

4. E-commerce Integration:
   - API integration with Rokomari, Foodpanda, Othoba, Daraz
   - Order sync
   - Inventory sync
   - Order fulfillment

**Testing:**
- UAT for all new features
- Performance testing (load testing)
- Security testing

**End-of-Phase Deliverable:**
- Fully featured ERP with mobile app and e-commerce integration

---

#### Phase 5: Go-Live (Month 17)
**Objective:** Final preparation and go-live

**Activities:**
1. **Parallel Run (2 weeks):**
   - Run new ERP alongside old system
   - Compare outputs (invoices, reports)
   - Identify and fix any discrepancies

2. **Final Data Migration:**
   - Migrate all master data
   - Migrate opening balances
   - Migrate recent transactions (if not already done)

3. **User Training:**
   - Final training for all users
   - Refresher training
   - Q&A sessions

4. **Go-Live:**
   - Cutover weekend (Friday night to Sunday)
   - Switch to new ERP (Monday morning)
   - On-site support for 1 week

5. **Post-Go-Live Support:**
   - Intensive support for 1 month
   - Bug fixes (if any)
   - Performance tuning

**End-of-Phase Deliverable:**
- Fully operational ERP system in production

---

### 13.2 Detailed Timeline (Gantt Chart)

```
Month | Phase           | Key Activities
------|-----------------|------------------------------------------------
1     | Phase 1         | Database design, setup, authentication
2     | Phase 1         | Master data modules (Product, Customer, Supplier)
3     | Phase 1         | Inventory module (Stock in, out, transfer)
4     | Phase 1         | UAT, data migration (master data)
------|-----------------|------------------------------------------------
5     | Phase 2         | Purchase module (PR, PO, GRN, Invoice)
6     | Phase 2         | Sales module (Quotation, SO, Delivery, Invoice)
7     | Phase 2         | Finance module (GL, AP, AR, Bank)
8     | Phase 2         | UAT, integration testing
------|-----------------|------------------------------------------------
9     | Phase 3         | LC management module
10    | Phase 3         | Landing cost calculation module
11    | Phase 3         | Manufacturing/assembly module (BOM, Work Order)
12    | Phase 3         | UAT, integration testing
------|-----------------|------------------------------------------------
13    | Phase 4         | Bank reconciliation, advanced reports
14    | Phase 4         | Dashboards development
15    | Phase 4         | Mobile app development
16    | Phase 4         | E-commerce integration, UAT
------|-----------------|------------------------------------------------
17    | Phase 5         | Parallel run, final data migration, go-live
18    | Post-Go-Live    | Post-go-live support, stabilization
```

---

## 14. Success Criteria & KPIs

### 14.1 Technical Success Criteria
1. **System Stability:**
   - 99% uptime during business hours
   - Zero critical bugs in production (after go-live + 1 month)

2. **Performance:**
   - Page load time <2 seconds (90% of pages)
   - API response time <500ms (90% of requests)
   - Support 50-100 concurrent users without performance degradation

3. **Data Accuracy:**
   - 99%+ data accuracy (inventory, finance)
   - Zero data loss

4. **User Adoption:**
   - 90% of users actively using the system (daily/weekly)
   - <5% of transactions processed outside the system (manual workarounds)

### 14.2 Business Success Criteria

#### A. Import Management
1. **LC Processing Time:** Reduce from 7 days to 3 days (57% reduction)
2. **Landing Cost Accuracy:** 95%+ accuracy in estimated vs actual landing cost (within 5% variance)
3. **Document Management:** 100% digital, zero lost documents

#### B. Inventory Management
1. **Inventory Accuracy:** 99%+ (physical count vs system)
2. **Stockouts:** Reduce stockouts for A-class items by 80% (near-zero)
3. **Inventory Turnover:** Increase by 30% (from current 4x to 5.2x annually)
4. **Carrying Cost:** Reduce by 20% (through better demand forecasting)

#### C. Sales & Distribution
1. **Sales Team Productivity:** 40% increase (measured by orders/rep/day)
2. **Order Processing Time:** Reduce from 2 hours to 15 minutes (87.5% reduction)
3. **Customer Satisfaction:** Improve on-time delivery to 95%+ (from current ~80%)

#### D. Financial Management
1. **Month-End Close:** Reduce from 7-10 days to 2 days
2. **Cash Flow Visibility:** Real-time visibility (vs current 1-week lag)
3. **AR Days:** Reduce Days Sales Outstanding (DSO) by 15% (better collection)
4. **AP Days:** Optimize Days Payable Outstanding (DPO) without damaging supplier relationships

#### E. Manufacturing
1. **Production Lead Time:** Reduce by 40% (through better planning)
2. **Material Wastage:** Reduce by 20% (through accurate BOM and quality control)
3. **Production Cost Visibility:** Real-time cost tracking (vs current end-of-month)

### 14.3 User Satisfaction Metrics
1. **User Training:** 80%+ users feel confident using the system (after training)
2. **System Usability:** System Usability Scale (SUS) score >70 (industry average)
3. **User Feedback:** 4+ star rating (out of 5) in post-implementation survey

### 14.4 Return on Investment (ROI)

#### A. Cost Savings (Estimated Annual)
1. **Labor Cost Savings:** BDT 2,000,000/year
   - Reduced manual data entry (5 FTE worth of work)
   - Reduced month-end accounting work (2 FTE worth of work)

2. **Inventory Carrying Cost Savings:** BDT 1,500,000/year
   - Reduced inventory (30% reduction)
   - Better demand forecasting

3. **Reduced Stockouts:** BDT 1,000,000/year
   - Increased sales (no stockouts for A-class items)

4. **Process Efficiency:** BDT 500,000/year
   - Faster order processing
   - Reduced errors, rework

**Total Annual Savings:** BDT 5,000,000 (~USD 45,000)

#### B. Implementation Cost (Estimated)
1. **Development Cost:** BDT 3,000,000 (solo developer, 17 months @ BDT 175,000/month)
2. **Infrastructure:** BDT 300,000 (server, licenses, etc.)
3. **Training & Support:** BDT 200,000

**Total Implementation Cost:** BDT 3,500,000 (~USD 32,000)

#### C. ROI Calculation
- **Payback Period:** 8.4 months (BDT 3,500,000 / BDT 5,000,000 * 12)
- **ROI (Year 1):** 43% ((BDT 5,000,000 - BDT 3,500,000) / BDT 3,500,000 * 100)
- **ROI (3 Years):** 329% ((BDT 15,000,000 - BDT 3,500,000) / BDT 3,500,000 * 100)

---

## 15. Appendices

### Appendix A: Database Schema (Key Tables)

#### A.1 Master Data Tables
```sql
-- users
users (id, username, email, password_hash, role_id, is_active, created_at, updated_at)

-- roles
roles (id, role_name, description)

-- permissions
permissions (id, permission_name, module, action)

-- role_permissions
role_permissions (id, role_id, permission_id)

-- products
products (id, sku, product_name, category_id, brand_id, uom, barcode, hs_code, 
          cost_method, standard_cost, reorder_level, reorder_qty, max_stock_level, 
          safety_stock, lead_time_days, is_batch_tracked, is_expiry_tracked, 
          is_active, created_at, updated_at)

-- customers
customers (id, customer_code, customer_name, customer_type, credit_limit, 
           credit_terms, payment_terms, address, city, country, phone, email, 
           tax_id, territory_id, sales_rep_id, is_active, created_at, updated_at)

-- suppliers
suppliers (id, supplier_code, supplier_name, address, city, country, phone, email, 
           tax_id, payment_terms, preferred_currency, bank_account, is_active, 
           created_at, updated_at)

-- warehouses
warehouses (id, warehouse_code, warehouse_name, warehouse_type, address, city, 
            manager_id, is_active, created_at, updated_at)
```

#### A.2 Inventory Tables
```sql
-- inventory_stock
inventory_stock (id, warehouse_id, product_id, batch_no, lot_no, expiry_date, 
                 quantity, unit_cost, total_value, location_id, created_at, updated_at)

-- inventory_transactions
inventory_transactions (id, transaction_type, transaction_no, transaction_date, 
                        warehouse_id, product_id, batch_no, quantity, unit_cost, 
                        reference_type, reference_id, created_by, created_at)

-- stock_transfers
stock_transfers (id, transfer_no, transfer_date, from_warehouse_id, to_warehouse_id, 
                 status, requested_by, approved_by, created_at, updated_at)

-- stock_transfer_items
stock_transfer_items (id, transfer_id, product_id, batch_no, quantity, received_quantity)
```

#### A.3 Purchase Tables
```sql
-- purchase_orders
purchase_orders (id, po_no, po_date, supplier_id, currency, exchange_rate, 
                 payment_terms, delivery_terms, shipment_terms, total_amount, 
                 status, requires_lc, created_by, approved_by, created_at, updated_at)

-- purchase_order_items
purchase_order_items (id, po_id, product_id, quantity, unit_price, total_price, 
                      hs_code, expected_delivery_date)

-- goods_receipts
goods_receipts (id, grn_no, grn_date, po_id, supplier_id, warehouse_id, 
                total_amount, status, received_by, created_at, updated_at)

-- goods_receipt_items
goods_receipt_items (id, grn_id, po_item_id, product_id, batch_no, lot_no, 
                     expiry_date, quantity_ordered, quantity_received, 
                     unit_cost, total_cost, qc_status)
```

#### A.4 Sales Tables
```sql
-- sales_orders
sales_orders (id, so_no, so_date, customer_id, currency, exchange_rate, 
              payment_terms, delivery_date, delivery_address, total_amount, 
              status, created_by, approved_by, created_at, updated_at)

-- sales_order_items
sales_order_items (id, so_id, product_id, quantity, unit_price, discount, 
                   tax_rate, tax_amount, total_price, warehouse_id)

-- sales_invoices
sales_invoices (id, invoice_no, invoice_date, so_id, customer_id, 
                total_amount, tax_amount, grand_total, payment_status, 
                due_date, created_by, created_at, updated_at)

-- sales_invoice_items
sales_invoice_items (id, invoice_id, so_item_id, product_id, batch_no, 
                     quantity, unit_price, discount, tax_rate, total_price)
```

#### A.5 LC Tables
```sql
-- lc_applications
lc_applications (id, lc_no, lc_date, po_id, supplier_id, bank_id, 
                 lc_amount, lc_currency, exchange_rate, lc_type, 
                 payment_terms, shipment_terms, latest_shipment_date, 
                 lc_expiry_date, margin_amount, status, 
                 requested_by, approved_by, created_at, updated_at)

-- lc_amendments
lc_amendments (id, lc_id, amendment_no, amendment_date, amendment_type, 
               old_value, new_value, reason, bank_charges, 
               status, requested_by, approved_by, created_at)

-- lc_documents
lc_documents (id, lc_id, document_type, document_no, document_date, 
              document_file_path, uploaded_by, created_at)

-- lc_payments
lc_payments (id, lc_id, payment_date, payment_amount, payment_currency, 
             exchange_rate, bank_charges, interest_charges, 
             bank_account_id, created_by, created_at)
```

#### A.6 Landing Cost Tables
```sql
-- landing_costs
landing_costs (id, shipment_no, shipment_date, po_id, lc_id, 
               fob_value, freight, insurance, customs_duty, 
               regulatory_duty, supplementary_duty, vat, ait, atv, 
               clearance_charges, transport_charges, bank_charges, 
               other_charges, total_landing_cost, 
               allocation_method, status, created_by, created_at, updated_at)

-- landing_cost_allocations
landing_cost_allocations (id, landing_cost_id, product_id, quantity, 
                          fob_cost, allocated_charges, total_cost, 
                          unit_cost)
```

#### A.7 Manufacturing Tables
```sql
-- boms (Bill of Materials)
boms (id, product_id, bom_version, effective_date, is_active, 
      standard_cost, created_by, created_at, updated_at)

-- bom_items
bom_items (id, bom_id, component_product_id, quantity, uom, 
           scrap_factor, component_type)

-- work_orders
work_orders (id, wo_no, wo_date, product_id, bom_id, quantity_to_produce, 
             warehouse_id, planned_start_date, planned_finish_date, 
             actual_start_date, actual_finish_date, status, 
             created_by, approved_by, created_at, updated_at)

-- work_order_materials
work_order_materials (id, wo_id, bom_item_id, product_id, 
                      quantity_required, quantity_issued, batch_no)

-- work_order_production
work_order_production (id, wo_id, production_date, quantity_produced, 
                       quantity_rejected, batch_no, lot_no, expiry_date, 
                       operator_id, created_at)
```

#### A.8 Finance Tables
```sql
-- chart_of_accounts
chart_of_accounts (id, account_code, account_name, account_type, 
                   parent_id, level, is_active, created_at, updated_at)

-- journal_entries
journal_entries (id, journal_no, journal_date, journal_type, reference_type, 
                 reference_id, narration, total_debit, total_credit, 
                 status, posted_by, posted_at, created_by, created_at)

-- journal_entry_lines
journal_entry_lines (id, journal_id, account_id, debit, credit, 
                     narration, cost_center_id)

-- accounts_payable
accounts_payable (id, ap_no, ap_date, supplier_id, invoice_no, invoice_date, 
                  amount, currency, exchange_rate, due_date, payment_status, 
                  reference_type, reference_id, created_at)

-- accounts_receivable
accounts_receivable (id, ar_no, ar_date, customer_id, invoice_id, 
                     amount, currency, exchange_rate, due_date, payment_status, 
                     created_at)

-- bank_accounts
bank_accounts (id, account_no, bank_name, branch_name, account_type, 
               currency, current_balance, is_active, created_at, updated_at)

-- bank_transactions
bank_transactions (id, bank_account_id, transaction_date, transaction_type, 
                   reference_no, amount, narration, balance_after, 
                   created_by, created_at)
```

---

### Appendix B: Glossary of Terms

| Term | Definition |
|------|------------|
| **BDT** | Bangladeshi Taka (currency) |
| **BOM** | Bill of Materials - list of components required to manufacture a product |
| **COGS** | Cost of Goods Sold |
| **FEFO** | First Expiry First Out - inventory management method for perishable goods |
| **FIFO** | First In First Out - inventory costing method |
| **FOB** | Free On Board - shipping term where seller's responsibility ends when goods are loaded on ship |
| **GRN** | Goods Receipt Note - document confirming receipt of goods |
| **HS Code** | Harmonized System Code - international product classification for customs |
| **LC** | Letter of Credit - bank guarantee for international trade |
| **MRP** | Material Requirement Planning - system to calculate material needs for production |
| **P&L** | Profit & Loss Statement |
| **SKU** | Stock Keeping Unit - unique product identifier |
| **UOM** | Unit of Measure (e.g., pieces, kg, liter) |
| **VAT** | Value Added Tax - 15% in Bangladesh |
| **3PL** | Third Party Logistics - external warehouse/delivery service |

---

### Appendix C: Sample Workflows

#### C.1 Import Purchase Workflow (with LC)
```
1. Purchase Requisition (PR)
   ↓
2. Purchase Order (PO) created
   ↓
3. LC Application created (linked to PO)
   ↓
4. LC Approval (Finance Director)
   ↓
5. LC opened at Bank
   ↓
6. Goods shipped by Supplier
   ↓
7. Shipping documents received
   ↓
8. Landing Cost calculation (estimated)
   ↓
9. Customs clearance
   ↓
10. Goods Receipt (GRN) at Warehouse
   ↓
11. Landing Cost finalized (actual)
   ↓
12. Inventory updated with final cost
   ↓
13. LC Payment at maturity
   ↓
14. LC Closure
```

#### C.2 Manufacturing Workflow
```
1. Sales Order received (or forecast)
   ↓
2. Production Order (Work Order) created
   ↓
3. Material Requirement Planning (MRP) run
   ↓
4. Check raw material availability
   ↓
5. Purchase Requisition (if shortage)
   ↓
6. Work Order Approval
   ↓
7. Material Issuance to production floor
   ↓
8. Production Start
   ↓
9. In-process Quality Control
   ↓
10. Production Complete
   ↓
11. Final Quality Inspection
   ↓
12. Finished Goods Receipt
   ↓
13. Production Cost Calculation
   ↓
14. Inventory updated
```

---

### Appendix D: References

1. **Bangladesh Bank:** Exchange rate API, import regulations
   - Website: https://www.bb.org.bd

2. **National Board of Revenue (NBR):** VAT, customs duty rates
   - Website: https://nbr.gov.bd

3. **Bangladesh Trade Portal:** Import procedures, documentation
   - Website: https://www.bangladeshtradeportal.gov.bd

4. **ERP Best Practices:**
   - ERPNext documentation (open-source ERP)
   - Odoo documentation (open-source ERP)

5. **Accounting Standards:**
   - Bangladesh Accounting Standards (BAS)
   - International Financial Reporting Standards (IFRS)

---

**End of User Requirements Document**

---

## Document Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Managing Director | ____________ | ____________ | ____________ |
| Finance Director | ____________ | ____________ | ____________ |
| Operations Director | ____________ | ____________ | ____________ |
| Project Lead (Developer) | ____________ | ____________ | ____________ |

---

**Document Control:**
- **Version:** 1.0
- **Created:** December 31, 2025
- **Last Updated:** December 31, 2025
- **Next Review Date:** Quarterly during development
- **Document Owner:** Smart Distribution (Pvt.) Ltd
- **Confidentiality:** Internal Use Only
