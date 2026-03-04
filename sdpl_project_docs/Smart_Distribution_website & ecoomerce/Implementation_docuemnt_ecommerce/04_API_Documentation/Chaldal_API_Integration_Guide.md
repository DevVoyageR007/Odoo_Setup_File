# Chaldal API Integration Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Authentication](#authentication)
4. [API Endpoints](#api-endpoints)
5. [Vendor Order Integration](#vendor-order-integration)
6. [Inventory Sync](#inventory-sync)
7. [Error Handling](#error-handling)

---

## Overview

Chaldal.com integration enables vendor order management and inventory synchronization with the Chaldal marketplace.

---

## Prerequisites

### Requirements

- Chaldal vendor account
- API credentials
- Product mapping completed

### Configuration

```json
{
  "api_key": "ch_api_xxx",
  "vendor_id": "ch_vendor_xxx",
  "base_url": "https://api.chaldal.com/v1"
}
```

---

## Authentication

### API Key Header

```
Authorization: Bearer your_api_key
Content-Type: application/json
```

---

## API Endpoints

### Vendor Orders

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/vendor/orders` | Get vendor orders |
| GET | `/vendor/orders/{id}` | Order details |
| PUT | `/vendor/orders/{id}/fulfill` | Mark fulfilled |

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/vendor/products` | List products |
| PUT | `/vendor/products/{id}/stock` | Update stock |

---

## Vendor Order Integration

### Fetch Orders

**Request:**
```bash
curl -X GET "https://api.chaldal.com/v1/vendor/orders" \
  -H "Authorization: Bearer your_api_key"
```

**Response:**
```json
{
  "success": true,
  "orders": [
    {
      "id": "CH-20260208-001",
      "status": "pending",
      "items": [
        {
          "product_id": "CH-PROD-123",
          "name": "Baby Wipes",
          "quantity": 2
        }
      ]
    }
  ]
}
```

### Mark Fulfilled

```bash
curl -X PUT "https://api.chaldal.com/v1/vendor/orders/CH-20260208-001/fulfill" \
  -H "Authorization: Bearer your_api_key" \
  -d '{
    "tracking_number": "PATHAO123"
  }'
```

---

## Inventory Sync

### Update Stock

```bash
curl -X PUT "https://api.chaldal.com/v1/vendor/products/CH-PROD-123/stock" \
  -H "Authorization: Bearer your_api_key" \
  -d '{
    "quantity": 50
  }'
```

---

## Error Handling

| Code | Description |
|------|-------------|
| 400 | Bad request |
| 401 | Unauthorized |
| 404 | Not found |
| 500 | Server error |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
