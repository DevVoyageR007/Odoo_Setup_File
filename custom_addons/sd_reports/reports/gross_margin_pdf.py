# -*- coding: utf-8 -*-
from odoo import api, models


class GrossMarginPdf(models.AbstractModel):
    """PDF Report for Product Gross Margin."""
    _name = 'report.sd_reports.report_gross_margin_pdf'
    _description = 'Product Gross Margin Report PDF'

    @api.model
    def _get_report_values(self, docids, data=None):
        wizard = self.env['sales.gross.margin.wizard'].browse(docids)
        report_data = wizard._get_report_data()
        return {
            'wizard': wizard,
            'lines': report_data['lines'],
            'summary': report_data['summary'],
            'insights': report_data['insights'],
        }
