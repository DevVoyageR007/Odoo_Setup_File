# UAT Test Scenarios
## Smart Distribution D2C E-Commerce Website + Multi-Channel Integration

---

**Document Information**
| Field | Value |
|-------|-------|
| **Document ID** | TST-022-UATS |
| **Version** | 1.0 |
| **Date** | February 8, 2026 |
| **Author** | Business Analyst |
| **Status** | Draft |

---

## Table of Contents

1. [Customer Scenarios](#1-customer-scenarios)
2. [Admin Scenarios](#2-admin-scenarios)
3. [Integration Scenarios](#3-integration-scenarios)
4. [Business Process Scenarios](#4-business-process-scenarios)

---

## 1. Customer Scenarios

### 1.1 New Customer Registration

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-CUST-001 | Register with phone OTP | 1. Enter phone<br>2. Request OTP<br>3. Enter OTP<br>4. Complete profile | Account created, logged in | P0 |
| UAT-CUST-002 | Register with email | 1. Enter email<br>2. Verify email<br>3. Set password | Account created | P1 |
| UAT-CUST-003 | Social login | Login with Google/Facebook | Account created/linked | P1 |

### 1.2 Product Browsing

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-CUST-004 | Browse by category | Click category, view products | Relevant products shown | P0 |
| UAT-CUST-005 | Search products | Enter search term | Matching products shown | P0 |
| UAT-CUST-006 | Filter and sort | Apply filters, sort by price | Filtered, sorted results | P0 |
| UAT-CUST-007 | View product details | Click product | Full details displayed | P0 |

### 1.3 Shopping Cart

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-CUST-008 | Add to cart | Click Add to Cart | Product in cart | P0 |
| UAT-CUST-009 | Update quantity | Change quantity in cart | Total updated | P0 |
| UAT-CUST-010 | Remove item | Click remove | Item removed | P0 |
| UAT-CUST-011 | Apply coupon | Enter valid coupon | Discount applied | P1 |

### 1.4 Checkout

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-CUST-012 | Checkout with COD | 1. Add items<br>2. Enter address<br>3. Select COD<br>4. Place order | Order confirmed | P0 |
| UAT-CUST-013 | Checkout with bKash | Select bKash, complete payment | Payment successful | P0 |
| UAT-CUST-014 | Checkout with card | Enter card details, 3D secure | Payment successful | P0 |
| UAT-CUST-015 | Save address | Enter new address, save | Address saved for future | P1 |

### 1.5 Order Management

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-CUST-016 | View order history | Go to My Orders | Past orders displayed | P0 |
| UAT-CUST-017 | Track order | Click Track on order | Tracking info shown | P0 |
| UAT-CUST-018 | Cancel order | Click Cancel (within window) | Order cancelled | P0 |
| UAT-CUST-019 | Request return | Select order, request return | Return initiated | P1 |

---

## 2. Admin Scenarios

### 2.1 Order Processing

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-ADMIN-001 | View new orders | Open orders dashboard | New orders visible | P0 |
| UAT-ADMIN-002 | Confirm order | Select order, confirm | Status updated, inventory reserved | P0 |
| UAT-ADMIN-003 | Create shipment | Select courier, create parcel | Tracking number generated | P0 |
| UAT-ADMIN-004 | Update tracking | Add tracking info | Customer notified | P0 |
| UAT-ADMIN-005 | Mark delivered | Update status to delivered | Status synced to platform | P0 |

### 2.2 Inventory Management

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-ADMIN-006 | Update stock | Change product quantity | Stock updated, channels synced | P0 |
| UAT-ADMIN-007 | View stock levels | Open inventory report | Current stock visible | P0 |
| UAT-ADMIN-008 | Low stock alert | View alerts | Low stock products flagged | P1 |

### 2.3 Multi-Channel Management

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-ADMIN-009 | View channel orders | Select channel filter | Channel-specific orders | P0 |
| UAT-ADMIN-010 | Sync status to channel | Update order, push status | Status synced to marketplace | P0 |
| UAT-ADMIN-011 | View sync logs | Check integration logs | Sync history visible | P1 |

---

## 3. Integration Scenarios

### 3.1 Payment Gateway

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-INT-001 | Successful SSLCommerz payment | Complete payment flow | Payment confirmed, order updated | P0 |
| UAT-INT-002 | Failed payment handling | Simulate failed payment | Order pending, retry available | P0 |
| UAT-INT-003 | Payment reconciliation | Run daily reconciliation | Payments matched with orders | P1 |

### 3.2 Courier Integration

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-INT-004 | Create Pathao parcel | Select Pathao, create | Parcel created, tracking returned | P0 |
| UAT-INT-005 | Track shipment | Enter tracking number | Current status displayed | P0 |
| UAT-INT-006 | Delivery confirmation | Receive webhook | Order marked delivered | P0 |

---

## 4. Business Process Scenarios

### 4.1 End-to-End Order Flow

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-BIZ-001 | Complete customer order | Customer orders → Admin processes → Courier delivers | Full cycle completed | P0 |
| UAT-BIZ-002 | Marketplace order import | Order placed on Foodpanda → Imported to ERP → Processed | Seamless flow | P0 |
| UAT-BIZ-003 | Return and refund | Customer returns → QC check → Refund processed | Return completed | P1 |

### 4.2 Reporting

| ID | Scenario | Steps | Expected Result | Priority |
|----|----------|-------|-----------------|----------|
| UAT-BIZ-004 | Daily sales report | Generate daily report | Accurate sales data | P0 |
| UAT-BIZ-005 | Channel performance | View channel comparison | Revenue by channel | P1 |
| UAT-BIZ-006 | Inventory report | Generate stock report | Current stock levels | P1 |

---

**End of UAT Test Scenarios Document**
