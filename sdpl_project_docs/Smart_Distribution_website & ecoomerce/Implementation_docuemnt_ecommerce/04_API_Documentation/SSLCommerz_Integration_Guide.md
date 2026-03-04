# SSLCommerz Integration Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Integration Methods](#integration-methods)
4. [API Endpoints](#api-endpoints)
5. [Payment Flow](#payment-flow)
6. [IPN/Webhook](#ipnwebhook)
7. [Refund API](#refund-api)
8. [Testing](#testing)
9. [Error Handling](#error-handling)

---

## Overview

SSLCommerz is Bangladesh's leading payment aggregator, supporting cards, mobile banking, internet banking, and wallets through a single integration.

### Supported Payment Methods

| Method | Type |
|--------|------|
| Visa/Mastercard/Amex | Card |
| bKash | Mobile Wallet |
| Nagad | Mobile Wallet |
| Rocket | Mobile Wallet |
| Internet Banking | Bank |

---

## Prerequisites

### Requirements

- SSLCommerz merchant account
- Store ID
- Store Password
- API credentials

### Configuration

```json
{
  "base_url": "https://sandbox.sslcommerz.com/gwprocess/v4/api.php",
  "store_id": "your_store_id",
  "store_password": "your_store_password",
  "mode": "sandbox"
}
```

---

## Integration Methods

### 1. Hosted Payment Page (Recommended)

Redirect customer to SSLCommerz hosted page.

### 2. API Integration

Integrate directly for custom UI.

---

## API Endpoints

### Session Create

**Endpoint:** `POST /checkout`

**Request:**
```json
{
  "store_id": "your_store_id",
  "store_passwd": "your_store_password",
  "total_amount": "1834.50",
  "currency": "BDT",
  "tran_id": "SD-20260208-0001",
  "success_url": "https://shop.smartdistributionbd.com/payment/success",
  "fail_url": "https://shop.smartdistributionbd.com/payment/fail",
  "cancel_url": "https://shop.smartdistributionbd.com/payment/cancel",
  "ipn_url": "https://api.smartdistributionbd.com/webhooks/sslcommerz",
  "cus_name": "Sarah Khan",
  "cus_email": "sarah@example.com",
  "cus_phone": "01712345678",
  "cus_add1": "House 25, Road 12",
  "cus_city": "Dhaka",
  "cus_country": "Bangladesh",
  "shipping_method": "Courier",
  "product_name": "Baby Diapers",
  "product_category": "Baby Care",
  "product_profile": "physical"
}
```

**Response:**
```json
{
  "status": "SUCCESS",
  "sessionkey": "session_key_xxx",
  "GatewayPageURL": "https://sandbox.sslcommerz.com/EasyCheckout/testcdept1/session_key_xxx"
}
```

### Order Validate

**Endpoint:** `POST /orderValidate`

**Request:**
```json
{
  "val_id": "validation_id_from_response"
}
```

---

## Payment Flow

```
1. Customer initiates checkout
2. System creates SSLCommerz session
3. Redirect to SSLCommerz GatewayPageURL
4. Customer completes payment
5. SSLCommerz redirects to success/fail URL
6. IPN sent to server
7. Validate transaction
8. Update order status
```

---

## IPN/Webhook

### IPN Handler

**Endpoint:** `POST /webhooks/sslcommerz`

**IPN Data:**
```json
{
  "tran_id": "SD-20260208-0001",
  "val_id": "validation_id",
  "amount": "1834.50",
  "card_type": "BKASH",
  "store_amount": "1786.64",
  "card_no": "",
  "bank_tran_id": "txn_xxx",
  "status": "VALID",
  "tran_date": "2026-02-08 12:30:00"
}
```

### IPN Validation

```python
def verify_ipn(data: dict) -> bool:
    # Validate with SSLCommerz
    response = requests.post(
        f"{BASE_URL}/orderValidate",
        data={
            'val_id': data['val_id'],
            'store_id': STORE_ID,
            'store_passwd': STORE_PASSWORD
        }
    )
    result = response.json()
    return result['status'] == 'VALID'
```

---

## Refund API

### Process Refund

**Endpoint:** `POST /issuerRefund`

**Request:**
```json
{
  "bank_tran_id": "txn_xxx",
  "refund_amount": "1834.50",
  "refund_remarks": "Customer request",
  "store_id": "your_store_id",
  "store_passwd": "your_store_password"
}
```

---

## Testing

### Test Credentials

| Card | Number | Expiry | CVV |
|------|--------|--------|-----|
| Visa | 4111111111111111 | 12/25 | 123 |
| Mastercard | 5555555555554444 | 12/25 | 123 |

### Sandbox URL

```
https://sandbox.sslcommerz.com
```

---

## Error Handling

| Code | Description |
|------|-------------|
| 4000 | Invalid request |
| 4001 | Authentication failed |
| 4006 | Session expired |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
