# Customer Account Portal Specification

**Document ID:** FE-034  
**Version:** 1.0  
**Date:** February 2026  
**Project:** Smart Distribution E-Commerce Implementation  
**Status:** Draft  

---

## 1. Portal Overview

### 1.1 Purpose

Provide customers with a centralized location to manage their account, orders, addresses, and preferences.

### 1.2 Base URL

`/account`

### 1.3 Access Control

- Requires authentication
- Redirects to login with callback if not authenticated

---

## 2. Portal Structure

### 2.1 Navigation Menu

| Section | URL | Icon | Description |
|---------|-----|------|-------------|
| Dashboard | /account | 🏠 | Overview |
| Orders | /account/orders | 📦 | Order history |
| Addresses | /account/addresses | 🏠 | Shipping addresses |
| Wishlist | /account/wishlist | ♡ | Saved items |
| Profile | /account/profile | 👤 | Personal info |

### 2.2 Layout

```
┌─────────────────────────────────────────────────────────────┐
│  Header                                                      │
├─────────────────────────────────────────────────────────────┤
│  ┌────────────┐  ┌────────────────────────────────────────┐ │
│  │            │  │  Welcome back, Maruf!                  │ │
│  │  Dashboard │  │                                        │ │
│  │  ──────────│  │  ┌────────┬────────┬────────┬────────┐│ │
│  │  Orders    │  │  │ Orders │Wishlist│Addresses│Reviews││ │
│  │  Addresses │  │  │   12   │   5    │   3    │   8   ││ │
│  │  Wishlist  │  │  └────────┴────────┴────────┴────────┘│ │
│  │  Profile   │  │                                        │ │
│  │  Logout    │  │  Recent Orders                         │ │
│  │            │  │  ────────────────────────────────────  │ │
│  │            │  │  #001  ৳2,500  Delivered  [View]      │ │
│  │            │  │  #002  ৳1,200  Shipped    [Track]     │ │
│  │            │  │  #003  ৳3,750  Processing [View]      │ │
│  └────────────┘  └────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. Dashboard

### 3.1 Dashboard Widgets

| Widget | Content | Data Source |
|--------|---------|-------------|
| Stats Cards | Orders, Wishlist, Addresses, Reviews | Aggregated |
| Recent Orders | Last 3 orders | /api/orders?limit=3 |
| Recommended | Personalized products | /api/recommendations |

---

## 4. Orders Section

### 4.1 Order List

```tsx
interface OrderListItem {
  id: string;
  orderNumber: string;
  date: string;
  total: number;
  status: 'pending' | 'processing' | 'shipped' | 'delivered' | 'cancelled';
  itemCount: number;
}
```

### 4.2 Order Status

| Status | Color | Badge |
|--------|-------|-------|
| Pending | Yellow | ⏳ |
| Processing | Blue | 🔄 |
| Shipped | Purple | 🚚 |
| Delivered | Green | ✅ |
| Cancelled | Red | ❌ |

### 4.3 Order Detail

| Section | Content |
|---------|---------|
| Order Info | Number, date, status |
| Items | Product list with quantities |
| Shipping | Address, tracking number |
| Payment | Method, total breakdown |
| Actions | Reorder, Download invoice |

---

## 5. Address Management

### 5.1 Address Form

```tsx
interface Address {
  id: string;
  label: 'Home' | 'Work' | 'Other';
  fullName: string;
  phone: string;
  addressLine1: string;
  addressLine2?: string;
  city: string;
  postCode: string;
  isDefault: boolean;
}
```

### 5.2 Address Actions

- Add new address
- Edit existing
- Set as default
- Delete (with confirmation)

---

## 6. Wishlist

### 6.1 Wishlist Features

- Grid display of saved products
- Add to cart from wishlist
- Move to cart and remove from wishlist
- Share wishlist

### 6.2 Empty State

```
Your wishlist is empty
Start saving items you love! → Browse Products
```

---

**Revision History**
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 2026 | Frontend Team | Initial account portal spec |
