# -*- coding: utf-8 -*-
from datetime import date, timedelta

from odoo import _, api, fields, models


class LcAlert(models.Model):
    """Automated alerts for LC events and deadlines."""

    _name = 'sd.lc.alert'
    _description = 'LC Alert'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Alert Title',
        required=True,
    )
    lc_master_id = fields.Many2one(
        'sd.lc.master',
        string='Letter of Credit',
        required=True,
        ondelete='cascade',
    )
    alert_date = fields.Date(
        string='Alert Date',
        default=fields.Date.context_today,
        required=True,
    )
    alert_type = fields.Selection(
        [
            ('expiry_warning', 'Expiry Warning'),
            ('shipment_overdue', 'Shipment Overdue'),
            ('document_pending', 'Document Pending'),
            ('payment_due', 'Payment Due'),
            ('amendment_required', 'Amendment Required'),
            ('discrepancy', 'Discrepancy Found'),
            ('maturity_due', 'Maturity Due'),
            ('revolving_reset', 'Revolving Period Reset'),
            ('parent_lc_change', 'Parent LC Status Change'),
            ('custom', 'Custom Alert'),
        ],
        string='Alert Type',
        required=True,
    )
    severity = fields.Selection(
        [
            ('info', 'Information'),
            ('warning', 'Warning'),
            ('critical', 'Critical'),
        ],
        string='Severity',
        default='warning',
        required=True,
    )
    description = fields.Text(
        string='Description',
        required=True,
    )
    due_date = fields.Date(
        string='Due Date',
        help='Deadline for resolving this alert',
    )
    assigned_to = fields.Many2one(
        'res.users',
        string='Assigned To',
        default=lambda self: self.env.user,
    )
    is_resolved = fields.Boolean(
        string='Resolved',
        default=False,
    )
    resolved_date = fields.Date(
        string='Resolved Date',
    )
    resolved_by = fields.Many2one(
        'res.users',
        string='Resolved By',
    )
    resolution_notes = fields.Text(
        string='Resolution Notes',
    )
    company_id = fields.Many2one(
        related='lc_master_id.company_id',
    )

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_resolve(self):
        """Mark alert as resolved."""
        for rec in self:
            rec.write({
                'is_resolved': True,
                'resolved_date': fields.Date.context_today(rec),
                'resolved_by': self.env.uid,
            })

    def action_reopen(self):
        """Reopen a resolved alert."""
        for rec in self:
            rec.write({
                'is_resolved': False,
                'resolved_date': False,
                'resolved_by': False,
                'resolution_notes': False,
            })

    @api.model
    def _generate_expiry_alerts(self):
        """Cron job: Generate alerts for LCs expiring soon.

        Checks for LCs expiring within 15 days and generates
        expiry warning alerts if none exist.
        """
        from datetime import date, timedelta

        today = date.today()
        warning_date = today + timedelta(days=15)

        active_lcs = self.env['sd.lc.master'].search([
            ('state', 'in', ['opened', 'shipped', 'docs_received', 'accepted']),
            ('expiry_date', '<=', warning_date),
            ('expiry_date', '>=', today),
        ])

        for lc in active_lcs:
            existing_alert = self.search([
                ('lc_master_id', '=', lc.id),
                ('alert_type', '=', 'expiry_warning'),
                ('is_resolved', '=', False),
            ], limit=1)
            if not existing_alert:
                days_left = (lc.expiry_date - today).days
                self.create({
                    'name': f'LC {lc.name} expiring in {days_left} days',
                    'lc_master_id': lc.id,
                    'alert_type': 'expiry_warning',
                    'severity': 'critical' if days_left <= 7 else 'warning',
                    'description': (
                        f'LC {lc.name} is due to expire on '
                        f'{lc.expiry_date} ({days_left} days remaining).'
                    ),
                    'due_date': lc.expiry_date,
                })

    @api.model
    def _generate_maturity_alerts(self):
        """Cron job: Generate alerts for upcoming maturity dates.

        Checks for usance/deferred LCs with maturity within 7 days.
        """
        today = date.today()
        warning_date = today + timedelta(days=7)

        lcs = self.env['sd.lc.master'].search([
            ('lc_type', 'in', ['usance', 'deferred']),
            ('state', '=', 'accepted'),
            ('maturity_date', '<=', warning_date),
            ('maturity_date', '>=', today),
        ])

        for lc in lcs:
            existing = self.search([
                ('lc_master_id', '=', lc.id),
                ('alert_type', '=', 'maturity_due'),
                ('is_resolved', '=', False),
            ], limit=1)
            if not existing:
                days_left = (lc.maturity_date - today).days
                self.create({
                    'name': 'LC %s maturity in %d days' % (lc.name, days_left),
                    'lc_master_id': lc.id,
                    'alert_type': 'maturity_due',
                    'severity': 'critical' if days_left <= 3 else 'warning',
                    'description': (
                        '%s LC %s matures on %s (%d days). '
                        'Amount: %s %s'
                        % (lc.lc_type.title(), lc.name,
                           lc.maturity_date, days_left,
                           lc.lc_amount, lc.currency_id.name)
                    ),
                    'due_date': lc.maturity_date,
                })

    @api.model
    def _generate_revolving_reset_alerts(self):
        """Cron job: Generate alerts when revolving LC periods need reset."""
        revolving_lcs = self.env['sd.lc.master'].search([
            ('lc_type', '=', 'revolving'),
            ('state', 'in', ['opened', 'shipped', 'accepted']),
        ])

        for lc in revolving_lcs:
            if lc.current_revolving_number < lc.max_revolving_count:
                existing = self.search([
                    ('lc_master_id', '=', lc.id),
                    ('alert_type', '=', 'revolving_reset'),
                    ('is_resolved', '=', False),
                ], limit=1)
                if not existing:
                    self.create({
                        'name': 'Revolving LC %s period reset' % lc.name,
                        'lc_master_id': lc.id,
                        'alert_type': 'revolving_reset',
                        'severity': 'info',
                        'description': (
                            'Revolving LC %s is due for period reinstatement. '
                            'Current period: %d of %d'
                            % (lc.name, lc.current_revolving_number,
                               lc.max_revolving_count)
                        ),
                    })