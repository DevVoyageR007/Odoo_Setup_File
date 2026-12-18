# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.

import logging
import pprint

from werkzeug.urls import url_encode

from odoo import _, api, models
from odoo.exceptions import ValidationError
from odoo.tools import float_round
from odoo.tools.urls import urljoin as url_join

from odoo.addons.payment.logging import get_payment_logger
from odoo.addons.payment_sslcommerz import const
from odoo.addons.payment_sslcommerz.controllers.main import SSLCommerzController


_logger = get_payment_logger(__name__)


class PaymentTransaction(models.Model):
    _inherit = 'payment.transaction'

    # === Business Methods - Pre-Processing ===

    def _get_specific_processing_values(self, processing_values):
        """Override of `payment` to return SSLCommerz-specific processing values.

        For redirect-based payments, we create an SSLCommerz session and return
        the GatewayPageURL for the redirect form.

        :param dict processing_values: The generic processing values of the transaction
        :return: The dict of provider-specific processing values
        :rtype: dict
        """
        if self.provider_code != 'sslcommerz':
            return super()._get_specific_processing_values(processing_values)

        # Only handle redirect flow - SSLCommerz does not support direct/token payments
        if self.operation not in ('online_redirect', 'validation'):
            return super()._get_specific_processing_values(processing_values)

        # Create the SSLCommerz session
        session_data = self._sslcommerz_create_session()

        return {
            'sslcommerz_gateway_url': session_data.get('GatewayPageURL', ''),
            'sslcommerz_sessionkey': session_data.get('sessionkey', ''),
            'sslcommerz_status': session_data.get('status', ''),
            'sslcommerz_failedreason': session_data.get('failedreason', ''),
        }

    def _get_specific_rendering_values(self, processing_values):
        """Override of `payment` to return SSLCommerz-specific rendering values.

        :param dict processing_values: The processing values of the transaction
        :return: The dict of provider-specific rendering values
        :rtype: dict
        """
        if self.provider_code != 'sslcommerz':
            return super()._get_specific_rendering_values(processing_values)

        return {
            'gateway_url': processing_values.get('sslcommerz_gateway_url', ''),
        }

    # === Session API ===

    def _sslcommerz_create_session(self):
        """Create a payment session on SSLCommerz and return the response data.

        Sends a POST request to the SSLCommerz Session API with transaction
        details and return URLs. On success, the response contains the
        GatewayPageURL to redirect the customer to.

        Note: self.ensure_one()

        :return: The session creation response data
        :rtype: dict
        :raise ValidationError: If the session creation fails
        """
        self.ensure_one()

        provider = self.provider_id
        session_url, __ = provider._sslcommerz_get_api_urls()
        base_url = provider.get_base_url()

        # Build the return URLs — include db param so Odoo can identify the database
        # on cross-domain redirect from SSLCommerz back to localhost without session cookie.
        db_name = self.env.cr.dbname
        return_params = {'reference': self.reference, 'db': db_name}
        success_url = url_join(base_url, f'{SSLCommerzController._success_url}?{url_encode(return_params)}')
        fail_url = url_join(base_url, f'{SSLCommerzController._fail_url}?{url_encode(return_params)}')
        cancel_url = url_join(base_url, f'{SSLCommerzController._cancel_url}?{url_encode(return_params)}')
        ipn_url = url_join(base_url, f'{SSLCommerzController._ipn_url}?db={db_name}')

        # Build the session payload
        # See: https://developer.sslcommerz.com/doc/v4/
        currency_code = self.currency_id.name
        payload = {
            'store_id': provider.sslcommerz_store_id,
            'store_passwd': provider.sslcommerz_store_password,
            'total_amount': str(self.amount),
            'currency': currency_code,
            'tran_id': self.reference,
            'success_url': success_url,
            'fail_url': fail_url,
            'cancel_url': cancel_url,
            'ipn_url': ipn_url,
            'emi_option': 0,  # Integer: 0 = disable EMI, 1 = enable
            'multi_card_name': '',  # Empty = show ALL available gateways (Hosted Checkout)
            'cus_name': (self.partner_name or 'Customer')[:50],
            'cus_email': (self.partner_email or 'customer@example.com')[:50],
            'cus_phone': (self.partner_phone or '')[:20],
            'cus_add1': (self.partner_address or '')[:250],
            'cus_city': (self.partner_city or '')[:50],
            'cus_country': (self.partner_country_id.code or '')[:50],
            'cus_postcode': (self.partner_zip or '')[:20],
            'shipping_method': 'NO',
            'product_name': f'Payment for {self.reference}'[:255],
            'product_category': 'general',
            'product_profile': 'general',
            'value_a': self.reference,  # Pass reference as custom field
        }

        _logger.info(
            "Creating SSLCommerz session for transaction %(ref)s with amount %(amount)s %(currency)s\n"
            "  Session URL: %(url)s\n"
            "  Parameters: total_amount=%(amount)s, currency=%(currency)s, "
            "tran_id=%(tran_id)s, emi_option=%(emi)s, multi_card_name='%(multi)s', "
            "product_category=%(product_cat)s, product_profile=%(product_prof)s",
            {
                'ref': self.reference,
                'amount': self.amount,
                'currency': currency_code,
                'url': session_url,
                'tran_id': self.reference,
                'emi': 0,
                'multi': '',
                'product_cat': 'general',
                'product_prof': 'general',
            },
        )

        try:
            response = self.provider_id._send_api_request(
                'POST',
                session_url,
                data=payload,
                reference=self.reference,
            )
        except ValidationError as e:
            _logger.error(
                "SSLCommerz session creation failed for transaction %(ref)s: %(error)s",
                {'ref': self.reference, 'error': str(e)},
            )
            self._set_error(_("SSLCommerz session creation failed: %s", str(e)))
            return {}

        # Log the session creation result (excluding sensitive data)
        _logger.info(
            "SSLCommerz session created for transaction %(ref)s: status=%(status)s",
            {'ref': self.reference, 'status': response.get('status', 'UNKNOWN')},
        )
        # Log available gateways from the response to help debug payment method availability
        _logger.info(
            "SSLCommerz session gateways for transaction %(ref)s:\n"
            "  GatewayPageURL: %(gateway_url)s\n"
            "  sessionkey: %(sessionkey)s\n"
            "  gw (active gateways): %(gw)s\n"
            "  desc (gateway descriptions): %(desc)s",
            {
                'ref': self.reference,
                'gateway_url': response.get('GatewayPageURL', 'N/A'),
                'sessionkey': response.get('sessionkey', 'N/A'),
                'gw': response.get('gw', 'N/A'),
                'desc': response.get('desc', 'N/A'),
            },
        )

        if response.get('status') != 'SUCCESS':
            failed_reason = response.get('failedreason', 'Unknown error')
            _logger.error(
                "SSLCommerz session failed for transaction %(ref)s: %(reason)s",
                {'ref': self.reference, 'reason': failed_reason},
            )
            self._set_error(
                _("SSLCommerz session creation failed: %s", failed_reason)
            )
            return {}

        return response

    # === Business Methods - Processing ===

    @api.model
    def _extract_reference(self, provider_code, payment_data):
        """Override of `payment` to extract the transaction reference from SSLCommerz data.

        SSLCommerz passes the reference as `tran_id` in redirect callbacks
        and IPN notifications.

        :param str provider_code: The code of the provider handling the transaction
        :param dict payment_data: The payment data sent by the provider
        :return: The transaction reference
        :rtype: str
        """
        if provider_code != 'sslcommerz':
            return super()._extract_reference(provider_code, payment_data)

        return payment_data.get('tran_id', payment_data.get('reference', ''))

    def _extract_amount_data(self, payment_data):
        """Override of `payment` to extract the amount and currency from the payment data.

        After validation, SSLCommerz provides `amount` and `currency` fields.

        :param dict payment_data: The payment data sent by the provider
        :return: The amount data dict
        :rtype: dict|None
        """
        if self.provider_code != 'sslcommerz':
            return super()._extract_amount_data(payment_data)

        # For redirect returns without validation data, skip amount check
        if not payment_data.get('validated'):
            return None

        # Use currency_amount (amount in transaction currency) for comparison.
        # Fall back to store_amount then amount if not available.
        amount = (
            payment_data.get('currency_amount')
            or payment_data.get('store_amount')
            or payment_data.get('amount')
        )
        currency_code = payment_data.get('currency', '')
        if not amount or not currency_code:
            _logger.warning(
                "Missing amount or currency in SSLCommerz payment data for transaction %s",
                self.reference,
            )
            return None

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            _logger.warning(
                "Invalid amount in SSLCommerz payment data for transaction %s: %s",
                self.reference, amount,
            )
            return None

        return {
            'amount': amount,
            'currency_code': currency_code,
        }

    def _apply_updates(self, payment_data):
        """Override of `payment` to update the transaction based on SSLCommerz data.

        Processes the payment status from SSLCommerz and maps it to Odoo
        transaction states.

        :param dict payment_data: The payment data sent by the provider
        :return: None
        """
        if self.provider_code != 'sslcommerz':
            return super()._apply_updates(payment_data)

        # Update the provider reference
        bank_tran_id = payment_data.get('bank_tran_id', '')
        if bank_tran_id:
            self.provider_reference = bank_tran_id
        elif payment_data.get('sessionkey'):
            self.provider_reference = payment_data.get('sessionkey')

        # Get the SSLCommerz status
        status = payment_data.get('status', '').upper()

        _logger.info(
            "Processing SSLCommerz payment data for transaction %(ref)s: "
            "status=%(status)s, bank_tran_id=%(bank_tran_id)s, "
            "card_type=%(card_type)s, risk_level=%(risk_level)s",
            {
                'ref': self.reference,
                'status': status,
                'bank_tran_id': payment_data.get('bank_tran_id', ''),
                'card_type': payment_data.get('card_type', ''),
                'risk_level': payment_data.get('risk_level', ''),
            },
        )

        if not status:
            self._set_error(_("Received payment data with missing status."))
            return

        # Map the status to the Odoo transaction state
        if status in const.STATUS_MAPPING['pending']:
            self._set_pending(state_message=payment_data.get('status'))
        elif status in const.STATUS_MAPPING['done']:
            self._set_done()
            # Immediately post-process if it's a refund
            if self.operation == 'refund':
                self.env.ref('payment.cron_post_process_payment_tx')._trigger()
        elif status in const.STATUS_MAPPING['cancel']:
            self._set_canceled(state_message=_(
                "Payment was %(status)s.", status=status
            ))
        elif status in const.STATUS_MAPPING['error']:
            error_reason = payment_data.get('error', _("Payment failed."))
            self._set_error(_("Payment failed: %s", error_reason))
        else:
            _logger.warning(
                "Received invalid payment status (%s) for transaction %s.",
                status, self.reference
            )
            self._set_error(
                _("Received data with invalid payment status: %s", status)
            )

    # === Validation API ===

    def _sslcommerz_validate_transaction(self, val_id):
        """Validate the transaction by calling SSLCommerz Validation API.

        ALWAYS validates server-side before trusting redirect parameters.
        The Validation API returns the authoritative transaction status,
        amount, and other details.

        :param str val_id: The validation ID from SSLCommerz redirect parameters
        :return: The validated payment data, or None if validation failed
        :rtype: dict|None
        """
        self.ensure_one()

        provider = self.provider_id
        __, validation_url = provider._sslcommerz_get_api_urls()

        payload = {
            'store_id': provider.sslcommerz_store_id,
            'store_passwd': provider.sslcommerz_store_password,
            'val_id': val_id,
            'format': 'json',
        }

        _logger.info(
            "Validating SSLCommerz transaction for %(ref)s with val_id=%(val_id)s",
            {'ref': self.reference, 'val_id': val_id},
        )

        try:
            response = self.provider_id._send_api_request(
                'GET',
                validation_url,
                params=payload,
                reference=self.reference,
            )
        except ValidationError as e:
            _logger.error(
                "SSLCommerz validation API call failed for transaction %(ref)s: %(error)s",
                {'ref': self.reference, 'error': str(e)},
            )
            return None

        # Log validation response (without sensitive data)
        _logger.info(
            "SSLCommerz validation response for transaction %(ref)s:\n%(data)s",
            {'ref': self.reference, 'data': pprint.pformat(response)},
        )

        # Verify critical fields match
        if not self._sslcommerz_verify_validation(response):
            return None

        # Add a flag indicating this data has been validated
        response['validated'] = True
        return response

    def _sslcommerz_verify_validation(self, validation_data):
        """Verify that the validation response is consistent with the transaction.

        Checks: tran_id, amount, currency match the transaction.
        Uses currency_amount from validation response (the amount in the
        transaction currency) for comparison, as the raw 'amount' field
        may use a different representation.

        :param dict validation_data: The validated payment data from SSLCommerz
        :return: True if validation passes, False otherwise
        :rtype: bool
        """
        self.ensure_one()

        # Check the transaction reference
        validation_tran_id = validation_data.get('tran_id', '')
        if validation_tran_id != self.reference:
            _logger.error(
                "SSLCommerz validation: tran_id mismatch for transaction %(ref)s: "
                "expected %(ref)s, got %(got)s",
                {'ref': self.reference, 'got': validation_tran_id},
            )
            self._set_error(_("Validation failed: Transaction ID mismatch."))
            return False

        # Check the amount — use currency_amount (the amount in the transaction
        # currency) as it should match what we sent. Also try store_amount and
        # amount as fallbacks. SSLCommerz may return these as strings.
        validation_amount = (
            validation_data.get('currency_amount')
            or validation_data.get('store_amount')
            or validation_data.get('amount')
        )
        if validation_amount is not None:
            try:
                validation_amount = float(validation_amount)
                tx_amount = float_round(self.amount, precision_digits=2)

                _logger.info(
                    "SSLCommerz amount comparison for %(ref)s: "
                    "tx_amount=%(tx)s, validation_amount=%(val)s "
                    "(raw fields: amount=%(raw_amt)s, currency_amount=%(curr_amt)s, "
                    "store_amount=%(store_amt)s)",
                    {
                        'ref': self.reference,
                        'tx': tx_amount,
                        'val': validation_amount,
                        'raw_amt': validation_data.get('amount', 'N/A'),
                        'curr_amt': validation_data.get('currency_amount', 'N/A'),
                        'store_amt': validation_data.get('store_amount', 'N/A'),
                    },
                )

                # Compare amounts allowing 1% tolerance to handle
                # minor formatting differences from SSLCommerz.
                if tx_amount > 0:
                    pct_diff = abs(validation_amount - tx_amount) / tx_amount
                    if pct_diff > 0.01:  # More than 1% difference
                        _logger.error(
                            "SSLCommerz validation: amount mismatch for transaction "
                            "%(ref)s: Odoo=%(tx)s, SSLCommerz=%(val)s (diff=%(pct).2f%%)",
                            {
                                'ref': self.reference,
                                'tx': tx_amount,
                                'val': validation_amount,
                                'pct': pct_diff * 100,
                            },
                        )
                        self._set_error(_(
                            "Validation failed: Amount mismatch. "
                            "Expected %(expected)s, got %(got)s.",
                            expected=tx_amount, got=validation_amount,
                        ))
                        return False
                elif abs(validation_amount - tx_amount) > 0.01:
                    _logger.error(
                        "SSLCommerz validation: amount mismatch for transaction "
                        "%(ref)s: Odoo=%(tx)s, SSLCommerz=%(val)s",
                        {'ref': self.reference, 'tx': tx_amount, 'val': validation_amount},
                    )
                    self._set_error(_(
                        "Validation failed: Amount mismatch. "
                        "Expected %(expected)s, got %(got)s.",
                        expected=tx_amount, got=validation_amount,
                    ))
                    return False
            except (ValueError, TypeError):
                _logger.warning(
                    "SSLCommerz validation: invalid amount format for transaction %s: %s",
                    self.reference, validation_amount,
                )

        # Log risk information
        risk_level = validation_data.get('risk_level', '')
        risk_title = validation_data.get('risk_title', '')
        if risk_level:
            _logger.info(
                "SSLCommerz transaction %(ref)s risk: level=%(level)s, title=%(title)s",
                {'ref': self.reference, 'level': risk_level, 'title': risk_title},
            )

        return True

    # === Refund ===

    def _send_refund_request(self):
        """Override of `payment` to handle refund requests.

        SSLCommerz supports refunds through their merchant panel.
        For now, we log the refund request and let the admin handle it manually.
        This can be extended to call the SSLCommerz refund API if available.

        :return: None
        """
        if self.provider_code != 'sslcommerz':
            return super()._send_refund_request()

        manage_url = (
            "https://securepay.sslcommerz.com/manage/"
            if self.provider_id.sslcommerz_mode == 'production'
            else "https://sandbox.sslcommerz.com/manage/"
        )
        _logger.info(
            "Refund requested for SSLCommerz transaction %(ref)s (source: %(source_ref)s). "
            "Please process the refund manually via the SSLCommerz Merchant Panel at "
            "%(url)s.",
            {
                'ref': self.reference,
                'source_ref': self.source_transaction_id.reference,
                'url': manage_url,
            },
        )

        # Handle as a manual process for safety
        self._set_pending(state_message=_(
            "Refund requested. Please process the refund manually via the "
            "SSLCommerz Merchant Panel."
        ))
