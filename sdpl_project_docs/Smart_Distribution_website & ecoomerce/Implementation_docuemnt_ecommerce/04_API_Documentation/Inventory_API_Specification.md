# Inventory API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Module:** sd_inventory_sync

---

## Table of Contents

1. [Overview](#overview)
2. [Stock Level Endpoints](#stock-level-endpoints)
3. [Reservation Endpoints](#reservation-endpoints)
4. [Warehouse Endpoints](#warehouse-endpoints)
5. [Stock Movement Endpoints](#stock-movement-endpoints)
6. [Multi-Channel Sync](#multi-channel-sync)
7. [Data Models](#data-models)
8. [Code Examples](#code-examples)

---

## Overview

The Inventory API provides real-time stock management, reservation capabilities, and multi-channel inventory synchronization for the Smart Distribution E-Commerce platform.

---

## Stock Level Endpoints

### Get Product Stock

**Endpoint:** `GET /inventory/products/{id}`

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "product_id": 456,
    "sku": "NAN-DBL-S4-50",
    "name": "Nannys Baby Diapers Size 4",
    "warehouses": [
      {
        "id": 1,
        "name": "Main Warehouse",
        "location": "Dhaka",
        "on_hand": 150,
        "reserved": 25,
        "available": 125,
        "incoming": 200,
        "reorder_point": 50,
        "max_stock": 500
      }
    ],
    "total": {
      "on_hand": 150,
      "reserved": 25,
      "available": 125,
      "incoming": 200
    },
    "status": "in_stock",
    "last_updated": "2026-02-08T12:30:00+06:00"
  }
}
```

### Check Availability

**Endpoint:** `POST /inventory/check-availability`

**Request Body:**
```json
{
  "items": [
    {
      "product_id": 456,
      "quantity": 5
    }
  ]
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "available": true,
    "items": [
      {
        "product_id": 456,
        "requested": 5,
        "available": 125,
        "can_fulfill": true
      }
    ]
  }
}
```

### Batch Stock Check

**Endpoint:** `POST /inventory/batch-check`

---

## Reservation Endpoints

### Reserve Stock

**Endpoint:** `POST /inventory/reserve`

**Request Body:**
```json
{
  "reference_type": "cart",
  "reference_id": "cart_123",
  "items": [
    {
      "product_id": 456,
      "quantity": 2
    }
  ],
  "expires_in_minutes": 30
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "reservation_id": "RES-20260208-001",
    "reference_id": "cart_123",
    "items": [
      {
        "product_id": 456,
        "quantity": 2,
        "reserved": true
      }
    ],
    "expires_at": "2026-02-08T13:00:00+06:00"
  }
}
```

### Release Reservation

**Endpoint:** `POST /inventory/release`

**Request Body:**
```json
{
  "reservation_id": "RES-20260208-001"
}
```

### Convert Reservation to Order

**Endpoint:** `POST /inventory/reserve/convert`

---

## Warehouse Endpoints

### List Warehouses

**Endpoint:** `GET /inventory/warehouses`

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Main Warehouse",
      "code": "WH-DHK-001",
      "location": {
        "address": "123 Industrial Area",
        "city": "Dhaka",
        "zone": "inside_dhaka"
      },
      "is_active": true,
      "is_default": true
    }
  ]
}
```

### Get Warehouse Stock

**Endpoint:** `GET /inventory/warehouses/{id}/stock`

---

## Stock Movement Endpoints

### Get Stock Movements

**Endpoint:** `GET /inventory/movements`

**Query Parameters:**
- `product_id`, `warehouse_id`, `from_date`, `to_date`, `type`

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "product_id": 456,
      "type": "sale",
      "quantity": -2,
      "reference_type": "sale_order",
      "reference_id": "SO-20260208-0001",
      "warehouse_id": 1,
      "timestamp": "2026-02-08T12:30:00+06:00",
      "notes": "Order shipped"
    }
  ]
}
```

---

## Multi-Channel Sync

### Sync Status

**Endpoint:** `GET /inventory/sync-status`

**Response:**
```json
{
  "success": true,
  "data": {
    "channels": [
      {
        "channel": "d2c",
        "last_sync": "2026-02-08T12:30:00+06:00",
        "status": "synced",
        "pending_updates": 0
      },
      {
        "channel": "foodpanda",
        "last_sync": "2026-02-08T12:25:00+06:00",
        "status": "syncing",
        "pending_updates": 5
      }
    ]
  }
}
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
