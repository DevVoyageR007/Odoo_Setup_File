# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class SaleOrder(models.Model):
    """Extend sale order with discount approval checks on confirmation."""

    _inherit = 'sale.order'

    discount_approval_count = fields.Integer(
        compute='_compute_discount_approval_info',
        string='Discount Approvals',
    )
    discount_approval_state = fields.Selection([
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('applied', 'Applied'),
        ('cancelled', 'Cancelled'),
        ('confirmed_without_discount', 'Continued Without Discount'),
    ], compute='_compute_discount_approval_info', string='Discount Status')
    discount_approval_ref = fields.Char(
        compute='_compute_discount_approval_info',
        string='Discount Ref',
    )
    discount_approved_by_id = fields.Many2one(
        'res.users',
        compute='_compute_discount_approval_info',
        string='Discount Approved By',
    )
    discount_approved_date = fields.Datetime(
        compute='_compute_discount_approval_info',
        string='Discount Approved On',
    )

    @api.depends('order_line')
    def _compute_discount_approval_info(self):
        for order in self:
            latest = self.env['sd.discount.approval'].sudo().search([
                ('sale_order_id', '=', order.id),
            ], limit=1, order='id desc')
            order.discount_approval_count = (
                self.env['sd.discount.approval'].sudo().search_count([
                    ('sale_order_id', '=', order.id),
                ])
            )
            if latest:
                order.discount_approval_state = latest.state
                order.discount_approval_ref = latest.name
                order.discount_approved_by_id = latest.approved_by_id
                order.discount_approved_date = latest.approved_date
            else:
                order.discount_approval_state = False
                order.discount_approval_ref = False
                order.discount_approved_by_id = False
                order.discount_approved_date = False

    def action_confirm(self):
        """Check for pending discount approvals before confirming."""
        if self.env.context.get('skip_discount_approval_check'):
            return super().action_confirm()

        for order in self:
            pending_approvals = self.env['sd.discount.approval'].sudo().search([
                ('sale_order_id', '=', order.id),
                ('state', '=', 'pending'),
            ])
            if pending_approvals:
                return {
                    'name': _('Pending Discount Approvals'),
                    'type': 'ir.actions.act_window',
                    'res_model': 'sd.discount.confirm.wizard',
                    'view_mode': 'form',
                    'target': 'new',
                    'context': {
                        'default_sale_order_id': order.id,
                        'default_pending_count': len(pending_approvals),
                    },
                }

        return super().action_confirm()

    def action_view_discount_approvals(self):
        """Open discount approval records for this SO."""
        self.ensure_one()
        approvals = self.env['sd.discount.approval'].sudo().search([
            ('sale_order_id', '=', self.id),
        ])
        if self.env.user.has_group(
            'sd_discount_approval.group_sd_discount_approver'
        ):
            return {
                'name': _('Discount Approvals'),
                'type': 'ir.actions.act_window',
                'res_model': 'sd.discount.approval',
                'view_mode': 'list,form',
                'domain': [('id', 'in', approvals.ids)],
            }
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Discount Approvals'),
                'message': _(
                    "This order has %(count)s discount approval(s). "
                    "Please ask a Discount Approver to review them.",
                    count=len(approvals),
                ),
                'type': 'info',
                'sticky': False,
            },
        }
