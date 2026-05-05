# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class DiscountConfirmWizard(models.TransientModel):
    """Wizard shown when confirming an SO with pending discount approvals."""

    _name = 'sd.discount.confirm.wizard'
    _description = 'Discount Confirmation Wizard'

    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sales Order',
        required=True,
    )
    pending_count = fields.Integer(
        string='Pending Count',
    )
    warning_message = fields.Text(
        compute='_compute_warning_message',
    )

    @api.depends('pending_count')
    def _compute_warning_message(self):
        for wiz in self:
            wiz.warning_message = _(
                "This sales order has %(count)s pending discount approval(s).\n"
                "The discounts have not been applied because they have not "
                "been approved yet.\n\n"
                "Do you want to continue confirming without the discount?",
                count=wiz.pending_count,
            )

    def action_confirm_without_discount(self):
        """Mark approvals as confirmed_without_discount and confirm the SO."""
        self.ensure_one()
        pending = self.env['sd.discount.approval'].sudo().search([
            ('sale_order_id', '=', self.sale_order_id.id),
            ('state', '=', 'pending'),
        ])
        pending.write({'state': 'confirmed_without_discount'})

        self.sale_order_id.with_context(
            skip_discount_approval_check=True
        ).action_confirm()
        return {'type': 'ir.actions.act_window_close'}

    def action_cancel_confirmation(self):
        """Go back to the SO without confirming."""
        return {'type': 'ir.actions.act_window_close'}
