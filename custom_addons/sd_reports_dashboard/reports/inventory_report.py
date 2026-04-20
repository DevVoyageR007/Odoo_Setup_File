# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class InventoryValuationReport(models.AbstractModel):
    """Inventory Valuation Report with stock summary."""
    _name = 'report.sd_reports_dashboard.inventory_valuation_report'
    _description = 'Inventory Valuation Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Generate inventory valuation report values.

        :param data: Dictionary with warehouse_id (optional)
        :returns: Report template context dictionary
        """
        domain = [('location_id.usage', '=', 'internal')]
        warehouse_id = data.get('warehouse_id')
        if warehouse_id:
            warehouse = self.env['stock.warehouse'].browse(warehouse_id)
            if warehouse.lot_stock_id:
                domain.append(('location_id', 'child_of', warehouse.lot_stock_id.id))

        quants = self.env['stock.quant'].search(domain)

        product_data = {}
        for quant in quants:
            product = quant.product_id
            if product.id not in product_data:
                product_data[product.id] = {
                    'name': product.display_name,
                    'category': product.categ_id.name,
                    'quantity': 0,
                    'value': 0,
                    'uom': product.uom_id.name,
                }
            product_data[product.id]['quantity'] += quant.quantity
            product_data[product.id]['value'] += quant.quantity * product.standard_price

        total_value = sum(p['value'] for p in product_data.values())
        total_products = len(product_data)
        low_stock = [
            p for p in product_data.values()
            if p['quantity'] < 10 and p['quantity'] >= 0
        ]

        return {
            'doc_ids': docids,
            'products': sorted(product_data.values(), key=lambda x: x['value'], reverse=True),
            'total_value': total_value,
            'total_products': total_products,
            'low_stock_count': len(low_stock),
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }