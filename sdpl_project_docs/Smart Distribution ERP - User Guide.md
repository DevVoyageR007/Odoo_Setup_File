# Smart Distribution ERP - User Guide

---

## Document Information

| Field | Detail |
|-------|--------|
| **Document Title** | Smart Distribution UniERP User Guide |
| **Document Version** | 1.0 |
| **Document Date** | May 2026 |
| **Document Reference** | UNI/SD/UG/2026-001 |
| **Classification** | Confidential - Client Use Only |

---

## Project Information

| Field | Detail |
|-------|--------|
| **Project Name** | Smart Distribution UniERP Ver 19.00 |
| **Client** | Smart Distribution (Pvt.) Ltd |
| **Industry** | FMCG Distribution & Manufacturing |
| **Implementation Partner** | Unisoft Solutions (Smart Technologies BD Ltd) |
| **Platform** | Odoo 19 Community Edition |
| **License** | AGPL-3 |
| **Project Start** | April 2026 |
| **Project Duration** | 8 Months |

---

## Client Profile

| Business Segment | Share | Annual Volume |
|-----------------|-------|---------------|
| Import & Distribution | 70% | BDT 350M+ |
| In-House Manufacturing | 20% | BDT 100M+ |
| Retail & E-Commerce | 10% | BDT 50M+ |

### Operational Scale

- **Users:** 70+ across multiple departments
- **Warehouses:** 3 locations
- **SKUs:** 500+ with batch/lot/expiry tracking
- **Currencies:** BDT, USD, EUR, CNY
- **Import Sources:** Cyprus, Turkey, Malaysia, Indonesia, Pakistan

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Platform** | Odoo 19 Community Edition |
| **Backend** | Python 3.11+, Odoo ORM |
| **Database** | PostgreSQL 15 |
| **Frontend** | OWL Framework 2.x, QWeb, Bootstrap 4.x |
| **Infrastructure** | Docker, Kubernetes, Ubuntu Server 24.04 |
| **DevOps** | GitHub Actions, Prometheus, Grafana, Sentry |

---

## Implementation Partner

| Field | Detail |
|-------|--------|
| **Company** | Unisoft Solutions |
| **Parent** | Smart Technologies BD Ltd |
| **Founded** | 2015 |
| **Team Size** | 40+ Engineers |
| **Experience** | 150+ Projects, 98% On-Time Delivery |

---

## Table of Contents

| Chapter | Title |
|---------|-------|
| 1 | Getting Started & System Overview |
| 2 | User Management & Access Control |
| 3 | Core Configuration & Company Setup |
| 4 | Sales Management |
| 5 | Sales Returns |
| 6 | Discount Approval Workflow |
| 7 | Change Request Management |
| 8 | Purchase Management & Landing Cost |
| 9 | LC (Letter of Credit) Management |
| 10 | Inventory & Multi-Warehouse Management |
| 11 | Manufacturing & Quality Control |
| 12 | Accounting & Finance |
| 13 | Bangladesh VAT & AIT Compliance |
| 14 | Credit Control Management |
| 15 | Commitment Management |
| 16 | Customer Zone Management |
| 17 | Human Resources & Payroll |
| 18 | E-Commerce Integration |
| 19 | External Integrations (Payments, SMS, Exchange Rates) |
| 20 | Reports & Dashboards |
| A | Appendix: Glossary & Bangladesh Business Terms |

---

## About This Guide

This user guide covers the **Smart Distribution UniERP** system built on Odoo 19 Community Edition, customized specifically for FMCG distribution companies operating in Bangladesh. It documents all custom modules developed by Unisoft Solutions, as well as the marketplace addons integrated into the system.

### How to Use This Guide

- **New users** should start with Chapter 1 (Getting Started) and Chapter 2 (User Management)
- **Department-specific users** can jump to their relevant chapter
- **Administrators** should review Chapter 3 (Core Configuration) first
- Each chapter is self-contained with step-by-step instructions

### System Requirements

- **Browser:** Chrome 90+, Firefox 88+, Edge 90+, Safari 14+
- **Screen Resolution:** Minimum 1280x720 (1920x1080 recommended)
- **Internet:** Stable connection required for cloud deployments

### Conventions Used

| Convention | Meaning |
|-----------|---------|
| **Bold text** | Button names, menu items, and field labels |
| *Italic text* | Emphasis or placeholder values |
| `Monospace` | System codes, technical identifiers |
| > Note | Important information or tips |
| ! Warning | Critical warnings or cautions |

---

### Support & Contact

- **System Administrator:** Contact your organization's IT department
- **Unisoft Solutions:** Contact for bug reports and feature requests
- **Odoo Documentation:** https://www.odoo.com/documentation
- **Bangladesh NBR:** https://www.nbr.gov.bd (for tax-related queries)
# Chapter 1: Getting Started & System Overview

---

## 1.1 System Overview

Smart Distribution ERP is a comprehensive enterprise resource planning system built on Odoo 19 Community Edition. It is specifically customized for FMCG (Fast-Moving Consumer Goods) distribution companies operating in Bangladesh.

The system integrates all core business functions into a single platform:

- **Sales** - Order management, returns, discounts, change requests
- **Purchase** - Procurement, landing cost calculation, LC management
- **Inventory** - Multi-warehouse management, FEFO tracking, quality control
- **Manufacturing** - BOM management, production planning, QC integration
- **Accounting** - Bangladesh-compliant chart of accounts, fiscal year (July-June)
- **VAT/AIT** - Mushak forms (6.3, 6.4, 6.5), NBR compliance
- **HR** - Employee lifecycle, attendance, loans, payroll
- **E-Commerce** - Multi-platform integration (Rokomari, Foodpanda, Chaldal, etc.)
- **Integrations** - bKash, Nagad, SSLCommerz, SMS, exchange rates
- **Reporting** - Executive dashboards, financial reports, scheduled reports

---

## 1.2 Logging In

1. Open your web browser and navigate to your ERP URL (e.g., `http://your-server:8069`)
2. You will see the login page with the Smart Distribution branding
3. Enter your **Email** or **Username**
4. Enter your **Password**
5. Click **Log in**

> **Note:** If this is your first login, your administrator will provide your credentials. You should change your password immediately after first login.

### First-Time Login

After logging in for the first time:

1. Click your profile icon (top-right corner)
2. Select **My Profile** or **Preferences**
3. Update your **Email** address if needed
4. Set your **Timezone** to `Asia/Dhaka`
5. Choose your preferred **Language**
6. Click **Save**

---

## 1.3 Navigation

### Home Dashboard

After logging in, you land on the home dashboard showing:

- **App icons** - Quick access to all installed modules
- **Sidebar navigation** - The Muk Web Appsbar provides a persistent sidebar with all available apps
- **Search bar** - Global search across all records
- **Notification bell** - Messages, activities, and alerts

### Module Navigation

1. Click an **app icon** on the home dashboard, OR
2. Use the **sidebar** to switch between modules
3. Each module has its own menu structure on the left panel

### Common Navigation Patterns

| Action | How To |
|--------|--------|
| Switch modules | Click the app icon or use the sidebar |
| Create a new record | Click the **New** button |
| Search records | Use the search bar at the top of list views |
| Filter records | Click the **Filters** dropdown in list views |
| Group records | Click the **Group By** dropdown in list views |
| Navigate between records | Use the pager arrows (top-right) in form views |

### List Views vs Form Views

- **List View** - Shows multiple records in a table format with sorting and filtering
- **Form View** - Shows a single record's complete details with editable fields
- **Kanban View** - Shows records as visual cards organized by stage/status
- Toggle between views using the view switcher icons (top-right of any list)

---

## 1.4 Common Operations

### Creating a Record

1. Navigate to the relevant module
2. Click **New** (top-left)
3. Fill in the required fields (marked with red asterisks or bold labels)
4. Click **Save** (or **Save & Close**)

### Editing a Record

1. Open the record in form view
2. Click **Edit** (top-left)
3. Modify the fields
4. Click **Save**

### Searching and Filtering

1. Click in the **search bar** at the top
2. Type your search query
3. Use **Filters** for predefined filter options
4. Use **Group By** to organize results
5. Use **Favorites** to save frequently used searches

### Printing and Exporting

1. Open a record or list view
2. Click the **gear icon** (Action menu) or **Print** button
3. Select the desired report or export format:
   - **PDF** - Formatted document for printing
   - **XLSX** - Excel spreadsheet for data analysis
   - **CSV** - Comma-separated values for data import

### Using the Chatter

Most records have a **Chatter** panel (right side or bottom) for communication:

- **Send Message** - Post a note visible to followers
- **Log Note** - Add an internal note (not sent to external partners)
- **Schedule Activity** - Set reminders and follow-ups
- **Attach File** - Add documents to the record

---

## 1.5 Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Alt+S` | Save current record |
| `Alt+N` | Create new record |
| `Alt+D` | Delete current record |
| `Alt+C` | Duplicate record |
| `Alt+E` | Edit current record |
| `Alt+F` | Focus search bar |
| `Alt+1-9` | Switch between tabs in form view |
| `PgUp / PgDn` | Navigate between records |

---

## 1.6 Getting Help

- **Contextual Help** - Hover over field labels for tooltips
- **Module Documentation** - Refer to the relevant chapter in this guide
- **System Administrator** - Contact for account issues, access requests, or bugs
- **Odoo Documentation** - For standard Odoo features at `https://www.odoo.com/documentation`

---

## 1.7 Module Map

The following custom modules are installed and documented in this guide:

| Module | Code | Purpose | Chapter |
|--------|------|---------|---------|
| SD Core | `sd_core` | Base framework, mixins, Bangladesh utilities | 3 |
| SD Accounting | `sd_accounting` | Chart of accounts, fiscal setup | 12 |
| SD Bangladesh VAT/AIT | `sd_bangladesh_vat_ait` | Mushak forms, tax compliance | 13 |
| SD Change Request | `sd_change_request` | Order/invoice modification workflow | 7 |
| SD Commitment | `sd_commitment` | Payment commitment tracking | 15 |
| SD Credit Control | `sd_credit_control` | Credit limits, aging, risk scoring | 14 |
| SD Customer Zones | `sd_customer_zones` | Geographic zone management | 16 |
| SD Discount Approval | `sd_discount_approval` | Discount authorization workflow | 6 |
| SD E-Commerce Integration | `sd_ecommerce_integration` | Multi-platform order sync | 18 |
| SD External Integrations | `sd_external_integrations` | Payments, SMS, exchange rates | 19 |
| SD HR Extension | `sd_hr_extension` | Employee management, loans, attendance | 17 |
| SD Landing Cost | `sd_landing_cost` | Import duty calculation | 8 |
| SD LC Management | `sd_lc_management` | Letter of Credit lifecycle | 9 |
| SD MRP Extension | `sd_mrp_extension` | Manufacturing, QC, scheduling | 11 |
| SD Multi Warehouse | `sd_multi_warehouse` | FEFO, transfers, quarantine, alerts | 10 |
| SD Reports | `sd_reports` | Daily invoice, stock reports | 20 |
| SD Reports Dashboard | `sd_reports_dashboard` | Executive KPIs, scheduled reports | 20 |
| SD Sales Return | `sd_sales_return` | Customer return processing | 5 |
# Chapter 2: User Management & Access Control

---

## 2.1 Overview

The Smart Distribution ERP uses a role-based access control (RBAC) system. Each user is assigned to one or more security groups that define what they can see and do within the system.

---

## 2.2 User Roles & Security Groups

The system defines the following role hierarchy for each functional area:

### Sales Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **SD Sales User** | Read, Create | Create orders and quotations, view own records |
| **SD Sales Manager** | Full Access | Approve discounts, manage all orders, view reports |
| **SD Sales Return User** | Read, Create | Create and submit sales returns |
| **SD Sales Return Approver** | Approve/Reject | Review and approve or reject return requests |
| **Discount Approver** | Approve/Reject | Authorize discount requests on sales orders |

### Accounting Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **SD Accounting User** | Read, Create | Create journal entries, view reports |
| **SD Accounting Manager** | Full Access | Manage chart of accounts, configure taxes, close periods |
| **SD VAT/AIT User** | Read, Create | Create Mushak forms, view tax reports |
| **SD VAT/AIT Manager** | Full Access | Validate and submit tax returns |

### LC Management Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **LC User** | Read, Create | Create LC records, view own LCs |
| **LC Manager** | Full Access | Approve LCs, manage all LC operations |

### Inventory Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **SD Inventory User** | Read, Create | Process pickings, transfers, stock moves |
| **SD Inventory Manager** | Full Access | Configure warehouses, manage all stock operations |

### Manufacturing Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **SD Manufacturing User** | Read, Create | Create production orders, perform QC checks |
| **SD Manufacturing Manager** | Full Access | Manage BOMs, work centers, approve production |

### HR Roles

| Role | Access Level | Description |
|------|-------------|-------------|
| **SD HR Officer** | Read, Create | View employees, manage attendance, submit requests |
| **SD HR Manager** | Full Access | Manage all employee records, approve loans, run payroll |

---

## 2.3 Creating a New User

1. Go to **Settings** (from the Settings app or gear icon)
2. Navigate to **Users & Companies** > **Users**
3. Click **New**
4. Fill in the user details:
   - **Name** - Full name of the user
   - **Email** - Valid email address (used for login and notifications)
   - **Phone** - Contact number
5. Set the **Access Rights** by selecting the appropriate user type and groups:
   - **User Type** - Internal User (full access), Portal (customer/supplier), Public
   - **Sales** - Check applicable sales groups
   - **Accounting** - Check applicable accounting groups
   - **Inventory** - Check applicable inventory groups
   - **HR** - Check applicable HR groups
6. Click **Save**
7. The system will send an invitation email with login instructions

> **Note:** Users can only be created by administrators or users with user management permissions.

---

## 2.4 Managing User Preferences

Each user can customize their own experience:

1. Click your **profile icon** (top-right)
2. Select **Preferences**
3. Configure:
   - **Email** - Your email address
   - **Language** - Interface language
   - **Timezone** - Set to `Asia/Dhaka` for Bangladesh
   - **Company** - Default company (for multi-company setups)
   - **Avatar** - Profile picture
4. Click **Save**

---

## 2.5 Multi-Company Access

If your organization operates multiple companies within the ERP:

1. Users can be granted access to specific companies
2. Switch between companies using the **company selector** in the top menu bar
3. Data is isolated per company (records in Company A are not visible in Company B)
4. Some users may have **Allowed Companies** access to work across entities

### Configuring Multi-Company Access

1. Go to **Settings** > **Users & Companies** > **Users**
2. Open the user record
3. In the **Allowed Companies** section, check all companies the user should access
4. Set the **Current Company** to their default
5. Click **Save**

---

## 2.6 Password & Security

### Changing Your Password

1. Click your **profile icon** (top-right)
2. Select **Preferences**
3. Click **Change Password**
4. Enter your current password and new password
5. Click **Change Password**

### Two-Factor Authentication (2FA)

If enabled by your administrator:

1. Go to **Preferences** > **Account Security**
2. Enable **Two-factor Authentication**
3. Scan the QR code with an authenticator app (Google Authenticator, Authy)
4. Enter the verification code to confirm
5. Save the backup codes in a secure location

> **Warning:** Never share your password or 2FA codes with anyone.

---

## 2.7 Approval Workflow Roles

The Smart Distribution ERP uses a dynamic approval system. Depending on the amount or type of transaction, different levels of approval may be required:

| Approval Level | Authority | Typical Use Case |
|---------------|-----------|-----------------|
| **PM Approval** | Project Manager | LCs under $10,000, standard discounts |
| **FD Approval** | Finance Director | LCs $10,000-$50,000, high discounts |
| **MD Approval** | Managing Director | LCs over $50,000, exceptional discounts |

Approvers are automatically notified when a record requires their approval.
# Chapter 3: Core Configuration & Company Setup

---

## 3.1 Overview

The SD Core module (`sd_core`) provides the foundational framework for all Smart Distribution modules. Before using any module, the system must be properly configured with your company's information and Bangladesh-specific settings.

---

## 3.2 Company Setup

### Setting Up Company Information

1. Go to **Settings** > **Users & Companies** > **Companies**
2. Open your company record
3. Fill in the required information:
   - **Company Name** - Legal name of your organization
   - **Address** - Registered office address
   - **Email** - Official email address
   - **Phone** - Contact number
   - **Website** - Company website URL
   - **VAT** - Business Identification Number (BIN)
   - **Company Registry** - Registration number
   - **Logo** - Upload your company logo

### Bangladesh-Specific Company Settings

From **Settings** > **Accounting** (or **Settings** > **SD Core**):

