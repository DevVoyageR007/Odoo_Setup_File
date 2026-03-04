# PAYMENT GATEWAY INTEGRATION SPECIFICATION
## Smart Distribution ERP Implementation
### INT-002 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | INT-002 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | Technical & Security Review |
| Estimated Implementation Effort | 200 Person-Hours |

---

## TABLE OF CONTENTS

1. [Integration Overview](#1-integration-overview)
2. [bKash Integration](#2-bkash-integration)
3. [Nagad Integration](#3-nagad-integration)
4. [Data Models](#4-data-models)
5. [Security Specifications](#5-security-specifications)
6. [Reconciliation Process](#6-reconciliation-process)
7. [Testing Requirements](#7-testing-requirements)
8. [Implementation Guidelines](#8-implementation-guidelines)

---

## 1. INTEGRATION OVERVIEW

### 1.1 Payment Gateways to Integrate

| Gateway | Type | Priority | Use Case |
|---------|------|----------|----------|
| bKash | Mobile Financial Service | Primary | Customer payments, Collections |
| Nagad | Mobile Financial Service | Secondary | Alternate payment option |

### 1.2 Integration Objectives

| Objective | Target Metric |
|-----------|--------------|
| Transaction success rate | 99% |
| Payment confirmation time | < 5 seconds |
| Reconciliation accuracy | 100% |
| Refund processing time | < 24 hours |

### 1.3 Transaction Flow Overview

```
Customer                    ERP                      Payment Gateway
   │                         │                             │
   │  1. Select Payment      │                             │
   │  ─────────────────────> │                             │
   │                         │  2. Create Payment          │
   │                         │  ────────────────────────> │
   │                         │                             │
   │                         │  3. Payment ID              │
   │                         │  <──────────────────────── │
   │                         │                             │
   │  4. Redirect to Gateway │                             │
   │  <───────────────────── │                             │
   │                         │                             │
   │  5. Authorize Payment   │                             │
   │  ─────────────────────────────────────────────────> │
   │                         │                             │
   │  6. Payment Authorized  │                             │
   │  <───────────────────────────────────────────────── │
   │                         │                             │
   │  7. Callback with Result│                             │
   │  ─────────────────────> │                             │
   │                         │  8. Execute Payment         │
   │                         │  ────────────────────────> │
   │                         │                             │
   │                         │  9. Payment Complete        │
   │                         │  <──────────────────────── │
   │                         │                             │
   │  10. Confirmation       │                             │
   │  <───────────────────── │                             │
```

---

## 2. BKASH INTEGRATION

### 2.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Provider | bKash Limited |
| Service Type | Mobile Financial Service (MFS) |
| Developer Portal | https://developer.bka.sh/ |
| API Type | REST (JSON) |
| Authentication | Token-based (app_key, app_secret) |

### 2.2 Environment URLs

| Environment | Base URL |
|-------------|----------|
| Sandbox | https://tokenized.sandbox.bka.sh/v1.2.0-beta |
| Production | https://tokenized.pay.bka.sh/v1.2.0-beta |

### 2.3 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/tokenized/checkout/token/grant` | POST | Get access token |
| `/tokenized/checkout/token/refresh` | POST | Refresh access token |
| `/tokenized/checkout/create` | POST | Create payment |
| `/tokenized/checkout/execute` | POST | Execute payment |
| `/tokenized/checkout/payment/status` | GET | Query payment status |
| `/tokenized/checkout/payment/refund` | POST | Refund payment |
| `/tokenized/checkout/payment/search` | GET | Search transactions |

### 2.4 Authentication

#### 2.4.1 Credential Structure

| Credential | Description | Storage |
|------------|-------------|---------|
| app_key | Application identifier | Encrypted field |
| app_secret | Application secret | Encrypted field |
| username | Merchant username | Encrypted field |
| password | Merchant password | Encrypted field |

#### 2.4.2 Token Grant API

```python
def get_bkash_token(self):
    """
    Get access token from bKash
    Token valid for 1 hour
    """
    url = f"{self.base_url}/tokenized/checkout/token/grant"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'username': self.username,
        'password': self.password
    }

    payload = {
        'app_key': self.app_key,
        'app_secret': self.app_secret
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()

    data = response.json()
    return {
        'id_token': data['id_token'],
        'token_type': data['token_type'],
        'expires_in': data['expires_in'],  # 3600 seconds
        'refresh_token': data['refresh_token']
    }
```

#### 2.4.3 Token Refresh API

```python
def refresh_bkash_token(self, refresh_token):
    """
    Refresh access token before expiry
    """
    url = f"{self.base_url}/tokenized/checkout/token/refresh"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'username': self.username,
        'password': self.password
    }

    payload = {
        'app_key': self.app_key,
        'app_secret': self.app_secret,
        'refresh_token': refresh_token
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    return response.json()
```

### 2.5 Payment Flow APIs

#### 2.5.1 Create Payment

```python
def create_bkash_payment(self, order):
    """
    Create payment request
    Returns paymentID for checkout
    """
    url = f"{self.base_url}/tokenized/checkout/create"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'{self.token_type} {self.id_token}',
        'X-APP-Key': self.app_key
    }

    payload = {
        'mode': '0011',  # Checkout URL
        'payerReference': order.partner_id.phone or str(order.partner_id.id),
        'callbackURL': f'{self.callback_base_url}/payment/bkash/callback',
        'amount': str(order.amount_total),
        'currency': 'BDT',
        'intent': 'sale',
        'merchantInvoiceNumber': order.name
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()

    data = response.json()
    """
    Response:
    {
        "paymentID": "TR0011Xxxxxxxxxx",
        "bkashURL": "https://payment.sandbox.bka.sh/...",
        "callbackURL": "https://...",
        "successCallbackURL": "...",
        "failureCallbackURL": "...",
        "cancelledCallbackURL": "...",
        "amount": "570.00",
        "intent": "sale",
        "currency": "BDT",
        "paymentCreateTime": "2026-02-04T10:30:00:000 GMT+0600",
        "transactionStatus": "Initiated",
        "merchantInvoiceNumber": "SO-2026-0001"
    }
    """
    return data
```

#### 2.5.2 Execute Payment

```python
def execute_bkash_payment(self, payment_id):
    """
    Execute payment after customer authorization
    Called from callback
    """
    url = f"{self.base_url}/tokenized/checkout/execute"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'{self.token_type} {self.id_token}',
        'X-APP-Key': self.app_key
    }

    payload = {
        'paymentID': payment_id
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()

    data = response.json()
    """
    Success Response:
    {
        "paymentID": "TR0011Xxxxxxxxxx",
        "trxID": "XXXXXXXXXX",
        "transactionStatus": "Completed",
        "amount": "570.00",
        "currency": "BDT",
        "intent": "sale",
        "paymentExecuteTime": "2026-02-04T10:35:00:000 GMT+0600",
        "merchantInvoiceNumber": "SO-2026-0001",
        "payerReference": "01712345678",
        "customerMsisdn": "01712345678",
        "statusCode": "0000",
        "statusMessage": "Successful"
    }
    """
    return data
```

#### 2.5.3 Query Payment Status

```python
def query_bkash_payment(self, payment_id):
    """
    Query payment status
    Use for verification and reconciliation
    """
    url = f"{self.base_url}/tokenized/checkout/payment/status"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'{self.token_type} {self.id_token}',
        'X-APP-Key': self.app_key
    }

    params = {
        'paymentID': payment_id
    }

    response = requests.get(url, headers=headers, params=params, timeout=30)
    return response.json()
```

#### 2.5.4 Refund Payment

```python
def refund_bkash_payment(self, payment_id, trx_id, amount, reason):
    """
    Refund a completed payment
    Can be full or partial refund
    """
    url = f"{self.base_url}/tokenized/checkout/payment/refund"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'{self.token_type} {self.id_token}',
        'X-APP-Key': self.app_key
    }

    payload = {
        'paymentID': payment_id,
        'trxID': trx_id,
        'amount': str(amount),
        'reason': reason,
        'sku': 'refund'
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    return response.json()
```

### 2.6 Callback Handling

```python
from odoo import http
from odoo.http import request


class BkashCallbackController(http.Controller):

    @http.route('/payment/bkash/callback', type='http', auth='public', methods=['GET'], csrf=False)
    def bkash_callback(self, **kwargs):
        """
        Handle bKash payment callback

        URL Parameters:
        - paymentID: Payment identifier
        - status: success/failure/cancel
        """
        payment_id = kwargs.get('paymentID')
        status = kwargs.get('status')

        # Get payment transaction
        transaction = request.env['payment.transaction'].sudo().search([
            ('provider_reference', '=', payment_id),
            ('provider_code', '=', 'bkash')
        ], limit=1)

        if not transaction:
            return request.redirect('/payment/status?error=Transaction not found')

        if status == 'success':
            # Execute payment
            gateway = request.env['payment.gateway.config'].sudo().search([
                ('provider', '=', 'bkash'),
                ('active', '=', True)
            ], limit=1)

            connector = BkashConnector(gateway)
            result = connector.execute_bkash_payment(payment_id)

            if result.get('transactionStatus') == 'Completed':
                transaction.write({
                    'state': 'done',
                    'acquirer_reference': result.get('trxID'),
                    'date': fields.Datetime.now()
                })
                # Confirm sale order payment
                transaction._post_process_after_done()
                return request.redirect(f'/payment/status?status=success&ref={transaction.reference}')
            else:
                transaction.write({
                    'state': 'error',
                    'state_message': result.get('statusMessage')
                })
                return request.redirect(f'/payment/status?status=failed&error={result.get("statusMessage")}')

        elif status == 'cancel':
            transaction.write({
                'state': 'cancel',
                'state_message': 'Payment cancelled by customer'
            })
            return request.redirect('/payment/status?status=cancelled')

        else:  # failure
            transaction.write({
                'state': 'error',
                'state_message': 'Payment failed'
            })
            return request.redirect('/payment/status?status=failed')
```

### 2.7 bKash Status Codes

| Status Code | Message | Description |
|-------------|---------|-------------|
| 0000 | Successful | Transaction successful |
| 0011 | Invalid amount | Amount not in valid range |
| 0100 | Invalid payerReference | Invalid customer reference |
| 0200 | Invalid invoice number | Duplicate or invalid invoice |
| 0409 | Duplicate transaction | Same transaction attempted |
| 2001 | Invalid app_key | Authentication failed |
| 2002 | Invalid token | Token expired or invalid |
| 2023 | Unauthorized merchant | Merchant not authorized |
| 2029 | Invalid amount | Amount validation failed |
| 2034 | Transaction failed | Generic failure |
| 2062 | Invalid wallet | Customer wallet issue |

---

## 3. NAGAD INTEGRATION

### 3.1 Platform Overview

| Attribute | Details |
|-----------|---------|
| Provider | Nagad (Bangladesh Post Office) |
| Service Type | Mobile Financial Service (MFS) |
| API Type | REST (JSON) |
| Authentication | Public/Private Key Encryption |

### 3.2 Environment URLs

| Environment | Base URL |
|-------------|----------|
| Sandbox | http://sandbox.mynagad.com:10080/remote-payment-gateway-1.0 |
| Production | https://api.mynagad.com/api/dfs |

### 3.3 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/check-out/initialize/{merchantId}/{orderId}` | GET | Initialize payment |
| `/check-out/complete/{paymentRefId}` | POST | Complete payment |
| `/verify/payment/{paymentRefId}` | GET | Verify payment |
| `/refund` | POST | Refund payment |

### 3.4 Authentication

#### 3.4.1 Credential Structure

| Credential | Description |
|------------|-------------|
| Merchant ID | Unique merchant identifier |
| Merchant Private Key | For signing requests |
| Merchant Public Key | For verification |
| Nagad Public Key | For encrypting sensitive data |

#### 3.4.2 Request Signing

```python
import base64
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Cipher import PKCS1_v1_5
import json


class NagadCrypto:
    """
    Cryptographic utilities for Nagad API
    """

    def __init__(self, merchant_private_key, merchant_public_key, nagad_public_key):
        self.private_key = RSA.import_key(merchant_private_key)
        self.public_key = RSA.import_key(merchant_public_key)
        self.nagad_public_key = RSA.import_key(nagad_public_key)

    def generate_signature(self, data):
        """Generate RSA signature for data"""
        data_string = json.dumps(data) if isinstance(data, dict) else data
        hash_obj = SHA256.new(data_string.encode())
        signature = pkcs1_15.new(self.private_key).sign(hash_obj)
        return base64.b64encode(signature).decode()

    def encrypt_sensitive_data(self, data):
        """Encrypt sensitive data with Nagad public key"""
        data_string = json.dumps(data) if isinstance(data, dict) else data
        cipher = PKCS1_v1_5.new(self.nagad_public_key)
        encrypted = cipher.encrypt(data_string.encode())
        return base64.b64encode(encrypted).decode()

    def decrypt_response(self, encrypted_data):
        """Decrypt response with merchant private key"""
        cipher = PKCS1_v1_5.new(self.private_key)
        decrypted = cipher.decrypt(base64.b64decode(encrypted_data), None)
        return json.loads(decrypted.decode())
```

### 3.5 Payment Flow APIs

#### 3.5.1 Initialize Payment

```python
def initialize_nagad_payment(self, order):
    """
    Initialize Nagad payment
    Step 1 of payment flow
    """
    merchant_id = self.merchant_id
    order_id = order.name.replace('-', '')  # No hyphens allowed
    date_time = datetime.now().strftime('%Y%m%d%H%M%S')

    # Sensitive data to encrypt
    sensitive_data = {
        'merchantId': merchant_id,
        'datetime': date_time,
        'orderId': order_id,
        'challenge': self._generate_challenge()
    }

    # Generate signature
    signature = self.crypto.generate_signature(sensitive_data)

    # Encrypt sensitive data
    encrypted_data = self.crypto.encrypt_sensitive_data(sensitive_data)

    url = f"{self.base_url}/check-out/initialize/{merchant_id}/{order_id}"

    headers = {
        'Content-Type': 'application/json',
        'X-KM-Api-Version': 'v-0.2.0',
        'X-KM-IP-V4': self._get_server_ip(),
        'X-KM-Client-Type': 'PC_WEB'
    }

    payload = {
        'accountNumber': merchant_id,
        'dateTime': date_time,
        'sensitiveData': encrypted_data,
        'signature': signature
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response_data = response.json()

    """
    Response:
    {
        "sensitiveData": "encrypted_response",
        "signature": "response_signature"
    }
    """

    # Decrypt response
    decrypted = self.crypto.decrypt_response(response_data['sensitiveData'])
    """
    Decrypted:
    {
        "paymentReferenceId": "MDxxxxxxxx",
        "challenge": "challenge_from_nagad",
        "acceptDateTime": "2026-02-04T10:30:00"
    }
    """
    return decrypted


def _generate_challenge(self):
    """Generate random challenge for request"""
    import secrets
    return secrets.token_hex(16)
```

#### 3.5.2 Complete Payment

```python
def complete_nagad_payment(self, payment_ref_id, order, challenge):
    """
    Complete Nagad payment
    Step 2: After customer authorization
    """
    # Sensitive data
    sensitive_data = {
        'merchantId': self.merchant_id,
        'orderId': order.name.replace('-', ''),
        'currencyCode': '050',  # BDT
        'amount': str(order.amount_total),
        'challenge': challenge
    }

    # Additional merchant callback info
    additional_data = {
        'merchantCallbackURL': f'{self.callback_base_url}/payment/nagad/callback'
    }

    signature = self.crypto.generate_signature(sensitive_data)
    encrypted_data = self.crypto.encrypt_sensitive_data(sensitive_data)

    url = f"{self.base_url}/check-out/complete/{payment_ref_id}"

    headers = {
        'Content-Type': 'application/json',
        'X-KM-Api-Version': 'v-0.2.0',
        'X-KM-IP-V4': self._get_server_ip(),
        'X-KM-Client-Type': 'PC_WEB'
    }

    payload = {
        'sensitiveData': encrypted_data,
        'signature': signature,
        'merchantCallbackURL': additional_data['merchantCallbackURL']
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response_data = response.json()

    """
    Response contains:
    - callBackUrl: URL to redirect customer
    - status: Success/Failed
    """
    return response_data
```

#### 3.5.3 Verify Payment

```python
def verify_nagad_payment(self, payment_ref_id):
    """
    Verify payment status
    Use for reconciliation
    """
    url = f"{self.base_url}/verify/payment/{payment_ref_id}"

    headers = {
        'Content-Type': 'application/json',
        'X-KM-Api-Version': 'v-0.2.0',
        'X-KM-IP-V4': self._get_server_ip(),
        'X-KM-Client-Type': 'PC_WEB'
    }

    response = requests.get(url, headers=headers, timeout=30)
    return response.json()

    """
    Response:
    {
        "merchantId": "xxxxxxxxx",
        "orderId": "SO20260001",
        "paymentRefId": "MDxxxxxxxx",
        "amount": "570.00",
        "clientMobileNo": "01712345678",
        "merchantMobileNo": "01xxxxxxxxx",
        "orderDateTime": "2026-02-04T10:30:00",
        "issuerPaymentDateTime": "2026-02-04T10:35:00",
        "issuerPaymentRefNo": "xxxxxxxx",
        "additionalMerchantInfo": null,
        "status": "Success",
        "statusCode": "000"
    }
    """
```

### 3.6 Callback Handling

```python
class NagadCallbackController(http.Controller):

    @http.route('/payment/nagad/callback', type='http', auth='public', methods=['GET', 'POST'], csrf=False)
    def nagad_callback(self, **kwargs):
        """
        Handle Nagad payment callback

        Parameters:
        - payment_ref_id: Payment reference
        - status: Success/Failed/Cancelled
        - status_code: Numeric status code
        - message: Status message
        """
        payment_ref_id = kwargs.get('payment_ref_id')
        status = kwargs.get('status')

        transaction = request.env['payment.transaction'].sudo().search([
            ('provider_reference', '=', payment_ref_id),
            ('provider_code', '=', 'nagad')
        ], limit=1)

        if not transaction:
            return request.redirect('/payment/status?error=Transaction not found')

        if status == 'Success':
            # Verify payment
            gateway = request.env['payment.gateway.config'].sudo().search([
                ('provider', '=', 'nagad'),
                ('active', '=', True)
            ], limit=1)

            connector = NagadConnector(gateway)
            verification = connector.verify_nagad_payment(payment_ref_id)

            if verification.get('status') == 'Success':
                transaction.write({
                    'state': 'done',
                    'acquirer_reference': verification.get('issuerPaymentRefNo'),
                    'date': fields.Datetime.now()
                })
                transaction._post_process_after_done()
                return request.redirect(f'/payment/status?status=success')
            else:
                transaction.write({
                    'state': 'error',
                    'state_message': verification.get('message')
                })
                return request.redirect(f'/payment/status?status=failed')

        else:
            transaction.write({
                'state': 'error' if status == 'Failed' else 'cancel',
                'state_message': kwargs.get('message', status)
            })
            return request.redirect(f'/payment/status?status={status.lower()}')
```

---

## 4. DATA MODELS

### 4.1 Payment Gateway Configuration

```python
class PaymentGatewayConfig(models.Model):
    _name = 'payment.gateway.config'
    _description = 'Payment Gateway Configuration'
    _inherit = ['mail.thread']

    name = fields.Char(
        string='Name',
        required=True
    )
    provider = fields.Selection([
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
    ], string='Provider', required=True)

    active = fields.Boolean(
        string='Active',
        default=True
    )

    # Environment
    environment = fields.Selection([
        ('sandbox', 'Sandbox'),
        ('production', 'Production')
    ], string='Environment', default='sandbox', required=True)

    # URLs
    base_url = fields.Char(
        string='API Base URL',
        compute='_compute_base_url',
        store=True
    )
    callback_base_url = fields.Char(
        string='Callback Base URL',
        required=True,
        help='Your server URL for callbacks'
    )

    # bKash Credentials
    bkash_app_key = fields.Char(
        string='bKash App Key',
        groups='account.group_account_manager'
    )
    bkash_app_secret = fields.Char(
        string='bKash App Secret',
        groups='account.group_account_manager'
    )
    bkash_username = fields.Char(
        string='bKash Username',
        groups='account.group_account_manager'
    )
    bkash_password = fields.Char(
        string='bKash Password',
        groups='account.group_account_manager'
    )

    # Nagad Credentials
    nagad_merchant_id = fields.Char(
        string='Nagad Merchant ID',
        groups='account.group_account_manager'
    )
    nagad_private_key = fields.Text(
        string='Nagad Private Key',
        groups='account.group_account_manager'
    )
    nagad_public_key = fields.Text(
        string='Nagad Public Key',
        groups='account.group_account_manager'
    )
    nagad_pg_public_key = fields.Text(
        string='Nagad PG Public Key',
        groups='account.group_account_manager'
    )

    # Token Management (bKash)
    access_token = fields.Char(
        string='Access Token',
        readonly=True
    )
    token_expiry = fields.Datetime(
        string='Token Expiry',
        readonly=True
    )
    refresh_token = fields.Char(
        string='Refresh Token',
        readonly=True
    )

    # Statistics
    transaction_count = fields.Integer(
        compute='_compute_statistics'
    )
    success_rate = fields.Float(
        compute='_compute_statistics'
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    @api.depends('provider', 'environment')
    def _compute_base_url(self):
        urls = {
            'bkash': {
                'sandbox': 'https://tokenized.sandbox.bka.sh/v1.2.0-beta',
                'production': 'https://tokenized.pay.bka.sh/v1.2.0-beta'
            },
            'nagad': {
                'sandbox': 'http://sandbox.mynagad.com:10080/remote-payment-gateway-1.0',
                'production': 'https://api.mynagad.com/api/dfs'
            }
        }
        for config in self:
            if config.provider and config.environment:
                config.base_url = urls.get(config.provider, {}).get(config.environment, '')

    def _compute_statistics(self):
        for config in self:
            transactions = self.env['payment.transaction'].search([
                ('payment_gateway_id', '=', config.id)
            ])
            config.transaction_count = len(transactions)
            if transactions:
                successful = len(transactions.filtered(lambda t: t.state == 'done'))
                config.success_rate = (successful / len(transactions)) * 100
            else:
                config.success_rate = 0

    def action_test_connection(self):
        """Test API connection"""
        self.ensure_one()
        if self.provider == 'bkash':
            connector = BkashConnector(self)
            try:
                token = connector.get_bkash_token()
                self.write({
                    'access_token': token['id_token'],
                    'token_expiry': fields.Datetime.now() + timedelta(seconds=token['expires_in']),
                    'refresh_token': token.get('refresh_token')
                })
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': 'Success',
                        'message': 'bKash connection successful',
                        'type': 'success'
                    }
                }
            except Exception as e:
                raise UserError(f'Connection failed: {str(e)}')
        elif self.provider == 'nagad':
            # Test Nagad connection
            pass


class PaymentTransaction(models.Model):
    _name = 'payment.transaction'
    _description = 'Payment Transaction'
    _inherit = ['mail.thread']
    _order = 'create_date desc'

    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        default='New'
    )

    # Gateway Reference
    payment_gateway_id = fields.Many2one(
        'payment.gateway.config',
        string='Payment Gateway',
        required=True
    )
    provider_code = fields.Selection(
        related='payment_gateway_id.provider',
        store=True
    )

    # Provider References
    provider_reference = fields.Char(
        string='Provider Payment ID',
        help='Payment ID from gateway (paymentID for bKash, paymentRefId for Nagad)'
    )
    acquirer_reference = fields.Char(
        string='Transaction ID',
        help='Transaction ID from gateway (trxID for bKash, issuerPaymentRefNo for Nagad)'
    )

    # Order Reference
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sale Order'
    )
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice'
    )

    # Amount
    amount = fields.Monetary(
        string='Amount',
        currency_field='currency_id',
        required=True
    )
    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    # Customer
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer'
    )
    customer_phone = fields.Char(
        string='Customer Phone'
    )

    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('authorized', 'Authorized'),
        ('done', 'Completed'),
        ('cancel', 'Cancelled'),
        ('error', 'Error'),
        ('refunded', 'Refunded')
    ], string='Status', default='draft', tracking=True)

    state_message = fields.Text(
        string='Status Message'
    )

    # Timestamps
    date = fields.Datetime(
        string='Transaction Date'
    )

    # Refund
    is_refund = fields.Boolean(
        string='Is Refund',
        default=False
    )
    refund_transaction_id = fields.Many2one(
        'payment.transaction',
        string='Original Transaction'
    )

    # Company
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('payment.transaction') or 'New'
        return super().create(vals)

    def _post_process_after_done(self):
        """Process after successful payment"""
        self.ensure_one()

        # Confirm sale order if linked
        if self.sale_order_id and self.sale_order_id.state == 'draft':
            self.sale_order_id.action_confirm()

        # Register payment against invoice if linked
        if self.invoice_id and self.invoice_id.state == 'posted':
            self._register_payment()

    def _register_payment(self):
        """Register payment in accounting"""
        payment_method = self.env.ref('account.account_payment_method_manual_in')
        journal = self.env['account.journal'].search([
            ('type', '=', 'bank'),
            ('company_id', '=', self.company_id.id)
        ], limit=1)

        payment = self.env['account.payment'].create({
            'payment_type': 'inbound',
            'partner_type': 'customer',
            'partner_id': self.partner_id.id,
            'amount': self.amount,
            'currency_id': self.currency_id.id,
            'journal_id': journal.id,
            'payment_method_id': payment_method.id,
            'ref': f'{self.provider_code}: {self.acquirer_reference}'
        })
        payment.action_post()

        # Reconcile with invoice
        if self.invoice_id:
            lines = (payment.move_id.line_ids + self.invoice_id.line_ids).filtered(
                lambda l: l.account_id.internal_type == 'receivable' and not l.reconciled
            )
            lines.reconcile()

    def action_refund(self):
        """Create refund for this transaction"""
        self.ensure_one()
        if self.state != 'done':
            raise UserError('Can only refund completed transactions')

        return {
            'type': 'ir.actions.act_window',
            'name': 'Refund Transaction',
            'res_model': 'payment.refund.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_transaction_id': self.id,
                'default_amount': self.amount
            }
        }
```

---

## 5. SECURITY SPECIFICATIONS

### 5.1 Credential Security

| Requirement | Implementation |
|-------------|----------------|
| Storage | Encrypted fields (AES-256) |
| Access | Restricted to account managers |
| Transmission | HTTPS/TLS 1.2+ only |
| Logging | No credentials in logs |

### 5.2 Transaction Security

| Requirement | Implementation |
|-------------|----------------|
| HTTPS | All API calls over TLS 1.2+ |
| Request Signing | HMAC/RSA signatures |
| Callback Verification | Validate signatures |
| Amount Validation | Verify amounts match |
| Replay Prevention | Check for duplicates |

### 5.3 PCI DSS Considerations

| Requirement | Approach |
|-------------|----------|
| Card data storage | Not applicable (MFS only) |
| Secure transmission | TLS 1.2+ |
| Access control | Role-based |
| Audit logging | All transactions logged |

---

## 6. RECONCILIATION PROCESS

### 6.1 Daily Reconciliation

```python
class PaymentReconciliation(models.Model):
    _name = 'payment.reconciliation'
    _description = 'Payment Reconciliation'

    date = fields.Date(
        string='Reconciliation Date',
        required=True
    )
    gateway_id = fields.Many2one(
        'payment.gateway.config',
        string='Gateway',
        required=True
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('discrepancy', 'Discrepancy Found')
    ], string='Status', default='draft')

    # Totals
    erp_transaction_count = fields.Integer(
        string='ERP Transactions'
    )
    erp_total_amount = fields.Monetary(
        string='ERP Total',
        currency_field='currency_id'
    )
    gateway_transaction_count = fields.Integer(
        string='Gateway Transactions'
    )
    gateway_total_amount = fields.Monetary(
        string='Gateway Total',
        currency_field='currency_id'
    )

    # Discrepancies
    discrepancy_amount = fields.Monetary(
        string='Discrepancy',
        compute='_compute_discrepancy',
        currency_field='currency_id'
    )
    discrepancy_ids = fields.One2many(
        'payment.reconciliation.line',
        'reconciliation_id',
        string='Discrepancies'
    )

    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    @api.depends('erp_total_amount', 'gateway_total_amount')
    def _compute_discrepancy(self):
        for rec in self:
            rec.discrepancy_amount = rec.erp_total_amount - rec.gateway_total_amount

    def action_reconcile(self):
        """Run reconciliation process"""
        self.ensure_one()
        self.state = 'in_progress'

        # Get ERP transactions
        erp_transactions = self.env['payment.transaction'].search([
            ('payment_gateway_id', '=', self.gateway_id.id),
            ('create_date', '>=', self.date),
            ('create_date', '<', self.date + timedelta(days=1)),
            ('state', '=', 'done')
        ])

        self.erp_transaction_count = len(erp_transactions)
        self.erp_total_amount = sum(erp_transactions.mapped('amount'))

        # Get gateway transactions (implementation specific)
        if self.gateway_id.provider == 'bkash':
            gateway_data = self._fetch_bkash_transactions()
        else:
            gateway_data = self._fetch_nagad_transactions()

        self.gateway_transaction_count = gateway_data['count']
        self.gateway_total_amount = gateway_data['total']

        # Find discrepancies
        self._find_discrepancies(erp_transactions, gateway_data['transactions'])

        self.state = 'discrepancy' if self.discrepancy_ids else 'done'
```

---

## 7. TESTING REQUIREMENTS

### 7.1 Test Scenarios

| Test ID | Scenario | Expected Result |
|---------|----------|-----------------|
| PT-001 | Successful payment | Transaction completed |
| PT-002 | Failed payment | Error recorded |
| PT-003 | Cancelled payment | Transaction cancelled |
| PT-004 | Refund | Refund processed |
| PT-005 | Token refresh | New token obtained |
| PT-006 | Connection failure | Retry and alert |

### 7.2 Sandbox Testing

| Gateway | Sandbox URL | Test Accounts |
|---------|-------------|---------------|
| bKash | sandbox.bka.sh | Contact bKash for test credentials |
| Nagad | sandbox.mynagad.com | Contact Nagad for test credentials |

---

## 8. IMPLEMENTATION GUIDELINES

### 8.1 Implementation Phases

| Phase | Activities | Duration |
|-------|------------|----------|
| Phase 1 | bKash integration | 3 weeks |
| Phase 2 | Nagad integration | 2 weeks |
| Phase 3 | Reconciliation | 1 week |
| Phase 4 | Testing & UAT | 2 weeks |

### 8.2 Go-Live Checklist

- [ ] Production credentials obtained
- [ ] SSL certificate installed
- [ ] Callback URLs registered
- [ ] IP whitelisting completed
- [ ] Sandbox testing passed
- [ ] Security review completed
- [ ] Reconciliation process tested

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
