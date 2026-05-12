# -*- coding: utf-8 -*-
from odoo import api, models


class SalesReturnReportPdf(models.AbstractModel):
    """PDF Report for Sales Return History."""
    _name = 'report.sd_sales_return.sales_return_report_pdf'
    _description = 'Sales Return Report PDF'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'date_from': data.get('date_from'),
            'date_to': data.get('date_to'),
            'partner': data.get('partner', 'All'),
            'state': data.get('state', 'All'),
            'returns': data.get('returns', []),
            'total_amount': sum(r.get('amount_total', 0) for r in data.get('returns', [])),
            'total_returns': len(data.get('returns', [])),
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }
