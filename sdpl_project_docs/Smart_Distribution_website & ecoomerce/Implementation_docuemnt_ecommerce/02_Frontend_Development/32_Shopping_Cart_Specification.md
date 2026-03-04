# Shopping Cart Specification

**Document ID:** FE-032  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Page Overview

### 1.1 Purpose

Allow users to review, modify, and proceed with their selected items for purchase.

### 1.2 Page URL

`/cart`

---

## 2. Cart Layout

### 2.1 Desktop Layout

```
┌─────────────────────────────────────────────────────────────┐
│  Header                                                      │
├─────────────────────────────────────────────────────────────┤
│  SHOPPING CART                                        3 Items│
│  ─────────────────────────────────────────────────────────  │
│  ┌────────────────────────────────────┐  ┌───────────────┐ │
│  │ Cart Items                         │  │ Order Summary │ │
│  │────────────────────────────────────│  │───────────────│ │
│  │                                    │  │               │ │
│  │  ┌──┬──────────┬───────┬───────┐  │  │ Subtotal      │ │
│  │  │IMG│ Product  │ Qty   │ Price │  │  │ ৳2,697       │ │
│  │  │   │ Name     │ [-1+] │ ৳999 │  │  │               │ │
│  │  │   │ [Remove] │       │       │  │  │ Shipping      │ │
│  │  └──┴──────────┴───────┴───────┘  │  │ ৳60           │ │
│  │                                    │  │               │ │
│  │  [Continue Shopping]              │  │ ───────────── │ │
│  │                                    │  │ Total         │ │
│  │                                    │  │ ৳2,757       │ │
│  │                                    │  │               │ │
│  └────────────────────────────────────┘  │ [Checkout]    │ │
│                                          │               │ │
│                                          │ [♡ Wishlist]  │ │
│                                          └───────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. Cart Item Component

### 3.1 Item Structure

```tsx
interface CartItemProps {
  item: {
    product: Product;
    quantity: number;
  };
  onUpdateQuantity: (quantity: number) => void;
  onRemove: () => void;
  onMoveToWishlist: () => void;
}
```

### 3.2 Item Actions

| Action | Trigger | Behavior |
|--------|---------|----------|
| Increase Qty | Click + | Add one, max stock |
| Decrease Qty | Click - | Remove one, min 1 |
| Update Qty | Type number | Validate range |
| Remove | Click 🗑️ | Remove item, confirm if qty > 1 |
| Save for Later | Click ♡ | Move to wishlist |

---

## 4. Order Summary

### 4.1 Summary Breakdown

| Line | Calculation |
|------|-------------|
| Subtotal | Sum of (price × qty) for all items |
| Shipping | Calculated based on delivery address |
| Discount | Applied coupon discount |
| Total | Subtotal + Shipping - Discount |

### 4.2 Shipping Calculator

```tsx
interface ShippingCalculatorProps {
  items: CartItem[];
  address?: Address;
}

// Bangladesh shipping rates
const SHIPPING_RATES = {
  insideDhaka: 60,
  outsideDhaka: 120,
  freeThreshold: 1000,
};
```

---

## 5. State Management

### 5.1 Cart Store

```typescript
interface CartState {
  items: CartItem[];
  isLoading: boolean;
  
  // Actions
  addItem: (product: Product, quantity?: number) => void;
  updateQuantity: (productId: string, quantity: number) => void;
  removeItem: (productId: string) => void;
  clearCart: () => void;
  
  // Selectors
  getSubtotal: () => number;
  getTotal: () => number;
  getItemCount: () => number;
}
```

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial cart spec |
