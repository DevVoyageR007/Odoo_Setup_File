# -*- coding: utf-8 -*-

from odoo import models


class StockReportPdf(models.AbstractModel):
    """PDF Report for Stock."""
    _name = 'report.sd_reports.stock_report_pdf'
    _description = 'Stock Report PDF'

    def _get_report_values(self, docids, data=None):
        lines = data.get('lines', [])
        group_by = data.get('group_by', 'product')
        filters = data.get('filters', {})

        grouped = {}
        for line in lines:
            key = line['categ_name'] if group_by == 'category' else line['product_name']
            if key not in grouped:
                grouped[key] = []
            grouped[key].append(line)

        total_qty = sum(l['qty_on_hand'] for l in lines)
        total_reserved = sum(l['qty_reserved'] for l in lines)
        total_available = sum(l['qty_available'] for l in lines)
        total_value = sum(l['stock_value'] for l in lines)

        return {
            'lines': lines,
            'grouped': grouped,
            'group_by': group_by,
            'filters': filters,
            'total_qty': total_qty,
            'total_reserved': total_reserved,
            'total_available': total_available,
            'total_value': total_value,
        }
