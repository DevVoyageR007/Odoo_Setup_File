# usl_bi/models/ir_ui_menu.py
"""Per-user visibility for BI dashboard menus.

Why this exists
---------------
Odoo decides whether a menu item is shown from the security groups recorded
on ``ir.ui.menu`` (``groups_id``).  BI dashboards, however, are gated by
*per-user assignments* — ``res.users.bi_dashboard_ids`` — which static menu
groups cannot express.

The fix
-------
For every menu whose action is a ``usl_bi_dashboard_renderer`` client action,
the menu is shown to the current user **iff**
``usl.bi.dashboard.user_can_access_dashboard(dashboard_id)`` is True — no
matter what static groups the menu carries.  Administrators see every
dashboard menu; "User"-level users see exactly their assigned dashboards;
users without the BI Viewer group do not see the BI root menu at all.

Nothing is deleted: dashboards, menus and actions all remain.  We only adjust
each user's *visible* menu set on the fly.  Non-dashboard menus are left
entirely to Odoo's default behaviour.

The cache key includes ``self.env.uid`` (the core key is group-only) because
two users with identical groups can now have different dashboard menus.
"""

import logging

from odoo import api, models
from odoo import tools

_logger = logging.getLogger(__name__)


class IrUiMenu(models.Model):
    _inherit = "ir.ui.menu"

    @api.model
    @tools.ormcache("self.env.uid", "frozenset(self.env.user._get_group_ids())", "debug")
    def _visible_menu_ids(self, debug=False):
        visible_ids = super()._visible_menu_ids(debug)
        try:
            return self._bi_apply_dashboard_access(visible_ids)
        except Exception:  # never break menu loading
            _logger.exception("usl_bi: dashboard-menu access filter failed")
            return visible_ids

    # ── helpers ───────────────────────────────────────────────────────────

    @api.model
    def _bi_dashboard_action_map(self):
        """Return ``{ir.actions.client id: dashboard_id}`` for every
        ``usl_bi_dashboard_renderer`` client action bound to a concrete
        dashboard record (the role-router ``smart_home`` action and actions
        without a ``dashboard_id`` param are excluded)."""
        action_dashboard = {}
        for act in self.env["ir.actions.client"].sudo().search(
            [("tag", "=", "usl_bi_dashboard_renderer")]
        ):
            params = act.params or {}
            if not isinstance(params, dict):
                continue
            dashboard_id = params.get("dashboard_id")
            if dashboard_id:
                action_dashboard[act.id] = dashboard_id
        return action_dashboard

    @api.model
    def _bi_apply_dashboard_access(self, visible_ids):
        """Force dashboard-menu visibility to match per-user assignments.

        ``visible_ids`` is the set Odoo computed from ``groups_id``.  For every
        BI dashboard-renderer menu we *add* it when the user can access its
        dashboard record and *remove* it otherwise, so static groups and the
        runtime check can never disagree.
        """
        Dashboard = self.env["usl.bi.dashboard"]
        action_dashboard = self._bi_dashboard_action_map()
        if not action_dashboard:
            return frozenset(visible_ids)

        visible_ids = set(visible_ids)
        # Find every menu whose action is a BI dashboard-renderer client action.
        # Reference fields can't be matched reliably with "model,id" domains, so
        # we read the ``action`` field and filter in Python.  The result is
        # cached by the ormcache on ``_visible_menu_ids``.
        for menu in self.sudo().search_fetch([], ["action"]):
            action = menu.action
            if not action or action._name != "ir.actions.client":
                continue
            dashboard_id = action_dashboard.get(action.id)
            if not dashboard_id:
                continue
            if Dashboard.user_can_access_dashboard(dashboard_id):
                visible_ids.add(menu.id)
            else:
                visible_ids.discard(menu.id)
        return frozenset(visible_ids)
