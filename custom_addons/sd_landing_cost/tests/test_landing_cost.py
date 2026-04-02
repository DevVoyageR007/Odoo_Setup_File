# -*- coding: utf-8 -*-
from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestHsCode(TransactionCase):
    """Test HS Code model."""

    def test_create_hs_code(self):
        """Test creating an HS code with duty rates."""
        hs = self.env['sd.hs.code'].create({
            'code': '3304.99.90',
            'name': 'Test Cosmetic Product',
            'customs_duty_rate': 25.0,
            'regulatory_duty_rate': 3.0,
            'vat_rate': 15.0,
            'advance_tax_rate': 5.0,
            'ait_rate': 5.0,
        })
        self.assertTrue(hs.id)
        self.assertEqual(hs.chapter, '33')

    def test_hs_code_unique(self):
        """Test HS code uniqueness constraint."""
        self.env['sd.hs.code'].create({
            'code': '9999.00.00',
            'name': 'Test 1',
        })
        with self.assertRaises(Exception):
            self.env['sd.hs.code'].create({
                'code': '9999.00.00',
                'name': 'Test 2',
            })

    def test_duty_rate_validation(self):
        """Test that duty rates must be 0-100."""
        with self.assertRaises(Exception):
            self.env['sd.hs.code'].create({
                'code': '9998.00.00',
                'name': 'Bad Rate',
                'customs_duty_rate': 150.0,
            })

    def test_name_get(self):
        """Test HS code display name format."""
        hs = self.env['sd.hs.code'].create({
            'code': '9997.00.00',
            'name': 'Test Product',
        })
        display = hs.name_get()[0]
        self.assertIn('9997.00.00', display[1])
        self.assertIn('Test Product', display[1])


