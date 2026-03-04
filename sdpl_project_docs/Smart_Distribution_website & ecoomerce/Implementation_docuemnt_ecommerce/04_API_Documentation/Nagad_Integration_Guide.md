# Nagad Integration Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Authentication](#authentication)
4. [Payment Flow](#payment-flow)
5. [API Endpoints](#api-endpoints)
6. [Webhook Integration](#webhook-integration)
7. [Refund API](#refund-api)
8. [Error Handling](#error-handling)

---

## Overview

Nagad is Bangladesh's government-backed mobile wallet. This integration enables customers to pay using Nagad accounts.

---

## Prerequisites

### Requirements

- Nagad merchant account
- Merchant ID
- Merchant Private Key
- Nagad Public Key
- API base URL

### Configuration

```json
{
  "base_url": "https://api.mynagad.com/api/dfs/check-out/v2",
  "merchant_id": "your_merchant_id",
  "merchant_private_key": "-----BEGIN RSA PRIVATE KEY-----...",
  "nagad_public_key": "-----BEGIN PUBLIC KEY-----..."
}
```

---

## Authentication

### Signature Generation

Nagad uses RSA signature for authentication:

```python
import rsa
import base64

def generate_signature(data: str, private_key: str) -> str:
    key = rsa.PrivateKey.load_pkcs1(private_key.encode())
    signature = rsa.sign(data.encode(), key, 'SHA-256')
    return base64.b64encode(signature).decode()
```

---

## Payment Flow

### 1. Initialize Payment

**Endpoint:** `POST /check-out/initialize/{merchantId}/{orderId}`

**Headers:**
```
X-KM-Api-Version: v-0.2.0
X-KM-IP-V4: 192.168.1.1
X-KM-Client-Type: MOBILE_APP
```

**Request Body (Encrypted):**
```json
{
  "merchantId": "your_merchant_id",
  "orderId": "SD-20260208-0001",
  "amount": "1834.50",
  "currency": "BDT",
  "challenge": "random_challenge_string"
}
```

**Response:**
```json
{
  "paymentRefId": "NP123456789",
  "acceptDateTime": "20260208123000",
  "challenge": "server_challenge"
}
```

### 2. Complete Payment

**Endpoint:** `POST /check-out/complete/{merchantId}/{orderId}`

**Request:**
```json
{
  "paymentRefId": "NP123456789",
  "merchantId": "your_merchant_id",
  "orderId": "SD-20260208-0001",
  "amount": "1834.50",
  "currency": "BDT",
  "challenge": "server_response"
}
```

**Response:**
```json
{
  "merchantId": "your_merchant_id",
  "orderId": "SD-20260208-0001",
  "paymentRefId": "NP123456789",
  "amount": "1834.50",
  "clientMobileNo": "0171XXXXXXX",
  "issuerPaymentDateTime": "20260208123500",
  "issuerPaymentRefNo": "NAGAD123456"
}
```

### 3. Verify Payment

**Endpoint:** `POST /check-out/verify/{merchantId}/{orderId}`

---

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/check-out/initialize/{merchantId}/{orderId}` | Initialize payment |
| `/check-out/complete/{merchantId}/{orderId}` | Complete payment |
| `/check-out/verify/{merchantId}/{orderId}` | Verify payment |
| `/check-out/refund/{merchantId}/{orderId}` | Refund payment |

---

## Webhook Integration

### IPN Handler

**Endpoint:** `POST /webhooks/nagad`

---

## Refund API

### Process Refund

**Endpoint:** `POST /check-out/refund/{merchantId}/{orderId}`

**Request:**
```json
{
  "paymentRefId": "NP123456789",
  "amount": "1834.50",
  "reason": "Customer request"
}
```

---

## Error Handling

| Code | Description |
|------|-------------|
| 400 | Bad request |
| 401 | Authentication failed |
| 500 | Server error |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
