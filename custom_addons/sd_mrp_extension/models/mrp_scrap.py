# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class StockScrap(models.Model):
    """Enhanced Scrap with production tracking and rework capability."""
    _inherit = 'stock.scrap'

    production_id = fields.Many2one('mrp.production', string='Manufacturing Order')
    workorder_id = fields.Many2one('mrp.workorder', string='Work Order')
    scrap_reason_id = fields.Many2one('sd.scrap.reason', string='Scrap Reason')

    scrap_cost = fields.Float(
        string='Scrap Cost',
        compute='_compute_scrap_cost', store=True,
    )

    is_reworkable = fields.Boolean(string='Can be Reworked')
    rework_production_id = fields.Many2one(
        'mrp.production', string='Rework MO',
    )

    @api.depends('scrap_qty', 'product_id.standard_price')
    def _compute_scrap_cost(self):
        """Compute scrap cost from quantity and product standard price."""
        for scrap in self:
            scrap.scrap_cost = scrap.scrap_qty * scrap.product_id.standard_price

    def action_create_rework_mo(self):
        """Create a rework manufacturing order from this scrap."""
        self.ensure_one()
        if not self.is_reworkable:
            raise UserError(_('This scrap cannot be reworked.'))

        rework_bom = self.env['mrp.bom'].search([
            ('product_tmpl_id', '=', self.product_id.product_tmpl_id.id),
            ('sd_bom_type', '=', 'standard'),
        ], limit=1)

        if not rework_bom:
            raise UserError(_('No rework BOM found for this product.'))

        mo = self.env['mrp.production'].create({
            'product_id': self.product_id.id,
            'product_qty': self.scrap_qty,
            'bom_id': rework_bom.id,
            'sd_production_type': 'rework',
            'origin': f'Rework: {self.name}',
        })

        self.rework_production_id = mo.id

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.production',
            'res_id': mo.id,
            'view_mode': 'form',
        }