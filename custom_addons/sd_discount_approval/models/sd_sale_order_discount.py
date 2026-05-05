# -*- coding: utf-8 -*-
from odoo import _, models
from odoo.exceptions import UserError


class SaleOrderDiscount(models.TransientModel):
    """Override discount wizard to route through approval."""

    _inherit = 'sale.order.discount'

    def action_apply_discount(self):
        # If called from our approval flow, proceed normally
        if self.env.context.get('discount_approval_bypass'):
            return super().action_apply_discount()

        # Discount approvers apply directly
        if self.env.user.has_group(
            'sd_discount_approval.group_sd_discount_approver'
        ):
            return super().action_apply_discount()

        # All other users: create an approval request
        self._create_discount_approval()
        return {'type': 'ir.actions.act_window_close'}

    def _create_discount_approval(self):
        """Create a discount approval record instead of applying discount."""
        self.ensure_one()
        order = self.sale_order_id

        if self.discount_type == 'sol_discount':
            approval_type = 'per_line'
        elif self.discount_type == 'so_discount':
            approval_type = 'global_percent'
        else:
            approval_type = 'global_fixed'

        approval_vals = {
            'sale_order_id': order.id,
            'discount_type': approval_type,
            'discount_percentage': (
                self.discount_percentage * 100.0
                if approval_type in ('per_line', 'global_percent')
                else 0.0
            ),
            'discount_amount': (
                self.discount_amount
                if approval_type == 'global_fixed'
                else 0.0
            ),
            'state': 'pending',
        }

        if approval_type == 'per_line':
            discount_pct = self.discount_percentage * 100.0
            line_vals = []
            for sol in order.order_line.filtered(lambda l: not l.display_type):
                line_vals.append((0, 0, {
                    'sale_order_line_id': sol.id,
                    'original_discount': sol.discount,
                    'requested_discount': discount_pct,
                }))
            approval_vals['approval_line_ids'] = line_vals

        approval = self.env['sd.discount.approval'].sudo().create(approval_vals)
        approval._send_approval_notification()

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Discount Approval Required'),
                'message': _(
                    'Discount request %s has been submitted for approval.',
                    approval.name,
                ),
                'type': 'info',
                'sticky': False,
                'next': {'type': 'ir.actions.act_window_close'},
            },
        }
