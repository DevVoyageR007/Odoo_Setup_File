# -*- coding: utf-8 -*-
from odoo import _, models
from odoo.exceptions import UserError

# Fields that trigger pricelist recomputation — when these are present
# alongside discount, the discount change is from the pricelist, not
# a manual edit by the user.
_PRICELIST_TRIGGER_FIELDS = {
    'product_uom_qty', 'product_id', 'price_unit',
    'technical_price_unit', 'product_uom',
}


class SaleOrderLine(models.Model):
    """Override sale.order.line to intercept per-line discount changes."""

    _inherit = 'sale.order.line'

    def write(self, vals):
        if (
            'discount' in vals
            and not self.env.context.get('discount_approval_bypass')
            and not (set(vals) & _PRICELIST_TRIGGER_FIELDS)
            and not self.env.user.has_group(
                'sd_discount_approval.group_sd_discount_approver'
            )
        ):
            new_discount = vals.get('discount') or 0.0
            for line in self:
                current_discount = line.discount or 0.0
                if abs(new_discount - current_discount) > 0.001:
                    raise UserError(
                        _('You do not have permission to modify the discount.')
                    )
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
