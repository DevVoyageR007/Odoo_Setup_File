# BANGLADESH BANK EXCHANGE RATE API INTEGRATION SPECIFICATION
## Smart Distribution ERP Implementation
### INT-003 | Phase 0: Critical Pre-Development Specifications

---

**Document Control**

| Attribute | Details |
|-----------|---------|
| Document ID | INT-003 |
| Version | 1.0 |
| Status | Final |
| Author | Lead Technical Architect |
| Date | February 04, 2026 |
| Priority | Critical |
| Review Cycle | Technical Review |
| Estimated Implementation Effort | 80 Person-Hours |

---

## TABLE OF CONTENTS

1. [Integration Overview](#1-integration-overview)
2. [Data Source Analysis](#2-data-source-analysis)
3. [Technical Implementation](#3-technical-implementation)
4. [Data Models](#4-data-models)
5. [Scheduled Jobs](#5-scheduled-jobs)
6. [Integration with LC Module](#6-integration-with-lc-module)
7. [Error Handling](#7-error-handling)
8. [Testing Requirements](#8-testing-requirements)
9. [Implementation Guidelines](#9-implementation-guidelines)

---

## 1. INTEGRATION OVERVIEW

### 1.1 Purpose

The Bangladesh Bank Exchange Rate Integration provides automated daily updates of official inter-bank exchange rates from Bangladesh Bank (the central bank) for:
- Letter of Credit (LC) management
- Landed cost calculations
- Multi-currency accounting
- Forex gain/loss calculations
- Import duty assessments

### 1.2 Business Requirements

| Requirement | Description | Reference |
|-------------|-------------|-----------|
| Daily Rate Update | Automated fetch at 10:00 AM BST | RFP Section 10.4 |
| Multi-Currency Support | USD, EUR, GBP, SGD, MYR, PKR, IDR | LC Module |
| Rate History | Historical rate tracking for audit | Compliance |
| Rate Locking | Lock rate at LC milestones | LC Module |
| Manual Override | Allow manual entry if API fails | Fallback |

### 1.3 Currencies to Support

| Currency | Code | Primary Use |
|----------|------|-------------|
| US Dollar | USD | Primary LC currency |
| Euro | EUR | European suppliers |
| British Pound | GBP | UK suppliers |
| Singapore Dollar | SGD | Asian suppliers |
| Malaysian Ringgit | MYR | Regional trade |
| Pakistani Rupee | PKR | Regional trade |
| Indonesian Rupiah | IDR | Regional trade |
| Indian Rupee | INR | Neighboring trade |
| Chinese Yuan | CNY | China imports |
| Japanese Yen | JPY | Japan imports |

### 1.4 Integration Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Smart Distribution ERP                       │
│                         (Odoo 19 CE)                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────┐    ┌─────────────────────────────┐    │
│  │  Scheduled Cron Job │    │  Exchange Rate Service       │    │
│  │  (Daily 10:00 AM)   │───>│  - Fetch rates              │    │
│  └─────────────────────┘    │  - Parse data               │    │
│                             │  - Validate                  │    │
│                             │  - Store in Odoo            │    │
│                             └──────────────┬──────────────┘    │
│                                            │                    │
│                             ┌──────────────┴──────────────┐    │
│                             │     res.currency.rate        │    │
│                             │  (Odoo Currency Rate Model)  │    │
│                             └──────────────┬──────────────┘    │
│                                            │                    │
│              ┌─────────────────────────────┼───────────────┐   │
│              │                             │               │   │
│              ▼                             ▼               ▼   │
│  ┌───────────────────┐    ┌───────────────────┐  ┌─────────┐  │
│  │   LC Management   │    │  Landing Cost     │  │Accounting│  │
│  │   (MOD-001)       │    │  (MOD-002)        │  │         │  │
│  └───────────────────┘    └───────────────────┘  └─────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                                │
                                │ HTTP Request
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Bangladesh Bank Website                        │
│              https://www.bb.org.bd/econdata/exchangerate         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. DATA SOURCE ANALYSIS

### 2.1 Bangladesh Bank Exchange Rate Page

| Attribute | Details |
|-----------|---------|
| URL | https://www.bb.org.bd/econdata/exchangerate.php |
| Data Format | HTML Table |
| Update Frequency | Daily (business days) |
| Official API | Not available (web scraping required) |

### 2.2 Data Structure

The Bangladesh Bank website displays exchange rates in an HTML table with the following structure:

```html
<table class="table table-bordered">
    <thead>
        <tr>
            <th>Currency</th>
            <th>Symbol</th>
            <th>Buying (TT Clean)</th>
            <th>Selling (TT OD)</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>US Dollar</td>
            <td>USD</td>
            <td>119.2785</td>
            <td>121.2614</td>
        </tr>
        <!-- More currencies -->
    </tbody>
</table>
```

### 2.3 Rate Types

| Rate Type | Description | Use Case |
|-----------|-------------|----------|
| TT Clean (Buying) | Bank buying rate | LC settlement |
| TT OD (Selling) | Bank selling rate | LC opening |

### 2.4 Alternative Data Sources

If Bangladesh Bank scraping fails, consider these alternatives:

| Source | URL | Type | Cost |
|--------|-----|------|------|
| ExchangeRate-API | exchangerate-api.com | REST API | Free tier available |
| Fixer.io | fixer.io | REST API | Paid |
| Open Exchange Rates | openexchangerates.org | REST API | Free tier available |
| XE.com | xe.com/api | REST API | Paid |

---

## 3. TECHNICAL IMPLEMENTATION

### 3.1 Web Scraping Service

```python
import requests
from bs4 import BeautifulSoup
from datetime import datetime, date
import logging
import re

_logger = logging.getLogger(__name__)


class BangladeshBankExchangeRateService:
    """
    Service for fetching exchange rates from Bangladesh Bank website
    """

    BB_URL = 'https://www.bb.org.bd/econdata/exchangerate.php'
    TIMEOUT = 30
    RETRY_ATTEMPTS = 3

    def __init__(self, env):
        self.env = env

    def fetch_rates(self):
        """
        Fetch exchange rates from Bangladesh Bank website

        Returns:
            dict: Currency rates with buying and selling prices
        """
        for attempt in range(self.RETRY_ATTEMPTS):
            try:
                response = requests.get(
                    self.BB_URL,
                    timeout=self.TIMEOUT,
                    headers={
                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                    }
                )
                response.raise_for_status()

                rates = self._parse_html(response.text)
                if rates:
                    return rates

            except requests.exceptions.RequestException as e:
                _logger.warning(f"Attempt {attempt + 1} failed: {e}")
                if attempt == self.RETRY_ATTEMPTS - 1:
                    raise

            except Exception as e:
                _logger.error(f"Error parsing exchange rates: {e}")
                raise

        return None

    def _parse_html(self, html_content):
        """
        Parse HTML content to extract exchange rates

        Args:
            html_content: Raw HTML from Bangladesh Bank

        Returns:
            dict: Parsed exchange rates
        """
        soup = BeautifulSoup(html_content, 'html.parser')

        # Find the exchange rate table
        table = soup.find('table', {'class': 'table'})
        if not table:
            raise ValueError("Exchange rate table not found")

        rates = {}
        rows = table.find_all('tr')[1:]  # Skip header row

        for row in rows:
            cells = row.find_all('td')
            if len(cells) >= 4:
                currency_name = cells[0].get_text(strip=True)
                currency_code = cells[1].get_text(strip=True)
                buying_rate = self._parse_rate(cells[2].get_text(strip=True))
                selling_rate = self._parse_rate(cells[3].get_text(strip=True))

                if currency_code and buying_rate and selling_rate:
                    rates[currency_code] = {
                        'name': currency_name,
                        'code': currency_code,
                        'buying_rate': buying_rate,
                        'selling_rate': selling_rate,
                        'mid_rate': (buying_rate + selling_rate) / 2
                    }

        return rates

    def _parse_rate(self, rate_string):
        """
        Parse rate string to float

        Args:
            rate_string: Rate as string (e.g., "119.2785")

        Returns:
            float: Parsed rate or None
        """
        try:
            # Remove any non-numeric characters except decimal point
            cleaned = re.sub(r'[^\d.]', '', rate_string)
            return float(cleaned) if cleaned else None
        except ValueError:
            return None

    def update_odoo_rates(self, rates):
        """
        Update Odoo currency rates with fetched data

        Args:
            rates: Dictionary of currency rates
        """
        Currency = self.env['res.currency']
        CurrencyRate = self.env['res.currency.rate']
        today = date.today()

        for currency_code, rate_data in rates.items():
            # Find currency in Odoo
            currency = Currency.search([
                ('name', '=', currency_code),
                ('active', 'in', [True, False])
            ], limit=1)

            if not currency:
                _logger.warning(f"Currency {currency_code} not found in Odoo")
                continue

            # Check if rate already exists for today
            existing_rate = CurrencyRate.search([
                ('currency_id', '=', currency.id),
                ('name', '=', today),
                ('company_id', '=', self.env.company.id)
            ], limit=1)

            # Odoo stores rate as 1/rate (inverse)
            # If 1 USD = 120 BDT, Odoo stores 1/120 = 0.00833
            odoo_rate = 1 / rate_data['mid_rate'] if rate_data['mid_rate'] else 0

            rate_vals = {
                'currency_id': currency.id,
                'name': today,
                'rate': odoo_rate,
                'company_id': self.env.company.id,
            }

            if existing_rate:
                existing_rate.write(rate_vals)
                _logger.info(f"Updated rate for {currency_code}: {rate_data['mid_rate']}")
            else:
                CurrencyRate.create(rate_vals)
                _logger.info(f"Created rate for {currency_code}: {rate_data['mid_rate']}")

        # Create BB rate history record
        self._create_bb_rate_history(rates)

    def _create_bb_rate_history(self, rates):
        """
        Create Bangladesh Bank rate history record for audit
        """
        BBRateHistory = self.env['bb.exchange.rate.history']

        for currency_code, rate_data in rates.items():
            currency = self.env['res.currency'].search([
                ('name', '=', currency_code)
            ], limit=1)

            if currency:
                BBRateHistory.create({
                    'date': date.today(),
                    'currency_id': currency.id,
                    'buying_rate': rate_data['buying_rate'],
                    'selling_rate': rate_data['selling_rate'],
                    'mid_rate': rate_data['mid_rate'],
                    'source': 'bangladesh_bank',
                    'company_id': self.env.company.id,
                })


class AlternativeExchangeRateService:
    """
    Fallback service using third-party exchange rate API
    """

    def __init__(self, env, api_key=None):
        self.env = env
        self.api_key = api_key or env['ir.config_parameter'].sudo().get_param(
            'exchange_rate.api_key', ''
        )
        self.base_url = 'https://v6.exchangerate-api.com/v6'

    def fetch_rates(self, base_currency='BDT'):
        """
        Fetch rates from ExchangeRate-API

        Args:
            base_currency: Base currency for conversion

        Returns:
            dict: Exchange rates
        """
        try:
            url = f"{self.base_url}/{self.api_key}/latest/{base_currency}"
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            data = response.json()
            if data.get('result') == 'success':
                return self._transform_rates(data['conversion_rates'])
            else:
                raise ValueError(f"API error: {data.get('error-type')}")

        except Exception as e:
            _logger.error(f"Alternative API failed: {e}")
            raise

    def _transform_rates(self, api_rates):
        """Transform API rates to standard format"""
        rates = {}
        target_currencies = ['USD', 'EUR', 'GBP', 'SGD', 'MYR', 'PKR', 'IDR', 'INR', 'CNY', 'JPY']

        for currency in target_currencies:
            if currency in api_rates:
                # API gives BDT to foreign, we need foreign to BDT
                rate = 1 / api_rates[currency] if api_rates[currency] else 0
                rates[currency] = {
                    'code': currency,
                    'buying_rate': rate * 0.99,  # Approximate spread
                    'selling_rate': rate * 1.01,
                    'mid_rate': rate
                }

        return rates
```

### 3.2 Connector Class

```python
from odoo import models, fields, api
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)


class ExchangeRateConnector(models.AbstractModel):
    _name = 'exchange.rate.connector'
    _description = 'Exchange Rate Connector'

    def fetch_and_update_rates(self):
        """
        Main method to fetch and update exchange rates

        Called by scheduled cron job
        """
        _logger.info("Starting exchange rate update...")

        try:
            # Try Bangladesh Bank first
            bb_service = BangladeshBankExchangeRateService(self.env)
            rates = bb_service.fetch_rates()

            if rates:
                bb_service.update_odoo_rates(rates)
                self._log_success('bangladesh_bank', len(rates))
                return True

        except Exception as e:
            _logger.warning(f"Bangladesh Bank fetch failed: {e}")

            # Fallback to alternative API
            try:
                alt_service = AlternativeExchangeRateService(self.env)
                rates = alt_service.fetch_rates()

                if rates:
                    bb_service = BangladeshBankExchangeRateService(self.env)
                    bb_service.update_odoo_rates(rates)
                    self._log_success('alternative_api', len(rates))
                    return True

            except Exception as alt_e:
                _logger.error(f"Alternative API also failed: {alt_e}")
                self._log_failure(str(e), str(alt_e))
                self._send_failure_alert()
                return False

    def _log_success(self, source, count):
        """Log successful rate update"""
        self.env['exchange.rate.sync.log'].create({
            'date': fields.Date.today(),
            'status': 'success',
            'source': source,
            'currencies_updated': count,
            'message': f'Successfully updated {count} currency rates from {source}'
        })

    def _log_failure(self, bb_error, alt_error):
        """Log failed rate update"""
        self.env['exchange.rate.sync.log'].create({
            'date': fields.Date.today(),
            'status': 'failed',
            'source': 'none',
            'currencies_updated': 0,
            'message': f'BB Error: {bb_error}\nAlt Error: {alt_error}'
        })

    def _send_failure_alert(self):
        """Send alert to administrators about rate update failure"""
        template = self.env.ref('exchange_rate.email_rate_update_failed', raise_if_not_found=False)
        if template:
            # Get admin users
            admin_users = self.env['res.users'].search([
                ('groups_id', 'in', self.env.ref('account.group_account_manager').id)
            ])
            for user in admin_users:
                template.send_mail(user.id, force_send=True)

    def manual_rate_entry(self, currency_code, buying_rate, selling_rate):
        """
        Manual entry of exchange rate (fallback)

        Args:
            currency_code: Currency code (e.g., 'USD')
            buying_rate: Buying rate in BDT
            selling_rate: Selling rate in BDT
        """
        currency = self.env['res.currency'].search([
            ('name', '=', currency_code)
        ], limit=1)

        if not currency:
            raise UserError(f'Currency {currency_code} not found')

        mid_rate = (buying_rate + selling_rate) / 2
        odoo_rate = 1 / mid_rate if mid_rate else 0

        # Create/update Odoo rate
        existing_rate = self.env['res.currency.rate'].search([
            ('currency_id', '=', currency.id),
            ('name', '=', fields.Date.today()),
            ('company_id', '=', self.env.company.id)
        ], limit=1)

        if existing_rate:
            existing_rate.write({'rate': odoo_rate})
        else:
            self.env['res.currency.rate'].create({
                'currency_id': currency.id,
                'name': fields.Date.today(),
                'rate': odoo_rate,
                'company_id': self.env.company.id,
            })

        # Create BB rate history
        self.env['bb.exchange.rate.history'].create({
            'date': fields.Date.today(),
            'currency_id': currency.id,
            'buying_rate': buying_rate,
            'selling_rate': selling_rate,
            'mid_rate': mid_rate,
            'source': 'manual',
            'company_id': self.env.company.id,
        })

        return True
```

---

## 4. DATA MODELS

### 4.1 Bangladesh Bank Rate History

```python
class BBExchangeRateHistory(models.Model):
    _name = 'bb.exchange.rate.history'
    _description = 'Bangladesh Bank Exchange Rate History'
    _order = 'date desc, currency_id'

    date = fields.Date(
        string='Date',
        required=True,
        index=True
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        index=True
    )

    # Rates in BDT
    buying_rate = fields.Float(
        string='Buying Rate (BDT)',
        digits=(16, 4),
        help='Bank buying rate (TT Clean)'
    )
    selling_rate = fields.Float(
        string='Selling Rate (BDT)',
        digits=(16, 4),
        help='Bank selling rate (TT OD)'
    )
    mid_rate = fields.Float(
        string='Mid Rate (BDT)',
        digits=(16, 4),
        help='Average of buying and selling rate'
    )

    # Source tracking
    source = fields.Selection([
        ('bangladesh_bank', 'Bangladesh Bank'),
        ('alternative_api', 'Alternative API'),
        ('manual', 'Manual Entry')
    ], string='Source', required=True)

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company
    )

    _sql_constraints = [
        ('unique_date_currency_company',
         'unique(date, currency_id, company_id)',
         'Rate already exists for this date and currency!')
    ]

    @api.model
    def get_rate_for_date(self, currency_code, rate_date, rate_type='mid_rate'):
        """
        Get exchange rate for a specific date

        Args:
            currency_code: Currency code (e.g., 'USD')
            rate_date: Date to get rate for
            rate_type: 'buying_rate', 'selling_rate', or 'mid_rate'

        Returns:
            float: Exchange rate or 0 if not found
        """
        currency = self.env['res.currency'].search([
            ('name', '=', currency_code)
        ], limit=1)

        if not currency:
            return 0

        rate_record = self.search([
            ('currency_id', '=', currency.id),
            ('date', '<=', rate_date),
            ('company_id', '=', self.env.company.id)
        ], order='date desc', limit=1)

        if rate_record:
            return getattr(rate_record, rate_type, 0)

        return 0


class ExchangeRateSyncLog(models.Model):
    _name = 'exchange.rate.sync.log'
    _description = 'Exchange Rate Sync Log'
    _order = 'create_date desc'

    date = fields.Date(
        string='Date',
        required=True
    )
    status = fields.Selection([
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('partial', 'Partial Success')
    ], string='Status', required=True)

    source = fields.Selection([
        ('bangladesh_bank', 'Bangladesh Bank'),
        ('alternative_api', 'Alternative API'),
        ('manual', 'Manual'),
        ('none', 'None')
    ], string='Source')

    currencies_updated = fields.Integer(
        string='Currencies Updated'
    )
    message = fields.Text(
        string='Message'
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )
```

### 4.2 Manual Rate Entry Wizard

```python
class ManualRateEntryWizard(models.TransientModel):
    _name = 'manual.rate.entry.wizard'
    _description = 'Manual Exchange Rate Entry'

    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        domain="[('name', '!=', 'BDT')]"
    )
    date = fields.Date(
        string='Date',
        default=fields.Date.today,
        required=True
    )
    buying_rate = fields.Float(
        string='Buying Rate (BDT)',
        digits=(16, 4),
        required=True
    )
    selling_rate = fields.Float(
        string='Selling Rate (BDT)',
        digits=(16, 4),
        required=True
    )

    @api.onchange('buying_rate', 'selling_rate')
    def _onchange_rates(self):
        if self.buying_rate > self.selling_rate:
            return {
                'warning': {
                    'title': 'Warning',
                    'message': 'Buying rate is typically lower than selling rate'
                }
            }

    def action_save_rate(self):
        """Save manually entered rate"""
        self.ensure_one()

        connector = self.env['exchange.rate.connector']
        connector.manual_rate_entry(
            self.currency_id.name,
            self.buying_rate,
            self.selling_rate
        )

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Success',
                'message': f'Exchange rate for {self.currency_id.name} updated',
                'type': 'success'
            }
        }
```

---

## 5. SCHEDULED JOBS

### 5.1 Cron Job Configuration

```xml
<?xml version="1.0" encoding="UTF-8"?>
<odoo>
    <!-- Daily Exchange Rate Update Cron Job -->
    <record id="ir_cron_update_exchange_rates" model="ir.cron">
        <field name="name">Update Exchange Rates from Bangladesh Bank</field>
        <field name="model_id" ref="model_exchange_rate_connector"/>
        <field name="state">code</field>
        <field name="code">model.fetch_and_update_rates()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">days</field>
        <field name="numbercall">-1</field>
        <field name="nextcall" eval="(datetime.now() + timedelta(days=1)).replace(hour=4, minute=0, second=0)"/>
        <!-- 4:00 AM UTC = 10:00 AM BST -->
        <field name="doall" eval="False"/>
        <field name="active" eval="True"/>
    </record>

    <!-- Retry Cron Job (if primary fails) -->
    <record id="ir_cron_retry_exchange_rates" model="ir.cron">
        <field name="name">Retry Exchange Rate Update</field>
        <field name="model_id" ref="model_exchange_rate_connector"/>
        <field name="state">code</field>
        <field name="code">model.retry_failed_updates()</field>
        <field name="interval_number">1</field>
        <field name="interval_type">days</field>
        <field name="numbercall">-1</field>
        <field name="nextcall" eval="(datetime.now() + timedelta(days=1)).replace(hour=4, minute=30, second=0)"/>
        <!-- 4:30 AM UTC = 10:30 AM BST -->
        <field name="doall" eval="False"/>
        <field name="active" eval="True"/>
    </record>
</odoo>
```

### 5.2 Retry Logic

```python
def retry_failed_updates(self):
    """
    Retry exchange rate update if primary job failed
    """
    # Check if today's update was successful
    today_log = self.env['exchange.rate.sync.log'].search([
        ('date', '=', fields.Date.today()),
        ('status', '=', 'success')
    ], limit=1)

    if not today_log:
        _logger.info("Retrying exchange rate update...")
        return self.fetch_and_update_rates()

    return True
```

---

## 6. INTEGRATION WITH LC MODULE

### 6.1 Rate Types for LC

| Rate Type | When Used | Source Field |
|-----------|-----------|--------------|
| LC Opening Rate | When LC is opened | selling_rate |
| Shipment Rate | When goods shipped | mid_rate |
| Customs Rate | At customs clearance | mid_rate |
| Settlement Rate | When LC settled | buying_rate |

### 6.2 LC Module Integration

```python
class LetterOfCredit(models.Model):
    _inherit = 'lc.management'

    # Exchange Rate Fields
    opening_exchange_rate = fields.Float(
        string='Opening Exchange Rate',
        digits=(16, 4),
        help='Exchange rate at LC opening'
    )
    shipment_exchange_rate = fields.Float(
        string='Shipment Exchange Rate',
        digits=(16, 4),
        help='Exchange rate at shipment date'
    )
    customs_exchange_rate = fields.Float(
        string='Customs Exchange Rate',
        digits=(16, 4),
        help='Exchange rate at customs clearance'
    )
    settlement_exchange_rate = fields.Float(
        string='Settlement Exchange Rate',
        digits=(16, 4),
        help='Exchange rate at settlement'
    )

    # Forex Gain/Loss
    forex_gain_loss = fields.Monetary(
        string='Forex Gain/Loss',
        compute='_compute_forex_gain_loss',
        store=True,
        currency_field='company_currency_id'
    )

    @api.depends('opening_exchange_rate', 'settlement_exchange_rate',
                 'amount', 'state')
    def _compute_forex_gain_loss(self):
        for lc in self:
            if lc.state == 'settled' and lc.opening_exchange_rate and lc.settlement_exchange_rate:
                # Gain if settlement rate < opening rate
                rate_diff = lc.opening_exchange_rate - lc.settlement_exchange_rate
                lc.forex_gain_loss = lc.amount * rate_diff
            else:
                lc.forex_gain_loss = 0

    def _get_current_exchange_rate(self, rate_type='mid_rate'):
        """
        Get current exchange rate for LC currency

        Args:
            rate_type: 'buying_rate', 'selling_rate', or 'mid_rate'

        Returns:
            float: Current exchange rate
        """
        self.ensure_one()

        BBRate = self.env['bb.exchange.rate.history']
        rate = BBRate.get_rate_for_date(
            self.currency_id.name,
            fields.Date.today(),
            rate_type
        )

        if not rate:
            raise UserError(
                f'No exchange rate found for {self.currency_id.name}. '
                'Please update exchange rates manually.'
            )

        return rate

    def action_lock_opening_rate(self):
        """Lock exchange rate at LC opening"""
        self.ensure_one()
        rate = self._get_current_exchange_rate('selling_rate')
        self.opening_exchange_rate = rate
        return True

    def action_lock_shipment_rate(self):
        """Lock exchange rate at shipment"""
        self.ensure_one()
        rate = self._get_current_exchange_rate('mid_rate')
        self.shipment_exchange_rate = rate
        return True

    def action_lock_customs_rate(self):
        """Lock exchange rate at customs"""
        self.ensure_one()
        rate = self._get_current_exchange_rate('mid_rate')
        self.customs_exchange_rate = rate
        return True

    def action_lock_settlement_rate(self):
        """Lock exchange rate at settlement"""
        self.ensure_one()
        rate = self._get_current_exchange_rate('buying_rate')
        self.settlement_exchange_rate = rate
        return True
```

---

## 7. ERROR HANDLING

### 7.1 Error Scenarios

| Scenario | Handling | Alert |
|----------|----------|-------|
| BB Website unavailable | Use alternative API | Warning log |
| Alternative API fails | Allow manual entry | Email alert |
| Invalid data format | Log and skip | Warning log |
| Network timeout | Retry with backoff | Warning log |
| All sources fail | Manual entry required | Email + system notification |

### 7.2 Alert Configuration

```python
# System Parameter for alert recipients
ir.config_parameter:
    key: exchange_rate.alert_emails
    value: finance@smartdistribution.com,it@smartdistribution.com
```

---

## 8. TESTING REQUIREMENTS

### 8.1 Test Scenarios

| Test ID | Scenario | Expected Result |
|---------|----------|-----------------|
| ER-001 | BB fetch success | Rates updated |
| ER-002 | BB fetch fails, alt success | Rates from alt API |
| ER-003 | All fetch fails | Alert sent, manual entry available |
| ER-004 | Manual entry | Rate saved correctly |
| ER-005 | Rate history query | Correct historical rate |
| ER-006 | LC rate locking | Rate locked at milestone |

---

## 9. IMPLEMENTATION GUIDELINES

### 9.1 Dependencies

```python
# requirements.txt additions
beautifulsoup4>=4.9.0
lxml>=4.6.0
requests>=2.25.0
```

### 9.2 Configuration Checklist

- [ ] Install required Python packages
- [ ] Configure cron job schedule
- [ ] Set up alert email recipients
- [ ] Add supported currencies in Odoo
- [ ] Configure alternative API key (if using)
- [ ] Test BB website scraping
- [ ] Test fallback API
- [ ] Test manual entry wizard

---

**Document End**

*This document is part of the Smart Distribution ERP Implementation Project*
*Version 1.0 | February 2026*
