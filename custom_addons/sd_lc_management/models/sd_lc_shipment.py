# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LcShipment(models.Model):
    """Tracks shipments under a Letter of Credit."""

    _name = 'sd.lc.shipment'
    _description = 'LC Shipment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Shipment Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    lc_master_id = fields.Many2one(
        'sd.lc.master',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        tracking=True,
    )
    shipment_date = fields.Date(
        string='Shipment Date',
        default=fields.Date.context_today,
        required=True,
        tracking=True,
    )
    eta_date = fields.Date(
        string='ETA',
        tracking=True,
        help='Estimated date of arrival at destination port',
    )
    actual_arrival_date = fields.Date(
        string='Actual Arrival Date',
    )

    # ── Vessel & Transport ─────────────────────────────────────────
    vessel_name = fields.Char(
        string='Vessel/Voyage',
        tracking=True,
    )
    bl_number = fields.Char(
        string='B/L Number',
        tracking=True,
        help='Bill of Lading number',
    )
    bl_date = fields.Date(
        string='B/L Date',
    )
    container_numbers = fields.Char(
        string='Container Numbers',
        help='Comma-separated container numbers',
    )
    shipping_line = fields.Char(
        string='Shipping Line',
    )
    awb_number = fields.Char(
        string='AWB Number',
        help='Air Waybill number (for air shipments)',
    )

    # ── Ports ──────────────────────────────────────────────────────
    loading_port_id = fields.Many2one(
        'sd.lc.port',
        string='Port of Loading',
        domain=[('is_loading', '=', True)],
    )
    discharge_port_id = fields.Many2one(
        'sd.lc.port',
        string='Port of Discharge',
        domain=[('is_discharge', '=', True)],
    )

    # ── Shipment Details ───────────────────────────────────────────
    shipment_type = fields.Selection(
        [
            ('fcl', 'FCL'),
            ('lcl', 'LCL'),
            ('air', 'Air'),
            ('land', 'Land'),
        ],
        string='Shipment Type',
        default='fcl',
    )
    number_of_containers = fields.Integer(
        string='No. of Containers',
    )
    gross_weight = fields.Float(
        string='Gross Weight (kg)',
    )
    net_weight = fields.Float(
        string='Net Weight (kg)',
    )
    volume = fields.Float(
        string='Volume (CBM)',
    )
    marks_and_numbers = fields.Char(
        string='Marks & Numbers',
    )
    goods_description = fields.Text(
        string='Goods Description',
    )

    # ── Financial ──────────────────────────────────────────────────
    shipment_value = fields.Monetary(
        string='Shipment Value',
        currency_field='currency_id',
        help='Value of goods in this shipment',
    )
    freight_amount = fields.Monetary(
        string='Freight Amount',
        currency_field='currency_id',
    )
    insurance_amount = fields.Monetary(
        string='Insurance Amount',
        currency_field='currency_id',
    )

    # ── Integration ────────────────────────────────────────────────
    picking_id = fields.Many2one(
        'stock.picking',
        string='Stock Picking',
    )
    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
    )

    # ── State ──────────────────────────────────────────────────────
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('shipped', 'Shipped'),
            ('in_transit', 'In Transit'),
            ('arrived', 'Arrived'),
            ('cleared', 'Cleared'),
            ('delivered', 'Delivered'),
        ],
        string='Status',
        default='draft',
        tracking=True,
    )

    currency_id = fields.Many2one(
        related='lc_master_id.currency_id',
    )
    company_id = fields.Many2one(
        related='lc_master_id.company_id',
    )
    notes = fields.Html(
        string='Notes',
    )

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-assign sequence number."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.lc.shipment'
                ) or _('New')
        return super().create(vals_list)

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_mark_shipped(self):
        """Mark shipment as dispatched."""
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('Only draft shipments can be marked shipped.'))
            rec.state = 'shipped'

    def action_mark_in_transit(self):
        """Mark shipment as in transit."""
        for rec in self:
            if rec.state != 'shipped':
                raise UserError(_('Only shipped items can be marked in transit.'))
            rec.state = 'in_transit'

    def action_mark_arrived(self):
        """Mark shipment as arrived at port."""
        for rec in self:
            if rec.state != 'in_transit':
                raise UserError(_('Only in-transit items can be marked arrived.'))
            rec.state = 'arrived'

    def action_mark_cleared(self):
        """Mark shipment as customs cleared."""
        for rec in self:
            if rec.state != 'arrived':
                raise UserError(_('Only arrived items can be cleared.'))
            rec.state = 'cleared'

    def action_mark_delivered(self):
        """Mark shipment as delivered."""
        for rec in self:
            if rec.state != 'cleared':
                raise UserError(_('Only cleared items can be delivered.'))
            rec.state = 'delivered'