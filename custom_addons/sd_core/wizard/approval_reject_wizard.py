# -*- coding: utf-8 -*-
"""
Approval Reject Wizard - Smart Distribution Core.

This wizard provides a rejection reason dialog for rejecting approval requests.
"""
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class ApprovalRejectWizard(models.TransientModel):
    """
    Wizard for rejecting approval requests.
    
    Usage:
        - Called from approval workflow when user wants to reject a document
        - Requires rejection reason to be provided
    """
    _name = 'sd.approval.reject.wizard'
    _description = 'Approval Reject Wizard'

    model_name = fields.Char(
        string='Model Name',
        required=True,
        help='The model of the record to reject',
    )
    
    record_id = fields.Integer(
        string='Record ID',
        required=True,
        help='The ID of the record to reject',
    )
    
    rejection_reason = fields.Text(
        string='Rejection Reason',
        required=True,
        help='Reason for rejecting the document',
    )
    
    def action_reject(self):
        """
        Reject the record with the provided reason.
        
        Returns:
            dict: Action to close the wizard
        """
        self.ensure_one()
        
        # Get the record to reject
        Model = self.env[self.model_name]
        record = Model.browse(self.record_id)
        
        if not record.exists():
            raise UserError(_('The record no longer exists.'))
        
        # Check if record has approval mixin methods
        if hasattr(record, '_check_can_approve'):
            record._check_can_approve()
        
        # Update record with rejection
        write_vals = {
            'approval_state': 'rejected',
            'rejection_reason': self.rejection_reason,
        }
        
        # Add approved_by if the field exists
        if hasattr(record, 'approved_by_id'):
            write_vals['approved_by_id'] = self.env.user.id
        
        # Add approved_date if the field exists  
        if hasattr(record, 'approved_date'):
            write_vals['approved_date'] = fields.Datetime.now()
        
        record.write(write_vals)
        
        # Post message to chatter if available
        if hasattr(record, 'message_post'):
            record.message_post(
                body=_('Document rejected: %s') % self.rejection_reason,
                message_type='notification',
            )
        
        return {'type': 'ir.actions.act_window_close'}

    @api.model
    def default_get(self, fields_list):
        """
        Get default values from context.
        
        Args:
            fields_list: List of fields to get defaults for
            
        Returns:
            dict: Default values
        """
        defaults = super().default_get(fields_list)
        
        # Get model and record from context
        active_model = self.env.context.get('active_model')
        active_id = self.env.context.get('active_id')
        
        if active_model:
            defaults['model_name'] = active_model
        if active_id:
            defaults['record_id'] = active_id
            
        return defaults