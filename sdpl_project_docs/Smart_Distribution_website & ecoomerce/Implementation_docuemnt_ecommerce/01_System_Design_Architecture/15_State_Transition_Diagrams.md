# State Transition Diagrams

**Document ID:** SD-015  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

## 1. Order State Machine

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           ORDER STATE MACHINE                                               │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────┐
                              │                     │
                    ┌────────►│      CREATED        │◄────────┐
                    │         │                     │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
         [Timeout]  │        [Checkout   │                    │  [Create Order]
                    │         Complete]  │                    │
                    │                    ▼                    │
              ┌─────┴─────┐       ┌─────────────────────┐    │
              │  EXPIRED  │       │   PENDING_PAYMENT   │    │
              │           │       │                     │    │
              └───────────┘       └──────────┬──────────┘    │
                                             │               │
                              [Payment       │               │
                               Complete]     │               │
                                             ▼               │
                              ┌─────────────────────┐        │
                     ┌───────►│  PAYMENT_CONFIRMED  │        │
                     │        │                     │        │
                     │        └──────────┬──────────┘        │
                     │                   │                   │
          [Stock     │      [Stock OK,   │                   │
           Issue]    │       Reserve]    │                   │
                     │                   ▼                   │
                     │      ┌─────────────────────┐          │
                     │      │     PROCESSING      │          │
                     │      │  (Stock Reserved)   │          │
                     │      └──────────┬──────────┘          │
                     │                 │                     │
                     │    [Packing     │                     │
                     │     Complete]   │                     │
                     │                 ▼                     │
                     │      ┌─────────────────────┐          │
                     │      │       PACKED        │          │
                     └──────│  (Ready to Ship)    │          │
                            └──────────┬──────────┘          │
                                       │                     │
                           [Courier    │                     │
                            Assigned]  │                     │
                                       ▼                     │
                            ┌─────────────────────┐          │
                   ┌───────►│      SHIPPED        │          │
                   │        │ (In Transit)        │          │
                   │        └──────────┬──────────┘          │
                   │                   │                     │
        [Delivery  │      [Delivered   │                     │
         Failed]   │       Confirmed]  │                     │
                   │                   ▼                     │
                   │      ┌─────────────────────┐            │
                   │      │     DELIVERED       │            │
                   └──────│                     │            │
                          └──────────┬──────────┘            │
                                     │                       │
                         [Complete   │                       │
                          Order]     │                       │
                                     ▼                       │
                          ┌─────────────────────┐            │
                          │     COMPLETED       │            │
                          │                     │            │
                          └─────────────────────┘            │
                                                             │
                          ┌─────────────────────┐            │
                          │     CANCELLED       │◄───────────┘
                          │                     │  [Cancel]
                          └─────────────────────┘
```

### 1.1 Order State Transitions Table

| Current State | Event | Next State | Action |
|---------------|-------|------------|--------|
| CREATED | checkout_complete | PENDING_PAYMENT | Create payment request |
| CREATED | timeout | EXPIRED | Release cart reservation |
| PENDING_PAYMENT | payment_complete | PAYMENT_CONFIRMED | Confirm payment |
| PENDING_PAYMENT | payment_fail | PENDING_PAYMENT | Retry payment |
| PENDING_PAYMENT | timeout | CANCELLED | Cancel order |
| PAYMENT_CONFIRMED | stock_ok | PROCESSING | Reserve inventory |
| PAYMENT_CONFIRMED | stock_issue | PAYMENT_CONFIRMED | Notify customer |
| PROCESSING | packing_complete | PACKED | Create delivery |
| PACKED | courier_assigned | SHIPPED | Send tracking info |
| SHIPPED | delivered_confirmed | DELIVERED | Update inventory |
| SHIPPED | delivery_failed | SHIPPED | Retry delivery |
| DELIVERED | complete_order | COMPLETED | Close order |
| Any (except COMPLETED) | cancel | CANCELLED | Refund if paid |

## 2. Payment State Machine

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           PAYMENT STATE MACHINE                                             │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────┐
                              │                     │
                    ┌────────►│       PENDING       │◄────────┐
                    │         │                     │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
           [Gateway │        [Process    │                    │  [Initiate
            Error]  │         Payment]   │                    │   Payment]
                    │                    ▼                    │
                    │         ┌─────────────────────┐         │
                    │         │     PROCESSING      │         │
                    │         │ (Gateway Request)   │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
                    │       [Gateway     │                    │
                    │        Response]   │                    │
                    │          /         │                    │
                    │         /          │                    │
                    │        /           │                    │
           ┌────────┴───────┐  ┌─────────┴────────┐  ┌───────┴────────┐
           │                │  │                  │  │                │
           ▼                │  ▼                  │  ▼                │
  ┌─────────────────┐       │ ┌─────────────────┐ │ ┌─────────────────┐
  │     FAILED      │       │ │   AUTHORIZED    │ │ │  CANCELLED      │
  │                 │       │ │                 │ │ │                 │
  │ (Retry Possible)│       │ │ (Hold Placed)   │ │ │ (By Customer)   │
  └────────┬────────┘       │ └────────┬────────┘ │ └─────────────────┘
           │                │          │          │
           │ [Retry]        │ [Capture]│          │
           │                │          │          │
           └────────────────┘          ▼          │
                             ┌─────────────────────┐
                             │     COMPLETED       │
                             │  (Payment Settled)  │
                             └──────────┬──────────┘
                                        │
                                        │ [Refund Request]
                                        ▼
                             ┌─────────────────────┐
                             │      REFUNDED       │
                             │                     │
                             │ (Partial or Full)   │
                             └─────────────────────┘
```

