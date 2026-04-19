# -*- coding: utf-8 -*-
"""
Stock Alert Model

This model provides stock alerts for low stock and expiry notifications.
"""
from datetime import timedelta

from odoo import api, fields, models, _
from odoo.tools.translate import html_translate


class StockAlert(models.Model):
    """
    Stock Alert for low stock and expiry notifications.

    Alerts can be generated automatically by cron jobs or manually
    for inventory management.
    """
    _name = 'sd.stock.alert'
    _description = 'Stock Alert'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'
    _order = 'create_date desc'

    name = fields.Char(
        string='Alert Title',
        required=True,
    )
    alert_type = fields.Selection([
        ('low_stock', 'Low Stock'),
        ('near_expiry', 'Near Expiry'),
        ('expired', 'Expired'),
        ('overstock', 'Overstock'),
        ('qc_pending', 'QC Pending'),
    ], string='Alert Type', required=True, default='low_stock')
    severity = fields.Selection([
        ('info', 'Information'),
        ('warning', 'Warning'),
        ('critical', 'Critical'),
    ], string='Severity', default='warning')
    state = fields.Selection([
        ('active', 'Active'),
        ('acknowledged', 'Acknowledged'),
        ('resolved', 'Resolved'),
        ('dismissed', 'Dismissed'),
    ], string='Status', default='active', tracking=True)
    product_id = fields.Many2one(
        'product.product',
        string='Product',
    )
    lot_id = fields.Many2one(
        'stock.lot',
        string='Lot/Serial',
    )
    warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Warehouse',
    )
    location_id = fields.Many2one(
        'stock.location',
        string='Location',
    )
    quantity = fields.Float(
        string='Quantity',
    )
    threshold_qty = fields.Float(
        string='Threshold Quantity',
        help='The minimum quantity threshold',
    )
    expiry_date = fields.Date(
        string='Expiry Date',
    )
    days_remaining = fields.Integer(
        string='Days Remaining',
    )
    message = fields.Text(
        string='Message',
    )
    html_message = fields.Html(
        string='HTML Message',
        sanitize_style=True,
    )
    user_ids = fields.Many2many(
        'res.users',
        string='Assigned To',
    )
    resolution_notes = fields.Text(
        string='Resolution Notes',
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    active = fields.Boolean(default=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Create alert and send notifications."""
        records = super().create(vals_list)
        for record in records:
            if record.state == 'active':
                record._send_notification()
        return records

    def _send_notification(self):
        """
        Send notification for this alert.

        Creates mail activities for assigned users.
        """
        self.ensure_one()
        if not self.user_ids:
            return

        activity_type = self.env.ref('mail.mail_activity_data_todo')
        for user in self.user_ids:
            self.env['mail.activity'].create({
                'activity_type_id': activity_type.id,
                'summary': self.name,
                'note': self.html_message or self.message,
                'user_id': user.id,
                'res_model_id': self.env['ir.model']._get(self._name).id,
                'res_id': self.id,
            })

    def action_acknowledge(self):
        """Acknowledge the alert."""
        self.write({'state': 'acknowledged'})
        return True

    def action_resolve(self):
        """Resolve the alert."""
        self.write({
            'state': 'resolved',
        })
        return True

    def action_dismiss(self):
        """Dismiss the alert."""
        self.write({'state': 'dismissed'})
        return True

    def action_view_stock(self):
        """
        Open view of related stock.

        Returns:
            dict: Action dictionary
        """
        self.ensure_one()
        domain = [('quantity', '>', 0)]
        if self.product_id:
            domain.append(('product_id', '=', self.product_id.id))
        if self.lot_id:
            domain.append(('lot_id', '=', self.lot_id.id))
        if self.location_id:
            domain.append(('location_id', '=', self.location_id.id))
        elif self.warehouse_id:
            domain.append(('location_id', 'child_of', self.warehouse_id.lot_stock_id.id))

        return {
            'name': _('Stock'),
            'type': 'ir.actions.act_window',
            'res_model': 'stock.quant',
            'view_mode': 'list,form',
            'domain': domain,
            'context': {'create': False},
        }

    @api.model
    def _cron_generate_low_stock_alerts(self):
        """
        Cron job to generate low stock alerts.

        Checks all products with stock below minimum threshold.
        """
        ProductProduct = self.env['product.product']
        StockQuant = self.env['stock.quant']
        Warehouse = self.env['stock.warehouse']

        warehouses = Warehouse.search([('is_active_for_sd', '=', True)])

        for warehouse in warehouses:
            # Get all products with stock in this warehouse
            quants = StockQuant.search([
                ('location_id', 'child_of', warehouse.lot_stock_id.id),
                ('quantity', '>', 0),
            ])

            product_ids = quants.mapped('product_id')

            for product in product_ids:
                # Get total quantity in warehouse
                product_quants = StockQuant.search([
                    ('product_id', '=', product.id),
                    ('location_id', 'child_of', warehouse.lot_stock_id.id),
                ])
                total_qty = sum(product_quants.mapped('quantity'))

                # Check against reorder point
                if product.reordering_min_qty and total_qty < product.reordering_min_qty:
                    # Check if alert already exists
                    existing = self.search([
                        ('alert_type', '=', 'low_stock'),
                        ('product_id', '=', product.id),
                        ('warehouse_id', '=', warehouse.id),
                        ('state', 'in', ['active', 'acknowledged']),
                    ], limit=1)

                    if not existing:
                        self.create({
                            'name': _('Low Stock: %s - %s') % (product.name, warehouse.name),
                            'alert_type': 'low_stock',
                            'severity': 'warning' if total_qty > 0 else 'critical',
                            'product_id': product.id,
                            'warehouse_id': warehouse.id,
                            'quantity': total_qty,
                            'threshold_qty': product.reordering_min_qty,
                            'message': _(
                                'Product %s has fallen below the minimum stock level. '
                                'Current: %.2f, Minimum: %.2f'
                            ) % (product.name, total_qty, product.reordering_min_qty),
                            'html_message': _(
                                '<p><strong>Low Stock Alert</strong></p>'
                                '<p>Product: %s</p>'
                                '<p>Warehouse: %s</p>'
                                '<p>Current Quantity: %.2f</p>'
                                '<p>Minimum Threshold: %.2f</p>'
                            ) % (product.name, warehouse.name, total_qty, product.reordering_min_qty),
                        })

    @api.model
    def _cron_generate_expiry_alerts(self):
        """
        Cron job to generate expiry alerts.

        Checks all lots for near-expiry and expired status.
        """
        StockLot = self.env['stock.lot']
        StockQuant = self.env['stock.quant']

        near_expiry_days = int(
            self.env['ir.config_parameter'].sudo().get_param(
                'sd_multi_warehouse.near_expiry_days', '30'
            )
        )
        today = fields.Date.today()
        near_expiry_date = today + timedelta(days=near_expiry_days)

        # Find near-expiry lots
        near_expiry_lots = StockLot.search([
            ('expiration_date', '<=', near_expiry_date),
            ('expiration_date', '>', today),
        ])

        for lot in near_expiry_lots:
            # Get quants with stock
            quants = StockQuant.search([
                ('lot_id', '=', lot.id),
                ('quantity', '>', 0),
            ])

            if not quants:
                continue

            days_remaining = (lot.expiration_date - today).days

            for quant in quants:
                warehouse = quant.location_id.warehouse_id
                if not warehouse or not warehouse.is_active_for_sd:
                    continue

                # Check if alert already exists
                existing = self.search([
                    ('alert_type', '=', 'near_expiry'),
                    ('lot_id', '=', lot.id),
                    ('warehouse_id', '=', warehouse.id),
                    ('state', 'in', ['active', 'acknowledged']),
                ], limit=1)

                if not existing:
                    self.create({
                        'name': _('Near Expiry: %s - %s') % (lot.product_id.name, lot.name),
                        'alert_type': 'near_expiry',
                        'severity': 'warning' if days_remaining > 7 else 'critical',
                        'product_id': lot.product_id.id,
                        'lot_id': lot.id,
                        'warehouse_id': warehouse.id,
                        'location_id': quant.location_id.id,
                        'quantity': quant.quantity,
                        'expiry_date': lot.expiration_date,
                        'days_remaining': days_remaining,
                        'message': _(
                            'Lot %s of product %s will expire in %d days. '
                            'Expiry date: %s, Quantity: %.2f'
                        ) % (lot.name, lot.product_id.name, days_remaining,
                             lot.expiration_date, quant.quantity),
                        'html_message': _(
                            '<p><strong>Near Expiry Alert</strong></p>'
                            '<p>Product: %s</p>'
                            '<p>Lot: %s</p>'
                            '<p>Warehouse: %s</p>'
                            '<p>Days Remaining: %d</p>'
                            '<p>Expiry Date: %s</p>'
                            '<p>Quantity: %.2f</p>'
                        ) % (lot.product_id.name, lot.name, warehouse.name,
                             days_remaining, lot.expiration_date, quant.quantity),
                    })

        # Find expired lots
        expired_lots = StockLot.search([
            ('expiration_date', '<=', today),
        ])

        for lot in expired_lots:
            quants = StockQuant.search([
                ('lot_id', '=', lot.id),
                ('quantity', '>', 0),
            ])

            if not quants:
                continue

            for quant in quants:
                warehouse = quant.location_id.warehouse_id
                if not warehouse or not warehouse.is_active_for_sd:
                    continue

                existing = self.search([
                    ('alert_type', '=', 'expired'),
                    ('lot_id', '=', lot.id),
                    ('warehouse_id', '=', warehouse.id),
                    ('state', 'in', ['active', 'acknowledged']),
                ], limit=1)

                if not existing:
                    self.create({
                        'name': _('EXPIRED: %s - %s') % (lot.product_id.name, lot.name),
                        'alert_type': 'expired',
                        'severity': 'critical',
                        'product_id': lot.product_id.id,
                        'lot_id': lot.id,
                        'warehouse_id': warehouse.id,
                        'location_id': quant.location_id.id,
                        'quantity': quant.quantity,
                        'expiry_date': lot.expiration_date,
                        'days_remaining': (lot.expiration_date - today).days,
                        'message': _(
                            'CRITICAL: Lot %s of product %s has EXPIRED on %s. '
                            'Quantity still in stock: %.2f'
                        ) % (lot.name, lot.product_id.name, lot.expiration_date, quant.quantity),
                        'html_message': _(
                            '<p><strong style="color: red;">EXPIRED STOCK ALERT</strong></p>'
                            '<p>Product: %s</p>'
                            '<p>Lot: %s</p>'
                            '<p>Warehouse: %s</p>'
                            '<p>Expiry Date: %s</p>'
                            '<p>Expired Quantity: %.2f</p>'
                        ) % (lot.product_id.name, lot.name, warehouse.name,
                             lot.expiration_date, quant.quantity),
                    })
