# -*- coding: utf-8 -*-
"""
Stock Report Wizard

Provides a wizard for generating inventory reports filtered by warehouse
and expiry status.
"""
from odoo import api, fields, models, _


class StockReportWizard(models.TransientModel):
    """
    Wizard for generating stock reports.

    Allows filtering by warehouse, product category, and expiry status
    to generate expiry and inventory summary reports.
    """
    _name = 'sd.stock.report.wizard'
    _description = 'Stock Report Wizard'

    warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Warehouse',
        help='Filter by warehouse. Leave empty for all warehouses.',
    )
    product_category_ids = fields.Many2many(
        'product.category',
        string='Product Categories',
        help='Filter by product category. Leave empty for all categories.',
    )
    expiry_status_filter = fields.Selection([
        ('all', 'All'),
        ('expired', 'Expired Only'),
        ('near_expiry', 'Near Expiry Only'),
        ('ok', 'OK Only'),
    ], string='Expiry Filter', default='all',
        help='Filter by expiry status')
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    report_date = fields.Date(
        string='Report Date',
        default=fields.Date.today,
    )
    report_type = fields.Selection([
        ('expiry', 'Stock Expiry Report'),
        ('inventory', 'Warehouse Inventory Summary'),
    ], string='Report Type', default='expiry', required=True)

    def _get_expiry_report_lines(self):
        """
        Get report lines for the stock expiry report.

        Returns:
            list: List of dictionaries with report line data
        """
        self.ensure_one()
        domain = [('quantity', '>', 0)]

        if self.warehouse_id:
            domain.append(('location_id', 'child_of', self.warehouse_id.lot_stock_id.id))

        quants = self.env['stock.quant'].search(domain)

        lines = []
        for quant in quants:
            if not quant.lot_id:
                continue

            if self.product_category_ids:
                if quant.product_id.categ_id not in self.product_category_ids:
                    continue

            is_expired = quant.is_expired
            is_near_expiry = quant.is_near_expiry

            if self.expiry_status_filter == 'expired' and not is_expired:
                continue
            if self.expiry_status_filter == 'near_expiry' and not is_near_expiry:
                continue
            if self.expiry_status_filter == 'ok' and (is_expired or is_near_expiry):
                continue

            days_remaining = quant.days_to_expiry if quant.days_to_expiry != 9999 else 0

            lines.append({
                'product_id': quant.product_id,
                'lot_name': quant.lot_id.name,
                'batch_number': quant.lot_id.batch_number or '',
                'expiry_date': quant.lot_id.expiration_date or '',
                'days_remaining': days_remaining,
                'quantity': quant.quantity,
                'location_name': quant.location_id.display_name,
                'is_expired': is_expired,
                'is_near_expiry': is_near_expiry,
            })

        lines.sort(key=lambda x: x['days_remaining'] or 9999)
        return lines

    def _get_inventory_summary_lines(self):
        """
        Get report lines for the warehouse inventory summary.

        Returns:
            list: List of dictionaries with inventory summary data
        """
        self.ensure_one()
        domain = [('quantity', '>', 0)]

        if self.warehouse_id:
            domain.append(('location_id', 'child_of', self.warehouse_id.lot_stock_id.id))

        quants = self.env['stock.quant'].search(domain)

        lines = []
        for quant in quants:
            if self.product_category_ids:
                if quant.product_id.categ_id not in self.product_category_ids:
                    continue

            is_expired = quant.is_expired
            is_near_expiry = quant.is_near_expiry

            lines.append({
                'product_id': quant.product_id,
                'category': quant.product_id.categ_id.display_name,
                'lot_name': quant.lot_id.name if quant.lot_id else '',
                'qty_on_hand': quant.quantity,
                'qty_reserved': quant.reserved_quantity,
                'qty_available': quant.quantity - quant.reserved_quantity,
                'expiry_date': quant.lot_id.expiration_date if quant.lot_id else '',
                'is_expired': is_expired,
                'is_near_expiry': is_near_expiry,
            })

        return lines

    def action_generate_report(self):
        """
        Generate the selected report.

        Returns:
            dict: Action to print the selected report
        """
        self.ensure_one()
        if self.report_type == 'expiry':
            report_action = self.env.ref('sd_multi_warehouse.action_report_stock_expiry')
        else:
            report_action = self.env.ref('sd_multi_warehouse.action_report_warehouse_inventory')

        return report_action.report_action(self)
