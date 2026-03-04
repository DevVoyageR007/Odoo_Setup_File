# Analytics Integration Guide (Google Analytics 4)

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [GA4 Configuration](#ga4-configuration)
4. [Event Tracking](#event-tracking)
5. [E-commerce Events](#e-commerce-events)
6. [Custom Events](#custom-events)
7. [User Properties](#user-properties)
8. [Server-Side Tracking](#server-side-tracking)
9. [Reporting](#reporting)

---

## Overview

Google Analytics 4 (GA4) integration provides comprehensive analytics for the Smart Distribution E-Commerce platform, tracking user behavior, conversions, and e-commerce metrics.

### Key Metrics

- User acquisition and engagement
- Conversion rates
- Revenue tracking
- Product performance
- Shopping behavior

---

## Prerequisites

### Requirements

1. **Google Analytics Account:** With GA4 property
2. **Measurement ID:** G-XXXXXXXXXX
3. **API Credentials:** For server-side tracking (optional)
4. **Google Tag Manager:** Recommended for tag management

### Configuration

```json
{
  "measurement_id": "G-ABC123DEF4",
  "api_secret": "your_api_secret",
  "debug_mode": false
}
```

---

## GA4 Configuration

### GTM Installation

```html
<!-- Google Tag Manager -->
<script>
(function(w,d,s,l,i){
  w[l]=w[l]||[];
  w[l].push({'gtm.start': new Date().getTime(), event:'gtm.js'});
  var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';
  j.async=true;
  j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;
  f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-XXXXXX');
</script>
<!-- End Google Tag Manager -->
```

### gtag.js Direct Installation

```html
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ABC123DEF4"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-ABC123DEF4', {
    'send_page_view': true,
    'currency': 'BDT'
  });
</script>
```

---

## Event Tracking

### Automatic Events

GA4 automatically tracks:
- `page_view`
- `scroll`
- `click`
- `file_download`

### Enhanced E-commerce Events

Enable enhanced measurement in GA4 settings for:
- Page views
- Scrolls
- Outbound clicks
- Site search
- Form interactions

---

## E-commerce Events

### Product View

```javascript
gtag('event', 'view_item', {
  currency: 'BDT',
  value: 850.00,
  items: [{
    item_id: 'NAN-DBL-S4-50',
    item_name: 'Nannys Baby Diapers Size 4',
    item_category: 'Baby Care',
    item_brand: 'Nannys',
    price: 850.00,
    currency: 'BDT'
  }]
});
```

### Add to Cart

```javascript
gtag('event', 'add_to_cart', {
  currency: 'BDT',
  value: 1700.00,
  items: [{
    item_id: 'NAN-DBL-S4-50',
    item_name: 'Nannys Baby Diapers Size 4',
    item_category: 'Baby Care',
    price: 850.00,
    quantity: 2
  }]
});
```

### Begin Checkout

```javascript
gtag('event', 'begin_checkout', {
  currency: 'BDT',
  value: 1834.50,
  items: [...]
});
```

### Purchase

```javascript
gtag('event', 'purchase', {
  transaction_id: 'SD-20260208-0001',
  value: 1834.50,
  currency: 'BDT',
  tax: 244.50,
  shipping: 60.00,
  items: [{
    item_id: 'NAN-DBL-S4-50',
    item_name: 'Nannys Baby Diapers Size 4',
    item_category: 'Baby Care',
    price: 850.00,
    quantity: 2
  }]
});
```

### Refund

```javascript
gtag('event', 'refund', {
  transaction_id: 'SD-20260208-0001',
  value: 1834.50,
  currency: 'BDT'
});
```

---

## Custom Events

### User Registration

```javascript
gtag('event', 'sign_up', {
  method: 'email' // or 'google', 'facebook'
});
```

### OTP Verification

```javascript
gtag('event', 'otp_verified', {
  method: 'sms'
});
```

### Search

```javascript
gtag('event', 'search', {
  search_term: 'baby diapers'
});
```

### Add to Wishlist

```javascript
gtag('event', 'add_to_wishlist', {
  currency: 'BDT',
  value: 850.00,
  items: [...]
});
```

---

## User Properties

### Set User Properties

```javascript
gtag('set', 'user_properties', {
  customer_tier: 'gold',
  customer_id: '123',
  preferred_language: 'bn'
});
```

### User ID

```javascript
gtag('config', 'G-ABC123DEF4', {
  'user_id': 'customer_123'
});
```

---

## Server-Side Tracking

### Measurement Protocol

```python
import requests

def send_ga4_event(event_name, params, client_id):
    url = 'https://www.google-analytics.com/mp/collect'
    
    payload = {
        'client_id': client_id,
        'events': [{
            'name': event_name,
            'params': params
        }]
    }
    
    response = requests.post(
        f'{url}?measurement_id=G-ABC123DEF4&api_secret=API_SECRET',
        json=payload
    )
    return response.status_code == 204

# Example: Send purchase event from server
def track_server_purchase(order):
    params = {
        'transaction_id': order.order_number,
        'value': order.total,
        'currency': 'BDT',
        'items': [{
            'item_id': item.product.sku,
            'item_name': item.product.name,
            'price': item.price,
            'quantity': item.quantity
        } for item in order.items]
    }
    
    send_ga4_event('purchase', params, order.customer.ga_client_id)
```

---

## Reporting

### Key Reports

1. **E-commerce Overview:** Revenue, transactions, AOV
2. **Shopping Behavior:** Funnel analysis
3. **Product Performance:** Sales by product
4. **User Acquisition:** Traffic sources
5. **Retention:** User engagement

### Custom Reports

- Order completion rate
- Payment method usage
- Delivery zone performance
- Channel comparison

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
