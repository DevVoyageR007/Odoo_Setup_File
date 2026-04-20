# -*- coding: utf-8 -*-

from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestProductionQC(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.uom_unit = cls.env.ref('uom.product_uom_unit')
        cls.product = cls.env['product.product'].create({
            'name': 'Test QC Product',
            'type': 'product',
        })
        cls.bom = cls.env['mrp.bom'].create({
            'product_tmpl_id': cls.product.product_tmpl_id.id,
            'product_qty': 1.0,
            'product_uom_id': cls.uom_unit.id,
        })
        cls.production = cls.env['mrp.production'].create({
            'product_id': cls.product.id,
            'product_qty': 10.0,
            'product_uom_id': cls.uom_unit.id,
            'bom_id': cls.bom.id,
        })

    def test_qc_check_pass(self):
        """Test QC check pass action."""
        qc = self.env['sd.production.qc.check'].create({
            'production_id': self.production.id,
            'name': 'Visual Inspection',
            'check_type': 'visual',
            'target_value': 100.0,
        })
        qc.action_pass()
        self.assertEqual(qc.result, 'pass')
        self.assertTrue(qc.check_date)

    def test_qc_check_fail(self):
        """Test QC check fail action."""
        qc = self.env['sd.production.qc.check'].create({
            'production_id': self.production.id,
            'name': 'Weight Check',
            'check_type': 'weight',
            'target_value': 500.0,
        })
        qc.action_fail()
        self.assertEqual(qc.result, 'fail')

    def test_qc_status_all_pass(self):
        """Test production QC status updates to passed when all checks pass."""
        qc1 = self.env['sd.production.qc.check'].create({
            'production_id': self.production.id,
            'name': 'Check 1',
            'check_type': 'visual',
        })
        qc2 = self.env['sd.production.qc.check'].create({
            'production_id': self.production.id,
            'name': 'Check 2',
            'check_type': 'measurement',
        })
        qc1.action_pass()
        qc2.action_pass()
        self.assertEqual(self.production.qc_status, 'passed')

    def test_qc_status_any_fail(self):
        """Test production QC status updates to failed when any check fails."""
        qc1 = self.env['sd.production.qc.check'].create({
            'production_id': self.production.id,
            'name': 'Check 1',
            'check_type': 'visual',
        })
        qc2 = self.env['sd.production.qc.check'].create({
            'production_id': self.production.id,
            'name': 'Check 2',
            'check_type': 'chemical',
        })
        qc1.action_pass()
        qc2.action_fail()
        self.assertEqual(self.production.qc_status, 'failed')

    def test_scrap_reason_creation(self):
        """Test scrap reason master creation."""
        reason = self.env['sd.scrap.reason'].create({
            'name': 'Material Defect',
            'code': 'MAT-DEF',
            'description': 'Defective raw material',
        })
        self.assertTrue(reason.active)
        self.assertEqual(reason.code, 'MAT-DEF')