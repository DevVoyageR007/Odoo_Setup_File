# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class MrpWorkorder(models.Model):
    """Enhanced Work Order with labor tracking and QC."""
    _inherit = 'mrp.workorder'

    planned_start = fields.Datetime(string='Planned Start')
    planned_end = fields.Datetime(string='Planned End')

    labor_hours = fields.Float(string='Labor Hours')
    labor_cost = fields.Float(
        string='Labor Cost',
        compute='_compute_labor_cost', store=True,
    )

    work_instructions = fields.Html(string='Work Instructions')
    safety_notes = fields.Text(string='Safety Notes')

    qc_check_required = fields.Boolean(string='QC Required')
    qc_passed = fields.Boolean(string='QC Passed')
    qc_notes = fields.Text(string='QC Notes')

    scrap_qty = fields.Float(string='Scrap Qty')
    scrap_reason_id = fields.Many2one(
        'sd.scrap.reason', string='Scrap Reason',
    )

    @api.depends('duration', 'workcenter_id.costs_hour')
    def _compute_labor_cost(self):
        """Compute labor cost from duration and workcenter hourly rate."""
        for workorder in self:
            hours = (workorder.duration / 60.0) if workorder.duration else 0.0
            rate = workorder.workcenter_id.costs_hour or 0.0
            workorder.labor_cost = hours * rate

    def record_production_with_qc(self):
        """Record production after verifying QC check passed."""
        self.ensure_one()
        if self.qc_check_required and not self.qc_passed:
            raise UserError(_('QC check must pass before recording production.'))
        return self.record_production()