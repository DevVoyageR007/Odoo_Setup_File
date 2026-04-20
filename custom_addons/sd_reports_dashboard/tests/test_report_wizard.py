# -*- coding: utf-8 -*-

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError


@tagged('post_install', '-at_install')
class TestReportWizard(common.TransactionCase):

    def setUp(self):
        super().setUp()
        self.Wizard = self.env['sd.report.wizard']

    def test_create_wizard(self):
        """Test wizard creation with defaults."""
        wizard = self.Wizard.create({
            'report_type': 'profit_loss',
        })
        self.assertEqual(wizard.report_type, 'profit_loss')
        self.assertTrue(wizard.date_from)
        self.assertTrue(wizard.date_to)

    def test_date_validation(self):
        """Test that date_from > date_to raises ValidationError."""
        wizard = self.Wizard.create({
            'report_type': 'profit_loss',
            'date_from': '2025-12-31',
            'date_to': '2025-01-01',
        })
        with self.assertRaises(ValidationError):
            wizard._check_dates()

    def test_generate_profit_loss_report(self):
        """Test P&L report generation action."""
        wizard = self.Wizard.create({
            'report_type': 'profit_loss',
            'date_from': '2025-01-01',
            'date_to': '2025-12-31',
        })
        result = wizard.action_generate_report()
        self.assertEqual(result['type'], 'ir.actions.report')

    def test_generate_balance_sheet_report(self):
        """Test balance sheet report generation action."""
        wizard = self.Wizard.create({
            'report_type': 'balance_sheet',
        })
        result = wizard.action_generate_report()
        self.assertEqual(result['type'], 'ir.actions.report')