1. **VAT Registration Number (BIN)** - Your 11-digit Business Identification Number issued by NBR
2. **Tax Identification Number (TIN)** - Your company's TIN for income tax purposes
3. **Tax Circle** - Your assigned tax circle/jurisdiction
4. **Tax Zone** - Your assigned tax zone
5. **Fiscal Year Start Month** - Set to `7` (July) for Bangladesh fiscal year (July-June)

> **Important:** The BIN and TIN must be valid numbers. Incorrect values will cause issues with Mushak form generation and tax reporting.

---

## 3.3 Fiscal Year Configuration

Bangladesh follows a July-June fiscal year. The system is pre-configured for this:

1. Go to **Accounting** > **Configuration** > **Fiscal Years**
2. Verify the fiscal year periods:
   - **Start:** July 1
   - **End:** June 30
3. Each fiscal year should have 12 monthly periods

### Closing a Fiscal Year

At year-end:

1. Ensure all journal entries are posted
2. Run all year-end reports
3. The system can lock periods to prevent further modifications
4. Use **Accounting** > **Configuration** > **Lock Dates** to set closing dates

---

## 3.4 Chart of Accounts

The system comes pre-loaded with a Bangladesh-compliant chart of accounts. To review or modify:

1. Go to **Accounting** > **Configuration** > **Chart of Accounts**
2. The account structure follows standard Bangladesh accounting practices:

| Account Range | Category | Examples |
|--------------|----------|----------|
| 1000-1999 | Assets | Cash, Bank, Receivables, Inventory, Fixed Assets |
| 2000-2999 | Liabilities | Payables, Tax Liabilities, LC Liabilities |
| 3000-3999 | Equity | Share Capital, Retained Earnings, Reserves |
| 4000-4999 | Revenue | Sales, E-Commerce Sales, Other Income |
| 5000-5999 | Cost of Goods Sold | Stock Movements, Purchases, Landing Costs |
| 6000-6999 | Expenses | Personnel, Logistics, Admin, Banking, Depreciation |

### Key Pre-Configured Accounts

| Account Code | Name | Purpose |
|-------------|------|---------|
| 1001 | Petty Cash | Small cash transactions |
| 1005 | SCB USD Account | Standard Chartered Bank (USD) |
| 1010 | DBBL BDT Account | Dutch-Bangla Bank (BDT) |
| 1015 | BRAC BDT Account | BRAC Bank (BDT) |
| 1100 | Accounts Receivable | Customer balances |
| 2000 | Accounts Payable | Supplier balances |
| 2100 | VAT Payable | VAT liability to NBR |
| 2110 | AIT Payable | Advance Income Tax liability |
| 4000 | Sales Revenue | Primary revenue account |
| 5000 | Cost of Goods Sold | Direct cost of products |

---

## 3.5 Journal Configuration

The system comes pre-configured with the following journals:

| Journal | Code | Type | Purpose |
|---------|------|------|---------|
| Sales | SAL | Sales | Customer invoices |
| Purchase | PUR | Purchase | Vendor bills |
| SCB USD Bank | SCB | Bank | USD transactions |
| DBBL BDT Bank | DBBL | Bank | BDT banking (Dutch-Bangla) |
| BRAC BDT Bank | BRAC | Bank | BDT banking (BRAC) |
| Cash | CSH | Cash | Cash transactions |
| LC Operations | LC | General | LC-related entries |
| Exchange Rate Diff | USLEXCH | General | Forex gain/loss entries |

### Creating a New Journal

1. Go to **Accounting** > **Configuration** > **Journals**
2. Click **New**
3. Set:
   - **Journal Name** - Descriptive name
   - **Short Code** - 3-5 character code
   - **Type** - Sales, Purchase, Cash, Bank, General
   - **Default Debit Account** / **Default Credit Account**
4. Click **Save**

---

## 3.6 Currency Configuration

The system supports multi-currency operations:

1. Go to **Accounting** > **Configuration** > **Currencies**
2. Verify **BDT** (Bangladeshi Taka) is set as the base currency
3. **USD** (US Dollar) is pre-configured for import/LC operations
4. Exchange rates can be:
   - Manually updated (Accounting > Configuration > Rates)
   - Automatically fetched from Bangladesh Bank (via SD External Integrations module)

---

## 3.7 Tax Configuration

### VAT Setup

Standard Bangladesh VAT rate is **15%**. The system comes pre-configured:

1. Go to **Accounting** > **Configuration** > **Taxes**
2. Verify the VAT tax entries:
   - **VAT 15% (Sales)** - Applied on customer invoices
   - **VAT 15% (Purchase)** - Applied on vendor bills

### AIT Setup

Advance Income Tax rates vary by transaction type:

| Transaction | With TIN | Without TIN |
|------------|----------|-------------|
| Goods | 5% | 7.5% |
| Services | 7.5% | 10% |

### Fiscal Positions

Two fiscal positions are pre-configured:

| Fiscal Position | Use Case |
|----------------|----------|
| **Bangladesh - Local** | Domestic transactions |
| **Bangladesh - Foreign** | Import/export transactions |

---

## 3.8 Document Numbering (Sequences)

The system auto-generates reference numbers for all documents using predefined sequences:

| Document Type | Format | Example |
|--------------|--------|---------|
| Sales Order | SO/YYMM-XXXXX | SO/2501-00001 |
| Sales Return | SR/YYMM-XXXXX | SR/2501-00001 |
| Purchase Order | PO/YYMM-XXXXX | PO/2501-00001 |
| Customer Invoice | INV/YYMM-XXXXX | INV/2501-00001 |
| LC Number | LC/YYMM-XXXXX | LC/2501-00001 |
| Employee Code | EMPYYYYXXXX | EMP20250001 |
| Loan Reference | LNYYYYXXXX | LN20250001 |

To modify sequences:

1. Go to **Settings** > **Technical** > **Sequences** (requires technical access)
2. Find the relevant sequence
3. Modify the prefix, padding, or numbering format
4. Click **Save**

---

## 3.9 Bangladesh Utilities

The SD Core module provides several Bangladesh-specific utilities:

### Fiscal Year Calculations

- Bangladesh fiscal year runs from **July 1 to June 30**
- FY 2025-26 = July 1, 2025 to June 30, 2026
- All financial reports respect this fiscal year

### Number Formatting

- Currency amounts follow the Indian/Bangladeshi comma system: `1,23,45,678.90`
- Currency symbol: `BDT` or `Tk`

### Business Day Calculations

- **Weekend:** Friday and Saturday (Bangladesh standard)
- **Working days:** Sunday through Thursday
- Payment due dates and delivery schedules skip weekends automatically

### Validation

- **TIN Validation:** 12-digit number
- **BIN Validation:** 9 or 13-digit number
- **NID Validation:** 10, 13, or 17-digit number
# Chapter 4: Sales Management

---

## 4.1 Overview

The Sales module handles the complete sales cycle from quotation to invoice. The Smart Distribution ERP extends Odoo's core sales with custom features including approval workflows, change requests, discount management, and e-commerce integration.

---

## 4.2 Creating a Quotation

1. Go to **Sales** > **Orders** > **Quotations**
2. Click **New**
3. Fill in the quotation details:
   - **Customer** - Select from the contact list or create a new one
   - **Quotation Date** - Defaults to today
   - **Pricelist** - Select the applicable price list
   - **Payment Terms** - Net 30, Immediate, etc.
4. Add product lines:
   - Click **Add a product** in the Order Lines tab
   - Select the **Product**
   - Set the **Quantity**
   - The unit price auto-fills from the pricelist
   - Optionally add **Discount** (subject to approval workflow)
5. Click **Save**

### Customer Zone Assignment

If the Customer Zones module is active, customers are associated with specific zones and block areas. This helps in:

- Route planning for deliveries
- Sales territory analysis
- Zone-based pricing strategies

To assign a customer to a zone, see Chapter 16 (Customer Zones).

---

## 4.3 Confirming a Sales Order

1. Open the quotation
2. Review all details
3. Click **Confirm** (or **Confirm Sale**)
4. The document changes from Quotation to Sales Order (SO)
5. The system generates:
   - A delivery order (in the Inventory module)
   - An invoice (based on the invoicing policy)

### Credit Check

If the Credit Control module is active, the system automatically checks the customer's credit status before confirming:

- **Available credit** is calculated as: Credit Limit - (Outstanding Receivables + Pending Sales Orders)
- If the order would exceed the credit limit, the confirmation is **blocked**
- A manager must approve the order or increase the credit limit

> **Note:** See Chapter 14 for detailed credit control procedures.

---

## 4.4 Processing Deliveries

After confirming a sales order:

1. Go to **Inventory** (or use the Delivery smart button on the SO)
2. Open the delivery order
3. Click **Check Availability** to reserve stock
4. Set the **Done** quantities for each product
5. Click **Validate** to complete the delivery

### FEFO Considerations

If the Multi-Warehouse module is active, the system follows **FEFO (First Expiry First Out)** logic:

- Stock lots nearest to expiry are picked first
- The system automatically assigns lot numbers based on FEFO priority
- Expired stock cannot be reserved or delivered

---

## 4.5 Invoicing

### Creating an Invoice

1. Open the confirmed sales order
2. Click **Create Invoice**
3. Select the invoicing method:
   - **Regular Invoice** - Invoice the delivered quantities
   - **Down Payment** - Invoice a percentage or fixed amount upfront
   - **Percentage** - Invoice a specific percentage of the total
4. Click **Create Draft Invoice**
5. Review the draft invoice
6. Click **Confirm** to post the invoice

### Invoice Numbering

Invoices use the Bangladesh-compliant sequence: `INV/YYMM-XXXXX`

### Commitment Management

When creating invoices for customers with payment commitments:

1. After confirming the invoice, set the **Commitment Date**
2. Add a **Commitment Note** describing the payment promise
3. The system tracks commitment status and sends reminders

> See Chapter 15 for complete commitment management details.

---

## 4.6 Managing Sales Orders

### Order Status Flow

```
Quotation → Confirmed (Sales Order) → Delivery → Invoice → Payment
```

### Smart Buttons

On each sales order form, smart buttons provide quick access to:

| Button | Shows |
|--------|-------|
| **Delivery** | Related delivery orders |
| **Invoice** | Related invoices |
| **Returns** | Related sales returns (if any) |
| **Change Requests** | Related change requests (if any) |

### Searching and Filtering Orders

Use the search bar and filters to find orders:

- **Filter by:** Customer, Date, Salesperson, Status, Team
- **Group by:** Customer, Salesperson, Date, Status
- **Save** frequently used filters as **Favorites**

---

## 4.7 Sales Reports

Access standard sales reports from **Sales** > **Reporting**:

| Report | Description |
|--------|-------------|
| Sales Orders | Analysis of orders by various dimensions |
| Customers | Customer analytics |
| Product Analysis | Product performance breakdown |
| Daily Invoice Report | SD custom report - daily invoice summary |

### Daily Invoice Report (SD Custom)

1. Go to **Sales** > **Reporting** > **MIS Report** > **Daily Invoice Report**
2. Select the **Date**
3. Click **Print PDF** or **Print Excel**
4. The report shows:
   - Customer-wise invoice summary for the selected date
   - Invoice count and total amounts per customer
   - Grand totals

---

## 4.8 E-Commerce Orders

Orders from e-commerce platforms (Rokomari, Foodpanda, Chaldal, etc.) are automatically imported into the sales module. These orders are tagged with their source platform and can be filtered accordingly.

> See Chapter 18 for complete e-commerce integration details.
# Chapter 5: Sales Returns

---

## 5.1 Overview

The SD Sales Return module provides a complete workflow for processing customer returns with approval mechanisms, automatic stock handling, and credit note generation.

---

## 5.2 Creating a Sales Return

### Method 1: Through the OWL Form (Recommended)

1. Go to **Sales** > **Orders** > **New Sales Return**
2. The step-by-step wizard opens:

**Step 1 - Select Customer:**
- Choose from the list of customers with confirmed orders
- The system only shows customers who have active deliveries

**Step 2 - Select Products:**
- The system displays all products previously delivered to the customer
- For each product, you see:
  - **Quantity Delivered** - Total quantity shipped
  - **Quantity Already Returned** - Returns processed previously
  - **Returnable Quantity** - Maximum you can return
- Enter the **Return Quantity** for each product you want to return
- Optionally select a **Lot/Serial Number** for traceability

**Step 3 - Review & Submit:**
- Review the return details
- Select the **Return Reason**:
  - Damaged Goods
  - Wrong Product
  - Expired
  - Customer Complaint
  - Pricing Issue
  - Other
- Add any **Notes** for internal reference
- Click **Submit**

**Step 4 - Confirmation:**
- The system confirms the return creation
- You can view the return record or create another

### Method 2: Through the Standard Form

1. Go to **Sales** > **Orders** > **Sales Returns**
2. Click **New**
3. Fill in:
   - **Customer** - Select the returning customer
   - **Date** - Return date (defaults to today)
   - **Return Reason** - Select from the dropdown
4. Add return lines in the **Return Lines** tab:
   - Select the **Product**
   - Enter the **Return Quantity** (cannot exceed delivered quantity)
   - The **Unit Price** auto-fills from the original sale
5. Add any **Notes**
6. Click **Save**

---

## 5.3 Return Approval Workflow

### Status Flow

```
Draft → Pending Approval → Approved → Done
                        ↘ Rejected → (Reset to Draft)
```

### Submitting for Approval

1. Open the draft return
2. Click **Submit for Approval**
3. The system validates:
   - Return quantities do not exceed delivered quantities
   - At least one return line exists
4. The status changes to **Pending Approval**
5. Approvers are notified automatically

### Approving a Return (For Approvers)

1. Go to **Sales** > **Orders** > **Sales Returns**
2. Filter by **Pending** status
3. Open the return request
4. Review the return details, quantities, and reason
5. Click **Approve** to accept, or **Reject** to deny
6. If rejecting, enter the **Rejection Reason**

### Automatic Processing on Approval

When a return is approved, the system automatically:

1. **Creates Stock Return Pickings:**
   - Return lines are grouped by original delivery
   - A return picking is created for each original delivery
   - Products are moved back into inventory

2. **Creates a Credit Note:**
   - A draft credit note is generated
   - Uses original sale order prices and taxes
   - Links to the original invoice for proper reversal
   - The credit note needs to be confirmed separately in Accounting

---

## 5.4 Tracking Returns

### From Sales Orders

Open any sales order and look for the **Returns** smart button (top of the form). It shows the count of related returns and clicking it navigates to the list.

### From the Returns List

Go to **Sales** > **Orders** > **Sales Returns** to see all returns with:

| Column | Description |
|--------|-------------|
| Reference | Auto-generated return number (e.g., SR/2501-00001) |
| Customer | Returning customer |
| Date | Return date |
| Return Reason | Selected reason |
| Total | Total value of returned goods |
| Status | Current workflow status |
| Requested By | User who created the return |

### Color Coding

| Status | Color | Meaning |
|--------|-------|---------|
| Pending | Blue | Awaiting approval |
| Done | Green | Fully processed |
| Rejected | Red | Rejected by approver |
| Cancelled | Gray | Cancelled by user |

---

## 5.5 Cancelling and Resetting

- **Cancel** - Available for Draft or Pending returns. Cancels the return without processing.
- **Reset to Draft** - Available for Rejected returns. Returns the record to draft so it can be modified and resubmitted.

---

## 5.6 Best Practices

1. **Always select a return reason** - This helps with trend analysis and quality improvement
2. **Use lot/serial numbers** when available - For traceability and expiry management
3. **Review the credit note** after approval - Ensure the accounting entries are correct before confirming
4. **Process returns promptly** - Delays can cause stock discrepancies
5. **Check stock condition** - Returned items may need quarantine (see Chapter 10)
# Chapter 6: Discount Approval Workflow

---

## 6.1 Overview

The SD Discount Approval module ensures that discounts applied to sales orders go through a proper authorization process. When a salesperson applies a discount, the system intercepts it and routes it for approval before the order can be confirmed.

---

## 6.2 How It Works

### When Discounts Trigger Approval

The system monitors discount applications on sales order lines. When a discount is applied:

1. The system creates a **Discount Approval Request**
2. The sales order status shows pending discount approval
3. The order cannot be confirmed until the discount is approved or removed

### Discount Types Supported

| Type | Description |
|------|-------------|
| **Per-Line Discount** | Percentage discount on individual order lines |
| **Global Percentage** | Uniform discount percentage across all lines |
| **Fixed Amount** | Fixed discount amount off the total |

---

## 6.3 Applying for Discount Approval

### As a Salesperson

