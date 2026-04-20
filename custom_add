# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class ProfitLossReport(models.AbstractModel):
    """Profit & Loss Report with Bangladesh-specific formatting."""
    _name = 'report.sd_reports_dashboard.profit_loss_report'
    _description = 'Profit & Loss Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Generate P&L report values.

        :param docids: Document IDs (unused for this report)
        :param data: Dictionary with date_from and date_to
        :returns: Report template context dictionary
        """
        date_from = data.get('date_from')
        date_to = data.get('date_to')

        revenue = self._get_account_balance('income', date_from, date_to)
        cogs = self._get_account_balance('expense_direct_cost', date_from, date_to)
        opex = self._get_account_balance('expense', date_from, date_to)

        gross_profit = revenue - cogs
        operating_profit = gross_profit - opex
        gross_margin = (gross_profit / revenue * 100) if revenue else 0
        operating_margin = (operating_profit / revenue * 100) if revenue else 0

        return {
            'doc_ids': docids,
            'date_from': date_from,
            'date_to': date_to,
            'revenue': revenue,
            'cogs': cogs,
            'gross_profit': gross_profit,
            'gross_margin': gross_margin,
            'operating_expenses': opex,
            'operating_profit': operating_profit,
            'operating_margin': operating_margin,
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }

    def _get_account_balance(self, account_type, date_from, date_to):
        """Get total balance for accounts of given type in period.

        :param account_type: Account type to filter
        :param date_from: Period start date
        :param date_to: Period end date
        :returns: Absolute balance value
        """
        accounts = self.env['account.account'].search([
            ('account_type', '=', account_type),
        ])
        if not accounts:
            return 0

        self.env.cr.execute("""
            SELECT COALESCE(SUM(aml.debit - aml.credit), 0)
            FROM account_move_line aml
            JOIN account_move am ON aml.move_id = am.id
            WHERE aml.account_id IN %s
              AND am.state = 'posted'
              AND am.date >= %s
              AND am.date <= %s
        """, (tuple(accounts.ids), date_from, date_to))
        return abs(self.env.cr.fetchone()[0])