# -*- coding: utf-8 -*-

from odoo import api, fields, models, _
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


class DashboardMixin(models.AbstractModel):
    """Dashboard Data Mixin providing common date range and calculation utilities."""
    _name = 'sd.dashboard.mixin'
    _description = 'Dashboard Mixin'

    @api.model
    def _get_date_range(self, period='month'):
        """Get date range based on period type.

        :param period: One of today, week, month, quarter, year, fiscal_year
        :returns: Tuple of (date_from, date_to)
        """
        today = fields.Date.today()

        if period == 'today':
            return today, today
        elif period == 'week':
            start = today - timedelta(days=today.weekday())
            return start, today
        elif period == 'month':
            start = today.replace(day=1)
            return start, today
        elif period == 'quarter':
            quarter = (today.month - 1) // 3
            start = today.replace(month=quarter * 3 + 1, day=1)
            return start, today
        elif period == 'year':
            start = today.replace(month=1, day=1)
            return start, today
        elif period == 'fiscal_year':
            if today.month >= 7:
                start = today.replace(month=7, day=1)
            else:
                start = today.replace(year=today.year - 1, month=7, day=1)
            return start, today
        else:
            return today - timedelta(days=30), today

    @api.model
    def _calculate_growth(self, current, previous):
        """Calculate growth percentage between two values.

        :param current: Current period value
        :param previous: Previous period value
        :returns: Growth percentage
        """
        if previous and previous != 0:
            return ((current - previous) / previous) * 100
        return 0


class ExecutiveDashboard(models.Model):
    """Executive Dashboard providing KPI data for management overview."""
    _name = 'sd.executive.dashboard'
    _description = 'Executive Dashboard'
    _inherit = 'sd.dashboard.mixin'

    @api.model
    def get_dashboard_data(self, period='month'):
        """Get executive dashboard data for the given period.

        :param period: Period type for date range calculation
        :returns: Dictionary with all dashboard KPI data
        """
        date_from, date_to = self._get_date_range(period)
        prev_date_from = date_from - relativedelta(months=1)
        prev_date_to = date_to - relativedelta(months=1)

        return {
            'sales': self._get_sales_summary(date_from, date_to, prev_date_from, prev_date_to),
            'purchases': self._get_purchase_summary(date_from, date_to),
            'inventory': self._get_inventory_summary(),
            'receivables': self._get_receivables_summary(),
            'payables': self._get_payables_summary(),
            'top_products': self._get_top_products(date_from, date_to),
            'top_customers': self._get_top_customers(date_from, date_to),
        }

    def _get_sales_summary(self, date_from, date_to, prev_from, prev_to):
        """Get sales summary with growth comparison.

        :param date_from: Current period start
        :param date_to: Current period end
        :param prev_from: Previous period start
        :param prev_to: Previous period end
        :returns: Sales KPI dictionary
        """
        SaleOrder = self.env['sale.order']

        current_orders = SaleOrder.search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ('sale', 'done')),
        ])
        current_total = sum(current_orders.mapped('amount_total'))
        current_count = len(current_orders)

        prev_orders = SaleOrder.search([
            ('date_order', '>=', prev_from),
            ('date_order', '<=', prev_to),
            ('state', 'in', ('sale', 'done')),
        ])
        prev_total = sum(prev_orders.mapped('amount_total'))

        return {
            'total': current_total,
            'count': current_count,
            'average': current_total / current_count if current_count else 0,
            'growth': self._calculate_growth(current_total, prev_total),
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_purchase_summary(self, date_from, date_to):
        """Get purchase summary for the period.

        :returns: Purchase KPI dictionary
        """
        PurchaseOrder = self.env['purchase.order']

        orders = PurchaseOrder.search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ('purchase', 'done')),
        ])

        return {
            'total': sum(orders.mapped('amount_total')),
            'count': len(orders),
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_inventory_summary(self):
        """Get inventory valuation and alert summary.

        :returns: Inventory KPI dictionary
        """
        StockQuant = self.env['stock.quant']
        Product = self.env['product.product']

        quants = StockQuant.search([
            ('location_id.usage', '=', 'internal'),
        ])
        total_value = sum(
            quants.mapped(lambda q: q.quantity * q.product_id.standard_price)
        )

        low_stock = Product.search_count([
            ('type', '=', 'product'),
            ('qty_available', '<', 10),
        ])

        return {
            'total_value': total_value,
            'low_stock_count': low_stock,
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_receivables_summary(self):
        """Get accounts receivable with aging buckets.

        :returns: Receivables KPI dictionary with aging breakdown
        """
        AccountMove = self.env['account.move']

        invoices = AccountMove.search([
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial')),
        ])

        total = sum(invoices.mapped('amount_residual'))
        today = fields.Date.today()
        aging = {'current': 0, '1_30': 0, '31_60': 0, '61_90': 0, 'over_90': 0}

        for inv in invoices:
            if not inv.invoice_date:
                continue
            days = (today - inv.invoice_date).days
            if days <= 0:
                aging['current'] += inv.amount_residual
            elif days <= 30:
                aging['1_30'] += inv.amount_residual
            elif days <= 60:
                aging['31_60'] += inv.amount_residual
            elif days <= 90:
                aging['61_90'] += inv.amount_residual
            else:
                aging['over_90'] += inv.amount_residual

        return {
            'total': total,
            'aging': aging,
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_payables_summary(self):
        """Get accounts payable summary.

        :returns: Payables KPI dictionary
        """
        AccountMove = self.env['account.move']

        bills = AccountMove.search([
            ('move_type', '=', 'in_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial')),
        ])

        return {
            'total': sum(bills.mapped('amount_residual')),
            'count': len(bills),
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_top_products(self, date_from, date_to, limit=10):
        """Get top selling products by revenue.

        :param date_from: Period start date
        :param date_to: Period end date
        :param limit: Maximum number of products to return
        :returns: List of product dictionaries with qty and revenue
        """
        self.env.cr.execute("""
            SELECT
                pp.id,
                pt.name,
                SUM(sol.product_uom_qty) as qty,
                SUM(sol.price_subtotal) as revenue
            FROM sale_order_line sol
            JOIN sale_order so ON sol.order_id = so.id
            JOIN product_product pp ON sol.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            WHERE so.date_order >= %s
              AND so.date_order <= %s
              AND so.state IN ('sale', 'done')
            GROUP BY pp.id, pt.name
            ORDER BY revenue DESC
            LIMIT %s
        """, (date_from, date_to, limit))

        return [
            {'id': r[0], 'name': r[1], 'qty': r[2], 'revenue': r[3]}
            for r in self.env.cr.fetchall()
        ]

    def _get_top_customers(self, date_from, date_to, limit=10):
        """Get top customers by revenue.

        :param date_from: Period start date
        :param date_to: Period end date
        :param limit: Maximum number of customers to return
        :returns: List of customer dictionaries with order count and revenue
        """
        self.env.cr.execute("""
            SELECT
                rp.id,
                rp.name,
                COUNT(so.id) as order_count,
                SUM(so.amount_total) as revenue
            FROM sale_order so
            JOIN res_partner rp ON so.partner_id = rp.id
            WHERE so.date_order >= %s
              AND so.date_order <= %s
              AND so.state IN ('sale', 'done')
            GROUP BY rp.id, rp.name
            ORDER BY revenue DESC
            LIMIT %s
        """, (date_from, date_to, limit))

        return [
            {'id': r[0], 'name': r[1], 'orders': r[2], 'revenue': r[3]}
            for r in self.env.cr.fetchall()
        ]