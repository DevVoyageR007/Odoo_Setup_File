# -*- coding: utf-8 -*-
"""
Audit Mixin - Track changes to records.

This mixin adds comprehensive audit tracking to models.
"""
from odoo import api, fields, models


class AuditMixin(models.AbstractModel):
    """
    Mixin to add comprehensive audit tracking to models.

    Usage:
        class MyModel(models.Model):
            _name = 'my.model'
            _inherit = ['sd.audit.mixin']
    """
    _name = 'sd.audit.mixin'
    _description = 'Audit Trail Mixin'

    created_by_id = fields.Many2one(
        'res.users',
        string='Created By',
        readonly=True,
        copy=False,
        default=lambda self: self.env.user,
        help='User who created this record',
    )
    created_date = fields.Datetime(
        string='Created On',
        readonly=True,
        copy=False,
        default=fields.Datetime.now,
        help='Date and time when this record was created',
    )
    modified_by_id = fields.Many2one(
        'res.users',
        string='Last Modified By',
        readonly=True,
        copy=False,
        help='User who last modified this record',
    )
    modified_date = fields.Datetime(
        string='Last Modified On',
        readonly=True,
        copy=False,
        help='Date and time when this record was last modified',
    )

    def write(self, vals):
        """Override write to track modifications."""
        vals['modified_by_id'] = self.env.user.id
        vals['modified_date'] = fields.Datetime.now()
        return super().write(vals)

    def _get_audit_info(self):
        """Return audit information as dictionary."""
        self.ensure_one()
        return {
            'created_by': self.created_by_id.name,
            'created_date': self.created_date,
            'modified_by': self.modified_by_id.name if self.modified_by_id else None,
            'modified_date': self.modified_date,
        }