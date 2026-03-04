# Payment API Specification

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Module:** sd_payment_bd

---

## Table of Contents

1. [Overview](#overview)
2. [Payment Methods](#payment-methods)
3. [Payment Flow](#payment-flow)
4. [bKash Integration](#bkash-integration)
5. [Nagad Integration](#nagad-integration)
6. [SSLCommerz Integration](#sslcommerz-integration)
7. [COD (Cash on Delivery)](#cod-cash-on-delivery)
8. [Refund API](#refund-api)
9. [Webhook Events](#webhook-events)
10. [Code Examples](#code-examples)

---

## Overview

The Payment API handles all payment-related operations for the Smart Distribution E-Commerce platform, supporting Bangladesh's most popular payment methods: bKash, Nagad, SSLCommerz, and Cash on Delivery.

### Supported Payment Methods

| Method | Type | Transaction Fee | Settlement |
|--------|------|-----------------|------------|
| **bKash** | Mobile Wallet | 1.5% | T+1 |
| **Nagad** | Mobile Wallet | 1.5% | T+1 |
| **SSLCommerz** | Aggregator | 2.5% | T+2 |
| **Card** | Card Payment | 2.5% | T+2 |
| **COD** | Cash | - | Immediate |

---

## Payment Methods

### List Available Methods

**Endpoint:** `GET /payments/methods`

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": "bkash",
      "name": "bKash",
      "type": "mobile_wallet",
      "logo": "https://cdn.smartdistributionbd.com/payments/bkash.png",
      "available": true,
      "processing_fee_percent": 1.5,
      "min_amount": 10.00,
      "max_amount": 100000.00,
      "credentials_required": ["phone"]
    },
    {
      "id": "nagad",
      "name": "Nagad",
      "type": "mobile_wallet",
      "logo": "https://cdn.smartdistributionbd.com/payments/nagad.png",
      "available": true,
      "processing_fee_percent": 1.5,
      "min_amount": 10.00,
      "max_amount": 100000.00,
      "credentials_required": ["phone"]
    },
    {
      "id": "sslcommerz",
      "name": "SSLCommerz",
      "type": "aggregator",
      "logo": "https://cdn.smartdistributionbd.com/payments/sslcommerz.png",
      "available": true,
      "processing_fee_percent": 2.5,
      "supported_methods": ["card", "mobile_banking", "internet_banking"],
      "min_amount": 10.00,
      "max_amount": 500000.00
    },
    {
      "id": "cod",
      "name": "Cash on Delivery",
      "type": "cod",
      "logo": "https://cdn.smartdistributionbd.com/payments/cod.png",
      "available": true,
      "processing_fee_percent": 0,
      "max_amount": 5000.00,
      "restrictions": ["Inside Dhaka only for first order"]
    }
  ]
}
```

---

## Payment Flow

### 1. Initiate Payment

**Endpoint:** `POST /payments/initiate`

**Request Body:**
```json
{
  "order_id": "SD-20260208-0001",
  "method": "bkash",
  "amount": 1834.50,
  "currency": "BDT",
  "customer": {
    "name": "Sarah Khan",
    "email": "sarah@example.com",
    "phone": "+8801712345678"
  },
  "return_url": "https://shop.smartdistributionbd.com/payment/complete",
  "cancel_url": "https://shop.smartdistributionbd.com/payment/cancel",
  "metadata": {
    "source": "mobile_app"
  }
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "payment_id": "PAY-20260208-001",
    "status": "initiated",
    "amount": 1834.50,
    "currency": "BDT",
    "method": "bkash",
    "gateway_data": {
      "payment_url": "https://checkout.bkash.com/pay/abc123",
      "merchant_invoice_number": "PAY-20260208-001"
    },
    "expires_at": "2026-02-08T13:30:00+06:00"
  }
}
```

### 2. Verify Payment

**Endpoint:** `POST /payments/verify`

**Request Body:**
```json
{
  "payment_id": "PAY-20260208-001"
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "payment_id": "PAY-20260208-001",
    "status": "completed",
    "amount": 1834.50,
    "transaction_id": "BK8J8A8M8X",
    "paid_at": "2026-02-08T12:35:00+06:00"
  }
}
```

### 3. Get Payment Status

**Endpoint:** `GET /payments/{id}/status`

---

## bKash Integration

### bKash Endpoints

| Endpoint | Description |
|----------|-------------|
| `POST /payments/bkash/grant-token` | Get access token |
| `POST /payments/bkash/create` | Create payment |
| `POST /payments/bkash/execute` | Execute payment |
| `POST /payments/bkash/query` | Query payment status |
| `POST /payments/bkash/refund` | Process refund |

### bKash Payment Flow

```
1. Customer selects bKash
2. System requests bKash token
3. System creates bKash payment
4. Customer completes payment in bKash app
5. System executes payment
6. System queries to confirm
7. Webhook received
```

---

## Nagad Integration

### Nagad Endpoints

| Endpoint | Description |
|----------|-------------|
| `POST /payments/nagad/initialize` | Initialize payment |
| `POST /payments/nagad/complete` | Complete payment |
| `POST /payments/nagad/verify` | Verify payment |

---

## SSLCommerz Integration

### SSLCommerz Flow

```
1. Initiate payment via SSLCommerz
2. Redirect customer to SSLCommerz hosted page
3. Customer completes payment
4. IPN webhook received
5. Validate transaction
```

### IPN Handler

**Endpoint:** `POST /webhooks/sslcommerz`

---

## COD (Cash on Delivery)

### COD Eligibility

**Endpoint:** `POST /payments/cod/check-eligibility`

**Request Body:**
```json
{
  "customer_id": 123,
  "order_amount": 2500.00,
  "delivery_address": {...}
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "eligible": true,
    "max_amount": 5000.00,
    "verification_required": false
  }
}
```

---

## Refund API

### Process Refund

**Endpoint:** `POST /payments/refund`

**Request Body:**
```json
{
  "original_payment_id": "PAY-20260208-001",
  "amount": 1834.50,
  "reason": "Customer request",
  "notes": "Product damaged in transit"
}
```

---

## Webhook Events

### Payment Webhook Payload

```json
{
  "event": "payment.completed",
  "data": {
    "payment_id": "PAY-20260208-001",
    "order_id": "SD-20260208-0001",
    "method": "bkash",
    "amount": 1834.50,
    "transaction_id": "BK8J8A8M8X",
    "status": "completed",
    "timestamp": "2026-02-08T12:35:00+06:00"
  }
}
```

### Event Types

| Event | Description |
|-------|-------------|
| `payment.initiated` | Payment process started |
| `payment.pending` | Payment pending confirmation |
| `payment.completed` | Payment successful |
| `payment.failed` | Payment failed |
| `payment.cancelled` | Payment cancelled |
| `payment.refunded` | Refund processed |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
