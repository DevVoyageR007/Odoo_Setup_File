# Checkout Flow Specification

**Document ID:** FE-033  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Checkout Overview

### 1.1 Purpose

Guide users through the purchase completion process with minimal friction.

### 1.2 Page URL

`/checkout`

### 1.3 Access Control

- Requires authentication (redirect to login with callback)
- Requires items in cart (redirect to cart if empty)

---

## 2. Checkout Steps

### 2.1 Step Flow

```
┌─────────────────────────────────────────────────────────────┐
│  Step 1        Step 2         Step 3                        │
│  ●──────○──────○                                              │
│  Shipping      Payment       Review                         │
│  (Current)     (Next)        (Next)                         │
└─────────────────────────────────────────────────────────────┘
```

| Step | Content | Validation |
|------|---------|------------|
| 1 | Shipping Information | Name, Phone, Address |
| 2 | Payment Method | Payment selection |
| 3 | Review & Confirm | Order summary, terms |

---

## 3. Step 1: Shipping Information

### 3.1 Form Fields

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| Full Name | Text | Yes | 3-100 chars |
| Phone | Tel | Yes | Bangladesh format |
| Email | Email | Yes | Valid email |
| Address Line 1 | Text | Yes | 10-200 chars |
| Address Line 2 | Text | No | - |
| City | Select | Yes | Dropdown |
| Post Code | Text | Yes | 4 digits |
| Delivery Notes | Textarea | No | Optional |

### 3.2 Bangladesh Address Format

```typescript
const BANGLADESH_CITIES = [
  'Dhaka',
  'Chattogram',
  'Khulna',
  'Rajshahi',
  'Barisal',
  'Sylhet',
  'Rangpur',
  'Mymensingh',
];

const PHONE_REGEX = /^(\+88)?01[3-9]\d{8}$/;
```

---

## 4. Step 2: Payment Method

### 4.1 Payment Options

| Method | Icon | Description |
|--------|------|-------------|
| Cash on Delivery | 💵 | Pay when receiving |
| bKash | 📱 | Mobile banking |
| Nagad | 📱 | Mobile banking |
| Credit/Debit Card | 💳 | Visa, Mastercard |

### 4.2 Payment Component

```tsx
interface PaymentMethodProps {
  selected: PaymentMethod;
  onSelect: (method: PaymentMethod) => void;
}

type PaymentMethod = 'cod' | 'bkash' | 'nagad' | 'card';
```

---

## 5. Step 3: Review & Confirm

### 5.1 Order Summary

```
┌────────────────────────────────────────┐
│  ORDER SUMMARY                         │
│  ───────────────────────────────────── │
│  Shipping Address:                     │
│  Maruf Rahman                          │
│  123 Gulshan Avenue                    │
│  Dhaka 1212                            │
│  Phone: 01712345678                    │
│  ───────────────────────────────────── │
│  Payment Method: Cash on Delivery      │
│  ───────────────────────────────────── │
│  Items:                                │
│  2x Product Name 1           ৳1,998   │
│  1x Product Name 2             ৳699   │
│  ───────────────────────────────────── │
│  Subtotal                    ৳2,697   │
│  Shipping                      ৳60   │
│  ───────────────────────────────────── │
│  TOTAL                       ৳2,757   │
└────────────────────────────────────────┘
```

### 5.2 Confirmation Actions

- Terms & Conditions checkbox (required)
- Place Order button
- Back to edit buttons for each section

---

## 6. Post-Checkout

### 6.1 Success Flow

1. Show order confirmation page
2. Display order number
3. Send confirmation email/SMS
4. Clear cart
5. Show tracking info

### 6.2 Error Handling

| Error | Action |
|-------|--------|
| Payment failed | Return to payment step with error |
| Stock unavailable | Show which items, offer alternatives |
| Session expired | Redirect to login, preserve cart |

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial checkout spec |
