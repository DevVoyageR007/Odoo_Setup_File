# Phase 14: Reports & Dashboards Module (sd_reports_dashboard)
## Smart Distribution ERP Implementation Roadmap

---

## Document Control

| Field | Value |
|-------|-------|
| **Document ID** | ROADMAP-015 |
| **Version** | 2.0 |
| **Phase Number** | Phase 14 |
| **Phase Duration** | Week 25 - Week 27 (2 weeks) |
| **Status** | Final |
| **Created Date** | 2026-02-05 |
| **Author** | Unisoft Systems Ltd |
| **Responsible** | Lead Developer |

> **v2.0 Update (March 01, 2026):** Revised for 3-tier module strategy. Credit control reports now use OCA account_credit_control. Financial reports enhanced by OCA account_financial_report + mis_builder.

---

## 1. Phase Overview

### 1.1 Phase Objectives

| # | Objective | Priority |
|---|-----------|----------|
| 1 | Create Executive Dashboard | Critical |
| 2 | Implement Sales Analytics Dashboard | Critical |
| 3 | Create Financial Reports | Critical |
| 4 | Implement Inventory Reports | High |
| 5 | Create LC & Import Reports | High |
| 6 | Implement VAT/AIT Reports | Critical |
| 7 | Create HR Reports | Medium |
| 8 | Implement Export functionality | High |
| 9 | Create Scheduled Reports | Medium |
| 10 | Achieve 80%+ test coverage | High |

### 1.2 Dashboard Categories

| Category | Target Users | Priority |
|----------|--------------|----------|
| Executive Dashboard | CEO, Directors | Critical |
| Sales Dashboard | Sales Manager, Team | High |
| Finance Dashboard | CFO, Accountants | Critical |
| Inventory Dashboard | Warehouse Manager | High |
| Import Dashboard | Import Manager | High |
| HR Dashboard | HR Manager | Medium |

### 1.3 Key Deliverables

| # | Deliverable | Format |
|---|-------------|--------|
| 1 | sd_reports_dashboard module | Odoo Module |
| 2 | Executive Dashboard | OWL Component |
| 3 | Sales Analytics | Python + JS |
| 4 | Financial Reports | QWeb Reports |
| 5 | VAT/AIT Reports | QWeb Reports |
| 6 | Export Engine | Python |
| 7 | Scheduled Reports | Cron + Email |
| 8 | Test Suite | Python |

---

## 2. Milestone 1: Module Structure & Dashboard Framework

### 2.1 Module Manifest

```python
# __manifest__.py
{
    'name': 'SD Reports & Dashboards',
    'version': '19.0.1.0.0',
    'category': 'Reporting',
    'summary': 'Reports and Dashboards for Smart Distribution',
    'description': """
        Reports & Dashboards Module (v2.0)
        ===================================
        * Executive Dashboard
        * Sales Analytics
        * Financial Reports (enhanced by OCA account_financial_report)
        * Credit Control Reports (OCA account_credit_control + partner_credit_limit)
        * KPI / MIS Reports (OCA mis_builder)
        * Inventory Reports
        * LC & Import Reports
        * VAT/AIT Reports
        * HR Reports
        * Export to Excel (OCA report_xlsx) / PDF
        * Scheduled Reports
    """,
    'author': 'Unisoft Systems Ltd',
    'website': 'https://www.unisoft.com.bd',
    'depends': [
        'sd_core',
        'sd_lc_management',
        'sd_landing_cost',
        'account_credit_control',       # OCA: replaces sd_credit_control
        'partner_credit_limit',          # OCA: partner credit limit management
        'sd_bangladesh_vat_ait',
        'sd_multi_warehouse',
        'sd_mrp_extension',
        'sd_hr_extension',
        'sale',
        'purchase',
        'account',
        'stock',
        'report_xlsx',                   # OCA: Excel report generation
        'account_financial_report',      # OCA: Aged Receivable/Payable reports
        'mis_builder',                   # OCA: KPI / MIS reports
    ],
    'data': [
        'security/report_security.xml',
        'security/ir.model.access.csv',
        'views/dashboard_views.xml',
        'views/report_config_views.xml',
        'views/menus.xml',
        'reports/financial_reports.xml',
        'reports/sales_reports.xml',
        'reports/inventory_reports.xml',
        'reports/vat_ait_reports.xml',
        'wizards/report_wizard_views.xml',
        'data/ir_cron_data.xml',
        'data/mail_template_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sd_reports_dashboard/static/src/components/**/*.js',
            'sd_reports_dashboard/static/src/components/**/*.xml',
            'sd_reports_dashboard/static/src/components/**/*.scss',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
```

