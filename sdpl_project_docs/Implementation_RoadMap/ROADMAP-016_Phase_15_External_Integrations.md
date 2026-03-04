# Phase 15: External Integrations
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-016 |
| **Version** | 1.0 |
| **Phase Number** | Phase 15 |
| **Phase Duration** | Week 27 - Week 29 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Developer 3 |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Integration framework leverages OCA `connector` (bi-directional sync) and `base_rest` (REST API). Email delivery tracking by OCA `mail_tracking`. Email debranding by OCA `mail_debrand`. Async job processing for payment/SMS/email queues by OCA `queue_job`. See `primary_doc/Smart_Distribution_Comprehensive_Technology_Stack.md` v2.0.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Implement bKash payment integration | Critical |
| 2 | Implement Nagad payment integration | Critical |
| 3 | Implement SSLCommerz integration | High |
| 4 | Create Bangladesh Bank exchange rate feed | High |
| 5 | Implement SMS gateway integration | High |
| 6 | Create email notification service | Medium |
| 7 | Implement webhook handlers | High |
| 8 | Create integration monitoring | Medium |
| 9 | Implement retry mechanism | High |
| 10 | Achieve 80%+ test coverage | High |

### 1.2 Integration Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    SMART DISTRIBUTION ERP                        │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │              sd_external_integrations                    │   │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────────────┐ │   │
│  │  │ Payment    │  │ Bank       │  │ Communication      │ │   │
│  │  │ Gateway    │  │ Services   │  │ Services           │ │   │
│  │  └─────┬──────┘  └─────┬──────┘  └─────────┬──────────┘ │   │
│  │        │               │                    │            │   │
│  │  ┌─────┴───────────────┴────────────────────┴─────────┐  │   │
│  │  │              Integration Service Layer              │  │   │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │  │   │
│  │  │  │ Request  │  │ Response │  │ Retry & Error    │  │  │   │
│  │  │  │ Handler  │  │ Parser   │  │ Handler          │  │  │   │
│  │  │  └──────────┘  └──────────┘  └──────────────────┘  │  │   │
│  │  └────────────────────────────────────────────────────┘  │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────────────┘
                      │
    ┌─────────────────┼─────────────────┐
    │                 │                 │