1. Create or open a sales order
2. Add products and apply the desired discount:
   - **Line-level discount:** Enter the discount percentage in each order line
   - **Global discount:** Use the discount field at the bottom of the order
3. When you attempt to confirm or save with a discount, the system:
   - Creates a Discount Approval Request
   - Notifies designated discount approvers
   - Shows a warning that approval is pending
4. Wait for the approver to review

### Approval Request Details

Each request captures:

- **Sales Order** reference
- **Customer** name
- **Discount lines** showing:
  - Product
  - Original price
  - Discount percentage/amount
  - Discounted price
- **Reason** for the discount (optional but recommended)
- **Request date** and **requested by**

---

## 6.4 Processing Discount Requests (For Approvers)

### Viewing Pending Requests

1. Go to **Sales** > **Discount Approval**
2. Filter by **Pending** status
3. Open a request to review

### Reviewing a Request

The approval form shows:

- Full sales order details
- Line-by-line discount breakdown
- Total impact on the order value
- Any notes from the salesperson

### Approving or Rejecting

1. Open the pending request
2. Review the discount details
3. Choose an action:
   - **Approve** - The discount is applied to the sales order
   - **Reject** - The discount is removed and the salesperson is notified
4. If rejecting, enter a **Rejection Reason** (mandatory)

### After Approval

- The discount is automatically applied to the sales order
- The salesperson receives a notification
- The sales order can now be confirmed
- The full approval history is recorded in the chatter

---

## 6.5 Workflow States

```
Draft → Pending Approval → Approved (discount applied)
                         ↘ Rejected (discount removed)
                         ↘ Continued (proceed without discount)
```

| State | Description |
|-------|-------------|
| **Draft** | Request created, not yet submitted |
| **Pending** | Submitted, awaiting approver review |
| **Approved** | Approver accepted, discount applied to SO |
| **Rejected** | Approver denied, discount removed from SO |
| **Continued** | Salesperson chose to proceed without discount |

---

## 6.6 Configuration

### Setting Up Discount Approvers

1. Go to **Settings** > **Users & Companies** > **Users**
2. For each user who should approve discounts:
   - Check the **Discount Approver** group in their access rights
3. Only users in this group can approve discount requests

### Approval Thresholds

Work with your administrator to define:
- Which discount levels require approval
- Who can approve at each level
- Any automatic approval thresholds (if configured)

---

## 6.7 Tips & Best Practices

1. **Always provide a reason** for the discount - This helps approvers make informed decisions
2. **Check the total impact** before submitting - The form shows the total order value change
3. **Respond promptly** to approval requests - Pending approvals block the sales order
4. **Use the chatter** to communicate with the salesperson about the request
5. **Review patterns** - If the same customer consistently gets discounts, consider updating the pricelist instead
# Chapter 7: Change Request Management

---

## 7.1 Overview

The SD Change Request module allows users to request modifications to confirmed sales orders and posted invoices. All changes go through an approval workflow and maintain a complete audit trail.

---

## 7.2 When to Use Change Requests

Use change requests when you need to:

- Modify product quantities on a confirmed order
- Change prices after confirmation
- Update discount percentages
- Modify tax applications
- Correct product selections

> **Note:** Change requests are only available for confirmed orders and posted invoices. Draft documents can be edited directly.

---

## 7.3 Creating a Change Request

### From a Sales Order

1. Open the confirmed sales order
2. Click the **Change Requests** smart button
3. Click **New** to create a new request
4. The system shows the current order details

### From an Invoice

1. Open the posted invoice
2. Click the **Change Requests** smart button
3. Click **New** to create a new request

### Filling in the Request

1. **Select the lines to change:**
   - Choose which order/invoice lines need modification
2. **Specify the changes:**
   - **New Product** - Replace the current product
   - **New Quantity** - Change the quantity
   - **New Price** - Modify the unit price
   - **New Discount** - Adjust the discount
   - **New Tax** - Change tax applications
3. **Add a reason:**
   - Mandatory field explaining why the change is needed
4. **Attach supporting documents** (optional):
   - Customer emails
   - Written approvals
   - Correction notices
5. Click **Submit for Approval**

---

## 7.4 Approval Workflow

```
Draft → Pending → Approved → Applied
                ↘ Rejected
```

### For Approvers

1. Review the change request
2. Compare the old and new values (shown side by side)
3. Check the reason and any attachments
4. **Approve** or **Reject**

### After Approval - Sales Orders

For confirmed sales orders:
- The system updates the order lines automatically
- Delivery orders and invoices are adjusted accordingly

### After Approval - Posted Invoices

For posted invoices, the system performs the following:

1. **Creates a credit note** for the original invoice amount
2. **Creates a new draft invoice** with the corrected values
3. Both entries are linked for audit purposes
4. The new draft invoice needs to be confirmed manually

---

## 7.5 Restrictions

The system blocks change requests in the following scenarios:

| Scenario | Reason |
|----------|--------|
| Invoice has a payment posted | Cannot modify a partially/fully paid invoice |
| Delivery has been validated | Cannot change products/quantities after delivery |
| Invoice is in a locked period | Accounting period is closed |

In these cases, you must:
1. Reverse the blocking action first (e.g., cancel the payment)
2. Then submit the change request
3. Or create a new order/invoice with the correct details

---

## 7.6 Revision History

All change requests are tracked with:

- **Original values** - What the record looked like before
- **New values** - What was changed
- **Changed by** - Who requested the change
- **Approved by** - Who authorized it
- **Date/Time** - When the change was made
- **Reason** - Why the change was necessary

Access the history from the **Change Requests** smart button on any order or invoice.

---

## 7.7 Best Practices

1. **Submit changes before delivery** - Changes after delivery require stock adjustments
2. **Include the reason** - Always explain why the change is needed for audit compliance
3. **Attach evidence** - Customer emails or written confirmations support the request
4. **Review before approving** - Check the financial impact of the proposed change
5. **Process promptly** - Delayed changes can cause inventory and accounting discrepancies
# Chapter 8: Purchase Management & Landing Cost

---

## 8.1 Overview

The Purchase module handles procurement of goods from suppliers. The SD Landing Cost extension adds Bangladesh-specific customs duty calculation to accurately determine the true cost of imported products.

---

## 8.2 Creating a Purchase Order

1. Go to **Purchase** > **Orders** > **Purchase Orders**
2. Click **New**
3. Fill in:
   - **Vendor** - Select the supplier
   - **Delivery Date** - Expected arrival date
   - **Payment Terms** - Payment conditions
4. Add product lines:
   - Select **Product**
   - Set **Quantity** and **Unit Price**
   - Add applicable **Taxes**
5. Click **Confirm Order**

### Linking to an LC

If purchasing under a Letter of Credit:

1. In the purchase order, set the **LC Reference** field
2. This links the PO to the LC for tracking
3. Payments against the PO will be tracked in the LC module

> See Chapter 9 for LC Management details.

---

## 8.3 Receiving Goods

1. Open the confirmed purchase order
2. Click the **Receipt** smart button
3. In the inventory module, process the receipt:
   - Click **Check Availability**
   - Set the **Done** quantities
   - Assign **Lot Numbers** for traceable products
   - Click **Validate**

---

## 8.4 Landing Cost Calculation

The SD Landing Cost module calculates the true cost of imported goods by applying Bangladesh customs duties in the correct sequential order.

### What is Landing Cost?

Landing cost (also called "landed cost") is the total cost of a product once it arrives at your warehouse, including:

- Product purchase price
- Customs Duty (CD)
- Regulatory Duty (RD)
- Supplementary Duty (SD)
- VAT
- Additional Tax (AT)
- Advance Income Tax (AIT)
- Freight and Insurance (CIF)

### Bangladesh Duty Calculation Sequence

Duties are calculated sequentially (cascading), meaning each subsequent duty is calculated on the cumulative value after previous duties:

```
Assessable Value (CIF)
  → + Customs Duty (CD) = Value after CD
  → + Regulatory Duty (RD) = Value after RD
  → + Supplementary Duty (SD) = Value after SD
  → + VAT (on value after SD)
  → + Additional Tax (AT)
  → + Advance Income Tax (AIT)
  = Total Landing Cost
```

### HS Code Management

Each product is linked to an HS (Harmonized System) code that defines applicable duty rates.

1. Go to **Purchase** > **Landing Cost** > **HS Codes**
2. Each HS code contains:
   - **Code** - The HS code number
   - **Description** - Product category description
   - **Customs Duty %** - CD rate
   - **Regulatory Duty %** - RD rate
   - **Supplementary Duty %** - SD rate
   - **VAT %** - VAT rate on imports
   - **Additional Tax %** - AT rate
   - **AIT %** - Advance Income Tax rate

### Calculating Landing Cost

1. Go to **Purchase** > **Landing Cost** > **Landing Costs**
2. Click **New**
3. Fill in:
   - **Purchase Order** - Link to the PO (optional)
   - **Currency** - Transaction currency (BDT or USD)
   - **Exchange Rate** - If using foreign currency
4. Add products in the **Lines** tab:
   - **Product** - The imported item
   - **HS Code** - Auto-fills duty rates
   - **FOB Value** - Free on Board price
   - **Freight** - Shipping cost
   - **Insurance** - Insurance cost
5. The system calculates:
   - **CIF Value** = FOB + Freight + Insurance
   - Each duty sequentially
   - **Total Landing Cost** per unit
6. Select the **Cost Allocation Method**:
   - **By Value** - Allocate based on product value proportion
   - **By Quantity** - Allocate equally per unit
   - **By Weight** - Allocate based on product weight
   - **By Volume** - Allocate based on product volume
7. Click **Calculate** to compute all costs
8. Click **Confirm** to apply the landing costs

### Updating Product Costs

After confirming the landing cost:

1. The system shows the updated cost per product
2. Click **Update Product Cost** to apply the new standard price
3. This updates the product's cost price for future sales margin calculations

---

## 8.5 Vendor Bill Processing

1. Receive the vendor's bill
2. Go to **Purchase** > **Orders** > **Purchase Orders**
3. Open the PO and click **Create Bill**
4. Or go to **Accounting** > **Vendors** > **Bills** and create manually
5. Verify the bill details match the PO
6. Confirm the bill to post it

### Handling Import Bills

For imports, ensure the bill includes:
- CIF value
- All applicable duties
- LC charges if applicable
- Exchange rate applied

---

## 8.6 Reports

| Report | Location | Description |
|--------|----------|-------------|
| Purchase Analysis | Purchase > Reporting | Standard Odoo purchase analytics |
| Landing Cost Report | Purchase > Landing Cost > Reports | Summary of landing costs per shipment |
| HS Code Listing | Purchase > Landing Cost > HS Codes | All configured duty rates |
# Chapter 9: LC (Letter of Credit) Management

---

## 9.1 Overview

The SD LC Management module provides comprehensive management of the entire Letter of Credit lifecycle, from application through settlement and closure. It supports six LC types with multi-level approval workflows, document tracking, shipment management, and automated alerts.

---

## 9.2 LC Types Supported

| Type | Description |
|------|-------------|
| **Sight LC** | Payment on presentation of documents |
| **Usance LC** | Payment after a specified period (e.g., 90 days from B/L date) |
| **At-Sight LC** | Payment immediately upon document compliance |
| **Deferred Payment LC** | Payment at a fixed future date |
| **Revolving LC** - Single LC for multiple shipments up to a value limit |
| **Back-to-Back LC** - Secondary LC issued against a master LC |

---

## 9.3 Creating a New LC

1. Go to **LC Management** > **Letters of Credit**
2. Click **New**
3. Fill in the LC details:

### Basic Information

| Field | Description |
|-------|-------------|
| **LC Number** | Auto-generated (LC/YYMM-XXXXX) or enter external reference |
| **External Reference** | Bank's LC reference number |
| **LC Type** | Select from the six types above |
| **Category** | Import or Export |

### Parties

| Field | Description |
|-------|-------------|
| **Applicant** | Your company (auto-filled) |
| **Beneficiary** | The overseas supplier |
| **Issuing Bank** | Your bank that issues the LC |
| **Advising Bank** | Beneficiary's bank |
| **Confirming Bank** | Bank that adds confirmation (optional) |
| **Reimbursing Bank** | Bank handling reimbursement (optional) |

### Financial Details

| Field | Description |
|-------|-------------|
| **LC Amount** | Total LC value in the specified currency |
| **Currency** | Transaction currency (usually USD) |
| **Tolerance (+/-)** | Acceptable variance percentage |
| **Margin Amount** | Margin deposit required by the bank |
| **Exchange Rate** | Exchange rate at LC opening |

### Dates

| Field | Description |
|-------|-------------|
| **Application Date** | Date of LC application |
| **Issue Date** | Date LC was issued by the bank |
| **Expiry Date** | Last date for document presentation |
| **Latest Shipment Date** | Deadline for goods shipment |
| **Maturity Date** | Auto-calculated for usance LCs (B/L date + usance days) |

### Shipping Terms

| Field | Description |
|-------|-------------|
| **Incoterms** | FOB, CIF, CFR, etc. |
| **Port of Loading** | Origin port |
| **Port of Discharge** | Destination port |
| **Partial Shipment** | Allowed / Not Allowed |
| **Transshipment** | Allowed / Not Allowed |

4. Click **Save**

### Revolving LC Additional Fields

For revolving LCs, additionally set:
- **Revolving Type** - Cumulative or Non-Cumulative
- **Revolving Period** - Monthly, Quarterly, etc.
- **Max Drawdown Count** - Maximum number of drawdowns
- **Amount Per Period** - Maximum amount per period

### Back-to-Back LC Additional Fields

For back-to-back LCs:
- **Parent LC** - Select the master LC
- The system validates that the child LC amount does not exceed the parent
- Currency must match the parent LC
- Expiry date must be before the parent LC expiry

---

## 9.4 LC Workflow & Approvals

### Status Flow

```
Draft → Submitted → PM Approved → FD Approved → MD Approved
  → Bank Submitted → Opened → Shipped → Docs Received
  → Accepted → Settled → Closed
```

Any time: → **Cancelled**

### Multi-Level Approval

Approval level depends on the LC amount:

| LC Amount | Approval Required |
|-----------|------------------|
| Less than $10,000 | PM (Project Manager) only |
| $10,000 - $50,000 | PM + FD (Finance Director) |
| $50,000 and above | PM + FD + MD (Managing Director) |

### Submitting for Approval

1. Complete all required fields in the LC
2. Click **Submit**
3. The system routes the LC to the first approver based on the amount
4. Each approver receives a notification

### Approving an LC

1. Open the LC from the notification or the LC list
2. Review all details
3. Click **Approve** to advance to the next level, or **Reject** to send back
4. Once all required approvals are obtained, the LC status changes to **Bank Submitted**

---

## 9.5 LC Amendments

When changes are needed to an existing LC:

1. Open the LC and click **New Amendment**
2. Select the amendment type:
   - Amount Change
   - Expiry Extension
   - Shipment Date Change
   - Beneficiary Change
   - Terms Change
   - Other
3. Enter the new values
4. Submit for approval
5. After confirmation, update the LC with the bank's amendment reference

### Amendment Tracking

All amendments are tracked with:
- Original vs. new values
- Amendment date
- Bank confirmation reference
- Status (Draft → Submitted → Confirmed/Rejected)

---

## 9.6 Shipment Tracking

### Recording a Shipment

1. Go to **LC Management** > **Operations** > **Shipments**
2. Click **New** (or use the Shipments smart button on the LC)
3. Enter shipment details:

| Field | Description |
|-------|-------------|
| **LC** | Link to the parent LC |
| **Vessel/Aircraft** | Transport name |
| **B/L Number** | Bill of Lading number |
| **Container Numbers** | Container IDs (for FCL) |
| **Shipping Line** | Carrier name |
| **Shipment Type** | FCL, LCL, Air, or Land |
| **Port of Loading** | Origin port |
| **Port of Discharge** | Destination port |
| **Shipment Value** | Value of goods in this shipment |
| **Weight / Volume** | Physical dimensions |

### Shipment Status

```
Draft → Shipped → In Transit → Arrived → Cleared → Delivered
```

---

## 9.7 Document Management

### Document Checklist

The system automatically generates a document checklist based on the LC type. Standard documents include:

| Code | Document |
|------|----------|
| BL | Bill of Lading |
| CI | Commercial Invoice |
| PL | Packing List |
| CO | Certificate of Origin |
| INS | Insurance Certificate |
| IC | Inspection Certificate |
| CD | Customs Declaration |
| BE | Bill of Exchange |
| BC | Beneficiary Certificate |
| SA | Supplier's Declaration |

### Managing Documents