### 2.2 Dashboard Base Model

```python
# models/dashboard_base.py
from odoo import api, fields, models, _
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


class DashboardMixin(models.AbstractModel):
    """Dashboard Data Mixin"""
    _name = 'sd.dashboard.mixin'
    _description = 'Dashboard Mixin'

    @api.model
    def _get_date_range(self, period='month'):
        """Get date range based on period."""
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
            # Bangladesh fiscal year: July - June
            if today.month >= 7:
                start = today.replace(month=7, day=1)
            else:
                start = today.replace(year=today.year - 1, month=7, day=1)
            return start, today
        else:
            return today - timedelta(days=30), today

    @api.model
    def _calculate_growth(self, current, previous):
        """Calculate growth percentage."""
        if previous and previous != 0:
            return ((current - previous) / previous) * 100
        return 0

    @api.model
    def _format_currency(self, amount, currency=None):
        """Format amount with currency."""
        if not currency:
            currency = self.env.company.currency_id
        return currency.format(amount)


class ExecutiveDashboard(models.Model):
    """Executive Dashboard Data"""
    _name = 'sd.executive.dashboard'
    _description = 'Executive Dashboard'
    _inherit = 'sd.dashboard.mixin'

    @api.model
    def get_dashboard_data(self, period='month'):
        """Get executive dashboard data."""
        date_from, date_to = self._get_date_range(period)
        prev_date_from = date_from - relativedelta(months=1)
        prev_date_to = date_to - relativedelta(months=1)

        return {
            'sales': self._get_sales_summary(date_from, date_to, prev_date_from, prev_date_to),
            'purchases': self._get_purchase_summary(date_from, date_to),
            'inventory': self._get_inventory_summary(),
            'receivables': self._get_receivables_summary(),
            'payables': self._get_payables_summary(),
            'lc_status': self._get_lc_summary(),
            'top_products': self._get_top_products(date_from, date_to),
            'top_customers': self._get_top_customers(date_from, date_to),
            'cash_flow': self._get_cash_flow(date_from, date_to),
        }

    def _get_sales_summary(self, date_from, date_to, prev_from, prev_to):
        """Get sales summary."""
        SaleOrder = self.env['sale.order']

        # Current period
        current_orders = SaleOrder.search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ('sale', 'done'))
        ])
        current_total = sum(current_orders.mapped('amount_total'))
        current_count = len(current_orders)

        # Previous period
        prev_orders = SaleOrder.search([
            ('date_order', '>=', prev_from),
            ('date_order', '<=', prev_to),
            ('state', 'in', ('sale', 'done'))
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
        """Get purchase summary."""
        PurchaseOrder = self.env['purchase.order']

        orders = PurchaseOrder.search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ('purchase', 'done'))
        ])

        return {
            'total': sum(orders.mapped('amount_total')),
            'count': len(orders),
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_inventory_summary(self):
        """Get inventory summary."""
        StockQuant = self.env['stock.quant']
        quants = StockQuant.search([
            ('location_id.usage', '=', 'internal')
        ])

        total_value = sum(quants.mapped(lambda q: q.quantity * q.product_id.standard_price))

        # Near expiry count
        near_expiry = StockQuant.search_count([
            ('location_id.usage', '=', 'internal'),
            ('is_near_expiry', '=', True)
        ])

        # Low stock count
        low_stock = self.env['product.product'].search_count([
            ('type', '=', 'product'),
            ('qty_available', '<', 10)  # Simplified threshold
        ])

        return {
            'total_value': total_value,
            'near_expiry_count': near_expiry,
            'low_stock_count': low_stock,
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_receivables_summary(self):
        """Get accounts receivable summary."""
        AccountMove = self.env['account.move']

        invoices = AccountMove.search([
            ('move_type', '=', 'out_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial'))
        ])

        total = sum(invoices.mapped('amount_residual'))

        # Aging
        today = fields.Date.today()
        aging = {
            'current': 0,
            '1_30': 0,
            '31_60': 0,
            '61_90': 0,
            'over_90': 0,
        }

        for invoice in invoices:
            days = (today - invoice.invoice_date).days
            if days <= 0:
                aging['current'] += invoice.amount_residual
            elif days <= 30:
                aging['1_30'] += invoice.amount_residual
            elif days <= 60:
                aging['31_60'] += invoice.amount_residual
            elif days <= 90:
                aging['61_90'] += invoice.amount_residual
            else:
                aging['over_90'] += invoice.amount_residual

        return {
            'total': total,
            'aging': aging,
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_payables_summary(self):
        """Get accounts payable summary."""
        AccountMove = self.env['account.move']

        bills = AccountMove.search([
            ('move_type', '=', 'in_invoice'),
            ('state', '=', 'posted'),
            ('payment_state', 'in', ('not_paid', 'partial'))
        ])

        return {
            'total': sum(bills.mapped('amount_residual')),
            'count': len(bills),
            'currency': self.env.company.currency_id.symbol,
        }

    def _get_lc_summary(self):
        """Get LC status summary."""
        LcMaster = self.env['sd.lc.master']

        status_counts = {}
        for lc in LcMaster.search([]):
            status = lc.state
            status_counts[status] = status_counts.get(status, 0) + 1

        active_lcs = LcMaster.search([
            ('state', 'not in', ('draft', 'closed', 'cancelled'))
        ])

        return {
            'status_counts': status_counts,
            'active_value': sum(active_lcs.mapped('lc_value')),
            'currency': 'USD',
        }

    def _get_top_products(self, date_from, date_to, limit=10):
        """Get top selling products."""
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
        """Get top customers by revenue."""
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

    def _get_cash_flow(self, date_from, date_to):
        """Get cash flow summary."""
        AccountMove = self.env['account.move']

        # Inflows (customer payments)
        inflows = AccountMove.search([
            ('move_type', '=', 'entry'),
            ('date', '>=', date_from),
            ('date', '<=', date_to),
            ('state', '=', 'posted'),
        ])

        return {
            'inflow': 0,  # Simplified - would need proper cash account analysis
            'outflow': 0,
            'net': 0,
        }
```

