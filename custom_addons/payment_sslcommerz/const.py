# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.

from odoo.addons.payment.const import SENSITIVE_KEYS as PAYMENT_SENSITIVE_KEYS

# === API URLs ===
SESSION_API_URL_SANDBOX = 'https://sandbox.sslcommerz.com/gwprocess/v4/api.php'
VALIDATION_API_URL_SANDBOX = 'https://sandbox.sslcommerz.com/validator/api/validationserverAPI.php'

SESSION_API_URL_PRODUCTION = 'https://securepay.sslcommerz.com/gwprocess/v4/api.php'
VALIDATION_API_URL_PRODUCTION = 'https://securepay.sslcommerz.com/validator/api/validationserverAPI.php'

# === Sensitive Keys ===
# These keys are filtered out of logs to prevent credential leakage.
SENSITIVE_KEYS = {'store_passwd'}
PAYMENT_SENSITIVE_KEYS.update(SENSITIVE_KEYS)

# === Payment Method Codes ===
# The payment method codes to activate when SSLCommerz is activated.
DEFAULT_PAYMENT_METHOD_CODES = {
    'card',  # Primary payment method for SSLCommerz
}

# === Status Mapping ===
# Maps SSLCommerz transaction statuses to Odoo transaction states.
# SSLCommerz statuses: VALID, VALIDATED, FAILED, CANCELLED, UNATTEMPTED,
#                      EXPIRED, PENDING, PENDING_VALIDATION, REFUNDED
STATUS_MAPPING = {
    'draft': ('PENDING', 'PENDING_VALIDATION'),
    'pending': ('PENDING', 'PENDING_VALIDATION'),
    'done': ('VALID', 'VALIDATED'),
    'cancel': ('CANCELLED', 'UNATTEMPTED', 'EXPIRED'),
    'error': ('FAILED',),
}

# === Currency Code Mapping ===
# ISO 4217 currency codes and their numeric codes used by SSLCommerz.
CURRENCY_MAP = {
    'BDT': '050',
    'USD': '840',
    'EUR': '978',
    'GBP': '826',
}

# === SSLCommerz Product Profile ===
# Used in session creation to categorize the transaction type.
PRODUCT_PROFILE_MAP = {
    'general': 'general',
    'physical-goods': 'physical-goods',
    'non-physical-goods': 'non-physical-goods',
    'airline-tickets': 'airline-tickets',
    'travel-vertical': 'travel-vertical',
    'telecom-vertical': 'telecom-vertical',
}
