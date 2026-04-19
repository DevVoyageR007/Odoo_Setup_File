# -*- coding: utf-8 -*-
"""
Inter-Warehouse Transfer Model

This model handles transfers between warehouses with tracking and workflow.
"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class InterWarehouseTransfer(models.Model):
    """
    Inter-Warehouse Transfer for moving stock between warehouses.

    This model provides a streamlined interface for creating and tracking
    transfers between different warehouses.
    """
    _name = 'sd.inter.warehouse.transfer'
    _description = 'Inter-Warehouse Transfer'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'

    name = fields.Char(
        string='Reference',
        copy=False,
        readonly=True,
        index=True,
        default=lambda self: _('New'),
    )
    source_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Source Warehouse',
        required=True,
        tracking=True,
        domain="[('allow_inter_wh_transfer', '=', True)]",
    )
    dest_warehouse_id = fields.Many2one(
        'stock.warehouse',
        string='Destination Warehouse',
        required=True,
        tracking=True,
        domain="[('allow_inter_wh_transfer', '=', True), ('id', '!=', source_warehouse_id)]",
    )
    source_location_id = fields.Many2one(
        'stock.location',
        string='Source Location',
        required=True,
        domain="[('warehouse_id', '=', source_warehouse_id), ('usage', '=', 'internal')]",
    )
    dest_location_id = fields.Many2one(
        'stock.location',
        string='Destination Location',
        required=True,
        domain="[('warehouse_id', '=', dest_warehouse_id), ('usage', '=', 'internal')]",
    )
    scheduled_date = fields.Date(
        string='Scheduled Date',
        default=fields.Date.today,
        tracking=True,
    )
    transfer_date = fields.Date(
        string='Transfer Date',
        readonly=True,
        tracking=True,
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_transit', 'In Transit'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    transfer_line_ids = fields.One2many(
        'sd.inter.warehouse.transfer.line',
        'transfer_id',
        string='Transfer Lines',
    )
    picking_ids = fields.One2many(
        'stock.picking',
        compute='_compute_picking_ids',
        string='Pickings',
    )
    picking_count = fields.Integer(
        compute='_compute_picking_ids',
        string='Picking Count',
    )
    notes = fields.Text(
        string='Notes',
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    user_id = fields.Many2one(
        'res.users',
        string='Responsible',
        default=lambda self: self.env.user,
    )

    @api.model_create_multi
    def create(self, vals_list):
        """Create transfer records with auto sequence."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.inter.warehouse.transfer'
                ) or _('New')
        return super().create(vals_list)

    @api.onchange('source_warehouse_id')
    def _onchange_source_warehouse(self):
        """Set source location from warehouse."""
        if self.source_warehouse_id:
            self.source_location_id = self.source_warehouse_id.lot_stock_id.id

    @api.onchange('dest_warehouse_id')
    def _onchange_dest_warehouse(self):
        """Set destination location from warehouse."""
        if self.dest_warehouse_id:
            self.dest_location_id = self.dest_warehouse_id.lot_stock_id.id

    def _compute_picking_ids(self):
        """Compute related pickings."""
        StockPicking = self.env['stock.picking']
        for transfer in self:
            pickings = StockPicking.search([
                ('origin', '=', transfer.name),
            ])
            transfer.picking_ids = pickings
            transfer.picking_count = len(pickings)

    def action_confirm(self):
        """
        Confirm the transfer and create stock picking.

        Returns:
            bool: True if successful
        """
        for transfer in self:
            if transfer.state != 'draft':
                raise UserError(_('Only draft transfers can be confirmed.'))
            if not transfer.transfer_line_ids:
                raise UserError(_('Please add transfer lines before confirming.'))
            if transfer.source_warehouse_id == transfer.dest_warehouse_id:
                raise UserError(_('Source and destination warehouses must be different.'))

            # Create internal picking
            Picking = self.env['stock.picking']
            picking_type = self.env['stock.picking.type'].search([
                ('code', '=', 'internal'),
                ('warehouse_id', '=', transfer.source_warehouse_id.id),
            ], limit=1)

            if not picking_type:
                raise UserError(_(
                    'No internal picking type found for warehouse %s'
                ) % transfer.source_warehouse_id.name)

            picking_vals = {
                'picking_type_id': picking_type.id,
                'location_id': transfer.source_location_id.id,
                'location_dest_id': transfer.dest_location_id.id,
                'origin': transfer.name,
                'move_ids': [],
            }

            for line in transfer.transfer_line_ids:
                move_vals = {
                    'name': line.product_id.name,
                    'product_id': line.product_id.id,
                    'product_uom_qty': line.quantity,
                    'product_uom': line.product_uom_id.id,
                    'location_id': transfer.source_location_id.id,
                    'location_dest_id': transfer.dest_location_id.id,
                }
                if line.lot_id:
                    move_vals['move_line_ids'] = [(0, 0, {
                        'product_id': line.product_id.id,
                        'lot_id': line.lot_id.id,
                        'qty_done': line.quantity,
                        'product_uom_id': line.product_uom_id.id,
                        'location_id': transfer.source_location_id.id,
                        'location_dest_id': transfer.dest_location_id.id,
                    })]
                picking_vals['move_ids'].append((0, 0, move_vals))

            picking = Picking.create(picking_vals)
            picking.action_confirm()

            transfer.write({'state': 'confirmed'})
        return True

    def action_start_transit(self):
        """
        Mark transfer as in transit.

        Returns:
            bool: True if successful
        """
        for transfer in self:
            if transfer.state != 'confirmed':
                raise UserError(_('Only confirmed transfers can be started.'))
            transfer.write({'state': 'in_transit'})
        return True

    def action_complete(self):
        """
        Complete the transfer.

        Returns:
            bool: True if successful
        """
        for transfer in self:
            if transfer.state != 'in_transit':
                raise UserError(_('Only in-transit transfers can be completed.'))

            # Validate all pickings
            for picking in transfer.picking_ids:
                if picking.state not in ('done', 'cancel'):
                    picking.button_validate()

            transfer.write({
                'state': 'completed',
                'transfer_date': fields.Date.today(),
            })
        return True

    def action_cancel(self):
        """
        Cancel the transfer.

        Returns:
            bool: True if successful
        """
        for transfer in self:
            if transfer.state == 'completed':
                raise UserError(_('Completed transfers cannot be cancelled.'))

            # Cancel all pickings
            for picking in transfer.picking_ids:
                if picking.state != 'cancel':
                    picking.action_cancel()

            transfer.write({'state': 'cancelled'})
        return True

    def action_view_pickings(self):
        """
        Open view of related pickings.

        Returns:
            dict: Action dictionary
        """
        self.ensure_one()
        return {
            'name': _('Pickings'),
            'type': 'ir.actions.act_window',
            'res_model': 'stock.picking',
            'view_mode': 'list,form',
            'domain': [('id', 'in', self.picking_ids.ids)],
            'context': {'create': False},
        }


