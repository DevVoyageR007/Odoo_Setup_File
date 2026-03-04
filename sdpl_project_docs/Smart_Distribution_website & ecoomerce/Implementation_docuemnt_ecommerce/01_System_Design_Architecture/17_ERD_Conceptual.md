# ERD Conceptual

**Document ID:** SD-017  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Conceptual Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           CONCEPTUAL ERD                                                    │
│                    Smart Distribution E-Commerce Platform                                   │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                             │
│   ┌──────────────┐                                                                          │
│   │   CUSTOMER   │◄─────────────────────────────────────────────────────────────────────┐  │
│   │              │                                                                      │  │
│   │ - CustomerID │                                                                      │  │
│   │ - Name       │                                                                      │  │
│   │ - Email      │                                                                      │  │
│   │ - Phone      │                                                                      │  │
│   └──────┬───────┘                                                                      │  │
│          │                                                                              │  │
│          │ 1                                                                            │  │
│          │                                                                              │  │
│          │ *                                                                            │  │
│          ▼                                                                              │  │
│   ┌──────────────┐         ┌──────────────┐         ┌──────────────┐                   │  │
│   │    ORDER     │         │    CART      │         │   ADDRESS    │                   │  │
│   │              │         │              │         │              │                   │  │
│   │ - OrderID    │         │ - CartID     │         │ - AddressID  │                   │  │
│   │ - OrderDate  │         │ - CreatedAt  │         │ - Type       │                   │  │
│   │ - Status     │         │ - ExpiresAt  │         │ - Street     │                   │  │
│   │ - Total      │         │              │         │ - City       │                   │  │
│   └──────┬───────┘         └──────┬───────┘         └──────────────┘                   │  │
│          │                        │                                                     │  │
│          │ 1                      │ 1                                                   │  │
│          │                        │                                                     │  │
│          │ *                      │ *                                                   │  │
│          ▼                        ▼                                                     │  │
│   ┌──────────────┐         ┌──────────────┐                                            │  │
│   │  ORDER LINE  │         │  CART ITEM   │                                            │  │
│   │              │         │              │                                            │  │
│   │ - LineID     │         │ - ItemID     │                                            │  │
│   │ - Quantity   │         │ - Quantity   │                                            │  │
│   │ - Price      │         │              │                                            │  │
│   └──────┬───────┘         └──────┬───────┘                                            │  │
│          │                        │                                                     │  │
│          │ *                      │ *                                                   │  │
│          │                        │                                                     │  │
│          │ *                      │ *                                                   │  │
│          ▼                        ▼                                                     │  │
│   ┌──────────────────────────────────────────────────────────────┐                     │  │
│   │                          PRODUCT                             │                     │  │
│   │                                                              │                     │  │
│   │  - ProductID    - Name        - Price       - Stock          │                     │  │
│   │  - SKU          - Description - Cost        - Weight         │                     │  │
│   │  - Barcode      - Images      - Category    - Attributes     │                     │  │
│   │                                                              │                     │  │
│   └───────────────────────┬──────────────────────────────────────┘                     │  │
│                           │                                                             │  │
│                           │ *                                                           │  │
│                           │                                                             │  │
│                           │ 1                                                           │  │
│                           ▼                                                             │  │
│   ┌──────────────────────────────────────────────────────────────┐                     │  │
│   │                          CATEGORY                            │                     │  │
│   │                                                              │                     │  │
│   │  - CategoryID   - Name        - ParentID    - Path          │                     │  │
│   └──────────────────────────────────────────────────────────────┘                     │  │
│                                                                                         │  │
│   ┌────────────────────────────────────────────────────────────────────────────────┐   │  │
│   │                              PAYMENT                                            │   │  │
│   │                                                                                 │   │  │
│   │  - PaymentID    - OrderID     - Amount      - Method      - Status            │   │  │
│   │  - TransactionID- Gateway     - PaidAt      - Refunded    - RefundAmount      │   │  │
│   └────────────────────────────────────────────────────────────────────────────────┘   │  │
│                                          ▲                                              │  │
│                                          │                                              │  │
│                                          │ 1                                             │  │
│                                          │                                              │  │
│                                          │ 1                                             │  │
│   ┌────────────────────────────────────────────────────────────────────────────────┐   │  │
│   │                              SHIPMENT                                           │   │  │
│   │                                                                                 │   │  │
│   │  - ShipmentID   - OrderID     - Courier     - TrackingNo  - Status            │   │  │
│   │  - Weight       - Cost        - ShippedAt   - DeliveredAt - Notes             │   │  │
│   └────────────────────────────────────────────────────────────────────────────────┘   │  │
│                                                                                         │  │
│   ┌────────────────────────────────────────────────────────────────────────────────┐   │  │
│   │                           INVENTORY                                             │   │  │
│   │                                                                                 │   │  │
│   │  - ProductID    - WarehouseID - LocationID  - Quantity    - Reserved          │   │  │
│   │  - Available    - LotNo       - ExpiryDate  - LastUpdated                     │   │  │
│   └────────────────────────────────────────────────────────────────────────────────┘   │  │
│                                          ▲                                              │  │
│                                          │                                              │  │
│                                          │ *                                             │  │
│                                          │                                              │  │
│                                          │ 1                                             │  │
│   ┌────────────────────────────────────────────────────────────────────────────────┐   │  │
│   │                            WAREHOUSE                                            │   │  │
│   │                                                                                 │   │  │
│   │  - WarehouseID  - Name        - Code        - Address     - IsActive          │   │  │
│   └────────────────────────────────────────────────────────────────────────────────┘   │  │
│                                                                                         │  │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

