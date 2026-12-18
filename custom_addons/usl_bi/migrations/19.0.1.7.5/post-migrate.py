"""Post-migration for usl_bi 19.0.1.7.5 — one SHARED dashboard per type.

What this fixes
==============
19.0.1.7.4 cloned every seeded role dashboard into each company
(Executive Dashboard ×N companies), which made the BI menu show each
dashboard once PER COMPANY — a single set duplicated three times for a
three-company deployment.

The intended multi-company model (from 19.0.1.7.5 on) is:

  * ONE shared dashboard record per type (``company_id = False``) —
    every company's users open the same record, so the menu shows each
    dashboard exactly once.
  * The DATA inside the widgets is scoped per viewer at query time by
    ``usl.bi.dashboard.widget._get_company_scope_domain`` using the
    viewer's ``company_ids`` — no data records are touched here.

What this migration does
========================
For every seeded template dashboard (the XML-ID-backed records):

1.  Merge each per-company clone's user assignments into the template,
    so nobody loses dashboard access in the transition.
2.  Delete the clones — the model's ``unlink`` hook removes their
    auto-generated menus and client actions, restoring a single menu
    per dashboard type.
3.  Clear the template's ``company_id`` (→ shared across companies).

Clones are identified by: same name + same dashboard_type + a company
set + NOT backed by an ``ir.model.data`` entry. User-built dashboards
with different names (e.g. a custom "Factory Floor Board") are never
touched.

Idempotent: once the clones are gone nothing matches; re-running the
migration is a no-op.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


# XML IDs of the seeded dashboards — these become the single shared set.
TEMPLATE_DASHBOARD_XMLIDS = (
    "usl_bi.dashboard_executive",
    "usl_bi.dashboard_financial",
    "usl_bi.dashboard_project",
    "usl_bi.dashboard_sales",
    "usl_bi.dashboard_management",
    "usl_bi.dashboard_crm",
    "usl_bi.dashboard_employee",
)


def _share_template_dashboards(env):
    Dashboard = env["usl.bi.dashboard"]
    IMD = env["ir.model.data"]

    merged_users = 0
    removed_clones = 0

    for xmlid in TEMPLATE_DASHBOARD_XMLIDS:
        template = env.ref(xmlid, raise_if_not_found=False)
        if not template or not template.exists():
            continue

        # Candidate clones: same type + same name, company set, not the
        # template itself. active_test=False so archived duplicates are
        # cleaned up as well.
        clones = Dashboard.with_context(active_test=False).search([
            ("dashboard_type", "=", template.dashboard_type),
            ("name", "=", template.name),
            ("company_id", "!=", False),
            ("id", "!=", template.id),
        ])

        # Never delete XML-ID-backed records (the templates themselves or
        # anything another data file owns).
        xmlid_ids = set(IMD.search([
            ("model", "=", "usl.bi.dashboard"),
            ("res_id", "in", clones.ids),
        ]).mapped("res_id"))
        clones = clones.filtered(lambda d: d.id not in xmlid_ids)

        for clone in clones:
            # Keep the assignments: users pointed at the clone must keep
            # access to the (now shared) template dashboard.
            for user in clone.user_ids:
                if user not in template.user_ids:
                    template.user_ids = [(4, user.id)]
                    merged_users += 1
            # unlink() also removes the clone's menu + client action.
            clone.unlink()
            removed_clones += 1

        # Share the template across every company.
        if template.company_id:
            template.write({"company_id": False})

    _logger.info(
        "usl_bi 19.0.1.7.5: shared dashboard templates — removed %d "
        "per-company clones, merged %d user assignments.",
        removed_clones, merged_users,
    )


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    _share_template_dashboards(env)
    env.registry.clear_cache()
