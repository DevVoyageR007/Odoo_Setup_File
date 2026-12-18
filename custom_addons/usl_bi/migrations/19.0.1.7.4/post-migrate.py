"""Post-migration for usl_bi 19.0.1.7.4.

Multi-company access fix + per-company dashboard seeding
========================================================

1.  Record-rule cleanup
    --------------------
    Previously the BI module combined a global
    ``BI Dashboard: Company-scoped`` rule with per-group
    ``administrators see all`` rules. Odoo ANDs applicable rules, so
    the admin-sees-all rule never overrode the company restriction
    and BI Administrators received ``AccessError`` whenever they
    opened a dashboard whose company was outside their own
    ``company_ids``.

    This migration removes the obsolete admin-sees-all rules so the
    XML matches the simplified rules in ``security/record_rules.xml``.
    The bypass for BI Administrators is now handled in Python by
    ``_apply_ir_rules`` overrides on the four BI models.

2.  Per-company dashboard seeding
    ------------------------------
    The original seed files (``data/dashboard_data.xml`` and
    ``data/dashboard_data_extended.xml``) create dashboards without an
    explicit ``company_id``, which means they default to
    ``self.env.company`` at install time. Deployments with several
    companies therefore end up with the dashboard set bound to a
    single company, leaving the others empty and breaking the
    "switch to another company and see its data" expectation.

    For each company that does not already have an active dashboard
    for a given ``dashboard_type``, we clone the install-company
    reference dashboard (incl. its widgets) under the new company.
    We respect the model-level unique constraint
    ``_check_unique_active_dashboard_type_per_company`` so we never
    overwrite or duplicate a manually-configured dashboard.

    Both steps run once per ``-u usl_bi`` upgrade.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


# ── Step 1: Obsolete rule cleanup ──────────────────────────────────────

OBSOLETE_RULE_XMLIDS = (
    "usl_bi.rule_usl_bi_dashboard_admin_all",
    "usl_bi.rule_usl_bi_widget_admin_all",
    # Custom-report and scheduled-report admin rules never existed in
    # record_rules.xml — only dashboard and widget had them — but we
    # reference them defensively so a future schema can drop them by
    # adding entries here.
)


def _purge_obsolete_admin_rules(env):
    for xmlid in OBSOLETE_RULE_XMLIDS:
        rule = env.ref(xmlid, raise_if_not_found=False)
        if not rule or not rule.exists():
            continue
        rule.unlink()
        _logger.info("usl_bi 19.0.1.7.4: removed obsolete rule %s", xmlid)
    env.registry.clear_cache()


# ── Step 2: Per-company dashboard seeding ─────────────────────────────

# XML IDs of the original seed dashboards. These act as the "template"
# we clone into every other company.
TEMPLATE_DASHBOARD_XMLIDS = (
    "usl_bi.dashboard_executive",
    "usl_bi.dashboard_financial",
    "usl_bi.dashboard_project",
    "usl_bi.dashboard_sales",
    "usl_bi.dashboard_management",
    "usl_bi.dashboard_crm",
    "usl_bi.dashboard_employee",
)


def _seed_dashboards_per_company(env):
    """Clone the install-company dashboards into every other company
    that doesn't already have an active dashboard of that type.

    Idempotent: re-running the migration does not duplicate records,
    because the model-level
    ``_check_unique_active_dashboard_type_per_company`` constraint
    blocks a second active dashboard of the same type per company.
    """
    Dashboard = env["usl.bi.dashboard"]
    Widget = env["usl.bi.dashboard.widget"]
    Company = env["res.company"]

    # All companies except the install company — we leave the install
    # company's own dashboards as-is (they were just seeded).
    install_company = env.company
    other_companies = Company.search([("id", "!=", install_company.id)])

    if not other_companies:
        _logger.info(
            "usl_bi 19.0.1.7.4: only one company present; "
            "no per-company seeding required.",
        )
        return

    cloned_total = 0
    for xmlid in TEMPLATE_DASHBOARD_XMLIDS:
        template = env.ref(xmlid, raise_if_not_found=False)
        if not template or not template.exists():
            continue

        for target_company in other_companies:
            # Skip if the target company already has an active dashboard
            # of this type — preserves manually-created dashboards and
            # makes the migration idempotent.
            existing = Dashboard.with_company(target_company).search([
                ("dashboard_type", "=", template.dashboard_type),
                ("company_id", "=", target_company.id),
                ("active", "=", True),
            ], limit=1)
            if existing:
                continue

            new_dashboard = Dashboard.with_company(target_company).create({
                "name": template.name,
                "dashboard_type": template.dashboard_type,
                "sequence": template.sequence,
                "refresh_interval": template.refresh_interval,
                "description": template.description,
                "include_inter_company": template.include_inter_company,
            })
            # Clone widgets so the per-company dashboard is usable, not
            # just a label.  Use sudo so the widget-level company rule
            # (which is global for non-admin) doesn't trip here — the
            # post-migrate runs as super-user anyway, but being
            # explicit makes the intent obvious.
            for widget in Widget.with_company(target_company).sudo().search([
                ("dashboard_id", "=", template.id),
            ]):
                Widget.with_company(target_company).sudo().create({
                    "title": widget.title,
                    "sequence": widget.sequence,
                    "query_model": widget.query_model,
                    "query_domain": widget.query_domain,
                    "query_fields": widget.query_fields,
                    "aggregate_field": widget.aggregate_field,
                    "group_by_field": widget.group_by_field,
                    "top_n": widget.top_n,
                    "aggregate_operation": widget.aggregate_operation,
                    "chart_type": widget.chart_type,
                    "color": widget.color,
                    "icon": widget.icon,
                    "width": widget.width,
                    "height": widget.height,
                    "refresh_interval_override": widget.refresh_interval_override,
                    "value_multiplier": widget.value_multiplier,
                    "drill_down_model": widget.drill_down_model,
                    "drill_down_domain": widget.drill_down_domain,
                    "drill_down_action": widget.drill_down_action,
                    "dashboard_id": new_dashboard.id,
                })
            cloned_total += 1

    _logger.info(
        "usl_bi 19.0.1.7.4: cloned %d dashboards for %d companies "
        "that had no active record for the default dashboard types.",
        cloned_total, len(other_companies),
    )


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})

    _purge_obsolete_admin_rules(env)
    _seed_dashboards_per_company(env)