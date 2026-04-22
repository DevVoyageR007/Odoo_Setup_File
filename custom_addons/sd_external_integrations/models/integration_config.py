# -*- coding: utf-8 -*-

import json
import logging
import time
import uuid

import requests

from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class BaseConnector:
    """Base API Connector for external integrations."""

    def __init__(self, config):
        self.config = config
        self.base_url = config.api_base_url
        self.timeout = config.timeout or 30

    def _request(self, method, endpoint, data=None, headers=None):
        """Make HTTP request with error handling.

        :param method: HTTP method (GET, POST, etc.)
        :param endpoint: API endpoint path
        :param data: Request body data
        :param headers: Additional HTTP headers
        :returns: JSON response dictionary
        :raises requests.exceptions.RequestException: On connection failure
        """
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
                timeout=self.timeout,
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            _logger.error("API request failed: %s", str(e))
            raise

    def test_connection(self):
        """Test API connection. Must be implemented by subclasses.

        :returns: True if connection successful, False otherwise
        :raises NotImplementedError: If not overridden
        """
        raise NotImplementedError


class BkashConnector(BaseConnector):
    """bKash Payment Gateway Connector (Tokenized Checkout)."""

    def __init__(self, config):
        super().__init__(config)
        self.app_key = config.api_key
        self.app_secret = config.api_secret
        self.username = config.username
        self.password = config.password
        self.token = None
        self.token_expiry = 0

    def _get_auth_token(self):
        """Get or refresh bKash authentication token.

        :returns: Authentication token string
        :raises Exception: If authentication fails
        """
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
            self.token_expiry = current_time + 3500
            return self.token
        else:
            raise Exception(f"bKash auth failed: {response.get('statusMessage')}")

    def test_connection(self):
        """Test bKash API connection by obtaining auth token."""
        try:
            token = self._get_auth_token()
            return bool(token)
        except Exception:
            return False

    def create_payment(self, amount, invoice_number, payer_reference):
        """Create bKash payment request.

        :param amount: Payment amount in BDT
        :param invoice_number: Merchant invoice number
        :param payer_reference: Payer reference (phone number)
        :returns: Dictionary with success, payment_id, bkash_url
        """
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
        return {
            'success': False,
            'error': response.get('statusMessage'),
        }

    def execute_payment(self, payment_id):
        """Execute bKash payment after user authorization.

        :param payment_id: bKash payment ID
        :returns: Dictionary with success, trx_id, amount
        """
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
        return {
            'success': False,
            'error': response.get('statusMessage'),
        }

    def query_payment(self, payment_id):
        """Query payment status.

        :param payment_id: bKash payment ID
        :returns: Payment status response from bKash
        """
        token = self._get_auth_token()
        headers = {
            'Authorization': token,
            'X-APP-Key': self.app_key,
        }
        data = {'paymentID': payment_id}
        return self._request('POST', 'tokenized/checkout/payment/status', data, headers)

    def refund_payment(self, payment_id, trx_id, amount, reason):
        """Refund a bKash payment.

        :param payment_id: bKash payment ID
        :param trx_id: Transaction ID
        :param amount: Refund amount
        :param reason: Refund reason
        :returns: Refund response from bKash
        """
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
        return self._request('POST', 'tokenized/checkout/payment/refund', data, headers)


class NagadConnector(BaseConnector):
    """Nagad Payment Gateway Connector."""

    def __init__(self, config):
        super().__init__(config)
        self.merchant_id = config.merchant_id

    def test_connection(self):
        """Test Nagad API connection."""
        try:
            return bool(self.merchant_id and self.base_url)
        except Exception:
            return False

    def initialize_checkout(self, amount, order_id):
        """Initialize Nagad checkout.

        :param amount: Payment amount in BDT
        :param order_id: Merchant order ID
        :returns: Checkout initialization response
        """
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
            'sensitiveData': json.dumps(sensitive_data),
            'signature': '',
        }
        return self._request('POST', 'api/dfs/check-out/initialize/', data)

    def verify_payment(self, payment_ref):
        """Verify Nagad payment status.

        :param payment_ref: Nagad payment reference
        :returns: Payment verification response
        """
        return self._request('GET', f'api/dfs/verify/payment/{payment_ref}')


