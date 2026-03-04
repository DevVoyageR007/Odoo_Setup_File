# Data Flow Diagrams (DFD)

**Document ID:** SD-011  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Data Flow Overview

### 1.1 Context Diagram (Level 0)

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    LEVEL 0 DFD                                              │
│                              SYSTEM CONTEXT DIAGRAM                                         │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────────────────────┐
                              │                                     │
                              │     SMART DISTRIBUTION E-COMMERCE   │
                              │                                     │
                              │  ┌─────────────────────────────┐   │
                              │  │    E-COMMERCE SYSTEM        │   │
                              │  │                             │   │
                              │  │  • Product Management       │   │
                              │  │  • Order Processing         │   │
                              │  │  • Payment Handling         │   │
                              │  │  • Delivery Management      │   │
                              │  │  • Customer Management      │   │
                              │  │  • Inventory Control        │   │
                              │  └─────────────────────────────┘   │
                              │                                     │
                              └─────────────────┬───────────────────┘
                                                │
        ┌───────────────────────────────────────┼───────────────────────────────────────┐
        │                                       │                                       │
        ▼                                       ▼                                       ▼
┌───────────────┐                     ┌───────────────┐                     ┌───────────────┐
│   CUSTOMER    │                     │   EXTERNAL    │                     │   EXTERNAL    │
│               │                     │   SYSTEMS     │                     │   SYSTEMS     │
│ • Browse      │                     │               │                     │               │
│ • Purchase    │                     │ • bKash       │                     │ • PostgreSQL  │
│ • Pay         │                     │ • Nagad       │                     │ • Redis       │
│ • Track       │                     │ • SSLCommerz  │                     │ • S3 Storage  │
└───────────────┘                     │ • Pathao      │                     └───────────────┘
                                      │ • Redx        │
                                      │ • Rokomari    │
                                      └───────────────┘
```

### 1.2 Level 1 DFD

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                                    LEVEL 1 DFD                                              │
│                          MAJOR PROCESS DECOMPOSITION                                        │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────┐
                              │   CUSTOMER      │
                              └────────┬────────┘
                                       │
     ┌─────────────────────────────────┼─────────────────────────────────┐
     │                                 │                                 │
     │  1. Search/                     │  2. Add to                      │  3. Checkout
     │     Browse                      │     Cart                        │     Request
     ▼                                 ▼                                 ▼
┌─────────────────┐           ┌─────────────────┐           ┌─────────────────┐
│   1.0 Manage    │           │   2.0 Handle    │           │   3.0 Process   │
│   Product       │           │   Shopping      │           │   Checkout      │
│   Catalog       │           │   Cart          │           │                 │
│                 │           │                 │           │                 │
│ D1: Products    │           │ D2: Cart        │           │                 │
└────────┬────────┘           └────────┬────────┘           └────────┬────────┘
         │                             │                             │
         │                             │                             │
         │                             │                             │  4. Payment
         │                             │                             │     Request
         │                             │                             ▼
         │                             │                    ┌─────────────────┐
         │                             │                    │   4.0 Process   │
         │                             │                    │   Payment       │
         │                             │                    │                 │
         │                             │                    │ D4: Payments    │
         │                             │                    └────────┬────────┘
         │                             │                             │
         │                             │                             │  5. Create
         │                             │                             │     Order
         │                             │                             ▼
         │                             │                    ┌─────────────────┐
         │                             │                    │   5.0 Fulfill   │
         │                             │                    │   Order         │
         │                             │                    │                 │
         │                             │                    │ D5: Orders      │
         │                             │                    └────────┬────────┘
         │                             │                             │
         │                             │                             │
         │                             │                             ▼
         │                             │                    ┌─────────────────┐
         │                             │                    │   6.0 Manage    │
         │                             │                    │   Delivery      │
         │                             │                    │                 │
         │                             │                    │ D6: Shipments   │
         │                             │                    └────────┬────────┘
         │                             │                             │
         │                             │                             │
         └─────────────────────────────┴─────────────────────────────┘
                                       │
                                       │  7. Update
                                       │     Inventory
                                       ▼
                              ┌─────────────────┐
                              │   7.0 Manage    │
                              │   Inventory     │
                              │                 │
                              │ D7: Stock       │
                              └─────────────────┘
```

