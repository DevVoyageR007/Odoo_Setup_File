# Component Interaction Diagrams

**Document ID:** SD-008  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Executive Summary

This document provides detailed component interaction diagrams for the Smart Distribution E-Commerce platform. It illustrates how different components communicate with each other during key business processes including product browsing, checkout, payment processing, order fulfillment, and inventory management.

## 2. Product Catalog Interactions

### 2.1 Product Search and Browse Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                         PRODUCT SEARCH AND BROWSE FLOW                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

    CLIENT          NEXT.JS           REDIS          ELASTICSEARCH        ODOO
      │               │                 │                   │                │
      │ 1. Search     │                 │                   │                │
      │   Request     │                 │                   │                │
      │──────────────▶│                 │                   │                │
      │               │                 │                   │                │
      │               │ 2. Check Cache  │                   │                │
      │               │────────────────▶│                   │                │
      │               │                 │                   │                │
      │               │ 3. Cache Miss   │                   │                │
      │               │◀────────────────│                   │                │
      │               │                 │                   │                │
      │               │ 4. Search Query │                   │                │
      │               │────────────────────────────────────▶│                │
      │               │                 │                   │                │
      │               │ 5. Search Results                   │                │
      │               │◀────────────────────────────────────│                │
      │               │                 │                   │                │
      │               │ 6. Get Product Details (if needed)  │                │
      │               │─────────────────────────────────────────────────────▶│
      │               │                 │                   │                │
      │               │ 7. Product Data │                   │                │
      │               │◀─────────────────────────────────────────────────────│
      │               │                 │                   │                │
      │               │ 8. Cache Result │                   │                │
      │               │────────────────▶│                   │                │
      │               │                 │                   │                │
      │ 9. Results    │                 │                   │                │
      │◀──────────────│                 │                   │                │
      │               │                 │                   │                │
```

### 2.2 Product Detail View

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              PRODUCT DETAIL VIEW                                            │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

    CLIENT          NEXT.JS           REDIS             CDN              ODOO
      │               │                 │                 │                │
      │ 1. Request    │                 │                 │                │
      │   Product     │                 │                 │                │
      │   Detail      │                 │                 │                │
      │──────────────▶│                 │                 │                │
      │               │                 │                 │                │
      │               │ 2. Check Product Cache            │                │
      │               │────────────────▶│                 │                │
      │               │                 │                 │                │
      │               │ 3. Cache Miss   │                 │                │
      │               │◀────────────────│                 │                │
      │               │                 │                 │                │
      │               │ 4. Fetch Product Data              │                │
      │               │─────────────────────────────────────────────────────▶│
      │               │                 │                 │                │
      │               │ 5. Product JSON │                 │                │
      │               │◀─────────────────────────────────────────────────────│
      │               │                 │                 │                │
      │               │ 6. Cache Data   │                 │                │
      │               │────────────────▶│                 │                │
      │               │                 │                 │                │
      │               │ 7. Load Images from CDN            │                │
      │               │─────────────────▶│                 │                │
      │               │                 │                 │                │
      │ 8. Product    │                 │                 │                │
      │   Page        │                 │                 │                │
      │◀──────────────│                 │                 │                │
      │               │                 │                 │                │
      │ 9. Load Images│                 │                 │                │
      │◀─────────────────────────────────│                 │                │
      │               │                 │                 │                │
```

## 3. Shopping Cart Interactions

### 3.1 Add to Cart Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              ADD TO CART FLOW                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

    CLIENT          BROWSER           NEXT.JS           REDIS             ODOO
      │             STORAGE             │                 │                │
      │               │                 │                 │                │
      │ 1. Click Add  │                 │                 │                │
      │   to Cart     │                 │                 │                │
      │──────────────▶│                 │                 │                │
      │               │                 │                 │                │
      │               │ 2. Check Stock  │                 │                │
      │               │─────────────────────────────────────────────────────▶│
      │               │                 │                 │                │
      │               │ 3. Stock Available                │                │
      │               │◀─────────────────────────────────────────────────────│
      │               │                 │                 │                │
      │               │ 4. Add to Cart (Local State)      │                │
      │               │────────────────▶│                 │                │
      │               │                 │                 │                │
      │               │ 5. Persist to   │                 │                │
      │               │   LocalStorage  │                 │                │
      │               │────────────────▶│                 │                │
      │               │                 │                 │                │
      │               │ 6. Update Cart Badge              │                │
      │◀──────────────│                 │                 │                │
      │               │                 │                 │                │
      │               │ 7. Sync to Server (if logged in)  │                │
      │               │                 │────────────────▶│                │
      │               │                 │                 │                │
      │               │                 │ 8. Save Cart    │                │
      │               │                 │───────────────────────────────────▶│
      │               │                 │                 │                │
