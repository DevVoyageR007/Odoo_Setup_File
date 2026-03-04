# END USER MANUAL - COMPLETE GUIDE
## Smart Distribution ERP Implementation
### USER-001 | Phase 6: User Documentation & Training

---

**Document Control**
| Attribute | Details |
|-----------|---------|
| Document ID | USER-001 |
| Version | 1.0 |
| Status | Final |
| Author | Technical Writing Team |
| Date | February 03, 2026 |
| Classification | Internal - User Documentation |

---

## TABLE OF CONTENTS

1. [Getting Started](#1-getting-started)
2. [Sales Module User Guide](#2-sales-module-user-guide)
3. [Purchase Module User Guide](#3-purchase-module-user-guide)
4. [LC Management Module User Guide](#4-lc-management-module-user-guide)
5. [Landing Cost Module User Guide](#5-landing-cost-module-user-guide)
6. [Inventory Module User Guide](#6-inventory-module-user-guide)
7. [Manufacturing Module User Guide](#7-manufacturing-module-user-guide)
8. [Accounting Module User Guide](#8-accounting-module-user-guide)
9. [HR Module User Guide](#9-hr-module-user-guide)
10. [Mobile Sales App User Guide](#10-mobile-sales-app-user-guide)
11. [Reporting and Dashboards](#11-reporting-and-dashboards)
12. [Frequently Asked Questions](#12-frequently-asked-questions)
13. [Glossary of Terms](#13-glossary-of-terms)
14. [Appendices](#14-appendices)

---

## 1. GETTING STARTED

### 1.1 System Login

**Accessing the ERP System:**

1. Open your web browser (Chrome, Firefox, or Edge recommended)
2. Navigate to: `https://erp.smartdistributionbd.com`
3. You will see the login screen:

   [Screenshot: Login screen with email and password fields]

4. Enter your email address (provided by IT)
5. Enter your password
6. Click "Sign In"

> **Note:** First-time users will receive a temporary password via email. You must change it on first login.

### 1.2 Password Management

**Changing Your Password:**

1. Click on your name (top-right corner)
2. Select "Preferences"
3. Click "Change Password"
4. Enter current password
5. Enter new password (minimum 8 characters, include uppercase, lowercase, and number)
6. Confirm new password
7. Click "Change Password"

> **Tip:** Use a strong password and never share it with anyone.

**Password Reset (if forgotten):**

1. Click "Reset Password" on login screen
2. Enter your registered email
3. Check your email for reset link
4. Click link and set new password
5. Contact IT if you don't receive email within 10 minutes

### 1.3 User Interface Overview

The Odoo interface consists of:

[Diagram: Main interface components]

1. **Main Menu** (left sidebar): Access to all modules
2. **Top Bar**: Search, notifications, user menu
3. **Breadcrumbs**: Shows your current location
4. **Action Buttons**: Create, Edit, Save, Discard
5. **View Switcher**: List, Kanban, Form, Graph views

### 1.4 Navigation

**Using the Main Menu:**

- Click any module name to expand its menu
- Click again to collapse
- Click sub-menu item to open function

**Using Search:**

1. Click search box (top bar)
2. Type keyword
3. Press Enter or select from suggestions

**Using Favorites:**

1. Open any screen you use frequently
2. Click star icon (next to view name)
3. Access from "Favorites" in user menu

### 1.5 Basic Operations

**Creating a Record:**

1. Navigate to desired screen
2. Click "Create" button
3. Fill required fields (marked with red)
4. Click "Save"

**Editing a Record:**

1. Open the record
2. Click "Edit"
3. Make changes
4. Click "Save"

**Deleting a Record:**

1. Open the record
2. Click "Action" → "Delete"
3. Confirm deletion

> **Warning:** Deletion cannot be undone. Use archive instead when available.

### 1.6 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Alt + N | Create new record |
| Alt + S | Save record |
| Alt + D | Discard changes |
| Alt + E | Edit record |
| Alt + P | Print |
| Ctrl + F | Search |
| Tab | Next field |
| Shift + Tab | Previous field |

### 1.7 Personal Settings

**Changing Language:**

1. Click your name → Preferences
2. Select language from dropdown
3. Click Save

**Changing Timezone:**

System is set to Asia/Dhaka (Bangladesh Time)

**Notification Preferences:**

1. Go to Preferences
2. Configure email notifications
3. Set discussion notifications

---

## 2. SALES MODULE USER GUIDE

### 2.1 Sales Process Overview

The sales process in Smart Distribution ERP follows this workflow:

```
Lead → Quotation → Sales Order → Delivery → Invoice → Payment
```

### 2.2 Customer Management

**Creating a New Customer:**

1. Navigate to: Sales → Customers → Create
2. Fill customer details:

   **General Information:**
   - Customer Name (required)
   - Company Name (if business customer)
   - Address (Street, City, ZIP)
   - Country (default: Bangladesh)
   
   **Contact Information:**
   - Phone
   - Mobile
   - Email
   - Website
   
   **Sales & Purchase Tab:**
   - Salesperson (assign to field officer)
   - Sales Team
   - Payment Terms
   - Pricelist
   
   **Accounting Tab:**
   - Account Receivable
   - Customer Payment Terms
   - Credit Limit (set by Credit Control)
   
   **Smart Distribution Specific:**
   - Area (Territory)
   - Block
   - Customer Category
   - BIN Number (Business Identification Number)

3. Click "Save"

> **Tip:** Always verify customer BIN for VAT invoice requirements.

**Customer Categories:**

| Category | Description | Credit Terms |
|----------|-------------|--------------|
| Retail | Small shops | Cash on Delivery |
| Distributor | Regional distributors | 15-30 days |
| Corporate | Large organizations | 30-60 days |
| E-commerce | Online platforms | 7-15 days |

### 2.3 Creating Quotations

**Step-by-Step:**

1. Go to: Sales → Quotations → Create
2. Select Customer (or create new)
3. System auto-fills:
   - Customer address
   - Payment terms
   - Pricelist
   - Salesperson

4. Set Quotation Date (default: today)
5. Set Expiry Date (default: 30 days)
6. In "Order Lines" tab, click "Add a product"

   **For each product:**
   - Select Product
   - Description (auto-fills, can edit)
   - Quantity
   - Unit of Measure (UoM)
   - Unit Price (auto-fills from pricelist)
   - Taxes (VAT 15% auto-applies)
   - Discount % (if applicable)
   - Subtotal (auto-calculated)

7. Add more products as needed
8. Check "Total" at bottom
9. Add Terms & Conditions in "Other Information" tab
10. Click "Save"
11. Click "Send by Email" or "Print"

> **Note:** Check customer credit limit before confirming quotation.

**Quotation Status Flow:**

```
Draft → Sent → Confirmed (SO) → Cancelled
```

### 2.4 Confirming Sales Orders

When customer accepts quotation:

1. Open the quotation
2. Review order details
3. Click "Confirm"
4. System:
   - Checks credit limit
   - Creates Sales Order
   - Generates Delivery Order
   - May create Invoice (depending on settings)

> **Warning:** If credit limit exceeded, system will alert Credit Control.

### 2.5 Processing Deliveries

**Viewing Delivery Orders:**

1. Go to: Inventory → Deliveries
2. Filter by "Ready" status
3. Click on delivery to process

**Processing Delivery:**

1. Open Delivery Order
2. Verify products and quantities
3. Click "Check Availability" (reserves stock)
4. Print Picking List for warehouse
5. After physical picking, click "Validate"
6. System reduces stock and updates order status

**Partial Delivery:**

1. Click "Edit"
2. Update "Done" quantities
3. Click "Validate"
4. System creates backorder for remaining items

### 2.6 Creating Invoices

**From Sales Order:**

1. Open confirmed Sales Order
2. Click "Create Invoice"
3. Select:
   - Regular Invoice (all items)
   - Down Payment (percentage)
   - Deduction (negative amount)

4. Click "Create and View Invoices"
5. Review invoice details
6. Click "Validate"
7. Click "Send & Print" or "Print"

**Invoice Components:**

| Field | Description |
|-------|-------------|
| Invoice Date | Date of invoice |
| Due Date | Payment deadline |
| Reference | Sales order reference |
| Products | Items with quantities and prices |
| Untaxed Amount | Before tax |
| VAT (15%) | Value Added Tax |
| Total | Amount due |

### 2.7 Recording Payments

**When Customer Pays:**

1. Open the invoice
2. Click "Register Payment"
3. Select:
   - Payment Method (Cash, Bank, Check, bKash)
   - Amount
   - Payment Date
   - Memo/Note
4. Click "Create Payment"

**Partial Payment:**

Enter partial amount in "Amount" field. Balance remains open.

### 2.8 Managing Sales Returns

**Processing Customer Return:**

1. Go to: Sales → Sales Orders
2. Open original order
3. Click "Return"
4. Select products to return
5. Enter return quantities
6. Select reason (optional)
7. Click "Return"
8. System creates:
   - Return Delivery Order
   - Credit Note (Refund Invoice)
9. Process return receipt in warehouse
10. Validate credit note

### 2.9 Commitment Tracking

**Recording Customer Commitment:**

1. Go to: Sales → Commitments
2. Click "Create"
3. Select Customer
4. Enter:
   - Expected Order Date
   - Products (optional)
   - Expected Amount
   - Notes
5. Assign to Salesperson
6. Set Follow-up Date
7. Click "Save"

**Following Up:**

System reminds on follow-up date. Update status:
- Open → Converted to Order
- Open → Cancelled
- Open → Postponed

### 2.10 Delivery Approval Workflow

**Warehouse Manager Approval:**

1. Sales creates Delivery Order
2. Status: "Waiting Approval"
3. Warehouse Manager reviews:
   - Stock availability
   - Customer credit status
   - Special instructions
4. Approves or Rejects with reason
5. If approved, warehouse proceeds with picking

### 2.11 Sales Reports

**Key Reports:**

1. **Sales by Customer**
   - Sales → Reporting → Sales by Customer
   - Filter by date range
   - Group by month/quarter/year

2. **Sales by Product**
   - Shows top-selling products
   - Filter by category
   - Compare periods

3. **Salesperson Performance**
   - Targets vs Actual
   - Commission calculation
   - Visit statistics

4. **Aged Receivables**
   - Outstanding invoices by age
   - Customer-wise breakdown
   - Collection planning

---

## 3. PURCHASE MODULE USER GUIDE

### 3.1 Purchase Process Overview

```
Requirement → RFQ → Vendor Selection → PO → Receipt → Bill → Payment
```

### 3.2 Vendor Management

**Creating a Vendor:**

1. Purchase → Vendors → Create
2. Fill information:
   - Vendor Name
   - Address
   - Contact details
   - Payment Terms
   - Currency (USD/EUR/BDT)
3. Save

**Vendor Evaluation:**

Track vendor performance:
- On-time delivery %
- Quality rating
- Price competitiveness
- Payment terms

### 3.3 Creating RFQs

**Request for Quotation:**

1. Purchase → Requests for Quotation → Create
2. Select Vendor(s)
3. Add products:
   - Product name
   - Quantity
   - Estimated price
4. Add reference to internal requirement
5. Save and Send by Email

### 3.4 Converting RFQ to Purchase Order

1. Open RFQ
2. Compare vendor responses (if multiple)
3. Click "Confirm Order"
4. System creates Purchase Order

### 3.5 Processing Goods Receipt (GRN)

**When Goods Arrive:**

1. Go to: Inventory → Receipts
2. Find relevant receipt (created from PO)
3. Click "Validate" if all correct
4. Or click "Edit" to adjust quantities
5. Enter:
   - Actual received quantity
   - Batch/Lot number (if applicable)
   - Expiry date (if applicable)
6. Click "Validate"
7. System generates GRN number

> **Important:** Always check physical goods before validating GRN.

### 3.6 Goods Return Receipt (GRR)

**Returning Goods to Vendor:**

1. Go to: Purchase → Purchase Orders
2. Open original PO
3. Click "Return"
4. Select items to return
5. Enter return quantity
6. Select reason:
   - Damaged
   - Wrong item
   - Quality issue
   - Other
7. Create return
8. Process physical return
9. Vendor issues Credit Note

### 3.7 Processing Vendor Bills

**When Invoice Received:**

1. Go to: Purchase → Vendor Bills
2. Click "Create"
3. Select Vendor
4. Enter:
   - Bill Date
   - Reference (vendor invoice number)
   - Products/Amounts
5. Compare with PO and GRN
6. Verify amounts match
7. Click "Validate"
8. Schedule payment

### 3.8 Making Vendor Payments

**Payment Methods:**

1. **LC (Letter of Credit)** - For imports
2. **TT (Telegraphic Transfer)** - For urgent imports
3. **Local Bank Transfer** - For local purchases
4. **Check** - For approved vendors
5. **Cash** - For small purchases (with approval)

**Recording Payment:**

1. Open Vendor Bill
2. Click "Register Payment"
3. Select:
   - Payment Method
   - Amount
   - Date
4. Click "Validate"

---

## 4. LC MANAGEMENT MODULE USER GUIDE

### 4.1 Understanding LC Workflow

Letter of Credit (LC) is a bank guarantee for payment to suppliers. The complete workflow:

```
Purchase Order → LC Application → Bank Issues LC → Supplier Ships → 
Documents to Bank → Payment to Supplier → Documents to Buyer → 
Goods Clearance → LC Closure
```

### 4.2 Creating LC from Purchase Order

**Step-by-Step Process:**

1. Go to: LC Management → Letters of Credit → Create
2. Click "Create from Purchase Order"
3. Select the confirmed PO from list
4. System auto-fills:
   - Supplier name
   - PO number
   - Amount
   - Currency
   - Products

5. Fill LC Details:

   **Basic Information:**
   - LC Number (assigned by bank later, can leave blank)
   - LC Type:
     * Sight LC (payment on document presentation)
     * Usance LC (deferred payment)
     * Back-to-Back LC
   - Issuing Bank (your bank in Bangladesh)
   - Advising Bank (supplier's bank)

   **Amounts and Dates:**
   - LC Value (add 5-10% buffer for charges)
   - Currency (USD/EUR/CNY)
   - Issue Date
   - Expiry Date (usually 2-3 months from issue)
   - Latest Shipment Date
   - Presentation Period (usually 21 days after shipment)

   **Terms and Conditions:**
   - Partial Shipment Allowed? (Yes/No)
   - Transshipment Allowed? (Yes/No)
   - Port of Loading
   - Port of Discharge (Chittagong/Dhaka)
   - Incoterms (FOB, CIF, CFR, etc.)

6. Document Requirements:

   Check required documents:
   - [ ] Commercial Invoice (original + 3 copies)
   - [ ] Bill of Lading (3/3 originals)
   - [ ] Packing List
   - [ ] Certificate of Origin
   - [ ] Insurance Certificate (if CIF)
   - [ ] Inspection Certificate
   - [ ] GSP Certificate (if applicable)
   - [ ] Beneficiary Certificate

7. Save and Submit:
   - Click "Save"
   - Attach bank application form
   - Click "Submit for Approval"

> **Critical:** Always verify expiry date allows sufficient time for shipment and presentation.

### 4.3 LC Amendment

**When to Amend:**

- Increase/decrease value
- Extend expiry date
- Change shipment date
- Modify terms
- Add/remove documents

**Amendment Process:**

1. Open existing LC
2. Click "Amend"
3. Select amendment type:
   - Value Increase
   - Value Decrease
   - Date Extension
   - Terms Change
4. Enter changes
5. Provide reason
6. Submit for approval
7. Bank charges amendment fee
8. Amendment advised to beneficiary

> **Note:** Supplier must agree to amendment before it becomes effective.

### 4.4 Document Upload and Management

**Uploading Documents:**

1. Open LC record
2. Go to "Documents" tab
3. Click "Upload"
4. Select document type:
   - Commercial Invoice
   - Bill of Lading
   - Packing List
   - Certificate of Origin
   - Insurance Certificate
   - Inspection Certificate
   - Other
5. Select file (PDF, JPG, PNG)
6. Enter document details:
   - Number
   - Date
   - Amount
7. Click "Save"

**Document Verification:**

Before accepting documents from bank, verify:
- [ ] Documents consistent with each other
- [ ] No discrepancies in amounts
- [ ] Dates within LC validity
- [ ] Correct beneficiary and applicant names
- [ ] Proper endorsement on B/L

### 4.5 LC Approval Workflow

**Approval Hierarchy:**

1. **Initiator** (Import Officer)
   - Creates LC application
   - Attaches supporting documents
   - Submits for approval

2. **Reviewer** (Import Manager)
   - Reviews application completeness
   - Verifies PO details
   - Checks bank charges
   - Approves/Rejects

3. **Approver** (Finance Director)
   - Reviews credit availability
   - Approves bank charges
   - Final approval

4. **Bank Submission**
   - Approved application sent to bank
   - Bank issues LC
   - LC number assigned

### 4.6 Tracking LC Status

**LC Status Values:**

| Status | Description |
|--------|-------------|
| Draft | Application being prepared |
| Pending Approval | Awaiting management approval |
| Submitted to Bank | Application at bank |
| Issued | LC opened by bank |
| Documents Received | Shipping docs received |
| Payment Made | Payment to supplier completed |
| Closed | LC fully settled |
| Cancelled | LC cancelled before utilization |

**Dashboard Views:**

- My Open LCs
- Expiring Soon (next 30 days)
- Pending Approval
- Payment Due
- Closed This Month

### 4.7 Bank Charge Management

**Types of Bank Charges:**

1. **LC Opening Commission** (0.5-1% of value)
2. **Amendment Charges** (fixed fee)
3. **Document Handling** (per document set)
4. **Swift Charges** (for messaging)
5. **Acceptance Commission** (for usance LCs)
6. **Payment Commission**

**Recording Charges:**

1. Open LC
2. Go to "Charges" tab
3. Click "Add"
4. Select charge type
5. Enter amount
6. Attach bank debit advice
7. Save

### 4.8 LC Settlement

**When Documents Arrive:**

1. Bank notifies document arrival
2. Open LC in system
3. Upload received documents
4. Verify documents against LC terms
5. Accept or reject discrepancies
6. For Sight LC:
   - Arrange payment
   - Bank releases documents
7. For Usance LC:
   - Accept draft
   - Payment on due date

**Closing LC:**

1. After final payment
2. Click "Close LC"
3. Enter closure date
4. Record any exchange gain/loss
5. Archive documents

### 4.9 LC Reports

**Key Reports:**

1. **Open LCs Report**
   - Shows all active LCs
   - Filter by bank, supplier, date
   - Aging analysis

2. **LC Status Summary**
   - Count by status
   - Value by status
   - Monthly trend

3. **Bank-wise LC Summary**
   - LCs per bank
   - Charges per bank
   - Performance comparison

4. **Supplier-wise LC Report**
   - LCs per supplier
   - Average processing time
   - Discrepancy rate

5. **Payment Forecast**
   - Upcoming LC payments
   - Currency-wise breakdown
   - Cash flow planning

---

## 5. LANDING COST MODULE USER GUIDE

### 5.1 Understanding Landing Cost Components

Landing Cost = Total cost to bring goods to warehouse, including:

| Component | Basis | Typical Rate |
|-----------|-------|--------------|
| FOB Value | Invoice value | As per contract |
| Freight | Shipping cost | Actual |
| Insurance | 110% of CIF | 0.5-1% |
| Customs Duty (CD) | CIF value | 5-25% |
| Regulatory Duty (RD) | CIF + CD | 3-5% |
| Supplementary Duty (SD) | CIF + CD + RD | 10-45% |
| VAT | CIF + All Duties | 15% |
| AIT | CIF + All Duties | 5% |
| ATV | CIF + All Duties | 0-5% |
| C&F Charges | Agency fee | Actual |
| Port Charges | Handling | Actual |

### 5.2 Creating Landing Cost from LC

**When Goods Arrive:**

1. Go to: Landing Cost → Landing Costs → Create
2. Select LC Number from dropdown
3. System auto-fills:
   - Supplier
   - PO reference
   - FOB value
   - Currency
   - Exchange rate

4. Enter Costs:

   **International Costs:**
   - FOB Value (in foreign currency)
   - Freight (in foreign currency)
   - Insurance (in foreign currency)
   - Exchange Rate (applicable on shipment date)
   - System calculates: CIF in BDT

   **Customs Duties:**
   - Select HS Code (Harmonized System)
   - System auto-fills duty rates
   - Or enter rates manually:
     * CD Rate (%)
     * RD Rate (%)
     * SD Rate (%)
     * VAT Rate (usually 15%)
     * AIT Rate (usually 5%)
     * ATV Rate (%)
   - System calculates duty amounts

   **Local Charges:**
   - C&F Agent Charges
   - Port Handling Charges
   - Wharf Rent
   - Documentation Charges
   - Transportation to Warehouse
   - Unloading Charges
   - Other Charges

5. Add Product Details:
   - Products from LC
   - Quantities
   - FOB unit prices
   - Allocated landing cost per unit

6. Select Allocation Method:
   - By Quantity (equal per unit)
   - By Value (proportional to price)
   - By Weight (proportional to weight)
   - By Volume (proportional to volume)

7. Click "Calculate"
8. Review calculations
9. Click "Post to Accounting"

### 5.3 Entering Customs Duties

**Duty Calculation Sequence:**

```
CIF = FOB + Freight + Insurance
CD = CIF × CD Rate
RD = (CIF + CD) × RD Rate
SD = (CIF + CD + RD) × SD Rate
VAT = (CIF + CD + RD + SD) × 15%
AIT = (CIF + CD + RD + SD) × 5%
ATV = (CIF + CD + RD + SD) × ATV Rate
```

**HS Code Selection:**

1. Know your product category
2. Search HS Code master:
   - Baby diapers: 9619.00.00
   - Wet wipes: 3307.90.00
   - Air fresheners: 3307.49.00
   - Gloves: 4015.19.00
3. Verify rates with customs notification
4. Update HS Code if rates changed

### 5.4 C&F Agent Management

**Recording C&F Charges:**

1. Select C&F Agent from list
2. Enter their invoice details:
   - Invoice number
   - Invoice date
   - Amount
3. Services provided:
   - Customs clearance
   - Documentation
   - Transportation
   - Port handling
4. Attach C&F invoice copy

### 5.5 Cost Allocation Methods

**Method Selection:**

| Method | When to Use | Example |
|--------|-------------|---------|
| By Quantity | All items similar value | 1000 diapers + 500 wipes |
| By Value | Items have different values | Expensive + Cheap items |
| By Weight | Heavy vs light items | Rice + Spices |
| By Volume | Bulky vs compact items | Diapers + Toothpaste |

### 5.6 Verifying Accounting Entries

**Before Posting, Review:**

1. **Landing Cost Journal Entry:**
   - Debit: Inventory (Products)
   - Credit: Accounts Payable (Suppliers/C&F/Customs)

2. **Duty Payment Entry:**
   - Debit: Accounts Payable (Customs)
   - Credit: Bank

3. **Exchange Rate Differences:**
   - If exchange rate changed between LC opening and settlement
   - Record gain/loss

---

## 6. INVENTORY MODULE USER GUIDE

### 6.1 Multi-Warehouse Operations

**Warehouses in Smart Distribution:**

1. **Main Warehouse** (Dhaka Metro)
   - Primary storage
   - Receiving imports
   - Large volume items

2. **Secondary Warehouse** (Dhaka Outskirts)
   - Overflow storage
   - Slow-moving items
   - Seasonal products

3. **Chittagong Warehouse** (Future)
   - Regional distribution
   - Port proximity

**Warehouse Selection:**

System suggests warehouse based on:
- Product default location
- Stock availability
- Customer location
- Delivery route optimization

### 6.2 Receiving Goods (GRN)

**Goods Receipt Process:**

1. Go to: Inventory → Receipts
2. Find receipt (created from PO)
3. Click to open
4. Verify against physical goods:
   - Product name
   - Quantity
   - Condition
5. If discrepancies:
   - Enter actual quantity in "Done" column
   - Add note in "Description"
6. For batch/lot products:
   - Click line item
   - Enter batch number
   - Enter manufacturing date
   - Enter expiry date
7. Print labels (if barcode system)
8. Click "Validate"
9. System generates GRN number

> **Important:** Never validate without physical verification.

### 6.3 Issuing Goods (Delivery)

**Delivery Process:**

1. Go to: Inventory → Deliveries
2. Find delivery order
3. Review picking list
4. Pick goods from warehouse
5. Check batch/expiry (FEFO)
6. Update "Done" quantities
7. Click "Validate"
8. Print delivery note

### 6.4 Inter-Warehouse Transfers

**Transferring Stock:**

1. Go to: Inventory → Internal Transfers
2. Click "Create"
3. Select:
   - Source Warehouse
   - Destination Warehouse
   - Operation Type: Internal Transfer
4. Add products:
   - Product
   - Quantity
   - Source location
   - Destination location
5. Click "Mark as Todo"
6. Click "Validate"

### 6.5 Stock Adjustments

**When to Adjust:**

- Physical count differs from system
- Damaged goods
- Expired products
- Theft/loss

**Adjustment Process:**

1. Go to: Inventory → Inventory Adjustments
2. Click "Create"
3. Select Location
4. Click "Start Inventory"
5. System lists all products
6. Update "Counted Quantity"
7. System shows difference
8. Add reason in notes
9. Click "Validate Inventory"
10. System posts adjustment journal entry

### 6.6 Cycle Counting

**Count Schedule:**

| Category | Frequency | Items |
|----------|-----------|-------|
| A Items (High value) | Monthly | Top 20% by value |
| B Items (Medium value) | Quarterly | Next 30% by value |
| C Items (Low value) | Annually | Remaining 50% |

**Cycle Count Process:**

1. System generates count sheet
2. Print count sheet
3. Physically count items
4. Enter counted quantities
5. System calculates variance
6. Investigate significant variances
7. Approve adjustments

### 6.7 Batch/Lot Management

**Creating Batches:**

During GRN:
1. Click product line
2. Enter:
   - Lot/Batch Number
   - Manufacture Date
   - Expiry Date
3. Save

**Tracking Batches:**

- View batch history
- Trace batch to customers
- Batch recall capability

### 6.8 Expiry Date Management (FEFO)

**FEFO = First Expiry First Out**

System automatically suggests:
- Oldest expiry batch for delivery
- Alerts for expiring stock
- Block delivery of expired items

**Expiry Alerts:**

- 90 days before expiry: Yellow alert
- 30 days before expiry: Orange alert
- Expired: Red alert, block delivery

### 6.9 Reorder Level Alerts

**Setting Reorder Points:**

1. Go to: Inventory → Products
2. Open product
3. Go to "Inventory" tab
4. Set:
   - Minimum Quantity (reorder point)
   - Maximum Quantity
   - Reorder Quantity
5. Save

**Reorder Process:**

When stock falls below minimum:
1. System creates reorder proposal
2. Purchase reviews proposal
3. Creates RFQ/PO
4. Updates reorder history

### 6.10 Repacking/Conversion

**Repacking Process:**

Example: Convert bulk to retail packs

1. Go to: Manufacturing → Operations → Repacking
2. Select:
   - Source Product (bulk)
   - Destination Product (retail pack)
   - Conversion Ratio
3. Enter quantity
4. Click "Process"
5. System adjusts stock:
   - Decrease source
   - Increase destination

---

## 7. MANUFACTURING MODULE USER GUIDE

### 7.1 Creating Bill of Materials (BoM)

**BoM Types:**

1. **Manufacture this product** - Standard BoM
2. **Kit/Phantom** - Set of components sold together
3. **Subcontracting** - External manufacturing

**Creating Standard BoM:**

1. Go to: Manufacturing → Products → Bills of Materials
2. Click "Create"
3. Select:
   - Product to manufacture
   - Quantity (default production batch size)
4. Add Components:
   - Raw material product
   - Quantity required
   - Unit of measure
   - Operation (if routing defined)
5. Add Operations (optional):
   - Work center
   - Time required
   - Cost per hour
6. Save

**BoM for SmartCare Wet Wipes:**

| Component | Quantity | Unit |
|-----------|----------|------|
| Non-woven fabric | 100 | meters |
| Purified water | 50 | liters |
| Cleaning solution | 5 | liters |
| Tube packaging | 1000 | pieces |
| Flip-top cap | 1000 | pieces |
| Label | 1000 | pieces |

### 7.2 Creating Manufacturing Orders

**MO Creation:**

1. Go to: Manufacturing → Operations → Manufacturing Orders
2. Click "Create"
3. Select:
   - Product to produce
   - BoM (auto-fills if only one)
   - Quantity to produce
   - Scheduled Date
4. Source Location (raw materials)
5. Destination Location (finished goods)
6. Save
7. Click "Confirm"

**MO Status Flow:**

```
Draft → Confirmed → Planned → In Progress → Done → Cancelled
```

### 7.3 Processing Work Orders

**Work Order Steps:**

1. Go to: Manufacturing → Operations → Work Orders
2. Find assigned work order
3. Click "Start" (records start time)
4. Perform operation
5. Record:
   - Actual time spent
   - Quantity produced
   - Quantity scrapped (if any)
   - Notes
6. Click "Done"

### 7.4 Material Consumption

**Consuming Raw Materials:**

System offers two methods:

1. **Automatic Consumption**
   - Materials consumed when MO started
   - Based on BoM quantities

2. **Manual Consumption**
   - Record actual consumption
   - Adjust for wastage

**Recording Consumption:**

1. Open MO
2. Go to "Components" tab
3. Click "Register consumption"
4. Enter actual quantities used
5. Record scrap/wastage
6. Save

### 7.5 Receiving Finished Goods

**Production Completion:**

1. Open MO
2. Go to "Finished Products" tab
3. Enter quantity produced
4. Quality inspection:
   - Pass: Enter quantity to good stock
   - Fail: Enter quantity to scrap
5. Click "Mark as Done"
6. System:
   - Reduces raw material stock
   - Increases finished goods stock
   - Posts manufacturing journal entry

### 7.6 Tracking Production Costs

**Cost Components:**

1. **Material Cost**
   - Raw materials consumed
   - Based on average cost

2. **Labor Cost**
   - Time spent × Labor rate

3. **Overhead Cost**
   - Machine time × Overhead rate

**Viewing Production Cost:**

1. Open completed MO
2. Go to "Cost Analysis" tab
3. View breakdown:
   - Material cost per unit
   - Labor cost per unit
   - Overhead cost per unit
   - Total cost per unit

### 7.7 Quality Control Checks

**QC Points:**

1. Incoming raw materials
2. In-process inspection
3. Final product inspection

**Recording QC:**

1. QC alerts appear in dashboard
2. Open inspection request
3. Perform tests
4. Record results:
   - Pass
   - Fail
5. If fail:
   - Create quality alert
   - Quarantine product
   - Initiate corrective action

### 7.8 Scrap Management

**Recording Scrap:**

1. In MO, go to "Scrap" section
2. Click "Scrap"
3. Select product
4. Enter quantity scrapped
5. Select reason:
   - Manufacturing defect
   - Material defect
   - Machine issue
   - Other
6. Save

**Scrap Analysis:**

- Report scrap by reason
- Track scrap rate trends
- Identify improvement opportunities

---

## 8. ACCOUNTING MODULE USER GUIDE

### 8.1 Chart of Accounts

**Account Structure:**

| Code Range | Category |
|------------|----------|
| 1-1999 | Assets |
| 2000-2999 | Liabilities |
| 3000-3999 | Equity |
| 4000-4999 | Revenue |
| 5000-5999 | Cost of Goods Sold |
| 6000-6999 | Expenses |

**Key Accounts:**

- 1101 - Cash in Bank
- 1201 - Accounts Receivable
- 1301 - Inventory
- 2101 - Accounts Payable
- 2201 - VAT Payable
- 4001 - Sales Revenue
- 5001 - Cost of Goods Sold

### 8.2 Creating Journal Entries

**Manual Journal Entry:**

1. Go to: Accounting → Accounting → Journal Entries
2. Click "Create"
3. Fill header:
   - Reference
   - Date
   - Journal
4. Add lines:
   - Account
   - Partner (optional)
   - Label (description)
   - Debit OR Credit amount
5. Ensure debits = credits
6. Click "Save"
7. Click "Post"

### 8.3 Customer Invoices

**Creating Invoice:**

1. Go to: Accounting → Customers → Invoices
2. Click "Create"
3. Select Customer
4. Add products/services
5. Enter quantities and prices
6. Add VAT (15%)
7. Click "Save"
8. Click "Confirm"
9. Send to customer

**Invoice Components:**

- Invoice Number (auto-generated)
- Invoice Date
- Due Date
- Customer details
- Product details
- Subtotal
- VAT amount
- Total Amount
- Payment terms

### 8.4 Vendor Bills

**Creating Vendor Bill:**

1. Go to: Accounting → Vendors → Bills
2. Click "Create"
3. Select Vendor
4. Enter:
   - Bill Date
   - Reference (vendor invoice #)
   - Due Date
5. Add products/expenses
6. Verify amounts
7. Save and confirm

### 8.5 Bank Reconciliation

**Importing Bank Statement:**

1. Go to: Accounting → Bank → Bank Statements
2. Click "Import"
3. Select CSV/OFX file from bank
4. Map columns:
   - Date
   - Description
   - Amount (debit/credit)
   - Reference
5. Import

**Reconciling:**

1. Open bank statement
2. For each transaction:
   - System suggests matching entry
   - Click to accept match
   - Or search for correct entry
   - Or create new entry
3. Click "Reconcile"
4. All transactions should be green

### 8.6 Customer Payments

**Recording Payment:**

1. Open customer invoice
2. Click "Register Payment"
3. Select:
   - Journal (Cash/Bank)
   - Payment Method
   - Amount
   - Payment Date
   - Memo
4. Click "Create Payment"

**Payment Methods:**

- Cash
- Bank Transfer
- Check
- bKash/Rocket/Nagad
- Credit Card

### 8.7 Vendor Payments

**Making Payment:**

1. Open vendor bill
2. Click "Register Payment"
3. Select payment journal
4. Enter amount
5. Select date
6. Create payment

**Batch Payment:**

1. Go to: Accounting → Vendors → Payments
2. Select multiple bills
3. Click "Register Payment"
4. Process batch

### 8.8 Bangladesh VAT/Mushak Forms

**VAT Configuration:**

- Standard VAT Rate: 15%
- Reduced Rate: 5% (specific goods)
- Zero Rate: 0% (exports)

**Generating Mushak 6.3 (Sales):**

1. Go to: Accounting → Reporting → VAT Reports
2. Select "Mushak 6.3"
3. Select period (monthly)
4. Click "Generate"
5. Review and export to Excel
6. Submit to NBR

**Mushak 6.2.1 (Purchase):**

Similar process for purchase VAT report.

### 8.9 Financial Reports

**Trial Balance:**

1. Go to: Accounting → Reporting → Trial Balance
2. Select date
3. View all account balances
4. Export to Excel

**Profit & Loss:**

1. Go to: Accounting → Reporting → Profit and Loss
2. Select period
3. View:
   - Revenue
   - Cost of Goods Sold
   - Gross Profit
   - Expenses
   - Net Profit

**Balance Sheet:**

1. Go to: Accounting → Reporting → Balance Sheet
2. View:
   - Assets
   - Liabilities
   - Equity

**Cash Flow:**

1. Go to: Accounting → Reporting → Cash Flow
2. View:
   - Operating activities
   - Investing activities
   - Financing activities

### 8.10 Month-End Closing

**Month-End Checklist:**

- [ ] All invoices entered
- [ ] All bills recorded
- [ ] Bank reconciliation completed
- [ ] Inventory valuation done
- [ ] Fixed depreciation posted
- [ ] Accruals recorded
- [ ] Prepayments adjusted
- [ ] Inter-company balances reconciled
- [ ] VAT calculated
- [ ] Reports generated

**Closing Process:**

1. Go to: Accounting → Periodical Processing → Closing
2. Select period to close
3. System validates all entries
4. Click "Close Period"
5. No more entries allowed in closed period

---

## 9. HR MODULE USER GUIDE

### 9.1 Employee Management

**Adding New Employee:**

1. Go to: HR → Employees → Create
2. Fill personal information:
   - Name
   - Address
   - Contact details
   - National ID
   - Emergency contact
3. Fill work information:
   - Department
   - Job Position
   - Manager
   - Work Location
   - Joining Date
4. Fill contract details:
   - Contract type
   - Salary structure
   - Working schedule
5. Upload documents:
   - CV
   - ID proof
   - Certificates
6. Save

### 9.2 Recording Attendance

**Manual Entry:**

1. Go to: HR → Attendances
2. Click "Check In/Check Out"
3. Or HR can record for employees

**Biometric Integration:**

- System auto-records from biometric device
- View attendance in real-time
- Export monthly report

**Attendance Reports:**

- Daily attendance
- Monthly summary
- Late coming report
- Early departure report
- Overtime report

### 9.3 Leave Management

**Leave Types:**

- Annual Leave
- Sick Leave
- Casual Leave
- Maternity Leave
- Paternity Leave
- Bereavement Leave
- Unpaid Leave

**Applying for Leave:**

1. Go to: HR → My Leaves → New
2. Select:
   - Leave Type
   - Start Date
   - End Date
   - Number of days
   - Reason
3. Click "Save"
4. Click "Submit to Manager"

**Leave Approval:**

1. Manager receives notification
2. Reviews leave request
3. Approves or rejects
4. If approved, deducted from balance

**Checking Leave Balance:**

1. Go to: HR → My Leaves
2. View dashboard showing:
   - Allocated days
   - Used days
   - Remaining days

### 9.4 Payroll Processing

**Monthly Payroll Steps:**

1. **Attendance Finalization**
   - Verify all attendance recorded
   - Calculate working days
   - Calculate overtime

2. **Payslip Generation**
   - Go to: HR → Payroll → Payslips
   - Click "Generate Payslips"
   - Select month
   - System generates for all employees

3. **Review and Approval**
   - Review each payslip
   - Check calculations
   - Make adjustments if needed
   - Approve payslips

4. **Payment**
   - Export bank transfer file
   - Process payments
   - Record payment in system

5. **Payslip Distribution**
   - Email payslips to employees
   - Or print and distribute

**Payslip Components:**

**Earnings:**
- Basic Salary
- House Rent Allowance
- Medical Allowance
- Conveyance Allowance
- Overtime

**Deductions:**
- Provident Fund
- Income Tax (AIT)
- Loan Repayment
- Advance Recovery

**Net Pay:** Earnings - Deductions

---

## 10. MOBILE SALES APP USER GUIDE

### 10.1 App Installation and Setup

**Installation:**

1. Open Play Store (Android) or App Store (iOS)
2. Search "Smart Distribution Sales"
3. Install app
4. Open app
5. Enter server URL: `https://erp.smartdistributionbd.com`
6. Login with credentials

**First-Time Setup:**

1. Download customer list (for offline access)
2. Download product catalog
3. Set sync preferences
4. Enable GPS tracking

### 10.2 Daily Route Planning

**Viewing Route:**

1. Open app
2. Go to "My Route"
3. View scheduled customer visits for today
4. Customers ordered by optimal route

**Starting Day:**

1. Click "Start Day"
2. GPS tracking begins
3. System records start time and location

### 10.3 Customer Visits

**Recording Visit:**

1. Arrive at customer location
2. Click "Check In"
3. System records:
   - Time
   - GPS location
   - Customer name

4. Conduct business (order, collection, discussion)
5. Click "Check Out"
6. Record visit outcome

**Visit Outcomes:**

- Order Taken
- Payment Collected
- Follow-up Required
- No Business
- Customer Not Available

### 10.4 Taking Orders Offline

**Creating Order:**

1. Click "New Order"
2. Select Customer
3. Add products:
   - Search or browse catalog
   - Enter quantity
   - System shows available stock
   - Shows customer price
4. Add notes (optional)
5. Click "Save Order"
6. Order saved locally on device

**Order Sync:**

- Orders sync when internet available
- Or manually click "Sync Now"
- System validates stock on sync
- Confirms order number

### 10.5 Photo Capture

**Taking Photos:**

1. During visit, click camera icon
2. Take photo of:
   - Store front
   - Product display
   - Shelf stock
   - Competitor products
3. Photo tagged with:
   - Customer
   - Location
   - Timestamp
4. Auto-syncs to server

### 10.6 GPS Tracking

**Tracking Features:**

- Real-time location during work hours
- Route optimization
- Visit verification
- Distance traveled calculation
- Territory coverage analysis

**Privacy:**

- Tracking only during work hours
- Can be disabled in settings (with manager approval)

### 10.7 Syncing Data

**Auto-Sync:**

- When WiFi available
- Every 30 minutes
- Before end of day

**Manual Sync:**

1. Pull down to refresh
2. Or click "Sync Now"
3. Shows sync status:
   - Orders uploaded
   - Customers downloaded
   - Prices updated
   - Stock updated

**Offline Mode:**

- View cached customer data
- Create orders (saved locally)
- View product catalog
- Orders sync when online

### 10.8 Viewing Visit History

**History Features:**

- View all past visits
- Filter by date
- View orders per customer
- View payment collection
- Track visit frequency

---

## 11. REPORTING AND DASHBOARDS

### 11.1 Accessing Dashboards

**Executive Dashboard:**

Available to: Managing Director, Directors

Widgets:
- Total Sales Today/Month/Year
- Outstanding Receivables
- Inventory Value
- Top Customers
- Top Products
- Cash Position

**Sales Dashboard:**

Available to: Sales Team

Widgets:
- My Sales Today
- Target vs Achievement
- Pending Orders
- Upcoming Deliveries
- Customer Commitments

**Inventory Dashboard:**

Available to: Warehouse Team

Widgets:
- Stock Value
- Low Stock Alerts
- Expiring Products
- Pending Receipts
- Pending Deliveries

### 11.2 Using Filters

**Basic Filters:**

1. Date Range:
   - Today
   - This Week
   - This Month
   - Custom Range

2. Group By:
   - Day
   - Week
   - Month
   - Quarter
   - Year

3. Filters:
   - Customer
   - Product
   - Salesperson
   - Warehouse

**Advanced Filters:**

- Multiple conditions
- Custom fields
- Save filter sets

### 11.3 Creating Custom Reports

**Using Report Builder:**

1. Go to: Reporting → Custom Reports
2. Click "Create"
3. Select base model (Sales, Inventory, etc.)
4. Select fields to display
5. Add filters
6. Add group by
7. Save report
8. Schedule if needed

### 11.4 Exporting Data

**Export Formats:**

- Excel (XLSX)
- PDF
- CSV

**Export Process:**

1. Run report
2. Click "Export"
3. Select format
4. Click "Download"

### 11.5 Scheduling Reports

**Automated Reports:**

1. Open report
2. Click "Schedule"
3. Set:
   - Frequency (Daily/Weekly/Monthly)
   - Day and Time
   - Recipients (emails)
4. Save

---

## 12. FREQUENTLY ASKED QUESTIONS

### General Questions

**Q: How do I reset my password?**
A: Click "Reset Password" on login screen, enter email, follow link in email.

**Q: Can I access ERP from my mobile phone?**
A: Yes, use browser to access `https://erp.smartdistributionbd.com` or download mobile app for sales team.

**Q: What browsers are supported?**
A: Chrome, Firefox, Edge, Safari (latest versions).

**Q: How do I change my language?**
A: Click your name → Preferences → Language.

### Sales Questions

**Q: Customer exceeds credit limit. What to do?**
A: System will alert. Contact Credit Control for approval or request advance payment.

**Q: How do I apply discount?**
A: In quotation/order line, enter discount % in discount field.

**Q: Can I modify confirmed sales order?**
A: Depends on status. If not yet delivered, can cancel and recreate. Contact manager.

### Inventory Questions

**Q: System shows stock, but physically not available.**
A: Check if stock reserved for other orders. Check pending deliveries.

**Q: How do I handle damaged goods receipt?**
A: Accept partial quantity, note damage, create return to supplier.

**Q: Product expired. What to do?**
A: Create stock adjustment, move to scrap location, document reason.

### LC Questions

**Q: LC expiry approaching, goods not shipped.**
A: Initiate amendment to extend expiry date. Get supplier confirmation.

**Q: Bank found discrepancies in documents.**
A: Review documents, ask supplier to correct, or accept with indemnity.

**Q: How to calculate landed cost?**
A: See Landing Cost module guide. System calculates based on entered values.

### Accounting Questions

**Q: How do I generate VAT report?**
A: Accounting → Reporting → VAT Reports → Select Mushak form → Generate.

**Q: Invoice has wrong amount. How to fix?**
A: If not validated, edit. If validated, create credit note and new invoice.

**Q: How to reconcile bank statement?**
A: Accounting → Bank → Import statement → Match transactions → Reconcile.

---

## 13. GLOSSARY OF TERMS

| Term | Definition |
|------|------------|
| **AIT** | Advance Income Tax - tax deducted at source on imports |
| **B/L** | Bill of Lading - shipping document from carrier |
| **BIN** | Business Identification Number - for VAT purposes |
| **BoM** | Bill of Materials - list of components for manufacturing |
| **CD** | Customs Duty - tax on imported goods |
| **C&F** | Clearing and Forwarding agent - handles customs clearance |
| **CIF** | Cost, Insurance, and Freight - shipping term |
| **CNF** | Cost and Freight - shipping term |
| **FEFO** | First Expiry First Out - inventory method |
| **FIFO** | First In First Out - inventory method |
| **FOB** | Free On Board - shipping term |
| **GRN** | Goods Receipt Note - document for receiving goods |
| **HS Code** | Harmonized System Code - for customs classification |
| **LC** | Letter of Credit - bank guarantee for payment |
| **MO** | Manufacturing Order - production order |
| **Mushak** | VAT return forms in Bangladesh |
| **NBR** | National Board of Revenue - tax authority |
| **PO** | Purchase Order - order to supplier |
| **RD** | Regulatory Duty - additional customs duty |
| **SD** | Supplementary Duty - additional customs duty |
| **SO** | Sales Order - customer order |
| **TT** | Telegraphic Transfer - electronic bank transfer |
| **VAT** | Value Added Tax - 15% in Bangladesh |

---

## 14. APPENDICES

### Appendix A: Keyboard Shortcuts Reference

[See Section 1.6 for complete list]

### Appendix B: User Roles and Permissions

| Role | Modules Access | Key Permissions |
|------|----------------|-----------------|
| Sales Executive | Sales, Customers, Mobile App | Create quotations, orders, view own customers |
| Sales Manager | Sales, Reporting | Approve orders, view all sales, reports |
| Import Officer | Purchase, LC, Landing Cost | Create LC, upload documents |
| Import Manager | Purchase, LC, Landing Cost | Approve LC, view all imports |
| Warehouse Staff | Inventory | Receive, deliver, transfer stock |
| Warehouse Manager | Inventory, Reporting | Approve adjustments, view all inventory |
| Production Operator | Manufacturing | Process work orders |
| Production Manager | Manufacturing, BoM | Create MO, manage production |
| Accountant | Accounting | All accounting functions |
| Finance Director | Accounting, LC, Reporting | Approve payments, financial reports |
| HR Officer | HR | Employee management, attendance |
| Credit Control | Sales, Customers | Set credit limits, approve credit |

### Appendix C: Support Contact Information

**Internal IT Support:**
- Email: support@smartdistributionbd.com
- Phone: [Extension]
- Hours: Sunday-Thursday, 9:00 AM - 6:00 PM

**Unisoft Solutions Support:**
- Email: support@unisoftsolutions.com
- Phone: [Number]
- Hours: 24/7 for critical issues

**Emergency Contact:**
- IT Manager: [Number]
- Managing Director: [Number]

### Appendix D: Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-03 | Tech Writing Team | Initial release |

---

**End of Document - USER-001 End User Manual - Complete Guide**
