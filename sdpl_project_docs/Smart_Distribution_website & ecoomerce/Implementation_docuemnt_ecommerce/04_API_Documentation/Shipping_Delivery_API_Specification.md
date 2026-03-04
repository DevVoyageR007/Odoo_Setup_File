# Shipping/Delivery API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Module:** sd_courier_integration

---

## Table of Contents

1. [Overview](#overview)
2. [Delivery Zones](#delivery-zones)
3. [Shipping Calculation](#shipping-calculation)
4. [Courier Integration](#courier-integration)
5. [Tracking API](#tracking-api)
6. [Parcel Management](#parcel-management)
7. [COD Management](#cod-management)
8. [Webhook Events](#webhook-events)
9. [Code Examples](#code-examples)

---

## Overview

The Shipping/Delivery API manages delivery logistics, courier integrations, tracking, and shipping calculations for the Smart Distribution E-Commerce platform.

### Supported Couriers

| Courier | Coverage | Tracking | COD |
|---------|----------|----------|-----|
| **Pathao** | Nationwide | Real-time | Yes |
| **Redx** | Nationwide | Real-time | Yes |
| **Own Fleet** | Dhaka City | Manual | Yes |

---

## Delivery Zones

### Zone Definitions

| Zone | Areas | Delivery Time | Shipping Cost |
|------|-------|---------------|---------------|
| **Inside Dhaka** | Dhaka City Corporation | 24-48 hours | BDT 60 |
| **Dhaka Outskirts** | Suburbs (Uttara, Tongi, etc.) | 48-72 hours | BDT 80 |
| **Divisional HQ** | Chittagong, Sylhet, Khulna, Rajshahi | 3-5 days | BDT 120 |
| **Outside Dhaka** | Other districts | 5-7 days | BDT 150 |

### List Zones

**Endpoint:** `GET /shipping/zones`

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": "inside_dhaka",
      "name": "Inside Dhaka",
      "description": "Dhaka City Corporation Area",
      "delivery_time": {
        "min_days": 1,
        "max_days": 2
      },
      "base_cost": 60.00,
      "cod_available": true,
      "couriers": ["pathao", "redx", "own"]
    }
  ]
}
```

### Detect Zone

**Endpoint:** `POST /shipping/detect-zone`

**Request Body:**
```json
{
  "postal_code": "1212",
  "city": "Dhaka",
  "area": "Gulshan"
}
```

---

## Shipping Calculation

### Calculate Shipping

**Endpoint:** `POST /shipping/calculate`

**Request Body:**
```json
{
  "items": [
    {
      "product_id": 456,
      "quantity": 2,
      "weight_kg": 2.5
    }
  ],
  "destination": {
    "postal_code": "1212",
    "city": "Dhaka"
  },
  "cod": false
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "available_options": [
      {
        "courier": "pathao",
        "courier_name": "Pathao Courier",
        "service_type": "standard",
        "cost": 60.00,
        "estimated_delivery": {
          "date": "2026-02-10",
          "min_days": 1,
          "max_days": 2
        },
        "cod_available": true,
        "tracking_available": true
      },
      {
        "courier": "redx",
        "courier_name": "Redx",
        "service_type": "standard",
        "cost": 60.00,
        "estimated_delivery": {
          "date": "2026-02-10",
          "min_days": 1,
          "max_days": 2
        }
      }
    ],
    "recommended": "pathao"
  }
}
```

---

## Courier Integration

### Create Parcel

**Endpoint:** `POST /shipping/parcels`

**Request Body:**
```json
{
  "order_id": "SD-20260208-0001",
  "courier": "pathao",
  "service_type": "standard",
  "recipient": {
    "name": "Sarah Khan",
    "phone": "+8801712345678",
    "address": "House 25, Road 12, Gulshan 1",
    "city": "Dhaka",
    "postal_code": "1212"
  },
  "parcel": {
    "weight_kg": 2.5,
    "dimensions": {
      "length_cm": 30,
      "width_cm": 20,
      "height_cm": 15
    },
    "description": "Baby diapers and wipes"
  },
  "cod": {
    "enabled": false,
    "amount": 0
  },
  "pickup": {
    "scheduled_at": "2026-02-09T10:00:00+06:00"
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "parcel_id": "PAR-20260208-001",
    "tracking_number": "PATHAO789012",
    "courier": "pathao",
    "status": "pending_pickup",
    "label_url": "https://api.pathao.com/labels/PATHAO789012.pdf",
    "tracking_url": "https://pathao.com/track/PATHAO789012",
    "estimated_delivery": "2026-02-10",
    "pickup_scheduled_at": "2026-02-09T10:00:00+06:00"
  }
}
```

---

## Tracking API

### Track Shipment

**Endpoint:** `GET /shipping/track/{tracking_number}`

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "tracking_number": "PATHAO789012",
    "courier": "pathao",
    "status": "in_transit",
    "status_description": "In Transit",
    "estimated_delivery": "2026-02-10",
    "recipient": {
      "name": "Sarah Khan",
      "phone": "+8801712345678"
    },
    "origin": {
      "city": "Dhaka",
      "address": "Smart Distribution Warehouse"
    },
    "destination": {
      "city": "Dhaka",
      "address": "Gulshan 1"
    },
    "events": [
      {
        "status": "picked_up",
        "description": "Parcel picked up from merchant",
        "location": "Dhaka Warehouse",
        "timestamp": "2026-02-09T09:30:00+06:00"
      },
      {
        "status": "in_transit",
        "description": "Parcel in transit to delivery hub",
        "location": "Dhaka Hub",
        "timestamp": "2026-02-09T14:00:00+06:00"
      }
    ]
  }
}
```

### Track Multiple Shipments

**Endpoint:** `POST /shipping/track/batch`

---

## COD Management

### COD Reconciliation

**Endpoint:** `GET /shipping/cod/reconciliation`

**Query Parameters:**
- `courier`, `from_date`, `to_date`, `status`

**Response:**
```json
{
  "success": true,
  "data": {
    "summary": {
      "total_orders": 25,
      "total_amount": 45250.00,
      "collected": 20,
      "collected_amount": 36200.00,
      "pending": 5,
      "pending_amount": 9050.00
    },
    "orders": [
      {
        "order_id": "SD-20260208-001",
        "tracking_number": "PATHAO789012",
        "amount": 1834.50,
        "status": "collected",
        "collected_at": "2026-02-10T15:00:00+06:00"
      }
    ]
  }
}
```

---

## Webhook Events

### Delivery Webhook Payload

```json
{
  "event": "delivery.status_updated",
  "data": {
    "order_id": "SD-20260208-001",
    "tracking_number": "PATHAO789012",
    "courier": "pathao",
    "previous_status": "in_transit",
    "new_status": "delivered",
    "location": "Gulshan, Dhaka",
    "timestamp": "2026-02-10T14:30:00+06:00",
    "pod": {
      "signed_by": "Sarah Khan",
      "image_url": "https://pathao.com/pod/PATHAO789012.jpg"
    }
  }
}
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
