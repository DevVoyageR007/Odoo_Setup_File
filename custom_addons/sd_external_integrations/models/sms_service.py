# -*- coding: utf-8 -*-

import json
import logging

from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class SmsLog(models.Model):
    """SMS Log for tracking sent messages."""
    _name = 'sd.sms.log'
    _description = 'SMS Log'
    _order = 'create_date desc'

    name = fields.Char(string='Reference', default='New', readonly=True)
    integration_id = fields.Many2one(
        'sd.integration.config', string='SMS Gateway',
        domain=[('integration_type', '=', 'sms')],
    )
    phone = fields.Char(string='Phone Number', required=True)
    partner_id = fields.Many2one('res.partner', string='Contact')

    message = fields.Text(string='Message', required=True)
    message_type = fields.Selection([
        ('notification', 'Notification'),
        ('otp', 'OTP'),
        ('reminder', 'Reminder'),
        ('marketing', 'Marketing'),
    ], string='Type', default='notification')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('sent', 'Sent'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed'),
    ], default='draft')
    gateway_message_id = fields.Char(string='Gateway Message ID')
    gateway_response = fields.Text(string='Gateway Response')
    error_message = fields.Text(string='Error')
    sent_at = fields.Datetime(string='Sent At')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.sms.log'
                ) or 'New'
        return super().create(vals_list)

    def action_send(self):
        """Send SMS via configured gateway."""
        for sms in self:
            if not sms.integration_id:
                sms.integration_id = self.env['sd.integration.config'].search([
                    ('integration_type', '=', 'sms'),
                    ('state', '=', 'active'),
                ], limit=1)

            if not sms.integration_id:
                raise UserError(_('No active SMS gateway configured'))

            connector = sms.integration_id._get_connector()
            try:
                result = connector.send_sms(sms.phone, sms.message)

                sms.write({
                    'state': 'sent' if result.get('success') else 'failed',
                    'gateway_message_id': result.get('message_id'),
                    'gateway_response': json.dumps(result.get('response', {})),
                    'sent_at': fields.Datetime.now() if result.get('success') else False,
                    'error_message': None if result.get('success') else 'Send failed',
                })

            except Exception as e:
                sms.write({
                    'state': 'failed',
                    'error_message': str(e),
                })


class SmsService(models.AbstractModel):
    """SMS Service for programmatic SMS sending."""
    _name = 'sd.sms.service'
    _description = 'SMS Service'

    @api.model
    def send_notification(self, phone, message, partner_id=None):
        """Send notification SMS.

        :param phone: Recipient phone number
        :param message: SMS text
        :param partner_id: Optional partner ID for reference
        :returns: sms.log record
        """
        return self.env['sd.sms.log'].create({
            'phone': phone,
            'message': message,
            'partner_id': partner_id,
            'message_type': 'notification',
        }).action_send()

    @api.model
    def send_order_confirmation(self, order):
        """Send order confirmation SMS.

        :param order: sale.order record
        """
        if order.partner_id.phone:
            message = _(
                "Dear %s, your order %s of BDT %s has been confirmed. "
                "Thank you for shopping with Smart Distribution."
            ) % (order.partner_id.name, order.name, order.amount_total)
            self.send_notification(order.partner_id.phone, message, order.partner_id.id)

    @api.model
    def send_delivery_notification(self, picking):
        """Send delivery notification SMS.

        :param picking: stock.picking record
        """
        if picking.partner_id.phone:
            message = _(
                "Dear %s, your order is out for delivery. "
                "Delivery reference: %s"
            ) % (picking.partner_id.name, picking.name)
            self.send_notification(picking.partner_id.phone, message, picking.partner_id.id)