# Pathao Courier Integration Guide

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
5. [Parcel Creation](#parcel-creation)
6. [Tracking API](#tracking-api)
7. [Webhook Integration](#webhook-integration)
8. [COD Management](#cod-management)
9. [Error Handling](#error-handling)

---

## Overview

Pathao Courier is Bangladesh's largest tech-enabled logistics provider. This integration enables automated parcel creation, tracking, and COD management.

### Features

- Automated parcel creation
- Real-time tracking
- COD collection
- Delivery proof capture

---

## Prerequisites

### Requirements

- Pathao Courier merchant account
- Client ID
- Client Secret
- Store ID
- API base URL

### Configuration

```json
{
  "base_url": "https://api.pathao.com/v1",
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "store_id": "your_store_id",
  "username": "your_username",
  "password": "your_password"
}
```

---

## Authentication

### Get Access Token

**Endpoint:** `POST /aladdin/api/v1/issue-token`

**Request:**
```json
{
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "username": "your_username",
  "password": "your_password",
  "grant_type": "password"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

---

## API Endpoints

### Cities & Zones

| Endpoint | Description |
|----------|-------------|
| `GET /aladdin/api/v1/cities` | Get cities |
| `GET /aladdin/api/v1/cities/{id}/zone` | Get zones |
| `GET /aladdin/api/v1/zones/{id}/area` | Get areas |

### Stores

| Endpoint | Description |
|----------|-------------|
| `GET /aladdin/api/v1/stores` | List stores |
| `POST /aladdin/api/v1/stores` | Create store |

### Parcels

| Endpoint | Description |
|----------|-------------|
| `POST /aladdin/api/v1/orders` | Create parcel |
| `GET /aladdin/api/v1/orders/{id}` | Get parcel details |
| `POST /aladdin/api/v1/orders/{id}/cancel` | Cancel parcel |

---

## Parcel Creation

### Create Parcel

**Endpoint:** `POST /aladdin/api/v1/orders`

**Headers:**
```
Authorization: Bearer access_token
Content-Type: application/json
```

**Request:**
```json
{
  "store_id": 123,
  "merchant_order_id": "SD-20260208-0001",
  "recipient_name": "Sarah Khan",
  "recipient_phone": "01712345678",
  "recipient_address": "House 25, Road 12, Gulshan 1",
  "recipient_city": 1,
  "recipient_zone": 5,
  "recipient_area": 12,
  "delivery_type": 48,
  "item_type": 2,
  "special_instruction": "Handle with care",
  "item_quantity": 1,
  "item_weight": 2.5,
  "amount_to_collect": 1834.50,
  "item_description": "Baby diapers and wipes"
}
```

**Response:**
```json
{
  "type": "success",
  "data": {
    "order_id": "pathao_order_id",
    "consignment_id": "PF123456789",
    "merchant_order_id": "SD-20260208-0001",
    "tracking_code": "PATHAO789012",
    "order_status": "pending",
    "delivery_fee": 60
  }
}
```

---

## Tracking API

### Track Parcel

**Endpoint:** `GET /aladdin/api/v1/orders/{consignment_id}`

**Response:**
```json
{
  "type": "success",
  "data": {
    "order_id": "pathao_order_id",
    "consignment_id": "PF123456789",
    "order_status": "in_transit",
    "tracking_code": "PATHAO789012",
    "timeline": [
      {
        "status": "picked_up",
        "time": "2026-02-09T09:00:00+06:00"
      },
      {
        "status": "in_transit",
        "time": "2026-02-09T14:00:00+06:00"
      }
    ]
  }
}
```

---

## Webhook Integration

### Webhook Events

**Endpoint:** `POST /webhooks/pathao`

**Events:**
- `picked_up`
- `in_transit`
- `out_for_delivery`
- `delivered`
- `cancelled`

**Payload:**
```json
{
  "event": "delivered",
  "consignment_id": "PF123456789",
  "merchant_order_id": "SD-20260208-0001",
  "timestamp": "2026-02-10T14:30:00+06:00",
  "proof_of_delivery": "https://pathao.com/pod/..."
}
```

---

## COD Management

### COD Collection

Pathao collects COD amount and settles to merchant account.

### Settlement Schedule

| Type | Settlement |
|------|------------|
| COD | T+2 days |
| Online | T+1 day |

---

## Error Handling

| Code | Description |
|------|-------------|
| 401 | Unauthorized |
| 422 | Validation error |
| 404 | Order not found |
| 500 | Server error |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
