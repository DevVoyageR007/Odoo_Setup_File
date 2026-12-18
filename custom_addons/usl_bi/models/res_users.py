# usl_bi/models/res_users.py
"""Per-user BI dashboard assignments.

The Access Rights tab of the user form shows a "BI Dashboard" section with a
No / User / Administrator dropdown (driven by ``res_groups_privilege_usl_bi``,
see security/groups.xml).  At the "User" level, ``bi_dashboard_ids`` holds the
exact set of dashboards that person may open — the single source of truth for
per-record access (``usl.bi.dashboard.user_can_access_dashboard``) and for
menu visibility (``ir.ui.menu._visible_menu_ids`` override).
"""

from odoo import api, fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    bi_dashboard_ids = fields.Many2many(
        "usl.bi.dashboard", "usl_bi_dashboard_user_rel", "user_id", "dashboard_id",
        string="Assigned BI Dashboards",
        copy=False,
        help="Dashboards this user can open when their BI Dashboard access "
             "level is User. Assignments are kept when the level is set back "
             "to \"No\", so re-enabling User restores the same set.",
    )

    # View helpers: drive the visibility of the assignment field in the
    # Access Rights tab (shown only at the "User" level).
    is_bi_dashboard_user = fields.Boolean(compute="_compute_is_bi_dashboard_level")
    is_bi_dashboard_admin = fields.Boolean(compute="_compute_is_bi_dashboard_level")

    @api.depends("group_ids")
    def _compute_is_bi_dashboard_level(self):
        for user in self:
            user.is_bi_dashboard_admin = user.has_group("usl_bi.group_usl_bi_admin")
            user.is_bi_dashboard_user = user.has_group("usl_bi.group_usl_bi_user")

    def write(self, vals):
        res = super().write(vals)
        if "bi_dashboard_ids" in vals:
            # Menu visibility is per-user; the ormcache key on
            # ir.ui.menu._visible_menu_ids includes the uid, so an assignment
            # change must explicitly drop cached menu sets. Registry.clear_cache
            # is the Odoo 19 API (model.clear_caches no longer exists) and is
            # what core res.users.write itself uses; it propagates to the
            # other workers on commit.
            self.env.registry.clear_cache()
        return res
