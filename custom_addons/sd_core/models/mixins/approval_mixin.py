# -*- coding: utf-8 -*-
"""
Approval Mixin - Add approval workflow to models.

This mixin adds approval workflow capabilities to models.

v2.0 Note: The custom ApprovalMixin is retained for backward compatibility.
For NEW approval workflows, use the OCA base_tier_validation module instead.
"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class ApprovalMixin(models.AbstractModel):
    """
    Mixin to add approval workflow to models.

    States:
        draft: Initial state
        pending: Awaiting approval
        approved: Approved
        rejected: Rejected

    Usage:
        class MyModel(models.Model):
            _name = 'my.model'
            _inherit = ['sd.approval.mixin']

            def _get_approval_users(self):
                return self.env.ref('sd_core.group_sd_manager').users
    """
    _name = 'sd.approval.mixin'
    _description = 'Approval Workflow Mixin'

    approval_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Approval Status', default='draft', tracking=True, copy=False)

    
    approved_by_id = fields.Many2one(
        'res.users',
        string='Approved By',
        readonly=True,
        copy=False,
        help='User who approved this document',
    )
    
    approved_date = fields.Datetime(
        string='Approved On',
        readonly=True,
        copy=False,
        help='Date and time when approved',
    )
    
    rejection_reason = fields.Text(
        string='Rejection Reason',
        readonly=True,
        copy=False,
        help='Reason for rejection',
    )
    
    approval_note = fields.Text(
        string='Approval Note',
        copy=False,
        help='Additional notes for approval',
    )

    
    def _get_approval_users(self):
        """
        Override to define users who can approve.
        Returns: recordset of res.users
        """
        return self.env['res.users']

    
    def _check_can_approve(self):
        """Check if current user can approve."""
        self.ensure_one()
        approval_users = self._get_approval_users()
        if approval_users and self.env.user not in approval_users:
            raise UserError(_(
                "You are not authorized to approve this document."
            ))

    
    def action_request_approval(self):
        """Request approval for the document."""
        for record in self:
            if record.approval_state != 'draft':
                raise UserError(_(
                    "Only draft documents can be submitted for approval."
                ))
            record.write({'approval_state': 'pending'})
            record._send_approval_notification()
        return True

    def action_approve(self):
        """Approve the document."""
        for record in self:
            record._check_can_approve()
            if record.approval_state != 'pending':
                raise UserError(_(
                    "Only pending documents can be approved."
                ))
            record.write({
                'approval_state': 'approved',
                'approved_by_id': self.env.user.id,
                'approved_date': fields.Datetime.now(),
                'rejection_reason': False,
            })
        return True

    def action_reject(self):
        """Open rejection wizard."""
        self.ensure_one()
        return {
            'name': _('Rejection Reason'),
            'type': 'ir.actions.act_window',
            'res_model': 'sd.approval.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_record_id': self.id,
                'default_model': self._name,
            },
        }

    
    def action_reset_to_draft(self):
        """Reset to draft state."""
        for record in self:
            if record.approval_state not in ('rejected', 'approved'):
                raise UserError(_(
                    "Only rejected or approved documents can be reset."
                ))
            record.write({
                'approval_state': 'draft',
                'rejection_reason': False,
            })
        return True

    def _send_approval_notification(self):
        """Send notification to approvers."""
        self.ensure_one()
        approval_users = self._get_approval_users()
        if approval_users:
            self.message_subscribe(partner_ids=approval_users.partner_id.ids)
            self.message_post(
                body=_("This document requires your approval."),
                partner_ids=approval_users.partner_id.ids,
                message_type='notification',
            )