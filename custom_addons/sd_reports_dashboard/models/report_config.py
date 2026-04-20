# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class ReportConfig(models.Model):
    """Scheduled Report Configuration for automated report delivery."""
    _name = 'sd.report.config'
    _description = 'Report Configuration'
    _inherit = ['mail.thread']
    _order = 'id desc'

    name = fields.Char(string='Report Name', required=True, tracking=True)
    report_type = fields.Selection([
        ('sales_summary', 'Sales Summary'),
        ('purchase_summary', 'Purchase Summary'),
        ('receivables_aging', 'Receivables Aging'),
        ('payables_aging', 'Payables Aging'),
        ('inventory_valuation', 'Inventory Valuation'),
        ('profit_loss', 'Profit & Loss'),
        ('vat_return', 'VAT Return'),
    ], string='Report Type', required=True, tracking=True)
    frequency = fields.Selection([
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
    ], string='Frequency', required=True, default='monthly', tracking=True)
    recipient_ids = fields.Many2many(
        'res.partner', string='Recipients',
        help='Email recipients for the scheduled report.',
    )
    active = fields.Boolean(default=True)
    last_sent_date = fields.Datetime(string='Last Sent', readonly=True)
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )

    @api.constrains('recipient_ids')
    def _check_recipients(self):
        """Ensure at least one recipient is configured."""
        for rec in self:
            if not rec.recipient_ids:
                raise ValidationError(_('At least one recipient is required.'))

    def action_send_report(self):
        """Manually trigger report sending."""
        self._send_scheduled_report()
        self.last_sent_date = fields.Datetime.now()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Success'),
                'message': _('Report sent successfully.'),
                'type': 'success',
                'sticky': False,
            },
        }

    def _send_scheduled_report(self):
        """Generate and send the report via email.

        :returns: True if sent successfully
        """
        self.ensure_one()
        template = self.env.ref(
            'sd_reports_dashboard.email_template_scheduled_report',
            raise_if_not_found=False,
        )
        if template:
            for recipient in self.recipient_ids:
                template.send_mail(
                    self.id,
                    force_send=True,
                    email_values={'email_to': recipient.email},
                )
        return True

    @api.model
    def _cron_send_scheduled_reports(self):
        """Cron job to send scheduled reports based on frequency."""
        today = fields.Date.today()

        for report in self.search([('active', '=', True)]):
            should_send = False
            if report.frequency == 'daily':
                should_send = True
            elif report.frequency == 'weekly' and today.weekday() == 0:
                should_send = True
            elif report.frequency == 'monthly' and today.day == 1:
                should_send = True
            elif report.frequency == 'quarterly' and today.day == 1 and today.month in (1, 4, 7, 10):
                should_send = True

            if should_send:
                report._send_scheduled_report()
                report.last_sent_date = fields.Datetime.now()