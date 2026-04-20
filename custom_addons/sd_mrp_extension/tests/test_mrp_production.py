# -*- coding: utf-8 -*-

from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestMrpProduction(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.uom_unit = cls.env.ref('uom.product_uom_unit')
        cls.product = cls.env['product.product'].create({
            'name': 'Test Product',
            'type': 'product',
        })
        cls.bom = cls.env['mrp.bom'].create({
            'product_tmpl_id': cls.product.product_tmpl_id.id,
            'product_qty': 1.0,
            'product_uom_id': cls.uom_unit.id,
            'labor_cost_per_unit': 10.0,
            'overhead_cost_per_unit': 5.0,
        })

    def test_production_batch_number(self):
        """Test that batch number is assigned on creation."""
        mo = self.env['mrp.production'].create({
            'product_id': self.product.id,
            'product_qty': 10.0,
            'product_uom_id': self.uom_unit.id,
            'bom_id': self.bom.id,
        })
        self.assertTrue(mo.batch_number, "Batch number should be auto-assigned")

    def test_production_type_default(self):
        """Test default production type is standard."""
        mo = self.env['mrp.production'].create({
            'product_id': self.product.id,
            'product_qty': 5.0,
            'product_uom_id': self.uom_unit.id,
            'bom_id': self.bom.id,
        })
        self.assertEqual(mo.sd_production_type, 'standard')

    def test_qc_status_default(self):
        """Test default QC status is pending."""
        mo = self.env['mrp.production'].create({
            'product_id': self.product.id,
            'product_qty': 5.0,
            'product_uom_id': self.uom_unit.id,
            'bom_id': self.bom.id,
        })
        self.assertEqual(mo.qc_status, 'pending')