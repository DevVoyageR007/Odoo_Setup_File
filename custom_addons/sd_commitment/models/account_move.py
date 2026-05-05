# -*- coding: utf-8 -*-
from datetime import date

from odoo import api, fields, models, _


class AccountMove(models.Model):
    """Extend account.move with commitment tracking."""

    _inherit = 'account.move'

    commitment_note = fields.Char(
        string='Commitment Note',
        tracking=True,
        copy=False,
        help='Reference number or identifier for this commitment.',
    )
    commitment_description = fields.Text(
        string='Commitment Description',
        tracking=True,
        help='Details of the commitment made.',
    )
    commitment_date = fields.Date(
        string='Commitment Due Date',
        tracking=True,
        copy=False,
        help='Date by which the commitment must be fulfilled.',
    )
    commitment_notified = fields.Boolean(
        string='Commitment Notified',
        copy=False,
        readonly=True,
        help='Whether the due-date notification has been sent.',
    )
    commitment_history_ids = fields.One2many(
        'sd.commitment.history',
        'move_id',
        string='Commitment History',
    )
    commitment_revision_count = fields.Integer(
        string='Revisions',
        compute='_compute_commitment_revision_count',
    )
    commitment_status = fields.Selection(
        [('no_commitment', 'No Commitment'),
         ('pending', 'Pending'),
         ('notified', 'Notified'),
         ('overdue', 'Overdue')],
        string='Status',
        compute='_compute_commitment_status',
    )

    def _compute_commitment_revision_count(self):
        for rec in self:
            rec.commitment_revision_count = len(rec.commitment_history_ids)

    def _compute_commitment_status(self):
        today = date.today()
        for rec in self:
            if not rec.commitment_date:
                rec.commitment_status = 'no_commitment'
            elif rec.commitment_notified:
                rec.commitment_status = 'notified'
            elif rec.commitment_date < today:
                rec.commitment_status = 'overdue'
            else:
                rec.commitment_status = 'pending'

    def action_revise_commitment_date(self):
        """Open the revise-commitment-date wizard."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sd.commitment.revise.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_move_id': self.id,
            },
        }

    @api.model
    def _cron_notify_commitments(self):
        """Send email notifications for commitments due today.

        Called daily by the scheduled action.
        """
        today = date.today()
        invoices = self.search([
            ('commitment_date', '=', today),
            ('state', '=', 'posted'),
            ('move_type', 'in', ('out_invoice', 'in_invoice', 'out_refund', 'in_refund')),
            ('commitment_notified', '=', False),
        ])
        template = self.env.ref(
            'sd_commitment.email_template_commitment_due',
            raise_if_not_found=False,
        )
        if not template:
            return

        for move in invoices:
            template.send_mail(move.id, force_send=True)
            move.message_post(
                body=_(
                    'Commitment due notification sent to %s.',
                    move.invoice_user_id.display_name or 'responsible person',
                ),
            )
            move.commitment_notified = True
