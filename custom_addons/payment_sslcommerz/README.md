# Payment Provider: SSLCommerz

## Overview

SSLCommerz payment gateway integration for Odoo 19 Community Edition. Enables
Bangladesh-based businesses to accept payments through SSLCommerz — the
country's leading payment gateway — directly within the Odoo eCommerce and
invoicing framework.

## Business Purpose

- Accept online payments from Bangladeshi customers
- Support credit/debit cards, mobile banking (bKash, Nagad, Rocket), internet
  banking, and EMI installment plans
- Fully integrated with Odoo's payment provider framework
- Automatic invoice reconciliation upon successful payment

## Key Features

- **Sandbox & Production Modes** — Test in SSLCommerz sandbox before going live
- **Redirect-Based Payment Flow** — Customer is redirected to SSLCommerz hosted
  checkout page
- **Server-Side Validation** — Uses SSLCommerz Validator API to confirm
  transaction authenticity
- **IPN/Webhook Callback** — Instant Payment Notification for real-time
  transaction status updates
- **Transaction State Management** — Full lifecycle tracking: draft → pending →
  authorized → done/error
- **Automatic Accounting** — Paid invoices reconciled automatically
- **Multi-Currency** — BDT support with configurable currency conversion
- **Refund Support** — Process refunds through SSLCommerz refund API

## Dependencies

| Dependency | Type | Description |
|-----------|------|-------------|
| `payment` | Required | Odoo payment provider framework |

## Technical Architecture

```
payment_sslcommerz/
├── models/
│   ├── payment_provider.py    # Extends payment.provider with SSLCommerz config
│   └── payment_transaction.py # Extends payment.transaction with SSLCommerz flow
├── controllers/
│   └── main.py                # IPN/webhook + redirect callback endpoints
├── views/
│   ├── payment_provider_views.xml          # SSLCommerz settings form
│   └── payment_sslcommerz_templates.xml    # Payment redirect templates
├── data/
│   └── payment_provider_data.xml           # SSLCommerz provider registration
├── security/
│   └── ir.model.access.csv
└── const.py                    # API URLs, supported currency list
```

## Models

### payment.provider (extension)

Adds SSLCommerz-specific fields to the payment provider model:

- `sslcommerz_store_id` — SSLCommerz Store ID (sandbox & production)
- `sslcommerz_store_password` — SSLCommerz Store Password (encrypted)
- `sslcommerz_merchant_name` — Display name shown at checkout
- `sslcommerz_environment` — `sandbox` or `production`

Key methods:
- `_sslcommerz_get_api_urls()` — Returns sandbox/production API endpoints
- `_sslcommerz_get_credentials()` — Returns store credentials for API calls
- `action_reset_credentials()` — Reset stored credentials

### payment.transaction (extension)

Handles the SSLCommerz payment lifecycle:

- `_sslcommerz_create_session()` — Initiate payment session with SSLCommerz API
- `_sslcommerz_validate_transaction(val_id)` — Server-side validation call
- `_sslcommerz_verify_validation(validation_data)` — Verify validation response
- `_extract_reference()` — Extract Odoo reference from callback data
- `_apply_updates(payment_data)` — Update transaction state from callback
- `_send_refund_request()` — Process refund via SSLCommerz API

### Payment Flow

```
1. Customer clicks "Pay Now"          → Odoo redirects to SSLCommerz
2. SSLCommerz hosted checkout         → Customer selects payment method
3. Payment processed by SSLCommerz    → Bank/mobile gateway processes
4. SSLCommerz redirects back to Odoo  → /payment/sslcommerz/return
5. Server-side validation             → Validator API confirms transaction
6. IPN callback (background)          → /payment/sslcommerz/ipn
7. Transaction state updated          → Invoice marked as paid
```

## Controllers

| Route | Auth | Purpose |
|-------|------|---------|
| `/payment/sslcommerz/return` | Public | Redirect callback after payment |
| `/payment/sslcommerz/ipn` | Public | Instant Payment Notification webhook |
| `/payment/sslcommerz/cancel` | Public | Payment cancellation callback |

## Configuration

1. Go to **Accounting → Configuration → Payment Providers**
2. Select **SSLCommerz** from the provider list
3. Set the **Environment** to `sandbox` for testing
4. Enter your **Store ID** and **Store Password**
5. Click **Save** and then **Enable**
6. Switch to `production` environment when ready

## Installation

```bash
# Install the module via Odoo Apps menu or CLI
./odoo-bin -c odoo.conf -i payment_sslcommerz -d <database>
```

## Author

UniSoft Systems Limited

## Version

1.0

## License

LGPL-3

## Compatible Odoo Version

Odoo 19.0 Community Edition

## Developer Notes

- SSLCommerz API requires server-to-server calls; the IPN endpoint must be
  publicly accessible
- Use `_extract_reference()` to map SSLCommerz `tran_id` back to Odoo
  transaction reference
- Test thoroughly in sandbox mode — sandbox credentials differ from production
- Validate IPN signatures before processing callbacks

## Known Limitations

- EMI installment plans require separate SSLCommerz merchant activation
- Some mobile banking gateways may require additional SSLCommerz configuration
- Refund processing requires the transaction to be in `done` state
