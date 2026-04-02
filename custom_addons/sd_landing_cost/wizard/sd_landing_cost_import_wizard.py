# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LandingCostImportWizard(models.TransientModel):
    """Wizard to import products from LC purchase order into landing cost."""

    _name = 'sd.landing.cost.import.wizard'
    _description = 'Import Products from Purchase Order'

    landing_cost_id = fields.Many2one(
        'sd.landing.cost',
        string='Landing Cost',
        required=True,
    )
    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
        domain="[('id', 'in', available_po_ids)]",
    )
    available_po_ids = fields.Many2many(
        'purchase.order',
        compute='_compute_available_po_ids',
    )
    line_ids = fields.One2many(
        'sd.landing.cost.import.wizard.line',
        'wizard_id',
        string='Products to Import',
    )

    @api.depends('landing_cost_id')
    def _compute_available_po_ids(self):
        """Find purchase orders linked to the LC."""
        for rec in self:
            lc = rec.landing_cost_id
            if lc and lc.lc_id and lc.lc_id.purchase_order_id:
                rec.available_po_ids = lc.lc_id.purchase_order_id
            else:
                rec.available_po_ids = False

    @api.onchange('purchase_order_id')
    def _onchange_purchase_order_id(self):
        """Load lines from selected purchase order."""
        self.line_ids = [(5,)]
        if self.purchase_order_id:
            lines = []
            for po_line in self.purchase_order_id.order_line:
                lines.append((0, 0, {
                    'product_id': po_line.product_id.id,
                    'description': po_line.name,
                    'quantity': po_line.product_qty,
                    'uom_id': po_line.product_uom.id,
                    'product_unit_cost': po_line.price_unit,
                    'selected': True,
                }))
            self.line_ids = lines

    def action_import(self):
        """Import selected lines into the landing cost sheet."""
        self.ensure_one()
        selected = self.line_ids.filtered(lambda l: l.selected)
        if not selected:
            raise UserError(_('Please select at least one product to import.'))

        vals_list = []
        for line in selected:
            vals_list.append({
                'product_id': line.product_id.id,
                'description': line.description,
                'quantity': line.quantity,
                'uom_id': line.uom_id.id,
                'product_unit_cost': line.product_unit_cost,
                'hs_code_id': line.hs_code_id.id if line.hs_code_id else False,
                'weight': line.weight,
                'volume': line.volume,
            })

        self.landing_cost_id.line_ids = [(0, 0, v) for v in vals_list]
        return {'type': 'ir.actions.act_window_close'}


class LandingCostImportWizardLine(models.TransientModel):
    """Wizard line for product import selection."""

    _name = 'sd.landing.cost.import.wizard.line'
    _description = 'Import Wizard Line'

    wizard_id = fields.Many2one(
        'sd.landing.cost.import.wizard',
        required=True,
        ondelete='cascade',
    )
    selected = fields.Boolean(
        string='Import',
        default=True,
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
    )
    description = fields.Char(
        string='Description',
    )
    quantity = fields.Float(
        string='Quantity',
    )
    uom_id = fields.Many2one(
        'uom.uom',
        string='UOM',
    )
    product_unit_cost = fields.Float(
        string='Unit Cost',
        digits=(12, 4),
    )
    hs_code_id = fields.Many2one(
        'sd.hs.code',
        string='HS Code',
    )
    weight = fields.Float(
        string='Weight (kg)',
    )
    volume = fields.Float(
        string='Volume (CBM)',
    )