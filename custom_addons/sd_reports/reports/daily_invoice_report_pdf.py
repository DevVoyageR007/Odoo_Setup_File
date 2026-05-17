# -*- coding: utf-8 -*-

from odoo import api, models


class DailyInvoiceReportPDF(models.AbstractModel):
    """PDF Report for Daily Invoices."""
    _name = 'report.sd_reports.daily_invoice_report_pdf'
    _description = 'Daily Invoice Report PDF'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'doc_ids': docids,
            'date': data.get('date'),
            'zone': data.get('zone', ''),
            'block_area': data.get('block_area', ''),
            'lines': data.get('lines', []),
            'total_amount': sum(l['invoice_amount'] for l in data.get('lines', [])),
            'total_invoices': sum(l['invoice_count'] for l in data.get('lines', [])),
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }
