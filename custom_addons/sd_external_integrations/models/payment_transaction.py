# -*- coding: utf-8 -*-

import json
import logging

from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class PaymentTransaction(models.Model):
    """Payment Transaction for external gateway processing."""
    _name = 'sd.payment.transaction'
    _description = 'Payment Transaction'
    _inherit = ['mail.thread']
    _order = 'create_date desc'

    name = fields.Char(string='Reference', required=True, default='New', readonly=True)
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )

    integration_id = fields.Many2one(
        'sd.integration.config', string='Payment Gateway',
        required=True,
        domain=[('integration_type', '=', 'payment'), ('state', '=', 'active')],
    )
    provider = fields.Selection(related='integration_id.provider', store=True)

    amount = fields.Float(string='Amount', required=True, tracking=True)
    currency_id = fields.Many2one(
        'res.currency', string='Currency',
        default=lambda self: self.env.company.currency_id,
    )

    source_model = fields.Char(string='Source Model')
    source_id = fields.Integer(string='Source ID')
    invoice_id = fields.Many2one('account.move', string='Invoice')
    sale_order_id = fields.Many2one('sale.order', string='Sale Order')

    partner_id = fields.Many2one('res.partner', string='Customer')
    customer_phone = fields.Char(string='Customer Phone')
    customer_email = fields.Char(string='Customer Email')

    gateway_reference = fields.Char(string='Gateway Reference', tracking=True)
    gateway_transaction_id = fields.Char(string='Gateway Transaction ID', tracking=True)
    gateway_response = fields.Text(string='Gateway Response')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('authorized', 'Authorized'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
    ], default='draft', tracking=True)

    initiated_at = fields.Datetime(string='Initiated At')
    completed_at = fields.Datetime(string='Completed At')
    error_message = fields.Text(string='Error Message')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.payment.transaction'
                ) or 'New'
        return super().create(vals_list)

    def action_initiate_payment(self):
        """Initiate payment with the configured gateway."""
        self.ensure_one()
        connector = self.integration_id._get_connector()

        self.write({
            'state': 'pending',
            'initiated_at': fields.Datetime.now(),
        })

        try:
            if self.provider == 'bkash':
                result = connector.create_payment(
                    self.amount, self.name, self.customer_phone or ''
                )
            elif self.provider == 'nagad':
                result = connector.initialize_checkout(self.amount, self.name)
            elif self.provider == 'sslcommerz':
                result = connector.create_session({
                    'amount': self.amount,
                    'transaction_id': self.name,
                    'customer_name': self.partner_id.name or 'N/A',
                    'customer_email': self.customer_email or 'N/A',
                    'customer_phone': self.customer_phone or 'N/A',
                })
            else:
                raise UserError(_('Payment initiation not supported for provider: %s') % self.provider)

            if result.get('success'):
                self.write({
                    'gateway_reference': result.get('payment_id') or result.get('session_key'),
                    'state': 'authorized',
                })
                gateway_url = result.get('bkash_url') or result.get('gateway_url')
                if gateway_url:
                    return {
                        'type': 'ir.actions.act_url',
                        'url': gateway_url,
                        'target': 'self',
                    }
            else:
                self.write({
                    'state': 'failed',
                    'error_message': result.get('error'),
                })
                raise UserError(_('Payment initiation failed: %s') % result.get('error'))

        except UserError:
            raise
        except Exception as e:
            self.write({
                'state': 'failed',
                'error_message': str(e),
            })
            raise UserError(_('Payment initiation error: %s') % str(e))

    def action_process_callback(self, callback_data):
        """Process gateway callback after payment authorization.

        :param callback_data: Dictionary of callback parameters from gateway
        """
        self.ensure_one()
        connector = self.integration_id._get_connector()

        try:
            if self.provider == 'bkash':
                result = connector.execute_payment(self.gateway_reference)
            elif self.provider == 'sslcommerz':
                result = connector.validate_transaction(callback_data.get('val_id'))
            elif self.provider == 'nagad':
                result = connector.verify_payment(self.gateway_reference)
            else:
                raise UserError(_('Callback not supported for provider: %s') % self.provider)

            self.write({'gateway_response': json.dumps(result)})

            if result.get('success') or result.get('status') == 'VALID':
                self.write({
                    'state': 'completed',
                    'gateway_transaction_id': result.get('trx_id') or result.get('tran_id'),
                    'completed_at': fields.Datetime.now(),
                })
                self._create_payment_entry()
            else:
                self.write({
                    'state': 'failed',
                    'error_message': result.get('error') or 'Payment validation failed',
                })

        except Exception as e:
            self.write({
                'state': 'failed',
                'error_message': str(e),
            })

    def action_cancel(self):
        """Cancel a draft or pending transaction."""
        for rec in self:
            if rec.state not in ('draft', 'pending'):
                raise UserError(_('Only draft or pending transactions can be cancelled.'))
            rec.write({'state': 'cancelled'})

    def _create_payment_entry(self):
        """Create account payment entry for completed transaction."""
        self.ensure_one()
        if self.invoice_id:
            journal = self.env['account.journal'].search([
                ('type', '=', 'bank'),
                ('company_id', '=', self.company_id.id),
            ], limit=1)
            if journal:
                payment = self.env['account.payment'].create({
                    'payment_type': 'inbound',
                    'partner_type': 'customer',
                    'partner_id': self.partner_id.id,
                    'amount': self.amount,
                    'journal_id': journal.id,
                    'ref': f'{self.integration_id.name}: {self.gateway_transaction_id}',
                })
                payment.action_post()