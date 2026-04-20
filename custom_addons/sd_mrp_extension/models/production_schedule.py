# -*- coding: utf-8 -*-

from odoo import api, fields, models


class ProductionSchedule(models.Model):
    """Production Schedule with work center capacity planning."""
    _name = 'sd.production.schedule'
    _description = 'Production Schedule'
    _order = 'scheduled_date'

    name = fields.Char(string='Reference', required=True, default='New')
    scheduled_date = fields.Date(string='Scheduled Date', required=True)
    workcenter_id = fields.Many2one(
        'mrp.workcenter', string='Work Center', required=True,
    )
    shift = fields.Selection([
        ('day', 'Day Shift'),
        ('evening', 'Evening Shift'),
        ('night', 'Night Shift'),
    ], string='Shift', default='day')

    available_hours = fields.Float(string='Available Hours', default=8.0)
    scheduled_hours = fields.Float(
        string='Scheduled Hours', compute='_compute_scheduled_hours',
    )
    utilization_percent = fields.Float(
        string='Utilization %', compute='_compute_scheduled_hours',
    )

    line_ids = fields.One2many(
        'sd.production.schedule.line', 'schedule_id', string='Schedule Lines',
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
    ], default='draft')

    @api.depends('line_ids.planned_hours', 'available_hours')
    def _compute_scheduled_hours(self):
        """Compute scheduled hours and utilization percentage."""
        for schedule in self:
            schedule.scheduled_hours = sum(schedule.line_ids.mapped('planned_hours'))
            if schedule.available_hours:
                schedule.utilization_percent = (
                    schedule.scheduled_hours / schedule.available_hours
                ) * 100.0
            else:
                schedule.utilization_percent = 0.0


class ProductionScheduleLine(models.Model):
    """Production Schedule Line with priority ordering."""
    _name = 'sd.production.schedule.line'
    _description = 'Production Schedule Line'
    _order = 'sequence'

    schedule_id = fields.Many2one(
        'sd.production.schedule', string='Schedule',
        required=True, ondelete='cascade',
    )
    sequence = fields.Integer(string='Sequence', default=10)
    production_id = fields.Many2one(
        'mrp.production', string='Manufacturing Order', required=True,
    )
    product_id = fields.Many2one(
        related='production_id.product_id', string='Product',
    )
    product_qty = fields.Float(
        related='production_id.product_qty', string='Quantity',
    )
    planned_hours = fields.Float(string='Planned Hours')
    start_time = fields.Float(string='Start Time')
    end_time = fields.Float(string='End Time')
    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Low'),
        ('2', 'High'),
        ('3', 'Urgent'),
    ], string='Priority', default='0')