# -*- coding: utf-8 -*-
"""
Stock Quant Extension for FEFO Implementation

This module extends stock.quant to implement FEFO (First Expiry First Out)
strategy for inventory reservation.
"""
from datetime import timedelta

from odoo import api, fields, models
from odoo.tools.translate import _


class StockQuant(models.Model):
    """
    Extend stock.quant to add FEFO-related computed fields.

    FEFO (First Expiry First Out) ensures that products closest to
    expiration are picked first, reducing waste from expired products.
    """
    _inherit = 'stock.quant'

    expiry_date = fields.Datetime(
        related='lot_id.expiration_date',
        store=True,
        readonly=True,
    )

    removal_date = fields.Datetime(
        related='lot_id.removal_date',
        store=True,
        readonly=True,
    )

    days_to_expiry = fields.Integer(
        compute='_compute_days_to_expiry',
        store=True,
        help='Number of days until this lot expires. Negative if already expired.',
    )

    is_near_expiry = fields.Boolean(
        compute='_compute_days_to_expiry',
        store=True,
        help='True if lot is within 30 days of expiry',
    )

    is_expired = fields.Boolean(
        compute='_compute_days_to_expiry',
        store=True,
        help='True if lot has already expired',
    )

    fefo_priority = fields.Integer(
        compute='_compute_fefo_priority',
        store=True,
        help='Priority for FEFO picking (lower = pick first)',
    )

    @api.depends('expiry_date')
    def _compute_days_to_expiry(self):
        """
        Calculate days remaining until expiry.

        Sets is_near_expiry for lots within 30 days and is_expired
        for lots past their expiry date.
        """
        today = fields.Date.today()
        near_expiry_threshold = int(
            self.env['ir.config_parameter'].sudo().get_param(
                'sd_multi_warehouse.near_expiry_days', '30'
            )
        )

        for quant in self:
            if quant.expiry_date:
                expiry_date = fields.Date.to_date(quant.expiry_date)
                delta = (expiry_date - today).days
                quant.days_to_expiry = delta
                quant.is_near_expiry = 0 < delta <= near_expiry_threshold
                quant.is_expired = delta <= 0
            else:
                quant.days_to_expiry = 9999
                quant.is_near_expiry = False
                quant.is_expired = False

    @api.depends('expiry_date', 'in_date', 'quantity')
    def _compute_fefo_priority(self):
        """
        Calculate FEFO priority for picking order.

        Lower priority value = pick first.
        Products without expiry get lowest priority (9999).
        """
        for quant in self:
            if quant.expiry_date and quant.quantity > 0:
                # Priority based on days to expiry (lower = more urgent)
                quant.fefo_priority = max(0, quant.days_to_expiry)
            else:
                quant.fefo_priority = 9999


    def action_view_quants_near_expiry(self):
        """
        Open view of quants near expiry.

        Returns:
            dict: Action dictionary for opening near-expiry quants view
        """
        return {
            'name': _('Near Expiry Stock'),
            'type': 'ir.actions.act_window',
            'res_model': 'stock.quant',
            'view_mode': 'list,form',
            'domain': [('is_near_expiry', '=', True), ('quantity', '>', 0)],
            'context': {'search_default_productgroup_by': 1},
        }

    def action_view_expired_quants(self):
        """
        Open view of expired quants.

        Returns:
            dict: Action dictionary for opening expired quants view
        """
        return {
            'name': _('Expired Stock'),
            'type': 'ir.actions.act_window',
            'res_model': 'stock.quant',
            'view_mode': 'list,form',
            'domain': [('is_expired', '=', True), ('quantity', '>', 0)],
            'context': {'search_default_productgroup_by': 1},
        }

    @api.model
    def _get_removal_strategy_order(self, removal_strategy):
        """Override to implement FEFO (First Expiry First Out) removal strategy.

        When removal_strategy is 'fefo', orders by expiry_date ascending
        so lots expiring soonest are picked first.

        :param removal_strategy: Name of the removal strategy
        :returns: SQL order by clause string
        """
        if removal_strategy == 'fefo':
            return 'expiry_date, in_date, id'
        return super()._get_removal_strategy_order(removal_strategy)

    @api.model
    def get_quants_by_expiry_status(self, warehouse_id=None):
        """
        Get summary of quants grouped by expiry status.

        Args:
            warehouse_id: Optional warehouse to filter by

        Returns:
            dict: Summary with expired, near_expiry, and ok quantities
        """
        domain = [('quantity', '>', 0)]
        if warehouse_id:
            domain.append(('location_id.warehouse_id', '=', warehouse_id))

        quants = self.search(domain)

        result = {
            'expired_qty': 0.0,
            'near_expiry_qty': 0.0,
            'ok_qty': 0.0,
            'expired_value': 0.0,
            'near_expiry_value': 0.0,
            'ok_value': 0.0,
        }

        for quant in quants:
            value = (quant.quantity * quant.product_id.standard_price) if quant.product_id else 0
            if quant.is_expired:
                result['expired_qty'] += quant.quantity
                result['expired_value'] += value
            elif quant.is_near_expiry:
                result['near_expiry_qty'] += quant.quantity
                result['near_expiry_value'] += value
            else:
                result['ok_qty'] += quant.quantity
                result['ok_value'] += value

        return result