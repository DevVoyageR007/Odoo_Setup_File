# Redx Courier Integration Guide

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
8. [Error Handling](#error-handling)

---

## Overview

Redx is a growing courier network in Bangladesh. This integration enables parcel booking, tracking, and COD management.

---

## Prerequisites

### Requirements

- Redx merchant account
- API Key
- API Secret

### Configuration

```json
{
  "base_url": "https://api.redx.com.bd/v1",
  "api_key": "your_api_key",
  "api_secret": "your_api_secret"
}
```

---

## Authentication

### API Key Authentication

```
X-API-Key: your_api_key
X-API-Secret: your_api_secret
Content-Type: application/json
```

---

## API Endpoints

### Areas

| Endpoint | Description |
|----------|-------------|
| `GET /areas` | Get delivery areas |

### Parcels

| Endpoint | Description |
|----------|-------------|
| `POST /parcels` | Create parcel |
| `GET /parcels/{tracking_id}` | Get parcel details |
| `GET /parcels/{tracking_id}/track` | Track parcel |

---

## Parcel Creation

### Create Parcel

**Endpoint:** `POST /parcels`

**Request:**
```json
{
  "merchant_order_id": "SD-20260208-0001",
  "recipient_name": "Sarah Khan",
  "recipient_phone": "01712345678",
  "recipient_address": "House 25, Road 12, Gulshan 1",
  "recipient_area": "Gulshan",
  "recipient_city": "Dhaka",
  "delivery_type": "regular",
  "parcel_type": "box",
  "item_description": "Baby diapers",
  "item_quantity": 1,
  "item_weight": 2.5,
  "amount_to_collect": 1834.50
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "tracking_id": "REDX789012",
    "merchant_order_id": "SD-20260208-0001",
    "status": "pending",
    "delivery_charge": 60
  }
}
```

---

## Tracking API

### Track Parcel

**Endpoint:** `GET /parcels/{tracking_id}/track`

**Response:**
```json
{
  "success": true,
  "data": {
    "tracking_id": "REDX789012",
    "status": "in_transit",
    "timeline": [
      {
        "status": "picked_up",
        "time": "2026-02-09T09:00:00+06:00"
      }
    ]
  }
}
```

---

## Webhook Integration

### Webhook Events

**Endpoint:** `POST /webhooks/redx`

---

## Error Handling

| Code | Description |
|------|-------------|
| 400 | Bad request |
| 401 | Unauthorized |
| 404 | Not found |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