## 3. Inventory Reservation State Machine

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           INVENTORY RESERVATION STATE MACHINE                               │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────┐
                              │                     │
                              │     AVAILABLE       │
                              │                     │
                              └──────────┬──────────┘
                                         │
                          [Create Reservation]
                                         │
                                         ▼
                              ┌─────────────────────┐
                              │                     │
                              │     RESERVED        │
                              │                     │
                              └──────────┬──────────┘
                                         │
                    ┌────────────────────┼────────────────────┐
                    │                    │                    │
          [Confirm  │         [Cancel    │          [Expire   │
           Order]   │          Order]    │           Timeout] │
                    │                    │                    │
                    ▼                    ▼                    ▼
          ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
          │   COMMITTED     │  │    RELEASED     │  │    EXPIRED      │
          │                 │  │                 │  │                 │
          │ (Stock Deducted)│  │ (Back to Avail) │  │ (Back to Avail) │
          └────────┬────────┘  └─────────────────┘  └─────────────────┘
                   │
         [Return/  │
          Restock] │
                   ▼
          ┌─────────────────┐
          │    RESTOCKED    │
          │                 │
          │ (Qty Restored)  │
          └─────────────────┘
```

## 4. Shipment State Machine

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           SHIPMENT/DELIVERY STATE MACHINE                                   │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────┐
                              │                     │
                    ┌────────►│     PREPARING       │◄────────┐
                    │         │ (Pick List Created) │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
           [Reject  │        [Items      │                    │  [Create
            Items]  │         Picked]    │                    │   Delivery]
                    │                    │                    │
                    │                    ▼                    │
              ┌─────┴─────┐       ┌─────────────────────┐     │
              │  ON_HOLD  │       │      PICKED         │     │
              │           │       │ (Ready to Pack)     │     │
              └───────────┘       └──────────┬──────────┘     │
                                             │                │
                               [Packed &     │                │
                                Labeled]     │                │
                                             ▼                │
                              ┌─────────────────────┐         │
                              │    READY_TO_SHIP    │         │
                              │                     │         │
                              └──────────┬──────────┘         │
                                         │                    │
                             [Handover   │                    │
                              to Courier]│                    │
                                         ▼                    │
                              ┌─────────────────────┐         │
                     ┌───────►│      IN_TRANSIT     │         │
                     │        │                     │         │
                     │        └──────────┬──────────┘         │
                     │                   │                    │
          [Failed    │      [Out for     │                    │
           Delivery] │       Delivery]    │                    │
                     │                   │                    │
                     │                   ▼                    │
                     │      ┌─────────────────────┐           │
                     │      │   OUT_FOR_DELIVERY  │           │
                     │      │                     │           │
                     │      └──────────┬──────────┘           │
                     │                 │                      │
                     │    [Delivered   │                      │
                     │     Successfully]│                      │
                     │                 ▼                      │
                     │      ┌─────────────────────┐           │
                     └──────│      DELIVERED      │           │
                            │                     │           │
                            └──────────┬──────────┘           │
                                       │                      │
                           [Customer   │                      │
                            Confirms]  │                      │
                                       ▼                      │
                            ┌─────────────────────┐           │
                            │    CONFIRMED        │◄──────────┘
                            │                     │
                            └─────────────────────┘
```

## 5. Shopping Cart State Machine

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                           SHOPPING CART STATE MACHINE                                       │
└─────────────────────────────────────────────────────────────────────────────────────────────┘

                              ┌─────────────────────┐
                              │                     │
                    ┌────────►│       ACTIVE        │◄────────┐
                    │         │                     │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
          [Timeout/ │        [Add Item   │                    │  [Create
           Clear]   │         or Update] │                    │   Cart]
                    │                    │                    │
                    │                    ▼                    │
                    │         ┌─────────────────────┐         │
                    │         │    HAS_ITEMS        │         │
                    │         │                     │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
          [Remove   │        [Checkout   │                    │
           All]     │         Started]   │                    │
                    │                    │                    │
                    │                    ▼                    │
                    │         ┌─────────────────────┐         │
                    │         │    CHECKOUT_INIT    │         │
                    │         │                     │         │
                    │         └──────────┬──────────┘         │
                    │                    │                    │
                    │       [Order       │                    │
                    │        Created]     │                    │
                    │                    │                    │
                    │                    ▼                    │
              ┌─────┴─────┐       ┌─────────────────────┐     │
              │  EXPIRED  │       │   CONVERTED         │     │
              │           │       │   (To Order)        │     │
              └───────────┘       └─────────────────────┘     │
                                                              │
                              ┌─────────────────────┐         │
                              │     ABANDONED       │◄────────┘
                              │                     │  [Timeout]
                              └─────────────────────┘
```

## 6. Appendix

### 6.1 State Transition Events Summary

| Entity | States | Events |
|--------|--------|--------|
| Order | 10 | 15+ |
| Payment | 7 | 10+ |
| Inventory Reservation | 5 | 6 |
| Shipment | 8 | 10+ |
| Shopping Cart | 5 | 8 |

### 6.2 Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Implementation Team | Initial document |

---
*End of State Transition Diagrams*