```

### 3.2 Cart Synchronization

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           CART SYNCHRONIZATION FLOW                                         │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  DEVICE A        DEVICE B         NEXT.JS           REDIS             ODOO
     │               │               │                 │                │
     │ 1. Add Item   │               │                 │                │
     │   to Cart     │               │                 │                │
     │──────────────▶│               │                 │                │
     │ (LocalStorage)│               │                 │                │
     │               │               │                 │                │
     │ 2. Sync to    │               │                 │                │
     │   Server      │               │                 │                │
     │──────────────────────────────▶│                 │                │
     │               │               │                 │                │
     │               │               │ 3. Update Server Cart            │
     │               │               │───────────────────────────────────▶│
     │               │               │                 │                │
     │               │               │ 4. Publish Event│                │
     │               │               │────────────────▶│                │
     │               │               │                 │                │
     │               │ 5. Receive    │                 │                │
     │               │   Cart Update │◀────────────────│                │
     │               │   (WebSocket) │                 │                │
     │               │◀──────────────│                 │                │
     │               │               │                 │                │
     │               │ 6. Update UI  │                 │                │
     │               │   (Sync Badge)│                 │                │
     │               │               │                 │                │
```

## 4. Checkout and Payment Interactions

### 4.1 Checkout Process

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                              CHECKOUT PROCESS                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

    CLIENT          NEXT.JS           ODOO          PAYMENT GATEWAY
      │               │                 │                 │
      │ 1. Proceed    │                 │                 │
      │   to Checkout │                 │                 │
      │──────────────▶│                 │                 │
      │               │                 │                 │
      │               │ 2. Create Draft Order             │
      │               │────────────────▶│                 │
      │               │                 │                 │
      │               │ 3. Validate Stock                 │
      │               │◀────────────────│                 │
      │               │                 │                 │
      │               │ 4. Reserve Inventory              │
      │               │────────────────▶│                 │
      │               │                 │                 │
      │ 5. Checkout   │                 │                 │
      │   Form        │                 │                 │
      │◀──────────────│                 │                 │
      │               │                 │                 │
      │ 6. Submit     │                 │                 │
      │   Order       │                 │                 │
      │──────────────▶│                 │                 │
      │               │                 │                 │
      │               │ 7. Update Order with Customer Info│
      │               │────────────────▶│                 │
      │               │                 │                 │
      │               │                 │                 │
```

### 4.2 Payment Processing (bKash Example)

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           BKASH PAYMENT FLOW                                                │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

    CLIENT          NEXT.JS           ODOO            BKASH API         CUSTOMER
      │               │                 │                 │               │
      │ 1. Select     │                 │                 │               │
      │   bKash       │                 │                 │               │
      │──────────────▶│                 │                 │               │
      │               │                 │                 │               │
      │               │ 2. Initiate Payment               │               │
      │               │────────────────▶│                 │               │
      │               │                 │                 │               │
      │               │                 │ 3. Get Auth Token              │
      │               │                 │────────────────▶│               │
      │               │                 │                 │               │
      │               │                 │ 4. Token Response              │
      │               │                 │◀────────────────│               │
      │               │                 │                 │               │
      │               │                 │ 5. Create Payment              │
      │               │                 │────────────────▶│               │
      │               │                 │                 │               │
      │               │                 │ 6. Payment URL  │               │
      │               │                 │◀────────────────│               │
      │               │                 │                 │               │
      │               │ 7. Return Payment URL             │               │
      │               │◀────────────────│                 │               │
      │               │                 │                 │               │
      │ 8. Redirect   │                 │                 │               │
      │   to bKash    │                 │                 │               │
      │◀──────────────│                 │                 │               │
      │               │                 │                 │               │
      │ 9. Customer Authenticates       │                 │               │
      │──────────────────────────────────────────────────────────────────▶│
      │               │                 │                 │               │
      │               │                 │                 │ 10. Confirm   │
      │               │                 │                 │     Payment   │
      │               │                 │                 │◀──────────────│
      │               │                 │                 │               │
      │               │                 │                 │ 11. Execute   │
      │               │                 │                 │     Payment   │
      │               │                 │                 │               │
      │               │                 │ 12. Callback (IPN)             │
      │               │                 │◀────────────────│               │
      │               │                 │                 │               │
      │               │                 │ 13. Verify Payment             │
      │               │                 │────────────────▶│               │
      │               │                 │                 │               │
      │               │                 │ 14. Payment Confirmed          │
      │               │                 │◀────────────────│               │
      │               │                 │                 │               │
      │               │                 │ 15. Update Order Status        │
      │               │                 │                 │               │
      │               │                 │ 16. Create Invoice             │
      │               │                 │                 │               │
      │ 17. Order     │                 │                 │               │
      │   Confirmation│                 │                 │               │
      │◀──────────────│                 │                 │               │
      │               │                 │                 │               │
```

