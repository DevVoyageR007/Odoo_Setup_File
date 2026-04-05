# -*- coding: utf-8 -*-
from datetime import date

from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestTaxConfig(TransactionCase):
    """Test Bangladesh Tax Configuration."""

    def setUp(self):
        super().setUp()
        self.tax_config = self.env['sd.tax.config'].create({
            'name': 'Test BD Tax Config',
            'vat_standard_rate': 15.0,
            'ait_goods_with_tin': 5.0,
            'ait_goods_without_tin': 7.5,
            'ait_services_with_tin': 7.5,
            'ait_services_without_tin': 10.0,
        })

    def test_create_tax_config(self):
        """Test tax configuration creation with default rates."""
        self.assertEqual(self.tax_config.vat_standard_rate, 15.0)
        self.assertEqual(self.tax_config.ait_goods_with_tin, 5.0)
        self.assertTrue(self.tax_config.active)

    def test_apply_rates(self):
        """Test pushing rates to system parameters."""
        self.tax_config.action_apply_rates()
        ICP = self.env['ir.config_parameter'].sudo()
        self.assertEqual(
            float(ICP.get_param('sd_vat.standard_rate', '0')),
            0.15,
        )
        self.assertEqual(
            float(ICP.get_param('sd_ait.goods_with_tin', '0')),
            0.05,
        )


class TestMushak63(TransactionCase):
    """Test Mushak 6.3 VAT Challan."""

    def setUp(self):
        super().setUp()
        partner = self.env['res.partner'].create({
            'name': 'Test Customer',
            'vat': '1234567890',
        })
        self.invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': partner.id,
            'invoice_date': date.today(),
        })
        self.mushak = self.env['sd.mushak.6.3'].create({
            'invoice_id': self.invoice.id,
            'challan_date': date.today(),
            'customer_bin': '1234567890',
        })

    def test_mushak_auto_sequence(self):
        """Test Mushak 6.3 auto-generates challan number."""
        self.assertNotEqual(self.mushak.name, 'New')

    def test_mushak_validate_without_lines(self):
        """Test validation fails without line items."""
        with self.assertRaises(UserError):
            self.mushak.action_validate()

    def test_mushak_workflow(self):
        """Test Mushak 6.3 workflow transitions."""
        self.env['sd.mushak.6.3.line'].create({
            'mushak_id': self.mushak.id,
            'description': 'Test Product',
            'quantity': 10,
            'taxable_value': 1000,
            'vat_rate': 15.0,
        })
        self.assertEqual(self.mushak.state, 'draft')
        self.mushak.action_validate()
        self.assertEqual(self.mushak.state, 'validated')

    def test_mushak_line_vat_calculation(self):
        """Test VAT amount computation on line items."""
        line = self.env['sd.mushak.6.3.line'].create({
            'mushak_id': self.mushak.id,
            'description': 'Test Product',
            'quantity': 10,
            'taxable_value': 1000,
            'vat_rate': 15.0,
        })
        self.assertEqual(line.vat_amount, 150.0)
        self.assertEqual(line.total, 1150.0)

    def test_mushak_totals(self):
        """Test Mushak 6.3 total computation."""
        self.env['sd.mushak.6.3.line'].create({
            'mushak_id': self.mushak.id,
            'description': 'Product A',
            'quantity': 5,
            'taxable_value': 500,
            'vat_rate': 15.0,
        })
        self.assertEqual(self.mushak.total_taxable_value, 500)
        self.assertEqual(self.mushak.total_vat, 75)
        self.assertEqual(self.mushak.total_amount, 575)


class TestMushak64(TransactionCase):
    """Test Mushak 6.4 VDS."""

    def setUp(self):
        super().setUp()
        vendor = self.env['res.partner'].create({
            'name': 'Test Vendor',
            'vat': '9876543210',
        })
        self.mushak64 = self.env['sd.mushak.6.4'].create({
            'vendor_id': vendor.id,
            'vendor_tin': '9876543210',
            'deduction_date': date.today(),
            'transaction_type': 'goods',
            'base_amount': 10000,
        })

    def test_mushak64_auto_sequence(self):
        """Test Mushak 6.4 auto-generates number."""
        self.assertNotEqual(self.mushak64.name, 'New')

    def test_mushak64_vds_calculation(self):
        """Test VDS amount calculation."""
        self.assertEqual(self.mushak64.base_amount, 10000)
        self.assertGreater(self.mushak64.vat_deducted, 0)

    def test_mushak64_workflow(self):
        """Test Mushak 6.4 workflow."""
        self.assertEqual(self.mushak64.state, 'draft')
        self.mushak64.action_deduct()
        self.assertEqual(self.mushak64.state, 'deducted')
        self.mushak64.action_deposit()
        self.assertEqual(self.mushak64.state, 'deposited')

    def test_mushak64_cancel(self):
        """Test Mushak 6.4 cancellation."""
        self.mushak64.action_deduct()
        self.mushak64.action_cancel()
        self.assertEqual(self.mushak64.state, 'cancelled')
        self.mushak64.action_reset_to_draft()
        self.assertEqual(self.mushak64.state, 'draft')


