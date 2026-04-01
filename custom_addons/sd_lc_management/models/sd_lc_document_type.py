# -*- coding: utf-8 -*-
from odoo import fields, models


class LcDocumentType(models.Model):
    """Master data for LC document types used in document checklists."""

    _name = 'sd.lc.document.type'
    _description = 'LC Document Type'
    _order = 'sequence, name'

    name = fields.Char(
        string='Document Type',
        required=True,
        help='Name of the LC document type (e.g., Bill of Lading, Commercial Invoice)',
    )
    code = fields.Char(
        string='Code',
        required=True,
        help='Short code for the document type',
    )
    sequence = fields.Integer(
        string='Sequence',
        default=10,
    )
    description = fields.Text(
        string='Description',
    )
    is_required = fields.Boolean(
        string='Required by Default',
        default=True,
        help='If checked, this document type is included by default in new LC checklists',
    )
    active = fields.Boolean(
        default=True,
    )
    document_count = fields.Integer(
        string='Document Count',
        compute='_compute_document_count',
    )

    def _compute_document_count(self):
        """Count documents of this type across all LCs."""
        for rec in self:
            rec.document_count = self.env['sd.lc.document'].search_count([
                ('document_type_id', '=', rec.id),
            ])

    _sql_constraints = [
        ('code_uniq', 'UNIQUE(code)', 'Document type code must be unique!'),
    ]