class InterWarehouseTransferLine(models.Model):
    """Transfer Line for inter-warehouse transfers."""
    _name = 'sd.inter.warehouse.transfer.line'
    _description = 'Inter-Warehouse Transfer Line'

    transfer_id = fields.Many2one(
        'sd.inter.warehouse.transfer',
        string='Transfer',
        required=True,
        ondelete='cascade',
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
    )
    lot_id = fields.Many2one(
        'stock.lot',
        string='Lot/Serial',
        domain="[('product_id', '=', product_id)]",
    )
    quantity = fields.Float(
        string='Quantity',
        required=True,
        default=1.0,
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='Unit of Measure',
        required=True,
    )
    available_qty = fields.Float(
        compute='_compute_available_qty',
        string='Available Quantity',
    )

    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Set UoM from product."""
        if self.product_id:
            self.product_uom_id = self.product_id.uom_id.id

    def _compute_available_qty(self):
        """Compute available quantity in source location."""
        for line in self:
            if line.product_id and line.transfer_id.source_location_id:
                domain = [
                    ('product_id', '=', line.product_id.id),
                    ('location_id', '=', line.transfer_id.source_location_id.id),
                ]
                if line.lot_id:
                    domain.append(('lot_id', '=', line.lot_id.id))
                quants = self.env['stock.quant'].search(domain)
                line.available_qty = sum(quants.mapped('quantity'))
            else:
                line.available_qty = 0.0