class TestAitDeduction(TransactionCase):
    """Test AIT Deduction."""

    def setUp(self):
        super().setUp()
        self.vendor_with_tin = self.env['res.partner'].create({
            'name': 'Vendor With TIN',
            'vat': 'TIN123456',
        })
        self.vendor_no_tin = self.env['res.partner'].create({
            'name': 'Vendor Without TIN',
        })

    def test_ait_rate_goods_with_tin(self):
        """Test AIT rate for goods with TIN (5%)."""
        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': self.vendor_with_tin.id,
            'vendor_tin': 'TIN123456',
            'deduction_date': date.today(),
            'transaction_type': 'goods',
            'base_amount': 10000,
        })
        self.assertEqual(deduction.ait_rate, 5.0)
        self.assertEqual(deduction.ait_amount, 500.0)

    def test_ait_rate_goods_without_tin(self):
        """Test AIT rate for goods without TIN (7.5%)."""
        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': self.vendor_no_tin.id,
            'deduction_date': date.today(),
            'transaction_type': 'goods',
            'base_amount': 10000,
        })
        self.assertEqual(deduction.ait_rate, 7.5)
        self.assertEqual(deduction.ait_amount, 750.0)

    def test_ait_rate_services_with_tin(self):
        """Test AIT rate for services with TIN (7.5%)."""
        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': self.vendor_with_tin.id,
            'vendor_tin': 'TIN123456',
            'deduction_date': date.today(),
            'transaction_type': 'services',
            'base_amount': 10000,
        })
        self.assertEqual(deduction.ait_rate, 7.5)
        self.assertEqual(deduction.ait_amount, 750.0)

    def test_ait_rate_services_without_tin(self):
        """Test AIT rate for services without TIN (10%)."""
        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': self.vendor_no_tin.id,
            'deduction_date': date.today(),
            'transaction_type': 'services',
            'base_amount': 10000,
        })
        self.assertEqual(deduction.ait_rate, 10.0)
        self.assertEqual(deduction.ait_amount, 1000.0)

    def test_ait_workflow(self):
        """Test AIT deduction workflow."""
        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': self.vendor_with_tin.id,
            'vendor_tin': 'TIN123456',
            'deduction_date': date.today(),
            'transaction_type': 'goods',
            'base_amount': 10000,
        })
        self.assertEqual(deduction.state, 'draft')
        deduction.action_deduct()
        self.assertEqual(deduction.state, 'deducted')
        deduction.action_pay_to_nbr()
        self.assertEqual(deduction.state, 'paid')

    def test_ait_net_payable(self):
        """Test net payable calculation."""
        deduction = self.env['sd.ait.deduction'].create({
            'vendor_id': self.vendor_with_tin.id,
            'vendor_tin': 'TIN123456',
            'deduction_date': date.today(),
            'transaction_type': 'goods',
            'base_amount': 10000,
        })
        self.assertEqual(deduction.net_payable, 9500.0)


class TestAccountMoveExtension(TransactionCase):
    """Test account.move extension for Mushak integration."""

    def setUp(self):
        super().setUp()
        partner = self.env['res.partner'].create({
            'name': 'Test Customer for Invoice',
        })
        self.invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': partner.id,
            'invoice_date': date.today(),
        })

    def test_invoice_has_mushak_field(self):
        """Test invoice has Mushak 6.3 reference field."""
        self.assertFalse(self.invoice.mushak_63_id)

    def test_invoice_ait_deductions(self):
        """Test invoice AIT deductions field."""
        self.assertEqual(len(self.invoice.ait_deduction_ids), 0)