## 5. Order Fulfillment Interactions

### 5.1 Order Processing Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ORDER PROCESSING PIPELINE                                         │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   ODOO SALES      INVENTORY         ACCOUNTING      LOGISTICS      NOTIFICATION
      │               │                 │               │               │
      │ 1. Payment    │                 │               │               │
      │   Confirmed   │                 │               │               │
      │──────────────▶│                 │               │               │
      │               │                 │               │               │
      │               │ 2. Reserve Stock│               │               │
      │               │                 │               │               │
      │               │ 3. Stock Reserved               │               │
      │               │                 │               │               │
      │ 4. Create Invoice             │               │               │
      │──────────────────────────────▶│               │               │
      │               │                 │               │               │
      │               │                 │ 5. Invoice    │               │
      │               │                 │   Created     │               │
      │               │                 │               │               │
      │ 6. Create Delivery Order      │               │               │
      │──────────────────────────────────────────────▶│               │
      │               │                 │               │               │
      │               │                 │               │ 7. Pick List  │
      │               │                 │               │   Generated   │
      │               │                 │               │               │
      │               │ 8. Pick Items   │               │               │
      │               │◀───────────────────────────────│               │
      │               │                 │               │               │
      │               │ 9. Items Picked │               │               │
      │               │───────────────────────────────▶│               │
      │               │                 │               │               │
      │               │                 │               │ 10. Pack Order│
      │               │                 │               │               │
      │               │                 │               │ 11. Create    │
      │               │                 │               │     Shipment  │
      │               │                 │               │               │
      │               │                 │               │ 12. Assign    │
      │               │                 │               │     Courier   │
      │               │                 │               │               │
      │               │                 │               │ 13. Tracking  │
      │               │                 │               │     Number    │
      │               │                 │               │               │
      │ 14. Update    │                 │               │               │
      │     Order     │                 │               │               │
      │◀───────────────────────────────────────────────│               │
      │               │                 │               │               │
      │ 15. Send      │                 │               │               │
      │     Shipping  │                 │               │               │
      │     Notification              │               │               │
      │──────────────────────────────────────────────────────────────▶│
      │               │                 │               │               │
      │               │                 │               │ 16. In Transit│
      │               │                 │               │               │
      │               │                 │               │ 17. Delivered │
      │               │                 │               │               │
      │               │                 │               │ 18. Update    │
      │               │                 │               │     Status    │
      │◀───────────────────────────────────────────────│               │
      │               │                 │               │               │
      │ 19. Send      │                 │               │               │
      │     Delivery  │                 │               │               │
      │     Confirmation              │               │               │
      │──────────────────────────────────────────────────────────────▶│
      │               │                 │               │               │
```

## 6. Inventory Management Interactions

### 6.1 Stock Update Flow

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           STOCK UPDATE FLOW                                                 │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

  WAREHOUSE      BARCODE          INVENTORY        CACHE         ELASTICSEARCH     MARKETPLACES
    STAFF        SCANNER           SERVICE                                      (Rokomari, etc)
     │              │               │               │               │               │
     │ 1. Scan Item │               │               │               │               │
     │─────────────▶│               │               │               │               │
     │              │               │               │               │               │
     │              │ 2. Stock Update│               │               │               │
     │              │──────────────▶│               │               │               │
     │              │               │               │               │               │
     │              │               │ 3. Update     │               │               │
     │              │               │    Database   │               │               │
     │              │               │               │               │               │
     │              │               │ 4. Publish    │               │               │
     │              │               │    Event      │               │               │
     │              │               │──────────────▶│               │               │
     │              │               │               │               │               │
     │              │               │               │ 5. Invalidate │               │
     │              │               │               │    Cache      │               │
     │              │               │               │               │               │
     │              │               │               │ 6. Update     │               │
     │              │               │               │──────────────▶│               │
     │              │               │               │               │               │
     │              │               │               │               │ 7. Sync to    │
     │              │               │               │               │    External   │
     │              │               │               │               │──────────────▶│
     │              │               │               │               │               │
     │              │               │               │               │ 8. Stock      │
     │              │               │               │               │    Updated    │
     │              │               │               │               │◀──────────────│
     │              │               │               │               │               │
     │ 9. Confirm   │               │               │               │               │
     │◀─────────────│               │               │               │               │
     │              │               │               │               │               │
```

