# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.

import pprint

from odoo import _, http
from odoo.http import request

from odoo.addons.payment.logging import get_payment_logger


_logger = get_payment_logger(__name__)


class SSLCommerzController(http.Controller):

    _success_url = '/payment/sslcommerz/success'
    _fail_url = '/payment/sslcommerz/fail'
    _cancel_url = '/payment/sslcommerz/cancel'
    _ipn_url = '/payment/sslcommerz/ipn'

    # === Customer Return URLs ===

    @http.route(
        _success_url, type='http', methods=['GET', 'POST'], auth='public',
        csrf=False, save_session=False,
    )
    def sslcommerz_return_success(self, **data):
        """Handle the customer return from SSLCommerz on successful payment.

        The route is flagged with `save_session=False` to prevent Odoo from
        assigning a new session to the user if they are redirected to this
        route with a POST request. The redirect to `/payment/status` will
        retrieve the session and trigger post-processing.

        WARNING: Never trust the redirect parameters. Always validate
        server-side via the Validation API.

        :param dict data: The query parameters from SSLCommerz redirect.
            Expected keys: tran_id, val_id, status, etc.
        :return: Redirect to the payment status page.
        :rtype: werkzeug.wrappers.Response
        """
        _logger.info(
            "SSLCommerz success callback received with data:\n%s",
            pprint.pformat(data),
        )

        # Extract val_id and tran_id from the callback data
        val_id = data.get('val_id', '')
        tran_id = data.get('tran_id', '')

        if not val_id or not tran_id:
            _logger.error(
                "SSLCommerz success callback missing val_id or tran_id: %s",
                pprint.pformat(data),
            )
            return request.redirect('/payment/status')

        # Find the transaction
        tx_sudo = request.env['payment.transaction'].sudo()._search_by_reference(
            'sslcommerz', {'tran_id': tran_id, 'reference': tran_id}
        )
        if not tx_sudo:
            _logger.warning(
                "No transaction found for SSLCommerz success callback with tran_id=%s",
                tran_id,
            )
            return request.redirect('/payment/status')

        # Validate the transaction via SSLCommerz Validation API
        validation_data = tx_sudo._sslcommerz_validate_transaction(val_id)
        if not validation_data:
            _logger.error(
                "SSLCommerz validation failed for transaction %s (val_id=%s)",
                tx_sudo.reference, val_id,
            )
            # Validation already set error on the transaction
            return request.redirect('/payment/status')

        # Process the validated payment data
        tx_sudo._process('sslcommerz', validation_data)

        # Overwrite the operation to force the flow to 'redirect' for post-processing
        tx_sudo.operation = 'online_redirect'

        return request.redirect('/payment/status')

    @http.route(
        _fail_url, type='http', methods=['GET', 'POST'], auth='public',
        csrf=False, save_session=False,
    )
    def sslcommerz_return_fail(self, **data):
        """Handle the customer return from SSLCommerz on failed payment.

        :param dict data: The query parameters from SSLCommerz redirect.
        :return: Redirect to the payment status page.
        :rtype: werkzeug.wrappers.Response
        """
        _logger.info(
            "SSLCommerz fail callback received with data:\n%s",
            pprint.pformat(data),
        )

        tran_id = data.get('tran_id', '')
        if not tran_id:
            _logger.error("SSLCommerz fail callback missing tran_id")
            return request.redirect('/payment/status')

        # Find the transaction
        tx_sudo = request.env['payment.transaction'].sudo()._search_by_reference(
            'sslcommerz', {'tran_id': tran_id, 'reference': tran_id}
        )
        if not tx_sudo:
            _logger.warning(
                "No transaction found for SSLCommerz fail callback with tran_id=%s",
                tran_id,
            )
            return request.redirect('/payment/status')

        # Process the failed payment
        payment_data = {
            'tran_id': tran_id,
            'reference': tran_id,
            'status': 'FAILED',
            'error': data.get('error', _("Payment failed at the payment gateway.")),
        }
        tx_sudo._process('sslcommerz', payment_data)

        # Overwrite the operation to force the flow to 'redirect'
        tx_sudo.operation = 'online_redirect'

        return request.redirect('/payment/status')

    @http.route(
        _cancel_url, type='http', methods=['GET', 'POST'], auth='public',
        csrf=False, save_session=False,
    )
    def sslcommerz_return_cancel(self, **data):
        """Handle the customer return from SSLCommerz when they cancel the payment.

        :param dict data: The query parameters from SSLCommerz redirect.
        :return: Redirect to the payment status page.
        :rtype: werkzeug.wrappers.Response
        """
        _logger.info(
            "SSLCommerz cancel callback received with data:\n%s",
            pprint.pformat(data),
        )

        tran_id = data.get('tran_id', '')
        if not tran_id:
            _logger.error("SSLCommerz cancel callback missing tran_id")
            return request.redirect('/payment/status')

        # Find the transaction
        tx_sudo = request.env['payment.transaction'].sudo()._search_by_reference(
            'sslcommerz', {'tran_id': tran_id, 'reference': tran_id}
        )
        if not tx_sudo:
            _logger.warning(
                "No transaction found for SSLCommerz cancel callback with tran_id=%s",
                tran_id,
            )
            return request.redirect('/payment/status')

        # Process the cancelled payment
        payment_data = {
            'tran_id': tran_id,
            'reference': tran_id,
            'status': 'CANCELLED',
        }
        tx_sudo._process('sslcommerz', payment_data)

        # Overwrite the operation to force the flow to 'redirect'
        tx_sudo.operation = 'online_redirect'

        return request.redirect('/payment/status')

    # === IPN (Instant Payment Notification) / Webhook ===

    @http.route(
        _ipn_url, type='http', methods=['POST'], auth='public',
        csrf=False, save_session=False,
    )
    def sslcommerz_ipn(self, **data):
        """Handle the IPN (server-to-server) notification from SSLCommerz.

        SSLCommerz sends an IPN to the `ipn_url` provided during session
        creation. This is the authoritative notification of the payment
        status and should be used as a fallback if the redirect callback
        is not received.

        The IPN is idempotent: processing the same notification multiple
        times will not change the transaction state.

        :param dict data: The IPN POST data from SSLCommerz.
        :return: HTTP 200 response to acknowledge receipt.
        :rtype: werkzeug.wrappers.Response
        """
        _logger.info(
            "SSLCommerz IPN received with data:\n%s",
            pprint.pformat(data),
        )

        # SSLCommerz sends IPN as POST form data. We need to extract the key fields.
        val_id = data.get('val_id', '')
        tran_id = data.get('tran_id', '')
        status = data.get('status', '')

        if not tran_id:
            _logger.error("SSLCommerz IPN missing tran_id")
            return request.make_response('OK', 200)

        # Find the transaction
        tx_sudo = request.env['payment.transaction'].sudo()._search_by_reference(
            'sslcommerz', {'tran_id': tran_id, 'reference': tran_id}
        )
        if not tx_sudo:
            _logger.warning(
                "No transaction found for SSLCommerz IPN with tran_id=%s",
                tran_id,
            )
            return request.make_response('OK', 200)

        # For successful IPN, validate via Validation API
        if val_id and status.upper() == 'VALID':
            validation_data = tx_sudo._sslcommerz_validate_transaction(val_id)
            if validation_data:
                tx_sudo._process('sslcommerz', validation_data)
            else:
                _logger.error(
                    "SSLCommerz IPN validation failed for transaction %s (val_id=%s)",
                    tx_sudo.reference, val_id,
                )
        else:
            # For non-valid statuses (FAILED, CANCELLED, etc.), process directly
            payment_data = {
                'tran_id': tran_id,
                'reference': tran_id,
                'status': status.upper(),
                'bank_tran_id': data.get('bank_tran_id', ''),
                'card_type': data.get('card_type', ''),
                'store_amount': data.get('store_amount', ''),
                'currency': data.get('currency', ''),
                'risk_level': data.get('risk_level', ''),
                'risk_title': data.get('risk_title', ''),
                'error': data.get('error', ''),
                'sessionkey': data.get('sessionkey', ''),
            }
            tx_sudo._process('sslcommerz', payment_data)

        return request.make_response('OK', 200)