---

## 3. Milestone 2: Executive Dashboard UI

### 3.1 Dashboard OWL Component

```javascript
// static/src/components/executive_dashboard/executive_dashboard.js
/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { formatCurrency } from "@web/views/fields/formatters";

export class ExecutiveDashboard extends Component {
    static template = "sd_reports_dashboard.ExecutiveDashboard";
    static props = {};

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            period: 'month',
            data: null,
            loading: true,
        });

        onWillStart(async () => {
            await this.loadDashboardData();
        });
    }

    async loadDashboardData() {
        this.state.loading = true;
        try {
            this.state.data = await this.orm.call(
                "sd.executive.dashboard",
                "get_dashboard_data",
                [this.state.period]
            );
        } catch (error) {
            console.error("Failed to load dashboard data:", error);
        }
        this.state.loading = false;
    }

    async onPeriodChange(period) {
        this.state.period = period;
        await this.loadDashboardData();
    }

    formatCurrency(amount) {
        return formatCurrency(amount, { currencyId: this.env.company?.currency_id });
    }

    formatPercent(value) {
        return `${value >= 0 ? '+' : ''}${value.toFixed(1)}%`;
    }

    getGrowthClass(value) {
        return value >= 0 ? 'text-success' : 'text-danger';
    }

    openSalesOrders() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Sales Orders',
            res_model: 'sale.order',
            view_mode: 'tree,form',
            domain: [['state', 'in', ['sale', 'done']]],
        });
    }

    openReceivables() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Receivables',
            res_model: 'account.move',
            view_mode: 'tree,form',
            domain: [
                ['move_type', '=', 'out_invoice'],
                ['state', '=', 'posted'],
                ['payment_state', 'in', ['not_paid', 'partial']]
            ],
        });
    }

    openLowStock() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Low Stock Products',
            res_model: 'product.product',
            view_mode: 'tree,form',
            domain: [
                ['type', '=', 'product'],
                ['qty_available', '<', 10]
            ],
        });
    }

    openNearExpiry() {
        this.action.doAction({
            type: 'ir.actions.act_window',
            name: 'Near Expiry Stock',
            res_model: 'stock.quant',
            view_mode: 'tree',
            domain: [
                ['location_id.usage', '=', 'internal'],
                ['is_near_expiry', '=', true]
            ],
        });
    }
}

registry.category("actions").add("sd_executive_dashboard", ExecutiveDashboard);
```

### 3.2 Dashboard Template

