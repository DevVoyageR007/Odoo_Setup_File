"""Post-migration for usl_bi 19.0.1.0.0 — ensure Executive Dashboard widgets are complete."""
import json
import logging

from odoo import api, SUPERUSER_ID

_logger = logging.getLogger(__name__)

EXECUTIVE_WIDGETS = [
    # (xml_id, title, sequence, query_model, query_domain, aggregate_field,
    #  aggregate_operation, chart_type, color, icon, width, drill_down_model,
    #  drill_down_domain, is_em_filterable, refresh_override)
    {
        "title": "Bank Balance",
        "sequence": 5,
        "query_model": "account.move.line",
        "query_domain": json.dumps([
            ("account_id.account_type", "=", "asset_cash"),
            ("parent_state", "=", "posted"),
        ]),
        "aggregate_field": "balance",
        "aggregate_operation": "sum",
        "chart_type": "number",
        "color": "#0891b2",
        "icon": "fa-bank",
        "width": "25",
        "drill_down_model": "account.move.line",
        "drill_down_domain": json.dumps([
            ("account_id.account_type", "=", "asset_cash"),
            ("parent_state", "=", "posted"),
        ]),
        "is_em_filterable": False,
    },
    {
        "title": "Monthly Revenue (MTD)",
        "sequence": 10,
        "query_model": "account.move",
        "query_domain": json.dumps([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", "__CURRENT_MONTH_START__"),
        ]),
        "aggregate_field": "amount_total_signed",
        "aggregate_operation": "sum",
        "chart_type": "number",
        "color": "#16a34a",
        "icon": "fa-money",
        "width": "25",
        "drill_down_model": "account.move",
        "drill_down_domain": json.dumps([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
        ]),
        "is_em_filterable": True,
    },
    {
        "title": "Overdue Invoices",
        "sequence": 15,
        "query_model": "account.move",
        "query_domain": json.dumps([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("payment_state", "!=", "paid"),
            ("invoice_date_due", "<", "__TODAY__"),
        ]),
        "aggregate_field": "amount_residual",
        "aggregate_operation": "sum",
        "chart_type": "number",
        "color": "#dc2626",
        "icon": "fa-exclamation-triangle",
        "width": "25",
        "drill_down_model": "account.move",
        "drill_down_domain": json.dumps([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("payment_state", "!=", "paid"),
            ("invoice_date_due", "<", "__TODAY__"),
        ]),
        "is_em_filterable": True,
    },
    {
        "title": "SaaS MRR",
        "sequence": 20,
        "query_model": "saas.subscription",
        "query_domain": json.dumps([("state", "=", "active")]),
        "aggregate_field": "mrr",
        "aggregate_operation": "sum",
        "chart_type": "number",
        "color": "#2563eb",
        "icon": "fa-refresh",
        "width": "25",
        "drill_down_model": "saas.subscription",
        "drill_down_domain": json.dumps([("state", "=", "active")]),
        "is_em_filterable": False,
        "refresh_override": "hourly",
    },
    {
        "title": "Active Projects",
        "sequence": 25,
        "query_model": "project.project",
        "query_domain": json.dumps([("active", "=", True)]),
        "aggregate_operation": "count",
        "chart_type": "number",
        "color": "#7c3aed",
        "icon": "fa-folder-open",
        "width": "25",
        "drill_down_model": "project.project",
        "drill_down_domain": json.dumps([("active", "=", True)]),
        "is_em_filterable": True,
    },
    {
        "title": "Programme Portfolio RAG",
        "sequence": 30,
        "query_model": "usl.programme",
        "query_domain": json.dumps([]),
        "aggregate_operation": "count",
        "chart_type": "number",
        "color": "#f59e0b",
        "icon": "fa-flag",
        "width": "25",
        "drill_down_model": "usl.programme",
        "drill_down_domain": json.dumps([]),
        "is_em_filterable": False,
    },
    {
        "title": "Headcount",
        "sequence": 35,
        "query_model": "hr.employee",
        "query_domain": json.dumps([("active", "=", True)]),
        "aggregate_operation": "count",
        "chart_type": "number",
        "color": "#db2777",
        "icon": "fa-users",
        "width": "25",
        "drill_down_model": "hr.employee",
        "drill_down_domain": json.dumps([("active", "=", True)]),
        "is_em_filterable": False,
    },
    {
        "title": "12-Month Revenue Trend",
        "sequence": 40,
        "query_model": "account.move",
        "query_domain": json.dumps([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
            ("invoice_date", ">=", "__12_MONTHS_AGO__"),
        ]),
        "aggregate_field": "amount_total_signed",
        "aggregate_operation": "sum",
        "chart_type": "bar",
        "color": "#16a34a",
        "icon": "fa-bar-chart",
        "width": "50",
        "drill_down_model": "account.move",
        "drill_down_domain": json.dumps([
            ("move_type", "=", "out_invoice"),
            ("state", "=", "posted"),
        ]),
        "is_em_filterable": True,
    },
    {
        "title": "DORA — Deploy Frequency (per week)",
        "sequence": 45,
        "query_model": "dora.metrics.cache",
        "query_domain": json.dumps([]),
        "aggregate_field": "deploy_frequency",
        "aggregate_operation": "avg",
        "chart_type": "number",
        "color": "#0d9488",
        "icon": "fa-rocket",
        "width": "25",
        "drill_down_model": "dora.metrics.cache",
        "drill_down_domain": json.dumps([]),
        "is_em_filterable": False,
        "refresh_override": "hourly",
    },
    {
        "title": "DORA — Lead Time (min)",
        "sequence": 50,
        "query_model": "dora.metrics.cache",
        "query_domain": json.dumps([]),
        "aggregate_field": "lead_time_minutes",
        "aggregate_operation": "avg",
        "chart_type": "number",
        "color": "#6366f1",
        "icon": "fa-clock-o",
        "width": "25",
        "drill_down_model": "dora.metrics.cache",
        "drill_down_domain": json.dumps([]),
        "is_em_filterable": False,
        "refresh_override": "hourly",
    },
    {
        "title": "DORA — Change Failure Rate (%)",
        "sequence": 55,
        "query_model": "dora.metrics.cache",
        "query_domain": json.dumps([]),
        "aggregate_field": "change_failure_rate",
        "aggregate_operation": "avg",
        "chart_type": "number",
        "color": "#ef4444",
        "icon": "fa-bug",
        "width": "25",
        "drill_down_model": "dora.metrics.cache",
        "drill_down_domain": json.dumps([]),
        "is_em_filterable": False,
        "refresh_override": "hourly",
    },
    {
        "title": "DORA — MTTR (min)",
        "sequence": 60,
        "query_model": "dora.metrics.cache",
        "query_domain": json.dumps([]),
        "aggregate_field": "mttr_minutes",
        "aggregate_operation": "avg",
        "chart_type": "number",
        "color": "#f97316",
        "icon": "fa-ambulance",
        "width": "25",
        "drill_down_model": "dora.metrics.cache",
        "drill_down_domain": json.dumps([]),
        "is_em_filterable": False,
        "refresh_override": "hourly",
    },
]


