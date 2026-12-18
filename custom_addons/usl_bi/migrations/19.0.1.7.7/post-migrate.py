"""19.0.1.7.7 — drop the CRM Dashboard and the Attendance Records (MTD) widget.

Deployment decision: the ``crm`` module is not used, so the CRM Dashboard
(6 crm.lead/mail.activity widgets that all render 0) is removed entirely,
and the "Attendance Records (MTD)" tile is dropped from the Employee
Dashboard (hr.attendance is not maintained either).

Records are matched by the module's own XML IDs first, falling back to
dashboard_type/name and title so databases where the xmlid was lost (e.g.
re-created shared dashboards after 19.0.1.7.5) are cleaned up as well.
User-built dashboards/widgets with different names are never touched.

The dashboard is unlinked through the ORM so its auto-generated menu and
window action go with it (``usl.bi.dashboard.unlink`` → ``_unlink_menu``).

Idempotent: safe to run repeatedly.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

CRM_WIDGET_XMLIDS = [
    "usl_bi.widget_crm_leads",
    "usl_bi.widget_crm_opportunities",
    "usl_bi.widget_crm_activities",
    "usl_bi.widget_crm_pipeline_value",
    "usl_bi.widget_crm_funnel",
    "usl_bi.widget_crm_source",
]

ATTENDANCE_XMLIDS = ["usl_bi.widget_emp_attendance_mtd"]


def _unlink(records, label):
    if records:
        names = records.mapped("display_name")
        records.unlink()
        _logger.info("19.0.1.7.7: removed %s: %s", label, names)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    Widget = env["usl.bi.dashboard.widget"].sudo().with_context(active_test=False)

    # ── CRM widgets (xmlid first, then any widget left on a crm dashboard) ──
    crm_widgets = Widget.browse()
    for xmlid in CRM_WIDGET_XMLIDS:
        rec = env.ref(xmlid, raise_if_not_found=False)
        if rec and rec.exists():
            crm_widgets |= rec
    crm_dash = env.ref("usl_bi.dashboard_crm", raise_if_not_found=False)
    if not (crm_dash and crm_dash.exists()):
        crm_dash = env["usl.bi.dashboard"].sudo().with_context(
            active_test=False,
        ).search([
            ("dashboard_type", "=", "crm"),
            ("name", "=", "CRM Dashboard"),
        ], limit=1)
    if crm_dash:
        crm_widgets |= Widget.search([("dashboard_id", "=", crm_dash.id)])
    _unlink(crm_widgets, "CRM widgets")

    # ── CRM dashboard (ORM unlink removes its menu + action) ──
    _unlink(crm_dash, "CRM dashboard")

    # ── Attendance widget on the Employee Dashboard ──
    att_widgets = Widget.browse()
    for xmlid in ATTENDANCE_XMLIDS:
        rec = env.ref(xmlid, raise_if_not_found=False)
        if rec and rec.exists():
            att_widgets |= rec
    att_widgets |= Widget.search([
        ("title", "=", "Attendance Records (MTD)"),
        ("dashboard_id.dashboard_type", "=", "employee"),
    ])
    _unlink(att_widgets, "attendance widgets")

    env.registry.clear_cache()
    _logger.info("19.0.1.7.7: CRM dashboard + attendance widget cleanup done")