## 2. Detailed Data Flows

### 2.1 Product Catalog Data Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PRODUCT CATALOG DATA FLOW                                         │
│                              (Process 1.0 Detail)                                           │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   CUSTOMER          SEARCH UI          SEARCH ENGINE       PRODUCT DB        ADMIN
      │                  │                    │                 │               │
      │ 1. Search        │                    │                 │               │
      │   Keywords       │                    │                 │               │
      │─────────────────▶│                    │                 │               │
      │                  │                    │                 │               │
      │                  │ 2. Query Index     │                 │               │
      │                  │───────────────────▶│                 │               │
      │                  │                    │                 │               │
      │                  │ 3. Product IDs     │                 │               │
      │                  │◀───────────────────│                 │               │
      │                  │                    │                 │               │
      │                  │ 4. Fetch Details   │                 │               │
      │                  │─────────────────────────────────────▶│               │
      │                  │                    │                 │               │
      │                  │ 5. Product Data    │                 │               │
      │                  │◀─────────────────────────────────────│               │
      │                  │                    │                 │               │
      │ 6. Results       │                    │                 │               │
      │◀─────────────────│                    │                 │               │
      │                  │                    │                 │               │
      │ 7. View Detail   │                    │                 │               │
      │─────────────────▶│                    │                 │               │
      │                  │                    │                 │               │
      │                  │ 8. Get Full Details                 │               │
      │                  │─────────────────────────────────────▶│               │
      │                  │                    │                 │               │
      │                  │ 9. Complete Data   │                 │               │
      │                  │◀─────────────────────────────────────│               │
      │                  │                    │                 │               │
      │ 10. Product Page │                    │                 │               │
      │◀─────────────────│                    │                 │               │
      │                  │                    │                 │               │
      │                  │                    │                 │               │
      │                  │                    │                 │◀──────────────│ 11. Add/Edit
      │                  │                    │                 │               │     Product
      │                  │                    │                 │               │
      │                  │                    │                 │ 12. Index New │
      │                  │                    │◀────────────────│     Product   │
      │                  │                    │                 │               │
```

### 2.2 Order Processing Data Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ORDER PROCESSING DATA FLOW                                        │
│                              (Process 5.0 Detail)                                           │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   CHECKOUT          ORDER SYSTEM       INVENTORY DB       ACCOUNTING       LOGISTICS
      │                  │                    │                 │               │
      │ 1. Submit        │                    │                 │               │
      │   Order          │                    │                 │               │
      │─────────────────▶│                    │                 │               │
      │                  │                    │                 │               │
      │                  │ 2. Validate Stock  │                 │               │
      │                  │───────────────────▶│                 │               │
      │                  │                    │                 │               │
      │                  │ 3. Stock OK        │                 │               │
      │                  │◀───────────────────│                 │               │
      │                  │                    │                 │               │
      │                  │ 4. Reserve Stock   │                 │               │
      │                  │───────────────────▶│                 │               │
      │                  │                    │                 │               │
      │                  │ 5. Reserved        │                 │               │
      │                  │◀───────────────────│                 │               │
      │                  │                    │                 │               │
      │                  │ 6. Create Invoice  │                 │               │
      │                  │─────────────────────────────────────▶│               │
      │                  │                    │                 │               │
      │                  │                    │                 │ 7. Invoice    │
      │                  │                    │                 │    Created    │
      │                  │                    │                 │               │
      │                  │ 8. Create Delivery │                 │               │
      │                  │───────────────────────────────────────────────────▶│
      │                  │                    │                 │               │
      │                  │                    │                 │               │
      │                  │                    │                 │               │ 9. Pick List
      │                  │                    │                 │               │    Generated
      │                  │                    │                 │               │
      │                  │                    │ 10. Pick Items │               │
      │                  │                    │◀───────────────│               │
      │                  │                    │                 │               │
      │                  │                    │ 11. Update Stock│               │
      │                  │                    │                 │               │
      │                  │ 12. Ship Order     │                 │               │
      │                  │───────────────────────────────────────────────────▶│
      │                  │                    │                 │               │
      │ 13. Confirmation │                    │                 │               │
      │◀─────────────────│                    │                 │               │
      │                  │                    │                 │               │
```

