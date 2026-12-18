# tests/test_bi_export.py
# T5.6 — Dashboard and report export (CSV, Excel, PDF)
# Also covers export wizard creation, data collection, and error handling

import json
from unittest.mock import patch
from odoo.tests import common, tagged
from odoo.exceptions import UserError


@tagged("post_install", "-at_install", "usl_bi")
class TestBIExport(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ExportWizard = cls.env["usl.bi.export.wizard"]
        cls.Dashboard = cls.env["usl.bi.dashboard"]
        cls.Widget = cls.env["usl.bi.dashboard.widget"]
        cls.CustomReport = cls.env["usl.bi.custom.report"]

        # Create a dashboard with widgets having cached data
        cls.dashboard = cls.Dashboard.create({
            "name": "Export Test Dashboard",
            "dashboard_type": "custom",
        })
        cls.widget = cls.Widget.create({
            "dashboard_id": cls.dashboard.id,
            "title": "Export KPI",
            "query_model": "res.partner",
            "chart_type": "number",
            "cached_value": 42.0,
            "cached_value_display": "42",
        })
        # Create a custom report
        cls.custom_report = cls.CustomReport.create({
            "name": "Export Partner Report",
            "query_model": "res.partner",
            "field_ids_json": '["name","email","company_id"]',
            "filter_domain_json": '[]',
            "chart_type": "table",
        })

    # ── Export Wizard Creation ───────────────────────────

    def test_01_create_export_wizard(self):
        """Export wizard can be created with dashboard reference."""
        wizard = self.ExportWizard.create({
            "dashboard_id": self.dashboard.id,
            "export_format": "csv",
        })
        self.assertTrue(wizard.exists())
        self.assertEqual(wizard.export_format, "csv")
        self.assertEqual(wizard.dashboard_id, self.dashboard)

    def test_02_create_export_wizard_for_custom_report(self):
        """Export wizard can be created with custom report reference."""
        wizard = self.ExportWizard.create({
            "custom_report_id": self.custom_report.id,
            "export_format": "xlsx",
        })
        self.assertEqual(wizard.custom_report_id, self.custom_report)
        self.assertEqual(wizard.export_format, "xlsx")

    def test_03_export_wizard_default_format(self):
        """Default export format is CSV."""
        wizard = self.ExportWizard.create({
            "dashboard_id": self.dashboard.id,
        })
        self.assertEqual(wizard.export_format, "csv")

    def test_04_export_wizard_filename(self):
        """Custom filename can be set on export wizard."""
        wizard = self.ExportWizard.create({
            "dashboard_id": self.dashboard.id,
            "export_format": "pdf",
            "filename": "monthly_report.pdf",
        })
        self.assertEqual(wizard.filename, "monthly_report.pdf")

    # ── Data Collection ──────────────────────────────────

    def test_05_get_export_data_from_dashboard(self):
        """Export wizard collects widget data from dashboard."""
        wizard = self.ExportWizard.create({
            "dashboard_id": self.dashboard.id,
            "export_format": "csv",
        })
        data = wizard._get_export_data()
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 1)
        # First row should contain the widget we created
        widget_row = data[0]
        self.assertIn("widget", widget_row)
        self.assertIn("value", widget_row)

    def test_06_get_export_data_from_custom_report(self):
        """Export wizard collects data from custom report."""
        wizard = self.ExportWizard.create({
            "custom_report_id": self.custom_report.id,
            "export_format": "csv",
            "filename": "test.csv",
        })
        data = wizard._get_export_data()
        self.assertIsInstance(data, list)

    def test_07_get_export_data_no_source(self):
        """Export wizard returns empty list when no source is configured."""
        wizard = self.ExportWizard.create({
            "export_format": "csv",
            "filename": "empty.csv",
        })
        data = wizard._get_export_data()
        self.assertEqual(data, [])

    # ── CSV Export ───────────────────────────────────────

    def test_08_csv_export_returns_action(self):
        """CSV export returns a URL action."""
        wizard = self.ExportWizard.create({
            "dashboard_id": self.dashboard.id,
            "export_format": "csv",
            "filename": "test.csv",
        })
        action = wizard._export_csv()
        self.assertEqual(action["type"], "ir.actions.act_url")
        self.assertIn("download=true", action["url"])

    def test_09_csv_export_no_data_raises(self):
        """CSV export raises UserError when no data."""
        wizard = self.ExportWizard.create({
            "export_format": "csv",
            "filename": "empty.csv",
        })
        with self.assertRaises(UserError):
            wizard._export_csv()

    # ── Action Export from Dashboard ─────────────────────

    def test_10_dashboard_action_export(self):
        """Dashboard action_export_dashboard returns export wizard action."""
        action = self.dashboard.action_export_dashboard("xlsx")
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "usl.bi.export.wizard")
        self.assertEqual(action["target"], "new")
        self.assertEqual(action["context"]["default_export_format"], "xlsx")
        self.assertEqual(action["context"]["default_dashboard_id"], self.dashboard.id)

    def test_11_custom_report_action_export(self):
        """Custom report action_export_report returns export wizard action."""
        action = self.custom_report.action_export_report("pdf")
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "usl.bi.export.wizard")
        self.assertEqual(action["target"], "new")
        self.assertEqual(action["context"]["default_export_format"], "pdf")
        self.assertEqual(
            action["context"]["default_custom_report_id"],
            self.custom_report.id,
        )

    # ── action_export dispatch ───────────────────────────

    def test_12_action_export_dispatches_csv(self):
        """action_export dispatches to CSV when format is csv."""
        wizard = self.ExportWizard.create({
            "dashboard_id": self.dashboard.id,
            "export_format": "csv",
            "filename": "test.csv",
        })
        result = wizard.action_export()
        self.assertEqual(result["type"], "ir.actions.act_url")

    def test_13_action_export_empty_data_raises(self):
        """action_export raises UserError when no data source has data."""
        wizard = self.ExportWizard.create({
            "export_format": "csv",
        })
        with self.assertRaises(UserError):
            wizard.action_export()
