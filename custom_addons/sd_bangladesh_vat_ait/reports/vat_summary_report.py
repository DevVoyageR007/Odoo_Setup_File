# -*- coding: utf-8 -*-
from datetime import date

from odoo import api, fields, models


class VatSummaryReport(models.TransientModel):
    """Wizard for VAT Summary Report."""

    _name = 'sd.vat.summary.wizard'
    _description = 'VAT Summary Report Wizard'

    date_from = fields.Date(
        string='From Date',
        required=True,
        default=lambda self: date(date.today().year, 1, 1),
    )
    date_to = fields.Date(
        string='To Date',
        required=True,
        default=fields.Date.today,
    )
    company_id = fields.Many2one(
        'res.company',
        default=lambda self: self.env.company,
    )

    def action_generate_report(self):
        """Generate VAT summary report."""
        data = {
            'date_from': self.date_from,
            'date_to': self.date_to,
        }
        return self.env.ref(
            'sd_bangladesh_vat_ait.action_report_vat_summary',
        ).report_action(self, data=data)


class VatSummaryReportAbstract(models.AbstractModel):
    """QWeb report for VAT Summary."""

    _name = 'report.sd_bangladesh_vat_ait.report_vat_summary_document'
    _description = 'VAT Summary Report'

    def _get_report_values(self, docids, data=None):
        """Return report values for VAT summary.

        :param docids: wizard record ids
        :param data: data dict with date_from, date_to, company_id
        :return: dict of report values
        """
        docs = self.env['sd.vat.summary.wizard'].browse(docids)
        Mushak63 = self.env['sd.mushak.6.3']
        domain = [
            ('challan_date', '>=', data['date_from']),
            ('challan_date', '<=', data['date_to']),
            ('state', '=', 'validated'),
        ]
        challans = Mushak63.search(domain)
        return {
            'doc_ids': docids,
            'doc_model': 'sd.vat.summary.wizard',
            'docs': docs,
            'date_from': data['date_from'],
            'date_to': data['date_to'],
            'challans': challans,
            'total_taxable': sum(c.total_taxable_value for c in challans),
            'total_vat': sum(c.total_vat for c in challans),
            'total_sd': sum(c.total_sd for c in challans),
            'total_amount': sum(c.total_amount for c in challans),
        }