def migrate(cr, version):
    """Ensure Executive Dashboard has required widgets without destroying customizations.

    On upgrade, only creates missing executive widgets by title. Does NOT reset
    user home actions — standard Odoo Apps landing is preserved after module upgrades.
    """
    env = api.Environment(cr, SUPERUSER_ID, {})

    dashboard = env["usl.bi.dashboard"].search([
        ("dashboard_type", "=", "executive"),
    ], limit=1)

    if not dashboard:
        _logger.warning("No executive dashboard found — skipping widget migration")
        return

    Widget = env["usl.bi.dashboard.widget"]
    existing_titles = set(
        Widget.search([("dashboard_id", "=", dashboard.id)]).mapped("title")
    )
    created = 0
    for wdata in EXECUTIVE_WIDGETS:
        if wdata["title"] in existing_titles:
            continue
        vals = {
            "dashboard_id": dashboard.id,
            "active": True,
            **wdata,
        }
        vals.pop("is_em_filterable", None)  # field removed in 19.0.1.6.3
        if "refresh_override" in vals:
            vals["refresh_interval_override"] = vals.pop("refresh_override")
        Widget.create(vals)
        created += 1

    if created:
        _logger.info("Created %d missing executive dashboard widgets", created)
    else:
        _logger.info("Executive dashboard widgets already complete — no changes")

    _fix_widget_model_names(env)
    _fix_bank_balance_widgets(env)
    _restore_standard_home_after_auto_assign(env)


