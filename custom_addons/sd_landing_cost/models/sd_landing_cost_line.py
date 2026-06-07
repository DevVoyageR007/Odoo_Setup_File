# -*- coding: utf-8 -*-
from odoo import api, fields, models


class LandingCostLine(models.Model):
    """Landing Cost Line — one per product in the shipment."""

    _name = 'sd.landing.cost.line'
    _description = 'Landing Cost Line'
    _order = 'id'

    landing_cost_id = fields.Many2one(
        'sd.landing.cost',
        string='Landing Cost',
        required=True,
        ondelete='cascade',
        index=True,
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain=[('type', '=', 'consu')],
    )
    hs_code_id = fields.Many2one(
        'sd.hs.code',
        string='HS Code',
    )
    description = fields.Char(
        string='Description',
    )
    quantity = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
    )
    uom_id = fields.Many2one(
        'uom.uom',
        string='UOM',
        required=True,
    )
    weight = fields.Float(
        string='Weight (kg)',
        default=0.0,
        help='Weight in kg for weight-based allocation',
    )
    volume = fields.Float(
        string='Volume (CBM)',
        default=0.0,
        help='Volume in cubic meters for volume-based allocation',
    )

    # ── Invoice Values ─────────────────────────────────────────────
    product_unit_cost = fields.Float(
        string='Unit Cost (Invoice)',
        digits=(12, 4),
        required=True,
    )
    invoice_currency_id = fields.Many2one(
        related='landing_cost_id.invoice_currency_id',
    )
    company_currency_id = fields.Many2one(
        related='landing_cost_id.company_currency_id',
    )
    product_value = fields.Monetary(
        string='Total Value (Invoice)',
        currency_field='invoice_currency_id',
        compute='_compute_product_value',
        store=True,
    )
    product_value_bdt = fields.Monetary(
        string='Total Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_product_value_bdt',
        store=True,
    )

    # ── Allocated Costs (in BDT) ───────────────────────────────────
    allocated_cif = fields.Monetary(
        string='Allocated CIF',
        currency_field='company_currency_id',
    )
    allocated_duty = fields.Monetary(
        string='Allocated Duty',
        currency_field='company_currency_id',
    )
    allocated_charges = fields.Monetary(
        string='Allocated Charges',
        currency_field='company_currency_id',
    )
    total_allocated = fields.Monetary(
        string='Total Allocated',
        currency_field='company_currency_id',
    )

    # ── Unit Costs (in BDT) ────────────────────────────────────────
    unit_cif_cost = fields.Float(
        string='Unit CIF Cost',
        digits=(12, 4),
    )
    unit_duty_cost = fields.Float(
        string='Unit Duty Cost',
        digits=(12, 4),
    )
    unit_charges_cost = fields.Float(
        string='Unit Charges Cost',
        digits=(12, 4),
    )
    unit_landing_cost = fields.Float(
        string='Unit Landing Cost',
        digits=(12, 4),
    )
    total_unit_cost = fields.Float(
        string='Total Unit Cost (BDT)',
        digits=(12, 4),
        help='Final per-unit cost including CIF + duties + charges',
    )

    company_id = fields.Many2one(
        related='landing_cost_id.company_id',
    )

    # ══════════════════════════════════════════════════════════════
    # Compute Methods
    # ══════════════════════════════════════════════════════════════

    @api.depends('quantity', 'product_unit_cost')
    def _compute_product_value(self):
        """Calculate total product value from quantity × unit cost."""
        for line in self:
            line.product_value = line.quantity * line.product_unit_cost

    @api.depends('product_value', 'landing_cost_id.exchange_rate')
    def _compute_product_value_bdt(self):
        """Convert product value to BDT."""
        for line in self:
            rate = line.landing_cost_id.exchange_rate or 1.0
            line.product_value_bdt = line.product_value * rate

    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Auto-fill UOM, unit cost, HS code, weight, volume from product."""
        if self.product_id:
            self.description = self.product_id.display_name
            self.uom_id = self.product_id.uom_id
            self.product_unit_cost = self.product_id.standard_price
            hs_code_val = getattr(
                self.product_id.product_tmpl_id, 'hs_code', False
            )
            if hs_code_val:
                hs_code = self.env['sd.hs.code'].search(
                    [('code', '=', hs_code_val)], limit=1
                )
                self.hs_code_id = hs_code
            self.weight = self.product_id.weight * self.quantity
            self.volume = self.product_id.volume * self.quantity

    @api.onchange('quantity')
    def _onchange_quantity(self):
        """Recalculate weight and volume when quantity changes."""
        if self.product_id:
            self.weight = (self.product_id.weight or 0.0) * self.quantity
            self.volume = (self.product_id.volume or 0.0) * self.quantity