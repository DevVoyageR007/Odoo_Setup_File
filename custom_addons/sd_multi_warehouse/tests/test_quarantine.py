# -*- coding: utf-8 -*-
"""
Tests for Quarantine Management

Tests quarantine workflow: draft -> in_quarantine -> approved/rejected -> returned.
"""
from odoo.exceptions import UserError
from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestQuarantine(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Quarantine = cls.env['sd.stock.quarantine']
        cls.Product = cls.env['product.product']
        cls.Location = cls.env['stock.location']
        cls.company = cls.env.company

        cls.product = cls.Product.create({
            'name': 'Test Quarantine Product',
            'type': 'product',
        })
        cls.source_location = cls.env.ref('stock.stock_location_stock')
        cls.quarantine_location = cls.Location.create({
            'name': 'Test Quarantine Zone',
            'usage': 'internal',
            'quarantine_location': True,
            'company_id': cls.company.id,
        })

    def test_quarantine_sequence(self):
        """Test quarantine auto-generates sequence."""
        quarantine = self.Quarantine.create({
            'product_id': self.product.id,
            'quantity': 10,
            'product_uom_id': self.product.uom_id.id,
            'source_location_id': self.source_location.id,
            'quarantine_location_id': self.quarantine_location.id,
            'reason': 'Quality inspection required',
        })
        self.assertNotEqual(quarantine.name, 'New')
        self.assertTrue(quarantine.name.startswith('QTN/'))

    def test_quarantine_default_state(self):
        """Test quarantine defaults to draft."""
        quarantine = self.Quarantine.create({
            'product_id': self.product.id,
            'quantity': 10,
            'product_uom_id': self.product.uom_id.id,
            'source_location_id': self.source_location.id,
            'quarantine_location_id': self.quarantine_location.id,
            'reason': 'Quality inspection required',
        })
        self.assertEqual(quarantine.state, 'draft')
        self.assertEqual(quarantine.quality_status, 'pending')

    def test_quarantine_approve_sets_quality(self):
        """Test approve sets quality to passed."""
        quarantine = self.Quarantine.create({
            'product_id': self.product.id,
            'quantity': 10,
            'product_uom_id': self.product.uom_id.id,
            'source_location_id': self.source_location.id,
            'quarantine_location_id': self.quarantine_location.id,
            'reason': 'Test',
        })
        quarantine.write({'state': 'in_quarantine'})
        quarantine.action_approve()
        self.assertEqual(quarantine.state, 'approved')
        self.assertEqual(quarantine.quality_status, 'passed')
        self.assertEqual(quarantine.quality_inspector_id, self.env.user)
        self.assertTrue(quarantine.quality_inspection_date)

    def test_quarantine_reject_sets_quality(self):
        """Test reject sets quality to failed."""
        quarantine = self.Quarantine.create({
            'product_id': self.product.id,
            'quantity': 10,
            'product_uom_id': self.product.uom_id.id,
            'source_location_id': self.source_location.id,
            'quarantine_location_id': self.quarantine_location.id,
            'reason': 'Test',
        })
        quarantine.write({'state': 'in_quarantine'})
        quarantine.action_reject()
        self.assertEqual(quarantine.state, 'rejected')
        self.assertEqual(quarantine.quality_status, 'failed')

    def test_quarantine_cancel_wrong_state(self):
        """Test cannot cancel from non-draft/non-quarantine."""
        quarantine = self.Quarantine.create({
            'product_id': self.product.id,
            'quantity': 10,
            'product_uom_id': self.product.uom_id.id,
            'source_location_id': self.source_location.id,
            'quarantine_location_id': self.quarantine_location.id,
            'reason': 'Test',
        })
        quarantine.write({'state': 'approved'})
        with self.assertRaises(UserError):
            quarantine.action_cancel()

    def test_quarantine_reset_to_draft(self):
        """Test reset to draft from cancelled."""
        quarantine = self.Quarantine.create({
            'product_id': self.product.id,
            'quantity': 10,
            'product_uom_id': self.product.uom_id.id,
            'source_location_id': self.source_location.id,
            'quarantine_location_id': self.quarantine_location.id,
            'reason': 'Test',
        })
        quarantine.write({'state': 'cancelled'})
        quarantine.action_reset_to_draft()
        self.assertEqual(quarantine.state, 'draft')
        self.assertEqual(quarantine.quality_status, 'pending')
