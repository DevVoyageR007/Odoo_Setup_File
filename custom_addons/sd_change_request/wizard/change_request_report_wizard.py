# -*- coding: utf-8 -*-
import datetime
from odoo import api, fields, models


class ChangeRequestReportWizard(models.TransientModel):
    """Wizard for Change Request History PDF Report."""
    _name = 'sd.change.request.report.wizard'
    _description = 'Change Request Report Wizard'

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
    source_model = fields.Selection([
        ('sale_order', 'Sales Order'),
        ('invoice', 'Invoice'),
    ], string='Source Type')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('applied', 'Applied'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ], string='Status')

    def action_print_pdf(self):
        self.ensure_one()
        domain = [
            ('create_date', '>=', self.date_from),
            ('create_date', '<=', self.date_to + datetime.timedelta(days=1)),
        ]
        if self.partner_id:
            domain.append(('partner_id', '=', self.partner_id.id))
        if self.source_model:
            domain.append(('source_model', '=', self.source_model))
        if self.state:
            domain.append(('state', '=', self.state))

        requests = self.env['sd.change.request'].search(domain, order='id desc')

        data = {
            'date_from': self.date_from.isoformat(),
            'date_to': self.date_to.isoformat(),
            'partner': self.partner_id.display_name or 'All',
            'source': dict(self._fields['source_model'].selection).get(self.source_model, 'All') if self.source_model else 'All',
            'state': dict(self._fields['state'].selection).get(self.state, 'All') if self.state else 'All',
            'requests': [],
        }

        for rec in requests:
            line_changes = []
            for line in rec.change_request_line_ids:
                if line.has_changes:
                    changes = []
                    if line.new_product_id != line.old_product_id:
                        changes.append('Product')
                    if line.new_quantity != line.old_quantity:
                        changes.append('Quantity')
                    if line.new_price_unit != line.old_price_unit:
                        changes.append('Price')
                    if line.new_discount != line.old_discount:
                        changes.append('Discount')
                    line_changes.append({
                        'product': line.new_product_id.display_name,
                        'old_qty': line.old_quantity,
                        'new_qty': line.new_quantity,
                        'old_price': line.old_price_unit,
                        'new_price': line.new_price_unit,
                        'changes': ', '.join(changes),
                    })

            data['requests'].append({
                'name': rec.name,
                'source': dict(rec._fields['source_model'].selection).get(rec.source_model, ''),
                'source_ref': rec.sale_order_id.name if rec.sale_order_id else (rec.invoice_id.name or ''),
                'customer': rec.partner_id.display_name,
                'reason': rec.reason or '',
                'state': dict(rec._fields['state'].selection).get(rec.state, ''),
                'amount_total': rec.amount_total,
                'requested_by': rec.requested_by_id.display_name,
                'approved_by': rec.approved_by_id.display_name or '',
                'create_date': rec.create_date.strftime('%Y-%m-%d %H:%M') if rec.create_date else '',
                'line_changes': line_changes,
            })

        return self.env.ref(
            'sd_change_request.action_report_change_request_pdf'
        ).report_action(self, data=data)