### 2.3 Payment Processing Data Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PAYMENT PROCESSING DATA FLOW                                      │
│                              (Process 4.0 Detail)                                           │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   CUSTOMER         CHECKOUT UI        ORDER SYSTEM      PAYMENT GATEWAY      BANK
      │                  │                    │                 │               │
      │ 1. Select        │                    │                 │               │
      │   Payment        │                    │                 │               │
      │   Method         │                    │                 │               │
      │─────────────────▶│                    │                 │               │
      │                  │                    │                 │               │
      │                  │ 2. Initiate        │                 │               │
      │                  │   Payment          │                 │               │
      │                  │───────────────────▶│                 │               │
      │                  │                    │                 │               │
      │                  │                    │ 3. Create       │               │
      │                  │                    │   Payment       │               │
      │                  │                    │   Request       │               │
      │                  │                    │────────────────▶│               │
      │                  │                    │                 │               │
      │                  │                    │                 │ 4. Process    │
      │                  │                    │                 │   Payment     │
      │                  │                    │                 │──────────────▶│
      │                  │                    │                 │               │
      │                  │                    │                 │ 5. Auth Result│
      │                  │                    │                 │◀──────────────│
      │                  │                    │                 │               │
      │                  │                    │ 6. Payment URL  │               │
      │                  │                    │◀────────────────│               │
      │                  │                    │                 │               │
      │                  │ 7. Redirect        │                 │               │
      │                  │   Customer         │                 │               │
      │◀─────────────────│                    │                 │               │
      │                  │                    │                 │               │
      │ 8. Complete      │                    │                 │               │
      │   Payment        │                    │                 │               │
      │────────────────────────────────────────────────────────▶│               │
      │                  │                    │                 │               │
      │                  │                    │                 │ 9. Confirm    │
      │                  │                    │                 │               │
      │                  │                    │ 10. Webhook     │               │
      │                  │                    │◀────────────────│               │
      │                  │                    │                 │               │
      │                  │                    │ 11. Verify      │               │
      │                  │                    │────────────────▶│               │
      │                  │                    │                 │               │
      │                  │                    │ 12. Success     │               │
      │                  │                    │◀────────────────│               │
      │                  │                    │                 │               │
      │                  │                    │ 13. Update Order│               │
      │                  │                    │                 │               │
      │ 14. Confirmation │                    │                 │               │
      │◀─────────────────────────────────────────────────────────│               │
      │                  │                    │                 │               │
```

## 3. Data Store Specifications

### 3.1 Data Stores

| Data Store | Description | Owner Process | Access Frequency |
|------------|-------------|---------------|------------------|
| D1: Products | Product catalog, descriptions, images, pricing | 1.0, 7.0 | High Read, Medium Write |
| D2: Cart | Shopping cart contents | 2.0 | High Read/Write |
| D3: Customers | Customer profiles, addresses, preferences | 3.0, 5.0 | Medium Read/Write |
| D4: Payments | Payment transactions, status, refunds | 4.0 | Medium Read/Write |
| D5: Orders | Order headers, lines, status history | 5.0, 6.0 | High Read/Write |
| D6: Shipments | Delivery records, tracking, couriers | 6.0 | Medium Read/Write |
| D7: Inventory | Stock levels, movements, reservations | 7.0 | Very High Read/Write |

## 4. Appendix

### 4.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Data Flow Diagrams*