```xml
<!-- static/src/components/executive_dashboard/executive_dashboard.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    <t t-name="sd_reports_dashboard.ExecutiveDashboard">
        <div class="o_action sd_executive_dashboard">
            <!-- Header -->
            <div class="sd_dashboard_header d-flex justify-content-between align-items-center p-3 bg-white border-bottom">
                <h2 class="m-0">Executive Dashboard</h2>
                <div class="btn-group">
                    <button t-foreach="['today', 'week', 'month', 'quarter', 'year', 'fiscal_year']"
                            t-as="p"
                            t-key="p"
                            t-attf-class="btn btn-sm {{ state.period === p ? 'btn-primary' : 'btn-outline-primary' }}"
                            t-on-click="() => this.onPeriodChange(p)">
                        <t t-esc="p.replace('_', ' ').toUpperCase()"/>
                    </button>
                </div>
            </div>

            <div t-if="state.loading" class="d-flex justify-content-center p-5">
                <div class="spinner-border text-primary" role="status">
                    <span class="visually-hidden">Loading...</span>
                </div>
            </div>

            <div t-else="" class="sd_dashboard_content p-3">
                <!-- KPI Cards Row -->
                <div class="row g-3 mb-4">
                    <!-- Sales Card -->
                    <div class="col-md-3">
                        <div class="card h-100 cursor-pointer" t-on-click="openSalesOrders">
                            <div class="card-body">
                                <h6 class="card-subtitle mb-2 text-muted">Total Sales</h6>
                                <h3 class="card-title mb-1">
                                    <t t-esc="state.data.sales.currency"/>
                                    <t t-esc="state.data.sales.total.toLocaleString()"/>
                                </h3>
                                <p class="mb-0">
                                    <span t-attf-class="{{ getGrowthClass(state.data.sales.growth) }}">
                                        <t t-esc="formatPercent(state.data.sales.growth)"/>
                                    </span>
                                    <small class="text-muted"> vs last period</small>
                                </p>
                                <small class="text-muted">
                                    <t t-esc="state.data.sales.count"/> orders
                                </small>
                            </div>
                        </div>
                    </div>

                    <!-- Purchases Card -->
                    <div class="col-md-3">
                        <div class="card h-100">
                            <div class="card-body">
                                <h6 class="card-subtitle mb-2 text-muted">Total Purchases</h6>
                                <h3 class="card-title mb-1">
                                    <t t-esc="state.data.purchases.currency"/>
                                    <t t-esc="state.data.purchases.total.toLocaleString()"/>
                                </h3>
                                <small class="text-muted">
                                    <t t-esc="state.data.purchases.count"/> orders
                                </small>
                            </div>
                        </div>
                    </div>

                    <!-- Receivables Card -->
                    <div class="col-md-3">
                        <div class="card h-100 cursor-pointer" t-on-click="openReceivables">
                            <div class="card-body">
                                <h6 class="card-subtitle mb-2 text-muted">Accounts Receivable</h6>
                                <h3 class="card-title mb-1">
                                    <t t-esc="state.data.receivables.currency"/>
                                    <t t-esc="state.data.receivables.total.toLocaleString()"/>
                                </h3>
                                <small class="text-danger" t-if="state.data.receivables.aging.over_90 > 0">
                                    <t t-esc="state.data.receivables.currency"/>
                                    <t t-esc="state.data.receivables.aging.over_90.toLocaleString()"/> overdue 90+ days
                                </small>
                            </div>
                        </div>
                    </div>

                    <!-- Inventory Card -->
                    <div class="col-md-3">
                        <div class="card h-100">
                            <div class="card-body">
                                <h6 class="card-subtitle mb-2 text-muted">Inventory Value</h6>
                                <h3 class="card-title mb-1">
                                    <t t-esc="state.data.inventory.currency"/>
                                    <t t-esc="state.data.inventory.total_value.toLocaleString()"/>
                                </h3>
                                <div class="d-flex gap-3">
                                    <small class="text-warning cursor-pointer" t-on-click="openNearExpiry">
                                        <i class="fa fa-exclamation-triangle"/>
                                        <t t-esc="state.data.inventory.near_expiry_count"/> near expiry
                                    </small>
                                    <small class="text-danger cursor-pointer" t-on-click="openLowStock">
                                        <i class="fa fa-arrow-down"/>
                                        <t t-esc="state.data.inventory.low_stock_count"/> low stock
                                    </small>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Charts Row -->
                <div class="row g-3 mb-4">
                    <!-- Top Products -->
                    <div class="col-md-6">
                        <div class="card h-100">
                            <div class="card-header">
                                <h5 class="card-title mb-0">Top 10 Products</h5>
                            </div>
                            <div class="card-body">
                                <table class="table table-sm">
                                    <thead>
                                        <tr>
                                            <th>Product</th>
                                            <th class="text-end">Qty</th>
                                            <th class="text-end">Revenue</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr t-foreach="state.data.top_products" t-as="product" t-key="product.id">
                                            <td><t t-esc="product.name"/></td>
                                            <td class="text-end"><t t-esc="product.qty.toLocaleString()"/></td>
                                            <td class="text-end">
                                                <t t-esc="state.data.sales.currency"/>
                                                <t t-esc="product.revenue.toLocaleString()"/>
                                            </td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>

                    <!-- Top Customers -->
                    <div class="col-md-6">
                        <div class="card h-100">
                            <div class="card-header">
                                <h5 class="card-title mb-0">Top 10 Customers</h5>
                            </div>
                            <div class="card-body">
                                <table class="table table-sm">
                                    <thead>
                                        <tr>
                                            <th>Customer</th>
                                            <th class="text-end">Orders</th>
                                            <th class="text-end">Revenue</th>
                                        </tr>
                                    </thead>
                                    <tbody>
                                        <tr t-foreach="state.data.top_customers" t-as="customer" t-key="customer.id">
                                            <td><t t-esc="customer.name"/></td>
                                            <td class="text-end"><t t-esc="customer.orders"/></td>
                                            <td class="text-end">
                                                <t t-esc="state.data.sales.currency"/>
                                                <t t-esc="customer.revenue.toLocaleString()"/>
                                            </td>
                                        </tr>
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- LC Status & Aging Row -->
                <div class="row g-3">
                    <!-- LC Status -->
                    <div class="col-md-4">
                        <div class="card h-100">
                            <div class="card-header">
                                <h5 class="card-title mb-0">LC Status</h5>
                            </div>
                            <div class="card-body">
                                <div class="mb-2">
                                    <strong>Active LC Value:</strong>
                                    <span class="float-end">
                                        <t t-esc="state.data.lc_status.currency"/>
                                        <t t-esc="state.data.lc_status.active_value.toLocaleString()"/>
                                    </span>
                                </div>
                                <hr/>
                                <div t-foreach="Object.entries(state.data.lc_status.status_counts)"
                                     t-as="entry" t-key="entry[0]"
                                     class="d-flex justify-content-between mb-1">
                                    <span class="text-capitalize"><t t-esc="entry[0].replace('_', ' ')"/></span>
                                    <span class="badge bg-secondary"><t t-esc="entry[1]"/></span>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Receivables Aging -->
                    <div class="col-md-8">
                        <div class="card h-100">
                            <div class="card-header">
                                <h5 class="card-title mb-0">Receivables Aging</h5>
                            </div>
                            <div class="card-body">
                                <div class="row text-center">
                                    <div class="col">
                                        <h5 class="text-success">
                                            <t t-esc="state.data.receivables.currency"/>
                                            <t t-esc="state.data.receivables.aging.current.toLocaleString()"/>
                                        </h5>
                                        <small class="text-muted">Current</small>
                                    </div>
                                    <div class="col">
                                        <h5>
                                            <t t-esc="state.data.receivables.currency"/>
                                            <t t-esc="state.data.receivables.aging['1_30'].toLocaleString()"/>
                                        </h5>
                                        <small class="text-muted">1-30 Days</small>
                                    </div>
                                    <div class="col">
                                        <h5 class="text-warning">
                                            <t t-esc="state.data.receivables.currency"/>
                                            <t t-esc="state.data.receivables.aging['31_60'].toLocaleString()"/>
                                        </h5>
                                        <small class="text-muted">31-60 Days</small>
                                    </div>
                                    <div class="col">
                                        <h5 class="text-warning">
                                            <t t-esc="state.data.receivables.currency"/>
                                            <t t-esc="state.data.receivables.aging['61_90'].toLocaleString()"/>
                                        </h5>
                                        <small class="text-muted">61-90 Days</small>
                                    </div>
                                    <div class="col">
                                        <h5 class="text-danger">
                                            <t t-esc="state.data.receivables.currency"/>
                                            <t t-esc="state.data.receivables.aging.over_90.toLocaleString()"/>
                                        </h5>
                                        <small class="text-muted">90+ Days</small>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </t>
</templates>
```

