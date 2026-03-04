# API Quick Start Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Authentication Quick Start](#authentication-quick-start)
3. [First API Call](#first-api-call)
4. [Common Operations](#common-operations)
5. [SDKs and Libraries](#sdks-and-libraries)
6. [Postman Collection](#postman-collection)
7. [Troubleshooting](#troubleshooting)
8. [Next Steps](#next-steps)

---

## Getting Started

### 1. Sign Up

Contact Smart Distribution to get API credentials:
- API Key for server-to-server
- OAuth credentials for customer apps

### 2. Base URL

```
Production: https://api.smartdistributionbd.com/v1
Staging: https://api-staging.smartdistributionbd.com/v1
```

### 3. API Documentation

Full documentation available at:
```
https://docs.smartdistributionbd.com/api
```

---

## Authentication Quick Start

### Option 1: API Key (Server-to-Server)

```bash
curl -X GET "https://api.smartdistributionbd.com/v1/products" \
  -H "X-API-Key: sd_live_your_api_key"
```

### Option 2: OAuth 2.0 (Customer Apps)

**Step 1:** Get access token
```bash
curl -X POST "https://api.smartdistributionbd.com/v1/oauth/token" \
  -H "Content-Type: application/json" \
  -d '{
    "grant_type": "password",
    "client_id": "your_client_id",
    "client_secret": "your_client_secret",
    "username": "customer@example.com",
    "password": "password"
  }'
```

**Step 2:** Use access token
```bash
curl -X GET "https://api.smartdistributionbd.com/v1/account/orders" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## First API Call

### Get Products

```bash
curl -X GET "https://api.smartdistributionbd.com/v1/products?page=1&per_page=10" \
  -H "X-API-Key: sd_live_your_api_key"
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 456,
      "name": "Nannys Baby Diapers Size 4",
      "price": 850.00,
      "currency": "BDT"
    }
  ],
  "pagination": {
    "total": 190,
    "per_page": 10,
    "current_page": 1
  }
}
```

---

## Common Operations

### Browse Products

```bash
# List all products
curl https://api.smartdistributionbd.com/v1/products

# Search products
curl "https://api.smartdistributionbd.com/v1/search?q=diaper"

# Get by category
curl "https://api.smartdistributionbd.com/v1/products?category=1"
```

### Create Order

```bash
curl -X POST "https://api.smartdistributionbd.com/v1/orders" \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [{"product_id": 456, "quantity": 2}],
    "shipping_address": {
      "name": "John Doe",
      "phone": "+8801712345678",
      "address_line_1": "House 1, Road 1",
      "city": "Dhaka"
    },
    "payment_method": "bkash"
  }'
```

### Calculate Shipping

```bash
curl -X POST "https://api.smartdistributionbd.com/v1/shipping/calculate" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [{"product_id": 456, "quantity": 2}],
    "destination": {
      "postal_code": "1212",
      "city": "Dhaka"
    }
  }'
```

### Track Order

```bash
curl "https://api.smartdistributionbd.com/v1/shipping/track/PATHAO789012"
```

---

## SDKs and Libraries

### Python

```bash
pip install smartdistribution
```

```python
from smartdistribution import Client

client = Client(api_key='your_api_key')

# Get products
products = client.products.list()

# Create order
order = client.orders.create({
    'items': [{'product_id': 456, 'quantity': 2}],
    'shipping_address': {...}
})
```

### JavaScript

```bash
npm install @smartdistribution/api
```

```javascript
import { SmartDistributionClient } from '@smartdistribution/api';

const client = new SmartDistributionClient({
  apiKey: 'your_api_key'
});

// Get products
const products = await client.products.list();

// Create order
const order = await client.orders.create({
  items: [{ product_id: 456, quantity: 2 }],
  shipping_address: {...}
});
```

### PHP

```bash
composer require smartdistribution/api
```

```php
<?php
use SmartDistribution\Client;

$client = new Client(['api_key' => 'your_api_key']);

// Get products
$products = $client->products->list();

// Create order
$order = $client->orders->create([
    'items' => [['product_id' => 456, 'quantity' => 2]],
    'shipping_address' => [...]
]);
```

---

## Postman Collection

### Import Collection

1. Download: `Smart_Distribution_API.postman_collection.json`
2. Open Postman → File → Import
3. Select the collection file

### Environment Variables

```json
{
  "base_url": "https://api.smartdistributionbd.com/v1",
  "api_key": "your_api_key",
  "access_token": ""
}
```

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| 401 Unauthorized | Check API key or token |
| 404 Not Found | Verify endpoint URL |
| 429 Rate Limited | Reduce request frequency |
| 500 Server Error | Retry with backoff |

### Debug Mode

Add header for detailed error messages:
```
X-Debug: true
```

### Support

- Email: tech-support@smartdistributionbd.com
- Documentation: https://docs.smartdistributionbd.com

---

## Next Steps

1. **Read Full Documentation:**
   - API Reference
   - Authentication Guide
   - Error Codes

2. **Explore Integration Guides:**
   - Payment Gateways
   - Courier Services
   - Marketplace Integration

3. **Join Developer Community:**
   - Slack: #smart-distribution-dev
   - Forum: https://community.smartdistributionbd.com

4. **Check SDKs:**
   - Python
   - JavaScript
   - PHP

---

## Code Examples Repository

```
https://github.com/smartdistribution/api-examples
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial quick start guide |