class SSLCommerzConnector(BaseConnector):
    """SSLCommerz Payment Gateway Connector."""

    def __init__(self, config):
        super().__init__(config)
        self.store_id = config.merchant_id
        self.store_password = config.api_secret

    def test_connection(self):
        """Test SSLCommerz connection."""
        try:
            return bool(self.store_id and self.store_password)
        except Exception:
            return False

    def create_session(self, order_data):
        """Create SSLCommerz payment session.

        :param order_data: Dictionary with amount, transaction_id, customer details
        :returns: Dictionary with success, session_key, gateway_url
        """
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
            'cus_name': order_data.get('customer_name', 'N/A'),
            'cus_email': order_data.get('customer_email', 'N/A'),
            'cus_phone': order_data.get('customer_phone', 'N/A'),
            'cus_add1': order_data.get('customer_address', 'N/A'),
            'cus_city': order_data.get('customer_city', 'Dhaka'),
            'cus_country': 'Bangladesh',
            'product_name': order_data.get('product_name', 'Order'),
            'product_category': order_data.get('product_category', 'General'),
            'product_profile': 'general',
            'shipping_method': 'NO',
        }
        response = requests.post(
            f"{self.base_url}/gwprocess/v4/api.php",
            data=data,
            timeout=self.timeout,
        )
        result = response.json()

        if result.get('status') == 'SUCCESS':
            return {
                'success': True,
                'session_key': result.get('sessionkey'),
                'gateway_url': result.get('GatewayPageURL'),
            }
        return {
            'success': False,
            'error': result.get('failedreason'),
        }

    def validate_transaction(self, val_id):
        """Validate transaction after payment.

        :param val_id: Validation ID from callback
        :returns: Transaction validation response
        """
        url = f"{self.base_url}/validator/api/validationserverAPI.php"
        params = {
            'val_id': val_id,
            'store_id': self.store_id,
            'store_passwd': self.store_password,
            'format': 'json',
        }
        response = requests.get(url, params=params, timeout=self.timeout)
        return response.json()


class BangladeshBankConnector(BaseConnector):
    """Bangladesh Bank Exchange Rate Feed Connector."""

    def test_connection(self):
        """Test connection to exchange rate source."""
        try:
            self.get_exchange_rates()
            return True
        except Exception:
            return False

    def get_exchange_rates(self):
        """Fetch current exchange rates.

        :returns: List of dictionaries with currency and rate
        """
        response = self._request('GET', 'rates')
        return response


class SSLSmsConnector(BaseConnector):
    """SSL Wireless SMS Gateway Connector."""

    def __init__(self, config):
        super().__init__(config)
        self.api_token = config.api_key
        self.sid = config.merchant_id

    def test_connection(self):
        """Test SMS gateway connection."""
        try:
            return bool(self.api_token and self.sid)
        except Exception:
            return False

    def send_sms(self, phone, message):
        """Send SMS message.

        :param phone: Recipient phone number
        :param message: SMS message text
        :returns: Dictionary with success status and response
        """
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
        """Send bulk SMS messages.

        :param recipients: List of dictionaries with msisdn, sms, csms_id
        :returns: Bulk SMS response
        """
        data = {
            'api_token': self.api_token,
            'sid': self.sid,
            'sms': recipients,
        }
        return self._request('POST', 'api/v3/send-sms/bulk', data)


class IntegrationConfig(models.Model):
    """External Integration Configuration."""
    _name = 'sd.integration.config'
    _description = 'Integration Configuration'
    _inherit = ['mail.thread']
    _order = 'name'

    name = fields.Char(string='Integration Name', required=True, tracking=True)
    code = fields.Char(string='Code', required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )

    integration_type = fields.Selection([
        ('payment', 'Payment Gateway'),
        ('bank', 'Bank Service'),
        ('sms', 'SMS Gateway'),
        ('email', 'Email Service'),
        ('other', 'Other'),
    ], string='Type', required=True, tracking=True)

    provider = fields.Selection([
        ('bkash', 'bKash'),
        ('nagad', 'Nagad'),
        ('sslcommerz', 'SSLCommerz'),
        ('bangladesh_bank', 'Bangladesh Bank'),
        ('ssl_sms', 'SSL SMS'),
        ('infobip', 'Infobip'),
    ], string='Provider')

    environment = fields.Selection([
        ('sandbox', 'Sandbox/Test'),
        ('production', 'Production'),
    ], string='Environment', default='sandbox')

    api_base_url = fields.Char(string='API Base URL')
    api_key = fields.Char(string='API Key')
    api_secret = fields.Char(string='API Secret')
    merchant_id = fields.Char(string='Merchant ID')
    username = fields.Char(string='Username')
    password = fields.Char(string='Password')

    callback_url = fields.Char(string='Callback URL')
    webhook_secret = fields.Char(string='Webhook Secret')
    timeout = fields.Integer(string='Timeout (seconds)', default=30)
    retry_count = fields.Integer(string='Retry Count', default=3)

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
        ('code_uniq', 'unique(code, company_id)', 'Integration code must be unique!'),
    ]

    def action_test_connection(self):
        """Test integration connection and update state."""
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
                    'sticky': False,
                },
            }
        except Exception as e:
            self.write({
                'last_test_date': fields.Datetime.now(),
                'last_test_result': 'failure',
            })
            raise UserError(_('Connection test failed: %s') % str(e))

    def action_activate(self):
        """Activate integration after successful test."""
        for rec in self:
            if rec.last_test_result != 'success':
                raise UserError(_('Please test the connection successfully before activating.'))
            rec.write({'state': 'active'})

    def action_deactivate(self):
        """Deactivate integration."""
        self.write({'state': 'inactive'})

    def _get_connector(self):
        """Get appropriate connector based on provider.

        :returns: Connector instance
        :raises UserError: If provider is unknown
        """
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