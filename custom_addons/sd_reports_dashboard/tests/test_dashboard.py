# -*- coding: utf-8 -*-

from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestExecutiveDashboard(common.TransactionCase):

    def setUp(self):
        super().setUp()
        self.Dashboard = self.env['sd.executive.dashboard']

    def test_get_date_range_month(self):
        """Test monthly date range returns valid tuple."""
        date_from, date_to = self.Dashboard._get_date_range('month')
        self.assertIsNotNone(date_from)
        self.assertIsNotNone(date_to)
        self.assertLessEqual(date_from, date_to)

    def test_get_date_range_quarter(self):
        """Test quarterly date range returns valid tuple."""
        date_from, date_to = self.Dashboard._get_date_range('quarter')
        self.assertIsNotNone(date_from)
        self.assertLessEqual(date_from, date_to)

    def test_get_date_range_fiscal_year(self):
        """Test fiscal year date range returns valid tuple."""
        date_from, date_to = self.Dashboard._get_date_range('fiscal_year')
        self.assertIsNotNone(date_from)
        self.assertLessEqual(date_from, date_to)

    def test_calculate_growth_positive(self):
        """Test growth calculation with positive growth."""
        result = self.Dashboard._calculate_growth(150, 100)
        self.assertEqual(result, 50.0)

    def test_calculate_growth_negative(self):
        """Test growth calculation with negative growth."""
        result = self.Dashboard._calculate_growth(50, 100)
        self.assertEqual(result, -50.0)

    def test_calculate_growth_zero_previous(self):
        """Test growth calculation with zero previous value."""
        result = self.Dashboard._calculate_growth(100, 0)
        self.assertEqual(result, 0)

    def test_get_dashboard_data(self):
        """Test dashboard data returns all required keys."""
        data = self.Dashboard.get_dashboard_data('month')
        self.assertIn('sales', data)
        self.assertIn('purchases', data)
        self.assertIn('inventory', data)
        self.assertIn('receivables', data)
        self.assertIn('payables', data)
        self.assertIn('top_products', data)
        self.assertIn('top_customers', data)

    def test_sales_summary_structure(self):
        """Test sales summary has required fields."""
        data = self.Dashboard.get_dashboard_data('month')
        sales = data['sales']
        self.assertIn('total', sales)
        self.assertIn('count', sales)
        self.assertIn('average', sales)
        self.assertIn('growth', sales)
        self.assertIn('currency', sales)