---

## 4. Milestone 3: Financial Reports

> **v2.0 Note:** Standard financial reports (Aged Receivable, Aged Payable, Trial Balance,
> General Ledger, Journal Ledger) are now provided by **OCA account_financial_report**.
> KPI-style financial dashboards should be built with **OCA mis_builder**.
> The custom reports below are retained only for SD-specific Bangladeshi formatting needs.

### 4.1 Profit & Loss Report

```python
# models/financial_reports.py
class ProfitLossReport(models.AbstractModel):
    """Profit & Loss Report
    v2.0 Note: For standard P&L, prefer OCA account_financial_report.
    This custom report adds Bangladesh-specific formatting.
    """
    _name = 'report.sd_reports_dashboard.profit_loss_report'
    _description = 'Profit & Loss Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        date_from = data.get('date_from')
        date_to = data.get('date_to')

        # Revenue
        revenue_accounts = self.env['account.account'].search([
            ('account_type', '=', 'income')
        ])
        revenue = self._get_account_balance(revenue_accounts, date_from, date_to)

        # Cost of Goods Sold
        cogs_accounts = self.env['account.account'].search([
            ('account_type', '=', 'expense_direct_cost')
        ])
        cogs = self._get_account_balance(cogs_accounts, date_from, date_to)

        # Operating Expenses
        opex_accounts = self.env['account.account'].search([
            ('account_type', '=', 'expense')
        ])
        opex = self._get_account_balance(opex_accounts, date_from, date_to)

        # Calculate margins
        gross_profit = revenue - cogs
        operating_profit = gross_profit - opex
        gross_margin = (gross_profit / revenue * 100) if revenue else 0
        operating_margin = (operating_profit / revenue * 100) if revenue else 0

        return {
            'doc_ids': docids,
            'doc_model': 'account.move',
            'date_from': date_from,
            'date_to': date_to,
            'revenue': revenue,
            'cogs': cogs,
            'gross_profit': gross_profit,
            'gross_margin': gross_margin,
            'operating_expenses': opex,
            'operating_profit': operating_profit,
            'operating_margin': operating_margin,
            'company': self.env.company,
        }

    def _get_account_balance(self, accounts, date_from, date_to):
        """Get total balance for accounts in period."""
        self.env.cr.execute("""
            SELECT COALESCE(SUM(debit - credit), 0)
            FROM account_move_line aml
            JOIN account_move am ON aml.move_id = am.id
            WHERE aml.account_id IN %s
              AND am.state = 'posted'
              AND am.date >= %s
              AND am.date <= %s
        """, (tuple(accounts.ids) or (0,), date_from, date_to))
        return abs(self.env.cr.fetchone()[0])


class BalanceSheetReport(models.AbstractModel):
    """Balance Sheet Report
    v2.0 Note: For standard Balance Sheet, prefer OCA account_financial_report.
    This custom report adds Bangladesh-specific formatting.
    """
    _name = 'report.sd_reports_dashboard.balance_sheet_report'
    _description = 'Balance Sheet Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        as_of_date = data.get('as_of_date', fields.Date.today())

        # Assets
        asset_accounts = self.env['account.account'].search([
            ('account_type', 'in', ('asset_receivable', 'asset_cash', 'asset_current',
                                     'asset_non_current', 'asset_prepayments', 'asset_fixed'))
        ])
        total_assets = self._get_balance_as_of(asset_accounts, as_of_date)

        # Liabilities
        liability_accounts = self.env['account.account'].search([
            ('account_type', 'in', ('liability_payable', 'liability_credit_card',
                                     'liability_current', 'liability_non_current'))
        ])
        total_liabilities = self._get_balance_as_of(liability_accounts, as_of_date)

        # Equity
        equity_accounts = self.env['account.account'].search([
            ('account_type', '=', 'equity')
        ])
        total_equity = self._get_balance_as_of(equity_accounts, as_of_date)

        return {
            'doc_ids': docids,
            'as_of_date': as_of_date,
            'total_assets': total_assets,
            'total_liabilities': total_liabilities,
            'total_equity': total_equity,
            'company': self.env.company,
        }

    def _get_balance_as_of(self, accounts, as_of_date):
        """Get account balance as of date."""
        self.env.cr.execute("""
            SELECT COALESCE(SUM(debit - credit), 0)
            FROM account_move_line aml
            JOIN account_move am ON aml.move_id = am.id
            WHERE aml.account_id IN %s
              AND am.state = 'posted'
              AND am.date <= %s
        """, (tuple(accounts.ids) or (0,), as_of_date))
        return self.env.cr.fetchone()[0]
```

