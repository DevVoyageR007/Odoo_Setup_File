# -*- coding: utf-8 -*-

from odoo import api, fields, models


class MrpProduction(models.Model):
    """Enhanced Manufacturing Order with cost tracking and QC."""
    _inherit = 'mrp.production'

    sd_production_type = fields.Selection([
        ('standard', 'Standard Production'),
        ('batch', 'Batch Production'),
        ('rework', 'Rework'),
        ('sample', 'Sample/Trial'),
    ], string='Production Type', default='standard')

    batch_number = fields.Char(
        string='Batch Number', readonly=True, copy=False,
    )
    lot_producing_id = fields.Many2one('stock.lot', string='Lot/Batch')

    production_cost_ids = fields.One2many(
        'sd.production.cost', 'production_id', string='Production Costs',
    )
    total_material_cost = fields.Float(
        string='Total Material Cost',
        compute='_compute_costs', store=True, digits='Product Price',
    )
    total_labor_cost = fields.Float(
        string='Total Labor Cost',
        compute='_compute_costs', store=True, digits='Product Price',
    )
    total_overhead_cost = fields.Float(
        string='Total Overhead Cost',
        compute='_compute_costs', store=True, digits='Product Price',
    )
    total_production_cost = fields.Float(
        string='Total Production Cost',
        compute='_compute_costs', store=True, digits='Product Price',
    )
    unit_cost = fields.Float(
        string='Unit Cost',
        compute='_compute_costs', store=True, digits='Product Price',
    )

    standard_cost = fields.Float(
        string='Standard Cost',
        related='bom_id.total_cost_per_unit',
    )
    cost_variance = fields.Float(
        string='Cost Variance',
        compute='_compute_variance', store=True,
    )
    cost_variance_percent = fields.Float(
        string='Variance %',
        compute='_compute_variance', store=True,
    )

    qc_status = fields.Selection([
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
    ], string='QC Status', default='pending')
    qc_check_ids = fields.One2many(
        'sd.production.qc.check', 'production_id', string='QC Checks',
    )

    expected_qty = fields.Float(
        string='Expected Qty', compute='_compute_expected_qty',
    )
    actual_yield_percent = fields.Float(
        string='Actual Yield %', compute='_compute_actual_yield', store=True,
    )
    scrap_qty = fields.Float(string='Scrap Qty')
    scrap_reason = fields.Text(string='Scrap Reason')

    actual_start_date = fields.Datetime(string='Actual Start')
    actual_end_date = fields.Datetime(string='Actual End')
    production_duration = fields.Float(
        string='Duration (hours)', compute='_compute_duration',
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Assign batch number on creation."""
        for vals in vals_list:
            if not vals.get('batch_number'):
                vals['batch_number'] = self.env['ir.sequence'].next_by_code(
                    'sd.mrp.production.batch'
                ) or 'New'
        return super().create(vals_list)

    @api.depends('production_cost_ids', 'production_cost_ids.amount')
    def _compute_costs(self):
        """Compute production costs by type from cost lines."""
        for production in self:
            costs = production.production_cost_ids
            production.total_material_cost = sum(
                costs.filtered(lambda c: c.cost_type == 'material').mapped('amount')
            )
            production.total_labor_cost = sum(
                costs.filtered(lambda c: c.cost_type == 'labor').mapped('amount')
            )
            production.total_overhead_cost = sum(
                costs.filtered(lambda c: c.cost_type == 'overhead').mapped('amount')
            )
            production.total_production_cost = (
                production.total_material_cost
                + production.total_labor_cost
                + production.total_overhead_cost
            )
            if production.qty_produced:
                production.unit_cost = (
                    production.total_production_cost / production.qty_produced
                )
            else:
                production.unit_cost = 0.0

    @api.depends('unit_cost', 'standard_cost')
    def _compute_variance(self):
        """Compute cost variance against standard cost."""
        for production in self:
            production.cost_variance = (
                production.unit_cost - (production.standard_cost or 0.0)
            )
            if production.standard_cost:
                production.cost_variance_percent = (
                    production.cost_variance / production.standard_cost
                ) * 100.0
            else:
                production.cost_variance_percent = 0.0

    @api.depends('product_qty', 'bom_id.expected_yield_percent')
    def _compute_expected_qty(self):
        """Compute expected quantity based on BOM yield percentage."""
        for production in self:
            yield_pct = production.bom_id.expected_yield_percent or 100.0
            production.expected_qty = production.product_qty * (yield_pct / 100.0)

    @api.depends('qty_produced', 'expected_qty')
    def _compute_actual_yield(self):
        """Compute actual yield percentage."""
        for production in self:
            if production.expected_qty:
                production.actual_yield_percent = (
                    production.qty_produced / production.expected_qty
                ) * 100.0
            else:
                production.actual_yield_percent = 0.0

    @api.depends('actual_start_date', 'actual_end_date')
    def _compute_duration(self):
        """Compute production duration in hours."""
        for production in self:
            if production.actual_start_date and production.actual_end_date:
                delta = production.actual_end_date - production.actual_start_date
                production.production_duration = delta.total_seconds() / 3600.0
            else:
                production.production_duration = 0.0

    def button_mark_done(self):
        """Override to add cost calculation and end date tracking."""
        res = super().button_mark_done()
        for production in self:
            production._calculate_production_costs()
            production.actual_end_date = fields.Datetime.now()
        return res

    def _calculate_production_costs(self):
        """Calculate and record production costs from materials, labor, and overhead."""
        self.ensure_one()
        ProductionCost = self.env['sd.production.cost']

        self.production_cost_ids.unlink()

        # Material costs from consumed components
        for move in self.move_raw_ids.filtered(lambda m: m.state == 'done'):
            ProductionCost.create({
                'production_id': self.id,
                'cost_type': 'material',
                'description': f"Raw Material: {move.product_id.name}",
                'quantity': move.quantity,
                'unit_cost': move.product_id.standard_price,
                'amount': move.quantity * move.product_id.standard_price,
                'move_id': move.id,
            })

        # Labor costs from work orders
        for workorder in self.workorder_ids:
            if workorder.duration:
                labor_rate = workorder.workcenter_id.costs_hour or 0.0
                ProductionCost.create({
                    'production_id': self.id,
                    'cost_type': 'labor',
                    'description': f"Labor: {workorder.name}",
                    'quantity': workorder.duration / 60.0,
                    'unit_cost': labor_rate,
                    'amount': (workorder.duration / 60.0) * labor_rate,
                    'workorder_id': workorder.id,
                })

        # Overhead costs from BOM
        if self.bom_id.overhead_cost_per_unit:
            ProductionCost.create({
                'production_id': self.id,
                'cost_type': 'overhead',
                'description': 'Manufacturing Overhead',
                'quantity': self.qty_produced,
                'unit_cost': self.bom_id.overhead_cost_per_unit,
                'amount': self.qty_produced * self.bom_id.overhead_cost_per_unit,
            })