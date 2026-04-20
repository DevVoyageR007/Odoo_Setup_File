# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ReportWizard(models.TransientModel):
    """Wizard for generating date-range reports."""
    _name = 'sd.report.wizard'
    _description = 'Report Wizard'

    report_type = fields.Selection([
        ('profit_loss', 'Profit & Loss'),
        ('balance_sheet', 'Balance Sheet'),
        ('sales_summary', 'Sales Summary'),
        ('inventory_valuation', 'Inventory Valuation'),
    ], string='Report Type', required=True, default='profit_loss')
    date_from = fields.Date(string='From Date', required=True, default=fields.Date.today)
    date_to = fields.Date(string='To Date', required=True, default=fields.Date.today)
    as_of_date = fields.Date(string='As Of Date', default=fields.Date.today)
    warehouse_id = fields.Many2one('stock.warehouse', string='Warehouse')

    @api.constrains('date_from', 'date_to')
    def _check_dates(self):
        """Validate that date_from is before date_to."""
        for rec in self:
            if rec.date_from and rec.date_to and rec.date_from > rec.date_to:
                raise ValidationError(_('From Date must be before To Date.'))

    def action_generate_report(self):
        """Generate the selected report as PDF.

        :returns: Report action dictionary
        """
        self.ensure_one()

        report_refs = {
            'profit_loss': 'sd_reports_dashboard.action_profit_loss_report',
            'balance_sheet': 'sd_reports_dashboard.action_balance_sheet_report',
            'sales_summary': 'sd_reports_dashboard.action_sales_summary_report',
            'inventory_valuation': 'sd_reports_dashboard.action_inventory_valuation_report',
        }

        data = {
            'date_from': self.date_from,
            'date_to': self.date_to,
            'as_of_date': self.as_of_date,
            'warehouse_id': self.warehouse_id.id if self.warehouse_id else False,
        }

        return self.env.ref(report_refs[self.report_type]).report_action(self, data=data)