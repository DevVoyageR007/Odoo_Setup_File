# tests/test_bi_scheduled_report.py
# T5.4 — Scheduled report delivery

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError, UserError


@tagged("post_install", "-at_install", "usl_bi")
class TestBIScheduledReport(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ScheduledReport = cls.env["usl.bi.scheduled.report"]
        cls.Dashboard = cls.env["usl.bi.dashboard"]
        cls.CustomReport = cls.env["usl.bi.custom.report"]

        cls.dashboard = cls.Dashboard.create({
            "name": "Test Dashboard",
            "dashboard_type": "custom",
        })

    def test_01_create_scheduled_report(self):
        """Scheduled report can be created."""
        report = self.ScheduledReport.create({
            "name": "Weekly Financial Report",
            "dashboard_id": self.dashboard.id,
            "interval_type": "weekly",
            "export_format": "pdf",
        })
        self.assertTrue(report.exists())
        self.assertEqual(report.state, "active")

    def test_02_unique_name_per_company(self):
        """Scheduled report name is unique per company."""
        self.ScheduledReport.create({
            "name": "Unique Report",
            "interval_type": "daily",
            "export_format": "csv",
        })
        with self.assertRaises(ValidationError):
            self.ScheduledReport.create({
                "name": "Unique Report",
                "interval_type": "daily",
                "export_format": "csv",
            })

    def test_03_state_transitions(self):
        """Report can be paused and resumed."""
        report = self.ScheduledReport.create({
            "name": "Pause Test",
            "interval_type": "daily",
            "export_format": "pdf",
        })
        self.assertEqual(report.state, "active")
        report.action_pause()
        self.assertEqual(report.state, "paused")
        report.action_resume()
        self.assertEqual(report.state, "active")

    def test_04_next_run_computed(self):
        """Next run is computed based on schedule."""
        report = self.ScheduledReport.create({
            "name": "Next Run Test",
            "interval_type": "weekly",
            "day_of_week": "4",  # Friday
            "hour": 8,
            "export_format": "pdf",
        })
        self.assertTrue(report.next_run)

    def test_05_get_recipients_from_partners(self):
        """Recipients are collected from partner list."""
        partner = self.env["res.partner"].create({
            "name": "Test Recipient",
            "email": "test@unisoft.com.bd",
        })
        report = self.ScheduledReport.create({
            "name": "Recipient Test",
            "interval_type": "weekly",
            "export_format": "pdf",
            "recipient_ids": [(6, 0, [partner.id])],
        })
        recipients = report._get_recipients()
        self.assertIn("test@unisoft.com.bd", recipients)

    def test_06_get_recipients_from_extra_emails(self):
        """Recipients include extra email addresses."""
        report = self.ScheduledReport.create({
            "name": "Extra Email Test",
            "interval_type": "daily",
            "export_format": "xlsx",
            "extra_emails": "admin@unisoft.com.bd, team@unisoft.com.bd",
        })
        recipients = report._get_recipients()
        self.assertIn("admin@unisoft.com.bd", recipients)
        self.assertIn("team@unisoft.com.bd", recipients)

    def test_07_run_now_no_recipients_raises(self):
        """Run now raises error when no recipients configured."""
        report = self.ScheduledReport.create({
            "name": "No Recipients",
            "interval_type": "daily",
            "export_format": "pdf",
        })
        with self.assertRaises(UserError):
            report.action_run_now()

    # ── Custom Report ────────────────────────────────────

    def test_08_custom_report_creation(self):
        """Custom report can be created from the report builder."""
        report = self.CustomReport.create({
            "name": "My Custom Report",
            "query_model": "res.partner",
            "field_ids_json": '["name","email","company_id"]',
            "filter_domain_json": '[["active","=",true]]',
            "chart_type": "table",
        })
        self.assertTrue(report.exists())
        self.assertEqual(report.user_id, self.env.user)

    def test_09_custom_report_execute(self):
        """Custom report returns window action on execute."""
        report = self.CustomReport.create({
            "name": "Partner Report",
            "query_model": "res.partner",
            "chart_type": "table",
        })
        action = report.action_execute_report()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "res.partner")
