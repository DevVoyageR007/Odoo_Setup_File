# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class SaleOrder(models.Model):
    """Extend sale order with discount approval checks on confirmation."""

    _inherit = 'sale.order'

    pending_discount_approval_count = fields.Integer(
        compute='_compute_pending_discount_approval_count',
        string='Pending Discounts',
    )

    @api.depends('order_line')
    def _compute_pending_discount_approval_count(self):
        for order in self:
            order.pending_discount_approval_count = (
                self.env['sd.discount.approval'].sudo().search_count([
                    ('sale_order_id', '=', order.id),
                    ('state', '=', 'pending'),
                ])
            )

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
        """Show info message about pending discount approvals."""
        self.ensure_one()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Pending Discount Approvals'),
                'message': _(
                    "You have %(count)s pending discount approval(s) for this "
                    "order. You cannot view the approval records. "
                    "Please wait for a Discount Approver to review them.",
                    count=self.pending_discount_approval_count,
                ),
                'type': 'info',
                'sticky': False,
            },
        }
