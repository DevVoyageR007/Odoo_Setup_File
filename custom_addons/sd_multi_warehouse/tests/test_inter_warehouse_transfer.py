# -*- coding: utf-8 -*-
"""
Tests for Inter-Warehouse Transfer

Tests transfer creation, workflow, and validation.
"""
from odoo.exceptions import UserError
from odoo.tests import common, tagged


@tagged('post_install', '-at_install')
class TestInterWarehouseTransfer(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Transfer = cls.env['sd.inter.warehouse.transfer']
        cls.Warehouse = cls.env['stock.warehouse']
        cls.Product = cls.env['product.product']
        cls.company = cls.env.company

        cls.warehouse_1 = cls.Warehouse.create({
            'name': 'Test WH 1',
            'code': 'TWH1',
            'allow_inter_wh_transfer': True,
        })
        cls.warehouse_2 = cls.Warehouse.create({
            'name': 'Test WH 2',
            'code': 'TWH2',
            'allow_inter_wh_transfer': True,
        })
        cls.product = cls.Product.create({
            'name': 'Test Transfer Product',
            'type': 'product',
        })

    def test_transfer_sequence_generation(self):
        """Test that transfer auto-generates sequence number."""
        transfer = self.Transfer.create({
            'source_warehouse_id': self.warehouse_1.id,
            'dest_warehouse_id': self.warehouse_2.id,
            'source_location_id': self.warehouse_1.lot_stock_id.id,
            'dest_location_id': self.warehouse_2.lot_stock_id.id,
        })
        self.assertNotEqual(transfer.name, 'New')
        self.assertTrue(transfer.name.startswith('IWT/'))

    def test_transfer_default_state(self):
        """Test that new transfer is in draft state."""
        transfer = self.Transfer.create({
            'source_warehouse_id': self.warehouse_1.id,
            'dest_warehouse_id': self.warehouse_2.id,
            'source_location_id': self.warehouse_1.lot_stock_id.id,
            'dest_location_id': self.warehouse_2.lot_stock_id.id,
        })
        self.assertEqual(transfer.state, 'draft')

    def test_transfer_confirm_no_lines(self):
        """Test that confirming without lines raises error."""
        transfer = self.Transfer.create({
            'source_warehouse_id': self.warehouse_1.id,
            'dest_warehouse_id': self.warehouse_2.id,
            'source_location_id': self.warehouse_1.lot_stock_id.id,
            'dest_location_id': self.warehouse_2.lot_stock_id.id,
        })
        with self.assertRaises(UserError):
            transfer.action_confirm()

    def test_transfer_cancel_completed(self):
        """Test that completed transfers cannot be cancelled."""
        transfer = self.Transfer.create({
            'source_warehouse_id': self.warehouse_1.id,
            'dest_warehouse_id': self.warehouse_2.id,
            'source_location_id': self.warehouse_1.lot_stock_id.id,
            'dest_location_id': self.warehouse_2.lot_stock_id.id,
        })
        transfer.write({'state': 'completed'})
        with self.assertRaises(UserError):
            transfer.action_cancel()

    def test_transfer_line_onchange_product(self):
        """Test that product onchange sets UoM."""
        transfer = self.Transfer.create({
            'source_warehouse_id': self.warehouse_1.id,
            'dest_warehouse_id': self.warehouse_2.id,
            'source_location_id': self.warehouse_1.lot_stock_id.id,
            'dest_location_id': self.warehouse_2.lot_stock_id.id,
        })
        line = self.env['sd.inter.warehouse.transfer.line'].new({
            'transfer_id': transfer.id,
            'product_id': self.product.id,
        })
        line._onchange_product_id()
        self.assertEqual(line.product_uom_id.id, self.product.uom_id.id)
