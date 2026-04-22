# -*- coding: utf-8 -*-

import json
import logging

from odoo import http
from odoo.http import request, Response

_logger = logging.getLogger(__name__)


class WebhookController(http.Controller):
    """Webhook controllers for payment gateway callbacks."""

    @http.route('/sd/payment/bkash/callback', type='json', auth='public', methods=['POST'])
    def bkash_callback(self, **kwargs):
        """Handle bKash payment callback."""
        try:
            data = json.loads(request.httprequest.data.decode())
            payment_id = data.get('paymentID')

            if not payment_id:
                return {'statusCode': '4006', 'statusMessage': 'Bad Request'}

            transaction = request.env['sd.payment.transaction'].sudo().search([
                ('gateway_reference', '=', payment_id),
            ], limit=1)

            if transaction:
                transaction.sudo().action_process_callback(data)
                _logger.info('bKash callback processed for %s', payment_id)
            else:
                _logger.warning('bKash callback: no transaction for %s', payment_id)

            return {'statusCode': '0000', 'statusMessage': 'OK'}

        except Exception as e:
            _logger.error('bKash callback error: %s', str(e))
            return {'statusCode': '5000', 'statusMessage': 'Internal Error'}

    @http.route('/sd/payment/sslcommerz/<string:status>', type='http', auth='public', methods=['GET', 'POST'])
    def sslcommerz_callback(self, status, **kwargs):
        """Handle SSLCommerz payment callback (success/fail/cancel/IPN)."""
        try:
            if request.httprequest.method == 'POST':
                data = request.httprequest.form.to_dict()
            else:
                data = request.httprequest.args.to_dict()

            tran_id = data.get('tran_id')
            val_id = data.get('val_id')
            _logger.info('SSLCommerz %s callback for tran_id=%s', status, tran_id)

            if status == 'ipn':
                transaction = request.env['sd.payment.transaction'].sudo().search([
                    ('name', '=', tran_id),
                ], limit=1)
                if transaction:
                    transaction.sudo().action_process_callback(data)
                return Response('OK', status=200)

            if status == 'success' and val_id:
                transaction = request.env['sd.payment.transaction'].sudo().search([
                    ('name', '=', tran_id),
                ], limit=1)
                if transaction:
                    transaction.sudo().action_process_callback(data)

            return request.redirect('/my')

        except Exception as e:
            _logger.error('SSLCommerz callback error: %s', str(e))
            return Response('Error', status=500)

    @http.route('/sd/payment/nagad/callback', type='http', auth='public', methods=['GET'])
    def nagad_callback(self, **kwargs):
        """Handle Nagad payment callback."""
        try:
            payment_ref = kwargs.get('paymentRefId')
            order_id = kwargs.get('orderId')
            _logger.info('Nagad callback for order=%s ref=%s', order_id, payment_ref)

            if payment_ref:
                transaction = request.env['sd.payment.transaction'].sudo().search([
                    ('name', '=', order_id),
                ], limit=1)
                if transaction:
                    transaction.sudo().write({'gateway_reference': payment_ref})
                    transaction.sudo().action_process_callback({'payment_ref': payment_ref})

            return request.redirect('/my')

        except Exception as e:
            _logger.error('Nagad callback error: %s', str(e))
            return Response('Error', status=500)