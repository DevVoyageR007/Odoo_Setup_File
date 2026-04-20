# -*- coding: utf-8 -*-
from odoo import api, fields, models


class EcommerceSyncLog(models.Model):
    """E-commerce Sync Log for all Bangladesh platforms.

    Tracks sync operations including product, order, inventory, and customer
    syncs. Records timing, record counts, and error details.

    Reference: INT-001 Section 5 (Sync Logging)
    """
    _name = 'sd.ecommerce.sync.log'
    _description = 'E-commerce Sync Log'
    _order = 'start_time desc'

    channel_id = fields.Many2one(
        'sd.ecommerce.channel',
        string='Channel',
        required=True,
        ondelete='cascade',
    )
    platform = fields.Selection(
        related='channel_id.platform',
        string='Platform',
        store=True,
    )
    sync_type = fields.Selection([
        ('product', 'Product'),
        ('order', 'Order'),
        ('inventory', 'Inventory'),
        ('customer', 'Customer'),
    ], string='Sync Type', required=True)
    direction = fields.Selection([
        ('import', 'Import'),
        ('export', 'Export'),
    ], string='Direction', required=True)

    start_time = fields.Datetime(
        string='Start Time',
        required=True,
        default=fields.Datetime.now,
    )
    end_time = fields.Datetime(
        string='End Time',
    )
    duration = fields.Float(
        string='Duration (seconds)',
        compute='_compute_duration',
    )

    records_processed = fields.Integer(
        string='Records Processed',
        default=0,
    )
    records_success = fields.Integer(
        string='Records Success',
        default=0,
    )
    records_failed = fields.Integer(
        string='Records Failed',
        compute='_compute_failed',
    )

    state = fields.Selection([
        ('running', 'Running'),
        ('done', 'Completed'),
        ('error', 'Error'),
    ], string='Status', default='running')
    error_message = fields.Text(
        string='Error Message',
    )
    raw_data = fields.Text(
        string='Raw Data (Debug)',
    )

    @api.depends('start_time', 'end_time')
    def _compute_duration(self):
        """Compute duration in seconds from start and end times."""
        for log in self:
            if log.start_time and log.end_time:
                delta = log.end_time - log.start_time
                log.duration = delta.total_seconds()
            else:
                log.duration = 0.0

    @api.depends('records_processed', 'records_success')
    def _compute_failed(self):
        """Compute failed records as processed minus success."""
        for log in self:
            log.records_failed = log.records_processed - log.records_success