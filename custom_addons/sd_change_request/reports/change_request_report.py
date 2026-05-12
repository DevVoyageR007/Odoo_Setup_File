# -*- coding: utf-8 -*-
from odoo import api, models


class ChangeRequestReportPdf(models.AbstractModel):
    """PDF Report for Change Request History."""
    _name = 'report.sd_change_request.change_request_report_pdf'
    _description = 'Change Request Report PDF'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'date_from': data.get('date_from'),
            'date_to': data.get('date_to'),
            'partner': data.get('partner', 'All'),
            'source': data.get('source', 'All'),
            'state': data.get('state', 'All'),
            'requests': data.get('requests', []),
            'total_requests': len(data.get('requests', [])),
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }
