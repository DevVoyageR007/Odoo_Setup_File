# Email Service Integration Guide

## Smart Distribution E-Commerce Platform

**Document Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [SMTP Configuration](#smtp-configuration)
4. [Email Templates](#email-templates)
5. [Transactional Emails](#transactional-emails)
6. [Marketing Emails](#marketing-emails)
7. [Email Queue](#email-queue)
8. [Error Handling](#error-handling)

---

## Overview

Email service integration enables automated email notifications for order updates, marketing campaigns, and customer communications.

### Options

| Service | Use Case | Recommendation |
|---------|----------|----------------|
| **SMTP** | Basic transactional | Small volume |
| **SendGrid** | High volume | Recommended |
| **Mailgun** | Transactional | Alternative |

---

## Prerequisites

### SMTP Configuration

```json
{
  "host": "smtp.gmail.com",
  "port": 587,
  "username": "noreply@smartdistributionbd.com",
  "password": "app_password",
  "encryption": "tls",
  "from_address": "noreply@smartdistributionbd.com",
  "from_name": "Smart Distribution"
}
```

### SendGrid Configuration

```json
{
  "api_key": "SG.xxx",
  "from_email": "noreply@smartdistributionbd.com",
  "from_name": "Smart Distribution",
  "templates": {
    "order_confirmation": "d-template-id-1",
    "shipping_notification": "d-template-id-2"
  }
}
```

---

## SMTP Configuration

### Django SMTP Settings

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.sendgrid.net'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'apikey'
EMAIL_HOST_PASSWORD = os.environ.get('SENDGRID_API_KEY')
DEFAULT_FROM_EMAIL = 'noreply@smartdistributionbd.com'
```

---

## Email Templates

### Order Confirmation

**Subject:** Order Confirmation - {order_number}

**Template:**
```html
<!DOCTYPE html>
<html>
<head>
  <style>
    body { font-family: Arial, sans-serif; }
    .order-details { margin: 20px 0; }
    .total { font-weight: bold; color: #333; }
  </style>
</head>
<body>
  <h1>Thank you for your order!</h1>
  <p>Dear {{ customer_name }},</p>
  <p>Your order <strong>{{ order_number }}</strong> has been confirmed.</p>
  
  <div class="order-details">
    <h3>Order Details:</h3>
    <table>
      {% for item in items %}
      <tr>
        <td>{{ item.name }}</td>
        <td>x{{ item.quantity }}</td>
        <td>{{ item.price }} BDT</td>
      </tr>
      {% endfor %}
    </table>
    <p class="total">Total: {{ total }} BDT</p>
  </div>
  
  <p>Track your order: <a href="{{ tracking_url }}">Click here</a></p>
</body>
</html>
```

### Shipping Notification

**Subject:** Your Order is on the Way!

### Password Reset

**Subject:** Password Reset Request

---

## Transactional Emails

### Send Order Confirmation

```python
def send_order_confirmation(order):
    subject = f'Order Confirmation - {order.order_number}'
    
    context = {
        'customer_name': order.customer.name,
        'order_number': order.order_number,
        'items': order.items,
        'total': order.total,
        'tracking_url': order.tracking_url
    }
    
    html_message = render_to_string('emails/order_confirmation.html', context)
    
    send_mail(
        subject=subject,
        message='',
        html_message=html_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[order.customer.email]
    )
```

### Send Shipping Notification

```python
def send_shipping_notification(order):
    subject = f'Your Order {order.order_number} is on the Way!'
    
    context = {
        'customer_name': order.customer.name,
        'order_number': order.order_number,
        'tracking_number': order.tracking_number,
        'carrier': order.shipping.carrier,
        'tracking_url': order.shipping.tracking_url
    }
    
    html_message = render_to_string('emails/shipping_notification.html', context)
    
    send_mail(
        subject=subject,
        message='',
        html_message=html_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[order.customer.email]
    )
```

---

## Marketing Emails

### Abandoned Cart Recovery

```python
def send_abandoned_cart_email(cart):
    subject = "Don't forget your items!"
    
    context = {
        'customer_name': cart.customer.name,
        'items': cart.items,
        'cart_url': cart.recovery_url
    }
    
    html_message = render_to_string('emails/abandoned_cart.html', context)
    
    send_mail(
        subject=subject,
        message='',
        html_message=html_message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[cart.customer.email]
    )
```

### Newsletter

Use SendGrid marketing campaigns or similar service for bulk newsletters.

---

## Email Queue

### Celery Task

```python
from celery import shared_task

@shared_task(bind=True, max_retries=3)
def send_email_async(self, subject, recipient, template, context):
    try:
        html_message = render_to_string(f'emails/{template}.html', context)
        
        send_mail(
            subject=subject,
            message='',
            html_message=html_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient]
        )
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)
```

### Queue Configuration

```python
# Send email asynchronously
send_email_async.delay(
    subject='Order Confirmation',
    recipient='customer@example.com',
    template='order_confirmation',
    context={...}
)
```

---

## Error Handling

| Error | Action |
|-------|--------|
| Connection timeout | Retry with backoff |
| Authentication failed | Check credentials |
| Invalid recipient | Log and skip |
| Rate limited | Queue and retry later |

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial specification |
