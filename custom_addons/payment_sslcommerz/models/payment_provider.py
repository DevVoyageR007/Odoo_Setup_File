# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.

from odoo import _, api, fields, models

from odoo.addons.payment_sslcommerz import const


class PaymentProvider(models.Model):
    _inherit = 'payment.provider'

    code = fields.Selection(
        selection_add=[('sslcommerz', "SSLCommerz")],
        ondelete={'sslcommerz': 'set default'},
    )

    # === Credential & Configuration Fields ===

    sslcommerz_store_id = fields.Char(
        string="Store ID",
        help="The Store ID provided by SSLCommerz for your merchant account.",
        required_if_provider='sslcommerz',
        copy=False,
    )
    sslcommerz_store_password = fields.Char(
        string="Store Password",
        help="The Store Password provided by SSLCommerz for your merchant account.",
        required_if_provider='sslcommerz',
        copy=False,
        groups='base.group_system',
    )
    sslcommerz_mode = fields.Selection(
        string="Environment",
        help="Select the SSLCommerz environment.\n"
              "- Sandbox: For testing with sandbox credentials.\n"
              "- Production: For live transactions with production credentials.",
        selection=[('sandbox', "Sandbox"), ('production', "Production")],
        default='sandbox',
        required_if_provider='sslcommerz',
    )
    sslcommerz_merchant_name = fields.Char(
        string="Merchant Name",
        help="The registered merchant name at SSLCommerz.",
    )
    sslcommerz_merchant_url = fields.Char(
        string="Merchant URL",
        help="The registered merchant website URL at SSLCommerz.",
    )

    # === Compute Methods ===

    def _compute_feature_support_fields(self):
        """Override of `payment` to enable refund support for SSLCommerz."""
        super()._compute_feature_support_fields()
        self.filtered(lambda p: p.code == 'sslcommerz').update({
            'support_refund': 'full_only',
            'support_tokenization': False,  # SSLCommerz does not support tokenization
        })

    # === Business Methods ===

    def _ensure_payment_method_line(self, allow_create=True):
        """Override to create the account.payment.method record if missing.

        When payment_sslcommerz was first installed without account_payment as a
        dependency, ``_setup_payment_method`` was never called and no
        ``account.payment.method`` record with ``code='sslcommerz'`` exists in
        the database. Without this record, the parent ``_ensure_payment_method_line``
        silently returns without creating the journal payment method line, and
        SSLCommerz never appears in the payment method dropdown.

        We ensure the record exists before delegating to the parent.
        """
        if self.code == 'sslcommerz':
            PaymentMethod = self.env['account.payment.method']
            if not PaymentMethod.search([('code', '=', 'sslcommerz')], limit=1):
                PaymentMethod.sudo().create({
                    'name': 'SSLCommerz',
                    'code': 'sslcommerz',
                    'payment_type': 'inbound',
                })
        return super()._ensure_payment_method_line(allow_create=allow_create)

    def _should_build_inline_form(self, is_validation=False):
        """Override of `payment` to force redirect flow for SSLCommerz.

        SSLCommerz is a redirect-only payment provider. The customer must be
        redirected to the SSLCommerz-hosted payment page to complete payment.

        :param bool is_validation: Whether the operation is a validation.
        :return: False, to use the redirect flow.
        :rtype: bool
        """
        if self.code != 'sslcommerz':
            return super()._should_build_inline_form(is_validation)
        return False

    def _get_default_payment_method_codes(self):
        """Override of `payment` to return the default payment method codes."""
        self.ensure_one()
        if self.code != 'sslcommerz':
            return super()._get_default_payment_method_codes()
        return const.DEFAULT_PAYMENT_METHOD_CODES

    def _sslcommerz_get_api_urls(self):
        """Return the Session API URL and Validation API URL based on the mode.

        Note: self.ensure_one()

        :return: Tuple of (session_url, validation_url)
        :rtype: tuple[str, str]
        """
        self.ensure_one()
        if self.sslcommerz_mode == 'production':
            return (
                const.SESSION_API_URL_PRODUCTION,
                const.VALIDATION_API_URL_PRODUCTION,
            )
        return (
            const.SESSION_API_URL_SANDBOX,
            const.VALIDATION_API_URL_SANDBOX,
        )

    def _sslcommerz_get_credentials(self):
        """Return the credentials dict for SSLCommerz API calls.

        Note: self.ensure_one()

        :return: Credentials dict with store_id and store_passwd
        :rtype: dict
        """
        self.ensure_one()
        return {
            'store_id': self.sslcommerz_store_id,
            'store_passwd': self.sslcommerz_store_password,
        }

    # === Request Helpers ===

    def _build_request_url(self, endpoint, **kwargs):
        """Override of `payment` to pass through the full URL as the endpoint.

        SSLCommerz uses full URLs for its API endpoints (session API, validation API),
        so we return the endpoint as-is rather than constructing a URL from it.

        :param str endpoint: The full URL of the API endpoint.
        :param dict kwargs: Provider-specific data.
        :return: The request URL (the endpoint itself).
        :rtype: str
        """
        if self.code != 'sslcommerz':
            return super()._build_request_url(endpoint, **kwargs)
        return endpoint

    # === Action Methods ===

    def action_reset_credentials(self):
        """Override of `payment` to reset SSLCommerz-specific credential fields."""
        result = super().action_reset_credentials()
        # Also reset the store password
        if self.code == 'sslcommerz':
            self.sslcommerz_store_password = False
        return result

    def _get_reset_values(self):
        """Override to reset SSLCommerz credential fields."""
        if self.code != 'sslcommerz':
            return super()._get_reset_values()
        return {
            'sslcommerz_store_password': False,
        }