### 6.2 Multi-Warehouse Stock Check

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           MULTI-WAREHOUSE STOCK CHECK                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   CLIENT         API GATEWAY      INVENTORY         WAREHOUSE A     WAREHOUSE B     WAREHOUSE C
     │               │              SERVICE             │               │               │
     │ 1. Check Stock│               │                 │               │               │
     │   for Product │               │                 │               │               │
     │──────────────▶│               │                 │               │               │
     │               │               │                 │               │               │
     │               │ 2. Aggregate Stock Query        │               │               │
     │               │──────────────▶│                 │               │               │
     │               │               │                 │               │               │
     │               │               │ 3. Query All Warehouses         │               │
     │               │               │────────────────▶│               │               │
     │               │               │                 │               │               │
     │               │               │────────────────────────────────▶│               │
     │               │               │                 │               │               │
     │               │               │───────────────────────────────────────────────▶│
     │               │               │                 │               │               │
     │               │               │ 4. Stock Levels │               │               │
     │               │               │◀────────────────│               │               │
     │               │               │                 │               │               │
     │               │               │◀────────────────────────────────│               │
     │               │               │                 │               │               │
     │               │               │◀───────────────────────────────────────────────│
     │               │               │                 │               │               │
     │               │               │ 5. Calculate    │               │               │
     │               │               │    Availability │               │               │
     │               │               │                 │               │               │
     │               │ 6. Stock      │                 │               │               │
     │               │    Summary    │                 │               │               │
     │               │◀──────────────│                 │               │               │
     │               │               │                 │               │               │
     │ 7. Display    │               │                 │               │               │
     │    Stock Info │               │                 │               │               │
     │◀──────────────│               │                 │               │               │
     │               │               │                 │               │               │
```

## 7. Marketplace Integration Interactions

### 7.1 Rokomari Order Pull

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ROKOMARI ORDER SYNCHRONIZATION                                    │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   SCHEDULER    ROKOMARI     INTEGRATION        ODOO SALES       INVENTORY      NOTIFICATION
   (CRON)        API         SERVICE              │                │              SERVICE
     │            │            │                 │                │               │
     │ 1. Trigger │            │                 │                │               │
     │   Sync     │            │                 │                │               │
     │───────────▶│            │                 │                │               │
     │            │            │                 │                │               │
     │            │ 2. Fetch Orders              │                │               │
     │            │───────────▶│                 │                │               │
     │            │            │                 │                │               │
     │            │ 3. Orders JSON               │                │               │
     │            │◀───────────│                 │                │               │
     │            │            │                 │                │               │
     │            │            │ 4. Transform & Validate          │               │
     │            │            │                 │                │               │
     │            │            │ 5. Create Order │                │               │
     │            │            │────────────────▶│                │               │
     │            │            │                 │                │               │
     │            │            │                 │ 6. Check Stock │               │
     │            │            │                 │───────────────▶│               │
     │            │            │                 │                │               │
     │            │            │                 │ 7. Stock OK    │               │
     │            │            │                 │◀───────────────│               │
     │            │            │                 │                │               │
     │            │            │                 │ 8. Confirm Order              │
     │            │            │◀────────────────│                │               │
     │            │            │                 │                │               │
     │            │            │ 9. Acknowledge  │                │               │
     │            │◀───────────│                 │                │               │
     │            │            │                 │                │               │
     │            │            │                 │ 10. Notify New │               │
     │            │            │                 │     Order      │               │
     │            │            │                 │──────────────────────────────▶│
     │            │            │                 │                │               │
```

## 8. Error Handling and Recovery

### 8.1 Payment Failure Recovery

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PAYMENT FAILURE RECOVERY                                          │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

   CLIENT          NEXT.JS           ODOO          PAYMENT GATEWAY    RETRY QUEUE
     │               │                 │                 │                │
     │ 1. Payment    │                 │                 │                │
     │   Request     │                 │                 │                │
     │──────────────▶│                 │                 │                │
     │               │                 │                 │                │
     │               │ 2. Process Payment                │                │
     │               │────────────────▶│                 │                │
     │               │                 │                 │                │
     │               │                 │ 3. Gateway Error│                │
     │               │                 │◀────────────────│                │
     │               │                 │                 │                │
     │               │ 4. Error: Retry │                 │                │
     │               │◀────────────────│                 │                │
     │               │                 │                 │                │
     │ 5. Retry Count│                 │                 │                │
     │   Exceeded?   │                 │                 │                │
     │◀──────────────│                 │                 │                │
     │               │                 │                 │                │
     │ 6. Offer      │                 │                 │                │
     │   Alternative │                 │                 │                │
     │   Payment     │                 │                 │                │
     │◀──────────────│                 │                 │                │
     │               │                 │                 │                │
     │               │ 7. Queue for    │                 │                │
     │               │    Manual Review                 │                │
     │               │────────────────────────────────────────────────────▶│
     │               │                 │                 │                │
     │               │                 │ 8. Release      │                │
     │               │                 │    Inventory    │                │
     │               │                 │                 │                │
```

## 9. Appendix

### 9.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of Component Interaction Diagrams*