---

## 5. Milestone 4: VAT/AIT Reports

### 5.1 VAT Return Report (Mushak 9.1)

```python
# models/vat_reports.py
class VatReturnReport(models.AbstractModel):
    """VAT Return Report - Mushak 9.1"""
    _name = 'report.sd_reports_dashboard.vat_return_mushak_91'
    _description = 'VAT Return Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        month = data.get('month')
        year = data.get('year')

        date_from = f"{year}-{month}-01"
        date_to = (datetime.strptime(date_from, '%Y-%m-%d') + relativedelta(months=1, days=-1)).strftime('%Y-%m-%d')

        # Output VAT (Sales)
        output_vat = self._get_output_vat(date_from, date_to)

        # Input VAT (Purchases)
        input_vat = self._get_input_vat(date_from, date_to)

        # VDS (VAT Deducted at Source)
        vds = self._get_vds(date_from, date_to)

        # Net VAT
        net_vat = output_vat['total'] - input_vat['total'] - vds['total']

        return {
            'month': month,
            'year': year,
            'date_from': date_from,
            'date_to': date_to,
            'output_vat': output_vat,
            'input_vat': input_vat,
            'vds': vds,
            'net_vat': net_vat,
            'company': self.env.company,
        }

    def _get_output_vat(self, date_from, date_to):
        """Get output VAT from sales."""
        Mushak63 = self.env['sd.mushak.6.3']

        challans = Mushak63.search([
            ('challan_date', '>=', date_from),
            ('challan_date', '<=', date_to),
            ('state', 'in', ('validated', 'printed'))
        ])

        return {
            'total_taxable': sum(challans.mapped('total_taxable_value')),
            'total': sum(challans.mapped('total_vat')),
            'sd': sum(challans.mapped('total_sd')),
            'count': len(challans),
            'details': [{
                'challan_no': c.name,
                'date': c.challan_date,
                'customer': c.customer_name,
                'taxable': c.total_taxable_value,
                'vat': c.total_vat,
            } for c in challans]
        }

    def _get_input_vat(self, date_from, date_to):
        """Get input VAT from purchases."""
        AccountMove = self.env['account.move']

        bills = AccountMove.search([
            ('move_type', '=', 'in_invoice'),
            ('invoice_date', '>=', date_from),
            ('invoice_date', '<=', date_to),
            ('state', '=', 'posted')
        ])

        total_vat = 0
        for bill in bills:
            for line in bill.line_ids.filtered(lambda l: 'VAT' in (l.tax_line_id.name or '').upper()):
                total_vat += abs(line.balance)

        return {
            'total': total_vat,
            'count': len(bills),
        }

    def _get_vds(self, date_from, date_to):
        """Get VAT Deducted at Source."""
        Mushak64 = self.env['sd.mushak.6.4'] if 'sd.mushak.6.4' in self.env else None

        if not Mushak64:
            return {'total': 0, 'count': 0}

        vds_records = Mushak64.search([
            ('deduction_date', '>=', date_from),
            ('deduction_date', '<=', date_to),
            ('state', '!=', 'draft')
        ])

        return {
            'total': sum(vds_records.mapped('vat_amount')),
            'count': len(vds_records),
        }


class AitDeductionReport(models.AbstractModel):
    """AIT Deduction Report"""
    _name = 'report.sd_reports_dashboard.ait_deduction_report'
    _description = 'AIT Deduction Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        date_from = data.get('date_from')
        date_to = data.get('date_to')

        AitDeduction = self.env['sd.ait.deduction']

        deductions = AitDeduction.search([
            ('deduction_date', '>=', date_from),
            ('deduction_date', '<=', date_to),
            ('state', '!=', 'draft')
        ])

        # Group by vendor
        vendor_summary = {}
        for ded in deductions:
            vendor_id = ded.vendor_id.id
            if vendor_id not in vendor_summary:
                vendor_summary[vendor_id] = {
                    'vendor': ded.vendor_id.name,
                    'tin': ded.vendor_tin or 'N/A',
                    'base_amount': 0,
                    'ait_amount': 0,
                    'count': 0,
                }
            vendor_summary[vendor_id]['base_amount'] += ded.base_amount
            vendor_summary[vendor_id]['ait_amount'] += ded.ait_amount
            vendor_summary[vendor_id]['count'] += 1

        return {
            'date_from': date_from,
            'date_to': date_to,
            'total_base': sum(deductions.mapped('base_amount')),
            'total_ait': sum(deductions.mapped('ait_amount')),
            'vendor_summary': list(vendor_summary.values()),
            'company': self.env.company,
        }
```

