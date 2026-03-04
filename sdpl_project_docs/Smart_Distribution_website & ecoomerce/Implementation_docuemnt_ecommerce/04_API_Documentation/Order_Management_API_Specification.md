# Order Management API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Module:** sd_ecommerce_website / sd_marketplace_integration

---

## Table of Contents

1. [Overview](#overview)
2. [Customer Order Endpoints](#customer-order-endpoints)
3. [Admin Order Endpoints](#admin-order-endpoints)
4. [Order Status Management](#order-status-management)
5. [Order Tracking](#order-tracking)
6. [Returns and Refunds](#returns-and-refunds)
7. [Marketplace Order Integration](#marketplace-order-integration)
8. [Data Models](#data-models)
9. [Code Examples](#code-examples)

---

## Overview

The Order Management API handles all aspects of order processing for the Smart Distribution E-Commerce platform, including D2C website orders and orders from integrated marketplaces (Rokomari, Foodpanda, Othoba, Chaldal).

### Key Features

- Multi-channel order aggregation
- Real-time inventory validation
- Automated order routing
- Duplicate order detection
- Status synchronization with marketplaces
- Return and refund management

### Order Number Format

| Channel | Format | Example |
|---------|--------|---------|
| D2C Website | `SD-{YYYYMMDD}-{XXXX}` | `SD-20260208-0001` |
| Rokomari | `RK-{YYYYMMDD}-{XXXX}` | `RK-20260208-0001` |
| Foodpanda | `FP-{YYYYMMDD}-{XXXX}` | `FP-20260208-0001` |
| Othoba | `OT-{YYYYMMDD}-{XXXX}` | `OT-20260208-0001` |
| Chaldal | `CH-{YYYYMMDD}-{XXXX}` | `CH-20260208-0001` |

---

## Customer Order Endpoints

### Create Order

**Endpoint:** `POST /orders`

**Authentication:** Required (Customer)

**Description:** Create a new order from the shopping cart.

**Request Body:**
```json
{
  "items": [
    {
      "product_id": 456,
      "variant_id": null,
      "quantity": 2,
      "unit_price": 850.00
    }
  ],
  "shipping_address": {
    "name": "Sarah Khan",
    "phone": "+8801712345678",
    "address_line_1": "House 25, Road 12",
    "address_line_2": "Gulshan 1",
    "city": "Dhaka",
    "state": "Dhaka",
    "postal_code": "1212",
    "country": "Bangladesh",
    "instructions": "Call before delivery"
  },
  "billing_address": {
    "name": "Sarah Khan",
    "phone": "+8801712345678",
    "address_line_1": "House 25, Road 12",
    "city": "Dhaka",
    "postal_code": "1212",
    "country": "Bangladesh"
  },
  "payment_method": "bkash",
  "coupon_code": "WELCOME10",
  "notes": "Please gift wrap",
  "metadata": {
    "source": "mobile_app",
    "campaign": "winter_sale"
  }
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "id": "SD-20260208-0001",
    "order_number": "SD-20260208-0001",
    "status": "pending_payment",
    "payment_status": "pending",
    "customer": {
      "id": 123,
      "name": "Sarah Khan",
      "email": "sarah@example.com",
      "phone": "+8801712345678"
    },
    "items": [
      {
        "id": 1,
        "product": {
          "id": 456,
          "name": "Nannys Baby Diapers Size 4",
          "sku": "NAN-DBL-S4-50",
          "image": "..."
        },
        "quantity": 2,
        "unit_price": 850.00,
        "total_price": 1700.00
      }
    ],
    "totals": {
      "subtotal": 1700.00,
      "shipping": 60.00,
      "discount": 170.00,
      "tax": 244.50,
      "total": 1834.50,
      "currency": "BDT"
    },
    "shipping_address": {...},
    "billing_address": {...},
    "payment": {
      "method": "bkash",
      "status": "pending",
      "amount": 1834.50
    },
    "coupon": {
      "code": "WELCOME10",
      "discount": 170.00,
      "type": "percentage"
    },
    "estimated_delivery": "2026-02-10",
    "created_at": "2026-02-08T12:30:00+06:00",
    "payment_url": "https://payment.smartdistributionbd.com/pay/abc123"
  },
  "meta": {
    "request_id": "req_order_001",
    "timestamp": "2026-02-08T12:30:00+06:00"
  }
}
```

### List Customer Orders

**Endpoint:** `GET /orders`

**Authentication:** Required (Customer)

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `status` | string | Filter by status |
| `page` | integer | Page number |
| `per_page` | integer | Items per page |
| `from_date` | date | Orders from date |
| `to_date` | date | Orders to date |

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": "SD-20260208-0001",
      "order_number": "SD-20260208-0001",
      "status": "confirmed",
      "payment_status": "paid",
      "total": 1834.50,
      "currency": "BDT",
      "item_count": 2,
      "created_at": "2026-02-08T12:30:00+06:00"
    }
  ],
  "pagination": {...}
}
```

### Get Order Details

**Endpoint:** `GET /orders/{id}`

**Authentication:** Required (Customer - own orders only)

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "SD-20260208-0001",
    "order_number": "SD-20260208-0001",
    "channel": "d2c",
    "status": "confirmed",
    "status_history": [
      {
        "status": "pending",
        "timestamp": "2026-02-08T12:30:00+06:00",
        "note": "Order created"
      },
      {
        "status": "pending_payment",
        "timestamp": "2026-02-08T12:31:00+06:00",
        "note": "Awaiting payment"
      },
      {
        "status": "confirmed",
        "timestamp": "2026-02-08T12:35:00+06:00",
        "note": "Payment received"
      }
    ],
    "customer": {...},
    "items": [...],
    "totals": {...},
    "shipping_address": {...},
    "billing_address": {...},
    "payment": {
      "method": "bkash",
      "status": "paid",
      "transaction_id": "BKASH123456",
      "paid_at": "2026-02-08T12:35:00+06:00",
      "amount": 1834.50
    },
    "shipping": {
      "carrier": "pathao",
      "tracking_number": "PATHAO123456",
      "status": "in_transit",
      "estimated_delivery": "2026-02-10",
      "cost": 60.00
    },
    "timeline": [
      {
        "status": "order_placed",
        "title": "Order Placed",
        "description": "Your order has been received",
        "timestamp": "2026-02-08T12:30:00+06:00",
        "completed": true
      },
      {
        "status": "payment_confirmed",
        "title": "Payment Confirmed",
        "description": "Payment received via bKash",
        "timestamp": "2026-02-08T12:35:00+06:00",
        "completed": true
      },
      {
        "status": "processing",
        "title": "Processing",
        "description": "Your order is being prepared",
        "timestamp": null,
        "completed": false
      }
    ],
    "created_at": "2026-02-08T12:30:00+06:00",
    "updated_at": "2026-02-08T12:35:00+06:00"
  }
}
```

### Cancel Order

**Endpoint:** `POST /orders/{id}/cancel`

**Authentication:** Required (Customer - own orders only)

**Description:** Cancel an order (only allowed before shipping).

**Request Body:**
```json
{
  "reason": "changed_mind",
  "comment": "Found better price elsewhere"
}
```

**Cancellation Reasons:**
- `changed_mind` - Changed mind
- `wrong_item` - Ordered wrong item
- `duplicate` - Duplicate order
- `delivery_time` - Delivery time too long
- `other` - Other reason

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "SD-20260208-0001",
    "status": "cancelled",
    "cancelled_at": "2026-02-08T13:00:00+06:00",
    "refund": {
      "amount": 1834.50,
      "method": "bkash",
      "status": "processing",
      "estimated_time": "3-5 business days"
    }
  }
}
```

### Reorder

**Endpoint:** `POST /orders/{id}/reorder`

**Authentication:** Required (Customer)

**Description:** Create a new order based on a previous order.

---

## Admin Order Endpoints

### List All Orders

**Endpoint:** `GET /admin/orders`

**Authentication:** Required (Admin)

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `channel` | string | Filter by channel (d2c, rokomari, foodpanda, etc.) |
| `status` | string | Filter by status |
| `payment_status` | string | Filter by payment status |
| `date_from` | date | Start date |
| `date_to` | date | End date |
| `customer_id` | integer | Filter by customer |
| `search` | string | Search by order number |

**Response:** Same as customer list with additional admin fields.

### Get Order (Admin)

**Endpoint:** `GET /admin/orders/{id}`

**Authentication:** Required (Admin)

**Response:** Extended order details with admin notes and internal status.

### Update Order Status

**Endpoint:** `PUT /admin/orders/{id}/status`

**Authentication:** Required (Admin)

**Request Body:**
```json
{
  "status": "processing",
  "note": "Payment verified, preparing for shipment",
  "notify_customer": true
}
```

### Process Order

**Endpoint:** `POST /admin/orders/{id}/process`

**Description:** Mark order as being processed (pick/pack).

### Ship Order

**Endpoint:** `POST /admin/orders/{id}/ship`

**Request Body:**
```json
{
  "carrier": "pathao",
  "tracking_number": "PATHAO789012",
  "notify_customer": true
}
```

### Deliver Order

**Endpoint:** `POST /admin/orders/{id}/deliver`

**Request Body:**
```json
{
  "delivered_at": "2026-02-10T14:30:00+06:00",
  "signed_by": "Sarah Khan",
  "pod_image": "https://..."
}
```

### Import External Order

**Endpoint:** `POST /admin/orders/import`

**Description:** Import order from external marketplace.

**Request Body:**
```json
{
  "channel": "rokomari",
  "external_order_id": "RK-123456",
  "order_data": {...}
}
```

---

## Order Status Management

### Status Flow

```
┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
│   PENDING    │────>│ PENDING_PAYMENT  │────>│  CONFIRMED   │
│   (Draft)    │     │ (Awaiting Pay)   │     │  (Paid)      │
└──────────────┘     └──────────────────┘     └──────┬───────┘
                                                     │
                          ┌──────────────────────────┼──────────┐
                          │                          │          │
                          ▼                          ▼          ▼
                   ┌──────────────┐         ┌──────────────┐  ┌──────────┐
                   │  CANCELLED   │         │  PROCESSING  │  │ ON_HOLD  │
                   │  (Cancelled) │         │  (Picking)   │  │ (Hold)   │
                   └──────────────┘         └──────┬───────┘  └──────────┘
                                                   │
                                                   ▼
                                            ┌──────────────┐
                                            │   SHIPPED    │
                                            │  (In Transit)│
                                            └──────┬───────┘
                                                   │
                          ┌────────────────────────┼──────────────────┐
                          │                        │                  │
                          ▼                        ▼                  ▼
                   ┌──────────────┐      ┌──────────────┐    ┌──────────┐
                   │  DELIVERED   │      │   RETURNED   │    │ FAILED   │
                   │ (Completed)  │      │  (Returned)  │    │ (Failed) │
                   └──────────────┘      └──────────────┘    └──────────┘
```

### Status Definitions

| Status | Description | Customer Visible |
|--------|-------------|------------------|
| `pending` | Order created, awaiting confirmation | Yes |
| `pending_payment` | Awaiting payment | Yes |
| `confirmed` | Payment received, order confirmed | Yes |
| `processing` | Being prepared for shipment | Yes |
| `on_hold` | Temporarily on hold | Yes |
| `shipped` | Dispatched, in transit | Yes |
| `out_for_delivery` | Out for delivery today | Yes |
| `delivered` | Successfully delivered | Yes |
| `cancelled` | Order cancelled | Yes |
| `returned` | Items returned | Yes |
| `refunded` | Refund processed | Yes |
| `failed` | Delivery failed | Yes |

---

## Order Tracking

### Get Tracking Information

**Endpoint:** `GET /orders/{id}/tracking`

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "order_id": "SD-20260208-0001",
    "tracking_number": "PATHAO789012",
    "carrier": {
      "name": "Pathao Courier",
      "website": "https://pathao.com",
      "phone": "+8809610911000"
    },
    "status": "in_transit",
    "estimated_delivery": "2026-02-10",
    "events": [
      {
        "status": "picked_up",
        "title": "Picked Up",
        "description": "Package picked up from warehouse",
        "location": "Dhaka Warehouse",
        "timestamp": "2026-02-09T09:00:00+06:00"
      },
      {
        "status": "in_transit",
        "title": "In Transit",
        "description": "Package is on its way to delivery hub",
        "location": "Dhaka",
        "timestamp": "2026-02-09T14:00:00+06:00"
      },
      {
        "status": "out_for_delivery",
        "title": "Out for Delivery",
        "description": "Package will be delivered today",
        "location": "Gulshan, Dhaka",
        "timestamp": "2026-02-10T09:00:00+06:00"
      }
    ],
    "tracking_url": "https://pathao.com/track/PATHAO789012"
  }
}
```

### Track by Tracking Number

**Endpoint:** `GET /tracking/{tracking_number}`

**Authentication:** Public

---

## Returns and Refunds

### Initiate Return

**Endpoint:** `POST /orders/{id}/return`

**Authentication:** Required (Customer)

**Request Body:**
```json
{
  "items": [
    {
      "order_item_id": 1,
      "quantity": 1,
      "reason": "defective",
      "description": "Package was damaged"
    }
  ],
  "preferred_resolution": "refund",
  "images": ["https://..."]
}
```

**Return Reasons:**
- `defective` - Product is defective
- `wrong_item` - Received wrong item
- `not_as_described` - Not as described
- `changed_mind` - Changed mind
- `damaged` - Package damaged

**Preferred Resolution:**
- `refund` - Full refund
- `replacement` - Send replacement
- `store_credit` - Store credit

### Get Return Status

**Endpoint:** `GET /orders/{id}/return`

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "return_id": "RET-20260210-001",
    "status": "approved",
    "items": [...],
    "refund": {
      "amount": 850.00,
      "method": "bkash",
      "status": "processing",
      "estimated_completion": "2026-02-15"
    },
    "instructions": "Please drop off at nearest Pathao point"
  }
}
```

### Admin - Process Return

**Endpoint:** `POST /admin/returns/{id}/process`

**Authentication:** Required (Admin)

---

## Marketplace Order Integration

### Order Import Webhook

When a new order is placed on an integrated marketplace:

**Endpoint:** `POST /webhooks/{marketplace}`

**Foodpanda Order Webhook:**
```json
{
  "event": "order.created",
  "marketplace": "foodpanda",
  "order": {
    "external_id": "FP-123456789",
    "customer": {
      "name": "John Doe",
      "phone": "+8801712345678"
    },
    "items": [
      {
        "external_product_id": "FP-PROD-001",
        "name": "Nannys Diapers",
        "quantity": 2,
        "price": 850.00
      }
    ],
    "delivery_address": {...},
    "total": 1834.50,
    "payment_method": "cod",
    "created_at": "2026-02-08T12:30:00+06:00"
  }
}
```

### Order Status Sync

When order status changes, sync back to marketplace:

**Event:** `order.status_updated`

```json
{
  "event": "order.status_updated",
  "order_id": "SD-20260208-0001",
  "external_order_id": "FP-123456789",
  "marketplace": "foodpanda",
  "previous_status": "confirmed",
  "new_status": "shipped",
  "tracking_number": "PATHAO789012",
  "timestamp": "2026-02-09T09:00:00+06:00"
}
```

---

## Data Models

### Order Model

```typescript
interface Order {
  id: string;
  order_number: string;
  channel: 'd2c' | 'rokomari' | 'foodpanda' | 'othoba' | 'chaldal';
  external_order_id?: string;
  status: OrderStatus;
  payment_status: PaymentStatus;
  shipping_status: ShippingStatus;
  customer: Customer;
  items: OrderItem[];
  totals: OrderTotals;
  shipping_address: Address;
  billing_address: Address;
  payment: PaymentInfo;
  shipping: ShippingInfo;
  coupon?: CouponInfo;
  notes: string;
  metadata: Record<string, any>;
  timeline: TimelineEvent[];
  created_at: string;
  updated_at: string;
}

type OrderStatus = 
  | 'pending' 
  | 'pending_payment' 
  | 'confirmed' 
  | 'processing' 
  | 'on_hold'
  | 'shipped' 
  | 'out_for_delivery' 
  | 'delivered' 
  | 'cancelled' 
  | 'returned'
  | 'refunded' 
  | 'failed';

interface OrderItem {
  id: number;
  product: ProductSummary;
  quantity: number;
  unit_price: number;
  total_price: number;
  discount: number;
  tax: number;
}

interface OrderTotals {
  subtotal: number;
  shipping: number;
  discount: number;
  tax: number;
  total: number;
  currency: string;
}

interface PaymentInfo {
  method: 'bkash' | 'nagad' | 'sslcommerz' | 'cod' | 'card';
  status: 'pending' | 'paid' | 'failed' | 'refunded';
  transaction_id?: string;
  amount: number;
  paid_at?: string;
}

interface ShippingInfo {
  carrier: 'pathao' | 'redx' | 'own';
  tracking_number?: string;
  status: ShippingStatus;
  estimated_delivery?: string;
  cost: number;
}

type ShippingStatus = 
  | 'pending' 
  | 'processing' 
  | 'shipped' 
  | 'in_transit' 
  | 'out_for_delivery' 
  | 'delivered' 
  | 'failed';
```

---

## Code Examples

### Python

```python
class OrderAPI:
    def create_order(self, order_data: dict) -> dict:
        response = self.session.post(
            f"{self.base_url}/orders",
            json=order_data
        )
        return response.json()
    
    def get_order(self, order_id: str) -> dict:
        response = self.session.get(
            f"{self.base_url}/orders/{order_id}"
        )
        return response.json()
    
    def cancel_order(self, order_id: str, reason: str) -> dict:
        response = self.session.post(
            f"{self.base_url}/orders/{order_id}/cancel",
            json={"reason": reason}
        )
        return response.json()
    
    def track_order(self, order_id: str) -> dict:
        response = self.session.get(
            f"{self.base_url}/orders/{order_id}/tracking"
        )
        return response.json()
```

### JavaScript

```typescript
class OrderAPI {
  async createOrder(orderData: CreateOrderRequest): Promise<Order> {
    const response = await fetch(`${this.baseUrl}/orders`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(orderData)
    });
    const data = await response.json();
    return data.data;
  }

  async getOrder(orderId: string): Promise<Order> {
    const response = await fetch(`${this.baseUrl}/orders/${orderId}`);
    const data = await response.json();
    return data.data;
  }

  async cancelOrder(orderId: string, reason: string): Promise<void> {
    await fetch(`${this.baseUrl}/orders/${orderId}/cancel`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ reason })
    });
  }
}
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | Feb 8, 2026 | Technical Team | Initial specification |
| 1.0 | Feb 8, 2026 | Technical Team | Complete order management API |

---

## Related Documents

- Product Catalog API Specification
- Payment API Specification
- Shipping API Specification
