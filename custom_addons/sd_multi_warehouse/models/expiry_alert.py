# -*- coding: utf-8 -*-
"""
Expiry Alert Configuration Model

This module provides configurable expiry alert notifications.
"""
from datetime import timedelta

from odoo import api, fields, models
from odoo.tools.translate import _


class ExpiryAlertConfig(models.Model):
    """Configuration for expiry alert notifications."""
    _name = 'sd.expiry.alert.config'
    _description = 'Expiry Alert Configuration'

    name = fields.Char(required=True)
    days_before_expiry = fields.Integer(
        string='Days Before Expiry',
        required=True,
        default=30,
        help='Number of days before expiry to trigger alerts'
    )
    alert_type = fields.Selection([
        ('email', 'Email'),
        ('activity', 'Activity'),
        ('both', 'Both'),
    ], string='Alert Type', default='both')
    user_ids = fields.Many2many('res.users', string='Notify Users')
    product_category_ids = fields.Many2many(
        'product.category',
        string='Product Categories',
        help='Filter products by category. If empty, applies to all categories.'
    )
    warehouse_ids = fields.Many2many(
        'stock.warehouse',
        string='Warehouses',
        help='Filter by warehouse. If empty, applies to all warehouses.'
    )
    active = fields.Boolean(default=True)

    def toggle_active(self):
        """Toggle active status."""
        for record in self:
            record.active = not record.active

    def action_send_alerts(self):
        """Send expiry alerts based on this configuration."""
        today = fields.Date.today()
        alert_date = today + timedelta(days=self.days_before_expiry)

        domain = [
            ('expiration_date', '<=', alert_date),
            ('expiration_date', '>', today),
        ]

        if self.product_category_ids:
            domain.append(('product_id.categ_id', 'in', self.product_category_ids.ids))

        lots = self.env['stock.lot'].search(domain)

        for lot in lots:
            quants = self.env['stock.quant'].search([
                ('lot_id', '=', lot.id),
                ('quantity', '>', 0),
            ])

            if self.warehouse_ids:
                quants = quants.filtered(
                    lambda q: q.location_id.warehouse_id in self.warehouse_ids
                )

            if quants:
                self._send_expiry_alert(lot, quants)

        return True

    def _send_expiry_alert(self, lot, quants):
        """Send expiry alert for a lot."""
        self.ensure_one()
        total_qty = sum(quants.mapped('quantity'))
        days_remaining = (lot.expiration_date - fields.Date.today()).days

        subject = _('Expiry Alert: %s - %s') % (lot.product_id.name, lot.name)
        body = _("""
            <p><strong>Expiry Alert</strong></p>
            <p>Product: %s</p>
            <p>Lot: %s</p>
            <p>Expiry Date: %s</p>
            <p>Days Remaining: %s</p>
            <p>Available Quantity: %s</p>
        """) % (lot.product_id.name, lot.name, lot.expiration_date, days_remaining, total_qty)

        if self.alert_type in ('email', 'both') and self.user_ids:
            self.env['mail.mail'].create({
                'subject': subject,
                'body_html': body,
                'email_to': ','.join(self.user_ids.mapped('email')),
            }).send()

        if self.alert_type in ('activity', 'both') and self.user_ids:
            for user in self.user_ids:
                self.env['mail.activity'].create({
                    'activity_type_id': self.env.ref('mail.mail_activity_data_todo').id,
                    'summary': subject,
                    'note': body,
                    'user_id': user.id,
                    'res_model_id': self.env['ir.model']._get('stock.lot').id,
                    'res_id': lot.id,
                })

    @api.model
    def _cron_check_expiry_alerts(self):
        """Cron job to check and send expiry alerts."""
        configs = self.search([('active', '=', True)])
        for config in configs:
            config.action_send_alerts()