---

## 6. Milestone 5: Export Engine

> **v2.0 Note:** Excel exports now leverage **OCA report_xlsx** (inheriting `report.report_xlsx.abstract`)
> instead of raw xlsxwriter. Financial reports (Aged Receivable/Payable, Trial Balance, General Ledger)
> are provided by **OCA account_financial_report**. KPI / MIS dashboards use **OCA mis_builder**.
> Credit-limit data is read from `res.partner.credit_limit` (OCA partner_credit_limit) and credit
> control policies from **OCA account_credit_control**.

### 6.1 Report Export Service

```python
# models/report_export.py
# v2.0: Inherits OCA report_xlsx for standardized Excel generation
from odoo import api, fields, models, _


class ReportExportService(models.AbstractModel):
    """Report Export Service — built on OCA report_xlsx"""
    _name = 'sd.report.export'
    _inherit = 'report.report_xlsx.abstract'   # OCA report_xlsx base class
    _description = 'Report Export Service'

    def generate_xlsx_report(self, workbook, data, objects):
        """Generate Excel report using OCA report_xlsx framework."""
        report_data = data.get('report_data', [])
        columns = data.get('columns', [])
        title = data.get('title')

        worksheet = workbook.add_worksheet('Report')

        # Formats
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#4472C4',
            'font_color': 'white',
            'border': 1,
            'align': 'center',
        })
        cell_format = workbook.add_format({'border': 1})
        number_format = workbook.add_format({'border': 1, 'num_format': '#,##0.00'})
        date_format = workbook.add_format({'border': 1, 'num_format': 'yyyy-mm-dd'})

        row = 0

        # Title
        if title:
            title_format = workbook.add_format({'bold': True, 'font_size': 14})
            worksheet.write(row, 0, title, title_format)
            row += 2

        # Headers
        for col, column in enumerate(columns):
            worksheet.write(row, col, column['label'], header_format)
            worksheet.set_column(col, col, column.get('width', 15))
        row += 1

        # Data
        for record in report_data:
            for col, column in enumerate(columns):
                value = record.get(column['field'], '')
                if column.get('type') == 'number':
                    worksheet.write_number(row, col, float(value or 0), number_format)
                elif column.get('type') == 'date':
                    worksheet.write(row, col, str(value), date_format)
                else:
                    worksheet.write(row, col, str(value), cell_format)
            row += 1

    @api.model
    def export_sales_report(self, date_from, date_to):
        """Export sales report to Excel."""
        SaleOrder = self.env['sale.order']

        orders = SaleOrder.search([
            ('date_order', '>=', date_from),
            ('date_order', '<=', date_to),
            ('state', 'in', ('sale', 'done'))
        ])

        data = [{
            'order_no': order.name,
            'date': order.date_order.strftime('%Y-%m-%d'),
            'customer': order.partner_id.name,
            'amount': order.amount_total,
            'status': order.state,
        } for order in orders]

        columns = [
            {'field': 'order_no', 'label': 'Order No', 'width': 15},
            {'field': 'date', 'label': 'Date', 'width': 12, 'type': 'date'},
            {'field': 'customer', 'label': 'Customer', 'width': 30},
            {'field': 'amount', 'label': 'Amount', 'width': 15, 'type': 'number'},
            {'field': 'status', 'label': 'Status', 'width': 12},
        ]

        return self.export_to_excel(
            data,
            f'Sales_Report_{date_from}_to_{date_to}.xlsx',
            columns,
            f'Sales Report: {date_from} to {date_to}'
        )
```

---

## 7-11. Remaining Milestones

| Milestone | Key Tasks |
|-----------|-----------|
| M14.6: Sales Dashboard | Sales team dashboard |
| M14.7: Inventory Reports | Stock valuation, movement |
| M14.8: Scheduled Reports | Auto-email reports |
| M14.9: Testing | Unit tests, report validation |
| M14.10: Sign-off | Documentation, deployment |

---

## 17. Phase Completion Criteria

| Criteria | Target |
|----------|--------|
| Executive Dashboard | Working |
| Financial Reports | P&L, Balance Sheet (custom BD formatting); Aged Receivable/Payable via OCA account_financial_report |
| Credit Control Reports | Partner credit limits via OCA partner_credit_limit; credit policies via OCA account_credit_control |
| KPI / MIS Reports | Configured via OCA mis_builder |
| VAT/AIT Reports | Mushak 9.1, AIT Report |
| Sales Analytics | Top products, customers |
| Export functionality | Excel via OCA report_xlsx, PDF via QWeb |
| Test coverage | 80%+ |

---

**END OF PHASE 14 DOCUMENT**
