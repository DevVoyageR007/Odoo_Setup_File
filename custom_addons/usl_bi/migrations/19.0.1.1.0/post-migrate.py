"""Post-migration for usl_bi 19.0.1.1.0 — restore standard home action
+ clean up spurious group assignments from demo/dev users.

This migration is safe on fresh databases — it reads from the
configurable ``usl.profile.assignment`` model and only cleans up users
that actually exist.
"""
import logging

from odoo import api, SUPERUSER_ID

_logger = logging.getLogger(__name__)

# Groups that tend to be wrongly assigned to everyone in dev databases
# and should be removed from users who don't need them.
EXTRA_GROUPS_TO_REMOVE = [
    "usl_bi.group_usl_bi_executive",
    "usl_bi.group_usl_bi_management",
    "usl_bi.group_usl_bi_financial",
    "usl_bi.group_usl_bi_purchase",
    "usl_bi.group_usl_bi_inventory",
    "usl_bi.group_usl_bi_crm",
    "usl_bi.group_usl_bi_employee",
    "usl_bi.group_usl_bi_portal_client",
    "usl_bi.group_usl_bi_portal_vendor",
    "usl_bi.group_usl_bi_system_health",
    "usl_bi.group_usl_bi_admin",
    "usl_bi.group_usl_bi_analyst",
    "project.group_project_manager",
    "sales_team.group_sale_manager",
    "account.group_account_manager",
    "hr.group_hr_manager",
    "purchase.group_purchase_manager",
    "stock.group_stock_manager",
]


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})

    # ── 1. Restore standard home action ────────────────────────────
    smart_home_action = env.ref(
        "usl_bi.action_usl_bi_smart_home", raise_if_not_found=False
    )
    if smart_home_action:
        users_with_smart_home = env["res.users"].search([
            ("action_id", "=", smart_home_action.id),
        ])
        if users_with_smart_home:
            users_with_smart_home.write({"action_id": False})
            _logger.info(
                "usl_bi 19.0.1.1.0: restored Apps home for %d users",
                len(users_with_smart_home),
            )

    # ── 2. Clean up demo-user group assignments ───────────────────
    _cleanup_demo_user_groups(env)


def _cleanup_demo_user_groups(env):
    """Remove spurious group assignments from users based on
    configurable profile assignment rules.

    Reads ``usl.profile.assignment`` to discover which login patterns
    map to which profile groups — no login names are hardcoded.
    Only acts when a user actually has profile groups from a different
    profile (guard clause: fresh databases are skipped automatically).
    """
    ResUsers = env["res.users"]

    # Read configurable profile assignments from the model
    if "usl.profile.assignment" not in env:
        _logger.info(
            "usl_bi 19.0.1.1.0: usl.profile.assignment model not available "
            "— skipping demo-user cleanup."
        )
        return

    Assignment = env["usl.profile.assignment"]
    assignments = Assignment.sudo().search([("active", "=", True)])

    if not assignments:
        _logger.info(
            "usl_bi 19.0.1.1.0: no profile assignments configured — "
            "nothing to clean up."
        )
        return

    # Build profile_group_id → [login_patterns] map from assignments
    profile_to_patterns = {}
    all_profile_ids = set()
    for rule in assignments:
        gid = rule.profile_group_id.id
        all_profile_ids.add(gid)
        profile_to_patterns.setdefault(gid, []).append(
            (rule.login_pattern or "").strip().lower()
        )

    # Resolve extra groups to remove
    extra_group_ids = []
    for xmlid in EXTRA_GROUPS_TO_REMOVE:
        g = env.ref(xmlid, raise_if_not_found=False)
        if g:
            extra_group_ids.append(g.id)

    if not extra_group_ids:
        _logger.info(
            "usl_bi 19.0.1.1.0: no extra groups to remove — skipping."
        )
        return

    cleaned = 0

    for profile_group_id, patterns in profile_to_patterns.items():
        if not patterns:
            continue

        # Find users whose login matches any pattern for this profile
        matched = ResUsers.browse()
        for pattern in patterns:
            if not pattern:
                continue
            prefix_users = ResUsers.search([
                ("login", "=like", pattern + "%"),
                ("id", "!=", 1),  # never touch root
            ])
            matched |= prefix_users

        if not matched:
            continue

        for user in matched:
            current_groups = set(user.groups_id.ids)

            # Remove OTHER profile groups (keep only the correct one)
            other_profile_ids = all_profile_ids - {profile_group_id}
            to_remove = current_groups & other_profile_ids

            # Remove extra groups that don't belong
            to_remove |= current_groups & set(extra_group_ids)

            if to_remove:
                user.write({"groups_id": [(3, gid) for gid in to_remove]})
                cleaned += 1

    if cleaned:
        _logger.info(
            "usl_bi 19.0.1.1.0: cleaned spurious groups from %d users",
            cleaned,
        )
    else:
        _logger.info(
            "usl_bi 19.0.1.1.0: no users needed cleanup — "
            "fresh database or already clean."
        )
