"""Post-migration for usl_bi 19.0.1.7.0.

Switches BI dashboard access from role/group-derived to per-user assignments:

  - Adds the new "User" group (group_usl_bi_user) to every existing BI
    viewer/analyst so the Access Rights dropdown reflects their real level.
  - Seeds res.users.bi_dashboard_ids for every non-admin BI user with the
    dashboards they could already open under the LEGACY type-based rules
    (user_can_access_dashboard_type), so nobody loses access at cutover.

Runs after the new XML/ORM is loaded (privilege, groups, relation table all
exist by then). Idempotent: (4, id) links are no-ops when already present.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    viewer = env.ref("usl_bi.group_usl_bi_viewer")
    user_group = env.ref("usl_bi.group_usl_bi_user")
    admin_group = env.ref("usl_bi.group_usl_bi_admin")
    Dash = env["usl.bi.dashboard"].sudo().with_context(skip_menu_sync=True)

    seeded = 0
    promoted = 0
    for user in env["res.users"].with_context(active_test=False).search([]):
        groups = user.all_group_ids
        if viewer not in groups:
            continue  # no BI access at all -> dropdown stays "No"
        if admin_group in groups:
            continue  # administrators keep unrestricted access

        # Seed assignments with the legacy type-based oracle. NOTE: this must
        # call user_can_access_dashboard_type (kept in the code for exactly
        # this purpose) — the new assignment-based methods would see an empty
        # set at this point and seed nothing.
        for dash in Dash.search([]):
            if dash.company_id.id not in user.company_ids.ids:
                continue
            if Dash.user_can_access_dashboard_type(dash.dashboard_type, user):
                dash.user_ids = [(4, user.id)]
                seeded += 1

        # Dropdown should show "User" for everyone below administrator.
        if user_group not in user.group_ids:
            user.group_ids = [(4, user_group.id)]
            promoted += 1

    _logger.info(
        "usl_bi 19.0.1.7.0: seeded %d dashboard assignments, promoted %d users to BI User",
        seeded, promoted,
    )
