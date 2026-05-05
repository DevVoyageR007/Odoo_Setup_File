# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class SalesReturnRejectWizard(models.TransientModel):
    """Wizard for rejecting a sales return with a reason."""
    _name = 'sd.sales.return.reject.wizard'
    _description = 'Sales Return Reject Wizard'

    sales_return_id = fields.Many2one(
        'sd.sales.return', string='Sales Return',
        required=True,
    )
    rejection_reason = fields.Text(
        string='Reason', required=True,
    )

    def action_reject(self):
        self.ensure_one()
        self.sales_return_id.write({
            'state': 'rejected',
            'rejection_reason': self.rejection_reason,
        })
        self.sales_return_id.sale_order_id.message_post(
            body=_(
                "Sales return %s has been rejected. Reason: %s",
                self.sales_return_id.name,
                self.rejection_reason,
            ),
            message_type='notification',
        )