class TestLandingCost(TransactionCase):
    """Test Landing Cost model and duty calculation engine."""

    def setUp(self):
        super().setUp()
        self.currency_usd = self.env.ref('base.USD')
        self.currency_bdt = self.env.ref('base.BDT')
        self.partner = self.env['res.partner'].create({
            'name': 'Test Supplier',
            'is_company': True,
        })
        self.hs_code = self.env['sd.hs.code'].create({
            'code': '3304.99.90',
            'name': 'Test Product HS',
            'customs_duty_rate': 25.0,
            'regulatory_duty_rate': 3.0,
            'vat_rate': 15.0,
            'advance_tax_rate': 5.0,
            'ait_rate': 5.0,
        })
        self.product = self.env['product.product'].create({
            'name': 'Test Baby Diaper',
            'type': 'product',
            'standard_price': 100.0,
        })
        self.uom_unit = self.env.ref('uom.product_uom_unit')

    def _create_landing_cost(self, **overrides):
        """Helper to create a basic landing cost sheet."""
        vals = {
            'supplier_id': self.partner.id,
            'invoice_currency_id': self.currency_usd.id,
            'exchange_rate': 110.0,
            'fob_value': 10000.0,
            'freight_value': 500.0,
            'insurance_value': 200.0,
            'customs_duty_rate': 25.0,
            'regulatory_duty_rate': 3.0,
            'import_vat_rate': 15.0,
            'advance_tax_rate': 5.0,
            'ait_rate': 5.0,
            'allocation_method': 'value',
        }
        vals.update(overrides)
        return self.env['sd.landing.cost'].create(vals)

    def test_cif_calculation(self):
        """Test CIF = FOB + Freight + Insurance."""
        lc = self._create_landing_cost()
        expected_cif = 10000.0 + 500.0 + 200.0
        self.assertAlmostEqual(lc.cif_value, expected_cif, places=2)

    def test_cif_bdt_calculation(self):
        """Test CIF in BDT = CIF × exchange rate."""
        lc = self._create_landing_cost()
        expected_cif_bdt = 10700.0 * 110.0
        self.assertAlmostEqual(lc.cif_value_bdt, expected_cif_bdt, places=2)

    def test_sequential_duty_calculation(self):
        """Test Bangladesh sequential cascading duty calculation."""
        lc = self._create_landing_cost()
        av = lc.assessable_value  # CIF BDT = 1,177,000

        # CD = AV × 25%
        expected_cd = av * 0.25
        self.assertAlmostEqual(lc.customs_duty, expected_cd, places=2)

        # Value after CD = AV + CD
        expected_vac = av + expected_cd
        self.assertAlmostEqual(lc.value_after_cd, expected_vac, places=2)

        # RD = Value after CD × 3%
        expected_rd = expected_vac * 0.03
        self.assertAlmostEqual(lc.regulatory_duty, expected_rd, places=2)

        # SD = 0 (default)
        self.assertAlmostEqual(lc.supplementary_duty, 0.0, places=2)

        # Value after SD
        expected_vas = expected_vac + expected_rd
        self.assertAlmostEqual(lc.value_after_sd, expected_vas, places=2)

        # VAT = Value after SD × 15%
        expected_vat = expected_vas * 0.15
        self.assertAlmostEqual(lc.import_vat, expected_vat, places=2)

        # AT = Value after SD × 5%
        expected_at = expected_vas * 0.05
        self.assertAlmostEqual(lc.advance_tax, expected_at, places=2)

        # AIT = AV × 5%
        expected_ait = av * 0.05
        self.assertAlmostEqual(lc.advance_income_tax, expected_ait, places=2)

    def test_total_landing_cost(self):
        """Test total landing cost = CIF BDT + duties + charges."""
        lc = self._create_landing_cost()
        cnf = 5000.0
        lc.write({'cnf_charges': cnf})

        expected_total = lc.cif_value_bdt + lc.total_duties + lc.total_charges
        self.assertAlmostEqual(lc.total_landing_cost, expected_total, places=2)

    def test_workflow_calculate_without_lines(self):
        """Test that calculate raises error without product lines."""
        lc = self._create_landing_cost()
        with self.assertRaises(UserError):
            lc.action_calculate()

    def test_workflow_states(self):
        """Test the full workflow: draft → calculated → confirmed → applied."""
        lc = self._create_landing_cost()
        self.assertEqual(lc.state, 'draft')

        # Add a product line
        self.env['sd.landing.cost.line'].create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 100.0,
            'uom_id': self.uom_unit.id,
            'product_unit_cost': 50.0,
        })

        # Calculate
        lc.action_calculate()
        self.assertEqual(lc.state, 'calculated')

        # Confirm
        lc.action_confirm()
        self.assertEqual(lc.state, 'confirmed')

        # Apply (manager group needed in production, but admin has all groups)
        lc.action_apply()
        self.assertEqual(lc.state, 'applied')

    def test_allocation_by_value(self):
        """Test cost allocation by value (default method)."""
        lc = self._create_landing_cost()

        # Add two product lines with different values
        self.env['sd.landing.cost.line'].create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 100.0,
            'uom_id': self.uom_unit.id,
            'product_unit_cost': 50.0,
        })
        self.env['sd.landing.cost.line'].create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 50.0,
            'uom_id': self.uom_unit.id,
            'product_unit_cost': 100.0,
        })

        lc.action_calculate()

        # Line 1: value = 5000, Line 2: value = 5000 → 50/50 split
        line1 = lc.line_ids[0]
        line2 = lc.line_ids[1]
        self.assertAlmostEqual(
            line1.allocated_duty + line2.allocated_duty,
            lc.total_duties,
            places=2,
        )
        self.assertAlmostEqual(
            line1.allocated_charges + line2.allocated_charges,
            lc.total_charges,
            places=2,
        )

    def test_product_cost_update(self):
        """Test that applying landing cost updates product standard price."""
        lc = self._create_landing_cost()
        self.env['sd.landing.cost.line'].create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 100.0,
            'uom_id': self.uom_unit.id,
            'product_unit_cost': 50.0,
        })

        lc.action_calculate()
        lc.action_confirm()
        old_price = self.product.standard_price
        lc.action_apply()

        self.assertNotEqual(self.product.standard_price, old_price)

    def test_cancel_applied_raises_error(self):
        """Test that applied landing costs cannot be cancelled."""
        lc = self._create_landing_cost()
        self.env['sd.landing.cost.line'].create({
            'landing_cost_id': lc.id,
            'product_id': self.product.id,
            'quantity': 10.0,
            'uom_id': self.uom_unit.id,
            'product_unit_cost': 50.0,
        })
        lc.action_calculate()
        lc.action_confirm()
        lc.action_apply()

        with self.assertRaises(UserError):
            lc.action_cancel()