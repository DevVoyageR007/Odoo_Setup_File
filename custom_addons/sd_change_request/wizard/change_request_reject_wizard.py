# -*- coding: utf-8 -*-
from odoo import fields, models, _


class ChangeRequestRejectWizard(models.TransientModel):
    _name = 'sd.change.request.reject.wizard'
    _description = 'Reject Change Request'

    change_request_id = fields.Many2one(
        'sd.change.request',
        string='Change Request',
        required=True,
    )
    rejection_reason = fields.Text(
        string='Reason',
        required=True,
    )

    def action_reject(self):
        self.ensure_one()
        cr = self.change_request_id
        cr.write({
            'state': 'rejected',
            'rejection_reason': self.rejection_reason,
            'rejected_by_id': self.env.user.id,
            'rejected_date': fields.Datetime.now(),
        })
        source = cr.sale_order_id or cr.invoice_id
        if source:
            source.message_post(
                body=_(
                    'Change request %s was rejected. Reason: %s',
                    cr.name,
                    self.rejection_reason,
                ),
            )
        return {'type': 'ir.actions.act_window_close'}
