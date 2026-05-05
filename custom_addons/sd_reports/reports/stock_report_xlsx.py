# -*- coding: utf-8 -*-

from odoo import models


class StockReportXlsx(models.AbstractModel):
    """Excel Report for Stock."""
    _name = 'report.sd_reports.stock_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Stock Report Excel'

    def generate_xlsx_report(self, workbook, data, objs):
        lines = data.get('lines', [])
        group_by = data.get('group_by', 'product')
        filters = data.get('filters', {})

        sheet = workbook.add_worksheet('Stock Report')

        # Formats
        bold = workbook.add_format({'bold': True})
        header = workbook.add_format({
            'bold': True, 'bg_color': '#4472C4',
            'font_color': 'white', 'border': 1,
        })
        currency_fmt = workbook.add_format({
            'num_format': '#,##0.00', 'border': 1,
        })
        qty_fmt = workbook.add_format({
            'num_format': '#,##0.00', 'border': 1,
        })
        cell_fmt = workbook.add_format({'border': 1})
        cat_fmt = workbook.add_format({
            'bold': True, 'bg_color': '#D9E2F3', 'border': 1,
        })
        total_fmt = workbook.add_format({
            'bold': True, 'bg_color': '#FFC000', 'border': 1,
        })
        total_num = workbook.add_format({
            'bold': True, 'bg_color': '#FFC000',
            'num_format': '#,##0.00', 'border': 1,
        })

        # Title
        company = self.env.company
        sheet.write(0, 0, company.name, bold)
        sheet.write(1, 0, 'Stock Report', bold)
        sheet.write(2, 0, f"Category: {filters.get('category', 'All')}")
        sheet.write(2, 3, f"Location: {filters.get('location', 'All')}")

        # Headers
        headers = [
            'Category', 'Product', 'Code',
            'Location', 'UoM', 'On Hand', 'Reserved', 'Available',
            'Cost Price', 'Stock Value',
        ]
        for col, title in enumerate(headers):
            sheet.write(4, col, title, header)

        # Data rows
        row = 5
        current_categ = None

        for line in lines:
            # Category separator row
            if group_by == 'category' and line['categ_name'] != current_categ:
                current_categ = line['categ_name']
                sheet.write(row, 0, current_categ, cat_fmt)
                for c in range(1, len(headers)):
                    sheet.write(row, c, '', cat_fmt)
                row += 1

            sheet.write(row, 0, line['categ_name'], cell_fmt)
            sheet.write(row, 1, line['product_name'], cell_fmt)
            sheet.write(row, 2, line['default_code'], cell_fmt)
            sheet.write(row, 3, line['location_name'], cell_fmt)
            sheet.write(row, 4, line['uom'], cell_fmt)
            sheet.write(row, 5, line['qty_on_hand'], qty_fmt)
            sheet.write(row, 6, line['qty_reserved'], qty_fmt)
            sheet.write(row, 7, line['qty_available'], qty_fmt)
            sheet.write(row, 8, line['cost_price'], currency_fmt)
            sheet.write(row, 9, line['stock_value'], currency_fmt)
            row += 1

        # Totals
        total_qty = sum(l['qty_on_hand'] for l in lines)
        total_reserved = sum(l['qty_reserved'] for l in lines)
        total_available = sum(l['qty_available'] for l in lines)
        total_value = sum(l['stock_value'] for l in lines)

        sheet.write(row, 0, 'TOTAL', total_fmt)
        sheet.write(row, 1, '', total_fmt)
        sheet.write(row, 2, '', total_fmt)
        sheet.write(row, 3, '', total_fmt)
        sheet.write(row, 4, '', total_fmt)
        sheet.write(row, 5, total_qty, total_num)
        sheet.write(row, 6, total_reserved, total_num)
        sheet.write(row, 7, total_available, total_num)
        sheet.write(row, 8, '', total_fmt)
        sheet.write(row, 9, total_value, total_num)

        # Column widths
        sheet.set_column('A:A', 25)
        sheet.set_column('B:B', 30)
        sheet.set_column('C:C', 18)
        sheet.set_column('D:D', 25)
        sheet.set_column('E:E', 8)
        sheet.set_column('F:F', 12)
        sheet.set_column('G:G', 12)
        sheet.set_column('H:H', 12)
        sheet.set_column('I:I', 14)
        sheet.set_column('J:J', 14)
