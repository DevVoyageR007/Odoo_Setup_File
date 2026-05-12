# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SalesReturnReportWizard(models.TransientModel):
    """Wizard for Sales Return History PDF Report."""
    _name = 'sd.sales.return.report.wizard'
    _description = 'Sales Return Report Wizard'

    date_from = fields.Date(
        string='From', required=True,
        default=lambda self: fields.Date.today().replace(day=1),
    )
    date_to = fields.Date(
        string='To', required=True,
        default=lambda self: fields.Date.today(),
    )
    partner_id = fields.Many2one(
        'res.partner', string='Customer',
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string='Status')

    def action_print_pdf(self):
        self.ensure_one()
        domain = [
            ('date', '>=', self.date_from),
            ('date', '<=', self.date_to),
        ]
        if self.partner_id:
            domain.append(('partner_id', '=', self.partner_id.id))
        if self.state:
            domain.append(('state', '=', self.state))

        returns = self.env['sd.sales.return'].search(domain, order='date desc, id desc')

        data = {
            'date_from': self.date_from.isoformat(),
            'date_to': self.date_to.isoformat(),
            'partner': self.partner_id.display_name or 'All',
            'state': dict(self._fields['state'].selection).get(self.state, 'All') if self.state else 'All',
            'returns': [],
        }

        for rec in returns:
            lines = []
            for line in rec.return_line_ids:
                lines.append({
                    'product': line.product_id.display_name,
                    'qty_delivered': line.qty_delivered,
                    'qty_returned': line.qty_returned,
                    'price_unit': line.price_unit,
                    'subtotal': line.subtotal,
                })
            data['returns'].append({
                'name': rec.name,
                'customer': rec.partner_id.display_name,
                'date': rec.date.isoformat() if rec.date else '',
                'reason': dict(rec._fields['return_reason'].selection).get(rec.return_reason, ''),
                'state': dict(rec._fields['state'].selection).get(rec.state, ''),
                'amount_total': rec.amount_total,
                'requested_by': rec.requested_by_id.display_name,
                'approved_by': rec.approved_by_id.display_name or '',
                'lines': lines,
            })

        return self.env.ref(
            'sd_sales_return.action_report_sales_return_pdf'
        ).report_action(self, data=data)
