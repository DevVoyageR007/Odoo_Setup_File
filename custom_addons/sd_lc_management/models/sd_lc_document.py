# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class LcDocument(models.Model):
    """Documents checklist for a Letter of Credit."""

    _name = 'sd.lc.document'
    _description = 'LC Document'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'sequence, id'

    name = fields.Char(
        string='Document Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    lc_master_id = fields.Many2one(
        'sd.lc.master',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
        tracking=True,
    )
    document_type_id = fields.Many2one(
        'sd.lc.document.type',
        string='Document Type',
        required=True,
    )
    sequence = fields.Integer(
        related='document_type_id.sequence',
        store=True,
    )

    # ── Document Details ───────────────────────────────────────────
    document_number = fields.Char(
        string='Document Number',
        tracking=True,
    )
    document_date = fields.Date(
        string='Document Date',
    )
    issuer = fields.Char(
        string='Issuer',
        help='Name of the issuing authority or entity',
    )
    number_of_copies = fields.Integer(
        string='Original Copies',
        default=1,
    )
    description = fields.Text(
        string='Description',
    )

    # ── Attachment ─────────────────────────────────────────────────
    file = fields.Binary(
        string='Document File',
        attachment=True,
        help='Upload the scanned or digital document file',
    )
    filename = fields.Char(
        string='Filename',
    )
    attachment_id = fields.Many2one(
        'ir.attachment',
        string='Attachment',
    )
    doc_attachment_count = fields.Integer(
        string='Doc Attachments',
        compute='_compute_attachment_count',
    )

    # ── Verification ───────────────────────────────────────────────
    is_required = fields.Boolean(
        string='Required',
        default=True,
    )
    is_received = fields.Boolean(
        string='Received',
        tracking=True,
    )
    received_date = fields.Date(
        string='Received Date',
    )
    is_verified = fields.Boolean(
        string='Verified',
        tracking=True,
    )
    verified_by = fields.Many2one(
        'res.users',
        string='Verified By',
    )
    verified_date = fields.Date(
        string='Verified Date',
    )
    has_discrepancy = fields.Boolean(
        string='Has Discrepancy',
    )
    discrepancy_notes = fields.Text(
        string='Discrepancy Notes',
    )

    # ── State ──────────────────────────────────────────────────────
    state = fields.Selection(
        [
            ('pending', 'Pending'),
            ('received', 'Received'),
            ('verified', 'Verified'),
            ('discrepant', 'Discrepant'),
            ('waived', 'Waived'),
        ],
        string='Status',
        default='pending',
        tracking=True,
    )

    currency_id = fields.Many2one(
        related='lc_master_id.currency_id',
    )
    company_id = fields.Many2one(
        related='lc_master_id.company_id',
    )
    notes = fields.Html(
        string='Notes',
    )

    # ══════════════════════════════════════════════════════════════
    # Compute Methods
    # ══════════════════════════════════════════════════════════════

    def _compute_attachment_count(self):
        """Count attachments related to this document."""
        for rec in self:
            domain = [
                ('res_model', '=', 'sd.lc.document'),
                ('res_id', '=', rec.id),
            ]
            rec.doc_attachment_count = self.env['ir.attachment'].search_count(
                domain
            )

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Auto-assign sequence number."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.lc.document'
                ) or _('New')
        return super().create(vals_list)

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_mark_received(self):
        """Mark document as received."""
        for rec in self:
            if rec.state != 'pending':
                raise UserError(_('Only pending documents can be received.'))
            rec.write({
                'state': 'received',
                'is_received': True,
                'received_date': fields.Date.context_today(rec),
            })

    def action_verify(self):
        """Verify document as compliant with LC terms."""
        for rec in self:
            if rec.state != 'received':
                raise UserError(_('Only received documents can be verified.'))
            rec.write({
                'state': 'verified',
                'is_verified': True,
                'verified_by': self.env.uid,
                'verified_date': fields.Date.context_today(rec),
            })

    def action_mark_discrepant(self):
        """Mark document as having discrepancies."""
        for rec in self:
            if rec.state not in ('received', 'verified'):
                raise UserError(
                    _('Only received/verified documents can be marked discrepant.')
                )
            rec.write({
                'state': 'discrepant',
                'has_discrepancy': True,
            })

    def action_waive(self):
        """Waive the discrepancy."""
        for rec in self:
            if rec.state != 'discrepant':
                raise UserError(_('Only discrepant documents can be waived.'))
            rec.write({'state': 'waived'})

    def action_reset_to_pending(self):
        """Reset document back to pending."""
        for rec in self:
            rec.write({
                'state': 'pending',
                'is_received': False,
                'is_verified': False,
                'received_date': False,
                'verified_date': False,
                'verified_by': False,
                'has_discrepancy': False,
            })

    def action_view_attachments(self):
        """Open attachments related to this document."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Attachments'),
            'res_model': 'ir.attachment',
            'view_mode': 'list,form',
            'domain': [
                ('res_model', '=', 'sd.lc.document'),
                ('res_id', '=', self.id),
            ],
            'context': {
                'default_res_model': 'sd.lc.document',
                'default_res_id': self.id,
            },
        }