# Customer Account API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Profile Management](#profile-management)
3. [Address Management](#address-management)
4. [Order History](#order-history)
5. [Wishlist Management](#wishlist-management)
6. [Notification Preferences](#notification-preferences)
7. [Password Management](#password-management)
8. [Social Account Linking](#social-account-linking)
9. [Data Models](#data-models)
10. [Code Examples](#code-examples)

---

## Overview

The Customer Account API manages customer profiles, addresses, preferences, and account-related operations for the Smart Distribution E-Commerce platform.

---

## Profile Management

### Get Profile

**Endpoint:** `GET /account/profile`

**Authentication:** Required

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": 123,
    "name": "Sarah Khan",
    "email": "sarah.khan@example.com",
    "phone": "+8801712345678",
    "avatar": "https://cdn.smartdistributionbd.com/avatars/123.jpg",
    "date_of_birth": "1990-05-15",
    "gender": "female",
    "preferences": {
      "language": "en",
      "currency": "BDT",
      "newsletter_subscribed": true,
      "sms_notifications": true
    },
    "membership": {
      "tier": "gold",
      "points": 2500,
      "joined_at": "2024-01-15T10:00:00+06:00"
    },
    "statistics": {
      "total_orders": 15,
      "total_spent": 25600.00,
      "last_order_at": "2026-02-01T14:30:00+06:00"
    },
    "created_at": "2024-01-15T10:00:00+06:00",
    "updated_at": "2026-02-08T09:00:00+06:00"
  }
}
```

### Update Profile

**Endpoint:** `PUT /account/profile`

**Authentication:** Required

**Request Body:**
```json
{
  "name": "Sarah Khan",
  "phone": "+8801712345678",
  "date_of_birth": "1990-05-15",
  "gender": "female",
  "preferences": {
    "language": "bn",
    "newsletter_subscribed": true
  }
}
```

### Upload Avatar

**Endpoint:** `POST /account/avatar`

**Content-Type:** `multipart/form-data`

**Request:**
```
POST /account/avatar
Content-Type: multipart/form-data

file: [binary image data]
```

---

## Address Management

### List Addresses

**Endpoint:** `GET /account/addresses`

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Home",
      "recipient_name": "Sarah Khan",
      "phone": "+8801712345678",
      "alternative_phone": "+8801912345678",
      "address_line_1": "House 25, Road 12",
      "address_line_2": "Gulshan 1",
      "area": "Gulshan",
      "city": "Dhaka",
      "state": "Dhaka Division",
      "postal_code": "1212",
      "country": "Bangladesh",
      "landmark": "Near Gulshan Circle 1",
      "address_type": "home",
      "is_default": true,
      "delivery_instructions": "Call before delivery",
      "zone": "inside_dhaka"
    }
  ]
}
```

### Add Address

**Endpoint:** `POST /account/addresses`

**Request Body:**
```json
{
  "name": "Office",
  "recipient_name": "Sarah Khan",
  "phone": "+8801712345678",
  "address_line_1": "Suite 502, Concord Tower",
  "address_line_2": "Plot 28, Kemal Ataturk Avenue",
  "area": "Banani",
  "city": "Dhaka",
  "state": "Dhaka Division",
  "postal_code": "1213",
  "country": "Bangladesh",
  "landmark": "Opposite Banani Police Station",
  "address_type": "office",
  "is_default": false,
  "delivery_instructions": "Deliver to reception"
}
```

### Update Address

**Endpoint:** `PUT /account/addresses/{id}`

### Delete Address

**Endpoint:** `DELETE /account/addresses/{id}`

### Set Default Address

**Endpoint:** `POST /account/addresses/{id}/default`

---

## Order History

### Get Orders

**Endpoint:** `GET /account/orders`

**Query Parameters:**
- `page`, `per_page`, `status`, `from_date`, `to_date`

### Get Order Details

**Endpoint:** `GET /account/orders/{id}`

---

## Wishlist Management

### Get Wishlist

**Endpoint:** `GET /account/wishlist`

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": 1,
        "product": {
          "id": 456,
          "name": "Nannys Baby Diapers Size 4",
          "price": 850.00,
          "image": "...",
          "stock_status": "in_stock"
        },
        "added_at": "2026-02-01T10:00:00+06:00",
        "notify_on_sale": true
      }
    ],
    "total_items": 5
  }
}
```

### Add to Wishlist

**Endpoint:** `POST /account/wishlist`

**Request Body:**
```json
{
  "product_id": 456,
  "notify_on_sale": true
}
```

### Remove from Wishlist

**Endpoint:** `DELETE /account/wishlist/{product_id}`

### Move to Cart

**Endpoint:** `POST /account/wishlist/{product_id}/move-to-cart`

---

## Notification Preferences

### Get Preferences

**Endpoint:** `GET /account/notifications`

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "email": {
      "order_updates": true,
      "promotions": true,
      "newsletter": true,
      "product_reviews": false,
      "wishlist_alerts": true
    },
    "sms": {
      "order_updates": true,
      "delivery_updates": true,
      "promotions": false
    },
    "push": {
      "order_updates": true,
      "promotions": true,
      "price_drops": true
    }
  }
}
```

### Update Preferences

**Endpoint:** `PUT /account/notifications`

---

## Password Management

### Change Password

**Endpoint:** `POST /account/password/change`

**Request Body:**
```json
{
  "current_password": "oldpassword123",
  "new_password": "newpassword456",
  "confirm_password": "newpassword456"
}
```

### Password Requirements

- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character (!@#$%^&*)

---

## Social Account Linking

### Link Social Account

**Endpoint:** `POST /account/social/link`

**Request Body:**
```json
{
  "provider": "google",
  "access_token": "google_oauth_token"
}
```

### Unlink Social Account

**Endpoint:** `POST /account/social/unlink`

---

## Data Models

```typescript
interface CustomerProfile {
  id: number;
  name: string;
  email: string;
  phone: string;
  avatar?: string;
  date_of_birth?: string;
  gender?: 'male' | 'female' | 'other';
  preferences: CustomerPreferences;
  membership: MembershipInfo;
  statistics: CustomerStatistics;
  created_at: string;
  updated_at: string;
}

interface Address {
  id: number;
  name: string;
  recipient_name: string;
  phone: string;
  alternative_phone?: string;
  address_line_1: string;
  address_line_2?: string;
  area?: string;
  city: string;
  state: string;
  postal_code: string;
  country: string;
  landmark?: string;
  address_type: 'home' | 'office' | 'other';
  is_default: boolean;
  delivery_instructions?: string;
  zone: 'inside_dhaka' | 'outside_dhaka';
}

interface WishlistItem {
  id: number;
  product: ProductSummary;
  added_at: string;
  notify_on_sale: boolean;
}
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
