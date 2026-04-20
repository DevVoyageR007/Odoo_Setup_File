# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class MrpBom(models.Model):
    """Enhanced Bill of Materials with versioning and cost tracking."""
    _inherit = 'mrp.bom'

    sd_bom_type = fields.Selection([
        ('standard', 'Standard'),
        ('phantom', 'Kit/Phantom'),
        ('subcontract', 'Subcontract'),
    ], string='SD BOM Type', default='standard')

    standard_cost = fields.Float(
        string='Standard Cost',
        compute='_compute_standard_cost',
        store=True,
        digits='Product Price',
    )
    labor_cost_per_unit = fields.Float(
        string='Labor Cost/Unit',
        digits='Product Price',
    )
    overhead_cost_per_unit = fields.Float(
        string='Overhead Cost/Unit',
        digits='Product Price',
    )
    total_cost_per_unit = fields.Float(
        string='Total Cost/Unit',
        compute='_compute_total_cost',
        store=True,
        digits='Product Price',
    )

    default_batch_size = fields.Float(string='Default Batch Size', default=1.0)
    min_batch_size = fields.Float(string='Minimum Batch Size', default=1.0)
    max_batch_size = fields.Float(string='Maximum Batch Size', default=10000.0)

    qc_required = fields.Boolean(string='QC Required', default=True)

    expected_yield_percent = fields.Float(string='Expected Yield %', default=100.0)
    scrap_percent = fields.Float(string='Expected Scrap %', default=0.0)

    version = fields.Integer(string='Version', default=1)
    is_active_version = fields.Boolean(string='Active Version', default=True)
    previous_version_id = fields.Many2one('mrp.bom', string='Previous Version')

    @api.depends('bom_line_ids.product_id', 'bom_line_ids.product_qty')
    def _compute_standard_cost(self):
        """Compute standard material cost from BOM lines."""
        for bom in self:
            total = sum(
                line.product_id.standard_price * line.product_qty
                for line in bom.bom_line_ids
            )
            bom.standard_cost = total / (bom.product_qty or 1.0)

    @api.depends('standard_cost', 'labor_cost_per_unit', 'overhead_cost_per_unit')
    def _compute_total_cost(self):
        """Compute total cost per unit including labor and overhead."""
        for bom in self:
            bom.total_cost_per_unit = (
                bom.standard_cost
                + bom.labor_cost_per_unit
                + bom.overhead_cost_per_unit
            )

    def action_create_new_version(self):
        """Create a new version of this BOM, deactivating the current one."""
        self.ensure_one()
        new_bom = self.copy({
            'version': self.version + 1,
            'is_active_version': True,
            'previous_version_id': self.id,
        })
        self.write({'is_active_version': False})
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.bom',
            'res_id': new_bom.id,
            'view_mode': 'form',
        }

    @api.constrains('expected_yield_percent')
    def _check_yield_percent(self):
        """Validate that expected yield is between 0 and 100%."""
        for bom in self:
            if not (0 < bom.expected_yield_percent <= 100):
                raise ValidationError(_('Expected yield must be between 0 and 100%.'))


class MrpBomLine(models.Model):
    """Enhanced BOM Line with cost tracking and alternatives."""
    _inherit = 'mrp.bom.line'

    line_cost = fields.Float(
        string='Line Cost',
        compute='_compute_line_cost',
        store=True,
        digits='Product Price',
    )
    is_alternative = fields.Boolean(string='Has Alternatives')
    alternative_product_ids = fields.Many2many(
        'product.product',
        string='Alternative Products',
    )
    scrap_percent = fields.Float(string='Scrap %', default=0.0)
    qty_with_scrap = fields.Float(
        string='Qty with Scrap',
        compute='_compute_qty_with_scrap',
        store=True,
    )

    @api.depends('product_id', 'product_qty')
    def _compute_line_cost(self):
        """Compute line cost from product standard price and quantity."""
        for line in self:
            line.line_cost = line.product_id.standard_price * line.product_qty

    @api.depends('product_qty', 'scrap_percent')
    def _compute_qty_with_scrap(self):
        """Compute quantity including expected scrap."""
        for line in self:
            line.qty_with_scrap = line.product_qty * (1 + line.scrap_percent / 100.0)