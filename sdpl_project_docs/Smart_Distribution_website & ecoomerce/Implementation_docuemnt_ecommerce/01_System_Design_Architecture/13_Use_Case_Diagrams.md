# Use Case Diagrams

**Document ID:** SD-013  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. System Use Cases Overview

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              E-COMMERCE SYSTEM USE CASES                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │   CUSTOMER      │
                              └────────┬────────┘
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         │              │              │              │              │
         ▼              ▼              ▼              ▼              ▼
┌─────────────────┐ ┌────────┐ ┌──────────────┐ ┌──────────┐ ┌──────────────┐
│  UC1: Browse    │ │UC2:    │ │ UC3: Manage  │ │ UC4:     │ │ UC5: Track   │
│  Products       │ │Search  │ │   Cart       │ │Checkout  │ │   Order      │
│                 │ │Products│ │              │ │          │ │              │
│ - View Catalog  │ │        │ │ - Add Item   │ │ - Enter  │ │ - View Status│
│ - View Details  │ │ - By   │ │ - Remove Item│ │   Details│ │ - View       │
│ - Filter/       │ │   Name │ │ - Update Qty │ │ - Select │ │   History    │
│   Sort          │ │ - By   │ │ - View Cart  │ │   Payment│ │              │
│                 │ │   Cat  │ │              │ │ - Confirm│ │              │
└─────────────────┘ └────────┘ └──────────────┘ └──────────┘ └──────────────┘
         │              │              │              │              │
         └──────────────┴──────────────┴──────────────┴──────────────┘
                                       │
                              ┌────────┴────────┐
                              │  E-COMMERCE     │
                              │  SYSTEM         │
                              └─────────────────┘
```

## 2. Customer Use Cases

### 2.1 Product Discovery

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           UC1: PRODUCT DISCOVERY                                            │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │    CUSTOMER     │
                              └────────┬────────┘
                                       │
    ┌──────────────────────────────────┼──────────────────────────────────┐
    │                                  │                                  │
    ▼                                  ▼                                  ▼
┌──────────┐                  ┌──────────────┐                  ┌──────────────┐
│ UC1.1    │                  │ UC1.2        │                  │ UC1.3        │
│ Browse   │                  │ Search       │                  │ Filter &     │
│ Catalog  │                  │ Products     │                  │ Sort         │
│          │                  │              │                  │              │
│◄────▶    │                  │◄────▶        │                  │◄────▶        │
│ View     │                  │◄────▶        │                  │              │
│ Categories                  │ By Keyword   │                  │ By Price     │
│          │                  │              │                  │              │
│◄────▶    │                  │◄────▶        │                  │ By Category  │
│ View     │                  │ By Category  │                  │              │
│ Featured │                  │              │                  │ By Brand     │
│          │                  │◄────▶        │                  │              │
│◄────▶    │                  │ Advanced     │                  │ Sort by      │
│ View New │                  │ Search       │                  │ Relevance    │
│ Arrivals │                  │              │                  │              │
│          │                  │              │                  │ Sort by Price│
└──────────┘                  └──────────────┘                  └──────────────┘
    │                                  │                                  │
    └──────────────────────────────────┼──────────────────────────────────┘
                                       │
                                       ▼
                              ┌─────────────────┐
                              │  UC1.4 View     │
                              │  Product Detail │
                              │                 │
                              │ ◄────▶ Images   │
                              │ ◄────▶ Description
                              │ ◄────▶ Price    │
                              │ ◄────▶ Reviews  │
                              │ ◄────▶ Related  │
                              └─────────────────┘
```

### 2.2 Shopping Cart Management

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           UC2: SHOPPING CART MANAGEMENT                                     │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │    CUSTOMER     │
                              └────────┬────────┘
                                       │
    ┌──────────────────────────────────┼──────────────────────────────────┐
    │                                  │                                  │
    ▼                                  ▼                                  ▼
┌──────────────┐            ┌──────────────────┐            ┌──────────────────┐
│ UC2.1        │            │ UC2.2            │            │ UC2.3            │
│ Add to Cart  │            │ Update Cart      │            │ Apply Coupon     │
│              │            │                  │            │                  │
│◄────▶        │            │◄────▶            │            │◄────▶            │
│ From Product │            │ Change Quantity  │            │ Enter Code       │
│ Page         │            │                  │            │                  │
│              │            │◄────▶            │            │◄────▶            │
│◄────▶        │            │ Remove Item      │            │ Validate         │
│ From Quick   │            │                  │            │                  │
│ View         │            │◄────▶            │            │◄────▶            │
│              │            │ Save for Later   │            │ Apply Discount   │
└──────────────┘            └──────────────────┘            └──────────────────┘
                                       │
                                       ▼
                              ┌─────────────────┐
                              │  UC2.4 View Cart│
                              │                 │
                              │ ◄────▶ Item List
                              │ ◄────▶ Subtotal │
                              │ ◄────▶ Shipping Est.
                              │ ◄────▶ Total    │
                              │                 │
                              │ ────▶ Checkout  │
                              │ ────▶ Continue  │
                              │       Shopping  │
                              └─────────────────┘
