# -*- coding: utf-8 -*-

from odoo import api, fields, models


class SalesReturnLine(models.Model):
    """Sales Return Line — one per product being returned."""
    _name = 'sd.sales.return.line'
    _description = 'Sales Return Line'

    sales_return_id = fields.Many2one(
        'sd.sales.return', string='Sales Return',
        required=True, ondelete='cascade',
    )
    product_id = fields.Many2one(
        'product.product', string='Product', required=True,
    )
    sol_ids = fields.Many2many(
        'sale.order.line', string='Sale Order Lines',
        help="All SO lines for this product (system auto-finds on approval)",
    )
    qty_delivered = fields.Float(
        string='Delivered', digits='Product Unit',
    )
    qty_returned = fields.Float(
        string='Return Qty', digits='Product Unit',
        required=True, default=0.0,
    )
    qty_invoiced = fields.Float(
        string='Invoiced', digits='Product Unit',
    )
    price_unit = fields.Float(string='Unit Price')
    product_uom_id = fields.Many2one('uom.uom', string='UoM')
    lot_id = fields.Many2one(
        'stock.lot', string='Lot/Serial',
        domain="[('product_id', '=', product_id)]",
    )
    currency_id = fields.Many2one(
        'res.currency', related='sales_return_id.currency_id',
    )
    subtotal = fields.Monetary(
        string='Subtotal', compute='_compute_subtotal',
        currency_field='currency_id', store=True,
    )

    @api.depends('qty_returned', 'price_unit')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.qty_returned * line.price_unit

    _sql_constraints = [
        ('qty_returned_positive', 'CHECK(qty_returned >= 0)',
         'Return quantity must be positive.'),
    ]
