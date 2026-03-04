# SMS Gateway Integration Guide (SSL Wireless)

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [API Configuration](#api-configuration)
4. [API Endpoints](#api-endpoints)
5. [SMS Templates](#sms-templates)
6. [OTP Implementation](#otp-implementation)
7. [Bulk SMS](#bulk-sms)
8. [Delivery Reports](#delivery-reports)
9. [Error Handling](#error-handling)

---

## Overview

SSL Wireless SMS Gateway enables automated SMS notifications for order updates, OTP verification, and marketing campaigns.

### Use Cases

- Order confirmation SMS
- OTP verification
- Delivery updates
- Payment notifications
- Marketing campaigns

---

## Prerequisites

### Requirements

- SSL Wireless account
- API Token
- SID (Sender ID)
- CSMS ID

### Configuration

```json
{
  "base_url": "https://smsplus.sslwireless.com",
  "api_token": "your_api_token",
  "sid": "SMARTDIST", 
  "csms_id": "your_csms_id"
}
```

---

## API Configuration

### Base URL

```
Production: https://smsplus.sslwireless.com/api/v3
```

### Authentication

All requests include:
```
api_token: your_api_token
sid: your_sid
```

---

## API Endpoints

### Send Single SMS

**Endpoint:** `POST /send-sms`

**Request:**
```json
{
  "api_token": "your_api_token",
  "sid": "SMARTDIST",
  "msisdn": "8801712345678",
  "sms": "Your order SD-20260208-0001 has been confirmed. Thank you for shopping with Smart Distribution!",
  "csms_id": "unique_message_id_123"
}
```

**Response:**
```json
{
  "status": "SUCCESS",
  "status_code": "200",
  "error_message": "",
  "smsinfo": [
    {
      "sms_status": "SUCCESS",
      "status_message": "SMS Sent Successfully",
      "msisdn": "8801712345678",
      "csms_id": "unique_message_id_123",
      "reference_id": "ref_xxx"
    }
  ]
}
```

### Send Bulk SMS

**Endpoint:** `POST /send-sms`

**Request:**
```json
{
  "api_token": "your_api_token",
  "sid": "SMARTDIST",
  "msisdn": "8801712345678,8801912345678,8801812345678",
  "sms": "Special offer! Get 20% off on all baby products. Shop now at smartdistributionbd.com",
  "csms_id": "campaign_001"
}
```

---

## SMS Templates

### Order Confirmation

```
Dear {customer_name}, your order {order_number} has been confirmed. Total: {amount} BDT. Track at: {tracking_url}
```

### OTP Verification

```
Your Smart Distribution OTP is: {otp}. Valid for 5 minutes. Do not share this code.
```

### Delivery Update

```
Your order {order_number} is out for delivery today. Rider: {rider_name} ({rider_phone}). Thank you!
```

### Payment Confirmation

```
Payment of {amount} BDT received for order {order_number}. Thank you for your purchase!
```

---

## OTP Implementation

### Generate OTP

```python
import random
import string

def generate_otp(length: int = 6) -> str:
    return ''.join(random.choices(string.digits, k=length))
```

### Send OTP

```python
def send_otp(phone: str) -> dict:
    otp = generate_otp()
    
    # Store OTP in Redis with 5-minute expiry
    redis_client.setex(f"otp:{phone}", 300, otp)
    
    message = f"Your Smart Distribution OTP is: {otp}. Valid for 5 minutes."
    
    response = send_sms(phone, message)
    return {"success": True, "message": "OTP sent"}
```

### Verify OTP

```python
def verify_otp(phone: str, otp: str) -> bool:
    stored_otp = redis_client.get(f"otp:{phone}")
    if stored_otp and stored_otp.decode() == otp:
        redis_client.delete(f"otp:{phone}")
        return True
    return False
```

---

## Bulk SMS

### Campaign Management

```python
def send_campaign(recipients: list, message: str, campaign_id: str):
    # Split into batches of 100
    batches = [recipients[i:i+100] for i in range(0, len(recipients), 100)]
    
    for batch in batches:
        phone_list = ','.join(batch)
        send_bulk_sms(phone_list, message, campaign_id)
```

### Rate Limiting

| Operation | Limit |
|-----------|-------|
| Single SMS | 10/sec |
| Bulk SMS | 100 numbers/request |
| Daily quota | Based on plan |

---

## Delivery Reports

### Query Status

**Endpoint:** `GET /check-status`

**Query Parameters:**
- `api_token`
- `csms_id`

**Response:**
```json
{
  "status": "SUCCESS",
  "sms_status": [
    {
      "msisdn": "8801712345678",
      "status": "DELIVERED",
      "delivery_time": "2026-02-08T12:30:00+06:00"
    }
  ]
}
```

---

## Error Handling

| Status Code | Description | Action |
|-------------|-------------|--------|
| 200 | Success | - |
| 400 | Invalid request | Check parameters |
| 401 | Authentication failed | Check API token |
| 403 | Insufficient balance | Recharge account |
| 404 | Invalid MSISDN | Check phone number |
| 500 | Server error | Retry |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
