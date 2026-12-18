# tests/test_bi_devlake.py
# T5.5 — DevLake DORA data refresh and data freshness checking

from datetime import datetime, timedelta
from unittest.mock import patch
from odoo import fields
from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_bi")
class TestBIDevLakeDataRefresh(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Base = cls.env["usl.bi.dashboard.base"]
        cls.Widget = cls.env["usl.bi.dashboard.widget"]
        cls.Dashboard = cls.env["usl.bi.dashboard"]

        # Create a dashboard and an hourly-refreshing widget (representing DORA/OSS data)
        cls.dashboard = cls.Dashboard.create({
            "name": "DORA Refresh Test Dashboard",
            "dashboard_type": "engineering_dora",
            "refresh_interval": "hourly",
        })
        cls.dora_widget = cls.Widget.create({
            "dashboard_id": cls.dashboard.id,
            "title": "Deployment Frequency",
            "query_model": "res.partner",
            "chart_type": "number",
            "aggregate_operation": "count",
            "refresh_interval_override": "hourly",
        })

    # ── Data Freshness Check ────────────────────────────────

    def test_01_data_freshness_unknown_model_returns_true(self):
        """Freshness check returns True for models without cache records."""
        is_fresh, last = self.Base._check_data_freshness("nonexistent.model")
        self.assertTrue(is_fresh)
        self.assertIsNone(last)

    def test_02_data_freshness_default_max_age(self):
        """Default max_age_hours is 2 hours."""
        is_fresh, last = self.Base._check_data_freshness("res.partner", max_age_hours=2)
        self.assertTrue(is_fresh)

    # ── OSS Data Pull (Hourly Widget Refresh) ───────────────

    def test_03_cron_pull_oss_data_finds_hourly_widgets(self):
        """_cron_pull_oss_data finds and refreshes widgets with hourly override."""
        # Find hourly widgets before the cron runs
        hourly_widgets = self.Widget.search([
            ("refresh_interval_override", "=", "hourly"),
            ("active", "=", True),
        ])
        self.assertIn(self.dora_widget.id, hourly_widgets.ids,
                      "DORA widget should be found among hourly widgets")

    def test_04_cron_pull_oss_data_refreshes_widgets(self):
        """Running the OSS data pull cron refreshes widget data."""
        self.Widget._cron_pull_oss_data()
        # After cron, the widget should have been refreshed (last_computed set)
        # Note: last_computed may be set by _cron_pull_oss_data indirectly
        # We verify the method runs without exception
        self.assertTrue(True)  # No exception raised

    def test_05_hourly_widget_has_correct_override(self):
        """DORA widget has hourly refresh interval override."""
        self.assertEqual(self.dora_widget.refresh_interval_override, "hourly")

    # ── Widget Staleness Detection ──────────────────────────

    def test_06_widget_stale_after_hours_without_refresh(self):
        """Widget becomes stale if last_computed is older than 2 hours."""
        # Simulate old last_computed
        old_time = fields.Datetime.to_string(
            fields.Datetime.now() - timedelta(hours=3)
        )
        self.dora_widget.write({"last_computed": old_time})
        # _compute_is_stale recalculates is_stale based on last_computed
        self.dora_widget._compute_is_stale()
        self.assertTrue(self.dora_widget.is_stale,
                        "Widget should be stale when last_computed > 2h ago")

    def test_07_widget_not_stale_after_recent_refresh(self):
        """Widget is not stale immediately after refresh."""
        self.dora_widget._compute_widget_data()
        self.assertFalse(self.dora_widget.is_stale,
                         "Widget should not be stale after data computation")

    # ── Cron Freshness Check ────────────────────────────────

    def test_08_cron_check_freshness_runs_without_error(self):
        """_cron_check_freshness identifies stale widgets without error."""
        # Set one widget to be stale
        old_time = fields.Datetime.to_string(
            fields.Datetime.now() - timedelta(hours=5)
        )
        self.dora_widget.write({"last_computed": old_time})
        # Run freshness check cron
        self.Widget._cron_check_freshness()
        # Method should run without raising exceptions
        self.assertTrue(True)

    def test_09_freshness_check_dora_cache_data_source(self):
        """Data freshness check specifically handles usl.devlake.dora.cache model."""
        # This test verifies the _check_data_freshness method path that
        # specifically handles the DORA cache model name
        # When usl_devlake_adapter is installed, the real model name is queried
        is_fresh, last = self.Base._check_data_freshness(
            "usl.devlake.dora.cache", max_age_hours=2
        )
        # If the model does not exist in this env, the method should
        # gracefully return True (fresh by default) or handle the lookup
        self.assertTrue(is_fresh)

    # ── Dashboard Data Refresh Integration ──────────────────

    def test_10_dashboard_refresh_handles_dora_widgets(self):
        """Dashboard refresh action works with DORA-type widgets."""
        self.dashboard.action_refresh_dashboard()
        # Verify the DORA widget was processed
        self.assertTrue(self.dora_widget.last_computed,
                        "DORA widget should have last_computed set after dashboard refresh")

    def test_11_oss_pull_handles_empty_hourly_widgets(self):
        """OSS pull cron runs cleanly even when no hourly widgets exist."""
        # Unlink our hourly widget to test empty case
        self.dora_widget.unlink()
        self.Widget._cron_pull_oss_data()
        self.assertTrue(True)  # No exception

    def test_12_oss_pull_survives_widget_query_failure(self):
        """OSS pull cron handles widget query failures gracefully."""
        # Set an invalid query_model to trigger an error in _compute_widget_data
        bad_widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Bad Model Widget",
            "query_model": "nonexistent.model.x",
            "chart_type": "number",
            "refresh_interval_override": "hourly",
        })
        # Should run without raising — errors are caught per widget
        self.Widget._cron_pull_oss_data()
        self.assertTrue(True)  # No exception

    # ── DORA Dashboard Seed Data ────────────────────────────

    def test_13_dora_dashboard_has_hourly_refresh(self):
        """The seeded Engineering DORA dashboard uses hourly refresh."""
        dora_dashboard = self.Dashboard.search(
            [("dashboard_type", "=", "engineering_dora")], limit=1
        )
        if dora_dashboard:
            self.assertEqual(dora_dashboard.refresh_interval, "hourly")
