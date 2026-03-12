# -*- coding: utf-8 -*-
"""
Abstract Document Line - Base class for document line items.

This abstract model provides common fields and methods for all document lines.
"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class AbstractDocumentLine(models.AbstractModel):
    """
    Abstract base class for document line items.

    Fields:
        sequence: Line ordering
        product_id: Product reference
        description: Line description
        quantity: Quantity
        uom_id: Unit of measure
        price_unit: Unit price
        discount: Discount percentage
    
    Note: Tax fields are not included in the base abstract class to avoid
    dependency on the account module. Add tax_ids in your concrete model
    if needed, inheriting from account module.
    """
    _name = 'sd.abstract.document.line'
    _description = 'Abstract Document Line'

    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Line ordering sequence',
    )
    
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        index=True,
        help='Product for this line',
    )
    
    description = fields.Text(
        string='Description',
        required=True,
        help='Line description',
    )
    
    quantity = fields.Float(
        string='Quantity',
        default=1.0,
        digits='Product Unit of Measure',
        help='Quantity for this line',
    )
    
    uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        ondelete='set null',
        help='Unit of measure for quantity',
    )
    
    price_unit = fields.Float(
        string='Unit Price',
        digits='Product Price',
        help='Price per unit',
    )
    
    discount = fields.Float(
        string='Discount (%)',
        digits=(5, 2),
        default=0.0,
        help='Discount percentage',
    )
    
    price_subtotal = fields.Float(
        string='Subtotal',
        digits='Product Price',
        compute='_compute_amount',
        store=True,
        help='Line subtotal before taxes',
    )
    
    price_total = fields.Float(
        string='Total',
        digits='Product Price',
        compute='_compute_amount',
        store=True,
        help='Line total after taxes',
    )
    
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        help='Company for this line (override to relate to document)',
    )
    
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id,
        help='Currency for this line (override to relate to document)',
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        help='If checked, the record is active',
    )

    @api.depends('quantity', 'price_unit', 'discount')
    def _compute_amount(self):
        """Compute line amounts without tax calculation."""
        for line in self:
            # Calculate base subtotal
            price = line.price_unit * (1 - (line.discount or 0.0) / 100.0)
            subtotal = price * line.quantity
            
            # Base implementation - no tax calculation
            # Override in concrete models that have tax_ids from account module
            line.price_subtotal = subtotal
            line.price_total = subtotal

    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Update line based on product selection."""
        if self.product_id:
            product = self.product_id
            self.description = product.name
            self.uom_id = product.uom_id
            self.price_unit = product.lst_price

    def _check_quantity(self):
        """
        Validate quantity.
        Override to add specific validation.
        """
        for line in self:
            if line.quantity < 0:
                raise UserError(_(
                    "Quantity cannot be negative."
                ))
        return True

    def _prepare_tax_context(self):
        """
        Prepare context for tax computation.
        Override in specific models that use account module.
        """
        self.ensure_one()
        return {}