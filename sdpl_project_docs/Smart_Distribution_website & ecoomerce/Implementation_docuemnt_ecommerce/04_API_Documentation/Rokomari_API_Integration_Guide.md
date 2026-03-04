# Rokomari API Integration Guide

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
5. [Order Management](#order-management)
6. [Product Catalog Sync](#product-catalog-sync)
7. [Inventory Sync](#inventory-sync)
8. [Webhook Integration](#webhook-integration)
9. [Error Handling](#error-handling)

---

## Overview

Rokomari integration enables automated order import and inventory synchronization with Rokomari.com, one of Smart Distribution's largest marketplace partners.

### Integration Features

- **Order Polling:** Every 15 minutes
- **Product Sync:** Catalog and pricing
- **Stock Updates:** Real-time inventory sync
- **Status Updates:** Bidirectional order status

---

## Prerequisites

### Rokomari Requirements

1. **Vendor Account:** Active Rokomari vendor account
2. **API Key:** Vendor API key
3. **Seller ID:** Rokomari seller identifier

### Configuration

```json
{
  "api_key": "rk_api_xxx",
  "seller_id": "rk_seller_xxx",
  "base_url": "https://api.rokomari.com/v1"
}
```

---

## Authentication

### API Key Authentication

All requests include API key in header:

```
X-API-Key: your_api_key
Content-Type: application/json
```

---

## API Endpoints

### Base URL

```
https://api.rokomari.com/v1
```

### Orders

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/seller/orders` | Get orders |
| GET | `/seller/orders/{id}` | Get order details |
| PUT | `/seller/orders/{id}/status` | Update status |

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/seller/products` | Get products |
| POST | `/seller/products` | Add product |
| PUT | `/seller/products/{id}` | Update product |
| PUT | `/seller/products/{id}/stock` | Update stock |

---

## Order Management

### Fetch Orders

**Request:**
```bash
curl -X GET "https://api.rokomari.com/v1/seller/orders?status=pending&from=2026-02-08" \
  -H "X-API-Key: your_api_key"
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "order_id": "RK-20260208-001",
      "status": "pending",
      "customer": {
        "name": "John Doe",
        "phone": "01712345678",
        "address": "House 1, Road 1, Dhanmondi"
      },
      "items": [
        {
          "product_id": "RK-PROD-123",
          "name": "Nannys Diapers",
          "quantity": 1,
          "price": 850
        }
      ],
      "total": 950,
      "created_at": "2026-02-08T10:00:00Z"
    }
  ]
}
```

### Update Order Status

**Request:**
```bash
curl -X PUT "https://api.rokomari.com/v1/seller/orders/RK-20260208-001/status" \
  -H "X-API-Key: your_api_key" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "shipped",
    "tracking_number": "PATHAO123456"
  }'
```

---

## Product Catalog Sync

### Update Product

**Request:**
```bash
curl -X PUT "https://api.rokomari.com/v1/seller/products/RK-PROD-123" \
  -H "X-API-Key: your_api_key" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 850,
    "sale_price": 800,
    "available": true
  }'
```

---

## Inventory Sync

### Update Stock

**Request:**
```bash
curl -X PUT "https://api.rokomari.com/v1/seller/products/RK-PROD-123/stock" \
  -H "X-API-Key: your_api_key" \
  -H "Content-Type: application/json" \
  -d '{
    "quantity": 150
  }'
```

### Sync Schedule

| Operation | Frequency |
|-----------|-----------|
| Order Import | Every 15 minutes |
| Stock Update | Every 15 minutes |
| Price Update | On change |

---

## Webhook Integration

### Webhook Events

Rokomari supports webhooks for:
- Order status updates
- Product reviews
- Returns initiated

### Configuration

Register webhook URL in Rokomari vendor dashboard.

---

## Error Handling

### Common Errors

| Code | Description | Action |
|------|-------------|--------|
| 401 | Invalid API key | Check credentials |
| 404 | Order not found | Verify order ID |
| 422 | Invalid status | Check status value |
| 429 | Rate limited | Wait and retry |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
