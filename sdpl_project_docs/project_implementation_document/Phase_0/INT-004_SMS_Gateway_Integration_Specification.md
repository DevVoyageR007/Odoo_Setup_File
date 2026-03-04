# SMS GATEWAY INTEGRATION SPECIFICATION
## Smart Distribution ERP Implementation
### INT-004 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | INT-004 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | Technical Review |
| Estimated Implementation Effort | 120 Person-Hours |

---

## TABLE OF CONTENTS

1. [Integration Overview](#1-integration-overview)
2. [Provider Specifications](#2-provider-specifications)
3. [Technical Implementation](#3-technical-implementation)
4. [Data Models](#4-data-models)
5. [SMS Templates](#5-sms-templates)
6. [Queue System](#6-queue-system)
7. [Error Handling](#7-error-handling)
8. [Testing Requirements](#8-testing-requirements)
9. [Implementation Guidelines](#9-implementation-guidelines)

---

## 1. INTEGRATION OVERVIEW

### 1.1 Purpose

The SMS Gateway Integration enables automated SMS notifications for:
- Order confirmations
- Delivery notifications
- Payment reminders
- LC expiry alerts
- Credit limit warnings
- Stock alerts
- OTP verification

### 1.2 SMS Providers (Bangladesh)

| Provider | Priority | Use Case | Pricing |
|----------|----------|----------|---------|
| BulkSMS BD | Primary | All SMS | ~BDT 0.25-0.35/SMS |
| SSL Wireless | Secondary | Failover | ~BDT 0.25-0.35/SMS |
| Alpha SMS | Backup | Fallback | ~BDT 0.25-0.35/SMS |

### 1.3 Use Cases

| Category | Use Case | Trigger | Priority |
|----------|----------|---------|----------|
| Sales | Order confirmation | Order confirmed | High |
| Delivery | Dispatch notification | Delivery created | High |
| Delivery | Delivery complete | POD received | Medium |
| Payments | Payment reminder | Invoice overdue | Medium |
| LC | Expiry alert (30 days) | Cron job | High |
| LC | Expiry alert (7 days) | Cron job | Critical |
| LC | Payment due reminder | 3 days before | High |
| Credit | Limit exceeded alert | Credit check | High |
| Inventory | Low stock alert | Stock below reorder | Medium |

### 1.4 Integration Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Smart Distribution ERP                       │
│                         (Odoo 19 CE)                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    SMS Triggers                          │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐   │   │
│  │  │  Sales   │ │ Delivery │ │    LC    │ │  Credit  │   │   │
│  │  │ Orders   │ │  Module  │ │  Module  │ │  Control │   │   │
│  │  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘   │   │
│  │       │            │            │            │          │   │
│  │       └────────────┴─────┬──────┴────────────┘          │   │
│  │                          │                              │   │
│  │                          ▼                              │   │
│  │              ┌─────────────────────┐                    │   │
│  │              │    SMS Service      │                    │   │
│  │              │  - Template engine  │                    │   │
│  │              │  - Queue manager    │                    │   │
│  │              │  - Provider router  │                    │   │
│  │              └──────────┬──────────┘                    │   │
│  │                         │                               │   │
│  │              ┌──────────▼──────────┐                    │   │
│  │              │     SMS Queue       │                    │   │
│  │              │  (Redis/Database)   │                    │   │
│  │              └──────────┬──────────┘                    │   │
│  │                         │                               │   │
│  └─────────────────────────┼───────────────────────────────┘   │
│                            │                                   │
└────────────────────────────┼───────────────────────────────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
     ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
     │  BulkSMS BD │ │ SSL Wireless│ │  Alpha SMS  │
     │  (Primary)  │ │ (Secondary) │ │  (Backup)   │
     └─────────────┘ └─────────────┘ └─────────────┘
```

---

## 2. PROVIDER SPECIFICATIONS

### 2.1 BulkSMS BD

| Attribute | Details |
|-----------|---------|
| Provider | BulkSMS BD |
| Website | https://bulksmsbd.net/ |
| API Type | REST (HTTP GET/POST) |
| Authentication | API Key |
| Masking | Supported |
| DLR | Supported |

#### 2.1.1 API Endpoints

| Endpoint | Purpose |
|----------|---------|
| `https://bulksmsbd.net/api/smsapi` | Send SMS |
| `https://bulksmsbd.net/api/getBalance.php` | Check balance |
| `https://bulksmsbd.net/api/dlr.php` | Delivery report |

#### 2.1.2 Send SMS API

```python
# BulkSMS BD API - Send SMS
def send_sms_bulksmsbd(api_key, sender_id, mobile, message):
    """
    Send SMS via BulkSMS BD

    Args:
        api_key: API key from BulkSMS BD
        sender_id: Approved sender ID (masking)
        mobile: Recipient mobile number
        message: SMS content

    Returns:
        dict: API response
    """
    url = "https://bulksmsbd.net/api/smsapi"

    params = {
        'api_key': api_key,
        'senderid': sender_id,
        'number': mobile,
        'message': message,
        'type': 'text'  # or 'unicode' for Bangla
    }

    response = requests.get(url, params=params, timeout=30)
    return response.json()

    """
    Success Response:
    {
        "response_code": 202,
        "message_id": "123456789",
        "success_message": "SMS Sent Successfully"
    }

    Error Response:
    {
        "response_code": 1001,
        "error_message": "Invalid API Key"
    }
    """
```

#### 2.1.3 Check Balance API

```python
def check_balance_bulksmsbd(api_key):
    """Check SMS balance"""
    url = "https://bulksmsbd.net/api/getBalance.php"
    params = {'api_key': api_key}
    response = requests.get(url, params=params, timeout=30)
    return response.json()
    # Returns: {"balance": "1000"}
```

### 2.2 SSL Wireless

| Attribute | Details |
|-----------|---------|
| Provider | SSL Wireless |
| Website | https://sslwireless.com/ |
| API Type | REST (HTTP POST) |
| Authentication | API Token + SID |
| Masking | Supported |
| DLR | Supported |

#### 2.2.1 API Endpoints

| Endpoint | Purpose |
|----------|---------|
| `https://sms.sslwireless.com/api/v3/send-sms` | Send SMS |
| `https://sms.sslwireless.com/api/v3/balance` | Check balance |
| `https://sms.sslwireless.com/api/v3/delivery-report` | Get DLR |

#### 2.2.2 Send SMS API

```python
def send_sms_sslwireless(api_token, sid, mobile, message):
    """
    Send SMS via SSL Wireless

    Args:
        api_token: API token from SSL Wireless
        sid: Sender ID
        mobile: Recipient mobile (with +880)
        message: SMS content

    Returns:
        dict: API response
    """
    url = "https://sms.sslwireless.com/api/v3/send-sms"

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
    }

    payload = {
        'api_token': api_token,
        'sid': sid,
        'msisdn': mobile,  # +8801XXXXXXXXX format
        'sms': message,
        'csms_id': str(uuid.uuid4())[:32]  # Unique ID
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    return response.json()

    """
    Success Response:
    {
        "status": "SUCCESS",
        "status_code": 200,
        "smsinfo": [{
            "sms_status": "SUCCESS",
            "sms_type": "TEXT",
            "msisdn": "+8801712345678",
            "sms_body": "Your message",
            "csms_id": "unique-id",
            "reference_id": "ssl-ref-123"
        }]
    }
    """
```

### 2.3 Alpha SMS

| Attribute | Details |
|-----------|---------|
| Provider | Alpha Net (Alpha SMS) |
| Website | https://www.alpha.net.bd/sms/ |
| API Type | REST (HTTP GET/POST) |
| Authentication | API Key |
| Documentation | https://www.alpha.net.bd/SMS/api/ |

#### 2.3.1 Send SMS API

```python
def send_sms_alphasms(api_key, sender_id, mobile, message):
    """
    Send SMS via Alpha SMS

    Args:
        api_key: API key from Alpha SMS
        sender_id: Approved sender ID
        mobile: Recipient mobile number
        message: SMS content

    Returns:
        dict: API response
    """
    url = "https://api.sms.net.bd/sendsms"

    params = {
        'api_key': api_key,
        'msg': message,
        'to': mobile,
        'sender_id': sender_id
    }

    response = requests.get(url, params=params, timeout=30)
    return response.json()
```

---

## 3. TECHNICAL IMPLEMENTATION

### 3.1 SMS Service Class

```python
from odoo import models, fields, api
from odoo.exceptions import UserError
import requests
import logging
import re

_logger = logging.getLogger(__name__)


class SMSService(models.AbstractModel):
    _name = 'sms.service'
    _description = 'SMS Service'

    def send_sms(self, mobile, message, template_code=None, record=None):
        """
        Send SMS to a mobile number

        Args:
            mobile: Mobile number (various formats accepted)
            message: SMS content or template code
            template_code: Template code for message
            record: Record for template variable substitution

        Returns:
            dict: Send result
        """
        # Normalize mobile number
        mobile = self._normalize_mobile(mobile)
        if not mobile:
            return {'success': False, 'error': 'Invalid mobile number'}

        # Get message from template if provided
        if template_code and record:
            message = self._render_template(template_code, record)
            if not message:
                return {'success': False, 'error': 'Template not found'}

        # Validate message
        if not message or len(message) > 640:  # 4 SMS parts max
            return {'success': False, 'error': 'Invalid message length'}

        # Queue the SMS
        sms_queue = self.env['sms.queue'].create({
            'mobile_number': mobile,
            'message': message,
            'template_code': template_code,
            'model': record._name if record else False,
            'res_id': record.id if record else False,
            'status': 'pending'
        })

        # Send immediately or process via cron
        config = self._get_active_config()
        if config.send_immediately:
            return self._process_sms(sms_queue, config)

        return {'success': True, 'queued': True, 'queue_id': sms_queue.id}

    def _normalize_mobile(self, mobile):
        """
        Normalize mobile number to standard format

        Accepts: 01712345678, +8801712345678, 8801712345678
        Returns: 01712345678 (local format)
        """
        if not mobile:
            return None

        # Remove all non-digits
        digits = re.sub(r'\D', '', str(mobile))

        # Handle different formats
        if digits.startswith('880') and len(digits) == 13:
            return '0' + digits[3:]  # Remove country code
        elif digits.startswith('0') and len(digits) == 11:
            return digits  # Already correct format
        elif len(digits) == 10 and digits.startswith('1'):
            return '0' + digits  # Add leading zero

        return None

    def _get_active_config(self):
        """Get active SMS gateway configuration"""
        config = self.env['sms.gateway.config'].search([
            ('active', '=', True),
            ('is_default', '=', True)
        ], limit=1)

        if not config:
            config = self.env['sms.gateway.config'].search([
                ('active', '=', True)
            ], limit=1)

        if not config:
            raise UserError('No active SMS gateway configured')

        return config

    def _render_template(self, template_code, record):
        """
        Render SMS template with record data

        Args:
            template_code: Template code
            record: Source record

        Returns:
            str: Rendered message
        """
        template = self.env['sms.template'].search([
            ('code', '=', template_code),
            ('active', '=', True)
        ], limit=1)

        if not template:
            return None

        return template._render_template(record)

    def _process_sms(self, sms_queue, config):
        """
        Process and send SMS via configured provider

        Args:
            sms_queue: SMS queue record
            config: Gateway configuration

        Returns:
            dict: Send result
        """
        try:
            # Select provider
            connector = self._get_connector(config.provider)

            # Send SMS
            result = connector.send(
                api_key=config.api_key,
                sender_id=config.sender_id,
                mobile=sms_queue.mobile_number,
                message=sms_queue.message
            )

            if result.get('success'):
                sms_queue.write({
                    'status': 'sent',
                    'sent_date': fields.Datetime.now(),
                    'provider_ref': result.get('message_id'),
                    'provider': config.provider
                })
                return {'success': True, 'message_id': result.get('message_id')}
            else:
                # Try failover provider
                return self._try_failover(sms_queue, config, result.get('error'))

        except Exception as e:
            _logger.error(f"SMS send error: {e}")
            return self._try_failover(sms_queue, config, str(e))

    def _try_failover(self, sms_queue, failed_config, error):
        """
        Try failover provider if primary fails

        Args:
            sms_queue: SMS queue record
            failed_config: Failed configuration
            error: Error message

        Returns:
            dict: Send result
        """
        # Get failover config
        failover_config = self.env['sms.gateway.config'].search([
            ('active', '=', True),
            ('id', '!=', failed_config.id)
        ], order='priority', limit=1)

        if not failover_config:
            sms_queue.write({
                'status': 'failed',
                'error_message': error
            })
            return {'success': False, 'error': error}

        # Retry with failover
        sms_queue.write({'retry_count': sms_queue.retry_count + 1})
        return self._process_sms(sms_queue, failover_config)

    def _get_connector(self, provider):
        """Get connector for provider"""
        connectors = {
            'bulksmsbd': BulkSMSBDConnector(),
            'sslwireless': SSLWirelessConnector(),
            'alphasms': AlphaSMSConnector()
        }
        return connectors.get(provider)


class BulkSMSBDConnector:
    """Connector for BulkSMS BD"""

    BASE_URL = "https://bulksmsbd.net/api/smsapi"

    def send(self, api_key, sender_id, mobile, message):
        """Send SMS via BulkSMS BD"""
        try:
            params = {
                'api_key': api_key,
                'senderid': sender_id,
                'number': mobile,
                'message': message,
                'type': 'text'
            }

            response = requests.get(self.BASE_URL, params=params, timeout=30)
            data = response.json()

            if data.get('response_code') == 202:
                return {
                    'success': True,
                    'message_id': data.get('message_id')
                }
            else:
                return {
                    'success': False,
                    'error': data.get('error_message', 'Unknown error')
                }

        except Exception as e:
            return {'success': False, 'error': str(e)}


class SSLWirelessConnector:
    """Connector for SSL Wireless"""

    BASE_URL = "https://sms.sslwireless.com/api/v3/send-sms"

    def send(self, api_key, sender_id, mobile, message):
        """Send SMS via SSL Wireless"""
        try:
            # Convert to international format
            if mobile.startswith('0'):
                mobile = '+880' + mobile[1:]

            payload = {
                'api_token': api_key,
                'sid': sender_id,
                'msisdn': mobile,
                'sms': message,
                'csms_id': str(uuid.uuid4())[:32]
            }

            response = requests.post(
                self.BASE_URL,
                json=payload,
                headers={'Content-Type': 'application/json'},
                timeout=30
            )
            data = response.json()

            if data.get('status') == 'SUCCESS':
                return {
                    'success': True,
                    'message_id': data.get('smsinfo', [{}])[0].get('reference_id')
                }
            else:
                return {
                    'success': False,
                    'error': data.get('status_code', 'Unknown error')
                }

        except Exception as e:
            return {'success': False, 'error': str(e)}


class AlphaSMSConnector:
    """Connector for Alpha SMS"""

    BASE_URL = "https://api.sms.net.bd/sendsms"

    def send(self, api_key, sender_id, mobile, message):
        """Send SMS via Alpha SMS"""
        try:
            params = {
                'api_key': api_key,
                'msg': message,
                'to': mobile,
                'sender_id': sender_id
            }

            response = requests.get(self.BASE_URL, params=params, timeout=30)
            data = response.json()

            if data.get('error') == 0:
                return {
                    'success': True,
                    'message_id': data.get('msg_id')
                }
            else:
                return {
                    'success': False,
                    'error': data.get('msg', 'Unknown error')
                }

        except Exception as e:
            return {'success': False, 'error': str(e)}
```

---

## 4. DATA MODELS

### 4.1 SMS Gateway Configuration

```python
class SMSGatewayConfig(models.Model):
    _name = 'sms.gateway.config'
    _description = 'SMS Gateway Configuration'
    _order = 'priority'

    name = fields.Char(
        string='Name',
        required=True
    )
    provider = fields.Selection([
        ('bulksmsbd', 'BulkSMS BD'),
        ('sslwireless', 'SSL Wireless'),
        ('alphasms', 'Alpha SMS')
    ], string='Provider', required=True)

    active = fields.Boolean(
        string='Active',
        default=True
    )
    is_default = fields.Boolean(
        string='Default',
        default=False
    )
    priority = fields.Integer(
        string='Priority',
        default=10,
        help='Lower value = higher priority for failover'
    )

    # Credentials
    api_key = fields.Char(
        string='API Key',
        required=True,
        groups='base.group_system'
    )
    api_secret = fields.Char(
        string='API Secret',
        groups='base.group_system'
    )
    sender_id = fields.Char(
        string='Sender ID',
        required=True,
        help='Approved sender ID / Masking name'
    )

    # Settings
    send_immediately = fields.Boolean(
        string='Send Immediately',
        default=True,
        help='Send SMS immediately or queue for batch processing'
    )
    max_retries = fields.Integer(
        string='Max Retries',
        default=3
    )

    # Limits
    daily_limit = fields.Integer(
        string='Daily Limit',
        default=0,
        help='Maximum SMS per day (0 = unlimited)'
    )
    monthly_budget = fields.Float(
        string='Monthly Budget (BDT)',
        default=0,
        help='Maximum spend per month (0 = unlimited)'
    )

    # Statistics
    today_sent = fields.Integer(
        string='Sent Today',
        compute='_compute_statistics'
    )
    month_sent = fields.Integer(
        string='Sent This Month',
        compute='_compute_statistics'
    )
    balance = fields.Float(
        string='Account Balance',
        readonly=True
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    @api.constrains('is_default')
    def _check_single_default(self):
        for config in self:
            if config.is_default:
                others = self.search([
                    ('is_default', '=', True),
                    ('id', '!=', config.id),
                    ('company_id', '=', config.company_id.id)
                ])
                others.write({'is_default': False})

    def _compute_statistics(self):
        today = fields.Date.today()
        month_start = today.replace(day=1)

        for config in self:
            config.today_sent = self.env['sms.queue'].search_count([
                ('provider', '=', config.provider),
                ('status', '=', 'sent'),
                ('sent_date', '>=', today)
            ])
            config.month_sent = self.env['sms.queue'].search_count([
                ('provider', '=', config.provider),
                ('status', '=', 'sent'),
                ('sent_date', '>=', month_start)
            ])

    def action_check_balance(self):
        """Check account balance from provider"""
        self.ensure_one()
        # Implementation specific to provider
        pass


class SMSTemplate(models.Model):
    _name = 'sms.template'
    _description = 'SMS Template'

    name = fields.Char(
        string='Name',
        required=True
    )
    code = fields.Char(
        string='Code',
        required=True,
        copy=False,
        help='Unique template code for API calls'
    )
    active = fields.Boolean(
        string='Active',
        default=True
    )

    # Template Content
    content = fields.Text(
        string='Content',
        required=True,
        help='SMS content with placeholders like {customer_name}, {order_no}'
    )
    content_bangla = fields.Text(
        string='Content (Bangla)',
        help='Bangla version of the message'
    )

    # Model Reference
    model_id = fields.Many2one(
        'ir.model',
        string='Model',
        help='Model for variable substitution'
    )
    model = fields.Char(
        related='model_id.model',
        store=True
    )

    # Template Type
    template_type = fields.Selection([
        ('order_confirm', 'Order Confirmation'),
        ('delivery_dispatch', 'Delivery Dispatch'),
        ('delivery_complete', 'Delivery Complete'),
        ('payment_reminder', 'Payment Reminder'),
        ('lc_expiry', 'LC Expiry Alert'),
        ('credit_limit', 'Credit Limit Alert'),
        ('stock_alert', 'Low Stock Alert'),
        ('otp', 'OTP'),
        ('custom', 'Custom')
    ], string='Type', required=True)

    # Usage Statistics
    send_count = fields.Integer(
        string='Times Sent',
        compute='_compute_send_count'
    )

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Template code must be unique!')
    ]

    def _compute_send_count(self):
        for template in self:
            template.send_count = self.env['sms.queue'].search_count([
                ('template_code', '=', template.code)
            ])

    def _render_template(self, record):
        """
        Render template with record data

        Args:
            record: Source record for variable substitution

        Returns:
            str: Rendered message
        """
        message = self.content

        # Define variable mappings based on model
        variables = self._get_variables(record)

        # Replace placeholders
        for key, value in variables.items():
            placeholder = '{' + key + '}'
            message = message.replace(placeholder, str(value or ''))

        return message

    def _get_variables(self, record):
        """Get variable values from record"""
        variables = {}

        # Common variables
        if hasattr(record, 'partner_id'):
            variables['customer_name'] = record.partner_id.name
            variables['customer_phone'] = record.partner_id.phone or record.partner_id.mobile

        # Model-specific variables
        if record._name == 'sale.order':
            variables['order_no'] = record.name
            variables['order_total'] = f"BDT {record.amount_total:,.2f}"
            variables['order_date'] = record.date_order.strftime('%d-%m-%Y')

        elif record._name == 'stock.picking':
            variables['delivery_no'] = record.name
            variables['order_no'] = record.sale_id.name if record.sale_id else ''

        elif record._name == 'account.move':
            variables['invoice_no'] = record.name
            variables['invoice_amount'] = f"BDT {record.amount_total:,.2f}"
            variables['due_date'] = record.invoice_date_due.strftime('%d-%m-%Y') if record.invoice_date_due else ''

        elif record._name == 'lc.management':
            variables['lc_no'] = record.name
            variables['lc_amount'] = f"{record.currency_id.symbol} {record.amount:,.2f}"
            variables['expiry_date'] = record.expiry_date.strftime('%d-%m-%Y') if record.expiry_date else ''
            variables['days_to_expiry'] = record.days_to_expiry

        return variables


class SMSQueue(models.Model):
    _name = 'sms.queue'
    _description = 'SMS Queue'
    _order = 'create_date desc'

    # Recipient
    mobile_number = fields.Char(
        string='Mobile Number',
        required=True,
        index=True
    )

    # Message
    message = fields.Text(
        string='Message',
        required=True
    )
    template_code = fields.Char(
        string='Template Code'
    )

    # Source Record
    model = fields.Char(
        string='Model'
    )
    res_id = fields.Integer(
        string='Record ID'
    )

    # Status
    status = fields.Selection([
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed')
    ], string='Status', default='pending', index=True)

    # Provider Info
    provider = fields.Selection([
        ('bulksmsbd', 'BulkSMS BD'),
        ('sslwireless', 'SSL Wireless'),
        ('alphasms', 'Alpha SMS')
    ], string='Provider')
    provider_ref = fields.Char(
        string='Provider Reference'
    )

    # Timestamps
    sent_date = fields.Datetime(
        string='Sent Date'
    )
    delivered_date = fields.Datetime(
        string='Delivered Date'
    )

    # Error Handling
    retry_count = fields.Integer(
        string='Retry Count',
        default=0
    )
    error_message = fields.Text(
        string='Error Message'
    )

    # Cost Tracking
    cost = fields.Float(
        string='Cost (BDT)',
        digits=(10, 4)
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )

    def action_retry(self):
        """Retry failed SMS"""
        self.ensure_one()
        if self.status == 'failed':
            self.write({'status': 'pending', 'error_message': False})
            self.env['sms.service'].send_sms(
                self.mobile_number,
                self.message
            )
```

---

## 5. SMS TEMPLATES

### 5.1 Pre-defined Templates

| Code | Type | Content |
|------|------|---------|
| ORDER_CONFIRM | Order Confirmation | Dear {customer_name}, your order {order_no} of {order_total} has been confirmed. Thank you for shopping with SmartCare! |
| DELIVERY_DISPATCH | Delivery Dispatch | Dear {customer_name}, your order {order_no} has been dispatched and will be delivered soon. Track: {delivery_no} |
| DELIVERY_COMPLETE | Delivery Complete | Dear {customer_name}, your order {order_no} has been delivered successfully. Thank you! |
| PAYMENT_REMINDER | Payment Reminder | Dear {customer_name}, your invoice {invoice_no} of {invoice_amount} is due on {due_date}. Please make payment. |
| LC_EXPIRY_30 | LC Expiry (30 days) | Alert: LC {lc_no} will expire in {days_to_expiry} days on {expiry_date}. Please take necessary action. |
| LC_EXPIRY_7 | LC Expiry (7 days) | URGENT: LC {lc_no} expires in {days_to_expiry} days on {expiry_date}. Immediate action required. |
| CREDIT_LIMIT | Credit Limit | Dear {customer_name}, your credit limit has been exceeded. Outstanding: {outstanding}. Please clear dues. |
| OTP | OTP Verification | Your SmartCare verification code is {otp}. Valid for 5 minutes. Do not share. |

### 5.2 Template Variables

| Variable | Description | Available In |
|----------|-------------|--------------|
| {customer_name} | Customer name | All |
| {customer_phone} | Customer phone | All |
| {order_no} | Order number | sale.order |
| {order_total} | Order amount | sale.order |
| {delivery_no} | Delivery reference | stock.picking |
| {invoice_no} | Invoice number | account.move |
| {invoice_amount} | Invoice amount | account.move |
| {due_date} | Due date | account.move |
| {lc_no} | LC number | lc.management |
| {lc_amount} | LC amount | lc.management |
| {expiry_date} | Expiry date | lc.management |
| {days_to_expiry} | Days remaining | lc.management |
| {otp} | OTP code | Custom |

---

## 6. QUEUE SYSTEM

### 6.1 Queue Processing Cron

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Process SMS Queue -->
    <record id="ir_cron_process_sms_queue" model="ir.cron">
        <field name="name">Process SMS Queue</field>
        <field name="model_id" ref="model_sms_queue"/>
        <field name="state">code</field>
        <field name="code">model._process_pending_queue()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active" eval="True"/>
    </record>

    <!-- Retry Failed SMS -->
    <record id="ir_cron_retry_failed_sms" model="ir.cron">
        <field name="name">Retry Failed SMS</field>
        <field name="model_id" ref="model_sms_queue"/>
        <field name="state">code</field>
        <field name="code">model._retry_failed_sms()</field>
        <field name="interval_number">15</field>
        <field name="interval_type">minutes</field>
        <field name="numbercall">-1</field>
        <field name="active" eval="True"/>
    </record>
</odoo>
```

### 6.2 Queue Processing Methods

```python
class SMSQueue(models.Model):
    _inherit = 'sms.queue'

    @api.model
    def _process_pending_queue(self, batch_size=100):
        """Process pending SMS in queue"""
        pending = self.search([
            ('status', '=', 'pending')
        ], limit=batch_size, order='create_date')

        sms_service = self.env['sms.service']
        config = sms_service._get_active_config()

        for sms in pending:
            sms_service._process_sms(sms, config)

    @api.model
    def _retry_failed_sms(self, max_retries=3):
        """Retry failed SMS that haven't exceeded max retries"""
        failed = self.search([
            ('status', '=', 'failed'),
            ('retry_count', '<', max_retries),
            ('create_date', '>=', fields.Datetime.now() - timedelta(hours=24))
        ])

        for sms in failed:
            sms.action_retry()
```

---

## 7. ERROR HANDLING

### 7.1 Error Scenarios

| Error | Cause | Handling |
|-------|-------|----------|
| Invalid number | Wrong format | Log, don't retry |
| Insufficient balance | Low credit | Alert admin, pause |
| Rate limit | Too many requests | Queue delay |
| Network timeout | Connectivity | Retry with backoff |
| Provider down | Service outage | Use failover |

### 7.2 Alert on Low Balance

```python
@api.model
def _check_balance_alert(self):
    """Check SMS balance and alert if low"""
    configs = self.env['sms.gateway.config'].search([('active', '=', True)])

    for config in configs:
        if config.balance and config.balance < 500:  # Low balance threshold
            # Send email alert
            self.env['mail.mail'].create({
                'subject': f'Low SMS Balance Alert - {config.provider}',
                'email_to': 'admin@smartdistribution.com',
                'body_html': f'''
                    <p>SMS balance is low for {config.name}.</p>
                    <p>Current balance: BDT {config.balance}</p>
                    <p>Please recharge soon.</p>
                '''
            }).send()
```

---

## 8. TESTING REQUIREMENTS

### 8.1 Test Scenarios

| Test ID | Scenario | Expected |
|---------|----------|----------|
| SMS-001 | Send to valid number | SMS delivered |
| SMS-002 | Send to invalid number | Error logged |
| SMS-003 | Primary provider fails | Failover works |
| SMS-004 | All providers fail | Error, no retry spam |
| SMS-005 | Template rendering | Correct substitution |
| SMS-006 | Queue processing | Batch processed |
| SMS-007 | Bangla message | Unicode handled |

### 8.2 Test Numbers

Use these formats for testing:
- Valid: `01712345678`, `+8801712345678`
- Invalid: `12345`, `01234567890123`

---

## 9. IMPLEMENTATION GUIDELINES

### 9.1 Implementation Phases

| Phase | Activities | Duration |
|-------|------------|----------|
| Phase 1 | Primary provider setup | 1 week |
| Phase 2 | Templates & triggers | 1 week |
| Phase 3 | Failover providers | 1 week |
| Phase 4 | Testing & UAT | 1 week |

### 9.2 Configuration Checklist

- [ ] Register with SMS provider
- [ ] Get approved sender ID (masking)
- [ ] Configure API credentials
- [ ] Create SMS templates
- [ ] Set up triggers in modules
- [ ] Configure failover provider
- [ ] Test all scenarios
- [ ] Monitor balance alerts

### 9.3 Cost Estimation

| Volume | Monthly SMS | Cost (@ BDT 0.30/SMS) |
|--------|-------------|------------------------|
| Low | 1,000 | BDT 300 |
| Medium | 5,000 | BDT 1,500 |
| High | 10,000 | BDT 3,000 |

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
