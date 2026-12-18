# tests/test_bi_report_builder.py
# Self-service report builder wizard — preview, save, and validation

from odoo.tests import common, tagged
from odoo.exceptions import UserError


@tagged("post_install", "-at_install", "usl_bi")
class TestBIReportBuilder(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ReportBuilderWizard = cls.env["usl.bi.report.builder.wizard"]
        cls.CustomReport = cls.env["usl.bi.custom.report"]

    # ── Wizard Creation ─────────────────────────────────

    def test_01_create_report_builder_wizard(self):
        """Report builder wizard can be created with valid data."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Sales by Region",
            "query_model": "res.partner",
            "field_ids_json": '["name","email","company_id"]',
            "filter_domain_json": '[["active","=",true]]',
            "chart_type": "table",
        })
        self.assertTrue(wizard.exists())
        self.assertEqual(wizard.name, "Sales by Region")
        self.assertEqual(wizard.query_model, "res.partner")
        self.assertEqual(wizard.chart_type, "table")

    def test_02_report_builder_defaults(self):
        """Report builder wizard has sensible defaults."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Default Test",
            "query_model": "res.partner",
        })
        self.assertEqual(wizard.filter_domain_json, "[]")
        self.assertEqual(wizard.chart_type, "table")
        self.assertEqual(wizard.sort_order, "asc")

    def test_03_report_builder_with_grouping(self):
        """Report builder accepts group by configuration."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Grouped Report",
            "query_model": "res.partner",
            "group_by_json": '["company_id","country_id"]',
            "chart_type": "bar",
        })
        self.assertEqual(wizard.group_by_json, '["company_id","country_id"]')

    def test_04_report_builder_with_sorting(self):
        """Report builder accepts sort configuration."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Sorted Report",
            "query_model": "res.partner",
            "sort_by": "name",
            "sort_order": "desc",
        })
        self.assertEqual(wizard.sort_by, "name")
        self.assertEqual(wizard.sort_order, "desc")

    # ── Preview ─────────────────────────────────────────

    def test_05_preview_returns_window_action(self):
        """Preview returns a window action for the target model."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Preview Test",
            "query_model": "res.partner",
            "filter_domain_json": '[["active","=",true]]',
        })
        action = wizard.action_preview()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "res.partner")
        self.assertIn("Preview", action["name"])

    def test_06_preview_invalid_model_raises(self):
        """Preview raises UserError for non-existent model."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Bad Model Preview",
            "query_model": "nonexistent.model",
        })
        with self.assertRaises(UserError):
            wizard.action_preview()

    def test_07_preview_default_domain(self):
        """Preview works with default (empty) domain."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Empty Domain Preview",
            "query_model": "res.partner",
        })
        action = wizard.action_preview()
        self.assertEqual(action["domain"], [])

    # ── Save Report ─────────────────────────────────────

    def test_08_save_report_creates_custom_report(self):
        """Saving the wizard creates a custom report record."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Save Test Report",
            "query_model": "res.partner",
            "field_ids_json": '["name","email"]',
            "filter_domain_json": '[["active","=",true]]',
            "chart_type": "pie",
            "description": "Test description",
            "is_shared": True,
        })
        action = wizard.action_save_report()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "usl.bi.custom.report")

        report = self.CustomReport.browse(action["res_id"])
        self.assertTrue(report.exists())
        self.assertEqual(report.name, "Save Test Report")
        self.assertEqual(report.query_model, "res.partner")
        self.assertEqual(report.chart_type, "pie")
        self.assertEqual(report.description, "Test description")
        self.assertTrue(report.is_shared)

    def test_09_save_report_with_group_by(self):
        """Saving preserves group-by configuration."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Grouped Saved",
            "query_model": "res.partner",
            "group_by_json": '["company_id"]',
            "chart_type": "bar",
        })
        action = wizard.action_save_report()
        report = self.CustomReport.browse(action["res_id"])
        self.assertEqual(report.group_by_json, '["company_id"]')

    def test_10_save_report_with_sort(self):
        """Saving preserves sort configuration."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Sorted Saved",
            "query_model": "res.partner",
            "sort_by": "create_date",
            "sort_order": "desc",
        })
        action = wizard.action_save_report()
        report = self.CustomReport.browse(action["res_id"])
        self.assertEqual(report.sort_by, "create_date")
        self.assertEqual(report.sort_order, "desc")

    def test_11_save_report_shared_false_by_default(self):
        """Reports are not shared by default."""
        wizard = self.ReportBuilderWizard.create({
            "name": "Private Report",
            "query_model": "res.partner",
        })
        action = wizard.action_save_report()
        report = self.CustomReport.browse(action["res_id"])
        self.assertFalse(report.is_shared)