## 2. Entity Definitions

### 2.1 Core Entities

| Entity | Description | Key Attributes |
|--------|-------------|----------------|
| CUSTOMER | Person or organization who purchases products | CustomerID, Name, Email, Phone, Type |
| PRODUCT | Item available for sale | ProductID, SKU, Name, Price, Stock |
| CATEGORY | Product classification hierarchy | CategoryID, Name, ParentID |
| ORDER | Customer purchase transaction | OrderID, Date, Status, Total |
| CART | Temporary holding for intended purchases | CartID, CreatedAt, ExpiresAt |
| PAYMENT | Financial transaction record | PaymentID, Amount, Method, Status |
| SHIPMENT | Product delivery arrangement | ShipmentID, Courier, TrackingNo |
| INVENTORY | Stock level tracking | ProductID, WarehouseID, Quantity |
| WAREHOUSE | Storage location for inventory | WarehouseID, Name, Location |

### 2.2 Relationship Cardinality

| Relationship | From | To | Cardinality | Description |
|--------------|------|-----|-------------|-------------|
| Places | CUSTOMER | ORDER | 1:N | A customer can place many orders |
| Contains | ORDER | ORDER LINE | 1:N | An order has multiple line items |
| References | ORDER LINE | PRODUCT | N:1 | Each line references one product |
| Owns | CUSTOMER | CART | 1:1 | A customer has one active cart |
| Holds | CART | CART ITEM | 1:N | A cart contains multiple items |
| Includes | CART ITEM | PRODUCT | N:1 | Each item references one product |
| Categorizes | PRODUCT | CATEGORY | N:1 | Each product belongs to one category |
| Has Parent | CATEGORY | CATEGORY | 1:N | Categories can have subcategories |
| Pays For | PAYMENT | ORDER | 1:1 | Each payment is for one order |
| Delivers | SHIPMENT | ORDER | 1:1 | Each shipment is for one order |
| Tracks | INVENTORY | PRODUCT | N:1 | Inventory tracks multiple products |
| Stores At | INVENTORY | WAREHOUSE | N:1 | Inventory is stored at warehouses |
| Resides At | CUSTOMER | ADDRESS | 1:N | A customer can have multiple addresses |

## 3. Business Rules

### 3.1 Order Management Rules

1. An order must have at least one order line
2. Order total must equal sum of line totals plus shipping
3. Order status progression: Pending → Confirmed → Processing → Shipped → Delivered
4. Cancelled orders cannot be modified
5. Payments must be completed before shipping

### 3.2 Inventory Rules

1. Available quantity = Physical quantity - Reserved quantity
2. Orders can only be confirmed if sufficient stock available
3. Stock is reserved when order is confirmed
4. Stock is deducted when order is shipped
5. Expired products cannot be sold

### 3.3 Payment Rules

1. Each order must have at least one payment
2. Payment amount must equal or exceed order total
3. Refunds cannot exceed original payment amount
4. Failed payments can be retried
5. Successful payments cannot be modified

## 4. Appendix

### 4.1 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of ERD Conceptual*
