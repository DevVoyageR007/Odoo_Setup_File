# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ChangeRequestLine(models.Model):
    """Track old → new value changes per source line."""

    _name = 'sd.change.request.line'
    _description = 'Change Request Line'
    _order = 'sequence, id'

    change_request_id = fields.Many2one(
        'sd.change.request',
        string='Change Request',
        required=True,
        ondelete='cascade',
    )
    source_line_model = fields.Selection([
        ('sale_order_line', 'Sale Order Line'),
        ('invoice_line', 'Invoice Line'),
    ], string='Source Line Type')
    sale_order_line_id = fields.Many2one(
        'sale.order.line',
        string='Sale Order Line',
    )
    invoice_line_id = fields.Many2one(
        'account.move.line',
        string='Invoice Line',
        domain=[('display_type', '=', 'product')],
    )
    sequence = fields.Integer(string='Sequence', default=10)

    # Display product (from source line)
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        compute='_compute_product_id',
        store=True,
    )

    # ── Old values (auto-populated from source, readonly) ──────────
    old_product_id = fields.Many2one(
        'product.product', string='Old Product',
    )
    old_name = fields.Char('Old Description')
    old_quantity = fields.Float('Old Qty', digits='Product Unit of Measure')
    old_price_unit = fields.Float('Old Price', digits='Product Price')
    old_discount = fields.Float('Old Disc %', digits='Discount')
    old_tax_ids = fields.Many2many(
        'account.tax', 'sd_cr_line_old_tax_rel',
        string='Old Taxes',
    )

    # ── New values (editable, defaults to old) ─────────────────────
    new_product_id = fields.Many2one(
        'product.product', string='New Product',
    )
    new_name = fields.Char('New Description')
    new_quantity = fields.Float('New Qty', digits='Product Unit of Measure')
    new_price_unit = fields.Float('New Price', digits='Product Price')
    new_discount = fields.Float('New Disc %', digits='Discount')
    new_tax_ids = fields.Many2many(
        'account.tax', 'sd_cr_line_new_tax_rel',
        string='New Taxes',
    )

    parent_state = fields.Selection(
        related='change_request_id.state',
        string='Parent State',
    )
    has_changes = fields.Boolean(
        'Changed', compute='_compute_has_changes',
    )

    # ── Computed ───────────────────────────────────────────────────

    @api.depends('sale_order_line_id', 'invoice_line_id')
    def _compute_product_id(self):
        for rec in self:
            if rec.sale_order_line_id:
                rec.product_id = rec.sale_order_line_id.product_id
            elif rec.invoice_line_id:
                rec.product_id = rec.invoice_line_id.product_id
            else:
                rec.product_id = False

    @api.depends(
        'old_product_id', 'new_product_id',
        'old_name', 'new_name',
        'old_quantity', 'new_quantity',
        'old_price_unit', 'new_price_unit',
        'old_discount', 'new_discount',
        'old_tax_ids', 'new_tax_ids',
    )
    def _compute_has_changes(self):
        for rec in self:
            changed = (
                rec.old_product_id != rec.new_product_id
                or (rec.old_name or '') != (rec.new_name or '')
                or rec.old_quantity != rec.new_quantity
                or rec.old_price_unit != rec.new_price_unit
                or rec.old_discount != rec.new_discount
            )
            if not changed:
                old = set(rec.old_tax_ids.ids)
                new = set(rec.new_tax_ids.ids)
                changed = old != new
            rec.has_changes = changed
