# -*- coding: utf-8 -*-

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError


@tagged('post_install', '-at_install')
class TestReportConfig(common.TransactionCase):

    def setUp(self):
        super().setUp()
        self.ReportConfig = self.env['sd.report.config']
        self.partner = self.env['res.partner'].create({
            'name': 'Test Report Recipient',
            'email': 'test@example.com',
        })

    def test_create_report_config(self):
        """Test report configuration creation."""
        config = self.ReportConfig.create({
            'name': 'Monthly Sales Report',
            'report_type': 'sales_summary',
            'frequency': 'monthly',
            'recipient_ids': [(4, self.partner.id)],
        })
        self.assertEqual(config.name, 'Monthly Sales Report')
        self.assertEqual(config.report_type, 'sales_summary')
        self.assertTrue(config.active)

    def test_recipient_required(self):
        """Test that at least one recipient is required."""
        with self.assertRaises(ValidationError):
            self.ReportConfig.create({
                'name': 'Test Report',
                'report_type': 'profit_loss',
                'frequency': 'monthly',
            })

    def test_action_send_report(self):
        """Test manual report send action."""
        config = self.ReportConfig.create({
            'name': 'Test Report',
            'report_type': 'profit_loss',
            'frequency': 'monthly',
            'recipient_ids': [(4, self.partner.id)],
        })
        result = config.action_send_report()
        self.assertIn('type', result)
        self.assertTrue(config.last_sent_date)