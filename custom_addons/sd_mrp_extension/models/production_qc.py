# -*- coding: utf-8 -*-

from odoo import fields, models


class ProductionQCCheck(models.Model):
    """Production Quality Control Check with pass/fail workflow."""
    _name = 'sd.production.qc.check'
    _description = 'Production QC Check'
    _inherit = ['mail.thread']

    production_id = fields.Many2one(
        'mrp.production',
        string='Manufacturing Order',
        required=True,
        ondelete='cascade',
    )
    name = fields.Char(string='Check Name', required=True)
    check_type = fields.Selection([
        ('visual', 'Visual Inspection'),
        ('measurement', 'Measurement'),
        ('weight', 'Weight Check'),
        ('functional', 'Functional Test'),
        ('chemical', 'Chemical Test'),
    ], string='Check Type', required=True, tracking=True)

    specification = fields.Text(string='Specification')
    min_value = fields.Float(string='Min Value')
    max_value = fields.Float(string='Max Value')
    target_value = fields.Float(string='Target Value')
    uom_id = fields.Many2one('uom.uom', string='UOM')

    actual_value = fields.Float(string='Actual Value')
    result = fields.Selection([
        ('pending', 'Pending'),
        ('pass', 'Pass'),
        ('fail', 'Fail'),
        ('conditional', 'Conditional Pass'),
    ], string='Result', default='pending', tracking=True)
    notes = fields.Text(string='Notes')

    checked_by_id = fields.Many2one('res.users', string='Checked By')
    check_date = fields.Datetime(string='Check Date')

    def action_pass(self):
        """Mark QC check as passed and update production QC status."""
        self.write({
            'result': 'pass',
            'checked_by_id': self.env.uid,
            'check_date': fields.Datetime.now(),
        })
        self._update_production_qc_status()

    def action_fail(self):
        """Mark QC check as failed and update production QC status."""
        self.write({
            'result': 'fail',
            'checked_by_id': self.env.uid,
            'check_date': fields.Datetime.now(),
        })
        self._update_production_qc_status()

    def _update_production_qc_status(self):
        """Update the parent production order's QC status based on all checks."""
        production = self.production_id
        checks = production.qc_check_ids

        if all(c.result == 'pass' for c in checks):
            production.qc_status = 'passed'
        elif any(c.result == 'fail' for c in checks):
            production.qc_status = 'failed'
        elif any(c.result in ('pass', 'fail', 'conditional') for c in checks):
            production.qc_status = 'in_progress'