1. Go to **LC Management** > **Operations** > **Documents** (or use the Documents smart button on the LC)
2. Track each document:
   - **Status** - Pending, Received, Verified, Discrepant, Waived
   - **Received Date** - When the document arrived
   - **Discrepancies** - Any issues noted
   - **Attachments** - Upload scanned copies
3. For At-Sight LCs, all required documents must be verified before acceptance

---

## 9.8 Bank Charges

Track all bank fees associated with the LC:

1. Go to **LC Management** > **Operations** > **Bank Charges**
2. Record each charge:

| Charge Type | Description |
|------------|-------------|
| Opening | LC issuance fee |
| Amendment | Fee for LC amendments |
| Advising | Advising bank fee |
| Confirmation | Confirmation bank fee |
| Negotiation | Document negotiation fee |
| Payment | Payment processing fee |
| Telex | SWIFT/telex charges |
| Courier | Document courier charges |
| Stamp | Stamp duty |

Each charge includes:
- Amount in original currency
- Conversion to company currency (BDT)
- Linked journal entry for accounting integration
- Expense account allocation

---

## 9.9 LC Payments

### Recording Payments

1. Go to **LC Management** > **Operations** > **Payments** (LC Manager access)
2. Record each payment:

| Payment Type | Description |
|-------------|-------------|
| Margin Deposit | Initial margin paid to bank |
| LC Settlement | Final payment to beneficiary |
| Document Retirement | Fee to collect documents from bank |
| Interest | Interest on usance LCs |
| Charges | Bank charges |
| Other | Miscellaneous payments |

### Forex Gain/Loss Tracking

For each payment:
- Record the **Booked Exchange Rate** (rate at LC opening)
- Record the **Actual Exchange Rate** (rate at payment time)
- The system automatically calculates **Forex Gain/Loss**
- This is posted to the Exchange Rate Difference journal

---

## 9.10 LC Alerts

The system generates automated alerts for critical LC events:

### Alert Types

| Alert | Trigger | Severity |
|-------|---------|----------|
| Expiry Warning | 15 days before LC expiry | Critical |
| Shipment Overdue | Past latest shipment date | Critical |
| Document Pending | Required documents not received | Warning |
| Payment Due | Payment deadline approaching | Warning |
| Maturity Due | 7 days before usance maturity | Critical |
| Revolving Reset | Revolving LC period reset | Info |

### Managing Alerts

1. Go to **LC Management** > **Alerts**
2. View all active alerts sorted by severity
3. For each alert:
   - **Acknowledge** - Confirm you've seen the alert
   - **Resolve** - Mark the issue as addressed
   - **Dismiss** - Dismiss non-critical alerts
   - **Assign** - Assign to a team member for action

---

## 9.11 Configuration

### Port Management

1. Go to **LC Management** > **Configuration** > **Ports** (LC Manager access)
2. Add ports with:
   - **Port Code** - UN/LOCODE format (e.g., BDCGP for Chittagong)
   - **Country** - Port country
   - **Type** - Sea, Air, Land, or River
   - **Loading/Discharge** flags for validation

### Document Type Management

1. Go to **LC Management** > **Configuration** > **Document Types** (LC Manager access)
2. Configure required document types with codes and sequences

---

## 9.12 LC Dashboard

The LC Kanban view provides a visual overview of all LCs grouped by status:

- **Draft/Submitted** - LCs being prepared
- **Active** - LCs that are opened and in progress
- **Completed** - LCs that are settled and closed
- **Cancelled** - Cancelled LCs

Color-coded cards show key information at a glance: amount, beneficiary, expiry date, and days to expiry.
# Chapter 10: Inventory & Multi-Warehouse Management

---

## 10.1 Overview

The SD Multi-Warehouse module extends Odoo's inventory management with features critical for FMCG distribution: FEFO (First Expiry First Out) enforcement, inter-warehouse transfers, quality quarantine, and automated stock alerts.

---

## 10.2 Warehouse Configuration

### Setting Up a Warehouse

1. Go to **Inventory** > **Configuration** > **Warehouses**
2. Open an existing warehouse or click **New**
3. Configure standard fields (Name, Short Name, Company)
4. Under the **Smart Distribution** settings group:
   - **Enable SD Features** - Check to activate enhanced features for this warehouse
   - **Global Low Stock Threshold %** - Set the percentage threshold for low stock alerts
   - **Near Expiry Warning Days** - Days before expiry to trigger alerts (default: 30 days)
   - **Responsible User** - Assign a warehouse manager
   - **Allow Inter-Warehouse Transfer** - Enable transfers from this warehouse

### Location Types

Each warehouse can have multiple locations with special properties:

| Location Type | Purpose |
|--------------|---------|
| **Standard** | Regular storage locations |
| **Quarantine** | Products under quality inspection |
| **Quality Hold** | Stock held for quality verification |

To mark a location as quarantine:
1. Go to **Inventory** > **Configuration** > **Locations**
2. Open the location
3. Check **Quarantine Location**
4. Check **Quality Hold** if stock should not be available for reservation

---

## 10.3 FEFO (First Expiry First Out)

### How FEFO Works

The FEFO strategy ensures that products closest to their expiry date are picked and shipped first:

1. When stock is reserved for a delivery, the system sorts all available lots by expiry date
2. Lots nearest to expiry get the highest priority
3. Products without expiry dates get the lowest priority
4. This is applied automatically when processing deliveries

### Lot/Serial Number Management

Each batch of products received is assigned a lot number with expiry tracking:

| Field | Description |
|-------|-------------|
| **Lot/Serial Number** | Unique batch identifier |
| **Manufacturing Date** | When the product was manufactured |
| **Expiry Date** | Product expiration date |
| **Shelf Life Days** | Total shelf life (computed) |
| **Remaining Life Days** | Days until expiry (computed) |
| **Remaining Life %** | Percentage of shelf life remaining |
| **Expiry Status** | OK / Near Expiry / Expired / No Expiry |
| **Batch Number** | Internal batch reference |
| **Supplier Lot** | Supplier's lot reference |
| **Quality Status** | Pending / Approved / Rejected / Quarantine |
| **Country of Origin** | Country where product was made |
| **Certificate Number** | Quality certificate reference |

### Viewing Expiry Status

On any lot record, the expiry analysis section shows:
- A progress bar indicating remaining shelf life
- Color coding: Green (OK), Yellow (Near Expiry), Red (Expired)
- Days remaining count

---

## 10.4 Inter-Warehouse Transfers

### Creating a Transfer

1. Go to **Multi-Warehouse** > **Operations** > **Inter-Warehouse Transfers**
2. Click **New**
3. Fill in:
   - **Source Warehouse** - Where the products are coming from
   - **Destination Warehouse** - Where they are going
   - **Source Location** - Specific location in source warehouse
   - **Destination Location** - Specific location in destination warehouse
4. Add transfer lines:
   - **Product** - Select the product to transfer
   - **Lot** - Select the specific lot (if traceable)
   - **Quantity** - Number of units to transfer
   - The system shows the **Available Quantity** for reference
5. Click **Save**

### Transfer Workflow

```
Draft → Confirmed → In Transit → Completed
```

| Step | Action | What Happens |
|------|--------|--------------|
| **Draft** | Create transfer | No stock movement yet |
| **Confirmed** | Click Confirm | Stock picking is created in the source warehouse |
| **In Transit** | Picking validated | Products are in transit |
| **Completed** | Destination receiving | All pickings validated, stock updated |

---

## 10.5 Quarantine Management

### Sending Products to Quarantine

1. Go to **Multi-Warehouse** > **Operations** > **Quarantine**
2. Click **New**
3. Specify:
   - **Product** and **Lot** (if applicable)
   - **Quantity** to quarantine
   - **Source Location** - Where the products currently are
   - **Quarantine Location** - The quarantine area
   - **Reason** for quarantine
4. Click **Send to Quarantine**

### Quarantine Workflow

```
Draft → In Quarantine → Approved → Returned
                        ↘ Rejected
```

### Quality Inspection

While products are in quarantine:

1. Assign an **Inspector** (quality staff)
2. Set the **Inspection Date**
3. Record quality findings in the **Quality Notes**
4. Make a decision:
   - **Approve** - Products pass QC and return to stock
   - **Reject** - Products fail QC and remain in quarantine or are disposed

When approved, the system automatically creates a stock move to return products from quarantine to their original location.

---

## 10.6 Stock Alerts

### Automated Alerts

The system generates alerts automatically through daily cron jobs:

| Alert Type | Trigger | Severity |
|-----------|---------|----------|
| **Low Stock** | Product quantity falls below reordering minimum | Warning |
| **Near Expiry** | Product within configured days of expiry | Warning |
| **Expired** | Product has passed its expiry date | Critical |
| **Overstock** | Stock exceeds maximum threshold | Info |
| **QC Pending** | Products in quarantine awaiting inspection | Warning |

### Managing Alerts

1. Go to **Multi-Warehouse** > **Alerts** > **Stock Alerts**
2. View all active alerts, sorted by severity (critical first)
3. For each alert:
   - **Acknowledge** - Confirm awareness of the issue
   - **Resolve** - Mark as addressed after taking action
   - **Dismiss** - Dismiss non-actionable alerts
   - **Assign** - Assign to a team member

### Alert Configuration

1. Go to **Multi-Warehouse** > **Configuration** > **Expiry Alert Configuration**
2. Create alert configurations:
   - **Alert Type** - Email, Activity, or Both
   - **Product Categories** - Filter which products to monitor
   - **Warehouses** - Which warehouses to check
   - **Notify Users** - Who receives the alerts
3. Each configuration can target specific product categories and warehouses

---

## 10.7 Stock Reports

### Stock Report (SD Custom)

1. Go to **Inventory** > **Reporting** > **MIS Report** > **Stock Report**
2. Set filters:
   - **Product** - Specific product (optional)
   - **Product Category** - Filter by category (optional)
   - **Warehouse/Location** - Filter by location (optional)
   - **Company** - Filter by company (optional)
   - **Group By** - Product or Category
   - **Show Zero Stock** - Include products with no stock
3. Click **Print PDF** or **Print Excel**

The report shows:
- Product name and category
- Quantity on hand, reserved, and available
- Cost price per unit
- Total stock value

### Expiry Report

1. Go to **Multi-Warehouse** > **Reports** > **Stock Reports**
2. Filter by:
   - Warehouse
   - Product category
   - Expiry status (All, Near Expiry, Expired)
3. Generate PDF report showing products sorted by days remaining

---

## 10.8 Reordering

### Setting Reorder Points

1. Go to **Inventory** > **Products** > **Products**
2. Open a product
3. Under **Inventory** tab, set:
   - **Reordering Min Qty** - Minimum quantity threshold for SD low stock alerts
   - Use standard Odoo reordering rules for automatic purchase order generation

### Low Stock Dashboard

View all products below their reorder thresholds from **Multi-Warehouse** > **Dashboard** > **Stock Alerts Dashboard**.

---

## 10.9 Best Practices

1. **Assign lot numbers at receipt** - Always assign lots when receiving goods for proper FEFO and traceability
2. **Configure expiry alerts** - Set up expiry alert configurations for all critical product categories
3. **Process quarantine promptly** - Don't leave products in quarantine; inspect and decide quickly
4. **Review alerts daily** - Check the Stock Alerts dashboard at the start of each day
5. **Keep locations organized** - Use clear location naming conventions for easy identification
6. **Regular stock audits** - Periodically compare physical stock with system quantities
# Chapter 11: Manufacturing & Quality Control

---

## 11.1 Overview

The SD MRP (Manufacturing Resource Planning) Extension module enhances Odoo's manufacturing capabilities with cost tracking, quality control integration, production scheduling, batch management, and scrap tracking.

---

## 11.2 Bill of Materials (BOM)

### Creating a BOM

1. Go to **Manufacturing** > **Products** > **Bills of Materials**
2. Click **New**
3. Set the basic BOM information:
   - **Product** - The finished product
   - **BOM Type** - Standard, Phantom (kit), or Subcontract
   - **Quantity** - Quantity produced by this BOM
4. Add component lines:
   - **Product** - Raw material or component
   - **Quantity** - Amount needed per BOM
   - **Unit of Measure** - Measurement unit

### SD-Enhanced BOM Fields

Under the **Manufacturing Details** tab:

| Field | Description |
|-------|-------------|
| **SD BOM Type** | Standard, Phantom, or Subcontract |
| **Version** | BOM version number for version tracking |
| **Default Batch Size** | Standard production quantity |
| **Min Batch Size** | Minimum allowed production quantity |
| **Max Batch Size** | Maximum allowed production quantity |
| **Expected Yield %** | Expected production yield (0-100%) |
| **Scrap %** | Expected scrap percentage |
| **QC Required** | Check if quality control inspection is needed |

Under the **Cost Analysis** tab:

| Field | Description |
|-------|-------------|
| **Standard Cost** | Computed material cost from BOM lines |
| **Labor Cost Per Unit** | Direct labor cost input |
| **Overhead Cost Per Unit** | Factory overhead cost input |
| **Total Cost Per Unit** | Computed: Standard + Labor + Overhead |

### BOM Versioning

To create a new version of a BOM:

1. Open the current BOM
2. Click **New Version**
3. The system creates a copy with an incremented version number
4. The previous version is marked inactive
5. Only one version can be active at a time

### Alternative Materials

On each BOM line, you can specify:
- **Is Alternative** - Mark this as an alternative component
- **Alternative Products** - Products that can substitute this component
- **Scrap %** - Expected scrap for this specific component
- **Quantity with Scrap** - Computed quantity including scrap allowance

---

## 11.3 Production Orders (Manufacturing Orders)

### Creating a Production Order

1. Go to **Manufacturing** > **Orders** > **Manufacturing Orders**
2. Click **New**
3. Set:
   - **Product** - What you're manufacturing
   - **BOM** - Select the bill of materials (auto-selected if only one exists)
   - **Quantity** - How many to produce
   - **SD Production Type**:
     - **Standard** - Regular production
     - **Batch** - Batch production run
     - **Rework** - Reworking defective products
     - **Sample** - Sample/prototype production

### Production Workflow

```
Draft → Confirmed → Planned → Progress → Done
                                        ↘ Cancel
```

### SD-Enhanced Production Fields

**Production Details:**
- **Batch Number** - Auto-generated unique batch/lot number
- **Lot Producing** - Link to stock.lot for batch tracking

**Cost Tracking:**
- **Total Material Cost** - Computed from consumed raw materials
- **Total Labor Cost** - Computed from work order durations
- **Total Overhead Cost** - Applied from BOM specifications
- **Total Production Cost** - Sum of all costs
- **Unit Cost** - Cost per unit produced
- **Standard Cost** - From BOM for comparison
- **Cost Variance** - Difference between actual and standard
- **Cost Variance %** - Variance as a percentage

**Quality Control:**
- **QC Status** - Pending, In Progress, Passed, Failed

**Timing:**
- **Actual Start Date** / **Actual End Date** - Real production timing
- **Production Duration** - Duration in hours

**Scrap:**
- **Scrap Quantity** - Units scrapped
- **Scrap Reason** - Why scrap occurred

---

## 11.4 Quality Control

### QC Check Types

| Type | Description |
|------|-------------|
| **Visual** | Visual inspection of appearance |
| **Measurement** | Physical dimension checks |
| **Weight** | Weight verification |
| **Functional** | Performance testing |
| **Chemical** | Chemical composition analysis |

### Performing QC Checks

1. Open a production order with **QC Required** enabled
2. Navigate to the **Quality Control** tab
3. QC checks are listed with specifications:

| Field | Description |
|-------|-------------|
| **Check Type** | Type of inspection |
| **Specification** | What to check |
| **Target Value** | Expected value |
| **Min Value** | Minimum acceptable |
| **Max Value** | Maximum acceptable |
| **Actual Value** | Enter the measured result |
| **Result** - Pass or Fail (auto-determined by range) |

4. For each check, enter the **Actual Value**
5. Click **Pass** or **Fail** (or the system auto-determines based on the value)
6. The overall QC status updates:
   - All checks pass → **Passed**
   - Any check fails → **Failed**
   - Partially completed → **In Progress**

### QC Workflow

```
Pending → In Progress → Passed
                       ↘ Failed → (Rework or Scrap)
```

---

## 11.5 Work Orders

### Enhanced Work Order Features

Each work order (operation step) includes:

| Field | Description |
|-------|-------------|
| **Planned Start/End** | Scheduled timing |
| **Labor Hours** | Actual hours spent |
| **Labor Cost** | Computed from hours × rate |
| **Work Instructions** | HTML-formatted step-by-step guide |
| **Safety Notes** | Safety precautions for this operation |
| **QC Check Required** | Whether QC is needed at this step |
| **QC Passed** - QC result for this work order |
| **Scrap Qty** - Scrap produced at this step |

