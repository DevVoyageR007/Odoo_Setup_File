"""Post-migration for usl_bi 19.0.1.6.1.

Switches dashboard submenus from XML-driven to model-driven:
  - Removes the legacy hard-coded per-dashboard menus (HR, Engineering DORA,
    QA, SaaS, Customer Success, Practice Scorecard, Programme, Purchase,
    Inventory, Marketing, Client Portal, Vendor Portal, System Health,
    Executive, Management, Financial, Project, Sales, CRM, Employee).
  - Drops the legacy ir.actions.client records that backed those menus.
  - Backfills a fresh menu + action on every active dashboard that does not
    already have one.

The new dynamic sync lives in usl.bi.dashboard (create/write/unlink). After
this migration, menus track dashboards 1:1 — adding a dashboard adds a menu,
archiving hides it, deleting removes both menu and action.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


# Legacy submenu xmlids that must disappear from the BI root on upgraded
# databases. They were declared in bi_menus.xml up to 19.0.1.6.0.
LEGACY_MENU_XMLIDS = [
    "usl_bi.menu_usl_bi_executive",
    "usl_bi.menu_usl_bi_management",
    "usl_bi.menu_usl_bi_financial",
    "usl_bi.menu_usl_bi_project",
    "usl_bi.menu_usl_bi_sales",
    "usl_bi.menu_usl_bi_crm",
    "usl_bi.menu_usl_bi_marketing",
    "usl_bi.menu_usl_bi_purchase",
    "usl_bi.menu_usl_bi_inventory",
    "usl_bi.menu_usl_bi_hr",
    "usl_bi.menu_usl_bi_employee",
    "usl_bi.menu_usl_bi_engineering_dora",
    "usl_bi.menu_usl_bi_qa",
    "usl_bi.menu_usl_bi_saas",
    "usl_bi.menu_usl_bi_customer_success",
    "usl_bi.menu_usl_bi_practice_scorecard",
    "usl_bi.menu_usl_bi_programme",
    "usl_bi.menu_usl_bi_portal_client",
    "usl_bi.menu_usl_bi_portal_vendor",
    "usl_bi.menu_usl_bi_system_health",
]

LEGACY_ACTION_XMLIDS = [
    "usl_bi.action_usl_bi_executive_dashboard",
    "usl_bi.action_usl_bi_management_dashboard",
    "usl_bi.action_usl_bi_financial_dashboard",
    "usl_bi.action_usl_bi_project_dashboard",
    "usl_bi.action_usl_bi_sales_dashboard",
    "usl_bi.action_usl_bi_crm_dashboard",
    "usl_bi.action_usl_bi_marketing_dashboard",
    "usl_bi.action_usl_bi_purchase_dashboard",
    "usl_bi.action_usl_bi_inventory_dashboard",
    "usl_bi.action_usl_bi_hr_dashboard",
    "usl_bi.action_usl_bi_employee_dashboard",
    "usl_bi.action_usl_bi_engineering_dora_dashboard",
    "usl_bi.action_usl_bi_qa_dashboard",
    "usl_bi.action_usl_bi_saas_dashboard",
    "usl_bi.action_usl_bi_customer_success_dashboard",
    "usl_bi.action_usl_bi_practice_scorecard_dashboard",
    "usl_bi.action_usl_bi_programme_dashboard",
    "usl_bi.action_usl_bi_portal_client_dashboard",
    "usl_bi.action_usl_bi_portal_vendor_dashboard",
    "usl_bi.action_usl_bi_system_health_dashboard",
]


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    Menu = env["ir.ui.menu"].sudo()
    Action = env["ir.actions.client"].sudo()
    Dash = env["usl.bi.dashboard"].sudo()

    # 1. Drop legacy per-dashboard menus by xmlid.
    for xmlid in LEGACY_MENU_XMLIDS:
        menu = env.ref(xmlid, raise_if_not_found=False)
        if menu:
            menu.unlink()
            _logger.info("usl_bi 19.0.1.6.1: removed legacy menu %s", xmlid)

    # 2. Drop legacy ir.actions.client records by xmlid.
    for xmlid in LEGACY_ACTION_XMLIDS:
        action = env.ref(xmlid, raise_if_not_found=False)
        if action:
            action.unlink()
            _logger.info("usl_bi 19.0.1.6.1: removed legacy action %s", xmlid)

    # 3. Belt-and-braces: also nuke any menu under the BI root whose parent is
    # the root AND whose xmlid is not in the keep-list (All Dashboards, Build
    # Report, Scheduled Reports, Configuration). This catches leftover menus
    # whose xmlid records were somehow orphaned.
    root = env.ref("usl_bi.menu_usl_bi_root", raise_if_not_found=False)
    if root:
        keep_xmlids = {
            "usl_bi.menu_usl_bi_root",
            "usl_bi.menu_usl_bi_dashboards",
            "usl_bi.menu_usl_bi_report_builder",
            "usl_bi.menu_usl_bi_scheduled_reports",
            "usl_bi.menu_usl_bi_configuration",
            "usl_bi.menu_usl_bi_grafana_config",
            "usl_bi.menu_usl_bi_widgets",
        }
        for menu in Menu.search([("parent_id", "=", root.id)]):
            imd = env["ir.model.data"].search([
                ("model", "=", "ir.ui.menu"),
                ("res_id", "=", menu.id),
            ], limit=1)
            if not imd or imd.module + "." + imd.name not in keep_xmlids:
                # Either no xmlid at all (auto-generated leftover) or not in
                # the keep list — remove. Snapshot id/name first: reading
                # fields off an unlinked record raises MissingError.
                menu_id, menu_name = menu.id, menu.name
                menu.unlink()
                _logger.info(
                    "usl_bi 19.0.1.6.2: removed orphan submenu id=%s name=%s",
                    menu_id, menu_name,
                )

    # 4. Backfill: every active dashboard must have a live menu + action.
    #    menu_id may be unset OR dangling (step 3 removed the menu it
    #    pointed at), hence the exists() check.
    for dash in Dash.with_context(skip_menu_sync=True).search([]):
        if not dash.active:
            continue
        if dash.menu_id and dash.menu_id.exists():
            continue
        dash._create_menu()
        _logger.info(
            "usl_bi 19.0.1.6.2: created submenu for dashboard %s",
            dash.name,
        )