def _fix_widget_model_names(env):
    """Fix any widgets referencing models that don't exist."""
    fixes = [
        # (old_model, new_model) — add entries as needed
        ("usl.saas.subscription", "saas.subscription"),
        ("usl.csm.health", "usl.csm.health.score"),
        ("usl.sdd.practice", "practice"),
    ]
    for old_model, new_model in fixes:
        widgets = env["usl.bi.dashboard.widget"].search([
            ("query_model", "=", old_model),
        ])
        if widgets:
            _logger.info("Fixing %d widgets: %s -> %s", len(widgets), old_model, new_model)
            widgets.write({"query_model": new_model})
        # Also fix drill_down_model if it references the old name
        drill_widgets = env["usl.bi.dashboard.widget"].search([
            ("drill_down_model", "=", old_model),
        ])
        if drill_widgets:
            _logger.info("Fixing %d drill-down widgets: %s -> %s", len(drill_widgets), old_model, new_model)
            drill_widgets.write({"drill_down_model": new_model})


def _fix_bank_balance_widgets(env):
    """Migrate Bank Balance widgets from account.bank.statement to
    account.move.line with the correct domain and aggregate field.

    The old implementation queried account.bank.statement (balance_end_real)
    and is incorrect for real-time bank balances because:

    * Bank statements are manually created snapshots, not real-time.
    * balance_end_real is a per-statement ending balance.
    * Payments registered via account.move are not reflected.

    The fix uses account.move.line filtered by asset_cash accounts,
    which reflects the real-time posted bank/cash balance directly
    from journal items — the canonical source of truth in Odoo 19.
    """
    NEW_DOMAIN = json.dumps([
        ("account_id.account_type", "=", "asset_cash"),
        ("parent_state", "=", "posted"),
    ])

    # Find all Bank Balance widgets still pointing at account.bank.statement
    stale_widgets = env["usl.bi.dashboard.widget"].search([
        ("title", "=", "Bank Balance"),
        ("query_model", "=", "account.bank.statement"),
    ])
    if stale_widgets:
        _logger.info(
            "Migrating %d Bank Balance widget(s) from account.bank.statement "
            "to account.move.line", len(stale_widgets),
        )
        stale_widgets.write({
            "query_model": "account.move.line",
            "query_domain": NEW_DOMAIN,
            "aggregate_field": "balance",
            "drill_down_model": "account.move.line",
            "drill_down_domain": NEW_DOMAIN,
        })


def _restore_standard_home_after_auto_assign(env):
    """Reset auto-assigned smart home actions to restore standard Odoo landing.

    Previous migrations set action_usl_bi_smart_home for BI users without an
    existing home action. That caused module upgrades to land on the BI
    dashboard instead of the Apps screen. Users who want a role-based home
    dashboard can set it manually via Preferences > Home Action.
    """
    smart_home_action = env.ref(
        "usl_bi.action_usl_bi_smart_home", raise_if_not_found=False
    )
    if not smart_home_action:
        return

    users = env["res.users"].search([
        ("action_id", "=", smart_home_action.id),
    ])
    if users:
        users.write({"action_id": False})
        _logger.info(
            "Restored standard Apps home action for %d users "
            "(cleared auto-assigned smart home dashboard)",
            len(users),
        )
