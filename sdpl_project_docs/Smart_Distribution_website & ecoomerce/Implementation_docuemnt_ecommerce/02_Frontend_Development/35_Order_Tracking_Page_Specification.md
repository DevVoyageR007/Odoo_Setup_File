# Order Tracking Page Specification

**Document ID:** FE-035  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Page Overview

### 1.1 Purpose

Allow customers to track their order status without requiring login (public) or view detailed tracking (authenticated).

### 1.2 Page URLs

- `/track-order` - Public tracking form
- `/track-order/{orderId}` - Specific order tracking
- `/account/orders/{orderId}` - Authenticated order detail with tracking

---

## 2. Public Tracking Form

### 2.1 Layout

```
┌─────────────────────────────────────────────────────────────┐
│  Header                                                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│           TRACK YOUR ORDER                                  │
│                                                              │
│  Enter your order number and phone number to track          │
│  your order status.                                         │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Order Number                                       │   │
│  │  [SD-2026-0001                          ]          │   │
│  │                                                     │   │
│  │  Phone Number                                       │   │
│  │  [01712345678                            ]          │   │
│  │                                                     │   │
│  │  [      TRACK ORDER      ]                         │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                              │
│  Need help? Contact us at 01712-345678                      │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Form Validation

| Field | Validation | Error Message |
|-------|------------|---------------|
| Order Number | Format: SD-YYYY-XXXX | "Please enter a valid order number" |
| Phone | Bangladesh mobile format | "Please enter a valid phone number" |

---

## 3. Tracking Results

### 3.1 Order Status Timeline

```
┌─────────────────────────────────────────────────────────────┐
│  Order #SD-2026-0001                                        │
│  Placed on February 8, 2026                                 │
│  ─────────────────────────────────────────────────────────  │
│                                                              │
│  Order Status: SHIPPED                                      │
│                                                              │
│  ●──────●──────●──────○                                    │
│  │      │      │      │                                     │
│  📦     🔄     🚚     ✓                                     │
│  Order  Proces- Ship   Delivered                            │
│  Placed sing   ped                                      │
│  Feb 8  Feb 8  Feb 9   Est. Feb 10                          │
│  2:30PM 4:00PM 9:00AM                                       │
│                                                              │
│  ─────────────────────────────────────────────────────────  │
│  📍 Current Location: Dhaka Distribution Center             │
│                                                              │
│  Expected Delivery: February 10, 2026                       │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 Status Timeline Component

```tsx
interface TrackingEvent {
  status: 'ordered' | 'confirmed' | 'processing' | 'shipped' | 'out_for_delivery' | 'delivered';
  date: string;
  time: string;
  location?: string;
  description: string;
}

interface TrackingResult {
  orderNumber: string;
  orderDate: string;
  currentStatus: string;
  estimatedDelivery?: string;
  events: TrackingEvent[];
  trackingNumber?: string;
  carrier?: string;
}
```

---

## 4. Tracking Status Definitions

| Status | Icon | Description | Customer Action |
|--------|------|-------------|-----------------|
| Ordered | 🛒 | Order placed | Wait for confirmation |
| Confirmed | ✅ | Payment confirmed | - |
| Processing | 🔄 | Being prepared | - |
| Shipped | 🚚 | In transit | Track shipment |
| Out for Delivery | 🛵 | With courier | Be available |
| Delivered | ✓ | Delivered | Confirm receipt |
| Cancelled | ❌ | Order cancelled | Contact support |

---

## 5. Detailed Tracking Information

### 5.1 Tracking Events Table

```
Date        Time    Location              Status
─────────────────────────────────────────────────────
Feb 9       9:00AM  Dhaka                 Shipped
Feb 9       7:30AM  Dhaka                 Processing
Feb 8       4:00PM  Dhaka                 Confirmed
Feb 8       2:30PM  Online                Ordered
```

### 5.2 Delivery Details

| Field | Value Example |
|-------|---------------|
| Shipping Address | Full delivery address |
| Courier | Pathao/RedX/Paperfly |
| Tracking Number | TRK123456789 |
| Estimated Delivery | February 10, 2026 |
| Delivery Method | Standard/Home Delivery |

---

## 6. API Integration

### 6.1 Track Order Request

```typescript
// POST /api/orders/track
interface TrackOrderRequest {
  orderNumber: string;
  phone: string;
}

// Response: TrackingResult
```

### 6.2 Webhook Updates

Real-time status updates via webhook from logistics partner to update order status.

---

## 7. Mobile View

### 7.1 Mobile Layout

- Vertical timeline
- Collapsible event history
- Click-to-call courier
- Share tracking link

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial order tracking spec |