```

### 2.3 Checkout Process

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           UC3: CHECKOUT PROCESS                                             │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │    CUSTOMER     │
                              └────────┬────────┘
                                       │
    ┌──────────────────────────────────┼──────────────────────────────────┐
    │              │                   │                   │              │
    ▼              ▼                   ▼                   ▼              ▼
┌────────┐ ┌──────────────┐ ┌──────────────────┐ ┌──────────────┐ ┌──────────────┐
│ UC3.1  │ │ UC3.2        │ │ UC3.3            │ │ UC3.4        │ │ UC3.5        │
│ Login/ │ │ Enter        │ │ Select Delivery  │ │ Select     │ │ Place        │
│ Register│ │ Shipping Info│ │ Method           │ │ Payment    │ │ Order        │
│        │ │              │ │                  │ │            │ │              │
│◄────▶  │ │◄────▶        │ │◄────▶            │ │◄────▶      │ │◄────▶        │
│ As     │ │ Name         │ │ Home Delivery    │ │ bKash      │ │ Review Order │
│ Guest  │ │              │ │                  │ │            │ │              │
│        │ │◄────▶        │ │◄────▶            │ │◄────▶      │ │◄────▶        │
│ Create │ │ Address      │ │ Pickup Point     │ │ Nagad      │ │ Confirm      │
│ Account│ │              │ │                  │ │            │ │              │
│        │ │◄────▶        │ │◄────▶            │ │◄────▶      │ │◄────▶        │
│ Login  │ │ Phone        │ │ Express Delivery │ │ SSLCommerz │ │ Receive      │
│        │ │              │ │                  │ │            │ │ Confirmation │
│        │ │◄────▶        │ │                  │ │◄────▶      │ │              │
│        │ │ Email        │ │                  │ │ COD        │ │              │
└────────┘ └──────────────┘ └──────────────────┘ └──────────────┘ └──────────────┘
```

## 3. Admin Use Cases

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ADMIN USE CASES                                                   │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │     ADMIN       │
                              └────────┬────────┘
                                       │
    ┌──────────────────────────────────┼──────────────────────────────────┐
    │              │                   │                   │              │
    ▼              ▼                   ▼                   ▼              ▼
┌────────┐ ┌──────────────┐ ┌──────────────────┐ ┌──────────────┐ ┌──────────────┐
│ UC-A1  │ │ UC-A2        │ │ UC-A3            │ │ UC-A4        │ │ UC-A5        │
│ Manage │ │ Process      │ │ Manage           │ │ Configure    │ │ Generate     │
│ Products│ │ Orders       │ │ Payments         │ │ Settings     │ │ Reports      │
│        │ │              │ │                  │ │            │ │              │
│──▶ Add │ │──▶ View New  │ │──▶ Verify        │ │──▶ Store   │ │──▶ Sales     │
│        │ │   Orders     │ │   Payments       │ │   Settings │ │   Report     │
│──▶ Edit│ │──▶ Update     │ │                  │ │            │ │              │
│        │ │   Status     │ │──▶ Process       │ │──▶ Payment │ │──▶ Inventory │
│──▶ Delete│              │ │   Refunds        │ │   Gateways │ │   Report     │
│        │ │──▶ Assign     │ │                  │ │            │ │              │
│──▶     │ │   Courier    │ │──▶ Reconcile     │ │──▶ Shipping│ │──▶ Customer  │
│   Manage│ │              │ │                  │ │   Methods  │ │   Analytics  │
│   Stock│ │──▶ Print      │ │                  │ │            │ │              │
│        │ │   Documents  │ │                  │ │            │ │──▶ Financial │
└────────┘ └──────────────┘ └──────────────────┘ └──────────────┘ │   Reports    │
                                                                  └──────────────┘
```

## 4. System Integration Use Cases

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           SYSTEM INTEGRATION USE CASES                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│ PAYMENT GATEWAY │  │ LOGISTICS       │  │ MARKETPLACE     │  │ NOTIFICATION    │
│ ACTOR           │  │ PROVIDER        │  │ PLATFORM        │  │ SERVICE         │
│                 │  │ ACTOR           │  │ ACTOR           │  │ ACTOR           │
└────────┬────────┘  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘
         │                    │                    │                    │
         │ UC-I1              │ UC-I2              │ UC-I3              │ UC-I4
         │ Process Payment    │ Create Shipment    │ Sync Orders        │ Send SMS
         │                    │                    │                    │
         │ UC-I5              │ UC-I6              │ UC-I7              │ UC-I8
         │ Handle Callback    │ Update Tracking    │ Sync Inventory     │ Send Email
         │                    │                    │                    │
         │ UC-I9              │ UC-I10             │ UC-I11             │ UC-I12
         │ Process Refund     │ Manage Returns     │ Update Status      │ Push Notif.
         │                    │                    │                    │
         └────────────────────┴────────────────────┴────────────────────┘
                              │
                              ▼
                       ┌─────────────┐
                       │   SYSTEM    │
                       └─────────────┘
```

## 5. Appendix

### 5.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Use Case Diagrams*
