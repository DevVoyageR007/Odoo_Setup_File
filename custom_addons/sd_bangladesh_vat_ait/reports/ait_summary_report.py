# -*- coding: utf-8 -*-
from datetime import date

from odoo import api, fields, models


class AitSummaryReport(models.TransientModel):
    """Wizard for AIT Summary Report."""

    _name = 'sd.ait.summary.wizard'
    _description = 'AIT Summary Report Wizard'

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
        """Generate AIT summary report."""
        data = {
            'date_from': self.date_from,
            'date_to': self.date_to,
        }
        return self.env.ref(
            'sd_bangladesh_vat_ait.action_report_ait_summary',
        ).report_action(self, data=data)


class AitSummaryReportAbstract(models.AbstractModel):
    """QWeb report for AIT Summary."""

    _name = 'report.sd_bangladesh_vat_ait.report_ait_summary_document'
    _description = 'AIT Summary Report'

    def _get_report_values(self, docids, data=None):
        """Return report values for AIT summary.

        :param docids: wizard record ids
        :param data: data dict with date_from, date_to, company_id
        :return: dict of report values
        """
        docs = self.env['sd.ait.summary.wizard'].browse(docids)
        AitDeduction = self.env['sd.ait.deduction']
        domain = [
            ('deduction_date', '>=', data['date_from']),
            ('deduction_date', '<=', data['date_to']),
            ('state', 'in', ['deducted', 'paid']),
        ]
        deductions = AitDeduction.search(domain)
        return {
            'doc_ids': docids,
            'doc_model': 'sd.ait.summary.wizard',
            'docs': docs,
            'date_from': data['date_from'],
            'date_to': data['date_to'],
            'deductions': deductions,
            'total_base': sum(d.base_amount for d in deductions),
            'total_ait': sum(d.ait_amount for d in deductions),
            'total_net': sum(d.net_payable for d in deductions),
        }