---

## 11.6 Production Scheduling

### Creating a Production Schedule

1. Go to **Manufacturing** > **SD Manufacturing** > **Production Schedule**
2. Click **New**
3. Set:
   - **Scheduled Date** - The date for production
   - **Work Center** - Which production line/machine
   - **Shift** - Day, Evening, or Night
   - **Available Hours** - Capacity for this period
4. Add schedule lines:
   - **Production Order** - Link to the MO
   - **Planned Hours** - Estimated duration
   - **Start Time** / **End Time** - Time slot
   - **Priority** - 0 (Normal) to 3 (Urgent)

### Schedule Workflow

```
Draft → Confirmed → In Progress → Done
```

### Capacity Utilization

The system calculates:
- **Available Hours** - Total capacity
- **Scheduled Hours** - Committed hours from all schedule lines
- **Utilization %** - (Scheduled / Available) × 100

Monitor utilization to avoid overloading work centers.

---

## 11.7 Scrap Management

### Recording Scrap

Scrap can be recorded at two levels:

**Production Order Level:**
1. Open the production order
2. Enter the **Scrap Quantity** and **Scrap Reason**

**Work Order Level:**
1. Open the work order
2. Enter the **Scrap Qty** and select a **Scrap Reason**

### Scrap Reasons

Configure scrap reasons from **Manufacturing** > **SD Manufacturing** > **Configuration** > **Scrap Reasons**:

| Field | Description |
|-------|-------------|
| **Name** | Reason description |
| **Code** | Short code for categorization |
| **Description** | Detailed explanation |

### Rework from Scrap

If scrapped items are reworkable:
1. The scrap record can be flagged as **Is Reworkable**
2. Click **Create Rework Order** to generate a new production order of type "Rework"
3. The rework order links back to the original scrap record
4. Rework costs are tracked separately

---

## 11.8 Cost Analysis

### Cost Breakdown

After a production order is completed, the system provides a detailed cost analysis:

| Cost Component | Source |
|---------------|--------|
| **Material Cost** | Actual cost of consumed raw materials |
| **Labor Cost** | Work order hours × labor rate |
| **Overhead Cost** | BOM overhead specification × quantity |
| **Other Costs** | Additional costs recorded manually |
| **Total Production Cost** | Sum of all components |
| **Unit Cost** | Total / Quantity Produced |

### Variance Analysis

The system compares actual vs. standard costs:

- **Cost Variance** = Actual Cost - Standard Cost
- **Cost Variance %** = (Variance / Standard Cost) × 100
- Negative variance = under budget (favorable)
- Positive variance = over budget (unfavorable)

---

## 11.9 Best Practices

1. **Keep BOMs up to date** - Regularly review and version your BOMs for accuracy
2. **Record actual values** - Always enter actual labor hours and scrap quantities for accurate costing
3. **Perform QC checks** - Never skip quality control, especially for food products
4. **Monitor utilization** - Keep work center utilization between 70-90% for optimal efficiency
5. **Analyze variances** - Regularly review cost variances to identify process improvements
6. **Document scrap reasons** - Always select a scrap reason for trend analysis
# Chapter 12: Accounting & Finance

---

## 12.1 Overview

The SD Accounting module provides a Bangladesh-compliant financial management system built on Odoo's accounting engine. It comes pre-configured with a complete chart of accounts, journals, fiscal positions, and Bangladesh-specific settings.

---

## 12.2 Chart of Accounts Structure

The system comes with 82 pre-configured accounts organized as follows:

### Assets (1000-1999)

| Range | Category | Key Accounts |
|-------|----------|-------------|
| 1001-1099 | Cash & Bank | Petty Cash, SCB USD, DBBL BDT, BRAC BDT |
| 1100-1199 | Accounts Receivable | Trade Receivables |
| 1200-1299 | Inventory | Raw Materials, Finished Goods |
| 1300-1399 | Advances & Prepayments | Vendor Advances, Prepaid Expenses |
| 1500-1599 | Fixed Assets | Equipment, Vehicles, Furniture |
| 1600-1699 | Accumulated Depreciation | Contra-asset for each fixed asset category |

### Liabilities (2000-2999)

| Range | Category | Key Accounts |
|-------|----------|-------------|
| 2000-2099 | Accounts Payable | Trade Payables |
| 2100-2199 | Tax Liabilities | VAT Payable, AIT Payable, Withholding Tax |
| 2200-2299 | LC Liabilities | LC Margin, LC Payable |
| 2300-2399 | Other Liabilities | Accrued Expenses, Customer Advances |

### Equity (3000-3999)

| Range | Category | Key Accounts |
|-------|----------|-------------|
| 3000-3099 | Share Capital | Paid-up Capital |
| 3100-3199 | Retained Earnings | Accumulated Profits |
| 3200-3299 | Current Year P&L | Profit/Loss for current fiscal year |
| 3300-3399 | Reserves | General Reserve, Statutory Reserve |

### Revenue (4000-4999)

| Range | Category | Key Accounts |
|-------|----------|-------------|
| 4000-4099 | Sales Revenue | Domestic Sales, Export Sales |
| 4100-4199 | E-Commerce Sales | Online Platform Revenue |
| 4200-4299 | Returns & Discounts | Sales Returns, Trade Discounts |
| 4900-4999 | Other Income | Interest Income, Gain on Exchange |

### Cost of Goods Sold (5000-5999)

| Range | Category | Key Accounts |
|-------|----------|-------------|
| 5100-5199 | Stock Movements | Cost of Goods Sold |
| 5200-5299 | Purchases | Purchase Returns |
| 5300-5999 | Landing Costs | Customs Duty, Freight, Insurance |

### Expenses (6000-6999)

| Range | Category | Key Accounts |
|-------|----------|-------------|
| 6000-6099 | Personnel | Salaries, Wages, Benefits |
| 6100-6199 | Logistics | Transport, Warehouse, Delivery |
| 6200-6299 | Administrative | Rent, Utilities, Office Supplies |
| 6300-6399 | Banking & LC | Bank Charges, LC Fees, Interest |
| 6700-6799 | Depreciation | Asset Depreciation Expense |

---

## 12.3 Journal Entries

### Creating a Manual Journal Entry

1. Go to **Accounting** > **Journal Entries**
2. Click **New**
3. Select the **Journal** (e.g., Miscellaneous Operations)
4. Add journal item lines:
   - **Account** - Select the account
   - **Partner** - Related contact (if applicable)
   - **Label** - Description of the entry
   - **Debit** or **Credit** - Enter the amount
5. Ensure debits equal credits (the entry must balance)
6. Click **Post** to confirm

### Automatic Journal Entries

The system creates journal entries automatically for:
- Customer invoices (Sales journal)
- Vendor bills (Purchase journal)
- Payments (Bank/Cash journals)
- LC operations (LC journal)
- Exchange rate differences (USLEXCH journal)
- Manufacturing costs
- Landing cost allocations

---

## 12.4 Customer Invoicing

### Creating an Invoice

1. Go to **Accounting** > **Customers** > **Invoices**
2. Click **New**
3. Select the **Customer**
4. Add invoice lines with products, quantities, and prices
5. Verify taxes are applied correctly
6. Click **Confirm** to post

### Payment Registration

1. Open a confirmed invoice
2. Click **Register Payment**
3. Select:
   - **Journal** - Bank or Cash
   - **Payment Method** - Manual, Check, etc.
   - **Amount** - Payment amount
   - **Date** - Payment date
4. Click **Create Payment**

### Commitment Management

After posting an invoice, you can track payment commitments:

1. On the invoice, set the **Commitment Date** (promise date)
2. Add a **Commitment Note** describing the payment agreement
3. The system tracks:
   - **No Commitment** - No date set
   - **Pending** - Commitment date is in the future
   - **Notified** - Notification sent on due date
   - **Overdue** - Past the commitment date without payment

> See Chapter 15 for complete commitment management details.

---

## 12.5 Vendor Bills

### Recording a Vendor Bill

1. Go to **Accounting** > **Vendors** > **Bills**
2. Click **New**
3. Select the **Vendor**
4. Add bill lines with products, quantities, and prices
5. Verify taxes
6. Click **Confirm**

### Paying Vendor Bills

1. Open a confirmed bill
2. Click **Register Payment**
3. Select the payment journal and amount
4. Click **Create Payment**

---

## 12.6 Bank & Cash Management

### Bank Reconciliation

1. Go to **Accounting** > **Bank** or **Accounting** > **Dashboard**
2. Click on the bank journal card
3. Match bank statement lines with journal entries:
   - Auto-matched items are suggested
   - Manually match remaining items
4. Click **Validate** to reconcile

### Multi-Currency Transactions

For transactions in USD or other foreign currencies:

1. The system uses the exchange rate configured for the transaction date
2. Differences between the booking rate and actual rate are:
   - Recorded in the Exchange Rate Difference journal
   - Tracked as forex gain or loss

---

## 12.7 Financial Reports

### Standard Reports

Access from **Accounting** > **Reporting**:

| Report | Description |
|--------|-------------|
| **Profit & Loss** | Revenue, expenses, and net profit |
| **Balance Sheet** | Assets, liabilities, and equity |
| **Trial Balance** | Account balances for a period |
| **General Ledger** | Detailed account transactions |
| **Aged Receivable** | Customer outstanding analysis |
| **Aged Payable** | Vendor outstanding analysis |
| **Cash Flow Statement** | Cash inflows and outflows |

### SD Custom Reports

| Report | Location | Description |
|--------|----------|-------------|
| **Cash Book** | Accounting > Reporting > Daily Reports | Daily cash transactions |
| **Day Book** | Accounting > Reporting > Daily Reports | Daily transaction journal |
| **Bank Book** | Accounting > Reporting > Daily Reports | Daily bank transactions |
| **Budget Report** | Accounting > Reporting > Budget | Budget vs. actual comparison |

### Financial Report Generation

1. Go to **Reporting** > **Generate Report**
2. Select the report type:
   - Profit & Loss
   - Balance Sheet
   - Sales Summary
   - Inventory Valuation
3. Set the date range (or as-of date for Balance Sheet)
4. Select warehouse (for inventory reports)
5. Click **Generate**

---

## 12.8 Asset Management

### Fixed Asset Setup

1. Go to **Accounting** > **Assets** (if om_account_asset is installed)
2. Create asset records with:
   - Asset name and category
   - Purchase value
   - Depreciation method (Straight Line, Declining Balance)
   - Useful life (years/months)
   - Depreciation account

### Depreciation

The system calculates and posts depreciation entries automatically based on the configured schedule.

---

## 12.9 Fiscal Year Management

### Period Closing

1. Go to **Accounting** > **Configuration** > **Fiscal Years** (om_fiscal_year)
2. At period end:
   - Post all pending journal entries
   - Reconcile all bank accounts
   - Run depreciation entries
   - Generate closing reports
3. Lock the period to prevent further modifications

### Year-End Process

1. Complete all period-end activities for all 12 months
2. Generate annual financial statements
3. Post year-end closing entries
4. Lock the fiscal year
5. The system carries forward retained earnings automatically
# Chapter 13: Bangladesh VAT & AIT Compliance

---

## 13.1 Overview

The SD Bangladesh VAT/AIT module implements compliance with the Bangladesh Value Added Tax and Supplementary Duty Act 2012. It automates the generation of official NBR (National Board of Revenue) tax forms known as Mushak, including forms 6.3, 6.4, and 6.5, and manages Advance Income Tax (AIT) deductions.

---

## 13.2 Tax Configuration

### VAT Rates

| Rate | Application |
|------|------------|
| **15%** | Standard rate for most goods and services |
| **5%** | Reduced rate for specific items |
| **0%** | Export and zero-rated items |
| **Exempt** | VAT-exempt products/services |

### AIT Rates

AIT rates depend on the transaction type and whether the vendor has a TIN:

| Transaction | With TIN | Without TIN |
|------------|----------|-------------|
| **Goods Import** | 5% | 7.5% |
| **Services Import** | 7.5% | 10% |

### Configuring Tax Settings

1. Go to **Accounting** > **Bangladesh VAT/AIT** > **Configuration**
2. Set:
   - **VAT Rate** - Standard percentage
   - **AIT Rate (with TIN)** - Rate for TIN-holding vendors
   - **AIT Rate (without TIN)** - Rate for vendors without TIN
   - **Tax Accounts** - Map to the appropriate chart of accounts

---

## 13.3 Mushak 6.3 - Sales VAT Challan

### What is Mushak 6.3?

Mushak 6.3 is the official VAT challan (tax invoice) that must be issued for every taxable sale in Bangladesh. It records the VAT collected from customers and serves as proof of tax collection.

### Generating Mushak 6.3

1. Go to **Accounting** > **Bangladesh VAT/AIT** > **Mushak Forms** > **Mushak 6.3**
2. Click **New** (or generate from a confirmed invoice)
3. The form contains:

**Seller Information:**
- Company name, address
- BIN (Business Identification Number)
- Tax circle and zone

**Buyer Information:**
- Customer name, address
- Customer BIN (if available)
- Customer TIN (if available)

**Line Items:**
- Product description
- Quantity
- Unit price
- Value (Quantity × Price)
- SD (Supplementary Duty) amount and rate
- VAT amount and rate
- Total amount including taxes

4. Verify all calculations
5. Click **Validate** to confirm the challan
6. Click **Print** to generate the PDF for records/NBR submission

### Auto-Generation from Invoices

When a customer invoice is confirmed with VAT:
- The system can automatically generate a draft Mushak 6.3
- The challan number is auto-generated using the configured sequence
- Line items are populated from the invoice

### Mushak 6.3 Status

```
Draft → Validated → Printed → Cancelled
```

---

## 13.4 Mushak 6.4 - VAT Deduction at Source (VDS)

### What is Mushak 6.4?

Mushak 6.4 records VAT Deducted at Source when payments are made to vendors. Government entities and large organizations are required to deduct VAT at source on payments exceeding certain thresholds.

### Generating Mushak 6.4

1. Go to **Accounting** > **Bangladesh VAT/AIT** > **Mushak Forms** > **Mushak 6.4**
2. Click **New**
3. Enter:
   - **Vendor** details and BIN
   - **Deduction Date**
   - **Invoice/Bill Reference**
   - **Taxable Amount**
   - **VAT Rate** and **Deduction Amount**
   - **Period** (month/year of deduction)
4. Click **Validate**

### VDS Calculation

- VDS is typically **3%** of the VAT amount on the invoice
- The deducted amount must be deposited to the government treasury within a specified period

---

## 13.5 Mushak 6.5 - VAT Credit Note

### What is Mushak 6.5?

Mushak 6.5 is the VAT credit note issued when goods are returned or when corrections are needed to previously issued Mushak 6.3 challans.

### Generating Mushak 6.5

1. Go to **Accounting** > **Bangladesh VAT/AIT** > **Mushak Forms** > **Mushak 6.5**
2. Click **New**
3. Link to:
   - **Original Mushak 6.3** - The challan being corrected
   - **Original Invoice** - The source invoice
4. Enter the credit note details:
   - **Return/Correction Reason**
   - **Line items** with quantities and values being returned/corrected
   - **VAT amount** being credited back
5. Click **Validate**

### Auto-Generation from Sales Returns

When a sales return is approved and processed:
- A draft Mushak 6.5 can be auto-generated
- It links to the original Mushak 6.3
- The VAT credit amount is calculated automatically

---

## 13.6 AIT Deduction Management

### Recording AIT Deductions

1. Go to **Accounting** > **Bangladesh VAT/AIT** > **AIT Deductions**
2. Click **New**
3. Enter:
   - **Vendor/Buyer** - The party involved
   - **TIN** - Tax Identification Number (determines the rate)
   - **Transaction Amount** - Base amount
   - **Transaction Type** - Goods or Services
   - **AIT Rate** - Auto-determined based on TIN and type
   - **AIT Amount** - Auto-calculated
   - **Period** - Tax period
4. Click **Validate**

### AIT Tracking

The system tracks AIT on:
- Import purchases (linked to LC and landing cost)
- Vendor bills
- Contract payments
- Government tender payments

---

## 13.7 VAT/AIT Reporting

### Monthly VAT Return

Generate a summary of all VAT collected and paid during a period:

1. Go to **Accounting** > **Bangladesh VAT/AIT** > **Reporting**
2. Select the period (month)
3. The report shows:
   - Total VAT collected (Mushak 6.3)
   - Total VAT deducted at source (Mushak 6.4)
   - Total VAT credits issued (Mushak 6.5)
   - Net VAT payable
   - AIT deducted and deposited

### NBR Submission Reports