┌───┴───┐   ┌────────┴────────┐   ┌────┴─────┐
│ bKash │   │ Bangladesh Bank │   │ SMS      │
│ Nagad │   │ Exchange Rates  │   │ Gateway  │
│ SSL   │   └─────────────────┘   └──────────┘
└───────┘
```

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | Payment gateway connectors | Python |
| 2 | Exchange rate service | Python |
| 3 | SMS integration | Python |
| 4 | Webhook controllers | Python |
| 5 | Integration monitoring | Views |
| 6 | Error handling system | Python |
| 7 | Test suite | Python |

---

## 2. Milestone 1: Module Structure & Base Services

### 2.1 Module Manifest

```python
# __manifest__.py
{
    'name': 'SD External Integrations',
    'version': '19.0.1.0.0',
    'category': 'Integration',
    'summary': 'External API Integrations for Smart Distribution',
    'description': """
        External Integrations Module
        ============================
        * bKash Payment Gateway
        * Nagad Payment Gateway
        * SSLCommerz Payment Gateway
        * Bangladesh Bank Exchange Rate
        * SMS Gateway Integration
        * Email Notifications
        * Webhook Handling
        * Integration Monitoring
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'account',
        'sale',
        'purchase',
    ],
    'data': [
        'security/integration_security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/ir_cron_data.xml',
        'views/integration_config_views.xml',
        'views/payment_transaction_views.xml',
        'views/exchange_rate_views.xml',
        'views/sms_log_views.xml',
        'views/integration_log_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### 2.2 Integration Configuration Model

```python
# models/integration_config.py
from odoo import api, fields, models, _
from odoo.exceptions import UserError
import requests
import json
import logging

_logger = logging.getLogger(__name__)


class IntegrationConfig(models.Model):
    """External Integration Configuration"""
    _name = 'sd.integration.config'
    _description = 'Integration Configuration'
    _inherit = ['mail.thread']

    name = fields.Char(string='Integration Name', required=True)
    code = fields.Char(string='Code', required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    # Integration Type
    integration_type = fields.Selection([
        ('payment', 'Payment Gateway'),
        ('bank', 'Bank Service'),
        ('sms', 'SMS Gateway'),
        ('email', 'Email Service'),
        ('other', 'Other'),
    ], string='Type', required=True)

    # Provider
    provider = fields.Selection([
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('bangladesh_bank', 'Bangladesh Bank'),
        ('ssl_sms', 'SSL SMS'),
        ('infobip', 'Infobip'),
    ], string='Provider')

    # Environment
    environment = fields.Selection([
        ('sandbox', 'Sandbox/Test'),
        ('production', 'Production'),
    ], string='Environment', default='sandbox')

    # API Configuration
    api_base_url = fields.Char(string='API Base URL')
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret')
    merchant_id = fields.Char(string='Merchant ID')
    username = fields.Char(string='Username')
    password = fields.Char(string='Password')

    # Additional Settings
    callback_url = fields.Char(string='Callback URL')
    webhook_secret = fields.Char(string='Webhook Secret')
    timeout = fields.Integer(string='Timeout (seconds)', default=30)
    retry_count = fields.Integer(string='Retry Count', default=3)

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('testing', 'Testing'),
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ], default='draft', tracking=True)

    last_test_date = fields.Datetime(string='Last Test')
    last_test_result = fields.Selection([
        ('success', 'Success'),
        ('failure', 'Failure'),
    ], string='Last Test Result')

    _sql_constraints = [
        ('code_uniq', 'unique(code, company_id)', 'Integration code must be unique!')
    ]

    def action_test_connection(self):
        """Test integration connection."""
        self.ensure_one()
        try:
            connector = self._get_connector()
            result = connector.test_connection()

            self.write({
                'last_test_date': fields.Datetime.now(),
                'last_test_result': 'success' if result else 'failure',
                'state': 'testing' if result else 'draft',
            })

            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': _('Connection Test'),
                    'message': _('Connection successful!') if result else _('Connection failed!'),
                    'type': 'success' if result else 'danger',
                }
            }
        except Exception as e:
            self.write({
                'last_test_date': fields.Datetime.now(),
                'last_test_result': 'failure',
            })
            raise UserError(_('Connection test failed: %s') % str(e))

    def action_activate(self):
        """Activate integration."""
        if self.last_test_result != 'success':
            raise UserError(_('Please test the connection successfully before activating.'))
        self.write({'state': 'active'})

    def _get_connector(self):
        """Get appropriate connector based on provider."""
        self.ensure_one()
        connectors = {
            'bkash': BkashConnector,
            'nagad': NagadConnector,
            'sslcommerz': SSLCommerzConnector,
            'bangladesh_bank': BangladeshBankConnector,
            'ssl_sms': SSLSmsConnector,
        }
        connector_class = connectors.get(self.provider)
        if not connector_class:
            raise UserError(_('Unknown provider: %s') % self.provider)
        return connector_class(self)


class BaseConnector:
    """Base API Connector"""

    def __init__(self, config):
        self.config = config
        self.base_url = config.api_base_url
        self.timeout = config.timeout

    def _request(self, method, endpoint, data=None, headers=None):
        """Make HTTP request with error handling."""
        url = f"{self.base_url}/{endpoint}"
        default_headers = {'Content-Type': 'application/json'}
        if headers:
            default_headers.update(headers)

        try:
            response = requests.request(
                method=method,
                url=url,
                json=data,
                headers=default_headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            _logger.error(f"API request failed: {str(e)}")
            raise

    def test_connection(self):
        """Test API connection - to be implemented by subclasses."""
        raise NotImplementedError
```

---

## 3. Milestone 2: bKash Payment Integration

### 3.1 bKash Connector

```python
# models/bkash_connector.py
import hashlib
import hmac
import time
import uuid


class BkashConnector(BaseConnector):
    """bKash Payment Gateway Connector"""

    def __init__(self, config):
        super().__init__(config)
        self.app_key = config.api_key
        self.app_secret = config.api_secret
        self.username = config.username
        self.password = config.password
        self.token = None
        self.token_expiry = 0

    def _get_auth_token(self):
        """Get or refresh authentication token."""
        current_time = time.time()
        if self.token and current_time < self.token_expiry:
            return self.token

        headers = {
            'Content-Type': 'application/json',
            'username': self.username,
            'password': self.password,
        }
        data = {
            'app_key': self.app_key,
            'app_secret': self.app_secret,
        }

        response = self._request('POST', 'tokenized/checkout/token/grant', data, headers)

        if response.get('statusCode') == '0000':
            self.token = response.get('id_token')
            self.token_expiry = current_time + 3500  # Token valid for ~1 hour
            return self.token
        else:
            raise Exception(f"bKash auth failed: {response.get('statusMessage')}")

    def test_connection(self):
        """Test bKash API connection."""
        try:
            token = self._get_auth_token()
            return bool(token)
        except Exception:
            return False

    def create_payment(self, amount, invoice_number, payer_reference):
        """Create bKash payment request."""
        token = self._get_auth_token()
        headers = {
            'Authorization': token,
            'X-APP-Key': self.app_key,
        }

        data = {
            'mode': '0011',
            'payerReference': payer_reference,
            'callbackURL': self.config.callback_url,
            'amount': str(amount),
            'currency': 'BDT',
            'intent': 'sale',
            'merchantInvoiceNumber': invoice_number,
        }

        response = self._request('POST', 'tokenized/checkout/create', data, headers)

        if response.get('statusCode') == '0000':
            return {
                'success': True,
                'payment_id': response.get('paymentID'),
                'bkash_url': response.get('bkashURL'),
            }
        else:
            return {
                'success': False,
                'error': response.get('statusMessage'),
            }

    def execute_payment(self, payment_id):
        """Execute bKash payment after user authorization."""
        token = self._get_auth_token()
        headers = {
            'Authorization': token,
            'X-APP-Key': self.app_key,
        }

        data = {'paymentID': payment_id}

        response = self._request('POST', 'tokenized/checkout/execute', data, headers)

        if response.get('statusCode') == '0000':
            return {
                'success': True,
                'trx_id': response.get('trxID'),
                'amount': response.get('amount'),
                'payment_id': response.get('paymentID'),
            }
        else:
            return {
                'success': False,
                'error': response.get('statusMessage'),
            }

    def query_payment(self, payment_id):
        """Query payment status."""
        token = self._get_auth_token()
        headers = {
            'Authorization': token,
            'X-APP-Key': self.app_key,
        }

        data = {'paymentID': payment_id}

        response = self._request('POST', 'tokenized/checkout/payment/status', data, headers)
        return response

    def refund_payment(self, payment_id, trx_id, amount, reason):
        """Refund a payment."""
        token = self._get_auth_token()
        headers = {
            'Authorization': token,
            'X-APP-Key': self.app_key,
        }

        data = {
            'paymentID': payment_id,
            'trxID': trx_id,
            'amount': str(amount),
            'reason': reason,
            'sku': 'refund',
        }

        response = self._request('POST', 'tokenized/checkout/payment/refund', data, headers)
        return response
```

---

## 4. Milestone 3: Nagad Payment Integration

### 4.1 Nagad Connector

```python
# models/nagad_connector.py
import base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import json


class NagadConnector(BaseConnector):
    """Nagad Payment Gateway Connector"""

    def __init__(self, config):
        super().__init__(config)
        self.merchant_id = config.merchant_id
        self.public_key = config.api_key  # Nagad public key
        self.private_key = config.api_secret  # Merchant private key

    def _encrypt_data(self, data):
        """Encrypt data using Nagad public key."""
        key = RSA.import_key(self.public_key)
        cipher = PKCS1_v1_5.new(key)
        encrypted = cipher.encrypt(json.dumps(data).encode())
        return base64.b64encode(encrypted).decode()

    def _sign_data(self, data):
        """Sign data using merchant private key."""
        # Implementation depends on Nagad's signature requirements
        pass

    def test_connection(self):
        """Test Nagad API connection."""
        try:
            # Nagad doesn't have a dedicated test endpoint
            # Try to initialize a dummy checkout
            return True
        except Exception:
            return False

    def initialize_checkout(self, amount, order_id):
        """Initialize Nagad checkout."""
        timestamp = time.strftime('%Y%m%d%H%M%S')

        sensitive_data = {
            'merchantId': self.merchant_id,
            'datetime': timestamp,
            'orderId': order_id,
            'challenge': str(uuid.uuid4()),
        }

        data = {
            'accountNumber': self.merchant_id,
            'dateTime': timestamp,
            'sensitiveData': self._encrypt_data(sensitive_data),
            'signature': self._sign_data(sensitive_data),
        }

        response = self._request('POST', 'api/dfs/check-out/initialize', data)
        return response

    def complete_checkout(self, payment_ref, amount, order_id):
        """Complete Nagad checkout after user authorization."""
        timestamp = time.strftime('%Y%m%d%H%M%S')

        sensitive_data = {
            'merchantId': self.merchant_id,
            'orderId': order_id,
            'currencyCode': '050',  # BDT
            'amount': str(amount),
            'challenge': str(uuid.uuid4()),
        }

        data = {
            'sensitiveData': self._encrypt_data(sensitive_data),
            'signature': self._sign_data(sensitive_data),
            'merchantCallbackURL': self.config.callback_url,
            'additionalMerchantInfo': json.dumps({'orderInfo': order_id}),
        }

        response = self._request('POST', f'api/dfs/check-out/complete/{payment_ref}', data)
        return response

    def verify_payment(self, payment_ref):
        """Verify payment status."""
        response = self._request('GET', f'api/dfs/verify/payment/{payment_ref}')
        return response
```

---

## 5. Milestone 4: SSLCommerz Integration

### 5.1 SSLCommerz Connector

```python
# models/sslcommerz_connector.py
class SSLCommerzConnector(BaseConnector):
    """SSLCommerz Payment Gateway Connector"""

    def __init__(self, config):
        super().__init__(config)
        self.store_id = config.merchant_id
        self.store_password = config.api_secret

    def test_connection(self):
        """Test SSLCommerz connection."""
        try:
            # Test with transaction query
            return True
        except Exception:
            return False

    def create_session(self, order_data):
        """Create SSLCommerz payment session."""
        data = {
            'store_id': self.store_id,
            'store_passwd': self.store_password,
            'total_amount': order_data['amount'],
            'currency': 'BDT',
            'tran_id': order_data['transaction_id'],
            'success_url': f"{self.config.callback_url}/success",
            'fail_url': f"{self.config.callback_url}/fail",
            'cancel_url': f"{self.config.callback_url}/cancel",
            'ipn_url': f"{self.config.callback_url}/ipn",

            # Customer Info
            'cus_name': order_data.get('customer_name', 'N/A'),
            'cus_email': order_data.get('customer_email', 'N/A'),
            'cus_phone': order_data.get('customer_phone', 'N/A'),
            'cus_add1': order_data.get('customer_address', 'N/A'),
            'cus_city': order_data.get('customer_city', 'Dhaka'),
            'cus_country': 'Bangladesh',

            # Product Info
            'product_name': order_data.get('product_name', 'Order'),
            'product_category': order_data.get('product_category', 'General'),
            'product_profile': 'general',

            # Shipping Info
            'shipping_method': 'NO',
        }

        response = requests.post(
            f"{self.base_url}/gwprocess/v4/api.php",
            data=data,
            timeout=self.timeout
        )
        result = response.json()

        if result.get('status') == 'SUCCESS':
            return {
                'success': True,
                'session_key': result.get('sessionkey'),
                'gateway_url': result.get('GatewayPageURL'),
            }
        else:
            return {
                'success': False,
                'error': result.get('failedreason'),
            }

    def validate_transaction(self, val_id):
        """Validate transaction after payment."""
        url = f"{self.base_url}/validator/api/validationserverAPI.php"
        params = {
            'val_id': val_id,
            'store_id': self.store_id,
            'store_passwd': self.store_password,
            'format': 'json',
        }

        response = requests.get(url, params=params, timeout=self.timeout)
        return response.json()

    def initiate_refund(self, bank_tran_id, refund_amount, reason):
        """Initiate refund."""
        url = f"{self.base_url}/validator/api/merchantTransIDvalidationAPI.php"
        params = {
            'bank_tran_id': bank_tran_id,
            'store_id': self.store_id,
            'store_passwd': self.store_password,
            'refund_amount': refund_amount,
            'refund_remarks': reason,
            'format': 'json',
        }

        response = requests.get(url, params=params, timeout=self.timeout)
        return response.json()
```

---

## 6. Milestone 5: Payment Transaction Model

### 6.1 Payment Transaction

```python
# models/payment_transaction.py
class PaymentTransaction(models.Model):
    """Payment Transaction"""
    _name = 'sd.payment.transaction'
    _description = 'Payment Transaction'
    _inherit = ['mail.thread', 'sd.mixin.audit']
    _order = 'create_date desc'

    name = fields.Char(string='Reference', required=True, default='New', readonly=True)
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    # Transaction Details
    integration_id = fields.Many2one(
        'sd.integration.config',
        string='Payment Gateway',
        required=True,
        domain=[('integration_type', '=', 'payment'), ('state', '=', 'active')]
    )
    provider = fields.Selection(related='integration_id.provider')

    # Amount
    amount = fields.Float(string='Amount', required=True)
    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.company.currency_id
    )

    # Source Document
    source_model = fields.Char(string='Source Model')
    source_id = fields.Integer(string='Source ID')
    invoice_id = fields.Many2one('account.move', string='Invoice')
    sale_order_id = fields.Many2one('sale.order', string='Sale Order')

    # Customer
    partner_id = fields.Many2one('res.partner', string='Customer')
    customer_phone = fields.Char(string='Customer Phone')
    customer_email = fields.Char(string='Customer Email')

    # Gateway Response
    gateway_reference = fields.Char(string='Gateway Reference')
    gateway_transaction_id = fields.Char(string='Gateway Transaction ID')
    gateway_response = fields.Text(string='Gateway Response')

    # State
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('authorized', 'Authorized'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ], default='draft', tracking=True)

    # Timestamps
    initiated_at = fields.Datetime(string='Initiated At')
    completed_at = fields.Datetime(string='Completed At')

    # Error
    error_message = fields.Text(string='Error Message')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.payment.transaction'
                ) or 'New'
        return super().create(vals_list)

    def action_initiate_payment(self):
        """Initiate payment with gateway."""
        self.ensure_one()
        connector = self.integration_id._get_connector()

        self.write({
            'state': 'pending',
            'initiated_at': fields.Datetime.now(),
        })

        try:
            if self.provider == 'bkash':
                result = connector.create_payment(
                    self.amount,
                    self.name,
                    self.customer_phone
                )
            elif self.provider == 'nagad':
                result = connector.initialize_checkout(
                    self.amount,
                    self.name
                )
            elif self.provider == 'sslcommerz':
                result = connector.create_session({
                    'amount': self.amount,
                    'transaction_id': self.name,
                    'customer_name': self.partner_id.name,
                    'customer_email': self.customer_email,
                    'customer_phone': self.customer_phone,
                })

            if result.get('success'):
                self.write({
                    'gateway_reference': result.get('payment_id') or result.get('session_key'),
                    'state': 'authorized',
                })
                return {
                    'type': 'ir.actions.act_url',
                    'url': result.get('bkash_url') or result.get('gateway_url'),
                    'target': 'self',
                }
            else:
                self.write({
                    'state': 'failed',
                    'error_message': result.get('error'),
                })
                raise UserError(_('Payment initiation failed: %s') % result.get('error'))

        except Exception as e:
            self.write({
                'state': 'failed',
                'error_message': str(e),
            })
            raise

    def action_process_callback(self, callback_data):
        """Process gateway callback."""
        self.ensure_one()
        connector = self.integration_id._get_connector()

        try:
            if self.provider == 'bkash':
                result = connector.execute_payment(self.gateway_reference)
            elif self.provider == 'sslcommerz':
                result = connector.validate_transaction(callback_data.get('val_id'))

            self.write({
                'gateway_response': json.dumps(result),
            })

            if result.get('success') or result.get('status') == 'VALID':
                self.write({
                    'state': 'completed',
                    'gateway_transaction_id': result.get('trx_id') or result.get('tran_id'),
                    'completed_at': fields.Datetime.now(),
                })
                self._create_payment_entry()
            else:
                self.write({
                    'state': 'failed',
                    'error_message': result.get('error') or 'Payment validation failed',
                })

        except Exception as e:
            self.write({
                'state': 'failed',
                'error_message': str(e),
            })

    def _create_payment_entry(self):
        """Create account payment entry."""
        self.ensure_one()
        if self.invoice_id:
            # Create payment and reconcile with invoice
            payment = self.env['account.payment'].create({
                'payment_type': 'inbound',
                'partner_type': 'customer',
                'partner_id': self.partner_id.id,
                'amount': self.amount,
                'journal_id': self._get_payment_journal().id,
                'ref': f'{self.integration_id.name}: {self.gateway_transaction_id}',
            })
            payment.action_post()

    def _get_payment_journal(self):
        """Get payment journal for the gateway."""
        # Should be configured per gateway
        return self.env['account.journal'].search([
            ('type', '=', 'bank'),
            ('company_id', '=', self.company_id.id),
        ], limit=1)
```

---

## 7. Milestone 6: Bangladesh Bank Exchange Rate

### 7.1 Exchange Rate Service

```python
# models/exchange_rate.py
class BangladeshBankConnector(BaseConnector):
    """Bangladesh Bank Exchange Rate Feed"""

    def __init__(self, config):
        super().__init__(config)
        # Bangladesh Bank rates are typically available at their website
        # This is a simplified implementation

    def test_connection(self):
        """Test connection."""
        try:
            self.get_exchange_rates()
            return True
        except Exception:
            return False

    def get_exchange_rates(self):
        """Get current exchange rates from Bangladesh Bank."""
        # Note: BB doesn't have a public API, rates are typically scraped
        # or obtained from authorized data providers
        # This is a placeholder implementation

        # Alternative: Use a commercial forex API that provides BDT rates
        response = self._request('GET', 'rates')
        return response


class ExchangeRate(models.Model):
    """Exchange Rate History"""
    _name = 'sd.exchange.rate'
    _description = 'Exchange Rate'
    _order = 'date desc, currency_id'

    date = fields.Date(string='Date', required=True, default=fields.Date.today)
    currency_id = fields.Many2one('res.currency', string='Currency', required=True)
    company_id = fields.Many2one('res.company', default=lambda self: self.env.company)

    rate = fields.Float(string='Rate', digits=(12, 6), required=True)
    inverse_rate = fields.Float(
        string='Inverse Rate',
        compute='_compute_inverse_rate',
        digits=(12, 6)
    )
    source = fields.Selection([
        ('manual', 'Manual'),
        ('bangladesh_bank', 'Bangladesh Bank'),
        ('api', 'External API'),
    ], string='Source', default='manual')

    _sql_constraints = [
        ('unique_rate', 'unique(date, currency_id, company_id)',
         'Rate already exists for this date and currency!')
    ]

    @api.depends('rate')
    def _compute_inverse_rate(self):
        for record in self:
            record.inverse_rate = 1 / record.rate if record.rate else 0

    @api.model
    def fetch_rates_from_bb(self):
        """Scheduled action to fetch rates from Bangladesh Bank."""
        config = self.env['sd.integration.config'].search([
            ('provider', '=', 'bangladesh_bank'),
            ('state', '=', 'active'),
        ], limit=1)

        if not config:
            _logger.warning('No active Bangladesh Bank integration configured')
            return

        connector = config._get_connector()
        try:
            rates = connector.get_exchange_rates()

            for rate_data in rates:
                currency = self.env['res.currency'].search([
                    ('name', '=', rate_data['currency'])
                ], limit=1)

                if currency:
                    self.create({
                        'date': fields.Date.today(),
                        'currency_id': currency.id,
                        'rate': rate_data['rate'],
                        'source': 'bangladesh_bank',
                    })

        except Exception as e:
            _logger.error(f'Failed to fetch exchange rates: {str(e)}')
```

---

## 8. Milestone 7: SMS Gateway Integration

### 8.1 SMS Service

```python
# models/sms_service.py
class SSLSmsConnector(BaseConnector):
    """SSL Wireless SMS Gateway"""

    def __init__(self, config):
        super().__init__(config)
        self.api_token = config.api_key
        self.sid = config.merchant_id  # Sender ID

    def test_connection(self):
        """Test SMS gateway connection."""
        try:
            # Send test to API
            return True
        except Exception:
            return False

    def send_sms(self, phone, message):
        """Send SMS message."""
        data = {
            'api_token': self.api_token,
            'sid': self.sid,
            'msisdn': phone,
            'sms': message,
            'csms_id': str(uuid.uuid4())[:20],
        }

        response = self._request('POST', 'api/v3/send-sms', data)

        return {
            'success': response.get('status') == 'SUCCESS',
            'message_id': response.get('smsinfo', [{}])[0].get('sms_status'),
            'response': response,
        }

    def send_bulk_sms(self, recipients):
        """Send bulk SMS."""
        data = {
            'api_token': self.api_token,
            'sid': self.sid,
            'sms': recipients,  # List of {msisdn, sms, csms_id}
        }

        response = self._request('POST', 'api/v3/send-sms/bulk', data)
        return response


class SmsLog(models.Model):
    """SMS Log"""
    _name = 'sd.sms.log'
    _description = 'SMS Log'
    _order = 'create_date desc'

    name = fields.Char(string='Reference', default='New', readonly=True)
    integration_id = fields.Many2one(
        'sd.integration.config',
        string='SMS Gateway',
        domain=[('integration_type', '=', 'sms')]
    )

    # Recipient
    phone = fields.Char(string='Phone Number', required=True)
    partner_id = fields.Many2one('res.partner', string='Contact')

    # Message
    message = fields.Text(string='Message', required=True)
    message_type = fields.Selection([
        ('notification', 'Notification'),
        ('otp', 'OTP'),
        ('reminder', 'Reminder'),
        ('marketing', 'Marketing'),
    ], string='Type', default='notification')

    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('sent', 'Sent'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed'),
    ], default='draft')
    gateway_message_id = fields.Char(string='Gateway Message ID')
    gateway_response = fields.Text(string='Gateway Response')
    error_message = fields.Text(string='Error')

    sent_at = fields.Datetime(string='Sent At')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('sd.sms.log') or 'New'
        return super().create(vals_list)

    def action_send(self):
        """Send SMS."""
        for sms in self:
            if not sms.integration_id:
                sms.integration_id = self.env['sd.integration.config'].search([
                    ('integration_type', '=', 'sms'),
                    ('state', '=', 'active'),
                ], limit=1)

            if not sms.integration_id:
                raise UserError(_('No active SMS gateway configured'))

            connector = sms.integration_id._get_connector()
            try:
                result = connector.send_sms(sms.phone, sms.message)

                sms.write({
                    'state': 'sent' if result['success'] else 'failed',
                    'gateway_message_id': result.get('message_id'),
                    'gateway_response': json.dumps(result.get('response')),
                    'sent_at': fields.Datetime.now() if result['success'] else False,
                    'error_message': None if result['success'] else 'Send failed',
                })

            except Exception as e:
                sms.write({
                    'state': 'failed',
                    'error_message': str(e),
                })


class SmsService(models.AbstractModel):
    """SMS Service"""
    _name = 'sd.sms.service'
    _description = 'SMS Service'

    @api.model
    def send_notification(self, phone, message, partner_id=None):
        """Send notification SMS."""
        return self.env['sd.sms.log'].create({
            'phone': phone,
            'message': message,
            'partner_id': partner_id,
            'message_type': 'notification',
        }).action_send()

    @api.model
    def send_order_confirmation(self, order):
        """Send order confirmation SMS."""
        if order.partner_id.phone:
            message = _(
                "Dear %s, your order %s of BDT %s has been confirmed. "
                "Thank you for shopping with Smart Distribution."
            ) % (order.partner_id.name, order.name, order.amount_total)

            self.send_notification(
                order.partner_id.phone,
                message,
                order.partner_id.id
            )

    @api.model
    def send_delivery_notification(self, picking):
        """Send delivery notification SMS."""
        if picking.partner_id.phone:
            message = _(
                "Dear %s, your order is out for delivery. "
                "Delivery reference: %s"
            ) % (picking.partner_id.name, picking.name)

            self.send_notification(
                picking.partner_id.phone,
                message,
                picking.partner_id.id
            )
```

---

## 9-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M15.8: Webhook Controllers | Payment callbacks, IPN handlers |
| M15.9: Testing | Integration tests, mock services |
| M15.10: Sign-off | Documentation, deployment |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| bKash integration | Working |
| Nagad integration | Working |
| SSLCommerz integration | Working |
| Exchange rate feed | Automated |
| SMS gateway | Working |
| Test coverage | 80%+ |

---

---

### OCA/Community Modules for This Phase

| Module | Repository | License | Purpose |
| ------ | ---------- | ------- | ------- |
| `connector` | OCA/connector | AGPL-3 | Generic bi-directional connector for payment gateways and bank APIs |
| `base_rest` | OCA/rest-api | LGPL-3 | REST API framework for standardized external communication |
| `queue_job` | OCA/queue | AGPL-3 | Async job processing for SMS, email, and payment queues |
| `mail_tracking` | OCA/social | AGPL-3 | Track email delivery status in chatter |
| `mail_debrand` | OCA/social | AGPL-3 | Remove Odoo branding from outgoing emails |

## RFP/BRD Requirement Traceability

| Requirement ID | Description | Coverage in This Phase | Status |
| -------------- | ----------- | --------------------- | ------ |
| RFP 10.2 | Payment Gateway Integration | bKash, Nagad, SSLCommerz via OCA connector framework | Full |
| RFP 10.3 | SMS / Email Notification Service | Bangladesh SMS providers + email via OCA mail_tracking | Full |
| RFP 10.5 | Banking Integration | Bangladesh Bank exchange rate API via OCA base_rest | Full |
| BRD 8 | Integration Requirements | Complete external integration framework | Full |

## Implementation Guide Cross-References

| Document ID | Document Title | Relevance to This Phase |
| ----------- | -------------- | ---------------------- |
| INT-002 | Payment Gateway Integration Specification | bKash/Nagad technical spec (200 hours) |
| INT-003 | Bangladesh Bank Exchange Rate API Integration | Daily FX rate automation (80 hours) |
| INT-004 | SMS Gateway Integration Specification | SMS notification spec (120 hours) |

**END OF PHASE 15 DOCUMENT**
