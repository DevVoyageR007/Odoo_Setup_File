# -*- coding: utf-8 -*-
import hashlib
import hmac
import json
import logging

from odoo import http, fields
from odoo.http import request

_logger = logging.getLogger(__name__)


class EcommerceWebhookController(http.Controller):
    """Webhook controller for receiving e-commerce platform notifications.

    Handles incoming webhook calls from Rokomari, Othoba, Foodpanda, Chaldal
    for real-time order updates, status changes, and delivery confirmations.

    Reference: INT-001 Section 6.2 (API Security - Request Signing)
    """

    @http.route(
        '/sd_ecommerce/webhook/<int:channel_id>',
        type='json',
        auth='public',
        methods=['POST'],
        csrf=False,
    )
    def webhook_handler(self, channel_id, **kwargs):
        """Handle incoming webhook from e-commerce platforms.

        Validates webhook signature and routes to platform-specific handler.

        Args:
            channel_id: The sd.ecommerce.channel record ID.
        """
        channel = request.env['sd.ecommerce.channel'].sudo().browse(channel_id)
        if not channel.exists() or channel.state != 'active':
            _logger.warning('Webhook received for inactive channel %s', channel_id)
            return {'status': 'ignored'}

        payload = request.jsonrequest
        signature = request.httprequest.headers.get('X-Signature', '')

        if not self._verify_signature(channel, signature, payload):
            _logger.warning('Invalid webhook signature for channel %s', channel.name)
            return {'status': 'unauthorized'}

        event_type = payload.get('event_type', payload.get('eventType', ''))
        handlers = {
            'order.created': self._handle_order_created,
            'order.updated': self._handle_order_updated,
            'order.cancelled': self._handle_order_cancelled,
            'order.delivered': self._handle_delivery_complete,
        }
        handler = handlers.get(event_type)
        if handler:
            handler(channel, payload)
            return {'status': 'processed'}
        return {'status': 'unknown_event'}

    def _verify_signature(self, channel, signature, payload):
        """Verify webhook HMAC signature.

        Args:
            channel: sd.ecommerce.channel recordset.
            signature: Signature from request header.
            payload: Request payload.

        Returns:
            bool: True if signature is valid or no secret configured.
        """
        if not channel.webhook_secret:
            return True
        if not signature:
            return False

        raw_body = json.dumps(payload, sort_keys=True).encode()
        computed = hmac.new(
            channel.webhook_secret.encode(),
            raw_body,
            hashlib.sha256,
        ).hexdigest()
        return hmac.compare_digest(signature, computed)

    def _handle_order_created(self, channel, payload):
        """Handle new order webhook from platform."""
        _logger.info(
            'New order webhook from %s: %s',
            channel.platform,
            payload.get('order_id', ''),
        )
        request.env['sd.ecommerce.order.import'].import_orders_from_channel(channel)

    def _handle_order_updated(self, channel, payload):
        """Handle order update webhook from platform."""
        platform_order_id = (
            payload.get('order_id') or payload.get('orderId')
        )
        if not platform_order_id:
            return

        order = request.env['sale.order'].sudo().search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id)),
        ], limit=1)

        if order:
            order.write({
                'ecommerce_status': payload.get(
                    'status', payload.get('orderStatus', '')
                ),
                'ecommerce_updated_at': fields.Datetime.now(),
            })

    def _handle_order_cancelled(self, channel, payload):
        """Handle order cancellation webhook from platform."""
        platform_order_id = (
            payload.get('order_id') or payload.get('orderId')
        )
        if not platform_order_id:
            return

        order = request.env['sale.order'].sudo().search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id)),
        ], limit=1)

        if order and order.state in ('draft', 'sent'):
            order.action_cancel()

    def _handle_delivery_complete(self, channel, payload):
        """Handle delivery completion webhook from platform."""
        platform_order_id = (
            payload.get('order_id') or payload.get('orderId')
        )
        if not platform_order_id:
            return

        order = request.env['sale.order'].sudo().search([
            ('ecommerce_channel_id', '=', channel.id),
            ('ecommerce_order_id', '=', str(platform_order_id)),
        ], limit=1)

        if order:
            order.write({
                'ecommerce_status': 'delivered',
                'ecommerce_updated_at': fields.Datetime.now(),
            })