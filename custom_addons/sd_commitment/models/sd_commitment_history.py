# -*- coding: utf-8 -*-
from odoo import fields, models


class CommitmentHistory(models.Model):
    """Commitment date revision history — append-only audit trail."""

    _name = 'sd.commitment.history'
    _description = 'Commitment Date Revision History'
    _order = 'create_date desc'

    move_id = fields.Many2one(
        'account.move',
        string='Invoice',
        required=True,
        ondelete='cascade',
    )
    old_date = fields.Date(
        string='Previous Date',
        required=True,
        readonly=True,
    )
    new_date = fields.Date(
        string='Revised Date',
        required=True,
        readonly=True,
    )
    reason = fields.Text(
        string='Reason for Revision',
        required=True,
        readonly=True,
    )
    user_id = fields.Many2one(
        'res.users',
        string='Revised By',
        default=lambda self: self.env.user,
        readonly=True,
    )
    company_id = fields.Many2one(
        related='move_id.company_id',
    )
