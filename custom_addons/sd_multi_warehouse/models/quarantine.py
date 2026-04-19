# -*- coding: utf-8 -*-
"""
Quarantine Management Model

This model handles quarantine management with stock moves and QC workflow
for quality inspection of goods.
"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class StockQuarantine(models.Model):
    """
    Quarantine Management for quality inspection of stock.

    When goods need quality inspection, they can be moved to quarantine
    locations. This model tracks the quarantine process.
    """
    _name = 'sd.stock.quarantine'
    _description = 'Stock Quarantine Management'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'

    name = fields.Char(
        string='Reference',
        copy=False,
        readonly=True,
        index=True,
        default=lambda self: _('New'),
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        tracking=True,
    )
    lot_id = fields.Many2one(
        'stock.lot',
        string='Lot/Serial',
        tracking=True,
    )
    quantity = fields.Float(
        string='Quantity',
        required=True,
        tracking=True,
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        required=True,
    )
    source_location_id = fields.Many2one(
        'stock.location',
        string='Source Location',
        required=True,
    )
    quarantine_location_id = fields.Many2one(
        'stock.location',
        string='Quarantine Location',
        required=True,
        domain="[('quarantine_location', '=', True)]",
    )
    reason = fields.Text(
        string='Reason for Quarantine',
        required=True,
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_quarantine', 'In Quarantine'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('returned', 'Returned'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    quality_status = fields.Selection([
        ('pending', 'Pending Inspection'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
    ], string='Quality Status', default='pending', tracking=True)
    quality_inspection_date = fields.Date(
        string='Inspection Date',
    )
    quality_inspector_id = fields.Many2one(
        'res.users',
        string='Inspector',
    )
    quality_notes = fields.Text(
        string='Quality Notes',
    )
    stock_move_id = fields.Many2one(
        'stock.move',
        string='Stock Move',
        readonly=True,
    )
    return_move_id = fields.Many2one(
        'stock.move',
        string='Return Move',
        readonly=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    active = fields.Boolean(default=True)

    @api.model_create_multi
    def create(self, vals_list):
        """Create quarantine records with auto sequence."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.stock.quarantine'
                ) or _('New')
        return super().create(vals_list)

    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Set UoM from product."""
        if self.product_id:
            self.product_uom_id = self.product_id.uom_id.id

    def action_start_quarantine(self):
        """
        Start quarantine by creating stock move to quarantine location.

        Returns:
            bool: True if successful
        """
        self.ensure_one()
        if self.state != 'draft':
            raise UserError(_('Only draft quarantines can be started.'))

        # Create stock move to quarantine location
        StockMove = self.env['stock.move']
        move_vals = {
            'name': f'Quarantine: {self.product_id.name} - {self.name}',
            'product_id': self.product_id.id,
            'product_uom_qty': self.quantity,
            'product_uom': self.product_uom_id.id,
            'location_id': self.source_location_id.id,
            'location_dest_id': self.quarantine_location_id.id,
        }
        if self.lot_id:
            move_vals['move_line_ids'] = [(0, 0, {
                'product_id': self.product_id.id,
                'lot_id': self.lot_id.id,
                'qty_done': self.quantity,
                'product_uom_id': self.product_uom_id.id,
                'location_id': self.source_location_id.id,
                'location_dest_id': self.quarantine_location_id.id,
            })]

        move = StockMove.create(move_vals)
        move._action_confirm()
        move._action_done()

        self.write({
            'state': 'in_quarantine',
            'stock_move_id': move.id,
        })
        return True

    def action_approve(self):
        """
        Approve quarantine - quality passed.

        Returns:
            bool: True if successful
        """
        self.ensure_one()
        if self.state != 'in_quarantine':
            raise UserError(_('Only quarantined items can be approved.'))

        self.write({
            'state': 'approved',
            'quality_status': 'passed',
            'quality_inspection_date': fields.Date.today(),
            'quality_inspector_id': self.env.user.id,
        })
        return True

    def action_reject(self):
        """
        Reject quarantine - quality failed.

        Returns:
            bool: True if successful
        """
        self.ensure_one()
        if self.state != 'in_quarantine':
            raise UserError(_('Only quarantined items can be rejected.'))

        self.write({
            'state': 'rejected',
            'quality_status': 'failed',
            'quality_inspection_date': fields.Date.today(),
            'quality_inspector_id': self.env.user.id,
        })
        return True

    def action_return_to_stock(self):
        """
        Return approved items to stock.

        Returns:
            bool: True if successful
        """
        self.ensure_one()
        if self.state != 'approved':
            raise UserError(_('Only approved items can be returned to stock.'))

        # Find a suitable stock location
        dest_location = self.source_location_id
        if not dest_location:
            dest_location = self.env['stock.location'].search([
                ('usage', '=', 'internal'),
                ('quarantine_location', '=', False),
            ], limit=1)

        # Create return move
        StockMove = self.env['stock.move']
        move_vals = {
            'name': f'Return from Quarantine: {self.product_id.name} - {self.name}',
            'product_id': self.product_id.id,
            'product_uom_qty': self.quantity,
            'product_uom': self.product_uom_id.id,
            'location_id': self.quarantine_location_id.id,
            'location_dest_id': dest_location.id,
        }
        if self.lot_id:
            move_vals['move_line_ids'] = [(0, 0, {
                'product_id': self.product_id.id,
                'lot_id': self.lot_id.id,
                'qty_done': self.quantity,
                'product_uom_id': self.product_uom_id.id,
                'location_id': self.quarantine_location_id.id,
                'location_dest_id': dest_location.id,
            })]

        move = StockMove.create(move_vals)
        move._action_confirm()
        move._action_done()

        self.write({
            'state': 'returned',
            'return_move_id': move.id,
        })
        return True

    def action_cancel(self):
        """
        Cancel quarantine.

        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state not in ('draft', 'in_quarantine'):
                raise UserError(_(
                    'Only draft or in-quarantine records can be cancelled.'
                ))
        self.write({'state': 'cancelled'})
        return True

    def action_reset_to_draft(self):
        """
        Reset to draft state.

        Returns:
            bool: True if successful
        """
        for record in self:
            if record.state != 'cancelled':
                raise UserError(_('Only cancelled records can be reset to draft.'))
        self.write({
            'state': 'draft',
            'quality_status': 'pending',
            'quality_inspection_date': False,
            'quality_inspector_id': False,
            'quality_notes': False,
        })
        return True