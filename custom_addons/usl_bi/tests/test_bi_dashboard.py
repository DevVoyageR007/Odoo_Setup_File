# tests/test_bi_dashboard.py
# T5.1-T5.2 — Dashboard load, drill-down

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError


@tagged("post_install", "-at_install", "usl_bi")
class TestBIDashboard(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Dashboard = cls.env["usl.bi.dashboard"]
        cls.Widget = cls.env["usl.bi.dashboard.widget"]
        cls.Base = cls.env["usl.bi.dashboard.base"]

        cls.exec_dashboard = cls.Dashboard.create({
            "name": "Executive Dashboard",
            "dashboard_type": "executive",
            "refresh_interval": "realtime",
        })

    # ── T5.1: Dashboard Load ─────────────────────────────

    def test_01_dashboard_creation(self):
        """Dashboard can be created with valid data."""
        dash = self.Dashboard.create({
            "name": "Test Dashboard",
            "dashboard_type": "custom",
        })
        self.assertTrue(dash.exists())
        self.assertEqual(dash.dashboard_type, "custom")

    def test_02_dashboard_with_widgets(self):
        """Dashboard with widgets loads correctly."""
        self.Widget.create({
            "dashboard_id": self.exec_dashboard.id,
            "title": "Total Revenue",
            "query_model": "res.partner",
            "chart_type": "number",
            "aggregate_operation": "count",
        })
        self.assertEqual(self.exec_dashboard.widget_count, 1)

    def test_03_unique_dashboard_type_per_company(self):
        """Only one dashboard of each type per company."""
        with self.assertRaises(ValidationError):
            self.Dashboard.create({
                "name": "Duplicate Executive",
                "dashboard_type": "executive",
            })

    # ── T5.2: Drill-Down ─────────────────────────────────

    def test_04_widget_drill_down_action(self):
        """Widget drill-down returns a window action."""
        widget = self.Widget.create({
            "dashboard_id": self.exec_dashboard.id,
            "title": "Active Partners",
            "query_model": "res.partner",
            "chart_type": "number",
            "drill_down_model": "res.partner",
            "drill_down_domain": '[["active","=",true]]',
        })
        action = widget.action_drill_down()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "res.partner")
        self.assertEqual(action["view_mode"], "list,form")

    def test_05_widget_drill_down_uses_default_model(self):
        """Drill-down defaults to query_model when drill_down_model is empty."""
        widget = self.Widget.create({
            "dashboard_id": self.exec_dashboard.id,
            "title": "Partners Count",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        action = widget.action_drill_down()
        self.assertEqual(action["res_model"], "res.partner")

        self.assertEqual(domain[0], ["active", "=", True])

    # ── Data Source Abstraction ──────────────────────────

    def test_09_query_model_valid(self):
        """_query_model returns results for valid model."""
        results = self.Base._query_model("res.partner", [["active", "=", True]], ["id", "name"], limit=10)
        self.assertIsInstance(results, list)

    def test_10_query_aggregate_count(self):
        """_query_aggregate with count returns integer."""
        count = self.Base._query_aggregate("res.partner", [], None, "count")
        self.assertGreaterEqual(count, 0)

    # ── Dashboard Actions ────────────────────────────────

    def test_11_refresh_dashboard(self):
        """Dashboard refresh action runs without error."""
        self.exec_dashboard.action_refresh_dashboard()
        self.assertTrue(True)  # no exception

    def test_12_data_freshness_check(self):
        """Data freshness check for unknown model returns True."""
        is_fresh, last = self.Base._check_data_freshness("nonexistent.model")
        self.assertTrue(is_fresh)

    # ── Role-Based Dashboard Resolution ───────────────────

    def test_13_resolve_finance_user_dashboard(self):
        """Finance profile resolves to financial dashboard type."""
        finance_group = self.env.ref(
            "usl_security_profile.group_profile_finance", raise_if_not_found=False
        )
        if not finance_group:
            self.skipTest("usl_security_profile not installed")
        user = self.env["res.users"].create({
            "name": "Finance Dash Test",
            "login": "finance_dash_test",
            "group_ids": [(6, 0, [
                self.env.ref("base.group_user").id,
                self.env.ref("usl_bi.group_usl_bi_viewer").id,
                self.env.ref("usl_bi.group_usl_bi_financial").id,
                finance_group.id,
            ])],
        })
        dash_type = self.Dashboard.with_user(user)._resolve_user_dashboard_type(user)
        self.assertEqual(dash_type, "financial")

    def test_14_user_can_access_dashboard_type(self):
        """Access control respects BI admin override."""
        admin = self.env.ref("base.user_admin")
        self.assertTrue(
            self.Dashboard.with_user(admin).user_can_access_dashboard_type("system_health")
        )

    def test_15_check_dashboard_access_rpc(self):
        """check_dashboard_access returns structured response."""
        result = self.Dashboard.check_dashboard_access(self.exec_dashboard.id)
        self.assertIn("allowed", result)
        self.assertTrue(result["allowed"])

    def test_16_resolve_qa_user_dashboard(self):
        """QA profile resolves to the dedicated 'qa' dashboard (not engineering_dora),
        and a QA user can access qa but is excluded from engineering_dora."""
        qa_profile = self.env.ref(
            "usl_security_profile.group_profile_quality_release", raise_if_not_found=False
        )
        if not qa_profile:
            self.skipTest("usl_security_profile not installed")
        user = self.env["res.users"].create({
            "name": "QA Dash Test",
            "login": "qa_dash_test",
            "group_ids": [(6, 0, [
                self.env.ref("base.group_user").id,
                self.env.ref("usl_bi.group_usl_bi_viewer").id,
                self.env.ref("usl_bi.group_usl_bi_qa").id,
                qa_profile.id,
            ])],
        })
        dash_type = self.Dashboard.with_user(user)._resolve_user_dashboard_type(user)
        self.assertEqual(dash_type, "qa")
        self.assertTrue(self.Dashboard.with_user(user).user_can_access_dashboard_type("qa"))
        # QA roles no longer inherit Engineering DORA access — QA has its own dashboard.
        self.assertFalse(
            self.Dashboard.with_user(user).user_can_access_dashboard_type("engineering_dora")
        )
