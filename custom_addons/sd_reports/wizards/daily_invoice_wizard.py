# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class DailyInvoiceWizard(models.TransientModel):
    """Wizard for Daily Invoice Report."""
    _name = 'sd.daily.invoice.wizard'
    _description = 'Daily Invoice Report Wizard'

    date = fields.Date(
        string='Date', required=True, default=fields.Date.today,
    )
    zone_id = fields.Many2one(
        'sd.zone', string='Zone',
    )
    block_area_id = fields.Many2one(
        'sd.block.area', string='Block Area',
        domain="[('zone_id', '=', zone_id)]",
    )

    @api.onchange('zone_id')
    def _onchange_zone_id(self):
        if self.block_area_id and self.block_area_id.zone_id != self.zone_id:
            self.block_area_id = False

    def _get_invoice_data(self):
        """Fetch invoice data grouped by customer for the given date."""
        self.ensure_one()
        params = [self.date]
        extra_where = ''
        if self.zone_id:
            extra_where += ' AND rp.zone_id = %s'
            params.append(self.zone_id.id)
        if self.block_area_id:
            extra_where += ' AND rp.block_area_id = %s'
            params.append(self.block_area_id.id)

        query = """
            SELECT rp.name AS customer_name,
                   COUNT(am.id) AS invoice_count,
                   SUM(am.amount_total) AS invoice_amount
            FROM account_move am
            JOIN res_partner rp ON am.partner_id = rp.id
            WHERE am.move_type = 'out_invoice'
              AND am.state = 'posted'
              AND am.invoice_date = %s
              {extra_where}
            GROUP BY rp.name
            ORDER BY invoice_amount DESC
        """.format(extra_where=extra_where)
        self.env.cr.execute(query, tuple(params))
        rows = self.env.cr.fetchall()
        return [
            {
                'customer_name': r[0],
                'invoice_amount': r[2],
                'invoice_count': r[1],
            }
            for r in rows
        ]

    def action_print_pdf(self):
        """Generate PDF report."""
        self.ensure_one()
        data = {
            'date': self.date.isoformat(),
            'zone': self.zone_id.display_name if self.zone_id else '',
            'block_area': self.block_area_id.display_name if self.block_area_id else '',
            'lines': self._get_invoice_data(),
        }
        return self.env.ref(
            'sd_reports.action_daily_invoice_report_pdf'
        ).report_action(self, data=data)

    def action_print_xlsx(self):
        """Generate Excel report."""
        self.ensure_one()
        data = {
            'date': self.date.isoformat(),
            'zone': self.zone_id.display_name if self.zone_id else '',
            'block_area': self.block_area_id.display_name if self.block_area_id else '',
            'lines': self._get_invoice_data(),
        }
        return self.env.ref(
            'sd_reports.action_daily_invoice_report_xlsx'
        ).report_action(self, data=data)
