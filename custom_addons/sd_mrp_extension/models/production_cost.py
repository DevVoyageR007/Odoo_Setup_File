# -*- coding: utf-8 -*-

from odoo import fields, models


class ProductionCost(models.Model):
    """Production Cost Tracking for material, labor, and overhead."""
    _name = 'sd.production.cost'
    _description = 'Production Cost'

    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        required=True,
        ondelete='cascade',
    )
    cost_type = fields.Selection([
        ('material', 'Material'),
        ('labor', 'Labor'),
        ('overhead', 'Overhead'),
        ('other', 'Other'),
    ], string='Cost Type', required=True)
    description = fields.Char(string='Description')
    quantity = fields.Float(string='Quantity')
    uom_id = fields.Many2one('uom.uom', string='UOM')
    unit_cost = fields.Float(string='Unit Cost', digits='Product Price')
    amount = fields.Float(string='Amount', digits='Product Price')
    currency_id = fields.Many2one(
        'res.currency',
        related='production_id.company_id.currency_id',
    )
    move_id = fields.Many2one('stock.move', string='Stock Move')
    workorder_id = fields.Many2one('mrp.workorder', string='Work Order')