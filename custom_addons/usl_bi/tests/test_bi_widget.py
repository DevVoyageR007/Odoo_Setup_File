# tests/test_bi_widget.py
# T5.5, T5.6 — Data refresh, export

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError


@tagged("post_install", "-at_install", "usl_bi")
class TestBIWidget(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Dashboard = cls.env["usl.bi.dashboard"]
        cls.Widget = cls.env["usl.bi.dashboard.widget"]

        cls.dashboard = cls.Dashboard.create({
            "name": "Test Dashboard",
            "dashboard_type": "custom",
        })

    def test_01_widget_creation(self):
        """Widget can be created with valid data."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Test KPI",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        self.assertTrue(widget.exists())

    def test_02_unique_title_per_dashboard(self):
        """Widget title must be unique within a dashboard."""
        self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Unique Widget",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        with self.assertRaises(ValidationError):
            self.Widget.create({
                "dashboard_id": self.dashboard.id,
                "title": "Unique Widget",
                "query_model": "res.partner",
                "chart_type": "bar",
            })

    def test_03_widget_compute_data(self):
        """Widget computes data and caches value."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Partner Count",
            "query_model": "res.partner",
            "chart_type": "number",
            "aggregate_operation": "count",
        })
        result = widget._compute_widget_data()
        self.assertIn("value", result)
        self.assertIn("title", result)
        self.assertGreaterEqual(result["value"], 0)
        self.assertTrue(widget.last_computed)

    def test_04_format_value_millions(self):
        """Large numbers are formatted with M suffix."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Large KPI",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        result = widget._format_value(1_500_000.0)
        self.assertIn("1.5M", result)

    def test_05_format_value_thousands(self):
        """Numbers above 1000 get K suffix."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Mid KPI",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        result = widget._format_value(4_200.0)
        self.assertIn("4.2K", result)

    def test_06_is_stale_new_widget(self):
        """New widget without data is stale."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Stale Widget",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        self.assertTrue(widget.is_stale)

    def test_07_is_stale_after_compute(self):
        """Widget is not stale immediately after compute."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Fresh Widget",
            "query_model": "res.partner",
            "chart_type": "number",
        })
        widget._compute_widget_data()
        self.assertFalse(widget.is_stale)

    def test_08_invalid_json_domain_handled(self):
        """Widget handles invalid JSON domain gracefully."""
        widget = self.Widget.create({
            "dashboard_id": self.dashboard.id,
            "title": "Bad Domain Widget",
            "query_model": "res.partner",
            "chart_type": "number",
            "query_domain": "not-valid-json",
        })
        result = widget._compute_widget_data()
        self.assertIsNotNone(result)
