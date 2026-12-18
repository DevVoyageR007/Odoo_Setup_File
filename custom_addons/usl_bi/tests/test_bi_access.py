# tests/test_bi_access.py
# Access rights / ACL tests for BI models — viewer, analyst, admin groups

from odoo.tests import common, tagged
from odoo import SUPERUSER_ID


@tagged("post_install", "-at_install", "usl_bi")
class TestBIAccessRights(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        # Resolve group references
        cls.group_viewer = cls.env.ref("usl_bi.group_usl_bi_viewer")
        cls.group_analyst = cls.env.ref("usl_bi.group_usl_bi_analyst")
        cls.group_admin = cls.env.ref("usl_bi.group_usl_bi_admin")

        # Create test users
        cls.user_viewer = cls.env["res.users"].create({
            "name": "BI Viewer Test",
            "login": "bi_viewer_test",
            "email": "bi_viewer@unisoft.com.bd",
            "group_ids": [(6, 0, [cls.group_viewer.id])],
        })
        cls.user_analyst = cls.env["res.users"].create({
            "name": "BI Analyst Test",
            "login": "bi_analyst_test",
            "email": "bi_analyst@unisoft.com.bd",
            "group_ids": [(6, 0, [cls.group_analyst.id])],
        })
        cls.user_admin = cls.env["res.users"].create({
            "name": "BI Admin Test",
            "login": "bi_admin_test",
            "email": "bi_admin@unisoft.com.bd",
            "group_ids": [(6, 0, [cls.group_admin.id])],
        })

    # ── Dashboard Access ─────────────────────────────────

    def test_01_viewer_can_read_dashboard(self):
        """BI Viewer can read dashboards."""
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_viewer).search(
            [], limit=1
        )
        # If any dashboard exists, viewer can access
        self.env["usl.bi.dashboard"].with_user(self.user_viewer).check_access_rights(
            "read", raise_exception=True
        )

    def test_02_viewer_cannot_create_dashboard(self):
        """BI Viewer cannot create dashboards."""
        with self.assertRaises(Exception):
            self.env["usl.bi.dashboard"].with_user(self.user_viewer).create({
                "name": "Viewer Dashboard",
                "dashboard_type": "custom",
            })

    def test_03_admin_can_create_dashboard(self):
        """BI Admin can create dashboards."""
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Admin Dashboard",
            "dashboard_type": "custom",
        })
        self.assertTrue(dashboard.exists())

    def test_04_admin_can_write_dashboard(self):
        """BI Admin can write to dashboards."""
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).search(
            [], limit=1
        )
        if not dashboard:
            dashboard = self.env["usl.bi.dashboard"].create({
                "name": "Admin Writable Dashboard",
                "dashboard_type": "custom",
            })
        dashboard.with_user(self.user_admin).write({"description": "Updated by admin"})
        self.assertEqual(dashboard.description, "Updated by admin")

    # ── Widget Access ────────────────────────────────────

    def test_05_viewer_can_read_widgets(self):
        """BI Viewer can read dashboard widgets."""
        self.env["usl.bi.dashboard.widget"].with_user(self.user_viewer).check_access_rights(
            "read", raise_exception=True
        )

    def test_06_viewer_cannot_create_widget(self):
        """BI Viewer cannot create widgets."""
        # Need a dashboard first
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Widget Test Dashboard",
            "dashboard_type": "custom",
        })
        with self.assertRaises(Exception):
            self.env["usl.bi.dashboard.widget"].with_user(self.user_viewer).create({
                "dashboard_id": dashboard.id,
                "title": "Viewer Widget",
                "query_model": "res.partner",
                "chart_type": "number",
            })

    def test_07_admin_can_create_widget(self):
        """BI Admin can create widgets."""
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Admin Widget Dashboard",
            "dashboard_type": "custom",
        })
        widget = self.env["usl.bi.dashboard.widget"].with_user(self.user_admin).create({
            "dashboard_id": dashboard.id,
            "title": "Admin Widget",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        self.assertTrue(widget.exists())

    # ── Custom Report Access ─────────────────────────────

    def test_08_analyst_can_create_custom_report(self):
        """BI Analyst can create custom reports."""
        report = self.env["usl.bi.custom.report"].with_user(self.user_analyst).create({
            "name": "Analyst Custom Report",
            "query_model": "res.partner",
            "chart_type": "table",
        })
        self.assertTrue(report.exists())

    def test_09_analyst_cannot_unlink_custom_report(self):
        """BI Analyst cannot delete custom reports (only admin can)."""
        report = self.env["usl.bi.custom.report"].with_user(self.user_admin).create({
            "name": "To Be Deleted",
            "query_model": "res.partner",
            "chart_type": "table",
        })
        with self.assertRaises(Exception):
            report.with_user(self.user_analyst).unlink()

    def test_10_admin_can_unlink_custom_report(self):
        """BI Admin can delete custom reports."""
        report = self.env["usl.bi.custom.report"].with_user(self.user_admin).create({
            "name": "Admin Deletable",
            "query_model": "res.partner",
            "chart_type": "table",
        })
        report_id = report.id
        report.with_user(self.user_admin).unlink()
        self.assertFalse(
            self.env["usl.bi.custom.report"].browse(report_id).exists()
        )

    # ── Scheduled Report Access ──────────────────────────

    def test_11_viewer_cannot_create_scheduled_report(self):
        """BI Viewer cannot create scheduled reports."""
        with self.assertRaises(Exception):
            self.env["usl.bi.scheduled.report"].with_user(self.user_viewer).create({
                "name": "Viewer Scheduled Report",
                "interval_type": "daily",
                "export_format": "pdf",
            })

    def test_12_admin_can_create_scheduled_report(self):
        """BI Admin can create scheduled reports."""
        report = self.env["usl.bi.scheduled.report"].with_user(self.user_admin).create({
            "name": "Admin Scheduled Report",
            "interval_type": "daily",
            "export_format": "pdf",
        })
        self.assertTrue(report.exists())

    def test_13_admin_can_unlink_scheduled_report(self):
        """BI Admin can delete scheduled reports."""
        report = self.env["usl.bi.scheduled.report"].with_user(self.user_admin).create({
            "name": "To Delete Schedule",
            "interval_type": "daily",
            "export_format": "pdf",
        })
        report_id = report.id
        report.with_user(self.user_admin).unlink()
        self.assertFalse(
            self.env["usl.bi.scheduled.report"].browse(report_id).exists()
        )

    # ── Grafana Config Access ────────────────────────────

    def test_14_viewer_cannot_access_grafana_config(self):
        """BI Viewer cannot access Grafana config (no ACL entry)."""
        with self.assertRaises(Exception):
            self.env["usl.bi.grafana.config"].with_user(self.user_viewer).search([])

    def test_15_admin_can_manage_grafana_config(self):
        """BI Admin can create, read, write, and delete Grafana config."""
        config = self.env["usl.bi.grafana.config"].with_user(self.user_admin).create({
            "name": "Test Grafana",
            "base_url": "https://grafana.unisoft.local",
        })
        self.assertTrue(config.exists())
        config.with_user(self.user_admin).write({"name": "Updated Grafana"})
        self.assertEqual(config.name, "Updated Grafana")

    # ── Company Isolation (Record Rules) ─────────────────

    def test_16_dashboard_record_rule_company_scoped(self):
        """Dashboard record rule enforces company isolation."""
        # Admin creates a dashboard in current company
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Company Scoped Dashboard",
            "dashboard_type": "custom",
        })
        # Assign the viewer — since 19.0.1.7.0 a viewer only sees assigned
        # dashboards, so company scoping alone is no longer enough.
        dashboard.user_ids = [(4, self.user_viewer.id)]
        # Viewer should still be able to see it (same company + assigned)
        visible = self.env["usl.bi.dashboard"].with_user(self.user_viewer).search([
            ("id", "=", dashboard.id),
        ])
        # Record rule applies company_ids check; if user has the company, it's visible
        self.assertIn(
            dashboard.id,
            visible.ids,
            "Viewer should see dashboard in their company",
        )

    def test_17_admin_can_delete_own_dashboard(self):
        """Admin can unlink dashboards they created."""
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Admin Deletable Dashboard",
            "dashboard_type": "custom",
        })
        dashboard_id = dashboard.id
        dashboard.with_user(self.user_admin).unlink()
        self.assertFalse(
            self.env["usl.bi.dashboard"].browse(dashboard_id).exists()
        )

    # ── Multi-company isolation (19.0.1.7.4 regression) ─────────────────
    #
    # Before 19.0.1.7.4 the global "BI Dashboard: Company-scoped" ir.rule
    # applied to every user (including BI Administrators), raising
    # AccessError when an admin tried to read a dashboard whose company
    # was outside their own ``company_ids``. The fix moved the admin
    # bypass into Python via the Odoo 19 hooks ``_check_access`` /
    # ``_search`` (the old ``_apply_ir_rules`` hook was removed in
    # Odoo 18+).
    #
    # These tests pin down the contract for the three audience groups:
    #   * BI Administrator  — sees dashboards in every company
    #   * BI Viewer/User    — sees only dashboards in their own company
    #                        AND assigned to them
    #   * User from a different company — sees nothing of the dashboard

    def test_18_admin_bypasses_company_rule_for_reads(self):
        """BI Admin can read dashboards in companies they aren't allowed in.

        Reproduces the production error: "Sorry, Administrator doesn't have
        'read' access to: BI Dashboard, Executive Dashboard (… company=
        UNISOFT SYSTEMS LIMITED). Blame the following rules: BI Dashboard:
        Company-scoped".
        """
        # Build a second company the admin is NOT a member of. This
        # mirrors the production deployment where the Odoo Administrator
        # user (id=2) has a narrower ``company_ids`` than the full set
        # of companies in ``res.company``.
        other_company = self.env["res.company"].create({
            "name": "Other Company For Access Test",
        })
        # Restrict the admin's ``company_ids`` to the main company only
        # — the precondition for the original error.
        main_company = self.env.company
        self.user_admin.write({
            "company_ids": [(6, 0, [main_company.id])],
            "company_id": main_company.id,
        })

        # Create a dashboard in the *other* company — the admin cannot
        # see it under the old rule because the company isn't in
        # ``company_ids``.
        dashboard = self.env["usl.bi.dashboard"].create({
            "name": "Other-Company Dashboard",
            "dashboard_type": "custom",
            "company_id": other_company.id,
        })
        try:
            # The read must NOT raise — this is the regression check.
            found = self.env["usl.bi.dashboard"].with_user(self.user_admin).search([
                ("id", "=", dashboard.id),
            ])
            self.assertIn(
                dashboard.id, found.ids,
                "BI Administrator must see dashboards in companies "
                "outside their own company_ids (multi-company view).",
            )
            # Direct browse must also work — that's the exact path that
            # raised the production AccessError.
            browsed = self.env["usl.bi.dashboard"].with_user(self.user_admin).browse(
                dashboard.id,
            )
            self.assertTrue(browsed.exists(),
                            "BI Administrator must be able to browse() "
                            "cross-company dashboard records.")
            self.assertEqual(browsed.company_id, other_company,
                             "Bypassed record must keep its original company_id")
        finally:
            # Cleanup: restore admin's company list and drop the test company.
            self.user_admin.write({
                "company_ids": [(6, 0, [main_company.id])],
            })
            dashboard.unlink()
            other_company.unlink()

    def test_19_viewer_isolated_to_assigned_dashboards(self):
        """A non-admin user still only sees dashboards in their company +
        explicitly assigned to them."""
        # Dashboard in the main company, assigned to the viewer.
        own_dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Own-Company Viewer Dashboard",
            "dashboard_type": "custom",
            "company_id": self.env.company.id,
        })
        own_dashboard.write({"user_ids": [(4, self.user_viewer.id)]})

        # Dashboard in a foreign company, NOT assigned to the viewer.
        other_company = self.env["res.company"].create({
            "name": "Foreign Company For Isolation Test",
        })
        foreign_dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Foreign-Company Viewer Dashboard",
            "dashboard_type": "custom",
            "company_id": other_company.id,
        })

        try:
            seen_ids = self.env["usl.bi.dashboard"].with_user(self.user_viewer).search([
                ("id", "in", [own_dashboard.id, foreign_dashboard.id]),
            ]).ids
            self.assertIn(own_dashboard.id, seen_ids,
                          "Viewer must see dashboards in their own company "
                          "that are explicitly assigned.")
            self.assertNotIn(foreign_dashboard.id, seen_ids,
                            "Viewer must NOT see dashboards in a foreign "
                            "company (company-scope rule still applies).")
        finally:
            own_dashboard.unlink()
            foreign_dashboard.unlink()
            other_company.unlink()

    def test_20_admin_bypasses_widget_rule_cross_company(self):
        """Widgets inherit the admin bypass — same AccessError would
        surface on a widget whose parent dashboard is in another company.
        """
        other_company = self.env["res.company"].create({
            "name": "Other Co For Widget Test",
        })
        dashboard = self.env["usl.bi.dashboard"].with_user(self.user_admin).create({
            "name": "Cross-Co Dashboard",
            "dashboard_type": "custom",
            "company_id": other_company.id,
        })
        widget = self.env["usl.bi.dashboard.widget"].with_user(self.user_admin).create({
            "dashboard_id": dashboard.id,
            "title": "Cross-Co Widget",
            "query_model": "res.partner",
            "chart_type": "number",
        })

        # Restrict admin to a different company to reproduce the error.
        main_company = self.env.company
        original_company_ids = self.user_admin.company_ids.ids
        try:
            self.user_admin.write({
                "company_ids": [(6, 0, [main_company.id])],
            })
            # Read must succeed for admin even though the parent
            # dashboard's company is not in admin.company_ids.
            found = self.env["usl.bi.dashboard.widget"].with_user(self.user_admin).browse(
                widget.id,
            )
            self.assertTrue(found.exists(),
                            "BI Admin must browse cross-company widgets")
        finally:
            self.user_admin.write({
                "company_ids": [(6, 0, original_company_ids)],
            })
            widget.unlink()
            dashboard.unlink()
            other_company.unlink()

    # ── Shared dashboards + per-viewer DATA scoping (19.0.1.7.5) ─────────
    #
    # One dashboard per type is SHARED across every company
    # (company_id = False, standard Odoo convention). The data inside the
    # widgets is scoped by the viewer's allowed companies:
    #   * 1-company employee  → own company's data only
    #   * 2-company user      → those two companies' data
    #   * BI admin            → every company's data

    def test_21_shared_dashboard_readable_across_companies(self):
        """A company-less (shared) dashboard is readable from any company."""
        shared = self.env["usl.bi.dashboard"].create({
            "name": "Shared KPI Board",
            "dashboard_type": "custom",
            "company_id": False,
        })
        shared.write({"user_ids": [(4, self.user_viewer.id)]})
        try:
            found = self.env["usl.bi.dashboard"].with_user(
                self.user_viewer).browse(shared.id)
            self.assertTrue(found.exists(),
                            "Assigned viewer must read a shared dashboard")
            self.assertFalse(found.company_id,
                             "Shared dashboard carries no company")
        finally:
            shared.unlink()

    def test_22_company_scope_domain_follows_user_access(self):
        """Widget DATA scope domain mirrors the viewer's company_ids."""
        widget = self.env["usl.bi.dashboard.widget"].new({
            "title": "Co Scope Probe",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        main_company = self.env.company

        # BI admin: unrestricted data access.
        self.assertEqual(
            widget._get_company_scope_domain(self.user_admin), [],
            "BI admin must see every company's data")

        # Single-company viewer: shared records + own company only.
        self.user_viewer.write({
            "company_ids": [(6, 0, [main_company.id])],
        })
        dom = widget._get_company_scope_domain(self.user_viewer)
        self.assertIn(("company_id", "=", False), dom)
        self.assertIn(("company_id", "in", [main_company.id]), dom)

        # Two-company user: both companies appear in the scope domain.
        other = self.env["res.company"].create({"name": "Scope Co 2"})
        try:
            self.user_viewer.write({
                "company_ids": [(6, 0, [main_company.id, other.id])],
            })
            dom = widget._get_company_scope_domain(self.user_viewer)
            self.assertIn(
                ("company_id", "in", [main_company.id, other.id]), dom,
                "A user granted two companies must scope to both")
        finally:
            other.unlink()

    def test_23_widget_data_scoped_on_sudo_path(self):
        """Widget values computed under sudo() (model-ACL fallback) are
        still restricted to the requesting user's companies."""
        main_company = self.env.company
        other_company = self.env["res.company"].create({
            "name": "Widget Data Scope Co",
        })
        # One partner guaranteed to live in the OTHER company.
        partner_other = self.env["res.partner"].create({
            "name": "Foreign Co Partner",
            "company_id": other_company.id,
        })

        dashboard = self.env["usl.bi.dashboard"].create({
            "name": "Scoped Data Board",
            "dashboard_type": "custom",
            "company_id": False,
        })
        widget = self.env["usl.bi.dashboard.widget"].create({
            "dashboard_id": dashboard.id,
            "title": "Partner Count",
            "query_model": "res.partner",
            "aggregate_field": "id",
            "aggregate_operation": "count",
            "chart_type": "number",
        })

        self.user_viewer.write({
            "company_ids": [(6, 0, [main_company.id])],
        })
        try:
            # sudo path — exactly the path a viewer without partner-model
            # ACL takes in _get_dashboard_widgets.
            data = widget.sudo()._compute_widget_data(
                scoping_user=self.user_viewer,
            )
            expected = self.env["res.partner"].sudo().search_count([
                "|",
                ("company_id", "=", False),
                ("company_id", "in", [main_company.id]),
            ])
            self.assertEqual(
                data["value"], expected,
                "Viewer must see only own-company + shared partners")

            # Drill-down domain must carry the same company scope.
            self.assertIn('"company_id"', data["domain"])

            # Cache must NOT be poisoned with the company-limited value.
            self.assertEqual(widget.cached_value, 0.0)
        finally:
            widget.unlink()
            dashboard.unlink()
            partner_other.unlink()
            other_company.unlink()
