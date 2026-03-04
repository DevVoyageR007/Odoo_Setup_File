# Standard Operating Procedures (SOPs)
## Smart Distribution D2C E-Commerce Platform

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | OPS-002-SOP |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Operations Team - Smart Distribution Project |
| **Status** | Approved |
| **Classification** | Internal Use |

---

## Document Control

| Version | Date | Author | Changes | Approver |
|---------|------|--------|---------|----------|
| 0.1 | Feb 1, 2026 | Ops Lead | Initial draft | - |
| 1.0 | Feb 8, 2026 | Ops Lead | Complete SOPs | Pending |

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [User Account Management SOP](#2-user-account-management-sop)
3. [Product Catalog Update SOP](#3-product-catalog-update-sop)
4. [Order Processing SOP](#4-order-processing-sop)
5. [Payment Reconciliation SOP](#5-payment-reconciliation-sop)
6. [Inventory Synchronization SOP](#6-inventory-synchronization-sop)
7. [Content Update SOP](#7-content-update-sop)
8. [Promotion Management SOP](#8-promotion-management-sop)
9. [Customer Support Escalation SOP](#9-customer-support-escalation-sop)
10. [System Access Request SOP](#10-system-access-request-sop)

---

## 1. Introduction

### 1.1 Purpose

This document defines the Standard Operating Procedures (SOPs) for routine operational activities on the Smart Distribution E-Commerce Platform. These procedures ensure consistency, quality, and compliance in all operational tasks.

### 1.2 Scope

SOPs covered in this document:
- User account lifecycle management
- Product catalog updates
- Order processing workflows
- Payment reconciliation
- Inventory synchronization
- Content management
- Promotion configuration
- Customer support escalation
- System access management

### 1.3 Document Standards

Each SOP in this document follows the standard format:
- **Purpose:** Why the procedure exists
- **Scope:** What the procedure covers
- **Responsibility:** Who performs the procedure
- **Prerequisites:** Required before starting
- **Procedure:** Step-by-step instructions
- **Verification:** How to confirm success
- **Escalation:** When and how to escalate

---

## 2. User Account Management SOP

### 2.1 SOP-001: Creating New User Account

**Purpose:** Establish standardized process for creating new user accounts in the system

**Scope:** All internal user accounts for Smart Distribution E-Commerce Platform

**Responsibility:** System Administrator (L2 Support)

**Prerequisites:**
- Completed User Access Request Form
- Manager approval
- Role definition document

**Procedure:**

| Step | Action | Details | Responsible |
|------|--------|---------|-------------|
| 1 | Receive access request | Verify request form is complete | SysAdmin |
| 2 | Verify approval | Confirm manager approval signature | SysAdmin |
| 3 | Check prerequisites | Verify user has completed security training | SysAdmin |
| 4 | Create account | Navigate to Settings → Users → Create | SysAdmin |
| 5 | Configure profile | Enter: Name, Email, Phone, Department | SysAdmin |
| 6 | Assign role | Select appropriate role from predefined list | SysAdmin |
| 7 | Set permissions | Configure module access per role matrix | SysAdmin |
| 8 | Configure 2FA | Enable two-factor authentication | SysAdmin |
| 9 | Send credentials | Generate temporary password and email user | SysAdmin |
| 10 | Document creation | Log in User Access Register | SysAdmin |

**Verification:**
- [ ] User can log in with temporary credentials
- [ ] User receives password change prompt
- [ ] User can access assigned modules
- [ ] 2FA setup completes successfully

**Escalation:**
- Unable to create account → Escalate to L3 Support
- Role not in predefined list → Escalate to Operations Manager

### 2.2 SOP-002: Disabling User Account

**Purpose:** Securely disable user access when employment ends or role changes

**Procedure:**

| Step | Action | Details |
|------|--------|---------|
| 1 | Receive termination/change notification | HR or Manager notification |
| 2 | Record effective date | Document account disable date |
| 3 | Revoke active sessions | Force logout from all devices |
| 4 | Disable account | Uncheck "Active" in user profile |
| 5 | Document reason | Select: Terminated, Transferred, Leave |
| 6 | Archive user data | Export activity logs if required |
| 7 | Notify stakeholders | Inform manager of completion |
| 8 | Update access register | Mark account as disabled |

**Timeline Requirements:**
- Immediate termination: Disable within 1 hour of notification
- Planned termination: Disable at end of business day
- Transfer: Disable old access, create new access simultaneously

---

## 3. Product Catalog Update SOP

### 3.1 SOP-003: Adding New Product

**Purpose:** Standardize new product addition to ensure data quality and consistency

**Responsibility:** Catalog Manager

**Prerequisites:**
- Product information sheet
- High-quality product images (min 1000x1000px)
- Pricing approval
- Inventory availability confirmation

**Procedure:**

#### Step 1: Product Data Preparation
```
Required Information:
□ Product Name (BN + EN)
□ SKU (unique identifier)
□ Category assignment
□ Brand/Manufacturer
□ MRP and Selling Price
□ Cost Price (internal)
□ Weight and Dimensions
□ Product Description (BN + EN)
□ Key Features/Benefits
□ Ingredients/Materials (if applicable)
□ Usage Instructions
□ Warranty Information
□ Country of Origin
```

#### Step 2: Image Preparation
```
Image Requirements:
□ Main image: 1200x1200px, white background
□ Additional images: 5-8 angles/views
□ File format: JPG or PNG
□ Max file size: 2MB per image
□ Naming convention: SKU_view_001.jpg
```

#### Step 3: Odoo Product Creation

| Step | Action | Screen/Menu |
|------|--------|-------------|
| 1 | Navigate to Products | Sales → Products → Products |
| 2 | Click Create | New product form opens |
| 3 | Enter basic info | Name, SKU, Category, Type |
| 4 | Configure pricing | Sales price, Cost, Tax settings |
| 5 | Add inventory data | Initial quantity, Warehouse location |
| 6 | Upload images | Product Images tab → Add |
| 7 | Enter description | Description tab → HTML editor |
| 8 | Configure variants | Attributes & Variants (if applicable) |
| 9 | Set SEO data | Meta title, description, keywords |
| 10 | Save and publish | Click Save, then Publish |

#### Step 4: Quality Check
```
Verification Checklist:
□ Product appears on frontend
□ Images load correctly
□ Price displays accurately
□ Add to cart works
□ Stock quantity is correct
□ SEO metadata is present
□ Mobile view is correct
```

### 3.2 SOP-004: Product Price Update

**Purpose:** Manage price changes with proper approval and communication

**Procedure:**

| Step | Action | Responsible | Timeline |
|------|--------|-------------|----------|
| 1 | Submit price change request | Category Manager | D-3 |
| 2 | Obtain finance approval | Finance Manager | D-2 |
| 3 | Obtain management approval | Operations Manager | D-2 |
| 4 | Schedule update | Catalog Manager | D-1 |
| 5 | Update prices in Odoo | Catalog Manager | D-Day |
| 6 | Verify on frontend | QA Team | D-Day |
| 7 | Notify sales channels | Marketplace Team | D-Day |
| 8 | Update price history | Catalog Manager | D-Day |

**Bulk Price Update Process:**
```
For multiple products:
1. Export product list
2. Prepare CSV with: SKU, Old Price, New Price, Effective Date
3. Import via Odoo Import feature
4. Validate import results
5. Verify random samples on frontend
```

---

## 4. Order Processing SOP

### 4.1 SOP-005: Order Fulfillment Process

**Purpose:** Ensure accurate and timely order processing from receipt to delivery

**Responsibility:** Order Fulfillment Team

**Standard SLA:**
- Order confirmation: Within 5 minutes
- Order processing: Within 4 hours (business hours)
- Dispatch: Same day (orders before 15:00)
- Delivery: 1-3 days (Dhaka), 3-5 days (Outside Dhaka)

**Procedure:**

#### Phase 1: Order Receipt (Automated)
```
System Actions:
✓ Customer receives confirmation email
✓ Order appears in Odoo Sales Orders
✓ Inventory reservation occurs
✓ Payment verification (if online payment)
✓ Order status: Confirmed
```

#### Phase 2: Order Verification
| Step | Action | Check |
|------|--------|-------|
| 1 | Verify payment status | ☐ |
| 2 | Check delivery address | ☐ |
| 3 | Validate product availability | ☐ |
| 4 | Flag high-value orders (BDT 50,000+) | ☐ |
| 5 | Verify customer contact number | ☐ |

#### Phase 3: Pick and Pack
```
Warehouse Process:
Step 1: Generate picking list
  → Menu: Inventory → Operations → Pickings
  → Filter: Confirmed orders
  → Print picking list

Step 2: Physical picking
  → Locate items by bin location
  → Scan barcodes for verification
  → Mark items as picked

Step 3: Quality check
  → Verify product condition
  → Check expiry dates (if applicable)
  → Verify quantity

Step 4: Packing
  → Select appropriate box size
  → Add protective packaging
  → Include invoice and promotional materials
  → Seal and label package
  → Update status: Ready for Dispatch
```

#### Phase 4: Dispatch
| Step | Action | System Update |
|------|--------|---------------|
| 1 | Assign courier | Select Pathao/Redx based on destination |
| 2 | Generate consignment note | Automatic via courier integration |
| 3 | Handover to courier | Mark as "Shipped" |
| 4 | Update tracking info | Tracking number auto-synced |
| 5 | Send dispatch notification | Email/SMS to customer |

#### Phase 5: Delivery Confirmation
```
Automated Process:
- Courier updates delivery status via API
- System updates order status: Delivered
- Customer receives delivery confirmation
- Feedback request sent (after 24 hours)
- Inventory updated (actual consumption)
```

### 4.2 SOP-006: Handling Cancelled Orders

**Purpose:** Process order cancellations according to policy

**Cancellation Policy:**
- Before dispatch: Full refund within 7 days
- After dispatch: Subject to return policy
- Custom orders: Non-refundable after production starts

**Procedure:**

| Step | Customer Request | Action Required |
|------|------------------|-----------------|
| 1 | Receive cancellation request | Verify order status |
| 2 | Check if dispatched | If yes, cannot cancel - initiate return |
| 3 | Update order status | Change to "Cancelled" |
| 4 | Release inventory | Unreserve products |
| 5 | Process refund | Per payment method: |
| | | - bKash: 3-5 business days |
| | | - Nagad: 3-5 business days |
| | | - Card: 7-10 business days |
| | | - SSLCommerz: Per original method |
| 6 | Send confirmation | Email to customer |
| 7 | Document reason | Select: Customer request, Stock issue, etc. |

---

## 5. Payment Reconciliation SOP

### 5.1 SOP-007: Daily Payment Reconciliation

**Purpose:** Ensure all payments are properly recorded and reconciled

**Responsibility:** Finance Team

**Frequency:** Daily (before 11:00 AM for previous day)

**Procedure:**

#### Step 1: Generate Reports
```
Required Reports:
□ Payment Gateway Settlement Report (SSLCommerz)
□ bKash Transaction Report
□ Nagad Transaction Report
□ Odoo Sales Report
□ Bank Statement (receiving account)
```

#### Step 2: Reconciliation Process
| Step | Action | Verification |
|------|--------|--------------|
| 1 | Extract Odoo payment data | Sales → Orders → Filters |
| 2 | Download gateway reports | Login to each gateway portal |
| 3 | Match transactions | Order ID, Amount, Date |
| 4 | Identify discrepancies | Flag unmatched transactions |
| 5 | Investigate variances | Check for: refunds, chargebacks, pending |
| 6 | Calculate gateway fees | Verify fee deductions |
| 7 | Prepare reconciliation sheet | Excel/Google Sheets |
| 8 | Submit for approval | To Finance Manager |

#### Step 3: Discrepancy Resolution
```
Common Discrepancies:
1. Transaction in gateway, not in Odoo
   → Check if webhook failed
   → Manual entry if needed

2. Transaction in Odoo, not in gateway
   → Verify if payment was abandoned
   → Check for duplicate entries

3. Amount mismatch
   → Verify partial refunds
   → Check for discount applications
   → Review currency conversion (if applicable)

4. Status mismatch
   → Verify pending transactions
   → Check for failed payments
```

### 5.2 SOP-008: Refund Processing

**Purpose:** Process customer refunds according to policy

**Refund SLA:**
- Approved refunds: Processed within 48 hours
- Refund completion: 3-10 business days (per payment method)

**Procedure:**

| Step | Action | Authority Required |
|------|--------|-------------------|
| 1 | Receive refund request | Customer service |
| 2 | Verify eligibility | Per refund policy |
| 3 | Obtain approval | Supervisor (BDT 5,000+) |
| 4 | Process refund in gateway | Finance team |
| 5 | Update Odoo | Mark invoice as refunded |
| 6 | Send confirmation | Email to customer |
| 7 | Log in refund register | Finance tracking |

---

## 6. Inventory Synchronization SOP

### 6.1 SOP-009: Manual Inventory Adjustment

**Purpose:** Correct inventory discrepancies with proper authorization

**Responsibility:** Warehouse Manager (with Finance approval for >BDT 10,000)

**Procedure:**

| Step | Action | Details |
|------|--------|---------|
| 1 | Identify discrepancy | Physical count vs. system count |
| 2 | Document variance | Complete Inventory Adjustment Form |
| 3 | Investigate cause | Check: theft, damage, error, returns |
| 4 | Obtain approval | Warehouse Manager + Finance (if threshold) |
| 5 | Create adjustment | Inventory → Operations → Inventory Adjustments |
| 6 | Select product | Search by SKU |
| 7 | Enter counted quantity | Actual physical count |
| 8 | Select reason | Damage, Theft, Correction, etc. |
| 9 | Add notes | Detailed explanation |
| 10 | Post adjustment | System updates inventory |
| 11 | Update marketplace inventory | Sync to Rokomari, Foodpanda, etc. |

**Required Documentation:**
- Physical count sheet (signed)
- Adjustment justification
- Approval signatures
- Photographs (if damaged goods)

### 6.2 SOP-010: Marketplace Inventory Sync

**Purpose:** Maintain accurate inventory across all sales channels

**Sync Schedule:**
| Channel | Sync Frequency | Direction |
|---------|---------------|-----------|
| Rokomari | Every 15 minutes | Odoo → Rokomari |
| Foodpanda | Every 15 minutes | Odoo → Foodpanda |
| Othoba | Every 30 minutes | Odoo → Othoba |
| Chaldal | Every 30 minutes | Odoo → Chaldal |
| Website | Real-time | Internal |

**Manual Sync Procedure:**
```
If automatic sync fails:
1. Check integration health dashboard
2. Verify API credentials
3. Review error logs
4. Initiate manual sync:
   → eCommerce → Marketplace → Sync Now
5. Verify sync completion
6. Check marketplace inventory levels
7. Document issue and resolution
```

---

## 7. Content Update SOP

### 7.1 SOP-011: Homepage Banner Update

**Purpose:** Update promotional banners with proper approval

**Responsibility:** Marketing Team (with approval)

**Procedure:**

| Step | Action | Responsible |
|------|--------|-------------|
| 1 | Request banner update | Marketing Team |
| 2 | Provide creative assets | Banner images, links, alt text |
| 3 | Technical review | Frontend team (image optimization) |
| 4 | Upload to staging | Content Admin |
| 5 | QA verification | QA Team |
| 6 | Approval | Marketing Manager |
| 7 | Deploy to production | Content Admin |
| 8 | Verify on live site | Marketing + QA |
| 9 | Schedule expiry | Set end date for campaign |

**Banner Specifications:**
```
Desktop Banner:
- Resolution: 1920x600 pixels
- Format: JPG or PNG
- Max size: 500KB
- Safe zone: Center 1200px

Mobile Banner:
- Resolution: 750x500 pixels
- Format: JPG or PNG
- Max size: 200KB
- Safe zone: Center 600px
```

### 7.2 SOP-012: Static Page Update

**Purpose:** Update informational pages (About, Contact, Terms, etc.)

**Procedure:**

| Step | Action | Approval |
|------|--------|----------|
| 1 | Submit content change request | Any department |
| 2 | Legal review (if Terms/Privacy) | Legal counsel |
| 3 | Content review | Marketing Manager |
| 4 | Update in CMS | Content Admin |
| 5 | QA check | QA Team |
| 6 | Publish | Content Admin |
| 7 | Archive old version | Document control |

---

## 8. Promotion Management SOP

### 8.1 SOP-013: Creating Discount Campaign

**Purpose:** Set up promotional campaigns with proper controls

**Responsibility:** Marketing Manager (with Finance approval)

**Procedure:**

#### Step 1: Campaign Planning
```
Campaign Request Form:
□ Campaign Name
□ Campaign Type (Percentage/Fixed/BOGO)
□ Discount Amount/Percentage
□ Applicable Products/Categories
□ Minimum Order Value (if any)
□ Maximum Discount Cap
□ Start Date and Time
□ End Date and Time
□ Usage Limit (total/ per user)
□ Target Customer Segment
□ Expected Revenue Impact
□ Budget Allocation
```

#### Step 2: Approval Workflow
| Step | Approver | Check |
|------|----------|-------|
| 1 | Marketing Manager | Campaign strategy |
| 2 | Finance Manager | Budget and margin impact |
| 3 | Operations Manager | System capacity |
| 4 | Management (if >BDT 100K) | Final approval |

#### Step 3: Technical Setup
```
Odoo Configuration:
1. Navigate to Sales → Products → Pricelists
2. Create new pricelist or promotion
3. Configure rules:
   - Applied On: Product/Category/All
   - Min. Quantity
   - Price Computation: Formula/Fixed
4. Set validity period
5. Configure customer segment (if applicable)
6. Add coupon code (if applicable)
7. Save and activate

Website Configuration:
1. Create banner/creative
2. Update homepage promotion section
3. Configure pop-up (if applicable)
4. Test coupon application
```

#### Step 4: Pre-Launch Verification
```
Test Checklist:
□ Discount applies correctly
□ Minimum order value works
□ Maximum cap enforced
□ Expiry date works
□ Usage limit enforced
□ Works on mobile
□ Works with other promotions (stacking rules)
```

### 8.2 SOP-014: Flash Sale Setup

**Purpose:** Execute high-traffic flash sales with system stability

**Special Requirements:**
- Infrastructure scaling (2x capacity)
- Inventory reservation
- Queue management for limited stock

**Procedure:**

| Timeline | Action | Responsible |
|----------|--------|-------------|
| T-7 days | Capacity planning with Infrastructure | DevOps |
| T-3 days | Scale up infrastructure | DevOps |
| T-1 day | Final inventory lock | Warehouse |
| T-1 hour | Enable maintenance page (if needed) | DevOps |
| T-0 | Launch flash sale | Marketing |
| T+2 hours | Monitor performance | Operations |
| T+end | Scale down infrastructure | DevOps |

---

## 9. Customer Support Escalation SOP

### 9.1 SOP-015: Support Ticket Escalation

**Purpose:** Ensure timely resolution of customer issues

**Support Tiers:**

| Tier | Handles | Escalation Time |
|------|---------|-----------------|
| L1 | General inquiries, basic troubleshooting | 15 minutes |
| L2 | Technical issues, order problems | 30 minutes |
| L3 | System bugs, complex integrations | 1 hour |
| Management | Policy exceptions, complaints | 4 hours |

**Escalation Triggers:**
- Customer request for supervisor
- Issue unresolved after SLA
- High-value customer (VIP status)
- Potential legal/compliance issue
- Social media complaint

**Procedure:**

```
Escalation Process:
1. L1 attempts resolution
   ↓ (if unresolved after 15 min)
2. Escalate to L2 with context
   ↓ (if unresolved after 30 min)
3. Escalate to L3 with technical details
   ↓ (if system issue identified)
4. Create development ticket
   ↓ (if policy exception needed)
5. Escalate to Management
```

**Documentation Requirements:**
- Customer ID and contact
- Issue description and history
- Steps already taken
- Relevant order/transaction IDs
- Expected resolution timeframe

---

## 10. System Access Request SOP

### 10.1 SOP-016: New System Access Request

**Purpose:** Standardize access requests with proper security controls

**Procedure:**

#### Step 1: Request Submission
```
Access Request Form:
□ Employee Name
□ Employee ID
□ Department
□ Designation
□ Manager Name
□ Requested Systems:
  - Odoo ERP (modules: ___)
  - Admin Dashboard (level: ___)
  - Database (read/write: ___)
  - Infrastructure (servers: ___)
  - Other: ___
□ Business Justification
□ Duration (permanent/temporary until: ___)
□ Requester Signature
□ Date
```

#### Step 2: Approval Workflow
| Step | Approver | Timeline |
|------|----------|----------|
| 1 | Direct Manager | 1 business day |
| 2 | Department Head | 1 business day |
| 3 | Information Security (if privileged) | 2 business days |
| 4 | System Owner | 1 business day |

#### Step 3: Access Provisioning
| Step | Action | Responsible |
|------|--------|-------------|
| 1 | Receive approved request | System Administrator |
| 2 | Verify all approvals | System Administrator |
| 3 | Create/enable accounts | System Administrator |
| 4 | Configure permissions per role | System Administrator |
| 5 | Enable 2FA | System Administrator |
| 6 | Notify user | System Administrator |
| 7 | Schedule access review (if temporary) | System Administrator |

#### Step 4: Access Review
```
Review Schedule:
- Privileged access: Quarterly
- Standard access: Annually
- Temporary access: Before expiry
- Contractor access: Monthly
```

---

## Appendix A: SOP Quick Reference

| SOP ID | Title | Owner | Review Frequency |
|--------|-------|-------|------------------|
| SOP-001 | Creating New User Account | SysAdmin | Quarterly |
| SOP-002 | Disabling User Account | SysAdmin | Quarterly |
| SOP-003 | Adding New Product | Catalog Manager | Quarterly |
| SOP-004 | Product Price Update | Catalog Manager | Quarterly |
| SOP-005 | Order Fulfillment | Warehouse | Monthly |
| SOP-006 | Handling Cancelled Orders | CS Team | Quarterly |
| SOP-007 | Payment Reconciliation | Finance | Monthly |
| SOP-008 | Refund Processing | Finance | Quarterly |
| SOP-009 | Inventory Adjustment | Warehouse | Quarterly |
| SOP-010 | Marketplace Inventory Sync | Operations | Monthly |
| SOP-011 | Homepage Banner Update | Marketing | Quarterly |
| SOP-012 | Static Page Update | Marketing | Quarterly |
| SOP-013 | Creating Discount Campaign | Marketing | Quarterly |
| SOP-014 | Flash Sale Setup | Marketing | Per event |
| SOP-015 | Support Ticket Escalation | CS Manager | Monthly |
| SOP-016 | New System Access Request | SysAdmin | Quarterly |

---

**Document Owner:** Operations Team  
**Next Review Date:** May 8, 2026  
**Distribution:** All Operations Staff, Management

---
*End of Standard Operating Procedures*
