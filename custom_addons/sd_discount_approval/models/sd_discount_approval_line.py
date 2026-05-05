# -*- coding: utf-8 -*-
from odoo import api, fields, models


class DiscountApprovalLine(models.Model):
    """Per-line discount detail within a discount approval."""

    _name = 'sd.discount.approval.line'
    _description = 'Discount Approval Line'

    approval_id = fields.Many2one(
        'sd.discount.approval',
        string='Approval',
        required=True,
        ondelete='cascade',
    )
    currency_id = fields.Many2one(
        'res.currency',
        related='approval_id.currency_id',
    )
    sale_order_line_id = fields.Many2one(
        'sale.order.line',
        string='Order Line',
        required=True,
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        related='sale_order_line_id.product_id',
        store=True,
    )
    original_discount = fields.Float(
        string='Original Discount (%)',
        digits='Discount',
        readonly=True,
    )
    requested_discount = fields.Float(
        string='Requested Discount (%)',
        digits='Discount',
        required=True,
        readonly=True,
    )
    price_unit = fields.Float(
        string='Unit Price',
        related='sale_order_line_id.price_unit',
        readonly=True,
    )
    quantity = fields.Float(
        string='Quantity',
        related='sale_order_line_id.product_uom_qty',
        readonly=True,
    )
    amount_before_discount = fields.Monetary(
        string='Before Discount',
        compute='_compute_amounts',
        currency_field='currency_id',
    )
    amount_after_discount = fields.Monetary(
        string='After Discount',
        compute='_compute_amounts',
        currency_field='currency_id',
    )
    discount_amount = fields.Monetary(
        string='Discount Amount',
        compute='_compute_amounts',
        currency_field='currency_id',
    )

    @api.depends(
        'price_unit', 'quantity',
        'original_discount', 'requested_discount',
    )
    def _compute_amounts(self):
        for line in self:
            subtotal = line.price_unit * line.quantity
            line.amount_before_discount = subtotal * (
                1 - line.original_discount / 100.0
            )
            line.amount_after_discount = subtotal * (
                1 - line.requested_discount / 100.0
            )
            line.discount_amount = (
                line.amount_before_discount - line.amount_after_discount
            )
