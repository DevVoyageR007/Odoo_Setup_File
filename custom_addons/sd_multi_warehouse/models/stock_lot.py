# -*- coding: utf-8 -*-
"""
Stock Lot Extension for Multi-Warehouse Module

Enhances stock.lot with batch tracking, expiry management, quality status,
and import information for comprehensive lot-level traceability.
"""
from odoo import api, fields, models


class StockLot(models.Model):
    """
    Extend stock.lot with batch tracking, expiry management, and quality fields.

    Provides lot-level traceability including manufacturing dates, batch numbers,
    supplier lot references, quality status workflow, and import document linkages.
    """
    _inherit = 'stock.lot'

    # Expiry Management
    manufacturing_date = fields.Date(
        string='Manufacturing Date',
        help='Date the product was manufactured',
    )
    shelf_life_days = fields.Integer(
        string='Shelf Life (Days)',
        compute='_compute_shelf_life',
        store=True,
        help='Total shelf life in days from manufacturing to expiry',
    )
    remaining_life_days = fields.Integer(
        string='Remaining Life (Days)',
        compute='_compute_remaining_life',
        store=True,
        help='Number of days until expiry from today',
    )
    remaining_life_percent = fields.Float(
        string='Remaining Life (%)',
        compute='_compute_remaining_life',
        store=True,
        help='Percentage of shelf life remaining',
    )

    expiry_status = fields.Selection([
        ('no_expiry', 'No Expiry'),
        ('ok', 'OK'),
        ('near_expiry', 'Near Expiry'),
        ('expired', 'Expired'),
    ], string='Expiry Status', compute='_compute_expiry_status', store=True)

    days_remaining = fields.Integer(
        string='Days Remaining',
        compute='_compute_expiry_status',
        store=True,
    )

    # Batch Information
    batch_number = fields.Char(
        string='Batch Number',
        help='Internal batch number for this lot',
    )
    supplier_lot = fields.Char(
        string='Supplier Lot',
        help='Lot number assigned by the supplier',
    )
    certificate_number = fields.Char(
        string='Certificate Number',
        help='Quality certificate or analysis certificate number',
    )

    # Quality Status
    quality_status = fields.Selection([
        ('pending', 'Pending Inspection'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('quarantine', 'Quarantine'),
    ], string='Quality Status', default='pending', tracking=True,
        help='Quality inspection status of this lot')

    # Import Information
    lc_id = fields.Many2one(
        'sd.lc.master',
        string='LC Reference',
        help='Letter of Credit associated with this batch',
    )
    landing_cost_id = fields.Many2one(
        'sd.landing.cost',
        string='Landing Cost',
        help='Landing cost calculation for this batch',
    )

    # Traceability
    country_of_origin = fields.Many2one(
        'res.country',
        string='Country of Origin',
        help='Country where the product was manufactured',
    )

    @api.depends('manufacturing_date', 'expiration_date')
    def _compute_shelf_life(self):
        """Calculate total shelf life from manufacturing to expiry date."""
        for lot in self:
            if lot.manufacturing_date and lot.expiration_date:
                lot.shelf_life_days = (lot.expiration_date - lot.manufacturing_date).days
            else:
                lot.shelf_life_days = 0

    @api.depends('expiration_date', 'shelf_life_days')
    def _compute_remaining_life(self):
        """Calculate remaining shelf life in days and as a percentage."""
        today = fields.Date.today()
        for lot in self:
            if lot.expiration_date:
                lot.remaining_life_days = max(0, (lot.expiration_date - today).days)
                if lot.shelf_life_days and lot.shelf_life_days > 0:
                    lot.remaining_life_percent = (
                        lot.remaining_life_days / lot.shelf_life_days
                    ) * 100
                else:
                    lot.remaining_life_percent = 0.0
            else:
                lot.remaining_life_days = 0
                lot.remaining_life_percent = 0.0

    @api.depends('expiration_date')
    def _compute_expiry_status(self):
        """Compute expiry status based on expiration date."""
        today = fields.Date.today()
        near_expiry_days = int(self.env['ir.config_parameter'].sudo().get_param(
            'sd_multi_warehouse.near_expiry_days', '30'))

        for lot in self:
            if not lot.expiration_date:
                lot.expiry_status = 'no_expiry'
                lot.days_remaining = 0
            else:
                days_remaining = (lot.expiration_date - today).days
                lot.days_remaining = max(0, days_remaining)

                if days_remaining <= 0:
                    lot.expiry_status = 'expired'
                elif days_remaining <= near_expiry_days:
                    lot.expiry_status = 'near_expiry'
                else:
                    lot.expiry_status = 'ok'