The system generates reports formatted for NBR (National Board of Revenue) submission:
- Monthly VAT return summary
- Mushak form listings
- AIT deduction certificates
- Purchase and sales registers

---

## 13.8 Best Practices

1. **Generate Mushak 6.3 for every taxable sale** - This is a legal requirement in Bangladesh
2. **Validate BIN and TIN** - Ensure customer/vendor tax IDs are correct for proper reporting
3. **File returns on time** - VAT returns are typically due by the 15th of the following month
4. **Keep records for 5 years** - Bangladesh tax law requires retention of all tax documents
5. **Reconcile Mushak with invoices** - Regularly verify that all invoices have corresponding Mushak forms
6. **Track VDS certificates** - Maintain records of all VAT deducted at source for credit claims
# Chapter 14: Credit Control Management

---

## 14.1 Overview

The SD Credit Control module manages customer credit limits, monitors payment behavior, and automates follow-up activities for overdue payments. It helps prevent bad debts and maintain healthy cash flow.

---

## 14.2 Credit Policy Configuration

### Creating a Credit Policy

1. Go to **Accounting** > **Credit Control** > **Configuration** > **Credit Policies**
2. Click **New**
3. Define the policy:
   - **Name** - Policy name (e.g., "Standard 30-Day Policy")
   - **Description** - Policy details

### Follow-Up Levels

Each credit policy has multiple follow-up levels:

| Level | Typical Action | Timing |
|-------|---------------|--------|
| Level 1 | Friendly reminder email | 1-7 days overdue |
| Level 2 | Formal notice | 8-15 days overdue |
| Level 3 | Phone call + email | 16-30 days overdue |
| Level 4 | Final demand letter | 31-60 days overdue |
| Level 5 | Credit hold + legal notice | 60+ days overdue |

For each level, configure:
- **Channel** - Email, Phone, Letter, or All
- **Email Template** - The message template to send
- **Days Overdue** - Trigger threshold
- **Block Sales** - Whether to block new orders at this level
- **Block Deliveries** - Whether to block deliveries at this level

---

## 14.3 Customer Credit Setup

### Setting Credit Limits

1. Go to **Contacts** (or **Accounting** > **Customers**)
2. Open the customer record
3. In the **Credit Control** tab:

| Field | Description |
|-------|-------------|
| **Credit Limit** | Maximum outstanding amount allowed (BDT) |
| **Credit Policy** | Which follow-up policy applies |
| **Risk Category** | Low, Medium, High, or Blocked |
| **Payment Terms** | Standard payment terms for this customer |

### Credit Scoring

The system calculates a **Payment Behavior Score** (0-100) based on:
- On-time payment percentage
- Average days to pay
- Number of overdue instances
- History of defaults

| Score Range | Risk Level | Description |
|------------|-----------|-------------|
| 80-100 | Low | Consistently pays on time |
| 60-79 | Medium | Occasional late payments |
| 40-59 | High | Frequently late, needs monitoring |
| 0-39 | Blocked | Default risk, credit should be withheld |

---

## 14.4 Credit Check at Sales Order Confirmation

### How It Works

When a salesperson attempts to confirm a sales order, the system automatically:

1. **Calculates Credit Exposure:**
   - Outstanding receivables (unpaid invoices)
   - Pending sales orders (confirmed but not yet invoiced)
   - The current order amount

2. **Compares Against Credit Limit:**
   - If Total Exposure > Credit Limit → **Confirmation is blocked**
   - If Total Exposure ≤ Credit Limit → Confirmation proceeds

3. **Handles Over-Limit Situations:**
   - The salesperson sees a warning with the credit details
   - A manager can override the block if authorized
   - The override is logged in the audit trail

### Credit Exposure Calculation

```
Total Credit Exposure = Outstanding Invoices + Pending SOs + Current SO Amount
Available Credit = Credit Limit - Total Credit Exposure
```

---

## 14.5 Aging Analysis

The system maintains real-time aging analysis for each customer:

| Aging Bucket | Description |
|-------------|-------------|
| **Current** | Not yet due |
| **1-30 Days** | 1 to 30 days overdue |
| **31-60 Days** | 31 to 60 days overdue |
| **61-90 Days** | 61 to 90 days overdue |
| **Over 90 Days** | More than 90 days overdue |

### Viewing Aging Analysis

1. Go to **Accounting** > **Credit Control** > **Credit Dashboard**
2. The dashboard shows:
   - Total outstanding by aging bucket
   - Top overdue customers
   - Risk distribution across customer base
   - Trend charts

---

## 14.6 Overdue Payment Management

### Viewing Overdue Payments

1. Go to **Accounting** > **Credit Control** > **Overdue Payments**
2. View all overdue invoices sorted by days overdue
3. Filter by customer, aging bucket, or risk level

### Follow-Up Actions

For each overdue payment, available actions include:
- **Send Reminder** - Trigger the next follow-up level email
- **Make Call** - Log a phone call with notes
- **Send Letter** - Generate a formal demand letter
- **Place on Hold** - Block new sales to this customer
- **Write Off** - Mark as bad debt (manager only)

### Automated Follow-Ups

If a credit policy is assigned, the system automatically:
- Sends reminder emails at configured intervals
- Escalates follow-up actions based on days overdue
- Blocks sales/deliveries when configured thresholds are reached
- Logs all follow-up activities in the chatter

---

## 14.7 Credit Hold

### Placing a Customer on Credit Hold

1. Open the customer record
2. In the **Credit Control** tab, set **Risk Category** to **Blocked**
3. Or, from the Credit Dashboard, select the customer and click **Place on Hold**

### Effects of Credit Hold

When a customer is on credit hold:
- New sales orders **cannot be confirmed**
- Existing orders may be blocked from delivery (based on policy)
- A clear indicator appears on the customer and order forms

### Removing Credit Hold

1. Open the customer record
2. Change **Risk Category** back to Low, Medium, or High
3. Add a note explaining the reason for removal
4. The sales team is notified

---

## 14.8 Credit Dashboard

The Credit Dashboard provides a visual overview of the entire credit portfolio:

| Widget | Shows |
|--------|-------|
| **Total Receivables** | Sum of all outstanding invoices |
| **Overdue Amount** | Sum of all overdue invoices |
| **High Risk Customers** | Count of customers with high/block risk |
| **Aging Chart** | Bar chart of receivables by aging bucket |
| **Top Overdue** | List of customers with highest overdue amounts |

Access: **Accounting** > **Credit Control** > **Credit Dashboard**

---

## 14.9 Best Practices

1. **Set credit limits for every customer** - Never leave credit limit at zero/unlimited
2. **Assign credit policies** - Ensure every customer has an appropriate follow-up policy
3. **Review the dashboard weekly** - Stay on top of aging receivables
4. **Act on overdue payments quickly** - The older a debt, the harder it is to collect
5. **Document all follow-up actions** - Use the chatter to log calls, emails, and decisions
6. **Review risk scores monthly** - Adjust credit limits based on payment behavior
7. **Coordinate with sales** - Ensure the sales team understands credit policies
# Chapter 15: Commitment Management

---

## 15.1 Overview

The SD Commitment module tracks payment promises (commitments) made by customers or to vendors. It provides automated notifications when commitment dates arrive and maintains a complete history of all commitment changes.

---

## 15.2 Setting Up a Commitment

### On a Customer Invoice

1. Open a confirmed customer invoice
2. In the **Commitment** section (visible after posting):

| Field | Description |
|-------|-------------|
| **Commitment Note** | Description of the payment promise |
| **Commitment Description** | Detailed explanation of terms |
| **Commitment Due Date** | The date payment is promised |

3. Fill in the commitment details
4. Click **Save**

### Commitment Status

| Status | Description |
|--------|-------------|
| **No Commitment** | No commitment date set on the invoice |
| **Pending** | Commitment date is set and has not yet arrived |
| **Notified** | Notification was sent on the due date |
| **Overdue** | Past the commitment date without payment |

The status is computed automatically based on:
- Whether a commitment date exists
- Whether the current date has passed the commitment date
- Whether payment has been received
- Whether the notification has been sent

---

## 15.3 Commitment Notifications

### Automatic Notification

A daily cron job checks all invoices with commitments:

1. **On the due date:** The system sends an email notification to the customer reminding them of their payment commitment
2. **For overdue commitments:** Follow-up notifications are sent based on the credit policy

### Manual Notification

You can also send commitment reminders manually:

1. Open the invoice with a commitment
2. Click **Send Commitment Reminder** (if available)
3. The system sends the configured email template

---

## 15.4 Revising a Commitment

When a customer requests a change to their payment commitment:

1. Open the invoice
2. Click **Revise Commitment Date**
3. A wizard opens:
   - Shows the current commitment date
   - Enter the **New Commitment Date**
   - Enter the **Reason** for revision
4. Click **Confirm**

### Revision History

All commitment revisions are tracked in a history log:

| Field | Description |
|-------|-------------|
| **Previous Date** | The old commitment date |
| **New Date** | The revised date |
| **Revised By** | User who made the change |
| **Revision Date** | When the change was made |
| **Reason** | Why the commitment was changed |

The history is append-only — revisions cannot be deleted, ensuring a complete audit trail.

---

## 15.5 Commitment Tracking

### Viewing All Commitments

From any invoice with a commitment:
- Click the **Commitment** smart button to see the full history
- The chatter logs all commitment-related activities

### Reports

Commitment data feeds into:
- **Credit Control** aging analysis
- **Executive Dashboard** receivables summary
- **Aged Receivable** report in Accounting

---

## 15.6 Best Practices

1. **Always set a commitment date** - Even if the date is tentative, it provides a tracking point
2. **Document the reason** - Note why the customer made the commitment (phone call, email, meeting)
3. **Follow up proactively** - Contact customers a day or two before the commitment date
4. **Limit revisions** - Multiple revisions may indicate a payment problem; escalate accordingly
5. **Use with credit control** - Commitment data enhances the credit risk assessment
# Chapter 16: Customer Zone Management

---

## 16.1 Overview

The SD Customer Zones module provides geographic zone management for organizing customers by area. This is particularly useful for FMCG distribution companies that need to plan delivery routes, manage sales territories, and analyze sales by geographic region.

---

## 16.2 Zone Structure

The zone hierarchy follows this structure:

```
Zone (e.g., Dhaka North)
  └── Block Area (e.g., Mirpur Block A)
        └── Customer/Contact
```

---

## 16.3 Managing Zones

### Creating a Zone

1. Go to **Contacts** > **Customer Zones** > **Zones**
2. Click **New**
3. Fill in:
   - **Zone Name** - Descriptive name (e.g., "Dhaka North", "Chittagong City")
   - **Zone Code** - Short identifier (e.g., "DN", "CTG")
   - **Color** - Visual color for the zone card
4. Click **Save**

### Zone Card View

The zones are displayed as visual cards (tile grid view) showing:
- Zone name and code
- Color indicator
- Number of assigned customers
- Number of block areas within the zone

### Editing a Zone

1. Open the zone from the list or card view
2. Click **Edit**
3. Modify the name, code, or color
4. Click **Save**

---

## 16.4 Managing Block Areas

### Creating a Block Area

1. Go to **Contacts** > **Customer Zones** > **Block Areas** (or use the Block Areas tab within a Zone)
2. Click **New**
3. Fill in:
   - **Block Area Name** - Name (e.g., "Mirpur Block A")
   - **Zone** - Parent zone
   - **Description** - Additional details
4. Click **Save**

### Block Area Constraints

- Each block area belongs to exactly one zone
- Block area names must be unique within their zone
- If a customer's zone is changed, their block area is automatically cleared

---

## 16.5 Assigning Customers to Zones

### From the Customer Record

1. Go to **Contacts**
2. Open the customer record
3. In the contact form, find the zone fields:
   - **Zone** - Select the zone from the dropdown
   - **Block Area** - Select the block area (filtered by the selected zone)
4. Click **Save**

### Bulk Assignment

To assign multiple customers to a zone at once:

1. Go to **Contacts** > **Contacts** (list view)
2. Select multiple customers using checkboxes
3. Click the **Action** (gear) menu
4. Select **Set Zone** (if available) or use the import function

---

## 16.6 Zone Visualization

### Interactive Zone Map

The module provides an OWL-based interactive component for visualizing zones:

1. Go to **Contacts** > **Customer Zones**
2. The visual interface shows:
   - Zone cards with customer counts
   - Color-coded zone indicators
   - Clickable zones to drill into block areas and customers

### Filtering by Zone

In any list view with customer/partner data:
1. Use the **Group By** dropdown
2. Select **Zone** to organize customers by their geographic zone
3. Or filter by a specific zone to see only those customers

---

## 16.7 Use Cases

### Delivery Route Planning

- Group customers by zone for efficient delivery routing
- Assign delivery teams to specific zones
- Plan delivery schedules by block area

### Sales Territory Management

- Assign salespeople to specific zones
- Track sales performance by zone
- Identify underperforming areas

### Market Analysis

- Compare sales across zones
- Identify growth opportunities in specific areas
- Track customer density by zone

---

## 16.8 Best Practices

1. **Define zones based on geography** - Use natural boundaries (areas, neighborhoods) for practical routing
2. **Keep block areas manageable** - Don't create too many sub-areas; 5-15 customers per block is ideal
3. **Use consistent naming** - Follow a naming convention for zones and blocks
4. **Review periodically** - As your customer base grows, reorganize zones to maintain balance
5. **Assign all active customers** - Every active customer should belong to a zone for complete reporting
# Chapter 17: Human Resources & Payroll

---

## 17.1 Overview

The SD HR Extension module and the integrated Open HRMS suite provide comprehensive human resource management tailored for Bangladeshi businesses. This includes employee lifecycle management, attendance tracking, leave management, loan processing, and payroll.

---

## 17.2 Employee Management

### Creating an Employee

1. Go to **Employees**
2. Click **New**
3. Fill in the employee details:

**Personal Information:**
- **Name** - Full name
- **Work Email** / **Work Phone**
- **Department**, **Job Position**
- **Manager** - Direct supervisor

**BD Compliance Tab (SD Extension):**
- **Employee Code** - Auto-generated (format: EMPYYYY0001)
- **NID Number** - Bangladesh National ID (10, 13, or 17 digits)
- **TIN Number** - Tax Identification Number
- **Passport Number** and **Expiry Date**

**Bank Details:**
- **Bank** - Select the bank
- **Bank Account Number**
- **Branch**
- **Routing Number**

**Employment Details:**
- **Joining Date** - Start date of employment
- **Confirmation Date** - Date of probation completion
- **Employment Type** - Permanent, Probation, Contract, Temporary, Intern
- **Years of Service** - Auto-calculated from joining date
- **Is on Probation** - Auto-determined
- **Gratuity Eligible** - Yes if 5+ years of service (Bangladesh law)

**Emergency Contact:**
- **Contact Name**
- **Contact Phone**
- **Relationship**

**Provident Fund:**
- **PF Enrolled** - Whether enrolled in provident fund
- **PF Number** - PF account number
- **PF Joining Date**
- **PF Contribution %** - Default 10%

5. Click **Save**

### Employee Self-Service

Employees can access their own records through the portal to:
- View personal information
- Request leave
- View payslips
- Submit loan applications
- Check attendance records

---

## 17.3 Attendance Management

### Clocking In/Out

1. Go to **Employees** > **Attendance** > **My Attendance**
2. Click **Check In** when arriving at work
3. Click **Check Out** when leaving

### SD Enhanced Attendance Features

The system automatically calculates:

| Field | Description |
|-------|-------------|
| **Attendance Date** | Date of attendance |
| **Day of Week** | Bangladesh format (Saturday = 0) |
| **Scheduled Hours** | Standard 8 hours |
| **Actual Hours** | Hours worked (check-out minus check-in) |
| **Overtime Hours** | Hours beyond scheduled (after 15 min grace) |
| **Late Hours** | Hours of late arrival (after 15 min grace) |
| **Attendance Status** | Present, Absent, Half Day, Leave, Holiday |
| **Is Late** | Arrived after grace period |
| **Is Early Leave** | Left before scheduled end |

### Overtime Approval

1. When overtime is detected, it shows as **Unapproved**
2. A manager reviews and clicks **Approve Overtime**
3. The approver is recorded

### Attendance Summary

1. Go to **Employees** > **Attendance** > **Attendance Summary**
2. View monthly summaries per employee:

| Field | Description |
|-------|-------------|
| **Working Days** | Total working days in the month |
| **Present Days** | Days attended |
| **Absent Days** | Days not attended |
| **Half Days** | Days with partial attendance |
| **Late Days** | Days with late arrival |
| **Total Scheduled Hours** | Expected hours |
| **Total Actual Hours** | Actual hours worked |
| **Total Overtime Hours** | Extra hours worked |
| **Approved Overtime Hours** | Approved overtime |

