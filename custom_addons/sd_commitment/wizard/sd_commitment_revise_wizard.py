# -*- coding: utf-8 -*-
from odoo import fields, models, _
from odoo.exceptions import ValidationError


class CommitmentReviseWizard(models.TransientModel):
    """Wizard for revising the commitment due date on an invoice."""

    _name = 'sd.commitment.revise.wizard'
    _description = 'Revise Commitment Date'

    move_id = fields.Many2one(
        'account.move',
        string='Invoice',
        required=True,
    )
    current_date = fields.Date(
        related='move_id.commitment_date',
        string='Current Commitment Date',
    )
    new_date = fields.Date(
        string='New Commitment Date',
        required=True,
    )
    reason = fields.Text(
        string='Reason',
        required=True,
    )

    def action_revise(self):
        """Apply the date revision: log history, update invoice, notify chatter."""
        self.ensure_one()
        if self.new_date == self.current_date:
            raise ValidationError(
                _('New commitment date must be different from the current date.'),
            )

        self.env['sd.commitment.history'].create({
            'move_id': self.move_id.id,
            'old_date': self.current_date,
            'new_date': self.new_date,
            'reason': self.reason,
        })

        self.move_id.commitment_date = self.new_date
        self.move_id.commitment_notified = False

        self.move_id.message_post(
            body=_(
                'Commitment date revised from <b>%s</b> to <b>%s</b>.<br/>Reason: %s',
                self.current_date,
                self.new_date,
                self.reason,
            ),
        )

        return {'type': 'ir.actions.act_window_close'}
