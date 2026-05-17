# -*- coding: utf-8 -*-

from odoo import models


class DailyInvoiceReportXlsx(models.AbstractModel):
    """Excel Report for Daily Invoices."""
    _name = 'report.sd_reports.daily_invoice_report_xlsx'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Daily Invoice Report Excel'

    def generate_xlsx_report(self, workbook, data, objs):
        date = data.get('date', '')
        zone = data.get('zone', '')
        block_area = data.get('block_area', '')
        lines = data.get('lines', [])

        sheet = workbook.add_worksheet('Daily Invoice Report')

        # Formats
        bold = workbook.add_format({'bold': True})
        header = workbook.add_format({
            'bold': True, 'bg_color': '#4472C4',
            'font_color': 'white', 'border': 1,
        })
        currency_fmt = workbook.add_format({
            'num_format': '#,##0.00', 'border': 1,
        })
        cell_fmt = workbook.add_format({'border': 1})
        total_fmt = workbook.add_format({
            'bold': True, 'bg_color': '#D9E2F3', 'border': 1,
        })
        total_currency = workbook.add_format({
            'bold': True, 'bg_color': '#D9E2F3',
            'num_format': '#,##0.00', 'border': 1,
        })

        # Title
        company = self.env.company
        sheet.write(0, 0, company.name, bold)
        sheet.write(1, 0, f'Daily Invoice Report - {date}', bold)
        row_idx = 2
        if zone:
            sheet.write(row_idx, 0, f'Zone: {zone}', bold)
            row_idx += 1
        if block_area:
            sheet.write(row_idx, 0, f'Block Area: {block_area}', bold)
            row_idx += 1

        # Headers
        header_row = row_idx + 1
        for col, title in enumerate(['Customer Name', 'Invoice Amount', 'Number of Invoices']):
            sheet.write(header_row, col, title, header)

        # Data rows
        row = header_row + 1
        for line in lines:
            sheet.write(row, 0, line['customer_name'], cell_fmt)
            sheet.write(row, 1, line['invoice_amount'], currency_fmt)
            sheet.write(row, 2, line['invoice_count'], cell_fmt)
            row += 1

        # Totals
        total_amount = sum(l['invoice_amount'] for l in lines)
        total_count = sum(l['invoice_count'] for l in lines)
        sheet.write(row, 0, 'Total', total_fmt)
        sheet.write(row, 1, total_amount, total_currency)
        sheet.write(row, 2, total_count, total_fmt)

        # Column widths
        sheet.set_column('A:A', 30)
        sheet.set_column('B:B', 18)
        sheet.set_column('C:C', 20)
