# -*- coding: utf-8 -*-
from odoo import _, models


class SaleOrderLine(models.Model):
    """Override sale.order.line to intercept per-line discount changes."""

    _inherit = 'sale.order.line'

    def write(self, vals):
        # Intercept direct discount changes from non-approvers
        if (
            'discount' in vals
            and not self.env.context.get('discount_approval_bypass')
        ):
            if not self.env.user.has_group(
                'sd_discount_approval.group_sd_discount_approver'
            ):
                lines_to_intercept = self.filtered(
                    lambda l: (
                        not l.display_type
                        and l.order_id.state in ('draft', 'sent')
                        and l.discount != vals['discount']
                    )
                )
                if lines_to_intercept:
                    lines_to_intercept._create_line_discount_approval(
                        vals['discount']
                    )
                    # Remove discount so it's not applied
                    del vals['discount']
                    if not vals:
                        return True

        return super().write(vals)

    def _create_line_discount_approval(self, new_discount):
        """Create per-line discount approval records."""
        DiscountApproval = self.env['sd.discount.approval'].sudo()
        for line in self:
            # Update existing pending approval for this line if any
            existing = DiscountApproval.search([
                ('sale_order_id', '=', line.order_id.id),
                ('state', '=', 'pending'),
                ('discount_type', '=', 'per_line'),
                ('approval_line_ids.sale_order_line_id', '=', line.id),
            ], limit=1)
            if existing:
                existing.approval_line_ids.filtered(
                    lambda l: l.sale_order_line_id == line
                ).write({'requested_discount': new_discount})
            else:
                DiscountApproval.create({
                    'sale_order_id': line.order_id.id,
                    'discount_type': 'per_line',
                    'discount_percentage': new_discount,
                    'state': 'pending',
                    'approval_line_ids': [(0, 0, {
                        'sale_order_line_id': line.id,
                        'original_discount': line.discount,
                        'requested_discount': new_discount,
                    })],
                })
