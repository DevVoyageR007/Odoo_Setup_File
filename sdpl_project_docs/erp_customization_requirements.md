# ERP CUSTOMIZATION REQUIREMENT DOCUMENT

**Odoo-Based ERP Implementation**

> **v2.0 Note:** These requirements are implemented using Odoo 19 CE core modules, OCA community modules, and custom extensions. Credit control is provided by OCA `account_credit_control` + `partner_credit_limit`, approval workflows by OCA `base_tier_validation`, and expiry tracking by native Odoo 19 `product_expiry`. See Technology Stack v2.0 for detailed mapping.

---

## Table of Contents

1. [Goods Return Receipt Workflow](#1-goods-return-receipt-workflow)
2. [AIT/VAT Challan Attachment](#2-aitvat-challan-attachment)
3. [Invoice Approval by Credit Control Department](#3-invoice-approval-by-credit-control-department)
4. [Customer Master Data Customization](#4-customer-master-data-customization)
5. [Automatic Product Value for Sales Return](#5-automatic-product-value-for-sales-return)
6. [Delivery Approval & Notification System](#6-delivery-approval--notification-system)
7. [Sales & Profit Reporting](#7-sales--profit-reporting)
8. [Product Category & SKU Structure](#8-product-category--sku-structure)
9. [Warehouse Selection Control](#9-warehouse-selection-control)
10. [Repacking/Conversion Process](#10-repacking--conversion-process)
11. [Product Expiry Date Management](#11-product-expiry-date-management)
12. [Inventory Reorder Level Notification](#12-inventory-reorder-level-notification)
13. [User Roles & Access Control](#13-user-roles--access-control)
14. [Summary](#summary)

---

## 1. Goods Return Receipt Workflow

### Requirement

- Goods return receipt entry shall be **posted by the Accounts Department**
- The return transaction must be **approved by the Warehouse Department** before final posting
- Warehouse Return Receipt Note (GRRN) must be:
  - Uploaded as an **attachment** in the transaction
  - Stored permanently for audit and record purposes

### Key Controls

- Multi-level approval workflow (Accounts → Warehouse)
- Attachment mandatory before approval

---

## 2. AIT/VAT Challan Attachment

### Requirement

While posting any accounting entry related to:
- VAT
- AIT
- Import duties

The system must allow **uploading of VAT/AIT challan**.

### Conditions

- Entry cannot be posted without challan attachment (optional configuration)
- Challan document should be viewable from accounting reports

---

## 3. Invoice Approval by Credit Control Department

### Requirement

Every sales invoice must be approved by **Credit Control Department** before delivery.

Approval should be based on:
- Customer credit limit
- Cash on Delivery (COD)
- Any special management commitment

### Features Required

- Credit limit validation automatically during invoice creation
- Approval workflow:
  - Sales → Credit Control → Delivery

### Commitment Tracking

A **"Commitment Note"** field must be available in invoice:
- Commitment description
- Commitment due date
- Automatic notification on commitment date
- Facility to revise commitment date with history tracking

---

## 4. Customer Master Data Customization

### Requirement

While creating a **new customer**, the following mandatory fields must exist:

- Customer Name
- Area
- Block
- Sales Officer
- In-charge Name
- Contact Person
- Mobile Number
- Address
- Credit Limit
- Payment Terms

**Customer cannot be saved without completing mandatory fields.**

---

## 5. Automatic Product Value for Sales Return

### Requirement

When a sales return is entered:
- Product value should be **automatically fetched from the last sales invoice price** of that customer/item
- Manual price change should be restricted or controlled by permission

---

## 6. Delivery Approval & Notification System

### Requirement

- Delivery Order can be created **only after invoice approval**
- Delivery status stages:
  - Pending Delivery
  - Approved for Delivery
  - Delivered

### Notifications

- Automatic notification to:
  - Warehouse
  - Logistics/Delivery Team
- Delivered confirmation must update stock automatically

---

## 7. Sales & Profit Reporting

The system must provide dynamic reports with filters:

### Sales & Profit Reports

- Product-wise
- Product Category-wise
- Brand-wise
- SKU-wise
- Salesperson-wise
- Area-wise
- Block-wise
- Customer-wise
- Date-wise (daily/monthly/yearly)

### Product Structure Example

**Category:** Baby Diaper
- **Brand:** Pampers
  - **Size:** S/M/L/XL
    - **SKU level reporting**

### Reports Must Show

- Quantity sold
- Sales value
- Cost value
- Gross profit
- Margin %

---

## 8. Product Category & SKU Structure

### Requirement

Product hierarchy must be maintained as:

```
Product Category
└── Brand
    └── SKU (size, pack type)
```

### Example

**Category:** Baby Diaper
- **Brand:** Brand A
  - Baby Diaper 5 pcs
  - Baby Diaper 30 pcs
  - Baby Diaper XL 30 pcs

**Reports must be available at each hierarchy level.**

---

## 9. Warehouse Selection Control

### Requirement

While:
- Delivering goods
- Receiving goods

User must select warehouse location.

### System Must Support

- Multiple warehouses
- Warehouse-wise stock reports
- Warehouse-wise valuation

---

## 10. Repacking/Conversion Process

### Business Scenario

Main product is repacked into smaller packs.

### Example

Baby Diaper 30 pcs → repacked into → Baby Diaper 5 pcs

### Requirements

- Repacking entry by Warehouse Department
- Automatic stock update:
  - Deduct from main pack
  - Add converted smaller packs
- Repacking transaction must be:
  - Approved by Main Admin/Authorized User
- Conversion ratio must be predefined

---

## 11. Product Expiry Date Management

### Requirement

- Expiry date must be mandatory while inventory receipt
- Batch/lot number tracking required
- System must support:
  - Expiry-wise stock report
  - Near-expiry alert notifications
  - FIFO/FEFO dispatch option

---

## 12. Inventory Reorder Level Notification

### Requirement

Each product must have:
- Minimum stock level
- Reorder quantity

### System Behavior

- Automatic notification when stock falls below minimum level
- Low stock report for purchase planning
- Optional auto-purchase requisition generation

---

## 13. User Roles & Access Control

### Suggested Departments

- Sales
- Accounts
- Credit Control
- Warehouse
- HR
- Admin

### Each Department Must Have

- Separate access rights
- Approval authority limits
- Audit trail of changes

---

## Summary

This ERP customization is required to ensure:

✓ **Strong internal control**  
✓ **Department-wise approvals**  
✓ **Accurate inventory valuation**  
✓ **Credit risk management**  
✓ **Real-time stock visibility**  
✓ **Professional reporting for management**

---

## Additional Notes (Handwritten)

### Payment Terms
- LC opening
- Local currency
- Shipment

### Costing Adjustments
1. Re-costing/Readjustment (like CNDP cost+)
2. Insurance cost

### Inventory Management
- Inventory damage or lost adjust: some way
- Way can card is adjust issue 220

### Raw Materials Distribution
- Manufacture/Raw materials are distribution with impacted by using the raw material must be tracking all side

---

**Document Status:** Draft for Review  
**System:** Odoo ERP  
**Target Implementation:** Distribution/Manufacturing Business
