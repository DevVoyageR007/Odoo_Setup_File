# Othoba API Integration Guide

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
5. [Order Integration](#order-integration)
6. [Product Sync](#product-sync)
7. [Return Management](#return-management)
8. [Error Handling](#error-handling)

---

## Overview

Othoba.com integration enables automated order processing and inventory synchronization with the Othoba marketplace platform.

---

## Prerequisites

### Requirements

- Active Othoba seller account
- API credentials (API Key + Seller Token)
- Webhook endpoint for notifications

### Configuration

```json
{
  "api_key": "ot_api_xxx",
  "seller_token": "ot_token_xxx",
  "base_url": "https://api.othoba.com/v1"
}
```

---

## Authentication

### API Key + Token

```
X-API-Key: your_api_key
X-Seller-Token: your_seller_token
Content-Type: application/json
```

---

## API Endpoints

### Orders

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/orders` | List orders |
| GET | `/orders/{id}` | Get order details |
| PUT | `/orders/{id}/status` | Update status |

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products` | List products |
| PUT | `/products/{id}` | Update product |
| PUT | `/products/{id}/inventory` | Update inventory |

---

## Order Integration

### Fetch Orders

**Request:**
```bash
curl -X GET "https://api.othoba.com/v1/orders?status=new" \
  -H "X-API-Key: your_api_key" \
  -H "X-Seller-Token: your_seller_token"
```

**Response:**
```json
{
  "success": true,
  "orders": [
    {
      "order_id": "OT-20260208-001",
      "status": "new",
      "customer": {
        "name": "Jane Doe",
        "phone": "01712345678"
      },
      "items": [...],
      "total": 1850
    }
  ]
}
```

### Update Status

```bash
curl -X PUT "https://api.othoba.com/v1/orders/OT-20260208-001/status" \
  -H "X-API-Key: your_api_key" \
  -H "X-Seller-Token: your_seller_token" \
  -d '{
    "status": "processing"
  }'
```

---

## Product Sync

### Update Inventory

```bash
curl -X PUT "https://api.othoba.com/v1/products/OT-PROD-123/inventory" \
  -H "X-API-Key: your_api_key" \
  -H "X-Seller-Token: your_seller_token" \
  -d '{
    "quantity": 100
  }'
```

---

## Return Management

### Fetch Returns

**Endpoint:** `GET /returns`

### Update Return Status

**Endpoint:** `PUT /returns/{id}/status`

---

## Error Handling

| Code | Description |
|------|-------------|
| 401 | Authentication failed |
| 403 | Forbidden |
| 404 | Resource not found |
| 422 | Validation error |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
