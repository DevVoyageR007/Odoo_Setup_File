# bKash Integration Guide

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
8. [Testing](#testing)
9. [Error Handling](#error-handling)

---

## Overview

bKash is Bangladesh's largest mobile wallet. This integration enables customers to pay using their bKash accounts through the bKash Merchant API.

### Features

- Tokenized payments
- One-click checkout for returning customers
- Automatic payment confirmation
- Refund support

---

## Prerequisites

### Requirements

1. **bKash Merchant Account:** Activated merchant account
2. **API Credentials:**
   - Username
   - Password
   - App Key
   - App Secret
   - Merchant ID
3. **IP Whitelisting:** Production server IP

### Configuration

```json
{
  "base_url": "https://tokenized.pay.bka.sh/v1.2.0-beta",
  "username": "your_username",
  "password": "your_password",
  "app_key": "your_app_key",
  "app_secret": "your_app_secret",
  "merchant_id": "your_merchant_id"
}
```

---

## Authentication

### Grant Token

**Endpoint:** `POST /tokenized/checkout/token/grant`

**Request:**
```json
{
  "app_key": "your_app_key",
  "app_secret": "your_app_secret"
}
```

**Response:**
```json
{
  "statusCode": "0000",
  "statusMessage": "Successful",
  "id_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

---

## Payment Flow

### 1. Create Payment

**Endpoint:** `POST /tokenized/checkout/create`

**Headers:**
```
Authorization: id_token
X-APP-Key: your_app_key
```

**Request:**
```json
{
  "mode": "0011",
  "payerReference": "customer@example.com",
  "callbackURL": "https://shop.smartdistributionbd.com/payment/bkash/callback",
  "merchantInvoiceNumber": "SD-20260208-0001",
  "amount": "1834.50",
  "currency": "BDT",
  "intent": "sale"
}
```

**Response:**
```json
{
  "statusCode": "0000",
  "statusMessage": "Successful",
  "paymentID": "BK8J8A8M8X",
  "bkashURL": "https://checkout.bka.sh/checkout?paymentID=BK8J8A8M8X",
  "callbackURL": "https://shop.smartdistributionbd.com/payment/bkash/callback",
  "successCallbackURL": "...",
  "failureCallbackURL": "...",
  "cancelledCallbackURL": "...",
  "amount": "1834.50",
  "currency": "BDT",
  "intent": "sale",
  "merchantInvoiceNumber": "SD-20260208-0001"
}
```

### 2. Execute Payment

**Endpoint:** `POST /tokenized/checkout/execute`

**Request:**
```json
{
  "paymentID": "BK8J8A8M8X"
}
```

**Response:**
```json
{
  "statusCode": "0000",
  "statusMessage": "Successful",
  "paymentID": "BK8J8A8M8X",
  "transactionStatus": "Completed",
  "amount": "1834.50",
  "currency": "BDT",
  "intent": "sale",
  "merchantInvoiceNumber": "SD-20260208-0001",
  "transactionReference": "8J8A8M8X",
  "createTime": "2026-02-08T12:30:00:00+06:00"
}
```

### 3. Query Payment

**Endpoint:** `POST /tokenized/checkout/payment/status`

**Request:**
```json
{
  "paymentID": "BK8J8A8M8X"
}
```

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/tokenized/checkout/token/grant` | POST | Get access token |
| `/tokenized/checkout/create` | POST | Create payment |
| `/tokenized/checkout/execute` | POST | Execute payment |
| `/tokenized/checkout/payment/status` | POST | Query payment status |
| `/tokenized/checkout/payment/refund` | POST | Refund payment |

---

## Webhook Integration

### IPN Configuration

bKash sends IPN (Instant Payment Notification) to configured URL.

**Webhook Endpoint:** `POST /webhooks/bkash`

**Payload:**
```json
{
  "paymentID": "BK8J8A8M8X",
  "transactionStatus": "Completed",
  "amount": "1834.50",
  "currency": "BDT",
  "merchantInvoiceNumber": "SD-20260208-0001",
  "transactionReference": "8J8A8M8X"
}
```

---

## Refund API

### Process Refund

**Endpoint:** `POST /tokenized/checkout/payment/refund`

**Request:**
```json
{
  "paymentID": "BK8J8A8M8X",
  "amount": "1834.50",
  "trxID": "8J8A8M8X",
  "sku": "SD-20260208-0001",
  "reason": "Customer request"
}
```

**Response:**
```json
{
  "statusCode": "0000",
  "statusMessage": "Successful",
  "refundTrxID": "R8J8A8M8X",
  "transactionStatus": "Completed",
  "amount": "1834.50"
}
```

---

## Testing

### Sandbox Environment

```
Base URL: https://tokenized.sandbox.bka.sh/v1.2.0-beta
```

### Test Credentials

Use bKash sandbox credentials for testing.

### Test Scenarios

1. Successful payment
2. Failed payment (insufficient balance)
3. Cancelled payment
4. Refund processing

---

## Error Handling

### Status Codes

| Code | Description | Action |
|------|-------------|--------|
| 0000 | Success | - |
| 2023 | Insufficient balance | Show error to customer |
| 2029 | Payment cancelled | Allow retry |
| 2031 | Payment timeout | Check status |
| 2055 | Invalid PIN | Ask for retry |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
