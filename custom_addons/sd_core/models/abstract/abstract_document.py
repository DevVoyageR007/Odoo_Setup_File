# -*- coding: utf-8 -*-
"""
Abstract Document - Base class for all business documents.

This abstract model provides common fields and methods for all documents.
"""
from odoo import api, fields, models, _


class AbstractDocument(models.AbstractModel):
    """
    Abstract base class for all business documents.

    Inherits:
        mail.thread - Email integration
        mail.activity.mixin - Activity scheduling

    Fields:
        name: Document number (sequence)
        state: Document state
        date: Document date
        company_id: Company
        user_id: Responsible user
        note: Internal notes
    """
    _name = 'sd.abstract.document'
    _description = 'Abstract Document'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    
    name = fields.Char(
        string='Document Number',
        required=True,
        copy=False,
        readonly=True,
        default='New',
        index=True,
        help='Unique document number',
    )
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancel', 'Cancelled'),
    ], string='Status', default='draft', tracking=True, copy=False,
        help='Document status')
    
    date = fields.Date(
        string='Document Date',
        required=True,
        default=fields.Date.today,
        index=True,
        help='Date of the document',
    )
    
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company,
        index=True,
        help='Company for this document',
    )
    
    user_id = fields.Many2one(
        'res.users',
        string='Responsible',
        default=lambda self: self.env.user,
        index=True,
        help='User responsible for this document',
    )
    
    note = fields.Text(
        string='Internal Notes',
        help='Internal notes for this document',
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        help='If checked, the record is active',
    )

    
    def action_draft(self):
        """Reset document to draft state."""
        for record in self:
            if record.state == 'cancel':
                record.write({'state': 'draft'})
        return True

    def action_confirm(self):
        """Confirm the document."""
        for record in self:
            if record.state == 'draft':
                record._check_before_confirm()
                record.write({'state': 'confirmed'})
        return True

    def action_done(self):
        """Mark document as done."""
        for record in self:
            if record.state == 'confirmed':
                record._check_before_done()
                record.write({'state': 'done'})
        return True

    def action_cancel(self):
        """Cancel the document."""
        for record in self:
            if record.state in ('draft', 'confirmed'):
                record.write({'state': 'cancel'})
        return True

    def _check_before_confirm(self):
        """
        Override to add validation before confirming.
        Raise exception if validation fails.
        """
        return True

    def _check_before_done(self):
        """
        Override to add validation before marking as done.
        Raise exception if validation fails.
        """
        return True

    def _check_company(self):
        """
        Check company consistency.
        Override in models with company-related records.
        """
        self.ensure_one()
        return True