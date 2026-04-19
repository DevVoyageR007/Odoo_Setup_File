# -*- coding: utf-8 -*-
"""
Stock Location Extension for FEFO Strategy

This module extends stock.location to add FEFO removal strategy
configuration for locations.
"""
from odoo import api, fields, models


class StockLocation(models.Model):
    """
    Extend stock.location to add FEFO removal strategy support.

    Locations can be configured to use FEFO (First Expiry First Out)
    as their default removal strategy for perishable goods.
    """
    _inherit = 'stock.location'

    enforce_fefo = fields.Boolean(
        string='Enforce FEFO',
        default=False,
        help='If checked, this location will always use FEFO regardless of product settings. '
             'Requires FEFO removal strategy configured on the location or product category.',
    )

    quarantine_location = fields.Boolean(
        string='Is Quarantine Location',
        default=False,
        help='Stock in this location is pending quality inspection',
    )

    quality_hold = fields.Boolean(
        string='Quality Hold',
        default=False,
        help='Stock in this location is on quality hold and not available for reservation',
    )

    @api.onchange('quarantine_location')
    def _onchange_quarantine_location(self):
        """Set quality hold when marking as quarantine location."""
        if self.quarantine_location:
            self.quality_hold = True

    @api.model
    def get_quarantine_locations(self, warehouse_id=None):
        """
        Get all quarantine locations.

        Args:
            warehouse_id: Optional warehouse to filter by

        Returns:
            stock.location recordset
        """
        domain = [('quarantine_location', '=', True)]
        if warehouse_id:
            domain.append(('warehouse_id', '=', warehouse_id))
        return self.search(domain)