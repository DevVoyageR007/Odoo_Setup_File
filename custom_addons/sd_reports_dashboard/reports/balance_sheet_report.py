# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class BalanceSheetReport(models.AbstractModel):
    """Balance Sheet Report with Bangladesh-specific formatting."""
    _name = 'report.sd_reports_dashboard.balance_sheet_report'
    _description = 'Balance Sheet Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Generate Balance Sheet report values.

        :param data: Dictionary with as_of_date
        :returns: Report template context dictionary
        """
        as_of_date = data.get('as_of_date', fields.Date.today())

        asset_types = (
            'asset_receivable', 'asset_cash', 'asset_current',
            'asset_non_current', 'asset_prepayments', 'asset_fixed',
        )
        liability_types = (
            'liability_payable', 'liability_credit_card',
            'liability_current', 'liability_non_current',
        )

        total_assets = self._get_balance_as_of(asset_types, as_of_date)
        total_liabilities = self._get_balance_as_of(liability_types, as_of_date)
        total_equity = self._get_balance_as_of(('equity',), as_of_date)

        return {
            'doc_ids': docids,
            'as_of_date': as_of_date,
            'total_assets': total_assets,
            'total_liabilities': total_liabilities,
            'total_equity': total_equity,
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }

    def _get_balance_as_of(self, account_types, as_of_date):
        """Get account balance as of a specific date.

        :param account_types: Tuple of account types to include
        :param as_of_date: Cutoff date
        :returns: Total balance value
        """
        accounts = self.env['account.account'].search([
            ('account_type', 'in', account_types),
        ])
        if not accounts:
            return 0

        self.env.cr.execute("""
            SELECT COALESCE(SUM(debit - credit), 0)
            FROM account_move_line aml
            JOIN account_move am ON aml.move_id = am.id
            WHERE aml.account_id IN %s
              AND am.state = 'posted'
              AND am.date <= %s
        """, (tuple(accounts.ids), as_of_date))
        return self.env.cr.fetchone()[0]