"""19.0.1.7.6 — point the accounting KPI widgets at the real data shape.

The seeded Revenue / Expenses / Net Income / AR-AP Aging / Overdue /
Unpaid widgets queried ``account.move`` filtered on ``move_type`` =
out_invoice / in_invoice.  The migrated Unisoft accounting data (27k+
lines) lives entirely in ``entry``-type journal moves — no invoice
records exist — so every one of those KPIs rendered 0.

This migration rewrites the widgets to aggregate ``account.move.line``
by ``account_id.account_type`` (income / expense / receivable /
payable), which is how the data is actually posted.  Widget layouts,
titles, colors and sequence are untouched.

Idempotent: safe to run repeatedly; user-created widgets are never
matched (lookup is by the module's own XML IDs first, then by exact
title on the seeded shared dashboards).
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

INCOME = '[("account_id.account_type","in",["income","income_other"]),("parent_state","=","posted"),("date",">=","%s")]'
EXPENSE = '[("account_id.account_type","in",["expense","expense_depreciation","expense_direct_cost"]),("parent_state","=","posted"),("date",">=","%s")]'
PNL = '[("account_id.account_type","in",["income","income_other","expense","expense_depreciation","expense_direct_cost"]),("parent_state","=","posted"),("date",">=","%s")]'
AR_AGING = ('[("account_id.account_type","=","asset_receivable"),("parent_state","=","posted"),("reconciled","=",False),'
            '"|",("date_maturity","<","__90_DAYS_AGO__"),"&",("date_maturity","=",False),("date","<","__90_DAYS_AGO__")]')
AP_AGING = ('[("account_id.account_type","=","liability_payable"),("parent_state","=","posted"),("reconciled","=",False),'
            '"|",("date_maturity","<","__90_DAYS_AGO__"),"&",("date_maturity","=",False),("date","<","__90_DAYS_AGO__")]')
OVERDUE = ('[("account_id.account_type","=","asset_receivable"),("parent_state","=","posted"),("reconciled","=",False),'
           '"|",("date_maturity","<","__TODAY__"),"&",("date_maturity","=",False),("date","<","__TODAY__")]')
UNPAID = '[("account_id.account_type","=","asset_receivable"),("parent_state","=","posted"),("reconciled","=",False)]'

# xmlid -> (vals, fallback dashboard_type, fallback title)
WIDGETS = {
    "widget_exec_revenue": (
        {
            "query_model": "account.move.line",
            "query_domain": INCOME % "__CURRENT_MONTH_START__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": INCOME % "__CURRENT_MONTH_START__",
        },
        "executive", "Monthly Revenue (MTD)",
    ),
    "widget_exec_overdue": (
        {
            "query_model": "account.move.line",
            "query_domain": OVERDUE,
            "aggregate_field": "amount_residual",
            "aggregate_operation": "sum",
            "value_multiplier": 1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": OVERDUE,
        },
        "executive", "Overdue Invoices",
    ),
    "widget_exec_revenue_trend": (
        {
            "query_model": "account.move.line",
            "query_domain": INCOME % "__12_MONTHS_AGO__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "group_by_field": "date:month",
            "drill_down_model": "account.move.line",
            "drill_down_domain": INCOME % "__12_MONTHS_AGO__",
        },
        "executive", "12-Month Revenue Trend",
    ),
    "widget_mgmt_revenue_mtd": (
        {
            "query_model": "account.move.line",
            "query_domain": INCOME % "__CURRENT_MONTH_START__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": INCOME % "__CURRENT_MONTH_START__",
        },
        "management", "Revenue (MTD)",
    ),
    "widget_mgmt_revenue_trend": (
        {
            "query_model": "account.move.line",
            "query_domain": INCOME % "__12_MONTHS_AGO__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "group_by_field": "date:month",
            "drill_down_model": "account.move.line",
            "drill_down_domain": INCOME % "__12_MONTHS_AGO__",
        },
        "management", "Revenue Trend (12 Months)",
    ),
    "widget_fin_revenue_ytd": (
        {
            "query_model": "account.move.line",
            "query_domain": INCOME % "__CURRENT_YEAR_START__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": INCOME % "__CURRENT_YEAR_START__",
        },
        "financial", "Revenue (YTD)",
    ),
    "widget_fin_expenses_ytd": (
        {
            "query_model": "account.move.line",
            "query_domain": EXPENSE % "__CURRENT_YEAR_START__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": 1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": EXPENSE % "__CURRENT_YEAR_START__",
        },
        "financial", "Expenses (YTD)",
    ),
    "widget_fin_net_income": (
        {
            "query_model": "account.move.line",
            "query_domain": PNL % "__CURRENT_YEAR_START__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": PNL % "__CURRENT_YEAR_START__",
        },
        "financial", "Net Income (YTD)",
    ),
    "widget_fin_ar_aging": (
        {
            "query_model": "account.move.line",
            "query_domain": AR_AGING,
            "aggregate_field": "amount_residual",
            "aggregate_operation": "sum",
            "value_multiplier": 1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": AR_AGING,
        },
        "financial", "AR Aging > 90 Days",
    ),
    "widget_fin_ap_aging": (
        {
            "query_model": "account.move.line",
            "query_domain": AP_AGING,
            "aggregate_field": "amount_residual",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": AP_AGING,
        },
        "financial", "AP Aging > 90 Days",
    ),
    "widget_fin_draft_invoices": (
        {
            "query_model": "account.move.line",
            "query_domain": UNPAID,
            "aggregate_field": False,
            "aggregate_operation": "count",
            "value_multiplier": 1.0,
            "drill_down_model": "account.move.line",
            "drill_down_domain": UNPAID,
        },
        "financial", "Unpaid Invoices",
    ),
    "widget_fin_revenue_trend": (
        {
            "query_model": "account.move.line",
            "query_domain": INCOME % "__12_MONTHS_AGO__",
            "aggregate_field": "balance",
            "aggregate_operation": "sum",
            "value_multiplier": -1.0,
            "group_by_field": "date:month",
            "drill_down_model": "account.move.line",
            "drill_down_domain": INCOME % "__12_MONTHS_AGO__",
        },
        "financial", "Monthly Revenue Trend (12 Months)",
    ),
}


def _find_widget(env, xmlid, dashboard_type, title):
    widget = env.ref(f"usl_bi.{xmlid}", raise_if_not_found=False)
    if widget and widget.exists():
        return widget
    return env["usl.bi.dashboard.widget"].sudo().with_context(
        active_test=False,
    ).search([
        ("title", "=", title),
        ("dashboard_id.dashboard_type", "=", dashboard_type),
        ("dashboard_id.company_id", "=", False),
    ], limit=1)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    updated = 0
    for xmlid, (vals, dashboard_type, title) in WIDGETS.items():
        widget = _find_widget(env, xmlid, dashboard_type, title)
        if not widget:
            _logger.warning("19.0.1.7.6: widget %s (%s) not found; skipped", xmlid, title)
            continue
        widget.write(vals)
        # Drop the stale all-zero cache so the tile reads as stale until
        # the next dashboard open recomputes it.
        widget.write({
            "cached_value": 0.0,
            "cached_value_display": False,
            "last_computed": False,
        })
        updated += 1
    _logger.info("19.0.1.7.6: reconfigured %d accounting widgets", updated)
    env.registry.clear_cache()