### Generating Monthly Summaries

1. Go to **Attendance Summary** list
2. Click **Generate Monthly Summary**
3. Select the month and year
4. The system creates summaries for all active employees

---

## 17.4 Leave Management

### Leave Types (Bangladesh Labor Act)

| Leave Type | Days/Year | Description |
|-----------|-----------|-------------|
| **Annual Leave** | 10 | Earned leave, can be accumulated |
| **Casual Leave** | 10 | Short-notice personal leave |
| **Sick Leave** | 14 | Medical leave, may require certificate |
| **Maternity Leave** | 112 (16 weeks) | For female employees |
| **Paternity Leave** | As per policy | For male employees |
| **Compensatory Off** | As earned | For working on holidays |

### Requesting Leave

1. Go to **Employees** > **Leaves** > **My Leaves** (or use the Leaves app)
2. Click **New**
3. Fill in:
   - **Leave Type** - Select the type
   - **From** and **To** - Date range
   - **Duration** - Number of days
   - **Leave Reason** - Why you need the leave
   - **Contact During Leave** - Your reachable phone number
   - **Handover To** - Employee who will handle your responsibilities
   - **Handover Notes** - Instructions for the handover person
   - **Medical Certificate** - Upload for sick leave (if applicable)
4. Click **Submit**

### Leave Approval

1. Managers receive a notification
2. Review the leave request
3. **Approve** or **Refuse** with a reason
4. The **Approval Date** is recorded

### Annual Leave Allocation

The system can automatically create annual leave allocations:

1. Go to **Leaves** > **Configuration** > **Leave Types**
2. Use **Create Annual Allocations** to batch-create allocations for all employees:
   - Annual Leave: 10 days
   - Casual Leave: 10 days
   - Sick Leave: 14 days
3. Only permanent and probation employees receive allocations

---

## 17.5 Loan Management

### Employee Loans

The system supports multiple loan types for employees:

| Loan Type | Description |
|-----------|-------------|
| **Salary Advance** | Advance against upcoming salary |
| **Personal Loan** | General personal purpose loan |
| **Emergency Loan** | Emergency or medical needs |
| **Festival Loan** | Festival-related advance (Eid, etc.) |

### Applying for a Loan

1. Go to **Employees** > **Loans**
2. Click **New**
3. Fill in:
   - **Employee** - Select the employee
   - **Loan Type** - Select the type
   - **Loan Amount** - Principal amount (BDT)
   - **Interest Rate** - Interest percentage (if applicable)
   - **Tenure (Months)** - Repayment period
   - **First EMI Date** - When deductions start
4. The system calculates:
   - **EMI Amount** - Monthly installment
   - **Total Payable** - Principal + Interest
5. Click **Submit**

### Loan Workflow

```
Draft → Submitted → Approved → Disbursed → Closed
                    ↘ Rejected
```

| Step | Action | What Happens |
|------|--------|--------------|
| **Draft** | Employee/HR creates loan | Loan details entered |
| **Submitted** | Click Submit | Sent for approval |
| **Approved** | Manager approves | Ready for disbursement |
| **Disbursed** | Finance disburses | EMI deductions begin |
| **Closed** | Full repayment | Loan completed |
| **Rejected** | Manager rejects | With reason |

### EMI Calculation

The system uses the standard EMI formula:

```
EMI = P × r × (1+r)^n / ((1+r)^n - 1)
```

Where:
- P = Principal amount
- r = Monthly interest rate
- n = Number of months

### Loan Deductions

EMI deductions are tracked through payslip integration:
- Each payslip records the deduction amount
- The outstanding balance reduces with each deduction
- The total loan balance is visible on the employee record

---

## 17.6 Payroll

### Payroll Processing

1. Go to **Payroll** (from the Payroll app)
2. Generate payslips:
   - Select the **Payroll Period** (month)
   - Select **Employees** (or batch for all)
   - Click **Generate Payslips**
3. Review each payslip:
   - Basic salary
   - Allowances (house rent, medical, conveyance, etc.)
   - Overtime pay
   - Deductions (PF, tax, loan EMI, etc.)
   - Net pay
4. Click **Confirm** to finalize each payslip
5. Batch confirm all payslips when ready

### SD Payslip Report

The system provides enhanced payslip reports with Bangladeshi formatting:
- Company and employee details
- Earnings breakdown
- Deductions breakdown
- Net pay in figures and words
- Bank account details for direct deposit

---

## 17.7 Employee Transfers

To transfer an employee between departments or branches:

1. Go to **Employees** > select the employee
2. Use the **Transfer** feature (from hr_employee_transfer addon)
3. Specify:
   - **New Department**
   - **New Job Position**
   - **New Manager**
   - **Transfer Date**
   - **Reason**
4. Submit for approval

---

## 17.8 Employee Documents & Expiry

### Document Tracking

The system tracks employee document expiry:
- Passport expiry
- Work permit expiry
- Certification expiry
- License expiry

### Expiry Notifications

When documents are approaching expiry:
- Automatic reminders are sent to HR and the employee
- Alerts appear on the HR dashboard
- Configurable warning periods (30, 60, 90 days)

---

## 17.9 HR Dashboard

Access the comprehensive HR dashboard from **Employees** > **Dashboard**:

| Widget | Shows |
|--------|-------|
| **Total Employees** | Headcount by department |
| **Attendance Today** | Check-in status |
| **Leave Summary** | Pending/approved leaves |
| **Loan Summary** | Active loans and balances |
| **Birthdays** | Upcoming employee birthdays |
| **Anniversaries** | Work anniversaries |

---

## 17.10 Best Practices

1. **Keep employee records updated** - Especially bank details and emergency contacts
2. **Process attendance daily** - Address late arrivals and overtime promptly
3. **Review leave balances monthly** - Ensure allocations are correct
4. **Monitor loan exposure** - Track total outstanding loans across employees
5. **Run payroll on schedule** - Process payslips by the 25th of each month
6. **Track document expiry** - Renew documents before they expire to avoid compliance issues
# Chapter 18: E-Commerce Integration

---

## 18.1 Overview

The SD E-Commerce Integration module connects your ERP with multiple online sales platforms popular in Bangladesh. Orders, products, and inventory are synchronized bidirectionally between Odoo and each platform.

---

## 18.2 Supported Platforms

| Platform | Type | Integration |
|----------|------|-------------|
| **Rokomari** | Online Bookstore/Retail | API Key based |
| **Othoba** | E-Commerce Marketplace | API Key based |
| **Foodpanda** | Food/Grocery Delivery | OAuth 2.0 |
| **Chaldal** | Online Grocery | Token based |
| **Website** | Own Website | Native Odoo |

---

## 18.3 Channel Configuration

### Setting Up a Sales Channel

1. Go to **Sales** > **E-Commerce Integration** > **Channels**
2. Click **New**
3. Fill in:

**Basic Information:**
- **Channel Name** - Descriptive name (e.g., "Rokomari Production")
- **Platform** - Select the platform type
- **Active** - Enable/disable the channel

**Platform Configuration:**
- **API URL** - Platform's API endpoint
- **API Key** - Your authentication key
- **Secret Key** - (For OAuth platforms)
- **Store ID** - Your store identifier on the platform
- **Webhook URL** - For receiving real-time notifications

**Sync Settings:**
- **Sync Interval** - How often to sync (15, 30, 60 minutes)
- **Auto Import Orders** - Automatically create SOs from platform orders
- **Auto Sync Stock** - Automatically update stock levels to platform
- **Stock Buffer** - Reserve quantity (prevents overselling)

4. Click **Save**
5. Click **Test Connection** to verify the configuration

---

## 18.4 Product Mapping

### How Product Mapping Works

Each product in Odoo must be mapped to its corresponding product on each platform. This ensures:
- Correct product identification during order import
- Accurate stock level updates
- Price synchronization

### Creating Product Mappings

1. Go to **Sales** > **E-Commerce Integration** > **Product Mapping**
2. Click **New**
3. Map:
   - **Odoo Product** - Select from your product catalog
   - **Platform SKU** - The product's SKU on the platform
   - **Platform Product ID** - Platform's unique product identifier
   - **Channel** - Which sales channel
   - **Sync Price** - Whether to sync price changes
   - **Sync Stock** - Whether to sync stock levels
4. Click **Save**

### Bulk Mapping

For large product catalogs:
1. Export your platform product list
2. Prepare a mapping file with Odoo product IDs and platform SKUs
3. Use Odoo's import feature to create mappings in bulk

---

## 18.5 Order Synchronization

### Automatic Order Import

When enabled, the system automatically imports orders from connected platforms:

1. The cron job runs at the configured interval (15-60 minutes)
2. New orders are fetched from each platform
3. The system transforms platform orders into Odoo sales orders:
   - **Customer** - Auto-created from order data (if new)
   - **Products** - Mapped using the product mapping table
   - **Prices** - From the platform order
   - **Shipping** - Delivery address from the order
   - **Payment** - Payment method and status
4. Sales orders are created in **Draft** status
5. They are tagged with the source platform for easy filtering

### Manual Order Import

1. Go to **Sales** > **E-Commerce Integration** > **Channels**
2. Open the channel
3. Click **Import Orders Now**
4. Review the imported orders

### Handling Order Issues

Common issues and resolutions:

| Issue | Resolution |
|-------|-----------|
| **Product not mapped** | Create the product mapping first, then re-import |
| **Price mismatch** | Verify the mapping has correct platform pricing |
| **Customer not found** | The system auto-creates customers; verify the details |
| **Duplicate orders** | The system prevents duplicates using platform order IDs |

---

## 18.6 Inventory Synchronization

### How Stock Sync Works

1. The system checks Odoo's available stock for mapped products
2. Applies the **Stock Buffer** (e.g., reserve 5 units to prevent overselling)
3. Sends the adjusted quantity to the platform:
   ```
   Platform Stock = Odoo Available Stock - Stock Buffer
   ```
4. Updates happen at the configured sync interval

### Real-Time Updates

For platforms supporting webhooks:
- Stock updates in Odoo are pushed to the platform immediately
- No waiting for the scheduled sync

### Manual Stock Sync

1. Go to **Sales** > **E-Commerce Integration** > **Channels**
2. Open the channel
3. Click **Sync Stock Now**

---

## 18.7 Sync Logs

### Viewing Sync Activity

1. Go to **Sales** > **E-Commerce Integration** > **Sync Logs**
2. View all sync operations with:

| Field | Description |
|-------|-------------|
| **Channel** | Which platform |
| **Operation** - Import Orders, Sync Stock, etc. |
| **Status** - Success, Partial, Failed |
| **Start Time / End Time** | Duration of the sync |
| **Records Processed** | Number of items handled |
| **Errors** | Any error messages |

### Handling Errors

1. Open the failed sync log
2. Review the error details
3. Fix the underlying issue (e.g., update product mapping)
4. Click **Retry** to attempt the sync again

---

## 18.8 Dashboard

The E-Commerce Dashboard shows:

| Metric | Description |
|--------|-------------|
| **Total Orders by Platform** | Order count per channel |
| **Revenue by Platform** | Sales value per channel |
| **Sync Status** | Last sync time and status per channel |
| **Pending Mappings** | Products that need mapping |
| **Error Count** | Failed syncs requiring attention |

---

## 18.9 Best Practices

1. **Map all products before enabling auto-sync** - Unmapped products will cause import failures
2. **Set a stock buffer** - Always reserve some stock to prevent overselling on platforms
3. **Monitor sync logs daily** - Catch and resolve errors quickly
4. **Test with a small catalog first** - Before connecting your full product range
5. **Keep prices consistent** - Decide whether Odoo or the platform is the price master
6. **Use webhooks when available** - Real-time sync is more reliable than scheduled polling
# Chapter 19: External Integrations

---

## 19.1 Overview

The SD External Integrations module connects the ERP with external services including payment gateways, Bangladesh Bank for exchange rates, and SMS services. These integrations automate financial operations and communication.

---

## 19.2 Payment Gateway Integration

### Supported Payment Gateways

| Gateway | Type | Use Case |
|---------|------|----------|
| **bKash** | Mobile Banking | Customer payments, merchant payments |
| **Nagad** | Mobile Banking | Customer payments |
| **SSLCommerz** | Payment Gateway | Online card/bank payments |

### Configuring a Payment Gateway

1. Go to **External Integrations** > **Payment Gateway**
2. Select the gateway to configure
3. Enter credentials:
   - **Merchant ID / Username**
   - **API Key / Password**
   - **Secret Key**
   - **Sandbox Mode** - Enable for testing
4. Click **Test Connection**
5. Click **Save**

### Processing Payments

When a customer makes a payment through an integrated gateway:

1. The transaction is recorded in the system
2. A **Payment Transaction** record is created with:
   - Transaction ID from the gateway
   - Amount and currency
   - Status (Pending, Completed, Failed, Refunded)
   - Customer information
   - Timestamp
3. Completed payments are automatically reconciled with invoices
4. Failed transactions trigger alerts for follow-up

### Viewing Payment Transactions

1. Go to **External Integrations** > **Payment Transactions**
2. View all transactions with filtering by:
   - Gateway
   - Status
   - Date range
   - Customer
   - Amount

---

## 19.3 Bangladesh Bank Exchange Rate Service

### How It Works

The system can automatically fetch exchange rates from Bangladesh Bank:

1. A cron job runs daily (configurable)
2. Fetches the latest BDT/USD rate from Bangladesh Bank
3. Updates the exchange rate in Odoo's currency system
4. Logs the rate update for audit

### Configuration

1. Go to **External Integrations** > **Bank Service**
2. Configure:
   - **API URL** - Bangladesh Bank rate endpoint
   - **Fetch Frequency** - Daily, Twice Daily, Weekly
   - **Base Currency** - BDT
   - **Target Currencies** - USD, EUR, etc.
3. Enable the **Auto Fetch** toggle
4. Click **Save**

### Manual Rate Fetch

1. Go to **External Integrations** > **Bank Service**
2. Click **Fetch Rates Now**
3. The latest rates are retrieved and applied

### Exchange Rate History

1. Go to **External Integrations** > **Exchange Rates**
2. View the history of all rate fetches:
   - Date and time
   - Currency pair
   - Rate value
   - Source (Bangladesh Bank)

---

## 19.4 SMS Service

### Overview

The SMS integration allows sending automated text messages for:
- Payment confirmations
- Delivery notifications
- Order updates
- Alert notifications
- Marketing messages (with consent)

### Configuration

The system uses SSL Wireless as the SMS provider:

1. Go to **External Integrations** > **SMS Service**
2. Configure:
   - **API URL** - SSL Wireless API endpoint
   - **API Key** - Your authentication key
   - **Sender ID** - Your registered sender name
   - **Masking** - Whether to use a masked sender ID
3. Click **Test SMS** to verify (sends a test message to your number)
4. Click **Save**

### SMS Templates

Configure message templates for different scenarios:

| Template | Trigger | Variables |
|----------|---------|-----------|
| **Payment Confirmation** | Payment received | {{customer_name}}, {{amount}}, {{invoice_ref}} |
| **Delivery Update** | Order dispatched | {{customer_name}}, {{order_ref}}, {{eta}} |
| **Order Confirmation** | SO confirmed | {{customer_name}}, {{order_ref}}, {{amount}} |
| **Credit Alert** | Credit limit approaching | {{customer_name}}, {{limit}}, {{used}} |

### Sending SMS

**Automatic:** SMS is sent automatically based on configured triggers.

**Manual Bulk SMS:**
1. Go to **External Integrations** > **SMS Service**
2. Click **Send Bulk SMS**
3. Select recipients (customers, vendors, employees)
4. Compose the message (or select a template)
5. Click **Send**

### SMS Logs

1. Go to **External Integrations** > **SMS Logs**
2. View all sent SMS messages:
   - Recipient phone number
   - Message content
   - Status (Sent, Delivered, Failed)
   - Send date/time
   - Cost per message

---

## 19.5 Integration Logs

### Overview

All API calls to external services are logged for monitoring and troubleshooting.

### Viewing Logs

1. Go to **External Integrations** > **Logs** (or the Integration Logs menu)
2. View all API activity:

| Field | Description |
|-------|-------------|
| **Service** - Payment, SMS, Exchange Rate |
| **Operation** - What was attempted |
| **Request** - Data sent to the service |
| **Response** - Data received |
| **Status** - Success or Error |
| **Duration** - Time taken for the call |
| **Timestamp** - When the call was made |

### Using Logs for Troubleshooting

