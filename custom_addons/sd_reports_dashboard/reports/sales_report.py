# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class SalesSummaryReport(models.AbstractModel):
    """Sales Summary Report with product and customer breakdown."""
    _name = 'report.sd_reports_dashboard.sales_summary_report'
    _description = 'Sales Summary Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Generate sales summary report values.

        :param data: Dictionary with date_from and date_to
        :returns: Report template context dictionary
        """
        date_from = data.get('date_from')
        date_to = data.get('date_to')

        orders = self.env['sale.order'].search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ('sale', 'done')),
        ])

        total_revenue = sum(orders.mapped('amount_total'))
        total_orders = len(orders)
        avg_order = total_revenue / total_orders if total_orders else 0

        top_products = self._get_product_breakdown(date_from, date_to)
        top_customers = self._get_customer_breakdown(date_from, date_to)

        return {
            'doc_ids': docids,
            'date_from': date_from,
            'date_to': date_to,
            'total_revenue': total_revenue,
            'total_orders': total_orders,
            'average_order': avg_order,
            'top_products': top_products,
            'top_customers': top_customers,
            'company': self.env.company,
            'currency': self.env.company.currency_id,
        }

    def _get_product_breakdown(self, date_from, date_to, limit=15):
        """Get product-level sales breakdown.

        :returns: List of product sales dictionaries
        """
        self.env.cr.execute("""
            SELECT pt.name,
                   SUM(sol.product_uom_qty) as qty,
                   SUM(sol.price_subtotal) as revenue
            FROM sale_order_line sol
            JOIN sale_order so ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            WHERE so.date_order >= %s
              AND so.date_order <= %s
              AND so.state IN ('sale', 'done')
            GROUP BY pt.name
            ORDER BY revenue DESC
            LIMIT %s
        """, (date_from, date_to, limit))
        return [{'name': r[0], 'qty': r[1], 'revenue': r[2]}
                for r in self.env.cr.fetchall()]

    def _get_customer_breakdown(self, date_from, date_to, limit=15):
        """Get customer-level sales breakdown.

        :returns: List of customer sales dictionaries
        """
        self.env.cr.execute("""
            SELECT rp.name,
                   COUNT(so.id) as order_count,
                   SUM(so.amount_total) as revenue
            FROM sale_order so
            JOIN res_partner rp ON so.partner_id = rp.id
            WHERE so.date_order >= %s
              AND so.date_order <= %s
              AND so.state IN ('sale', 'done')
            GROUP BY rp.name
            ORDER BY revenue DESC
            LIMIT %s
        """, (date_from, date_to, limit))
        return [{'name': r[0], 'orders': r[1], 'revenue': r[2]}
                for r in self.env.cr.fetchall()]