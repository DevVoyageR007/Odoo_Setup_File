# sd_payment_bd Module Specification

**Document ID:** SD-BE-011  
**Version:** 1.0  
**Date:** February 8, 2026  
**Author:** Smart Distribution Technical Team  
**Project:** Smart Distribution D2C E-Commerce Website + Multi-Channel Integration  
**Status:** Approved  

---

## Table of Contents

1. [Module Overview](#1-module-overview)
2. [Supported Payment Methods](#2-supported-payment-methods)
3. [Architecture](#3-architecture)
4. [Data Models](#4-data-models)
5. [Payment Provider Implementation](#5-payment-provider-implementation)
6. [Payment Flow](#6-payment-flow)
7. [Refund Processing](#7-refund-processing)
8. [Reconciliation](#8-reconciliation)
9. [Security](#9-security)
10. [Testing](#10-testing)

---

## 1. Module Overview

### 1.1 Purpose

The `sd_payment_bd` module integrates Bangladesh-specific payment gateways into the Smart Distribution E-Commerce platform, supporting bKash, Nagad, SSLCommerz, and Cash on Delivery.

### 1.2 Key Features

- bKash Merchant API integration
- Nagad Merchant API integration
- SSLCommerz payment gateway
- Cash on Delivery support
- Payment retry mechanism
- Automatic reconciliation
- Refund processing

---

## 2. Supported Payment Methods

### 2.1 Payment Options

| Method | Type | Real-time | Refund Support | Priority |
|--------|------|-----------|----------------|----------|
| bKash | Mobile Wallet | Yes | Yes | P1 |
| Nagad | Mobile Wallet | Yes | Yes | P1 |
| SSLCommerz | Aggregator | Yes | Yes | P1 |
| COD | Cash | No | N/A | P1 |

---

## 3. Architecture

### 3.1 Payment Provider Pattern

```python
class PaymentProvider(models.Model):
    _inherit = 'payment.provider'
    
    code = fields.Selection(selection_add=[
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('cod', 'Cash on Delivery'),
    ])
```

---

## 4. Data Models

### 4.1 Payment Transaction

```python
class PaymentTransactionBD(models.Model):
    _name = 'payment.transaction.bd'
    _description = 'Bangladesh Payment Transaction'
    
    reference = fields.Char(string='Reference', required=True)
    provider = fields.Selection([
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('cod', 'COD'),
    ], required=True)
    
    amount = fields.Monetary(string='Amount', required=True)
    currency_id = fields.Many2one('res.currency', required=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('authorized', 'Authorized'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
        ('error', 'Error'),
    ], default='draft')
    
    # Provider-specific fields
    bkash_payment_id = fields.Char()
    bkash_trx_id = fields.Char()
    nagad_payment_ref = fields.Char()
    sslcommerz_session_key = fields.Char()
    
    # Relations
    sale_order_ids = fields.Many2many('sale.order')
    
    # Timestamps
    initiated_at = fields.Datetime()
    completed_at = fields.Datetime()
```

---

## 5. Payment Provider Implementation

### 5.1 bKash Implementation

```python
class BkashPaymentProvider(models.Model):
    _inherit = 'payment.provider'
    
    def bkash_create_payment(self, transaction):
        """Create bKash payment"""
        import requests
        
        token = self._bkash_get_token()
        
        response = requests.post(
            f'{self.bkash_base_url}/create',
            headers={'Authorization': f'Bearer {token}'},
            json={
                'amount': transaction.amount,
                'currency': 'BDT',
                'intent': 'sale',
                'merchantInvoiceNumber': transaction.reference,
            },
            timeout=30
        )
        
        data = response.json()
        
        if data.get('transactionStatus') == 'Initiated':
            transaction.bkash_payment_id = data['paymentID']
            transaction.state = 'pending'
            return data['bkashURL']
        
        raise ValidationError('Failed to create bKash payment')
    
    def bkash_execute_payment(self, transaction, payer_reference):
        """Execute bKash payment after customer confirmation"""
        import requests
        
        token = self._bkash_get_token()
        
        response = requests.post(
            f'{self.bkash_base_url}/execute',
            headers={'Authorization': f'Bearer {token}'},
            json={'paymentID': transaction.bkash_payment_id},
            timeout=30
        )
        
        data = response.json()
        
        if data.get('transactionStatus') == 'Completed':
            transaction.write({
                'state': 'done',
                'bkash_trx_id': data['trxID'],
                'completed_at': fields.Datetime.now(),
            })
            
            # Confirm order
            for order in transaction.sale_order_ids:
                order.action_confirm_payment()
        else:
            transaction.state = 'error'
            raise ValidationError('Payment execution failed')
```

### 5.2 SSLCommerz Implementation

```python
class SSLCommerzProvider(models.Model):
    _inherit = 'payment.provider'
    
    def sslcommerz_initiate(self, transaction):
        """Initiate SSLCommerz payment"""
        import requests
        
        payload = {
            'store_id': self.sslcommerz_store_id,
            'store_passwd': self.sslcommerz_store_password,
            'total_amount': transaction.amount,
            'currency': 'BDT',
            'tran_id': transaction.reference,
            'success_url': f'{self.base_url}/payment/success',
            'fail_url': f'{self.base_url}/payment/fail',
            'cancel_url': f'{self.base_url}/payment/cancel',
            'cus_name': transaction.partner_id.name,
            'cus_email': transaction.partner_id.email,
            'cus_phone': transaction.partner_id.phone,
        }
        
        response = requests.post(
            f'{self.sslcommerz_base_url}/gwprocess/v4/api.php',
            data=payload,
            timeout=30
        )
        
        data = response.json()
        
        if data['status'] == 'SUCCESS':
            transaction.sslcommerz_session_key = data['sessionkey']
            transaction.state = 'pending'
            return data['GatewayPageURL']
        
        raise ValidationError('Failed to initiate SSLCommerz payment')
```

---

## 6. Payment Flow

### 6.1 Online Payment Flow

```
Customer Checkout
       │
       ▼
┌──────────────┐
│ Initiate     │
│ Payment      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Redirect to  │
│ Gateway      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Customer     │
│ Completes    │
│ Payment      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Webhook/     │
│ IPN Received │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Validate &   │
│ Confirm      │
└──────┬───────┘
       │
       ▼
   Complete
```

---

## 7. Refund Processing

### 7.1 Refund Implementation

```python
def action_refund(self, amount=None):
    """Process refund"""
    self.ensure_one()
    
    if self.state != 'done':
        raise ValidationError('Only completed payments can be refunded')
    
    refund_amount = amount or self.amount
    
    if self.provider == 'bkash':
        return self._bkash_refund(refund_amount)
    elif self.provider == 'nagad':
        return self._nagad_refund(refund_amount)
    elif self.provider == 'sslcommerz':
        return self._sslcommerz_refund(refund_amount)

def _bkash_refund(self, amount):
    """Process bKash refund"""
    import requests
    
    token = self._bkash_get_token()
    
    response = requests.post(
        f'{self.bkash_base_url}/payment/refund',
        headers={'Authorization': f'Bearer {token}'},
        json={
            'paymentID': self.bkash_payment_id,
            'trxID': self.bkash_trx_id,
            'amount': amount,
        },
        timeout=30
    )
    
    if response.json().get('transactionStatus') == 'Completed':
        self.state = 'refunded'
        return True
    
    return False
```

---

## 8. Reconciliation

### 8.1 Daily Reconciliation

```python
class PaymentReconciliation(models.Model):
    _name = 'payment.reconciliation'
    
    date = fields.Date(required=True)
    provider = fields.Selection([...])
    
    expected_amount = fields.Monetary()
    received_amount = fields.Monetary()
    difference = fields.Monetary(compute='_compute_difference')
    
    transaction_count = fields.Integer()
    matched_count = fields.Integer()
    unmatched_count = fields.Integer()
```

---

## 9. Security

### 9.1 Webhook Verification

```python
def verify_sslcommerz_webhook(self, payload, signature):
    """Verify SSLCommerz webhook signature"""
    import hmac
    import hashlib
    
    expected = hmac.new(
        self.sslcommerz_store_password.encode(),
        payload.encode(),
        hashlib.sha256
    ).hexdigest()
    
    return hmac.compare_digest(expected, signature)
```

---

## 10. Testing

### 10.1 Payment Flow Tests

```python
class TestPaymentBD(TransactionCase):
    def test_bkash_payment_flow(self):
        """Test bKash payment flow"""
        transaction = self.env['payment.transaction.bd'].create({
            'reference': 'TEST001',
            'provider': 'bkash',
            'amount': 1000.0,
        })
        
        # Test payment creation
        url = transaction.provider_id.bkash_create_payment(transaction)
        self.assertTrue(url)
        self.assertEqual(transaction.state, 'pending')
```

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Feb 8, 2026 | Technical Team | Initial document |

---

*End of sd_payment_bd Module Specification*
