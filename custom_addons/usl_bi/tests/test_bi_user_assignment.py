# tests/test_bi_user_assignment.py
# Per-user BI dashboard assignments (19.0.1.7.0):
#   - user_can_access_dashboard / check_dashboard_access
#   - record rules: viewers limited to assigned dashboards/widgets
#   - menu visibility follows assignments
#   - accessible types + smart home action respect assignments

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_bi")
class TestBIUserAssignment(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.group_user = cls.env.ref("usl_bi.group_usl_bi_user")
        cls.group_admin = cls.env.ref("usl_bi.group_usl_bi_admin")

        cls.dashboard_a = cls.env["usl.bi.dashboard"].create({
            "name": "Assignment Dashboard A",
            "dashboard_type": "custom",
        })
        cls.dashboard_b = cls.env["usl.bi.dashboard"].create({
            "name": "Assignment Dashboard B",
            "dashboard_type": "custom",
        })
        cls.widget_a = cls.env["usl.bi.dashboard.widget"].create({
            "dashboard_id": cls.dashboard_a.id,
            "title": "Widget on A",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        cls.widget_b = cls.env["usl.bi.dashboard.widget"].create({
            "dashboard_id": cls.dashboard_b.id,
            "title": "Widget on B",
            "query_model": "res.partner",
            "chart_type": "number",
        })

        cls.user_member = cls.env["res.users"].create({
            "name": "BI Assigned Member",
            "login": "bi_assigned_member",
            "email": "bi_assigned_member@unisoft.com.bd",
            "group_ids": [(6, 0, [cls.group_user.id])],
        })
        cls.user_admin = cls.env["res.users"].create({
            "name": "BI Assignment Admin",
            "login": "bi_assignment_admin",
            "email": "bi_assignment_admin@unisoft.com.bd",
            "group_ids": [(6, 0, [cls.group_admin.id])],
        })

    def _assign(self, user, dashboard):
        """Assign a dashboard to a user (write hook clears menu caches)."""
        dashboard.user_ids = [(4, user.id)]

    def _unassign(self, user, dashboard):
        dashboard.user_ids = [(3, user.id)]

    def _visible_menu_ids(self, user):
        return self.env["ir.ui.menu"].with_user(user)._visible_menu_ids()

    # ── Access checks ─────────────────────────────────────

    def test_01_admin_sees_every_dashboard(self):
        Dash = self.env["usl.bi.dashboard"].with_user(self.user_admin)
        for dash in (self.dashboard_a, self.dashboard_b):
            self.assertTrue(
                Dash.user_can_access_dashboard(dash),
                "Admin must access dashboards without assignment",
            )

    def test_02_member_only_sees_assigned(self):
        Dash = self.env["usl.bi.dashboard"].with_user(self.user_member)
        self.assertFalse(Dash.user_can_access_dashboard(self.dashboard_a))
        self.assertFalse(Dash.user_can_access_dashboard(self.dashboard_a.id))
        self._assign(self.user_member, self.dashboard_a)
        self.assertTrue(Dash.user_can_access_dashboard(self.dashboard_a))
        self.assertFalse(Dash.user_can_access_dashboard(self.dashboard_b))
        self._unassign(self.user_member, self.dashboard_a)
        self.assertFalse(Dash.user_can_access_dashboard(self.dashboard_a))

    def test_03_check_dashboard_access_status(self):
        Dash = self.env["usl.bi.dashboard"].with_user(self.user_member)
        self.assertEqual(
            Dash.check_dashboard_access(self.dashboard_a.id),
            {"allowed": False, "dashboard_type": "custom", "reason": "forbidden"},
        )
        self._assign(self.user_member, self.dashboard_a)
        status = Dash.check_dashboard_access(self.dashboard_a.id)
        self.assertTrue(status["allowed"])
        self.assertFalse(status["reason"])

    def test_04_archived_dashboard_denied(self):
        self._assign(self.user_member, self.dashboard_a)
        self.dashboard_a.active = False
        Dash = self.env["usl.bi.dashboard"].with_user(self.user_member)
        self.assertFalse(Dash.user_can_access_dashboard(self.dashboard_a))
        self.assertEqual(
            Dash.get_dashboard_widget_data(self.dashboard_a.id),
            [],
            "Widget data must be empty for an inaccessible dashboard",
        )
        self.dashboard_a.active = True

    def test_05_non_bi_user_denied(self):
        outsider = self.env["res.users"].create({
            "name": "No BI Access",
            "login": "no_bi_access",
            "email": "no_bi@unisoft.com.bd",
        })
        Dash = self.env["usl.bi.dashboard"].with_user(outsider)
        self.assertFalse(Dash.user_can_access_dashboard(self.dashboard_a))

    # ── Record rules ──────────────────────────────────────

    def test_06_search_limited_to_assignments(self):
        self._assign(self.user_member, self.dashboard_a)
        visible = self.env["usl.bi.dashboard"].with_user(self.user_member).search([])
        self.assertEqual(visible.ids, self.dashboard_a.ids)

        admin_visible = self.env["usl.bi.dashboard"].with_user(self.user_admin).search(
            [("id", "in", [self.dashboard_a.id, self.dashboard_b.id])]
        )
        self.assertEqual(admin_visible.ids, [self.dashboard_a.id, self.dashboard_b.id])

    def test_07_widget_rule_follows_assignment(self):
        self._assign(self.user_member, self.dashboard_a)
        widgets = self.env["usl.bi.dashboard.widget"].with_user(self.user_member).search([])
        self.assertEqual(widgets.ids, self.widget_a.ids)

        admin_widgets = self.env["usl.bi.dashboard.widget"].with_user(self.user_admin).search(
            [("id", "in", [self.widget_a.id, self.widget_b.id])]
        )
        self.assertEqual(admin_widgets.ids, [self.widget_a.id, self.widget_b.id])

    # ── Menu visibility ───────────────────────────────────

    def test_08_menu_visibility_follows_assignment(self):
        menu_a = self.dashboard_a.menu_id
        self.assertTrue(menu_a, "Dashboard create must have created its menu")

        # Unassigned: menu hidden even though the user has the BI User group.
        self.assertNotIn(menu_a.id, self._visible_menu_ids(self.user_member))

        # Assigning the dashboard reveals the menu (write hook clears caches).
        self._assign(self.user_member, self.dashboard_a)
        self.assertIn(menu_a.id, self._visible_menu_ids(self.user_member))

        # Removing the assignment hides it again.
        self._unassign(self.user_member, self.dashboard_a)
        self.assertNotIn(menu_a.id, self._visible_menu_ids(self.user_member))

        # Administrators always see it.
        self.assertIn(menu_a.id, self._visible_menu_ids(self.user_admin))

    # ── Accessible types / smart home ─────────────────────

    def test_09_accessible_types_follow_assignment(self):
        self.env["usl.bi.dashboard"].with_context(skip_menu_sync=True).write({
            "dashboard_type": "executive",
        })  # dashboard_a becomes the only assigned one
        self._assign(self.user_member, self.dashboard_a)
        types = self.env["usl.bi.dashboard"].with_user(
            self.user_member
        ).get_accessible_dashboard_types()
        self.assertEqual(types, ["executive"])

        admin_types = self.env["usl.bi.dashboard"].with_user(
            self.user_admin
        ).get_accessible_dashboard_types()
        self.assertIn("executive", admin_types)
        self.assertIn("custom", admin_types)

    def test_10_smart_home_respects_assignment(self):
        Dash = self.env["usl.bi.dashboard"].with_user(self.user_member)

        # No assignment: falls back to the apps menu, never the BI renderer.
        action = Dash.action_smart_home()
        self.assertNotEqual(action.get("tag"), "usl_bi_dashboard_renderer")

        # With an assignment: lands on the assigned dashboard.
        self._assign(self.user_member, self.dashboard_a)
        action = Dash.action_smart_home()
        self.assertEqual(action.get("tag"), "usl_bi_dashboard_renderer")
        self.assertEqual(action["params"]["dashboard_id"], self.dashboard_a.id)

        # Admin: renderer action even without any assignment.
        admin_action = self.env["usl.bi.dashboard"].with_user(
            self.user_admin
        ).action_smart_home()
        self.assertEqual(admin_action.get("tag"), "usl_bi_dashboard_renderer")