1. Filter by **Status = Error** to find failed calls
2. Review the request and response for details
3. Common issues:
   - Invalid credentials → Check API keys
   - Service unavailable → Retry later
   - Rate limiting → Reduce call frequency
   - Invalid data → Check the request payload

---

## 19.6 Best Practices

1. **Test in sandbox mode first** - Always test payment gateway integrations in sandbox before going live
2. **Monitor logs daily** - Check for failed transactions and API errors
3. **Keep credentials secure** - Rotate API keys periodically and never share them
4. **Set up exchange rate auto-fetch** - This ensures accurate multi-currency accounting
5. **Respect SMS regulations** - Only send SMS to customers who have consented; include opt-out options
6. **Keep sufficient SMS balance** - Monitor your SMS provider balance to avoid service interruption
7. **Review payment reconciliations** - Periodically verify that automated payment matches are correct
# Chapter 20: Reports & Dashboards

---

## 20.1 Overview

The Smart Distribution ERP provides comprehensive reporting through two modules: **SD Reports** (operational reports) and **SD Reports Dashboard** (executive KPIs and financial reports). This chapter covers all available reports and how to use them.

---

## 20.2 Executive Dashboard

### Accessing the Dashboard

Go to **Reporting** > **Executive Dashboard**

### Period Selection

Choose the analysis period using the period selector:

| Period | Date Range |
|--------|-----------|
| **Today** | Current day |
| **This Week** | Current week |
| **This Month** | Current month |
| **This Quarter** | Current quarter |
| **This Year** | Current calendar year |
| **This Fiscal Year** | Bangladesh FY (July-June) |

### KPI Cards

The dashboard displays the following key performance indicators:

#### Sales Revenue Card
- **Total Revenue** for the selected period
- **Growth %** compared to the previous period
- **Order Count** - Number of sales orders
- **Average Order Value** - Revenue / Orders

#### Purchases Card
- **Total Purchase Amount** for the period
- **Purchase Order Count**

#### Inventory Card
- **Total Inventory Value** at current prices
- **Low Stock Alerts** - Products below reorder threshold

#### Receivables Card
- **Total Outstanding** receivable amount
- **Aging Breakdown:**
  - Current (not yet due)
  - 1-30 days overdue
  - 31-60 days overdue
  - 61-90 days overdue
  - Over 90 days overdue

#### Payables Card
- **Total Outstanding** payable amount
- **Pending Bill Count**

#### Top Products Table
- Product name
- Revenue amount
- Quantity sold

#### Top Customers Table
- Customer name
- Order count
- Revenue amount

---

## 20.3 Financial Reports

### Generating Financial Reports

1. Go to **Reporting** > **Generate Report**
2. Select the **Report Type**:

#### Profit & Loss Report
- Shows revenue, cost of goods sold, gross profit, operating expenses, and net profit
- Includes margin percentages
- Bangladesh-specific account type mapping

**Configuration:**
- **Date From** - Start of the period
- **Date To** - End of the period

#### Balance Sheet Report
- Assets, Liabilities, and Equity
- Verified balance (Assets = Liabilities + Equity)

**Configuration:**
- **As of Date** - The reporting date

#### Sales Summary Report
- Revenue by product and customer
- Top performers

**Configuration:**
- **Date From / Date To**

#### Inventory Valuation Report
- Product-wise inventory valuation
- Low stock alerts

**Configuration:**
- **As of Date**
- **Warehouse** (optional filter)

3. Click **Generate** to create the PDF report

---

## 20.4 Operational Reports

### Daily Invoice Report

1. Go to **Sales** > **Reporting** > **MIS Report** > **Daily Invoice Report**
2. Select the **Date**
3. Click **Print PDF** or **Print Excel**

**Report Contents:**
- Customer-wise invoice summary for the selected date
- Columns: Customer Name, Invoice Count, Total Amount
- Grand totals at the bottom

### Stock Report

1. Go to **Inventory** > **Reporting** > **MIS Report** > **Stock Report**
2. Set filters:
   - **Product** - Specific product (optional)
   - **Product Category** - Filter by category (optional)
   - **Location** - Filter by warehouse/location (optional)
   - **Company** - Filter by company (optional)
   - **Group By** - Product or Category
   - **Show Zero Stock** - Include items with no stock
3. Click **Print PDF** or **Print Excel**

**Report Contents:**
- Product name and category
- Quantity on hand
- Quantity reserved
- Quantity available
- Cost price per unit
- Total stock value

---

## 20.5 Scheduled Reports

### Setting Up Scheduled Reports

1. Go to **Reporting** > **Scheduled Reports**
2. Click **New**
3. Configure:

| Field | Description |
|-------|-------------|
| **Report Name** | Descriptive name |
| **Report Type** | Sales Summary, Purchase Summary, Receivables Aging, Payables Aging, Inventory Valuation, Profit & Loss, VAT Return |
| **Frequency** | Daily, Weekly, Monthly, Quarterly |
| **Recipients** | Select users/partners to receive the report |
| **Active** | Enable/disable the schedule |
| **Company** | Which company's data to include |

4. Click **Save**

### How Scheduled Reports Work

- A daily cron job checks for reports due to be sent
- Based on the configured frequency, it generates the report
- The report is emailed to all configured recipients
- The **Last Sent Date** is updated
- Reports are sent in PDF format attached to a branded email

### Managing Scheduled Reports

- **Edit** any schedule to change frequency or recipients
- **Disable** a schedule temporarily by unchecking **Active**
- **Send Now** to manually trigger a report outside the schedule
- **Delete** schedules that are no longer needed

---

## 20.6 Standard Accounting Reports

Available from **Accounting** > **Reporting**:

| Report | Description |
|--------|-------------|
| **Profit & Loss** | Income statement for a period |
| **Balance Sheet** | Financial position as of a date |
| **Trial Balance** | Account balances summary |
| **General Ledger** | Detailed account transactions |
| **Aged Receivable** | Customer payment aging |
| **Aged Payable** | Vendor payment aging |
| **Tax Report** | VAT and tax summary |
| **Cash Flow** | Cash movement analysis |

### Using Accounting Reports

1. Navigate to the report
2. Set the **Date Range** or **As-of Date**
3. Use **Comparison** to compare with a previous period
4. Filter by **Company** (in multi-company setups)
5. Click **Print** for PDF or **Export** for Excel

---

## 20.7 HR Reports

| Report | Location | Description |
|--------|----------|-------------|
| **Attendance Report** | Employees > Attendance > Reports | Daily/monthly attendance |
| **Leave Report** | Employees > Leaves > Reports | Leave balances and usage |
| **Payroll Report** | Payroll > Reports | Payslip summaries |
| **Loan Report** | Employees > Loans | Loan balances and status |

---

## 20.8 Inventory Reports

| Report | Location | Description |
|--------|----------|-------------|
| **Stock Move Report** | Inventory > Reporting > Moves | Stock movement history |
| **Inventory Valuation** | Inventory > Reporting > Valuation | Stock value at cost |
| **Product Moves** | Inventory > Reporting > Products | Per-product movement analysis |
| **Stock Expiry Report** | Multi-Warehouse > Reports | Products near or past expiry |
| **Stock Alert Report** | Multi-Warehouse > Alerts | Active stock alerts |

---

## 20.9 Custom Report Tips

### Exporting Data to Excel

For any list view or report:
1. Click the **Export** (download) icon
2. Choose **Export All Data** or select specific fields
3. Select format: **XLSX** (Excel) or **CSV**
4. Click **Export**

### Saving Favorite Filters

1. Apply your desired filters to any list view
2. Click **Favorites** > **Save Current Search**
3. Name the filter
4. Check **Use by default** if you want it to auto-apply
5. Access saved filters from the **Favorites** dropdown anytime

### Printing Custom Reports

For any record or report:
1. Click the **Print** icon or **Action** menu
2. Select the available print format
3. The system generates a PDF

---

## 20.10 Best Practices

1. **Review the Executive Dashboard daily** - Stay on top of KPIs and anomalies
2. **Generate P&L monthly** - Track profitability trends
3. **Run the Stock Report weekly** - Monitor inventory health
4. **Set up scheduled reports** - Automate routine report distribution to stakeholders
5. **Compare periods** - Use comparison features to identify trends and seasonality
6. **Export for analysis** - Use Excel exports for deeper analysis when needed
7. **Customize the dashboard** - Work with your administrator to add relevant KPIs
# Appendix A: Glossary & Bangladesh Business Terms

---

## A.1 Bangladesh Business Terminology

| Term | Full Form | Description |
|------|-----------|-------------|
| **AIT** | Advance Income Tax | Tax deducted at source on imports and certain payments |
| **B/L** | Bill of Lading | Shipping document issued by carrier to acknowledge receipt of goods |
| **BDT** | Bangladeshi Taka | National currency of Bangladesh (symbol: Tk) |
| **BIN** | Business Identification Number | 11-digit VAT registration number issued by NBR |
| **CD** | Customs Duty | Import tax levied on goods entering Bangladesh |
| **CIF** | Cost, Insurance & Freight | Total value including product cost, insurance, and freight |
| **EDF** | Export Development Fund | RBI fund for financing exports |
| **FEFO** | First Expiry First Out | Inventory management strategy prioritizing oldest stock |
| **FMCG** | Fast-Moving Consumer Goods | Products that sell quickly at relatively low cost |
| **FOB** | Free on Board | Shipping term where seller delivers goods on board the vessel |
| **FY** | Fiscal Year | Bangladesh: July 1 to June 30 |
| **HS Code** | Harmonized System Code | International product classification for customs |
| **Incoterms** | International Commercial Terms | Standardized trade terms (FOB, CIF, CFR, etc.) |
| **LC** | Letter of Credit | Bank guarantee for international trade payments |
| **L/C** | Letter of Credit (alternate abbreviation) | Same as LC |
| **NBR** | National Board of Revenue | Bangladesh's tax authority |
| **NID** | National ID Card | Bangladesh national identity card |
| **PF** | Provident Fund | Retirement savings scheme (typically 10% employee + 10% employer) |
| **RD** | Regulatory Duty | Additional import duty on specific goods |
| **SD** | Supplementary Duty | Excise duty on specific goods (luxury, tobacco, etc.) |
| **TIN** | Tax Identification Number | 12-digit number for income tax registration |
| **VAT** | Value Added Tax | Consumption tax at 15% standard rate in Bangladesh |
| **VDS** | VAT Deduction at Source | VAT withheld by the buyer at time of payment |

---

## A.2 Mushak Form Reference

| Form | Purpose | When Used |
|------|---------|-----------|
| **Mushak 6.1** | Treasury Deposit | Deposit of collected VAT to government treasury |
| **Mushak 6.2** | Treasury Challan | Proof of VAT deposit |
| **Mushak 6.3** | Sales VAT Challan | Issued for every taxable sale |
| **Mushak 6.4** | VDS Challan | VAT deducted at source from vendor payments |
| **Mushak 6.5** | VAT Credit Note | Issued for returns and corrections |
| **Mushak 6.6** | Return | Monthly/quarterly VAT return filed with NBR |
| **Mushak 6.7** | Purchase VAT Challan | VAT on purchases for credit claim |
| **Mushak 6.8** | Export VAT Challan | Zero-rated VAT for exports |
| **Mushak 6.9** | Import VAT Challan | VAT paid on imports at customs |
| **Mushak 6.10** | Adjustment | Adjustment entries for VAT |
| **Mushak 6.11** | Summary | Monthly VAT transaction summary |

---

## A.3 LC Types Quick Reference

| LC Type | Payment Timing | Best For |
|---------|---------------|----------|
| **Sight** | On document presentation | Standard trade, immediate payment needed |
| **Usance** | After fixed period (e.g., 90 days) | When buyer needs time to sell goods |
| **At-Sight** | Immediate on compliance | Similar to Sight, faster processing |
| **Deferred Payment** | Fixed future date | Long-term trade relationships |
| **Revolving** | Multiple drawdowns up to limit | Regular/recurring shipments from same supplier |
| **Back-to-Back** | Against master LC | Trading/intermediary businesses |

---

## A.4 Fiscal Year Calendar

| Month | FY Month # | Quarter | Period |
|-------|-----------|---------|--------|
| July | 1 | Q1 | First half start |
| August | 2 | Q1 | |
| September | 3 | Q1 | Q1 end |
| October | 4 | Q2 | |
| November | 5 | Q2 | |
| December | 6 | Q2 | Q2 end |
| January | 7 | Q3 | Second half start |
| February | 8 | Q3 | |
| March | 9 | Q3 | Q3 end |
| April | 10 | Q4 | |
| May | 11 | Q4 | |
| June | 12 | Q4 | FY end |

**FY 2026-27:** July 1, 2026 - June 30, 2027

---

## A.5 Number Formatting

### Currency (BDT)

The system uses the Indian/Bangladeshi number format:

| Amount | Format |
|--------|--------|
| 1,234 | 1,234.00 |
| 12,345 | 12,345.00 |
| 1,23,456 | 1,23,456.00 |
| 12,34,567 | 12,34,567.00 |
| 1,23,45,678 | 1,23,45,678.00 |

### Document Number Formats

| Document | Format | Example |
|----------|--------|---------|
| Sales Order | SO/YYMM-XXXXX | SO/2607-00001 |
| Sales Return | SR/YYMM-XXXXX | SR/2607-00001 |
| Purchase Order | PO/YYMM-XXXXX | PO/2607-00001 |
| Invoice | INV/YYMM-XXXXX | INV/2607-00001 |
| LC Number | LC/YYMM-XXXXX | LC/2607-00001 |
| Employee Code | EMPYYYYXXXX | EMP20260001 |
| Loan Reference | LNYYYYXXXX | LN20260001 |
| Batch Number | Auto-generated | MO/2607-00001 |

---

## A.6 Keyboard Shortcuts Reference

### Global Shortcuts

| Shortcut | Action |
|----------|--------|
| Alt+S | Save |
| Alt+N | New record |
| Alt+E | Edit |
| Alt+C | Duplicate |
| Alt+F | Focus search |
| Alt+1 to Alt+9 | Switch tabs |
| PgUp / PgDn | Navigate records |

### List View Shortcuts

| Shortcut | Action |
|----------|--------|
| Click row | Open record |
| Checkbox | Select record |
| Shift+Click | Range select |
| Column header | Sort |

---

## A.7 Error Messages & Troubleshooting

| Error | Cause | Solution |
|-------|-------|----------|
| "Credit limit exceeded" | Customer's total exposure exceeds their limit | Get manager approval or increase credit limit |
| "Discount approval required" | Discount exceeds threshold | Submit for discount approval |
| "Cannot change posted invoice" | Invoice is already posted | Use Change Request module |
| "Delivery already validated" | Stock has been shipped | Create a sales return |
| "Product not mapped" | E-commerce product has no mapping | Create mapping in E-Commerce Integration |
| "Exchange rate not found" | No rate for the date/currency | Manually enter exchange rate or run rate fetch |
| "LC amount exceeded" | Back-to-back LC exceeds parent | Reduce child LC amount |
| "Mushak already validated" | Tax form is already confirmed | Cancel and recreate if needed |
| "Loan balance insufficient" | Trying to deduct more than outstanding | Check the loan balance first |
| "NID format invalid" | NID is not 10, 13, or 17 digits | Verify the NID number |

---

## A.8 Module Dependency Map

```
sd_core (Base Framework)
├── sd_accounting (Chart of Accounts)
│   ├── sd_bangladesh_vat_ait (VAT/AIT Compliance)
│   └── sd_credit_control (Credit Management)
├── sd_sales_return (Sales Returns)
├── sd_discount_approval (Discount Workflow)
├── sd_change_request (Change Requests)
├── sd_commitment (Payment Commitments)
├── sd_customer_zones (Zone Management)
├── sd_landing_cost (Import Duty Calculation)
│   └── sd_lc_management (LC Management)
├── sd_multi_warehouse (Inventory Enhancement)
├── sd_mrp_extension (Manufacturing Enhancement)
├── sd_hr_extension (HR Enhancement)
├── sd_ecommerce_integration (E-Commerce Sync)
├── sd_external_integrations (Payment/SMS/Forex)
└── sd_reports + sd_reports_dashboard (Reporting)
```

---

## A.9 Contact & Support

For technical support or questions about the Smart Distribution ERP:

- **System Administrator:** Contact your organization's IT department
- **USL Development Team:** Contact for bug reports and feature requests
- **Odoo Documentation:** https://www.odoo.com/documentation
- **Bangladesh NBR:** https://www.nbr.gov.bd (for tax-related queries)

---

*This user guide was generated for Smart Distribution ERP v1.0, built on Odoo 19 Community Edition.*
