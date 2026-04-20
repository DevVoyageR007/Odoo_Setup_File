# -*- coding: utf-8 -*-

from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestMrpBom(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.uom_unit = cls.env.ref('uom.product_uom_unit')
        cls.product_template = cls.env['product.template'].create({
            'name': 'Test Finished Product',
            'type': 'product',
        })
        cls.product_product = cls.product_template.product_variant_id
        cls.component = cls.env['product.product'].create({
            'name': 'Test Component',
            'type': 'product',
            'standard_price': 10.0,
        })

    def test_bom_standard_cost(self):
        """Test that BOM standard cost is computed from lines."""
        bom = self.env['mrp.bom'].create({
            'product_tmpl_id': self.product_template.id,
            'product_qty': 1.0,
            'product_uom_id': self.uom_unit.id,
            'bom_line_ids': [(0, 0, {
                'product_id': self.component.id,
                'product_qty': 5.0,
                'product_uom_id': self.uom_unit.id,
            })],
        })
        self.assertEqual(bom.standard_cost, 50.0, "Standard cost should be 5 * 10 = 50")

    def test_bom_total_cost(self):
        """Test total cost per unit includes labor and overhead."""
        bom = self.env['mrp.bom'].create({
            'product_tmpl_id': self.product_template.id,
            'product_qty': 1.0,
            'product_uom_id': self.uom_unit.id,
            'labor_cost_per_unit': 5.0,
            'overhead_cost_per_unit': 3.0,
        })
        self.assertEqual(bom.total_cost_per_unit, 8.0)

    def test_bom_versioning(self):
        """Test BOM version creation."""
        bom_v1 = self.env['mrp.bom'].create({
            'product_tmpl_id': self.product_template.id,
            'product_qty': 1.0,
            'product_uom_id': self.uom_unit.id,
        })
        bom_v1.action_create_new_version()
        self.assertFalse(bom_v1.is_active_version)
        new_bom = self.env['mrp.bom'].search([
            ('previous_version_id', '=', bom_v1.id),
        ], limit=1)
        self.assertTrue(new_bom.is_active_version)
        self.assertEqual(new_bom.version, 2)

    def test_bom_yield_validation(self):
        """Test that yield percent must be between 0 and 100."""
        with self.assertRaises(Exception):
            self.env['mrp.bom'].create({
                'product_tmpl_id': self.product_template.id,
                'product_qty': 1.0,
                'product_uom_id': self.uom_unit.id,
                'expected_yield_percent': 150.0,
            })